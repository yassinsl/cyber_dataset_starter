# Label preview for batches 5 and 6 (draft 6e30d540f581, 2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

- **What this is:** the suggested verdict labels for the 40 approved examples of batch 5 and batch 6, in `data/verdict_labels_draft_2026-12-02.jsonl`
  (sha256 `6e30d540f581a8a0b67813d7cfd02a52b7aeafecfa74a8129fdd4ffb3e78ecdd`). They were **Claude's suggestions**; Yassin approved all 40 on 2026-12-02 (entry 4; see "Decision" below).
- **Where each label comes from:** the suggested label of the exact version he approved, found by matching the saved question and answer
  (batch 5: 5 original, 6 revision 1, 8 revision 2, 1 revision 3; batch 6: 4 original, 9 revision 1, 4 revision 2, 3 revision 3).
- **Checks done:** exactly one matching version per example; every label follows the yes/no rules; every answer opens with the word its label expects. No problems.
- **Not changed:** the reviewed label set (`data/verdict_labels_reviewed_2026-11-29_batch4.jsonl`, 84 rows) and the dataset checker's default. Nothing is recorded as reviewed.

## The 40 suggested labels

| Batch | Row | Example | Version approved | Suggested label |
|---|---|---|---|---|
| 5 | 1 | cyber-vulnscan-001 | original | secure · yes = safe · yes |
| 5 | 2 | cyber-patchgap-001 | original | partial · yes = problem · yes |
| 5 | 3 | cyber-virtualpatch-001 | revision 1 | secure · yes = safe · yes |
| 5 | 4 | cyber-ipssig-001 | revision 1 | partial · yes = safe · no |
| 5 | 5 | cyber-netsegment-001 | original | secure · yes = problem · no |
| 5 | 6 | cyber-dockerapi-001 | revision 2 | secure · yes = safe · yes |
| 5 | 7 | cyber-egress-001 | revision 2 | secure · yes = safe · yes |
| 5 | 8 | cyber-tlsinspect-001 | revision 2 | insecure · yes = safe · no |
| 5 | 9 | cyber-mfa-001 | revision 2 | secure · yes = problem · no |
| 5 | 10 | cyber-lockout-001 | revision 2 | partial · yes = problem · yes |
| 5 | 11 | cyber-localadmin-001 | revision 1 | insecure · yes = problem · yes |
| 5 | 12 | cyber-adlogon-001 | revision 3 | secure · yes = problem · no |
| 5 | 13 | cyber-kerberosaes-001 | revision 1 | secure · yes = safe · yes |
| 5 | 14 | cyber-devicepass-001 | original | insecure · yes = safe · no |
| 5 | 15 | cyber-oobcomms-001 | revision 1 | secure · yes = problem · no |
| 5 | 16 | cyber-logforward-001 | revision 2 | secure · yes = safe · yes |
| 5 | 17 | cyber-cipin-001 | revision 2 | insecure · yes = problem · yes |
| 5 | 18 | cyber-secdefaults-001 | original | not enough info · yes = problem · — |
| 5 | 19 | cyber-threatintel-001 | revision 2 | not enough info · yes = safe · — |
| 5 | 20 | cyber-secureboot-001 | revision 1 | secure · yes = safe · yes |
| 6 | 1 | cyber-rlsoff-001 | revision 3 | insecure · yes = problem · yes |
| 6 | 2 | cyber-rlspublicread-001 | original | secure · yes = safe · yes |
| 6 | 3 | cyber-rlsnoto-001 | original | insecure · yes = safe · no |
| 6 | 4 | cyber-autoexpose-001 | revision 2 | partial · yes = safe · no |
| 6 | 5 | cyber-viewinvoker-001 | revision 1 | secure · yes = problem · no |
| 6 | 6 | cyber-rlstests-001 | revision 1 | not enough info · yes = safe · — |
| 6 | 7 | cyber-colprivilege-001 | revision 1 | insecure · yes = problem · yes |
| 6 | 8 | cyber-frontendkey-001 | revision 1 | secure · yes = problem · no |
| 6 | 9 | cyber-tenantbypass-001 | revision 1 | insecure · yes = safe · no |
| 6 | 10 | cyber-pubkeyfound-001 | revision 1 | not enough info · yes = problem · — |
| 6 | 11 | cyber-secretkeyclient-001 | revision 1 | insecure · yes = problem · yes |
| 6 | 12 | cyber-rotatelegacy-001 | revision 3 | secure · yes = safe · yes |
| 6 | 13 | cyber-rotatepartial-001 | original | partial · yes = problem · yes |
| 6 | 14 | cyber-secretcommit-001 | revision 2 | insecure · yes = safe · no |
| 6 | 15 | cyber-getsession-001 | revision 2 | insecure · yes = safe · no |
| 6 | 16 | cyber-getclaims-001 | revision 1 | secure · yes = problem · no |
| 6 | 17 | cyber-anonread-001 | revision 1 | insecure · yes = problem · yes |
| 6 | 18 | cyber-anonrestrict-001 | revision 3 | secure · yes = safe · yes |
| 6 | 19 | cyber-publicbucket-001 | original | insecure · yes = safe · no |
| 6 | 20 | cyber-pageshell-001 | revision 2 | not enough info · yes = problem · — |

