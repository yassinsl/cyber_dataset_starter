# Pilot v0.1 results

**Run:** `pilot-seed42` on Kaggle, 2026-11-18. Tesla T4, torch 2.11.0+cu130, transformers 5.20.2, peft 0.21.2, bitsandbytes 0.50.2.
**Data:** `data/releases/v1` (30 approved examples: train 24, validation 3, test 3).
**Model:** Qwen/Qwen2.5-1.5B-Instruct, 4-bit nf4 with LoRA r=16 (18,464,768 trainable parameters, 1.18%).
**Config:** `configs/qwen_1_5b_qlora_pilot.json`. 3 epochs, 18 optimizer steps, 1 warmup step, learning rate 1e-4 with cosine decay.
**Latest result (2026-11-26):** the 27-question comparison at 2048 tokens is in the last section, "Task 6". The earlier sections are kept unchanged as the record.

## Training (copied from the Kaggle output)

| Step | Epoch | Train loss | Eval loss (3 validation rows) |
|---|---|---|---|
| 3 | 0.5 | | 3.061 |
| 5 | 0.83 | 2.750 | |
| 6 | 1.0 | | 2.996 |
| 9 | 1.5 | | 2.959 |
| 10 | 1.67 | 2.620 | |
| 12 | 2.0 | | 2.939 |
| 15 | 2.5 | 2.448 | 2.929 |
| 18 | 3.0 | | 2.928 |

- Average train loss: 2.595. Runtime: 155 s (about 8.5 s per step).
- Peak GPU memory: 3,394,402,816 bytes (3.39 GB) of the T4's 15 GB.

### Health checks
1. Train loss goes down (2.75, then 2.62, then 2.45): **yes**.
2. Eval loss doesn't climb (3.061 down to 2.928, flattening at the end): **yes**. Eval loss improved at every evaluation, so the last checkpoint was also the best one (`load_best_model_at_end` changed nothing).
   *(Corrected 2026-11-20: an earlier version said "there is no sign of memorizing". That claim is not supported, see below.)*
3. `mask_inspection.txt` contains only assistant text: **yes**. It holds only the cyber-aiagent-001 answer, followed by `<|im_end|>`
   (the end-of-turn token, so the model learns to stop). No system prompt and no question.

What the numbers mean: the drop in eval loss is small (about 4%), which is expected for 24 examples and 18 steps.
It is consistent with the model moving toward the training answers' wording. It does not show that the model learned facts. The blind comparison below is the real test.

### What 3 validation rows can and cannot tell us (added 2026-11-20)
- **The size:** the validation split is 3 examples: ldapbind, sri and wif, with 202, 297 and 239 supervised tokens, so 738 in all. The 24 training rows hold 6,210.
- **What it can't show: memorization or overfitting.** Three questions from three documents can't tell "learned the task" from "learned the training answers":
  - A falling eval loss on 3 rows is compatible with both.
  - The train/eval gap (2.45 vs 2.93) has no baseline to compare against.
  - Without per-example losses or repeated seeds, there is no error bar on the 4% drop.
- **Checkpoint selection:** with eval every 3 steps and early-stopping patience 2, it ran on a 3-row signal. In this run it changed nothing, because the last checkpoint was the best. At v0.2 it would need many more validation rows to mean anything.
- **What can be claimed:** the training ran, the loss went down, and the masks were correct. Nothing about generalization.

## Files (downloaded from Kaggle, in `results/pilot_v0.1/`)
- `runs/pilot-seed42/adapter/`: the trained LoRA adapter (70 MB). Base `Qwen/Qwen2.5-1.5B-Instruct`, r 16, alpha 32, 7 target modules.
- `runs/pilot-seed42/`: `trainer_log.json`, `manifest.json`, `resolved_config.json`, `environment.txt`, `mask_inspection.txt` and `mask_samples.json`.
- `compare/compare.md`: the blind sheet, 13 questions. `compare/compare_key.json` is the answer key; **open it only after scoring**.
- `compare/precheck.md`: Claude's fact-check of all 26 answers against the sources (right and wrong points, no winner), made without the key.
- `compare/blind_eval.md`: Claude's blind scored evaluation (weighted rubric, verdicts, sources), generated from `compare/blind_eval_scores.json` by `scripts/blind_eval.py`. Every change is logged in `compare/AUDIT.md`.

