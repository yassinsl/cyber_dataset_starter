# Verdict labels: corrected draft of 2026-11-26 (not human-reviewed yet)

**Draft file:** `verdict_labels_draft_2026-11-26.jsonl`, 44 rows.
**The original stays unchanged:** `verdict_labels.jsonl` (Claude drafts of 2026-11-20, sha256 `8654f48f5967…`).
**Status:** the draft waits for Yassin's decision. None of its labels is human-reviewed until he records that decision.

## Legend
- **verdict:**
  - `insecure`: there is a problem;
  - `secure`: fine as written;
  - `partial`: part of it is right and part is wrong (for example a fix that closes one hole but not another);
  - `insufficient`: not enough information to decide;
  - `explanation`: the question asks how something works, not whether something is safe.
- **question_form:**
  - `yes_means_safe`: for example "Is this safe?" or "Is the fix complete?";
  - `yes_means_insecure`: for example "Is there a problem?" or "Should we reject it?";
  - `open`: not a yes/no question;
  - `choice`: pick one of the options.
- **expected_answer:** `yes`, `no` or `n/a` (shown as "—"). "—" covers two cases:
  1. the question is not a yes/no question (`open` or `choice`);
  2. it is a yes/no question, but the evidence is not enough to answer it. The honest answer is then "I can't tell", as in `cyber-drfperm-001`, where the project's permission settings are missing.

## Changes against the original
| Row | Example | Before | Draft | Why |
|---|---|---|---|---|
| 9 | `cyber-hsts-001-r2` | partial · open · — | **explanation** · open · — | Yassin's proposal: the question asks how HSTS works and why `preload` needs care |

Claude checked the other 29 current rows against the full v1b questions and answers (an AI check) and found nothing to change. All 30 current rows also follow the yes/no rules: a yes = safe question expects "no" unless the verdict is secure; a yes = problem question expects "yes" unless the verdict is secure; open, choice and not-enough-info rows expect "—".

## Superseded for v1b
The 14 rows below describe the v1 versions that v1b replaced with their `-r2` revisions. They are kept unchanged for v1, marked `superseded for v1b (kept for the v1 row it describes)`, and the v1b check does not use them:

`cyber-cors-001`, `cyber-ctoolchain-001`, `cyber-hsts-001`, `cyber-idor-001`, `cyber-inputval-001`, `cyber-logging-001`, `cyber-modelfile-001`, `cyber-railslink-001`, `cyber-segment-001`, `cyber-sqlorder-001`, `cyber-threatmodel-001`, `cyber-webcache-001`, `cyber-xxe-001`, `cyber-xxssheader-001`.

## Dataset check on v1b with this draft
Command: `python3 scripts/dataset_lint.py --release data/releases/v1b --labels data/verdict_labels_draft_2026-11-26.jsonl`

| | Original labels | Draft |
|---|---|---|
| Verdicts (30 rows) | insecure 18, partial 4, secure 5, insufficient 1, explanation 2 | insecure 18, partial **3**, secure 5, insufficient 1, explanation **3** |
| Yes/no questions | 18 are phrased as yes/no. 17 of them have a definite answer; `cyber-drfperm-001` is "can't tell". 10 of those 17 have the answer "no" (59%) | the same |
| Question wording (the 17 with a definite answer) | yes = safe 8, yes = problem 9 | the same |
| Failures | 0 | 0 |
| Warnings | `verdict_balance`: secure 5, insufficient 1 of 30 | the same |

The one warning stays: there are too few secure and not-enough-information examples (the target is 40% / 40% / 20%). Only new examples can fix this, in Phase 2.

## Decision (2026-11-26)
- **Yassin accepted the 30 current v1b labels in this draft:**
  - draft sha256 `50a1542e91f92eb30acc7bb90f541c80445f1e94289ee7e27abde434757b6488`;
  - including #9 `cyber-hsts-001-r2` as explanation · open · —.
- **The 14 older labels** stay as Claude drafts, marked superseded for v1b and kept for the historical v1 release. They are not part of the review.
- **The decision is recorded word for word** in `verdict_labels_reviews.jsonl`, entry 1.
- **The reviewed labels are in `verdict_labels_reviewed.jsonl`.** Their label fields are identical to this draft; only `labeled_by` and `status` now name the review. `scripts/dataset_lint.py` uses this file by default.
- **Kept unchanged:**
  - `verdict_labels.jsonl` (the original Claude drafts of 2026-11-20, `8654f48f5967…`);
  - this draft (`50a1542e91f9…`).
