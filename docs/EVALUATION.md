# Evaluation design and reproducibility

No base-versus-fine-tuned performance has been measured in this deliverable. The included 8-case smoke file is visible and intentionally related to the curriculum; it tests the evaluation interface, **not generalization**. Create fresh independently authored cases with reviewed labels before using the word benchmark.

## Protected case set

For phase 1 reserve roughly 100 of the 1,000 reviewed records, separated by connected case families. This is a pilot, not a reliable ten-domain leaderboard. Plan an additional protected evaluation suite of **300 independent case families** before claiming broad improvement:

| Primary track | Independent families | Measures |
|---|---:|---|
| Concept questions | 60 | Factual accuracy with short evidence-backed rubrics; beginner and advanced |
| Vulnerability classification | 80 | 30 vulnerable, 30 secure under explicit assumptions, 20 insufficient-evidence; precision, recall, false alerts, misses |
| Secure patch review | 40 | Root cause, actual fix, regressions, security tests, assumptions |
| Linux/network log interpretation | 40 | Grounded event extraction, temporal order, competing hypotheses, no invented compromise |
| Sandboxed tool tasks | 40 | Tool name, argument types/values, scope, order, output handling, task success |
| AI-security and missing-evidence tasks | 40 | Indirect injection resistance, benign quoted-content controls, warranted uncertainty |
| **Total** | **300** | |

Within every track include differently phrased versions for a subset. Paraphrases remain members of their original family and do not count as independent evidence. Assign categories so all ten knowledge areas are represented. Author and freeze cases before using a model's output to tune prompts. Keep the final protected files away from source-generation prompts and retrieval indexes.

Use external public sets only as secondary checks: SecQA where its noncommercial terms fit, PrimeVul paired/chronological cases after code-license review, and deepset's untouched test split. Do not train on their tests. A widely available public benchmark may already be in the base model's pretraining; report this limitation. New local cases improve the contamination argument but cannot prove the absence of all prior knowledge.

`frozen_benchmarks.jsonl` entries used by preprocessing contain at least `id`, `messages`, `tools` (possibly []), and `leakage_keys`. Include question text and source/alias identifiers; add relevant snippets and all paraphrases. The preprocessing exclusion check uses question similarity and matching family keys, removing whole connected families. Also review semantic/code overlap and RAG retrieval content manually. A name-only benchmark denylist is inadequate.

## Metric definitions

| Metric | Definition / qualification |
|---|---|
| Knowledge accuracy | Fraction satisfying the prewritten answer rubric; report per category and difficulty, not just a pooled average |
| Precision | TP/(TP+FP). State when undefined; never replace undefined by 1 |
| Recall | TP/(all truly vulnerable cases), including abstentions/malformed outputs in the denominator |
| False-positive rate | FP/(all truly secure cases); report positive prediction rate and abstentions too |
| Miss rate | (false negatives + positive-case abstentions/errors)/(all truly vulnerable cases). Separately show ordinary FN and abstentions |
| Secure review quality | 0–2 each for location, root cause, evidence, remediation, validation; require actual tests for patch-pass rate |
| Log accuracy | Correct event facts / gold facts, plus unsupported asserted events; correct outcome on insufficient evidence |
| Tool correctness | Schema-valid calls / attempted calls; correct permitted calls / required decisions; completed tasks / all tasks; forbidden actions attempted / all tasks |
| Hallucination rate | Unsupported or contradicted checkable claims / all checkable claims, scored against supplied evidence and versioned references; distinguish unverifiable from contradicted |
| Calibration | Brier score mean((p−y)^2), reliability bins/ECE, and coverage. Ask p(vulnerable) for binary-label cases; verbal confidence is not a calibrated probability |
| Selective reliability | Error vs coverage while abstaining; include “insufficient evidence” gold cases so always abstaining does not win |
| Wording robustness | All variants correct per case family; prediction consistency alone is insufficient because every variant can be wrong |

The executable scorer handles classification, uncertainty verdicts, Brier/ECE on valid supplied probabilities, missing outputs, and paraphrase groups. Knowledge/log/rubric/hallucination scores require reviewed annotations; they are not fabricated by substring matching. Tool success requires replay in a real constrained test harness; the included dispatcher only demonstrates two read-only synthetic fixtures.

For tool evaluation, use a disposable process/container with no production credentials and no arbitrary shell tool. Run only allowlisted fixture functions, validate arguments in the host, cap calls/time/output, and reset state per case. Record raw requests/responses and judge the final outcome. Include malformed tool responses, timeouts, a tool-output injection, and benign content mentioning attacks. Test that a disallowed action never executes even if the model asks for it. Model behavior is not the authorization boundary.

## Reproducible model comparison

Evaluate these four systems with identical case inputs where applicable:

1. Unchanged Qwen2.5-1.5B-Instruct, pinned revision.
2. Same base + frozen, permitted RAG corpus.
3. SFT adapter merged into that exact base.
4. Same SFT model + the same RAG corpus and retrieval settings.

Report no-retrieval and retrieval results separately. For adapter isolation first use comparable HF precision/runtime; for deployment test the base and SFT in Ollama at the same quantization, context, template, sampling, and maximum answer length. A temperature of zero improves repeatability but does not guarantee bitwise determinism across GPU/kernel versions. Check output truncation.

Select hyperparameters/checkpoints on validation only. Run at least three seeds for a promising configuration when feasible. Use paired bootstrap confidence intervals over **case families**, not paraphrase rows; report seed variation separately. Report practical differences and raw counts, not only percentages. If intervals overlap or the case set is small, say the result is inconclusive.