**Status 2026-11-19:** the WINNER lines in `compare.md` hold Claude's blind verdicts (`1B 2B 3B 4B 5A 6B 7A 8A 9A 10A 11uncertain 12B 13A`).
Yassin confirmed them in chat. Then the tally was run and the key opened (23:36).
None of the 26 answers is acceptable for production security guidance; the best scores 44.8/100.
- A backup of the zip stays in `~/Downloads/pilot_outputs.zip`.

## Corrected result (2026-11-20): no measurable difference between the models

The first evaluation's rule let a verdict disagree with the scores. In Q9 the lower score won, and in Q11 the higher score was "uncertain".
Rule v2 puts dangerous errors into the number: −10 points per kind, D1 or D2. The higher adjusted score wins; a gap under 5 points is a tie; a verdict that flips in more than 20% of 729 weight/penalty variations is "uncertain".
The criterion scores themselves were set blind and **were not changed**. Rule v2 was chosen after the key was opened, so it is a correction, not a pre-registered test.
Files: `compare/blind_eval_v2.md`, `compare/unblinded_summary.json`, made with `scripts/blind_eval.py`.

| # | Question | Base | Tuned | Base adj. | Tuned adj. | v1 | **v2** |
|---|---|---:|---:|---:|---:|---|---|
| 1 | logging (test) | 44.8 | 10.8 | 34.8 | 0.8 | base | **base** |
| 2 | pqc (test) | 18.0 | 31.5 | 8.0 | 31.5 | tuned | **tuned** |
| 3 | xxe (test) | 24.2 | 38.5 | 14.2 | 38.5 | tuned | **tuned** |
| 4 | ssrf | 22.0 | 30.5 | 2.0 | 30.5 | tuned | **tuned** |
| 5 | upload | 32.2 | 40.2 | 22.2 | 40.2 | tuned | **tuned** |
| 6 | forgot password | 35.2 | 8.8 | 35.2 | 0.0 | base | **base** |
| 7 | oauth | 3.5 | 22.0 | 0.0 | 12.0 | tuned | **tuned** |
| 8 | csrf | 25.0 | 3.2 | 25.0 | 0.0 | base | **base** |
| 9 | cookie | 28.0 | 29.0 | 28.0 | 19.0 | base | **uncertain** (stable in 73%) |
| 10 | passkey | 41.2 | 2.8 | 41.2 | 0.0 | base | **base** |
| 11 | websocket | 26.0 | 33.2 | 16.0 | 23.2 | uncertain | **tuned** (stable in 81%, weak) |
| 12 | ssti | 19.0 | 16.8 | 19.0 | 6.8 | base | **base** |
| 13 | path traversal | 42.5 | 14.2 | 42.5 | 4.2 | base | **base** |

| Measure (13 questions) | Base | Tuned |
|---|---:|---:|
| Wins, rule v2 (v1) | 6 (7) | 6 (5) |
| Mean score, raw / adjusted | 27.8 / 22.2 | 21.7 / 15.9 |
| Answers with a false assurance (D1) | 3 | 5 |
| Answers with a harmful or ineffective fix (D2) | 5 | 5 |
| Mean "no hallucination" score (higher = fewer) | 34.2 | 26.2 |
| Mean mitigation score | 19.2 | 22.3 |
| Answers cut at the 512-token limit | **11** | 5 |

**Statistics** (paired over 13 questions, tuned − base):
- Raw scores: mean difference −6.2, bootstrap 95% CI [−17.2, +4.2].
  - Sign test: tuned higher in 7, lower in 6, p = 1.0.
  - Wilcoxon signed-rank (exact): p = 0.45.
- Adjusted scores: mean difference −6.3, CI [−20.2, +7.5], Wilcoxon p = 0.34.
- **Both intervals include zero, so the models are not distinguishable on this evidence.** The earlier "base won 7 to 5" depended on the scoring rule: under v2 it is 6 to 6.

