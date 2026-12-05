# Batch 8 approval record (2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved 8 batch 8 examples as written ("Approve these eight rows as written") and requested fixes for the other 12. His message is copied word for word in `batch8_review_message_2026-12-02.md`. Each row was matched by row number and example ID before anything was written.

| Row | Example ID | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|
| 1 | `cyber-sessionlogout-001` | 5 / 5 / 5 | Clearing the browser cookie leaves the Redis session usable. The proposed check verifies server-side invalidation. |
| 3 | `cyber-headersnginx-001` | 5 / 5 / 5 | In the stated server block, hiding the upstream frame header prevents a duplicate, and `always` covers error responses. |
| 6 | `cyber-uuidids-001` | 5 / 5 / 5 | An unguessable document ID still needs object-level authorization. Looking up the document within the caller’s permitted set addresses the finding. |
| 9 | `cyber-abusecase-001` | 5 / 5 / 5 | The answer connects abuse cases to requirements, accepted risks, and tests, and identifies the OWASP sheet as historical. |
| 12 | `cyber-domainfront-001` | 5 / 5 / 5 | The SNI and Host mismatch warrants investigation. The answer checks the tool, destination, and local baseline before attributing malicious intent. |
| 14 | `cyber-bruteone-001` | 5 / 5 / 4 | Seven failures followed by success leave the cause uncertain. The cited thresholds are examples, and the device, account activity, and customer confirmation provide better evidence. |
| 18 | `cyber-sqlparam-001` | 5 / 5 / 4 | The fixed SQL text and bound status parameter support the verdict. The security property is that the input cannot alter the query structure. |
| 20 | `cyber-threatstale-001` | 5 / 5 / 5 | The original threat model covers earlier flows. The new webhooks and partner API introduce trust boundaries that need review. |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch8_web_logs_crypto.jsonl --reviewer "Yassin Lahssini"`: 8 added; the 12 `fix` rows stayed pending.
- Run a second time: 0 added, all 8 reported as already applied.

## Verified after saving

- Each of the 8 has exactly one brief and one review; question, answer and leakage keys equal the original draft; reviewer, scores and note equal his table.
- Counts: 152 approved records, **138 current examples**; batch 8: 8 of 20 approved, 12 at revision 1 pending his review.
- Example approvals only. The verdict-label decision for batch 8 is separate and pending.
