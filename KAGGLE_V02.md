# Kaggle run v0.2: step by step

Part 2 of Phase 2: train v0.2 on release v2 (approved by Yassin 2026-12-04). Uploaded by Yassin as the Private dataset
`cyber-dataset-v2` (from `~/vibeguard/kaggle_upload/cyber_dataset_v2.zip`, sha256 `865862ed4f23…`), attached to the new
notebook `Cyber_agent_v2`. The v0.1 guide is `KAGGLE_PILOT.md`.

**Settings (Session options, right panel):** Accelerator **GPU T4** (or P100), Internet **ON** (Qwen downloads from Hugging Face),
Input: **only** `cyber-dataset-v2`.

## The v0.2 config (draft by Claude, for your review)

`configs/qwen_1_5b_qlora_v02.json` (sha256 `8fce572128c77f83181c15a09aa555799fec1d3232993a167e5505956e7ddde4`). Cell 3 writes the same bytes on Kaggle.

| Setting | v0.1 pilot | v0.2 | Why |
|---|---|---|---|
| Model, revision, 4-bit, LoRA r16 / alpha 32, learning rate 0.0001, seed 42, max length 2048 | same | same | only the data changes, so the result says something about the data |
| Rows per step (1 row × 4 accumulated) | 4 | 4 | same |
| Passes over the data (epochs) | 3 | 3 | same |
| Training steps | 18 | **126** | 165 rows ÷ 4 = 42 steps per pass, × 3 |
| Warmup steps | 1 | 4 | 3% of the steps, as before |
| Validation check every | 3 steps | **10 steps** (12 checks) | 3 would mean 42 slow checks; 10 still gives a clear curve |
| Early stop | after 2 checks without improvement | same | `train.py` keeps the best checkpoint |

If you want a setting changed, tell Claude **before** Cell 4. Running Cell 4 starts training with these settings.

## Cell 1: copy the project and check the upload
```python
import glob, os, shutil, zipfile
hits = glob.glob('/kaggle/input/**/scripts/train.py', recursive=True)
if not hits:  # Kaggle kept the upload as a .zip: unpack it
    zips = glob.glob('/kaggle/input/**/*.zip', recursive=True)
    print('zip files found:', zips)
    assert len(zips) == 1, 'Expected one uploaded zip. Check the Input panel.'
    zipfile.ZipFile(zips[0]).extractall('/kaggle/working/unzipped')
    hits = glob.glob('/kaggle/working/unzipped/**/scripts/train.py', recursive=True)
print(hits)
assert len(hits) == 1, 'Expected exactly one project copy. Attach only cyber-dataset-v2.'
shutil.copytree(os.path.dirname(os.path.dirname(hits[0])), '/kaggle/working/proj', dirs_exist_ok=True)
%cd /kaggle/working/proj
!sha256sum -c --quiet SHA256SUMS && echo "ALL 32 FILES OK"
!cat data/releases/v2/report.json
```
**Check:** `ALL 32 FILES OK`, then `"train": 165, "validation": 21, "test": 14`.

## Cell 2: libraries
```python
!pip install -q bitsandbytes peft
!python -c "import torch, transformers, peft, accelerate, bitsandbytes as b; print('torch', torch.__version__, '| transformers', transformers.__version__, '| peft', peft.__version__, '| accelerate', accelerate.__version__, '| bnb', b.__version__, '|', torch.cuda.get_device_name(0))"
```
**Check:** it prints a GPU name (for example Tesla T4).

## Cell 3: write the v0.2 config
```python
import hashlib
from pathlib import Path
CONFIG = r'''{
  "_note": "v0.2 config, drafted by Claude on 2026-12-05 for release v2 (165 train rows); pending Yassin's review. Same model, revision, LoRA, learning rate, batch and epochs as the v0.1 pilot, so only the data changes. eval_steps 10 instead of 3, because 165 rows give 42 steps per epoch.",
  "model": "Qwen/Qwen2.5-1.5B-Instruct",
  "revision": "989aa7980e4cf806f80c7fef2b1adb7bc71aa306",
  "seed": 42,
  "max_length": 2048,
  "quantization": "nf4",
  "lora_r": 16,
  "lora_alpha": 32,
  "lora_dropout": 0.05,
  "target_modules": ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
  "learning_rate": 0.0001,
  "epochs": 3,
  "micro_batch_size": 1,
  "gradient_accumulation_steps": 4,
  "warmup_ratio": 0.03,
  "weight_decay": 0.01,
  "max_grad_norm": 1.0,
  "eval_steps": 10
}
'''
p = Path('configs/qwen_1_5b_qlora_v02.json')
p.write_text(CONFIG)
print('config sha256:', hashlib.sha256(p.read_bytes()).hexdigest())
```
**Check:** it prints `config sha256: 8fce572128c77f83181c15a09aa555799fec1d3232993a167e5505956e7ddde4`. Any other value: stop and tell Claude.

