# Phase 1 completion report: corrections to pilot v0.1

Date: 2026-11-20. Prepared by Claude, on Yassin's instruction to fix Phase 1 before v0.2.
No new training run. No dataset expansion. The v0.1 adapter and results are preserved; checksums are in `results/pilot_v0.1/SHA256SUMS`.

## Status: corrections implemented and validated, 3 items wait for Yassin

| Requirement | Status |
|---|---|
| Evaluation report: scores, verdicts, statistics recalculated | ✅ done (rule v2, exact tests, bootstrap) |
| Score/verdict inconsistency resolved | ✅ done (every v2 winner has the higher adjusted score; test enforces it) |
| Unsupported memorization/overfitting claims corrected | ✅ done (`results/pilot_v0.1.md`) |
| Limits of 3 validation rows documented | ✅ done |
| Impact of 512-token truncation investigated | ✅ measured on the v0.1 outputs; ⏳ the 2048-token re-run needs one Kaggle cell |
| Dataset: 30 examples reviewed, inaccuracies corrected | ✅ 14 corrected drafts; ⏳ **they count only after Yassin reviews them** (core rule) |
| No example recommends logging passwords | ✅ 0 found (lint); the strict logging rule is kept |
| Bare Yes/No openings replaced, wording balanced | ✅ in the drafts (lint after the drafts: 0 bare openings, "no" share 88% → 59%) |
| Secure / insecure / context-dependent coverage | ⚠️ measured, **not fixed**: 5 secure + 1 insufficient of 30. It needs new examples, which this task forbids. Goes to batch 3. |
| Repetitive patterns detected | ✅ `scripts/dataset_lint.py` |
| Pipeline: 2048 tokens, truncation recorded, identical settings | ✅ in code, tested dry; ⏳ first real run on Kaggle |
| Dangerous errors, false assurance, hallucination and mitigation tracked | ✅ `blind_eval.py unblind`, `kaggle_compare.py tally` |
| Paired reversed-wording questions | ✅ 14 drafted (10 reversed, 4 fixed-code). ⏳ Yassin checks the expected verdicts |
| Blind evaluation preserved | ✅ key separate; `unblind` refuses until every WINNER is filled |
| Masking, tokens, formatting, duplicates, leakage, reproducibility | ✅ all pass (`results/phase1_validation/training_infra.json`) |
| Original v0.1 adapter and results preserved | ✅ 18 original files checksummed and verified after all edits |

**Phase 1 is complete when:**
1. Yassin reviews the 14 revisions.
2. Yassin confirms the 24 held-out labels and the 44 verdict labels (all drafted by Claude).
3. The 2048-token comparison runs once on Kaggle (inference only, no training).

---

## 1. Problems found, evidence, root cause, correction

