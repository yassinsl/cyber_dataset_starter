# Batch 7 summary (complete, 2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Batch 7 filled the thinnest categories from the OWASP Cheat Sheet Series pinned at commit `7af0ef1b745f1a38ce905c00c5a592d5b3a515a9` (CC BY-SA 4.0). Before batch 7, 2 of the 110 current examples were AI-security examples.

**Status: complete.** All 20 examples approved by Yassin Lahssini and saved once each; all 20 verdict labels approved in entry 5 of `data/verdict_labels_reviews.jsonl`.

| Row | Example | Category | Version approved | Scores (A/E/C) | Approved label | Approval record |
|---:|---|---|---|---|---|---|
| 1 | `cyber-agentmemory-001` | ai_security | original | 5/5/5 | insecure · yes = problem · yes | `batch7_approval_2026-12-02.md` |
| 2 | `cyber-aipkgverify-001` | ai_security | original | 5/5/4 | secure · yes = safe · yes | `batch7_approval_2026-12-02.md` |
| 3 | `cyber-agentevidence-001` | ai_security | original | 5/5/4 | not enough info · yes = safe · — | `batch7_approval_2026-12-02.md` |
| 4 | `cyber-screenfailopen-001` | ai_security | revision 1 | 5/5/5 | insecure · yes = safe · no | `batch7_approval_2026-12-02_part2.md` |
| 5 | `cyber-ecbcolumn-001` | cryptography | revision 2 | 5/5/5 | insecure · yes = safe · no | `batch7_approval_2026-12-02_part2.md` |
| 6 | `cyber-kmsenvelope-001` | cryptography | revision 2 | 5/5/5 | secure · yes = problem · no | `batch7_approval_2026-12-02_part2.md` |
| 7 | `cyber-adcallback-001` | ai_security | revision 4 | 5/5/5 | partial · yes = safe · no | `batch7_approval_2026-12-02_part4.md` |
| 8 | `cyber-shellconvert-001` | secure_coding | revision 2 | 5/5/5 | insecure · yes = problem · yes | `batch7_approval_2026-12-02_part2.md` |
| 9 | `cyber-ldapfilter-001` | secure_coding | revision 1 | 5/5/5 | secure · yes = problem · no | `batch7_approval_2026-12-02_part2.md` |
| 10 | `cyber-drfgetobject-001` | secure_coding | original | 5/5/5 | insecure · yes = safe · no | `batch7_approval_2026-12-02.md` |
| 11 | `cyber-identitycookie-001` | secure_coding | revision 3 | 5/5/5 | secure · yes = problem · no | `batch7_approval_2026-12-02_part3.md` |
| 12 | `cyber-settimeouthash-001` | web_security | revision 1 | 5/5/5 | insecure · yes = problem · yes | `batch7_approval_2026-12-02_part2.md` |
| 13 | `cyber-clobberwidget-001` | web_security | revision 1 | 5/5/4 | insecure · yes = problem · yes | `batch7_approval_2026-12-02_part2.md` |
| 14 | `cyber-nextprefix-001` | web_security | revision 2 | 5/5/5 | insecure · yes = safe · no | `batch7_approval_2026-12-02_part2.md` |
| 15 | `cyber-symfonyremove-001` | secure_coding | revision 1 | 5/5/5 | secure · yes = safe · yes | `batch7_approval_2026-12-02_part2.md` |
| 16 | `cyber-mfareset-001` | identity_security | revision 1 | 5/5/5 | partial · yes = safe · no | `batch7_approval_2026-12-02_part2.md` |
| 17 | `cyber-proxyheader-001` | identity_security | original | 5/5/5 | secure · yes = problem · no | `batch7_approval_2026-12-02.md` |
| 18 | `cyber-dbrootnoverify-001` | network_security | revision 2 | 5/5/5 | insecure · yes = problem · yes | `batch7_approval_2026-12-02_part2.md` |
| 19 | `cyber-netpolicydb-001` | network_security | revision 2 | 5/5/5 | not enough info · yes = problem · — | `batch7_approval_2026-12-02_part2.md` |
| 20 | `cyber-payfirstreport-001` | vulnerability_analysis | original | 5/5/5 | not enough info · yes = problem · — | `batch7_approval_2026-12-02.md` |

## Totals

- Versions approved: 6 original, 6 revision 1, 6 revision 2, 1 revision 3, 1 revision 4.
- Categories: ai_security 5, secure_coding 5, web_security 3, cryptography 2, identity_security 2, network_security 2, vulnerability_analysis 1.
- Dataset after batch 7: **130 current examples** (144 approved records); every current example has a human-reviewed label.
- Verdict labels in batch 7: insecure 9, secure 6, not enough info 3, partial 2; expected answers no 10, yes 7, can't tell 3.
- Checks: `dataset_lint` over all 130 current examples with `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl` (the checker's default): 0 FAIL, 0 WARN. 199 project tests pass.
- Every test proposed in the answers is a proposal; none was run.

## Files

- Drafts: `batch7_owasp_gaps.jsonl` (original), `batch7_owasp_gaps_fixes.jsonl` (revision 1), `_fixes_r2.jsonl`, `_fixes_r3.jsonl`, `_fixes_r4.jsonl`; each has its `_review.md` sheet with the review boxes.
- Forms: `batch7_review_form_2026-12-02.md` (14 rows), `batch7_review_form_2026-12-02_rows7_11.md`, `batch7_review_form_2026-12-02_row7.md`.
- Your messages, word for word: `batch7_review_message_2026-12-02.md`, `_part2.md`, `_part3.md`, `_part4.md`; editing request `batch7_edit_request_2026-12-02_r2.md`.
- Approval records: `batch7_approval_2026-12-02.md`, `_part2.md`, `_part3.md`, `_part4.md`.
- Labels: draft `data/verdict_labels_draft_2026-12-02_batch7.jsonl`, reviewed set `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl`, report `data/verdict_labels_preview_2026-12-02_batch7.md` (corrected report approved and complete).

## Next (not started)

- About 70 more examples to reach 200, then release `data/releases/v2` (that step runs `candidates.py rebuild`, last run 2026-11-26).
- Training v0.2 starts only on Yassin's explicit go-ahead.
