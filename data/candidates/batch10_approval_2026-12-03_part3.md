# Batch 10 approval record, part 3 (2026-12-03)

**Reviewer: Yassin Lahssini** · Draft author: Claude (revision 2; row 22 revision 3 with two passages written by Yassin Lahssini)

Yassin Lahssini approved five revision 2 examples as written and the exact corrected version of row 22 he specified (copy of his message: `batch10_review_message_2026-12-03_part3.md`). Before anything was written: `batch10_gap_fill_fixes_r2.jsonl` sha256 started with `c76ef85ed5f1`, as he stated; each row matched by original number and example ID; the revision 2 boxes were empty.

| Row | Example ID | Version approved | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|---|
| 2 | `cyber-credstuffing-001` | revision 2 | 5 / 5 / 5 | The answer accurately says most addresses were tried once. It explains why the lockout missed the pattern and investigates the 12 successful sign-ins individually. |
| 4 | `cyber-forgedcookie-001` | revision 2 | 5 / 5 / 5 | The retention gap supports an inconclusive verdict. The revision uses a safe correlation identifier, explains the limits of an issuance match, and checks retirement of the compromised key on every instance. |
| 6 | `cyber-webmodule-001` | revision 2 | 4 / 5 / 4 | The module, worker shell and unexpected connection together justify containment. The destination is described as unfamiliar pending the upstream check, and the root write is attributed only as far as the record supports. |
| 7 | `cyber-privesc-001` | revision 2 | 5 / 5 / 5 | The answer checks agent identity, ancestry, credentials and collection coverage. It investigates ordinary discrepancies and reserves isolation for credible signs of compromise. |
| 22 | `cyber-storagefolder-001` | revision 3 | 5 / 5 / 5 | The corrected answer covers per-user policies, private-bucket access and cached signed URLs. The test establishes that the owner can retrieve the known file and then checks both cross-user and signed-out access to that same file. |
| 24 | `cyber-rlsupdate-001` | revision 2 | 5 / 5 / 5 | The question now asks whether the row changed. The test records A’s value, has B attempt a different value, and verifies the result as A. Its deliberately permissive fixture checks that the assertion can fail. |

## Row 22

- Revision 2 recorded as `fix` with his instructions word for word. Revision 3 (`batch10_gap_fill_fixes_r3.jsonl`) = revision 2 with his two replacements, word for word; nothing else changed.
- The sha256 of the corrected `answer` (UTF-8) starts with `4a4c14bd25cc`, as he stated; checked before his approval was recorded in the revision 3 sheet.
- Supporting source added to its review sheet: [Supabase Smart CDN documentation](https://supabase.com/docs/guides/storage/cdn/smart-cdn#signed-urls-and-cdn-caching) (outside page, read by Claude's page reader; not a quoted fact of the row).

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch10_gap_fill_fixes_r2.jsonl --reviewer "Yassin Lahssini"`: 5 added; row 22 stayed pending (`fix`).
- `python scripts/candidates.py apply --candidates data/candidates/batch10_gap_fill_fixes_r3.jsonl --reviewer "Yassin Lahssini"`: 1 added.
- Both run a second time: 0 added.

## Verified after saving (actual results)

- Each of the 6 has exactly one brief and one review. Question, answer, leakage keys and attribution equal the version he approved (row 22: revision 3, not revision 2); reviewer, scores and notes equal his message; the source fingerprint equals the pinned page; every quoted fact is carried into the review with the license.
- Counts: 214 approved records (14 superseded), **200 current examples**. **Batch 10: 30 of 30 approved.**
- Dataset check over the 200 current examples (150 reviewed labels + 50 draft labels from batches 9 and 10, which are pending): 0 FAIL, 0 WARN. Batch 10 alone: 0 FAIL, 2 small-sample balance WARN. Mechanical checks on the final 30: 0 FAIL, 18 FLAG (all "same document"). Quotes 98 of 98. No held-out overlap. 199 project tests pass.
- Example approvals only. The batch 9 and batch 10 label decisions are separate and pending.
