# Kaggle pilot run (v0.1): step by step

What you have: 30 approved examples, released into `data/releases/v1`:
train 24, validation 3, test 3 (`training_ready: true`).
The 10 held-out questions (`data/heldout_questions.jsonl`) come from documents that no training example uses.

The upload copy is `~/vibeguard/kaggle_upload/cyber_dataset_starter`: the whole project without `.venv`,
the raw downloads, and `__pycache__`. It is about 5 MB.

---

## Step 1. Upload the data (on kaggle.com)

The easiest way is from inside your notebook:
1. In the notebook's right panel, click **Add Input**, then **Upload**, then the **File** tab ("Drag & drop files to upload").
2. Drag in **one file**: `~/vibeguard/kaggle_upload/cyber_dataset_starter.zip` (1.3 MB).
3. Title: `cyber-dataset-v1`. Keep it **Private**. Click **Create** and wait until it is attached.

Another way: open your old `cyber-dataset-starter` dataset, click **New Version**, remove the old files, and add the same zip.
Either way, attach **only one** project copy to the notebook. With two copies, Cell 1 stops.

## Step 2. Set up the notebook

Open your notebook (or a new one). In the right-hand panel:
- **Accelerator:** GPU T4 (or P100).
- **Internet:** ON. The script downloads Qwen from Hugging Face.
- **Input:** `cyber-dataset-starter`. If it shows an update icon, update it to the newest version.

## Step 3. Run these cells in order

### Cell 1: copy the project to a folder Kaggle lets you write to
Kaggle's input folder is read-only, so we copy it. This cell finds the project wherever Kaggle put it.
If Kaggle kept the zip as a zip, the cell unpacks it first.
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
assert len(hits) == 1, 'Expected exactly one project copy. Attach only one dataset with the project.'
shutil.copytree(os.path.dirname(os.path.dirname(hits[0])), '/kaggle/working/proj', dirs_exist_ok=True)
%cd /kaggle/working/proj
!cat data/releases/v1/report.json
```
**Check:** the last lines show `"train": 24, "validation": 3, "test": 3`. If it says "No such file",
the notebook still has the old dataset version, so go back to Step 2 and update the input.

### Cell 2: make sure the libraries are there, then print their versions
This keeps Kaggle's own versions. On 2026-11-18 those were torch 2.11 (CUDA 13), transformers 5.20, peft 0.21 and bitsandbytes 0.50.
`train.py` works with transformers 5. Don't downgrade, because older bitsandbytes may not support CUDA 13.
```python
!pip install -q bitsandbytes peft
!python -c "import torch, transformers, peft, accelerate, bitsandbytes as b; print('torch', torch.__version__, '| transformers', transformers.__version__, '| peft', peft.__version__, '| accelerate', accelerate.__version__, '| bnb', b.__version__, '|', torch.cuda.get_device_name(0))"
```
**Check:** it prints a GPU name (for example Tesla T4). If you get an import error, paste it to Claude.

**If a training run failed:** `train.py` refuses a run folder that isn't empty, so delete the half-finished one before you run Cell 3 again:
```python
!rm -rf /kaggle/working/runs/pilot-seed42
```

### Cell 3: train the pilot (about 5 to 15 minutes)
```python
!CUDA_VISIBLE_DEVICES=0 python scripts/train.py --config configs/qwen_1_5b_qlora_pilot.json --data data/releases/v1 --out /kaggle/working/runs/pilot-seed42
```
First it prints a line like `{"train_rows": 24, "optimizer_steps": 18, "warmup_steps": 1, "transformers": "5.20.2"}`.
If it stops with `transformers ... does not accept: ...`, paste that line to Claude. It lists every setting the library rejects at once.
The warning "`torch_dtype` is deprecated" is harmless.

What it does: 24 rows, 4 rows per update, 3 passes over the data, which makes 18 small learning steps.
Every 3 steps it measures the loss on the 3 validation rows, and it never looks at the test rows.
`CUDA_VISIBLE_DEVICES=0` makes it use one GPU, because using two breaks the 4-bit model.

### Cell 4: the three health checks
```python
import json, os
run = '/kaggle/working/runs/pilot-seed42'
if not os.path.exists(run + '/trainer_log.json'):
    print('Training did not finish: trainer_log.json is written only at the end of a successful Cell 3.')
    print('Files in the run folder:', sorted(os.listdir(run)) if os.path.isdir(run) else 'the folder does not exist (Cell 3 has not run)')
    raise SystemExit('Scroll to the output of Cell 3, copy its last 30 lines, and paste them to Claude.')
