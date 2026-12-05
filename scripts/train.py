"""Single-CUDA-GPU LoRA/QLoRA experiment. Requires approved, frozen release data."""
import argparse
from functools import partial
import inspect
import json
import math
from pathlib import Path
import subprocess
import sys
from common import read_jsonl, sha
from preprocess import validate
from tokenize_data import encode, collate


def training_kwargs(cfg, n_train, out, smoke):
    """TrainingArguments as plain keywords, valid for transformers 4.57 and 5.x.
    transformers 5 removed `warmup_ratio`, so warmup is passed as a step count, computed the way
    the Trainer computed it from the ratio: ceil(total optimizer steps * warmup_ratio)."""
    batches = math.ceil(n_train / cfg['micro_batch_size'])
    steps_per_epoch = max(math.ceil(batches / cfg['gradient_accumulation_steps']), 1)
    total_steps = 2 if smoke else math.ceil(steps_per_epoch * cfg['epochs'])
    return dict(output_dir=str(out / 'checkpoints'), seed=cfg['seed'],
        data_seed=cfg['seed'], learning_rate=cfg['learning_rate'], num_train_epochs=cfg['epochs'],
        per_device_train_batch_size=cfg['micro_batch_size'], per_device_eval_batch_size=1,
        gradient_accumulation_steps=cfg['gradient_accumulation_steps'],
        gradient_checkpointing=True, gradient_checkpointing_kwargs={'use_reentrant': False},
        warmup_steps=math.ceil(total_steps * cfg['warmup_ratio']), weight_decay=cfg['weight_decay'],
        max_grad_norm=cfg['max_grad_norm'], lr_scheduler_type='cosine', optim='adamw_torch',
        eval_strategy='steps' if not smoke else 'no', save_strategy='steps' if not smoke else 'no',
        eval_steps=cfg['eval_steps'], save_steps=cfg['eval_steps'], logging_steps=1 if smoke else 5,
        load_best_model_at_end=not smoke, metric_for_best_model='eval_loss', greater_is_better=False,
        save_total_limit=2, report_to='none', remove_unused_columns=False, label_names=['labels'],
        max_steps=2 if smoke else -1), total_steps