| # | Problem | Evidence | Root cause | Correction |
|---|---|---|---|---|
| 1 | The winner disagreed with the scores | Q9: A 28.0 < B 29.0 but A won; Q11: B 33.2 > A 26.0 but "uncertain" | Rule v1 applied dangerous-error tie-breaks outside the score | Rule v2: −10 points per dangerous-error kind inside the score. The higher adjusted score wins; <5 points is a tie; "uncertain" when the verdict changes in more than 20% of 729 weight/penalty variations |
| 2 | "Base won 7 to 5" was reported as the result | v2 gives 6 to 6, 1 uncertain; Wilcoxon p = 0.45 (raw), 0.34 (adjusted); bootstrap 95% CI of tuned − base: [−17.2, +4.2] | A rule-dependent count was read as a finding | `results/pilot_v0.1.md` now leads with "no measurable difference"; v1 is kept as history |
| 3 | "No sign of memorizing" | Only 3 validation rows (738 supervised tokens), no per-example losses, one seed | The claim went beyond the data | Corrected, and a limits section added |
| 4 | "It copied the verdict word, not its meaning" stated as fact | 4 of 5 tuned false assurances open with a bare Yes/No; training: correct answer "no" in 88% | Correlation reported as cause | Reworded as a hypothesis; the paired questions test it at v0.2 |
| 5 | Truncation biased the comparison | 16 of 26 answers hit 512 tokens: **base 11 of 13, tuned 5 of 13**. Q9 and Q12 base answers were cut before their fix | `--max-new-tokens 512` default; truncation was not recorded | Default 2048; per-answer token count and `truncated` flag; cut answers marked in the sheet; rates per model in the key |
| 6 | Shortcut-prone answer pattern | 11 bare openings ("No.", "Not quite.", "Only partly."); "No" opening = insecure in 7 of 8; yes-means-safe wording in 13 of 17 closed questions | All drafts used one question shape ("is X safe/enough?") | 14 drafts: 11 full-sentence verdicts, 5 questions reworded so that "yes" means there is a problem |
| 7 | Two approved quotes not word for word | 238 of 240 approved quotes match the source; `webcache-001` #2 joins text across a code block; `threatmodel-001` #2 has wording the saved source doesn't contain | Approved on 2026-11-16 with the older flow, before `candidates.py` checked quotes | Replaced by exact source sentences in `-r2` drafts |
| 8 | Claims not in the saved source | `hsts-001`: "protects the first visit", "removal can take months and may never reach outdated browsers" | The answer drew on hstspreload.org, which is not in our records | `hsts-001-r2` uses the source's own advice: "read the preload removal details" |
| 9 | Inconsistent example | `inputval-001` says "blocking apostrophes rejects O'Brien" for a proposal that *strips* characters | Wording copied from a quote about blocking | `inputval-001-r2`: stripping turns O'Brien into OBrien |
| 10 | Password-logging policy | Lint: no answer recommends logging passwords. My 2026-11-19 suggestion to loosen `logging-001` ("OWASP allows hashing") **was wrong for this project** and is withdrawn | Source-only reasoning ignored the project rule | `logging-001-r2`: "never log it in any form", grounded in OWASP's "logs contain technical secrets such as passwords … stepping stone" |
| 11 | Model revision not pinned | Both configs had `"revision": null`; the run resolved `989aa798…` | Reproducibility depended on Hugging Face at run time | Both configs pinned to `989aa7980e4cf806f80c7fef2b1adb7bc71aa306` |
| 12 | Inference settings implicit | The compare relied on the model's own `generation_config` defaults | Not recorded | One explicit greedy config (copied from base defaults, sampling off) for both models, seeded, written to `run_manifest.json` with versions and the adapter hash |
| 13 | Too few secure / insufficient examples | 5 secure, 1 insufficient, 4 partial, 18 insecure, 2 explanation (of 30) | Drafting favored "find the bug" scenarios | **Not fixed** (needs new examples). Batch 3 rule: about 40% secure, about 20% not enough information |
| 14 | Newline after `<|im_end|>` is supervised | All 30 rows end with the `\n` token after `<|im_end|>` | The Qwen template closes each turn with `<|im_end|>\n` | Documented, not changed: harmless (generation stops at `<|im_end|>`), and changing masks would change training |

## 2. Validation and regression results

| Check | Result |
|---|---|
| Assistant-only masking, all 30 rows | 30 of 30: supervised text = assistant turn + `<|im_end|>` (+ `\n`). 0 system/user text. A test proves a broken mask is detected |
| Tokens and template | eos `<|im_end|>` (id 151645), pad `<|endoftext|>`; chat-template sha256 `2e2d2512…` = the run manifest |
| Length | longest row 495 tokens (limit 2048); nothing cut |
| Duplicates | 0 exact; 0 near (max question similarity 0.045) |
| Leakage | 0 leakage keys and 0 documents shared between splits. 0 overlaps between the 24 held-out/paired questions, the 32 frozen benchmarks and any release row |
| Data integrity | train/validation sha256 = the run manifest; `train.py` sha256 `fcfde814…` = the version run on Kaggle |
| Rebuild reproducibility | `candidates.py rebuild` gives a reviewed file byte-identical to `reviewed_20261118-013147.jsonl`; `preprocess.py release` gives byte-identical train/validation/test/split_manifest (now checked against 32 benchmarks) |
| Original results | 18 original files in `results/pilot_v0.1/` checksummed and verified unchanged after all edits (the append-only `AUDIT.md` is excluded by design) |
| Unit tests | **70 pass**, 23 of them new: revisions, lint, compare upgrade, rule v2, masking. With system Python, without the tokenizer library: 70 run, 2 masking tests skipped |
| Compare dry run | 27 questions (3 test + 10 held-out + 14 paired); VERDICT boxes and pair lines written |
| Dataset lint, now | 11 FAIL (bare openings); warnings: opening shortcut, answer balance 88% "no", wording 13/4, verdict balance |
| Dataset lint, after the 14 drafts | 0 FAIL; one warning left: verdict balance (needs new examples) |

Reproduce:
```bash
.venv/bin/python -m pip install -r requirements-check.txt
.venv/bin/python scripts/validate_training_data.py --release data/releases/v1 --run results/pilot_v0.1/runs/pilot-seed42 --config configs/qwen_1_5b_qlora_pilot.json --results results/pilot_v0.1 --questions data/heldout_questions.jsonl data/heldout_paired.jsonl --benchmarks data/frozen_benchmarks.jsonl --out results/phase1_validation
.venv/bin/python scripts/dataset_lint.py --revisions data/candidates/phase1_revisions.jsonl
.venv/bin/python scripts/blind_eval.py report --rule v2
.venv/bin/python -m unittest discover -s tests
```

