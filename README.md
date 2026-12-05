# Qwen 1.5B cybersecurity dataset starter

Prepared 16 November 2026. Target: **Qwen/Qwen2.5-1.5B-Instruct**, not an unspecified Qwen generation. Its model card declares Apache-2.0: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct.

Start with **1,000 reviewed examples total**, approximately 800 training / 100 validation / 100 test, separated by case family. If you require 1,000 actual training rows, plan around 1,250 reviewed rows and accept that family grouping changes exact counts. A 1.5B model can improve at bounded security tasks, but fine-tuning does not turn it into an expert or prove better reasoning. Training a small model on a large unverified cyber dump is a poor experiment: noise, memorized CVEs, and confident false positives can dominate.

Use SFT for durable behavior: explain a mechanism, identify evidence, compare secure/vulnerable code, propose a patch, specify a regression test, and admit missing information. Use RAG for current advisories, exact versions, technique descriptions, and citations. Keep permissions and tool execution policy in the Python application.

## What is actually delivered

- Fifteen-source catalog with direct links, sizes where established, licenses, formats, use decisions and limitations: `docs/SOURCE_CATALOG.md`.
- Twenty original representative conversations covering all ten categories: `data/examples20.jsonl`. Two have multi-turn follow-ups; two contain structured synthetic tool traces.
- Machine-readable schema and review instructions: `schema.json`, `docs/SCHEMA.md`.
- Five collectors, draft/review conversion, cleaning and grouped split pipeline: `scripts/`.
- LoRA/QLoRA config, training/masking and merge scripts, and an Ollama Modelfile.
- Evaluation plan, classification runner/scorer, and **public smoke fixtures**, not a validated untouched benchmark.
- Dependency-free unit/integration checks and a validation record in `results/`.

**Status:** seed examples pass structural screening; they remain unapproved AI-authored drafts with null quality scores and unresolved distribution-license decisions. No 1,000-example human-reviewed dataset, model training, performance improvement, or actual service scan is claimed. Python network downloads and CUDA training were unavailable in the preparation environment. Collector transformations were tested with fixtures; a live collection and two-step GPU smoke run remain necessary. This is a working starter kit, not a production certification.

## Recommended directory structure

```text
cyber_dataset_starter/
  README.md
  schema.json
  requirements-data.txt
  requirements-training.txt
  configs/
    qwen_1_5b_qlora.json
    Modelfile
    phase1_quotas.json
  data/
    examples20.jsonl
    lab_fixtures.json
    evaluation_smoke.jsonl
    raw/                 # generated: source bytes, records, download manifests
    briefs.jsonl         # authored after source inspection
    drafts.jsonl         # generated from briefs
    reviews.jsonl        # actual reviewer decisions
    reviewed.jsonl
    frozen_benchmarks.jsonl
    releases/v1/         # generated: train/validation/test and split manifest
  scripts/
    common.py
    collect.py
    curate.py
    preprocess.py
    tokenize_data.py
    train.py
    merge.py
    evaluate.py
    lab_fixtures.py
  docs/
    SOURCE_CATALOG.md
    SCHEMA.md
    EVALUATION.md
  tests/test_pipeline.py
  results/
  runs/                  # generated: resolved config, adapter, checkpoints, logs
```

Directories/files labeled generated or authored are not prefilled. An empty placeholder is not a dataset.

## First 1,000: collect candidates, then earn the labels