def unsupported_kwargs(kwargs, cls):
    """Names in kwargs that cls.__init__ does not accept (all of them at once, not one per crash)."""
    params = inspect.signature(cls.__init__).parameters
    if any(p.kind == p.VAR_KEYWORD for p in params.values()):
        return []
    return sorted(set(kwargs) - set(params))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--config', default='configs/qwen_1_5b_qlora.json')
    p.add_argument('--data', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--smoke', action='store_true', help='Two optimizer steps; not a training result')
    args = p.parse_args()
    import torch
    from huggingface_hub import model_info
    from transformers import (AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig,
                              Trainer, TrainingArguments, EarlyStoppingCallback, set_seed)
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    if not torch.cuda.is_available():
        raise SystemExit('This training script targets CUDA. Use a separate validated MLX workflow on Apple Silicon.')
    cfg = json.loads(Path(args.config).read_text())
    cfg['revision'] = cfg['revision'] or model_info(cfg['model']).sha
    if args.out.exists() and any(args.out.iterdir()):
        raise SystemExit('Use a fresh run directory')
    args.out.mkdir(parents=True, exist_ok=True)
    set_seed(cfg['seed'])
    tokenizer = AutoTokenizer.from_pretrained(cfg['model'], revision=cfg['revision'], use_fast=True)
    if not tokenizer.is_fast:
        raise ValueError('Fast tokenizer required for offset-based masking')
    tokenizer.pad_token = tokenizer.pad_token or tokenizer.eos_token
    tokenizer.padding_side = 'right'
    data = {}
    hashes = {}
    mask_samples = []
    for split in ['train', 'validation']:
        path = args.data / (split+'.jsonl')
        rows = read_jsonl(path)
        if not rows:
            raise ValueError('Empty '+split+' split')
        for row in rows:
            validate(row, release=True)
        data[split] = [encode(row, tokenizer, cfg['max_length']) for row in rows]
        if split == 'train':
            picked = {0}
            for predicate in [lambda r: bool(r['tools']), lambda r: sum(m['role']=='user' for m in r['messages']) > 1]:
                candidate = next((i for i,r in enumerate(rows) if predicate(r)), None)
                if candidate is not None:
                    picked.add(candidate)
            for i in sorted(picked):
                mask_samples.append({'id':rows[i]['id'], 'supervised_text':tokenizer.decode([v for v in data[split][i]['labels'] if v != -100])})
        hashes[split] = sha(path.read_bytes())
    # No test-set access from training or checkpoint selection.
    sample = data['train'][0]
    (args.out / 'mask_inspection.txt').write_text(tokenizer.decode([v for v in sample['labels'] if v != -100]))
    (args.out / 'mask_samples.json').write_text(json.dumps(mask_samples,indent=2)+'\n')
    bf16 = torch.cuda.is_bf16_supported()
    targs, total_steps = training_kwargs(cfg, len(data['train']), args.out, args.smoke)
    targs.update(bf16=bf16, fp16=not bf16)
    # Check every setting before the slow model download, and report all problems at once.
    import transformers
    trainer_keys = ['model', 'args', 'train_dataset', 'eval_dataset', 'data_collator', 'callbacks']
    bad = unsupported_kwargs(targs, TrainingArguments) + unsupported_kwargs(dict.fromkeys(trainer_keys), Trainer)
    if bad:
        raise SystemExit(f'transformers {transformers.__version__} does not accept: {", ".join(bad)}. '
                         'Paste this line to Claude.')
    print(json.dumps({'train_rows': len(data['train']), 'optimizer_steps': total_steps,
                      'warmup_steps': targs['warmup_steps'], 'transformers': transformers.__version__}))
    dtype = torch.bfloat16 if bf16 else torch.float16
    kwargs = {'torch_dtype': dtype, 'device_map': {'': 0}, 'attn_implementation': 'sdpa', 'revision': cfg['revision']}
    if cfg['quantization'] == 'nf4':
        kwargs['quantization_config'] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',
                                                           bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=dtype)
    elif cfg['quantization'] != 'none':
        raise ValueError('quantization must be nf4 or none')
    model = AutoModelForCausalLM.from_pretrained(cfg['model'], **kwargs)
    model.config.use_cache = False
    if cfg['quantization'] == 'nf4':
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True,
                                                gradient_checkpointing_kwargs={'use_reentrant': False})
    model = get_peft_model(model, LoraConfig(r=cfg['lora_r'], lora_alpha=cfg['lora_alpha'],
                           lora_dropout=cfg['lora_dropout'], target_modules=cfg['target_modules'],
                           bias='none', task_type='CAUSAL_LM'))
    model.print_trainable_parameters()
    train_args = TrainingArguments(**targs)
    trainer = Trainer(model=model, args=train_args, train_dataset=data['train'], eval_dataset=data['validation'],
                      data_collator=partial(collate, pad_id=tokenizer.pad_token_id),
                      callbacks=[] if args.smoke else [EarlyStoppingCallback(early_stopping_patience=2)])
    (args.out / 'resolved_config.json').write_text(json.dumps(cfg, indent=2)+'\n')
    (args.out / 'environment.txt').write_text(subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True))
    (args.out / 'manifest.json').write_text(json.dumps({'data_sha256':hashes,'smoke_only':args.smoke,
        'chat_template_sha256':sha(tokenizer.chat_template), 'gpu':torch.cuda.get_device_name(0),
        'torch':torch.__version__, 'cuda':torch.version.cuda, 'transformers':transformers.__version__,
        'optimizer_steps':total_steps, 'warmup_steps':targs['warmup_steps']},indent=2)+'\n')
    trainer.train()
    trainer.save_model(str(args.out / 'adapter'))
    tokenizer.save_pretrained(args.out / 'adapter')
    (args.out / 'trainer_log.json').write_text(json.dumps(trainer.state.log_history,indent=2)+'\n')
    print(json.dumps({'peak_gpu_bytes':torch.cuda.max_memory_allocated(), 'smoke_only':args.smoke}))

if __name__ == '__main__':
    main()