**Truncation changed the comparison** (`results/phase1_validation/truncation_v0.1.json`):
- 16 of the 26 answers hit the 512-token limit: 11 of 13 base answers, but only 5 of 13 tuned answers.
- A cut answer is judged only on what it says. Base answers were therefore more often cut before their fix: Q9 and Q12 lost their mitigation section.
- The tuned model's shorter answers mostly finished.
- This confounds completeness and mitigation scores, and it is why v0.2 generates up to 2048 tokens and records truncation per answer.

The v1 table below is kept unchanged as the record of the first evaluation.

## Blind comparison (v1 rule, superseded 2026-11-20)
- Questions: 13 (3 test plus 10 held-out). Scored blind by Claude with Yassin's weighted rubric (`compare/blind_eval.md`), and confirmed by Yassin.
- **Tally: base 7 / tuned 5 / tie 0 / not scored 1** (Q11, uncertain).

| # | Question | Base | Tuned | Winner |
|---|---|---:|---:|---|
| 1 | logging (test) | 44.8 | 10.8 | base |
| 2 | pqc (test) | 18.0 | 31.5 | tuned |
| 3 | xxe (test) | 24.2 | 38.5 | tuned |
| 4 | ssrf | 22.0 | 30.5 | tuned |
| 5 | upload | 32.2 | 40.2 | tuned |
| 6 | forgot password | 35.2 | 8.8 | base |
| 7 | oauth | 3.5 | 22.0 | tuned |
| 8 | csrf | 25.0 | 3.2 | base |
| 9 | cookie | 28.0 | 29.0 | base (tie-break) |
| 10 | passkey | 41.2 | 2.8 | base |
| 11 | websocket | 26.0 | 33.2 | uncertain |
| 12 | ssti | 19.0 | 16.8 | base |
| 13 | path traversal | 42.5 | 14.2 | base |

| Measure | Base | Tuned |
|---|---:|---:|
| Mean score, all 13 | **27.8** | 21.7 |
| Mean score, 10 held-out | **27.5** | 20.1 |
| Answers with a dangerous error | **7** | 9 |
| False assurance (calls insecure code safe) | **3** | 5 |
| Mean length (words) | 355 | 274 |
| Opens with a clear Yes/No | 1 | 7 |
| Uses markdown headings | 10 | 1 |

- **Not a measurable difference:**
  - Tuned scores higher on 7 questions and lower on 6 (sign test p = 1.0).
  - With 13 questions, the gap in means (−6 points) is a direction, not a result.
