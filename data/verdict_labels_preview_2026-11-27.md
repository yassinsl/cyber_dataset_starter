# Label preview for draft 87878aab6da7 (corrected wording, 2026-11-27)

- **What this is:** the balance preview for the 20 suggested verdict labels in
  `data/verdict_labels_draft_2026-11-27.jsonl` (sha256 `87878aab6da7…`). The labels are
  **Claude's suggestions, pending Yassin's decision**. None of them is human-reviewed yet.
- **What it covers:** 50 examples, namely the 30 v1b examples (labels from `data/verdict_labels_reviewed.jsonl`,
  sha256 `9f861673ba63…`, accepted by Yassin on 2026-11-26) plus the 20 approved batch 3 examples (pending labels).
- **What changed from the first preview:** that version did not say which questions each count used.
  Its wording split (19 / 12) and its "no" share were computed over the **31 yes/no questions with a definite answer**,
  not over all 36 yes/no questions. The numbers have not changed. Only the wording is fixed.
- **Not changed:** the draft and the reviewed labels (same fingerprints as above). No approval was recorded, no examples were created and no training was started.

## How the questions are counted

| Group | Questions | "yes" = safe | "yes" = problem |
|---|---:|---:|---:|
| All yes/no questions | **36** | 20 | 16 |
| … of which "can't tell" (not enough info, answer "—") | 5 | 1 | 4 |
| … leaving yes/no questions with a definite answer | **31** | 19 | 12 |

- Of the **31 definite answers**: **20 are "no"** and **11 are "yes"**, so 20 / 31 = 64.5%, which rounds to **65% "no"**. The target is 30–70% ✅.
- The other 14 of the 50 examples are 13 open questions and 1 choice question. They have no yes/no answer.

### By part

| | v1b (30) | pending (20) | all (50) |
|---|---:|---:|---:|
| Yes/no questions | 18 | 18 | 36 |
| … "yes" = safe / "yes" = problem | 9 / 9 | 11 / 7 | 20 / 16 |
| … "can't tell" | 1 | 4 | 5 |
| … with a definite answer | 17 | 14 | 31 |
| … definite, "yes" = safe / "yes" = problem | 8 / 9 | 11 / 3 | 19 / 12 |
| … definite answers "no" / "yes" | 10 / 7 | 10 / 4 | 20 / 11 |
| Open / choice questions | 11 / 1 | 2 / 0 | 13 / 1 |

### Verdicts

| Verdict | v1b (30) | pending (20) | all (50) |
|---|---:|---:|---:|
| insecure | 18 | 11 | 29 |
| partial | 3 | 2 | 5 |
| secure | 5 | 3 | **8** |
| not enough info | 1 | 4 | 5 |
| explanation | 3 | 0 | 3 |

## Dataset check result (the 50 examples above)

How it was run: the check's `lint()` function from `scripts/dataset_lint.py` was applied to these 50 examples and labels.
This is the same function that `--strict` runs. The command line itself needs a release folder, and no release
contains these 50 examples yet. All warnings are shown below, none hidden.

- **Failures: 0.** `--strict` would pass.
- **Warnings: 2.**
  1. `opening_shortcut`: **7 of the 8 answers that open with "No" are labeled insecure.** The one exception is
     `cyber-applock-001` (secure). A model could learn "No" → insecure as a shortcut.
  2. `verdict_balance`: **only 8 of 50 examples are secure** (16%). Not enough info is 5 of 50 (10%).
     The check warns below 25% secure or 10% not enough info; the README target is about 40% / 40% / 20%.
- Checks that pass: answer balance (65% "no" of 31 definite answers) and wording balance
  (the smaller form, "yes" = problem, is 12 of 31 = 39%; the limit is 30%). No template warning: the most common opening, "I can't …",
  appears in 5 of 50 answers (10%; the limit is 20%).
- Wording in the check's output: the first preview used the old fields `closed_questions: 31` (meaning the 31 definite
  answers) and `question_forms` (19 / 12, counting only those 31). Since 2026-11-27 the check also prints all three counts
  itself, under `yes_no_questions`, with the same numbers (36 → 5 "can't tell" → 31 definite; 20 "no", 11 "yes").
  The old fields stay, with their old meaning: `closed_questions` 31, `correct_answer_is_no` 0.65, `question_forms` 19 / 12.
  The checker omits `closed_questions`, `correct_answer_is_no`, and `question_forms` when no label has an `expected_answer` of ‘yes’ or ‘no’.
  This matters because, for compatibility, the old fields still count a "yes" or "no" that was accidentally put on an open question.
  The new checker flags that as a `label_mismatch` and leaves it out of the yes/no balance checks.
  None of the 50 current examples has this issue (the check gives no `label_mismatch` warning).
  No answer here is invalid (every "can't tell" is stored as `n/a`), so no invalid count is shown.
- The `verdict_balance` warning now names each cause: "secure 8 of 50 (16%) is below the 25% minimum;
  not enough info 5 of 50 (10%) meets the 10% minimum". For the 50 examples it has one cause, the secure share.
- Information only (not a warning or failure): the check lists sentences with low word overlap with the source,
  in 49 of 50 rows, as a hint for human checking.

## What to do about the warnings

- **Do not change a correct label just to improve the balance.** The 20 suggested labels stay as they are.
- Address both warnings in **future batches**: add more secure scenarios, and more answers that open with "No"
  where the setup is safe. For example, ask "Is there a gap?" ("yes" = problem) about a sound setup, as in `cyber-applock-001`.

## Decision

**Accepted on 2026-11-29.** Yassin accepted all 20 batch 3 labels in `data/verdict_labels_draft_2026-11-27.jsonl` as written
(verdict, question type and expected answer, for those 20 examples only). Fingerprint checked before saving:
`87878aab6da766defa6afa6998d289362bb6f8d9c58362a529b27133d8d0c416`.
His exact message and review notes are entry 2 in `data/verdict_labels_reviews.jsonl`. The labels were drafted by Claude (AI draft) on 2026-11-27.

## Result after acceptance (2026-11-29, actual check)

The reviewed set is now `data/verdict_labels_reviewed_2026-11-29.jsonl` (64 rows: the previous 44, unchanged, plus these 20).
The dataset check uses it by default. The draft and the previous `data/verdict_labels_reviewed.jsonl` are unchanged.

| | Batch 3 alone (20) | v1b + batch 3 (50) |
|---|---:|---:|
| Yes/no questions | 18 | 36 |
| … "can't tell" | 4 | 5 |
| … definite answers | 14 (10 "no", 4 "yes") | 31 (20 "no", 11 "yes", 65% "no") |
| Open questions | 2 | 13 open + 1 choice |
| Failures | 0 | 0 |
| Warnings | 4 (see below) | 2 |

- Over the 50: **`verdict_balance`**: secure 8 of 50 (16%), below the 25% minimum (not enough info 5 of 50 meets its 10% minimum).
  **`opening_shortcut`**: 7 of the 8 answers that begin with "No" are labeled insecure. Both are to be addressed when selecting future examples, not by relabeling.
- Batch 3 on its own also shows `answer_balance` (71% "no") and `wording_balance` (11 "yes = safe" / 3 "yes = problem" among definite answers).
  These two pass once batch 3 is combined with v1b; they describe the batch, not an error in a label.
- Strict check of the v1b release with the new default labels: 0 failures, 1 warning (`verdict_balance`: secure 5 of 30 and not enough info 1 of 30, both below their minimums).