Use Python **3.11** for the proposed ML environment. The dependency-free utilities also ran on Python 3.14 during preparation. Install in a dedicated environment, outside an existing application's dependencies.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-data.txt
python -m unittest discover -s tests -v
python scripts/preprocess.py audit --input data/examples20.jsonl --out results/my_seed_audit
```

The following requests **1,000 source records** (not 1,000 ready conversations), plus 30 OWASP reference documents. Use fresh output directories. Each command reports its actual count. The HF collector downloads the underlying dataset before selecting a seeded subset; expect more download bytes than the 400 retained records.

```bash
python scripts/collect.py hf --limit 400 --out data/raw/trendyol
python scripts/collect.py attack --limit 200 --out data/raw/attack
python scripts/collect.py github --limit 200 --out data/raw/github
python scripts/collect.py nvd --limit 200 --start 2025-01-01 --end 2025-01-31 --out data/raw/nvd
python scripts/collect.py owasp --limit 30 --out data/raw/owasp
```

The date window is a reproducible starting selection, not a claim to current vulnerability coverage. NVD requests are paced conservatively; the optional `NVD_API_KEY` is read from the environment and never logged. GitHub calls use public endpoints without a token. The collector retains raw bytes and SHA-256 manifests; avoid repeatedly fetching the same source. Resolve service limits or schema changes before retrying. Preserve the notices fetched with sources and review the NVD terms before approving NVD-derived records.

The seed pool may not yield 1,000 acceptable examples. **Do not force it to.** Most raw reference records are evidence, not training pairs. Build 50 independently checked examples first, then 200, then 1,000. Sample more source material to fill gaps. Use this suggested final mix:

| Origin of accepted examples | Target |
|---|---:|
| Original explanations/reviews grounded in OWASP and technical references | 250 |
| Original isolated code/log/packet labs, including legitimate and secure controls | 250 |
| Reviewed and corrected Trendyol selections | 200 |
| ATT&CK-grounded behavior and evidence interpretation | 150 |
| GHSA-grounded package/remediation analysis | 100 |
| CVE/NVD evidence handling and uncertainty | 50 |
| **Total reviewed records** | **1,000** |

This mix is an experiment design, not an empirical optimum. Source categories overlap technical categories; assign one primary category per example. Use the following coverage quotas, with about 30% beginner, 50% intermediate, 20% advanced within the full set:

| Category | Count | Representative coverage |
|---|---:|---|
| Linux security | 130 | DAC/ACLs, directory permissions, processes, descriptors, capabilities, namespaces, listening sockets |
| Web security | 170 | SQLi, XSS, SSRF, IDOR, access control, context-specific fixes |
| Network security | 100 | TCP/TLS/DNS, packet evidence, firewall/routing ambiguity |
| Authentication/authorization | 110 | JWT verification, issuer/audience, sessions, tenant scope, revocation |
| Vulnerability analysis | 100 | Source-to-sink reasoning, integer/memory errors, affected-version uncertainty |
| Malware defense | 60 | Static behavior evidence, startup artifacts, defensive reverse engineering, uncertain attribution |
| Cryptography | 80 | Password hashing, AEAD nonces/tags, key management, misuse rather than inventing ciphers |
| Secure coding | 110 | Patch correctness, path races, subprocess arguments, negative regression cases |
| Incident response | 90 | Log timelines, corroboration, incomplete evidence, benign admin controls |
| AI security | 50 | Prompt injection, retrieval trust, tool permissions, alignment vs capability, evaluation contamination |
| **Total** | **1,000** | |

Within code-review cases include both vulnerable and secure implementations, plus genuinely unjudgeable snippets. Suggested distribution is 40% vulnerable, 40% secure under stated assumptions, 20% insufficient context. This is a training balance, not deployment prevalence. Include at least 100 multi-turn examples and 80 tool traces; these are overlapping quotas, not extra rows. Keep most answers concise enough for a 2,048-token conversation, and reserve longer examples for a measured need.

For each case, write a brief from inspected evidence (`docs/SCHEMA.md`), attach exact record hashes, and apply real review decisions. An authoring request should specify one learning objective, exact input evidence, expected conclusion, scope limits, remediation, and a test. Ask for an externally checkable explanation, not unverifiable private chain-of-thought. Never instruct a generator to invent tool results or citations. Use actual synthetic fixture outputs or label the trace as a proposal.

A reviewer checks every phase-1 example: correctness; enough context; no unsupported exploit/compromise claim; practical patch; negative as well as positive tests; preserved provenance and rights; clean synthetic identifiers; correct tool arguments; and related-case leakage keys. The release gate is deliberately strict because the requested phase is **manually reviewed**.

```bash
python scripts/curate.py from-briefs --briefs data/briefs.jsonl \
  --records data/raw/trendyol/records.jsonl data/raw/attack/records.jsonl \
            data/raw/github/records.jsonl data/raw/nvd/records.jsonl data/raw/owasp/records.jsonl \
  --out data/drafts.jsonl
