# Batch 7 approval record, part 2 (2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved 12 batch 7 examples in chat ("I approve the 12 Batch 7 examples listed below with the scores and notes shown") and requested fixes for rows 7 and 11. His message is copied word for word in `batch7_review_message_2026-12-02_part2.md`. Each row was matched by original row number, example ID and version against `batch7_review_form_2026-12-02.md` before anything was written.

| Row | Example ID | Version | File | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|---|---|
| 4 | `cyber-screenfailopen-001` | revision 1 | `batch7_owasp_gaps_fixes.jsonl` | 5 / 5 / 5 | A timeout leaves clearance unresolved. The payment is held even when an ordinary outage caused the timeout. |
| 5 | `cyber-ecbcolumn-001` | revision 2 | `batch7_owasp_gaps_fixes_r2.jsonl` | 5 / 5 / 5 | The answer requires nonce uniqueness per key and tests new backups separately from authorized recovery of legacy backups. |
| 6 | `cyber-kmsenvelope-001` | revision 2 | `batch7_owasp_gaps_fixes_r2.jsonl` | 5 / 5 / 5 | The answer distinguishes the administrators’ current decrypt permissions from their authority to change the key policy. |
| 8 | `cyber-shellconvert-001` | revision 2 | `batch7_owasp_gaps_fixes_r2.jsonl` | 5 / 5 / 5 | The filename explanation accounts for shell parsing. The mock test checks separate arguments, one generated input path and no shell invocation. |
| 9 | `cyber-ldapfilter-001` | revision 1 | `batch7_owasp_gaps_fixes.jsonl` | 5 / 5 / 5 | The question asks whether input can alter the filter structure. The answer distinguishes literal search text from the application’s prefix wildcard. |
| 12 | `cyber-settimeouthash-001` | revision 1 | `batch7_owasp_gaps_fixes.jsonl` | 5 / 5 / 5 | The fixed map preserves existing marketing links as literal aliases and ignores unknown values. |
| 13 | `cyber-clobberwidget-001` | revision 1 | `batch7_owasp_gaps_fixes.jsonl` | 5 / 5 / 4 | The insecure verdict fits the widget loader, and the proposed regression assertion checks which script URL it selects. |
| 14 | `cyber-nextprefix-001` | revision 2 | `batch7_owasp_gaps_fixes_r2.jsonl` | 5 / 5 / 5 | The parser handles invalid input, requires HTTPS and the exact trusted origin, and redirects using the validated result. |
| 15 | `cyber-symfonyremove-001` | revision 1 | `batch7_owasp_gaps_fixes.jsonl` | 5 / 5 / 5 | The ownership check, immutable server-generated filename and protected storage directory tie deletion to the authorized attachment. |
| 16 | `cyber-mfareset-001` | revision 1 | `batch7_owasp_gaps_fixes.jsonl` | 5 / 5 / 5 | The answer identifies the weak support reset and specifies a recovery channel verified independently of the potentially compromised mailbox. |
| 18 | `cyber-dbrootnoverify-001` | revision 2 | `batch7_owasp_gaps_fixes_r2.jsonl` | 5 / 5 / 5 | The answer qualifies the impact of database privileges and separately tests an untrusted certificate and a trusted certificate for the wrong hostname. |
| 19 | `cyber-netpolicydb-001` | revision 2 | `batch7_owasp_gaps_fixes_r2.jsonl` | 5 / 5 / 5 | The diagnosis checks source egress, destination ingress and plugin enforcement. It records observed connectivity before evaluating the intended isolation. |

## How it was saved

- His decisions were written into the form boxes and into the review sheet of each version (`batch7_owasp_gaps_fixes_review.md`: 6 approve; `batch7_owasp_gaps_fixes_r2_review.md`: 6 approve, 2 fix).
- `python scripts/candidates.py apply --candidates data/candidates/batch7_owasp_gaps_fixes.jsonl --reviewer "Yassin Lahssini"`: 6 added (screenfailopen, ldapfilter, settimeouthash, clobberwidget, symfonyremove, mfareset); the 8 rows superseded by revision 2 stayed pending in that sheet.
- `python scripts/candidates.py apply --candidates data/candidates/batch7_owasp_gaps_fixes_r2.jsonl --reviewer "Yassin Lahssini"`: 6 added (ecbcolumn, kmsenvelope, shellconvert, nextprefix, dbrootnoverify, netpolicydb); adcallback and identitycookie stayed pending (`fix`).
- Both commands run a second time: 0 added, every saved ID reported as already applied.

## Verified after saving

- Each of the 12 has exactly one brief and one review; question, answer, generation and leakage keys equal the approved version; reviewer, scores and note equal his table.
- Counts: 142 approved records, **128 current examples**; batch 7: **18 of 20 approved**, 2 pending (rows 7 and 11, revision 3 drafted). No duplicate IDs. 199 project tests pass.
- These are example approvals. Verdict-label review for the 18 approved batch 7 rows stays separate and pending.
