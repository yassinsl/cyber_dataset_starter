# Label preview for batch 4 (draft 5a77af159a7f, 2026-11-29)

- **What this is:** the suggested verdict labels for the 20 approved batch 4 examples, in `data/verdict_labels_draft_2026-11-29.jsonl`
  (sha256 `5a77af159a7faaf88148cfec99843883f756e34ccb559c6d2ce6c582e4290731`). They were **Claude's suggestions**; Yassin approved all 20 on 2026-11-29 (entry 3; see "Decision" below).
- **Where each label comes from:** the suggested label of the exact version Yassin approved (11 from revision 2, 5 from revision 3, 3 original, 1 from revision 4).
- **Checks done:** every label follows the yes/no rules, and each expected answer agrees with how the approved answer opens. No conflicts.

## The 20 suggested labels

| Row | Example | Version approved | Suggested label |
|---|---|---|---|
| 1 | cyber-cronpersist-001 | r2 | partial · yes = problem · yes |
| 2 | cyber-systemdsvc-001 | r2 | insecure · yes = safe · no |
| 3 | cyber-sshkeys-001 | original | secure · yes = problem · no |
| 4 | cyber-ldpreload-001 | r3 | partial · yes = safe · no |
| 5 | cyber-setuid-001 | r2 | partial · yes = safe · no |
| 6 | cyber-sudocache-001 | r2 | not enough info · yes = problem · — |
| 7 | cyber-kmod-001 | r2 | insecure · yes = problem · yes |
| 8 | cyber-bashrc-001 | r3 | partial · yes = problem · yes |
| 9 | cyber-shadowread-001 | r2 | insecure · yes = problem · yes |
| 10 | cyber-pam-001 | original | insecure · yes = safe · no |
| 11 | cyber-sshguess-001 | r3 | secure · yes = safe · yes |
| 12 | cyber-histclear-001 | r3 | not enough info · yes = problem · — |
| 13 | cyber-phpfpm-001 | r3 | insecure · yes = problem · yes |
| 14 | cyber-cryptominer-001 | r2 | not enough info · yes = problem · — |
| 15 | cyber-containerescape-001 | r2 | partial · yes = problem · yes |
| 16 | cyber-binaryfim-001 | r2 | partial · yes = safe · no |
| 17 | cyber-systemdtimer-001 | r2 | partial · yes = problem · yes |
| 18 | cyber-sshdhardening-001 | original | secure · yes = problem · no |
| 19 | cyber-setuidvim-001 | r2 | insecure · yes = safe · no |
| 20 | cyber-fileperms-001 | r4 | secure · yes = safe · yes |

## Counts (dataset check, run on 2026-11-29)

| | Batch 4 alone (20) | v1b + batch 3 + batch 4 (70) |
|---|---:|---:|
| Yes/no questions | 20 (8 "yes = safe", 12 "yes = problem") | 56 (28 / 28) |
| … "can't tell" | 3 | 8 |
| … definite answers | 17 (8 "no", 9 "yes", 47% "no") | 48 (28 "no", 20 "yes", 58% "no") |
| Open questions | 0 | 13 open + 1 choice |
| Verdicts | insecure 6, partial 7, secure 4, not enough info 3 | insecure 35, partial 12, secure 12, not enough info 8, explanation 3 |
| Failures | 0 | 0 |
| Warnings | 1: `verdict_balance` (secure 4 of 20) | 1: `verdict_balance` (secure 12 of 70, 17%, below the 25% minimum) |

- `opening_shortcut` **clears** over the 70: answers opening with "No" are 10 insecure and 3 secure (77%, under the 80% limit).
- `verdict_balance` stays: secure 12 of 70. Not enough info, 8 of 70 (11%), meets its minimum. Address it with more secure scenarios in batch 5, not by relabeling.
- Labels for v1b and batch 3 in this preview are the reviewed ones (`data/verdict_labels_reviewed_2026-11-29.jsonl`); only batch 4's are draft.

## Decision

**Approved on 2026-11-29.** Yassin approved all 20 batch 4 labels in `data/verdict_labels_draft_2026-11-29.jsonl` as written
(verdict, question type and expected answer; batch 4 labels only). Fingerprint checked before saving:
`5a77af159a7faaf88148cfec99843883f756e34ccb559c6d2ce6c582e4290731`.
His exact message is **entry 3** in `data/verdict_labels_reviews.jsonl`. The labels were drafted by Claude (AI draft) from the versions he approved.

## Result after approval (2026-11-29, actual check)

The reviewed set is now `data/verdict_labels_reviewed_2026-11-29_batch4.jsonl` (84 rows: the earlier 64, unchanged, plus these 20),
and the dataset check uses it by default. The draft and the earlier reviewed files are unchanged.

- Over the 70 examples (v1b + batch 3 + batch 4), every label is now human-reviewed: **0 failures, 1 warning.**
- Yes/no questions: **56**: **28** answer "no", **20** answer "yes", **8** are "can't tell".
- **`opening_shortcut` has cleared**: answers opening with "No" are 10 insecure and 3 secure (77%, under the 80% limit).
- **`verdict_balance` remains**: secure **12 of 70 (17%)**, below the 25% minimum; not enough info 8 of 70 (11%) meets its minimum.
  Carried into batch 5 planning: add genuinely secure scenarios rather than relabeling.
- Strict check of the v1b release with the new default labels: 0 failures, 1 warning (`verdict_balance`, as before).
