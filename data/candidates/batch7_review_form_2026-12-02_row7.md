# Batch 7 review form (row 7, revision 4, 2026-12-02)

**Reviewer: Yassin Lahssini**

> **Decision recorded (2026-12-02):** from Yassin Lahssini's chat message (copy `batch7_review_message_2026-12-02_part4.md`). Row 7 approved against revision 4 and saved (`batch7_approval_2026-12-02_part4.md`). Batch 7: 20 of 20 approved.

Fill in the box, then say in chat that the form is ready. Your answer will be copied, word for word,
into `batch7_owasp_gaps_fixes_r4_review.md`, and it will be saved only if you approve it. Keep each answer on the same line.

To approve, enter `approve`, three scores from 1 to 5, and a note of at least 20 characters describing what you checked. Approval requires at least 4 on each score.

To request a fix, enter `fix` and describe the specific change. An empty decision keeps the row pending.

- Draft author: the answer is an AI draft by Claude, with your two sentences word for word. The tests in it are proposed and were not run.
- Batch 7 so far: 19 of 20 approved and saved; this is the last row. Row number is the original batch 7 row number.
- What changed: only the opening paragraph (your two sentences, plus shortened connecting wording). The fix list, the label and all three proposed tests are as in revision 3.
- Your request, the revision 3 opening and the source check are in `batch7_owasp_gaps_fixes_r4_review.md`.

---

## 7. cyber-adcallback-001

**Version:** revision 4 · **Suggested label:** partial · yes = safe · no · **Source:** [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r4_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 4 applies the requested changes; awaiting his decision.

### Question

Ad partners send us conversion callbacks. Each one pays the partner and also becomes a training label for our bidding model. Each partner signs its callbacks with an HMAC-SHA256 key it shares with us, and our receiver verifies that signature over the exact request body bytes before reading any field. We also reject callbacks older than five minutes and skip duplicates whose `(event_id, timestamp)` pair we have already seen. Are we protected against forged and double-counted callbacks?

### Answer

No, verifying the HMAC authenticates the signed body under the partner's key. A valid callback can still be counted twice. You verify the full body before reading any field, as the cheat sheet on AI-powered advertising systems asks, and reject expired callbacks. But the guide says to deduplicate on event ID, never on `(event_id, timestamp)`; a re-signed event with a fresh timestamp passes your check as new. If the duplicate check and insert are separate, simultaneous deliveries could trigger a second payout and a second training label.

Fix it:
- Atomically reserve `(partner, stable event ID)`, for example with a unique constraint, before any payout or label.
- Make it a durable event record tracking payout and label separately, each under its own stable identifier, such as an idempotency key for the payout. A retry then does only the missing work: if the payout succeeded and the process stopped before the label, it writes the label without paying again.
- Keep that settlement record for as long as the same conversion can still receive credit. The guide's signature-acceptance period, clock skew and agreed retry period are only minimums.
- Keep settlement separate from labeling.

Test, with synthetic events:
- Send two signed deliveries of one event at once.
- Stop the process between payout and label, then retry.
- After the normal retry window, while the paid conversion can still receive credit, send it again with a fresh valid signature.
Each time, confirm exactly one payout and one training label.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer explains what the HMAC authenticates and why a fresh timestamp can lead to duplicate credit. The proposed tests cover simultaneous delivery, interruption after payout, and late redelivery. Each expects exactly one payout and one training label.
```