python scripts/curate.py review --drafts data/drafts.jsonl \
  --reviews data/reviews.jsonl --out data/reviewed.jsonl
python scripts/preprocess.py audit --input data/reviewed.jsonl --out results/reviewed_audit
python scripts/preprocess.py release --input data/reviewed.jsonl \
  --benchmarks data/frozen_benchmarks.jsonl --out data/releases/v1
```

Before the release command, create and freeze the benchmark exclusion manifest described in `docs/EVALUATION.md`. It must be nonempty and list the evaluation questions/families you intend to keep separate. A release requires approved review, licensed records, pinned provenance and reproducible fixture traces. Reports explain exclusions without printing sensitive raw content. Inspect the achieved split sizes and category balance. Inspect exact/near-duplicate quarantines too; automatic heuristics can discard meaningful variants.

## Qwen LoRA / QLoRA preparation

Training uses Hugging Face weights, **not** an Ollama GGUF. LoRA updates small adapter matrices while freezing the base. QLoRA additionally keeps the base in 4-bit form during training; gradients still update adapters. The script uses NF4 plus double quantization and computes in BF16 when the GPU supports it, otherwise FP16. [PEFT quantization guidance](https://huggingface.co/docs/peft/developer_guides/quantization).

Use the model's actual `apply_chat_template`, including its tools parameter. The script supervises only assistant spans and masks system/user/tool-result/padding tokens with `-100`; it also supervises the assistant's emitted tool calls. It uses offsets and asserts consistent template prefixes rather than assuming generic ChatML delimiters. It does not depend on an assistant mask that this particular template might not implement. Inspect `mask_inspection.txt`, especially a tool trace, before trusting a run. [Chat template guidance](https://huggingface.co/docs/transformers/chat_templating).

Start at **2,048 tokens** with no packing or truncation. Measure token-length percentiles first. Long conversations fail with their ID and length, so you can shorten them without cutting off the secure patch or answer. Increase to 4,096 only if useful case context requires it and measured memory permits. This target is a training choice, not Qwen's maximum context window. Padding never becomes an assistant target.

| Setting | Starting value / trade-off |
|---|---|
| Adapter rank / alpha / dropout | 16 / 32 / 0.05; compare rank 8 only if cost or overfitting warrants it |
| Targets | q/k/v/o and gate/up/down projections; attention-only adapters are cheaper but less flexible |
| Learning rate | 1e-4; compare 5e-5 on validation, not the test set |
| Epochs | At most 2 initially; one pass may suffice |
| Batch | 1 per GPU × 16 accumulation = 16 examples per optimizer step on one GPU |
| Optimizer | AdamW over adapters; ordinary torch optimizer keeps dependency behavior simpler |
| Schedule | Cosine, warmup 3%, weight decay 0.01, gradient clipping 1.0 |
| Checkpointing | Gradient checkpointing; validation/save every 25 optimizer steps; retain 2 checkpoints |
| Selection | Validation loss is a diagnostic; combine with task metrics. Early stopping after 2 unimproved evaluations |
| Seeds | Start 42; use 17 and 73 for promising runs, reporting spread rather than one best seed |

At 800 training rows and batch 16, expect about 50 optimizer steps per epoch, with exact count affected by batching. Hyperparameters are **starting proposals, not measured optimal values**. Training loss falling while validation loss or false positives rise is evidence to stop. Memorization can still occur even when validation loss improves if cases leak. Check general coding and instruction following for forgetting.

Memory planning estimates, not measurements: 1.5B weights alone are around 3 GB at 16 bits and 0.75 GB at 4 bits, before quantization scales, unquantized layers, activations, adapters, gradients, optimizer state and runtime overhead. A **16 GB CUDA GPU** is a comfortable target for this conservative 1.5B/2k QLoRA setup; 8 GB may work with adjustments, but only a smoke run can establish peak memory. Allow 16 GB host RAM and roughly 15–25 GB free disk for model caches/checkpoints/merge outputs. CPU float32 merging can need substantially more RAM than inference because base weights and temporary tensors coexist.

If using an **8 GB M1 Mac**, use it for curation and quantized Ollama inference; prefer a separate CUDA training machine for this specific script. Apple MLX is a different workflow requiring its own validated environment. This is not a claim that all current bitsandbytes releases lack Apple support.

```bash
python -m pip install -r requirements-training.txt
python -m pip check
python scripts/train.py --data data/releases/v1 --out runs/smoke --smoke
# Inspect loss, masks and peak memory before the full experiment.
python scripts/train.py --data data/releases/v1 --out runs/qwen-sft-seed42
```

The provided package versions exist and form a proposed pinned baseline; their combination was not installed/GPU-tested here. Choose the torch build matching the machine's CUDA driver. The script resolves a null model revision to a commit and saves it, the chat-template hash, data hashes, package freeze, hardware info, and logs. For later runs, set that exact revision in the config; otherwise a future upstream change can alter the experiment. Archive a complete lock/container after the successful smoke run.

## Export and Ollama

Evaluate the HF base and adapter before conversion. Reload the **same unquantized base revision**, merge the adapter, save tokenizer/config, convert to GGUF, then quantize. Do not train a GGUF, merge an adapter into unrelated weights, or assume a generic adapter import supports your Qwen architecture.

```bash
python scripts/merge.py --run runs/qwen-sft-seed42 --out runs/merged
# Obtain llama.cpp from its official repository and pin a tested commit.
git clone https://github.com/ggml-org/llama.cpp.git
# Record: git -C llama.cpp rev-parse HEAD
python -m pip install -r llama.cpp/requirements.txt
python llama.cpp/convert_hf_to_gguf.py runs/merged --outfile cyber-qwen-f16.gguf --outtype f16
cmake -S llama.cpp -B llama.cpp/build
cmake --build llama.cpp/build --config Release -j 2
./llama.cpp/build/bin/llama-quantize cyber-qwen-f16.gguf cyber-qwen-q8_0.gguf Q8_0
cp configs/Modelfile ./Modelfile
ollama create cyber-qwen -f Modelfile
ollama run cyber-qwen
```

Use `Q4_K_M` instead of Q8_0 if memory requires it, then re-evaluate. Confirm binary paths and converter options at the pinned llama.cpp commit; current upstream can change. [Official converter](https://github.com/ggml-org/llama.cpp/blob/master/convert_hf_to_gguf.py), [Ollama import documentation](https://docs.ollama.com/import).

Keep the same system prompt at inference, supplied in the request. The Modelfile relies on imported Qwen template metadata: inspect `ollama show cyber-qwen --modelfile` and test ordinary multi-turn and tool-call rendering. Do not silently compare different templates or a base Q4 model against a fine-tuned Q8 model. Export and evaluate an unmodified base GGUF through the same path. Conversion and quantization can cause regressions, even when the HF adapter improved validation.

## Expansion gates

**Phase 1:** 1,000 actually reviewed examples; freeze sources, families and tests; establish base, base+RAG, SFT, SFT+RAG. Do not claim statistical certainty from 100 test cases across ten domains.

**Phase 2:** 5,000–10,000 examples only after phase 1 shows a useful validation gain without important regressions. Automate schema/secret/hash/dedup/test checks; manually review every high-risk/ambiguous case plus a stratified sample of at least 10–20% per source/category/generation batch. If sampling reveals material errors, expand review for that batch or reject it. These rates are planning choices, not a reliability guarantee. Keep positive/negative/uncertain coverage and source diversity. Replace quadratic dedup with scalable candidate search plus exact verification.

**Phase 3:** expand in measured increments, run ablations by source and category, and track a learning curve. Keep more data only when validation results justify it; evaluate the final chosen system once on the frozen test. When a test informs further development, retire it to development data and create a fresh protected test. More low-quality synthetic rows are not progress.
