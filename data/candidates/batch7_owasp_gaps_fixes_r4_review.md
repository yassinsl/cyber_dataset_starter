# Review sheet: batch7_owasp_gaps_fixes_r4.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 7, revision 4, 2026-12-02)

- **Revision requested by Yassin Lahssini** (review message part 3, `batch7_review_message_2026-12-02_part3.md`) for original row 7, from revision 3. AI-generated draft (Claude), **pending your review**. You can fill the box here or in `batch7_review_form_2026-12-02_row7.md`.
- **Checker (`candidates.py check`):** 0 FAIL, 0 FLAG. Quotes: 8 of 8 word for word in the pinned OWASP page, 0 after normalization, 0 missing (same as revision 3). Answer 250 words.
- **Label unchanged** (`partial · yes = safe · no`). Question unchanged. Everything after the opening paragraph is identical to revision 3. Held-out: no shared document or leakage key.
- **Source check of the new wording:** the pinned page says to cover the request body, to verify the HMAC before any field influences a decision, to deduplicate on event ID and never on `(event_id, timestamp)`, and names events re-signed with fresh timestamps. It has no sentence on what a verified HMAC proves, and none on simultaneous deliveries or check-then-insert races, so your two sentences are not quoted claims: they are your wording (general reasoning, consistent with the page).
- **Tests in the answer are proposed.** Claude did not run them.

## 1. cyber-adcallback-001

**ai_security / advanced / explanation**  ·  checks: **OK**

Source: [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 7 in the first sheet. Base version: revision 3. Status: **Revision requested by Yassin Lahssini.** Revision 4 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Keep the label `partial · yes = safe · no`. Make two wording edits in the opening paragraph: 1. Replace “No, only against forgery” with “No, verifying the HMAC authenticates the signed body under the partner’s key. A valid callback can still be counted twice.” 2. Describe the concurrency risk conditionally: “If the duplicate check and insert are separate, simultaneous deliveries could trigger a second payout and a second training label.” Keep the stable partner/event ID, atomic reservation, separate payout and label tracking, retention for the full credit-eligibility period, and all three proposed test cases. Check the revised wording against the pinned OWASP source and run the candidate checker. Return the revised row 7 for my decision.
- What changed: Opening paragraph only. (1) "No, only against forgery" is replaced with your two sentences, word for word. (2) The concurrency risk is now your conditional sentence, word for word, replacing "two simultaneous deliveries can both pass a check-then-insert, so one conversion is paid and labeled twice". Claude's connecting wording, shortened to stay within 250 words: "That part is sound: the partner signs, and your receiver verifies the HMAC over the full body ..." became "You verify the full body before reading any field ..." (your new opening already names the partner's key); the fresh-timestamp point now reads "a re-signed event with a fresh timestamp passes your check as new" instead of naming the threat table and "A fresh timestamp doesn't make a new conversion". Everything after the opening paragraph is unchanged: the stable `(partner, stable event ID)` key, its atomic reservation, separate payout and label tracking, retention for as long as the conversion can still receive credit, and all three proposed test cases. Label and quotes unchanged.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no (unchanged).
- Quotes: unchanged from revision 3. Your two new sentences have no matching passage in the pinned page (see "Source check" above).
- Tests in the answer: proposed; Claude did not run them.

**Opening paragraph before (revision 3):** No, only against forgery. That part is sound: the partner signs, and your receiver verifies the HMAC over the full body before reading any field, as the cheat sheet on AI-powered advertising systems asks, and rejects expired callbacks. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`, and its threat table names events re-signed with fresh timestamps to over-credit. A fresh timestamp doesn't make a new conversion, and two simultaneous deliveries can both pass a check-then-insert, so one conversion is paid and labeled twice.

**Opening paragraph after (revision 4):** No, verifying the HMAC authenticates the signed body under the partner's key. A valid callback can still be counted twice. You verify the full body before reading any field, as the cheat sheet on AI-powered advertising systems asks, and reject expired callbacks. But the guide says to deduplicate on event ID, never on `(event_id, timestamp)`; a re-signed event with a fresh timestamp passes your check as new. If the duplicate check and insert are separate, simultaneous deliveries could trigger a second payout and a second training label.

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

### Claims to check against the source

1. **Claim:** A callback is money and a label
   **Source says:** "Every outcome callback is money and a training label in one packet."

2. **Claim:** Cover the body
   **Source says:** "Cover the request body, not only the named fields."

3. **Claim:** Verify before use
   **Source says:** "Verify HMAC before any payload field influences a control-flow decision."

4. **Claim:** Deduplicate on event ID only
   **Source says:** "Deduplicate on event ID, never on `(event_id, timestamp)`."

5. **Claim:** Threat: re-signing with fresh timestamps
   **Source says:** "`impression_id` re-signed with fresh timestamps to over-credit"

6. **Claim:** Keep dedupe records long enough
   **Source says:** "Retain deduplication records for at least the entire signature-acceptance period, including clock skew, and for any longer retry period agreed with the partner."

7. **Claim:** Reject expired callbacks
   **Source says:** "Reject expired callbacks"

8. **Claim:** Separate settlement from labels
   **Source says:** "Separate financial settlement from training-label materialization."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer explains what the HMAC authenticates and why a fresh timestamp can lead to duplicate credit. The proposed tests cover simultaneous delivery, interruption after payout, and late redelivery. Each expects exactly one payout and one training label.
```
