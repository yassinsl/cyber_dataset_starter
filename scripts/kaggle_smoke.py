"""Kaggle GPU smoke test for the Qwen2.5-1.5B QLoRA pipeline.

PURPOSE: prove the TRAINING MECHANICS only -- 4-bit load, LoRA attach, the kit's
real assistant-only masking (tokenize_data.encode), two optimizer steps, and peak
GPU memory. It deliberately runs on UNREVIEWED draft seed examples and BYPASSES
the release gate, so it is NOT a training result and yields no usable model.
The real run uses scripts/train.py on reviewed, release-gated data.
Run on a Kaggle GPU notebook (T4), internet ON. Read-only /kaggle/input is fine;
this script writes nothing.
"""
import json
import sys
from pathlib import Path
import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tokenize_data import encode, collate  # the kit's real masking code

ROOT = HERE.parent
CFG = json.loads((ROOT / "configs/qwen_1_5b_qlora.json").read_text())
SEED = ROOT / "data/examples20.jsonl"
N_ROWS = 6
MICRO_BATCH = 2
STEPS = 2


def main():
    if not torch.cuda.is_available():
        raise SystemExit("No CUDA. Run this on a Kaggle GPU notebook (T4), not CPU or a Mac.")
    from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig, set_seed
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

    set_seed(CFG["seed"])
    tok = AutoTokenizer.from_pretrained(CFG["model"], use_fast=True)
    tok.pad_token = tok.pad_token or tok.eos_token
    tok.padding_side = "right"

    rows = [json.loads(ln) for ln in SEED.read_text().splitlines() if ln.strip()][:N_ROWS]
    batch = [encode(r, tok, CFG["max_length"]) for r in rows]  # real assistant-only mask

    supervised = tok.decode([t for t in batch[0]["labels"] if t != -100])
    print("=== SUPERVISED SPAN, example 0 (only this should be learned) ===")
    print(supervised[:600])
    print("=== end span ===\n")

    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    qconf = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                               bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=dtype)
    model = AutoModelForCausalLM.from_pretrained(
        CFG["model"], quantization_config=qconf, torch_dtype=dtype,
        device_map={"": 0}, attn_implementation="sdpa")
    model.config.use_cache = False
    model = prepare_model_for_kbit_training(
        model, use_gradient_checkpointing=True,
        gradient_checkpointing_kwargs={"use_reentrant": False})
    model = get_peft_model(model, LoraConfig(
        r=CFG["lora_r"], lora_alpha=CFG["lora_alpha"], lora_dropout=CFG["lora_dropout"],
        target_modules=CFG["target_modules"], bias="none", task_type="CAUSAL_LM"))
    model.print_trainable_parameters()

    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                            lr=CFG["learning_rate"])
    model.train()
    for step in range(STEPS):
        b = collate(batch[:MICRO_BATCH], pad_id=tok.pad_token_id)
        b = {k: v.to(0) for k, v in b.items()}
        out = model(**b)
        out.loss.backward()
        opt.step()
        opt.zero_grad()
        print(f"step {step}: loss={out.loss.item():.4f}")

    print(json.dumps({
        "peak_gpu_bytes": torch.cuda.max_memory_allocated(),
        "peak_gpu_GB": round(torch.cuda.max_memory_allocated() / 1e9, 2),
        "smoke_only": True,
        "is_training_result": False,
    }))
    print("\nMechanics OK. This is a smoke test, not a model. Build reviewed data next.")


if __name__ == "__main__":
    main()