## Counts (dataset check, run on 2026-12-02)

| | Batch 5 (20) | Batch 6 (20) | All 110 current examples |
|---|---:|---:|---:|
| Verdicts | secure 11, insecure 4, partial 3, not enough info 2 | secure 6, insecure 9, partial 2, not enough info 3 | secure 29, insecure 48, partial 17, not enough info 13, explanation 3 |
| Yes/no questions | 20 (11 "yes = safe", 9 "yes = problem") | 20 (10 / 10) | 96 (49 / 47), plus 13 open and 1 choice |
| … "can't tell" | 2 | 3 | 13 |
| … definite answers | 18 (7 "no", 11 "yes") | 17 (9 "no", 8 "yes") | 83 (44 "no", 39 "yes", 53% "no") |
| Failures | 0 | 0 | 0 |
| Warnings | 0 | 0 | **0** |

- `verdict_balance` **clears** over the 110: secure 29 of 110 (26%) meets the 25% minimum; not enough info 13 of 110 (12%) meets the 10% minimum.
- `opening_shortcut` stays clear: answers opening with "No" are 17 insecure, 10 secure, 2 partial; with "Yes", 16 insecure, 15 secure, 8 partial.
- The 70 earlier examples use their reviewed labels (`data/verdict_labels_reviewed_2026-11-29_batch4.jsonl`); only the 40 here are draft.

## Decision

**Approved on 2026-12-02.** Yassin approved all 40 batch 5 and batch 6 labels in `data/verdict_labels_draft_2026-12-02.jsonl` as drafted
(his message: "Approve all 40", in reply to "Do you approve the 40 labels as drafted?"). Fingerprint checked before saving:
`6e30d540f581a8a0b67813d7cfd02a52b7aeafecfa74a8129fdd4ffb3e78ecdd`. His message is **entry 4** in `data/verdict_labels_reviews.jsonl`.
The labels were drafted by Claude (AI draft) from the versions he approved.

## Result after approval (2026-12-02, actual check)

The reviewed set is now `data/verdict_labels_reviewed_2026-12-02_batch56.jsonl` (124 rows: the earlier 84, unchanged, plus these 40;
sha256 `e6f19c3062a0…`), and the dataset check uses it by default. The draft and the earlier reviewed files are unchanged.

- Over all 110 current examples, every label is now human-reviewed: **0 failures, 0 warnings.**
- Verdicts: secure 29 (26%), insecure 48, partial 17, not enough info 13 (12%), explanation 3.
- Yes/no questions: 96; 83 definite answers: 44 "no", 39 "yes" (53% "no"); 13 "can't tell".
- Strict check of the old v1b release alone (30 examples) with the new default labels: 0 failures, 1 warning (`verdict_balance` for those 30, as before).
