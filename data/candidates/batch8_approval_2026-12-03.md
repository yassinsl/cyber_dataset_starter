# Batch 8 approval record, part 2 (2026-12-03)

**Reviewer: Yassin Lahssini** · Draft author: Claude

On 2026-12-03 Yassin pasted a review recommending approval of seven revision 1 rows. Claude did not record it as a decision and asked: "Do you approve rows 4, 5, 8, 13, 15, 17 and 19 with the pasted scores and notes?" He replied, word for word: "Yes, approve all 7". Copy of both messages: `batch8_review_message_2026-12-03.md`. Each row was matched by row number, example ID and version before anything was written.

| Row | Example ID | Version | Accuracy / Evidence / Clarity | Note (from the pasted review, approved as his decision) |
|---:|---|---|---|---|
| 4 | `cyber-cachedeception-001` | revision 1 | 5 / 5 / 5 | The answer now identifies the condition for cross-user disclosure: the CDN must reuse the same cached response across users. The proposed test uses fictitious data on an isolated route. |
| 5 | `cyber-corsallow-001` | revision 1 | 5 / 5 / 5 | The question now asks specifically about a browser outside the two allowed origins. The actual request checks the session, and the positive test uses a simple credentialed GET. |
| 8 | `cyber-securitytxt-001` | revision 1 | 5 / 5 / 5 | The missing Expires field and the absence of a documented security escalation path are both supported by the scenario. |
| 13 | `cyber-spraying-001` | revision 1 | 5 / 5 / 5 | The failure pattern supports suspected spraying. The answer correctly treats each successful sign-in as a separate attribution question and identifies the evidence to check. |
| 15 | `cyber-tdeonly-001` | revision 1 | 5 / 5 / 5 | The answer ties potential plaintext exposure to the application role’s read permission and uses fictitious IDs to test that distinction. |
| 17 | `cyber-k8ssecret-001` | revision 1 | 5 / 5 / 5 | Rotation is the immediate action. Testing that the old password fails and the application works with the replacement gives a meaningful success condition. |
| 19 | `cyber-antiforgery-001` | revision 1 | 5 / 5 / 5 | Both proposed requests are authenticated. Comparing a missing token with a valid token on a disposable account tests the actual antiforgery filter. |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch8_web_logs_crypto_fixes.jsonl --reviewer "Yassin Lahssini"`: 7 added; rows 2, 7, 10, 11, 16 stayed pending (`fix`, revision 2 drafted).
- Run a second time: 0 added, all 7 reported as already applied.

## Verified after saving

- Each of the 7 has exactly one brief and one review; question and answer equal revision 1; reviewer, scores and notes match.
- Counts: 159 approved records, **145 current examples**; batch 8: 15 of 20 approved, 5 at revision 2 pending his review.
- Example approvals only. The batch 8 label decision is separate and pending.