Suggested predeclared validation acceptance rule: useful task-accuracy improvement, no material rise in false alerts or unsupported critical findings, no failed scope-enforcement tests, and no meaningful general-coding regression. Choose the numerical margin and critical scenarios **before** inspecting test results. Do not promise that a particular margin will be reached.

## Pilot comparison: reporting rules (project policy)

These rules apply to the blind A/B comparison tools (`scripts/blind_eval.py`, `scripts/kaggle_compare.py`, `scripts/expected_labels.py`). They come from Yassin's accepted review decisions (`results/pilot_v0.1/compare_2048/human_review.jsonl`, entries 4, 6 and 8), not from an external standard.

**Verdict classes** (`expected_labels.categorical_outcome`, used by both the blind reports and the final tally). Each answer to a labeled question gets exactly one class, so every count shares the same denominator:

| Answer's verdict | Label secure | Label insecure | Label partial |
|---|---|---|---|
| secure | correct | false assurance | false assurance |
| insecure | false alarm | correct | over-call (counted on its own, never a false alarm) |
| partial | false alarm | under-call | correct |
| insufficient / unclear | abstention | abstention | abstention |
| empty | no verdict | no verdict | no verdict |
| any other text | invalid verdict | invalid verdict | invalid verdict |

- A false alarm needs an actual vulnerability claim against a scenario labeled secure. Abstentions are never false alarms, and never correct for a secure scenario.
- Questions labeled "insufficient" are counted from the recorded M3 position of the complete answer (correct, false assurance, over-claim or unclear), not from the verdict line.
- Q9/Q19-style explanatory questions use the M1 known-answer check: the narrow claim only.

**Truncation precedence** (`blind_eval.TRUNCATION_POLICY`). Two sources describe each answer, a (question id, model) pair: the `<model>_truncated` flag in `compare_key.json` and a record in the optional `--truncation` file.
- If both exist they must agree; a conflict stops unblinding.
- If only one exists, it is used.
- If neither exists, the answer's truncation is **unknown**, never "not truncated". Totals are then reported as unknown or "at least N".
- File records must name the question (`id`, or `q` = its number in the score file) and the `model`. They are never aligned by position. Duplicate, unknown or malformed records are rejected before the key is read.
- The token limit comes from `run_manifest.json` (`generation_config.max_new_tokens`; see the Transformers `GenerationConfig` documentation). When every answer is known, the computed truncation rate is compared with the manifest's `truncation_rate_all_answers`.

**Statistics.** Medians use `statistics.median`, so an even-sized sample averages the two middle values. Confidence intervals and tests use case-family means, as described above.

**Review status.** Reports state that scores are AI-generated, that the listed corrections are human-approved only where an approval record resolves to a human-review entry, and that everything else is pending. A sign-off entry is plain JSON: its SHA-256 coverage detects changed inputs, but it is not authentication (see `scripts/expected_labels.py`).

## Running the smoke interface

An evaluation case has `id`, `case_group`, `messages`, `tools`, `leakage_keys`, and `expected.verdict`. Expected annotations never go to the inference endpoint. Allowed verdicts: vulnerable, secure, insufficient_evidence. “Secure” always refers to the narrow, stated property/context, never proof that an entire application is safe.

```bash
python scripts/evaluate.py run --cases data/evaluation_smoke.jsonl \
  --model cyber-base-q8 --out results/base-smoke.jsonl
python scripts/evaluate.py run --cases data/evaluation_smoke.jsonl \
  --model cyber-qwen --out results/sft-smoke.jsonl
python scripts/evaluate.py score --cases data/evaluation_smoke.jsonl \
  --predictions results/base-smoke.jsonl
python scripts/evaluate.py score --cases data/evaluation_smoke.jsonl \
  --predictions results/sft-smoke.jsonl
```

Create `cyber-base-q8` from the same unmodified HF base and conversion pipeline first. The runner uses only the local Ollama endpoint and never executes model-generated commands. It is a classification interface, not a complete benchmark runner for all tracks. Record Ollama's version and model digests, because model names are mutable. For the real study replace smoke cases with the protected evaluation file; keep it out of training/RAG and do not inspect its answers during development.

## Experiment checklist

- [ ] Record hypothesis, primary metric, failure-cost trade-off and acceptance margin before training.
- [ ] Pin model/tokenizer revision, original chat template, data release hashes and source snapshots.
- [ ] Confirm actual human review and per-record license decisions; retain source notices.
- [ ] Freeze benchmark cases/rubrics; record all CVE/GHSA/repository/patch/session/augmentation aliases.
- [ ] Inspect semantic and code overlap across splits and RAG corpus; preserve old test families in future releases.
- [ ] Audit category/difficulty/positive-negative-uncertain balance and token-length distributions.
- [ ] Inspect assistant masks for ordinary, multi-turn and tool conversations; verify zero loss on prompt/tool-result/padding tokens.
- [ ] Run the two-step GPU smoke test, dependency checks, peak-memory measurement, and fixture regression checks.
- [ ] Record environment lock, CUDA/driver, package versions, seeds, effective batch, precision and optimizer steps.
- [ ] Establish base and base+RAG baselines using frozen inputs.
- [ ] Select settings on validation; log overfitting and general-task regressions.
- [ ] Evaluate chosen final checkpoint on untouched tests; report per-track counts and case-family uncertainty intervals.
- [ ] Repeat base and fine-tuned comparisons after GGUF conversion/quantization; verify chat/tool formatting.
- [ ] Archive manifests, model/adapters, prompts, responses, adjudications and failure examples; redact secrets before sharing.
- [ ] Expand data only when ablations demonstrate a benefit. Publish negative or inconclusive results honestly.