## Cell 4: train v0.2 (estimate: about 20 to 45 minutes)
```python
!CUDA_VISIBLE_DEVICES=0 python scripts/train.py --config configs/qwen_1_5b_qlora_v02.json --data data/releases/v2 --out /kaggle/working/runs/v02-seed42
```
First line: `{"train_rows": 165, "optimizer_steps": 126, "warmup_steps": 4, ...}`. It never reads the test split or the held-out questions.
The time is an estimate from v0.1 (8.5 s per step), plus the model download and 12 validation checks. Early stopping can end it sooner.
If it fails, paste the last 30 lines to Claude. Before a retry, run `!rm -rf /kaggle/working/runs/v02-seed42` (train.py refuses a folder that isn't empty).

## Cell 5: the health checks
```python
import json, os
run = '/kaggle/working/runs/v02-seed42'
if not os.path.exists(run + '/trainer_log.json'):
    print('Training did not finish: trainer_log.json is written only at the end of a successful Cell 4.')
    print('Files in the run folder:', sorted(os.listdir(run)) if os.path.isdir(run) else 'the folder does not exist (Cell 4 has not run)')
    raise SystemExit('Scroll to the output of Cell 4, copy its last 30 lines, and paste them to Claude.')
for e in json.load(open(run + '/trainer_log.json')):
    if 'loss' in e:          print('step', e['step'], 'train loss', round(e['loss'], 3))
    if 'eval_loss' in e:     print('step', e['step'], '   eval loss', round(e['eval_loss'], 3))
    if 'train_runtime' in e: print('runtime', round(e['train_runtime']), 's | last step', e['step'], 'of 126')
print('\n--- mask check: this must be ONLY assistant answers, no system prompt, no questions ---')
print(open(run + '/mask_inspection.txt').read()[:1500])
```
**Check:** 1. train loss goes down; 2. eval loss goes down or flattens, and doesn't keep climbing; 3. the mask text is only an answer.
Paste the whole output to Claude.

## Cell 6: save the results right away
Files in `/kaggle/working` are lost when the session ends, so download them now.
```python
!cd /kaggle/working && zip -qr v02_outputs.zip runs/v02-seed42/adapter runs/v02-seed42/*.json runs/v02-seed42/*.txt && ls -lh v02_outputs.zip
```
Download `v02_outputs.zip` from the **Output** panel and unzip it into `cyber_dataset_starter/results/v0.2/`.

---

## Part 3, only after your yes: the blind compare (estimate: 1.5 to 2.5 hours)
Same session, after Cell 6. 78 questions (14 test + 64 held-out), each answered by the base model and by v0.2.
```python
!CUDA_VISIBLE_DEVICES=0 python scripts/kaggle_compare.py run --run /kaggle/working/runs/v02-seed42 --test data/releases/v2/test.jsonl --questions data/heldout_questions.jsonl data/heldout_paired.jsonl --out /kaggle/working/compare_v02
!cat /kaggle/working/compare_v02/run_manifest.json
!cd /kaggle/working && zip -qr compare_v02.zip compare_v02 && ls -lh compare_v02.zip
```
Download `compare_v02.zip` and unzip it into `results/v0.2/compare_v02/`. That folder holds `compare_key.json`:
**nobody opens it until the scoring is finished**, and Claude never opens it. The time is an estimate from v0.1 (27 questions in 30 to 50 minutes).

## Don't
- Don't attach the old datasets (`cyber-dataset-v1`, `xcyber-dataset-v1`, `cyber-dataset-starter`).
- Don't run `--smoke`, don't merge the adapter, don't convert to GGUF.
- Don't train on the test split or the held-out questions.
