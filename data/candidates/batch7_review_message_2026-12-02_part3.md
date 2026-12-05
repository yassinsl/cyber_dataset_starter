# Batch 7 review message, part 3 (2026-12-02)

**Reviewer: Yassin Lahssini** · sent in chat · decisions against revision 3 (`batch7_owasp_gaps_fixes_r3.jsonl`, sha256 `c25122eb114474eab72f8721dc01e3e97c44ad029122dd335722f7bb513ed93a`).

Recorded word for word in `batch7_review_form_2026-12-02_rows7_11.md` and `batch7_owasp_gaps_fixes_r3_review.md`: row 11 `approve` 5/5/5 with his note; row 7 `fix` with his instructions as the note (line breaks joined with spaces, because a box answer is one line).

Copied word for word below.

---

Please record these two Batch 7 decisions against revision 3.
Row 11 · `cyber-identitycookie-001` · approve
Accuracy 5, evidence 5, clarity 5.
Review note: The five-minute validation interval is explicit. Testing both original cookies at minute 6, before either ticket expires, distinguishes password-change revocation from ordinary expiry. Save revision 3 as reviewed.
Row 7 · `cyber-adcallback-001` · fix
Keep the label `partial · yes = safe · no`. Make two wording edits in the opening paragraph:

1. Replace “No, only against forgery” with “No, verifying the HMAC authenticates the signed body under the partner’s key. A valid callback can still be counted twice.”
2. Describe the concurrency risk conditionally: “If the duplicate check and insert are separate, simultaneous deliveries could trigger a second payout and a second training label.”

Keep the stable partner/event ID, atomic reservation, separate payout and label tracking, retention for the full credit-eligibility period, and all three proposed test cases. Check the revised wording against the pinned OWASP source and run the candidate checker. Return the revised row 7 for my decision.
After saving row 11 once, confirm the expected totals of 19 of 20 Batch 7 rows approved and 129 current examples overall.