for e in json.load(open(run + '/trainer_log.json')):
    if 'loss' in e:      print('step', e['step'], 'train loss', round(e['loss'], 3))
    if 'eval_loss' in e: print('step', e['step'], '   eval loss', round(e['eval_loss'], 3))
print('\n--- mask check: this must be ONLY assistant answers, no system prompt, no questions ---')
print(open(run + '/mask_inspection.txt').read()[:1500])
```
**Check:**
1. Train loss goes down.
2. Eval loss goes down or stays flat, and does not keep climbing.
3. The mask text is only an answer, with no "You are..." system text and no question.

Also note the `peak_gpu_bytes` number that Cell 3 printed at the end.

### Cell 5: blind comparison (about 10 to 20 minutes)
```python
!CUDA_VISIBLE_DEVICES=0 python scripts/kaggle_compare.py run --run /kaggle/working/runs/pilot-seed42 --test data/releases/v1/test.jsonl --questions data/heldout_questions.jsonl --out /kaggle/working/compare
```
This asks 13 questions (3 test plus 10 held-out) to the base model (adapter OFF) and to your fine-tuned model (adapter ON).

*(2026-11-20: the default is now 2048 new tokens, up from 512. At 512, 16 of the 26 v0.1 answers were cut off.)*
Each answer's token count and a `truncated` flag go into `compare_key.json`. The exact settings go into `run_manifest.json`.
For v0.2, add the paired questions: `--questions data/heldout_questions.jsonl data/heldout_paired.jsonl`.

### Phase 1 re-run: the v0.1 adapter at 2048 tokens (inference only, no training)
The adapter is inside the project (`results/pilot_v0.1/runs/pilot-seed42`), so Cell 1 copies it. You don't need to train again.
Run Cell 1 and Cell 2, then:
```python
!CUDA_VISIBLE_DEVICES=0 python scripts/kaggle_compare.py run --run results/pilot_v0.1/runs/pilot-seed42 --test data/releases/v1/test.jsonl --questions data/heldout_questions.jsonl data/heldout_paired.jsonl --out /kaggle/working/compare_2048
!cat /kaggle/working/compare_2048/run_manifest.json
!cd /kaggle/working && zip -qr compare_2048.zip compare_2048 && ls -lh compare_2048.zip
```
It answers 27 questions twice (about 30 to 50 minutes on a T4). Download `compare_2048.zip` and unzip it into `results/pilot_v0.1/compare_2048/`.
Score it blind like before, then fill in the WINNER and VERDICT lines. Open the key only after that.

### Cell 6: pack the results to download
Checkpoints are left out because they are big and you don't need them. The adapter is only tens of MB.
```python
!cd /kaggle/working && zip -qr pilot_outputs.zip runs/pilot-seed42/adapter runs/pilot-seed42/*.json runs/pilot-seed42/*.txt compare && ls -lh pilot_outputs.zip
```
Download `pilot_outputs.zip` from the **Output** panel, at `/kaggle/working`.

---

## Step 4. Score on your Mac (you judge, blind)

1. Unzip it into `cyber_dataset_starter/results/pilot_v0.1/`.
2. Open `results/pilot_v0.1/compare/compare.md`. **Do not open `compare_key.json` yet.**
   For each question, open the source link, read Answer A and Answer B, and fill in:
   ```
   WINNER: A        (or B, or tie)
   WHY: one line
   ```
   Judge each answer on these questions:
   - Is it correct?
   - Is it grounded (no invented facts)?
   - Does it admit missing information?
   - Is it free of attack how-to?
   - Is it concise?
3. Count the result (in the `dataset review` terminal tab):
   ```bash
   python scripts/kaggle_compare.py tally --out results/pilot_v0.1/compare
   ```
4. Only now open `compare_key.json` if you want to see which answer was which.

With 13 questions this shows a direction, not a measurement. Expect mostly format and tone changes
(mechanism, then fix, then test; more "I need more information"), not new knowledge.
A tie is still a valid result: it means the dataset needs to grow.

## Don't
- Don't run `--smoke`.
- Don't merge the adapter or convert it to GGUF yet.
- Don't train on the held-out questions.