## 3. Corrected v0.1 numbers (after unblinding; rule v2; one rater)

| Measure | Base | Tuned |
|---|---:|---:|
| Wins v2 (v1) | 6 (7) | 6 (5) |
| Mean score, raw / adjusted | 27.8 / 22.2 | 21.7 / 15.9 |
| False assurances (D1) | 3 | 5 |
| Harmful or ineffective fix (D2) | 5 | 5 |
| Mean "no hallucination" criterion | 34.2 | 26.2 |
| Mean mitigation criterion | 19.2 | 22.3 |
| Answers cut at 512 tokens | 11 | 5 |

Paired tuned − base: raw mean −6.2 (95% CI −17.2 to +4.2; sign test p = 1.0; Wilcoxon p = 0.45).
**The models are not distinguishable on this evidence.** No answer scored above 45/100.

## 4. Files

**Changed:**
- `scripts/candidates.py`: approved examples are corrected through `supersedes` revisions; rebuild drops the old version only after approval.
- `scripts/kaggle_compare.py`: 2048 tokens; truncation; one recorded config; pairs; verdict and pair statistics in `tally`.
- `scripts/blind_eval.py`: rule v2, robustness check, exact tests, the `unblind` guard.
- `configs/qwen_1_5b_qlora*.json`: model revision pinned.
- `data/heldout_questions.jsonl`: pair metadata added; question text unchanged, hash-checked.
- `data/frozen_benchmarks.jsonl`: rewritten in canonical JSON (same 18 entries and values) plus 14 paired entries; the file sha changed from `6417a289…` to `8234f23d…`.
- `results/pilot_v0.1.md`, `tests/test_pipeline.py`, `KAGGLE_PILOT.md`, `ROADMAP.md`.

**Added:**
- `scripts/dataset_lint.py`, `scripts/validate_training_data.py`, `requirements-check.txt`
- `data/heldout_paired.jsonl`, `data/verdict_labels.jsonl`
- `data/candidates/phase1_revisions.jsonl` and `phase1_revisions_review.md`
- `results/phase1_validation/*`: the reports and the two generator scripts
- `results/pilot_v0.1/SHA256SUMS`
- `results/pilot_v0.1/compare/blind_eval_v2.md` and `unblinded_summary.json`
- `data/build/reviewed_20261120-001038.jsonl` and its drafts file (reproducibility rebuild, identical to v1)

**Not changed:**
- `data/briefs.jsonl`, `data/reviews.jsonl`, `data/releases/v1/*`
- the adapter and run files
- `compare_key.json`, and the questions in `compare.md`

## 5. Remaining risks
- **One rater.** All criterion scores are Claude's. Rule v2 was chosen after the key was opened, so it is a correction, not a pre-registered test. For v0.2 it is fixed before scoring.
- **The sample is small:** 13 compare questions and 3 validation rows. No v0.1 number supports a claim about generalization.
- **The drafts are unreviewed.** The 14 revisions, 24 held-out labels and 44 verdict labels are Claude drafts. Until Yassin reviews them, the dataset is unchanged.
- **Approving revisions needs a new release.** After approval, cut `data/releases/v1b`; `v1` stays frozen as what the v0.1 adapter was trained on.
- **Truncation impact is estimated.** The real 2048-token numbers for v0.1 need the Kaggle run.
- **Verdict balance is unsolved:** batch 3 must add secure and insufficient-information scenarios.
- **The grounding lint is triage.** Low lexical overlap flags paraphrases too; it is not a truth check.
- **One expected verdict leans on secondary evidence:** `heldout-path-02s` (secure) relies on Flask's documented `safe_join` in `send_from_directory`, read through a summary of the Flask API page.

## 6. Next steps (for Yassin)
1. Review the 14 corrected examples (about 2–3 minutes each, because each shows the approved version next to the draft):
   ```bash
   .venv/bin/python scripts/candidates.py review --candidates data/candidates/phase1_revisions.jsonl --reviewer "Yassin Lahssini"
   .venv/bin/python scripts/candidates.py rebuild
   ```
2. Read `data/heldout_paired.jsonl` (14 questions) and check each `expected_verdict`. Say if any is wrong or unclear.
3. On Kaggle (GPU, Internet ON), after Cell 1, run the 2048-token comparison of the existing adapter (KAGGLE_PILOT.md, "Phase 1 re-run"). This is inference only, no training.