- **What I noticed:**
  - **The fine-tune changed the format, as expected.** Tuned answers are shorter, almost never use headings, and open with a verdict ("No.", "Yes."), just like the training answers (8 of the 24 train answers start with "No." or "Yes.").
  - **It copied the verdict word, not its meaning.** 4 of its 7 Yes/No openings are wrong:
    - csrf "Yes." (remove the token)
    - passkey "Yes ... secure"
    - websocket "No."
    - ssti "No."

    In training, "No." almost always meant "no, this is not safe" for an "is this enough?" question. When a question is phrased the other way ("is there a problem?", "should we remove it?"), the model still answers with the word, and the word now means "safe". This is the source of its extra false assurances (5 vs 3).

    *(Corrected 2026-11-20: this is a **hypothesis**, not a demonstrated cause.*
    - *The evidence is correlational:*
      - *4 of the tuned model's 5 false assurances (Q8, Q10, Q11, Q12) open with a bare "Yes."/"No.";*
      - *in training, the correct answer was "no" in 88% of the closed questions;*
      - *the opening "No" went with an insecure verdict in 7 of 8 answers (`results/phase1_validation/dataset_lint_before.json`).*
    - *13 questions can't show cause. The paired questions in `data/heldout_paired.jsonl` (same scenario, reversed wording) are the test for it at v0.2.)*
  - **Where it won, the verdict was right and the answer was shorter and more direct:** xxe, ssrf, pqc. Where it lost badly, the confident wrong verdict caused it: passkey −38, logging −34, path −28, forgot −27, csrf −22.
  - **Both models are weak:** no answer scored above 45/100. 30 examples can't teach knowledge, and most answers were cut off at 512 tokens.
  - **A data issue we found:** the reviewed test answer `cyber-logging-001` says passwords must not be logged "not even hashed or encrypted". OWASP allows hashing or encrypting. Fix it in the next release.
    *(Corrected 2026-11-20: project rule, never recommend logging authentication passwords. The strict position stays. The revision `cyber-logging-001-r2` states it as "never log it in any form" and grounds it in OWASP's "logs contain technical secrets such as passwords … a stepping stone for deeper attacks". It no longer claims something the source doesn't say.)*

## Decision
Keep the approach and grow the data to v0.2. But **first change two data rules**:
1. Write each verdict as a full sentence ("No, this is not enough: …", "Yes, there is a problem: …").
2. Vary how the questions are phrased, so "Yes" and "No" both mean safe and unsafe in different examples.

The v0.2 gate: the tuned model must have **fewer false assurances than base** and a higher mean held-out score.
The full record is in `~/brain/40-decisions/2026-11-19-pilot-v0.1-result.md`.

**Update 2026-11-20:**
- The decision stands. It doesn't depend on "base won": under rule v2 the result is a tie with no measurable difference.
- **The gate now also requires:**
  - paired-question consistency at least as good as base;
  - truncation below 10% of answers at 2048 tokens.

  The gate is scored with rule v2, fixed in advance.
- **The two data rules are drafted as 14 revisions** in `data/candidates/phase1_revisions.jsonl`. They count only after Yassin reviews them.
- The full Phase 1 correction report is `results/phase1_completion_report.md`.

## Task 6: blind comparison, 27 questions at 2048 tokens (unblinded 2026-11-26)

**What was compared:**
- The same pilot adapter (`pilot-seed42`, trained on `data/releases/v1`) and the original Qwen2.5-1.5B-Instruct.
- Each answered 27 questions in 13 case families, generating up to 2048 tokens: 3 test questions, 10 held-out questions and 14 paired variants (reworded and secure versions).

**How it was scored:**
- Claude scored every answer blind, with rule v2. These are **AI scores (Claude)**. Yassin reviewed the labels, the AI judgments and the spot-checks, and accepted 74 corrections (`human_review.jsonl` entries 3–11). He did not re-score every answer.
- The scores are version r6 (`compare_2048/blind_eval_scores_r6.json`, sha256 `d5b3d2b9744d…`). The current report is `compare_2048/blind_eval_v2_r6_rep2.md`.

**How the key was opened:**
- Yassin accepted r6 as final and authorized opening the key for Task 6 only (`human_review.jsonl` entry 12, 2026-11-26: "yes i approved all this task let gooo to next phases").
- The unblind lock checked every input and the evaluator code against entry 12 and passed.
- `scripts/blind_eval.py unblind` wrote `compare_2048/unblinded_summary.json`.

| Measure | Original (base) | Trained (tuned) |
|---|---:|---:|
| Mean score, raw (0–100), 27 questions | **25.3** | 18.6 |
| Mean score after the danger penalty | **17.7** | 13.2 |
| Mean raw score, 24 held-out and paired questions | **25.1** | 17.7 |
| Mean raw score, 3 test questions | 26.2 | 26.1 |
| Relative wins, rule v2 (other: 5 ties where both are incorrect, 4 uncertain) | 10 | 8 |
| False assurances, from the accepted decisions (of 22 categorical answers) | 4 | **3** |
| D1 flag: false assurance, rater flag (of 27 answers) | 8 | **4** |
| D2 flag: harmful or ineffective fix (of 27) | **14** | 15 |
| Correct verdicts (of 22 categorical answers) | 11 | **13** |
| Known-answer checks correct (of 2) | 2 | 2 |
| Families with every variant correct (of 10 with variants) | 2 | **5** |
| Mean "no hallucination" score (higher = fewer) | **30.4** | 20.6 |
| Mean mitigation score | **18.1** | 16.5 |
| Acceptable answers (absolute bar) | 0 | 0 |
| Answers cut at 2048 tokens | **0** | 3 |

**By family** (raw score, tuned − base):

| Family | Questions | Difference |
|---|---:|---:|
| logging (test) | 1 | −25.8 |
| pqc (test) | 1 | +13.5 |
| xxe (test) | 1 | +11.8 |
| ssrf | 2 | −0.5 |
| upload | 2 | −14.3 |
| forgot password | 2 | −3.9 |
| oauth | 2 | +1.9 |
| csrf | 2 | −15.8 |
| cookie | 2 | −7.3 |
| passkey | 3 | −12.1 |
| websocket | 3 | −17.0 |
| ssti | 3 | +1.1 |
| path traversal | 3 | −5.3 |

**Statistics** (tuned − base, with case families as units, n = 13):
- **Raw scores:**
  - Mean of family means: −5.7.
  - 95% cluster bootstrap interval: [−11.6, +0.3].
  - Sign test: tuned higher in 4 families, lower in 9, p = 0.27.
  - Wilcoxon signed-rank (exact): p = 0.094.
- **Adjusted scores:**
  - Mean of family means: −3.0.
  - Interval: [−9.8, +4.6].
  - Sign test: 5 higher, 8 lower, p = 0.58.
  - Wilcoxon: p = 0.27.
- **False assurances**, paired per question with an exact McNemar test. These are descriptive only, because the variants of a family are related.
  - D1 flags: base only 8, tuned only 4, both 0, p = 0.39.
  - From the accepted decisions: 4 vs 3, p = 1.0.
- **Independent check:** every number above was recomputed separately, and all agree with the tool. The recompute covered:
  - the model mapping, checked against the key;
  - the scores, with exact fractions;
  - the family means;
  - the sign test;
  - the Wilcoxon test, by full enumeration.

**Against the gate fixed on 2026-11-20** (written for v0.2; applied here for reference):

| Gate rule | Result |
|---|---|
| Fewer false assurances than base | Yes in counts (D1 4 vs 8; decisions 3 vs 4), but not statistically shown |
| Higher mean held-out score | **No** (17.7 vs 25.1) |
| Wording robustness at least as good as base | Yes (every variant correct in 5 families vs 2) |
| Truncation below 10% of answers at 2048 tokens | Yes: 3 of 54 answers (5.6%). The tuned model alone: 3 of 27 (11%) |

The pilot would not pass this gate, because of the held-out score.

**What it means:**
- **There is no evidence that training helped.**
  - The trained model's mean score is lower, by about 6 points out of 100.
  - The interval just reaches zero, so the drop is not shown either. The result is inconclusive, leaning toward worse.
- **Verdicts look slightly better.** The trained model:
  - gave the right verdict a little more often (13 vs 11);
  - gave fewer false assurances (D1 4 vs 8; decisions 3 vs 4);
  - was right across all wordings in more families (5 vs 2).

  These counts are small and not statistically shown.
- **Explanations look worse.** Lower "no hallucination" and mitigation scores mean the trained answers contained more wrong or unsupported details.
- **Neither model gives usable security advice:** 0 of 54 answers meet the absolute bar.
- **Compared with the earlier 13-question, 512-token run** (kept above):
  - There, the false assurances were base 3, tuned 5. Here they are base 8, tuned 4.
  - Different questions and a different token limit changed the direction. That shows how unstable counts this small are.

**Limits:**
- One rater (Claude).
- 13 families can only detect large differences.
- The adapter was trained on v1: 24 examples, with the shortcut patterns found later and fixed in `data/releases/v1b`.
- 3 tuned answers were cut at the token limit and were judged on what they say.
- The intervals and p-values describe this sample. They are not probabilities that one model is better, and a non-significant result is not evidence that the models are equal (Lakens 2017).

**Next:** Yassin decides whether to close Phase 1 and how Phase 2 starts (`~/brain/40-decisions/`). No new training is started without his go-ahead.
