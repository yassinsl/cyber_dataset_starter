# Batch 7 approval record, part 3 (2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini recorded two decisions against revision 3 in chat ("Please record these two Batch 7 decisions against revision 3"); copy word for word in `batch7_review_message_2026-12-02_part3.md`. Both rows were matched by row number, example ID and version before anything was written.

| Row | Example ID | Version | Decision | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|---|---|
| 11 | `cyber-identitycookie-001` | revision 3 (`batch7_owasp_gaps_fixes_r3.jsonl`) | approve | 5 / 5 / 5 | The five-minute validation interval is explicit. Testing both original cookies at minute 6, before either ticket expires, distinguishes password-change revocation from ordinary expiry. Save revision 3 as reviewed. |
| 7 | `cyber-adcallback-001` | revision 3 | fix | — | Keep the label `partial · yes = safe · no`. Make two wording edits in the opening paragraph: 1. Replace “No, only against forgery” with “No, verifying the HMAC authenticates the signed body under the partner’s key. A valid callback can still be counted twice.” 2. Describe the concurrency risk conditionally: “If the duplicate check and insert are separate, simultaneous deliveries could trigger a second payout and a second training label.” Keep the stable partner/event ID, atomic reservation, separate payout and label tracking, retention for the full credit-eligibility period, and all three proposed test cases. Check the revised wording against the pinned OWASP source and run the candidate checker. Return the revised row 7 for my decision. |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch7_owasp_gaps_fixes_r3.jsonl --reviewer "Yassin Lahssini"`: 1 added (identitycookie); adcallback stayed pending (`fix`).
- Run a second time: 0 added, identitycookie reported as already applied.

## Verified after saving

- identitycookie has exactly one brief and one review; question and answer equal revision 3; reviewer, scores and note equal his message.
- Counts: 143 approved records, **129 current examples**; batch 7: **19 of 20 approved**, 1 pending (row 7, revision 4 drafted). No duplicate IDs.
- Example approval only. Verdict-label review for the approved batch 7 rows stays separate and pending.
