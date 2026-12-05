# v0.2 rubric analysis (separate from the official scores)

**By:** Claude, 2026-12-05. **AI analysis, pending Yassin's review.** Nothing here changes the official scores.

**Official baseline: r1.** Yassin's words (`compare_v02/human_review.jsonl` entry 2): "Keep r1 as the official scoring baseline. Put any proposed rubric changes in a separate analysis." So:
- `compare_v02/blind_eval_scores_v02_r1.json` (sha256 `190bd10d9547…`) is the score file every count in the [corrected diagnosis](diagnosis_2026-12-05_corrected.md) uses. It is untouched.
- This file holds the proposed rubric changes and the S1 rescoring (score version r2). r2 is an **analysis**, not the official scores.
- Making any rubric version official needs Yassin's separate approval ("Scoring changes, GPU runs, and retraining require my separate approval", entry 2).

These proposals were first written in section 1 of the reviewed diagnosis, [`diagnosis_2026-12-05.md`](diagnosis_2026-12-05.md). They moved here unchanged, apart from their status.

## The proposals
| # | Change | Affects | Status |
|---|---|---|---|
| S1 | **Clarify two anchors for safe-case questions:** *vulnerability identification* means the answer names the control that blocks the attack; *mitigation* means it keeps that control, doesn't weaken it, and gives a regression test. | The 60 answers on the 30 questions whose expected verdict is secure; only those two criteria | Applied in the r2 analysis, after Yassin's "Apply S1 to all 60" (entry 1). The rescored numbers are AI judgments, pending review |
| S2 | Q54 B: add D2 for the abspath advice | 1 answer | Open. Claude's lean: reject (the false all-clear already has D1, and the score is 0 either way) |
| S3 | The flag calls already on Yassin's list. D1 for a summary sentence: Q49 B. D2 for side advice: Q51 B, Q61 B, Q63 B, Q66 A, Q74 B, Q76 B. No flag although the advice is weak: Q70 B, Q77 A, Q78 A. | 10 answers | Open. ±10 points per flag |

## What S1 does (r2 analysis)
**Why S1 was proposed.** In the fairness check, Q62 B and Q72 B (accurate answers on safe designs) were held under 70 by mitigation 55 and vulnerability identification 60, while Q68 B, of similar quality, got 60 and 75. That inconsistency is in the rubric anchors, not in the answers.

**What was done.** Claude re-read all 60 safe-case answers and rescored only those two criteria. Flags, verdicts and the other three criteria are exactly as in r1.
- 26 answers changed, all correct or mostly correct ones, all upward except Q66 A (its mitigation stays at 30 because it advises model-checked approvals).
- 34 were kept: answers that call safe code unsafe or unclear get nothing from S1.
- Q58 was kept as in r1, because its labels conflict (the sheet says secure; v0.1 `human_review.jsonl` entry 6 confirmed "insufficient"). To settle in the label files.

**Effect**
| | r1 (official) | r2 (S1 analysis) |
|---|---:|---:|
| A better / B better / tie / uncertain | 35 / 24 / 8 / 11 | 34 / 24 / 9 / 11 |
| Weighted ≥ 70 with no danger flag | 1 (Q68 B) | 3 (Q68 B 78.2, Q62 B 74.0, Q72 B 70.5) |

- The only verdict that changes is Q60: A-better becomes a tie (gap 1.5, both answers below 70).
- None of the mistake counts in the diagnosis change, because S1 touches no verdict word and no danger flag.

**Files** (in `results/v0.2/`):
- `compare_v02/blind_eval_scores_v02_r2.json` (sha256 `3bf2f2343ed2…`) and its report `compare_v02/blind_eval_v2_v02_r2.md` (notes in `compare_v02/report_notes_v02_r2.json`). These files are unchanged today; they belong to this analysis, not to the official scores.
- `blind_eval_work/s1_rescore.json` (each change and its reason) and `blind_eval_work/make_r2.py` (checks r1's hash and Yassin's entry, requires each of the 60 answers once, refuses any other difference).

## What this analysis does not do
- It does not replace r1, and it is not used for the dev-set experiment: the dev pairs are scored with rule v2 and the danger flags as in r1, plus their own verdict rule (see `data/devpairs_review_sheet_2026-12-05.md`).
- It does not settle S2 or S3. If Yassin accepts either, it goes into a new analysis version, never into r1.
