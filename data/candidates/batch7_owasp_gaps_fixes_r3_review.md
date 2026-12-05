# Review sheet: batch7_owasp_gaps_fixes_r3.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 7, revision 3, 2026-12-02)

- **Revision requested by Yassin Lahssini** (review message part 2, `batch7_review_message_2026-12-02_part2.md`) for original rows 7 and 11, each from revision 2. Each is an **AI-generated draft (Claude), pending your review**. You can fill these boxes here or in `batch7_review_form_2026-12-02_rows7_11.md`.
- **Checker (`candidates.py check`):** 0 FAIL, 0 FLAG. Quotes: 13 of 13 word for word in the pinned OWASP pages, 0 after normalization, 0 missing; the quotes are the same as in revision 2. Answers 250 words each.
- **Labels unchanged** (row 7 `partial · yes = safe · no`, row 11 `secure · yes = problem · no`). **Held-out:** no shared document or leakage key; highest similarity 0.01.
- **Tests in the answers are proposed.** Claude did not run them. Links you gave are listed per row; Claude did not check them word for word.

## 1. cyber-adcallback-001

**ai_security / advanced / explanation**  ·  checks: **OK**

Source: [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 7 in the first sheet. Base version: revision 2. Status: **Revision requested by Yassin Lahssini.** Revision 3 (AI draft, Claude, 2026-12-02), pending your review.
- **Revision 4 drafted (2026-12-02)** after your fix request recorded in the box below: `batch7_owasp_gaps_fixes_r4.jsonl`. Review revision 4 in `batch7_review_form_2026-12-02_row7.md`.
- Your request (word for word): **Row 7 · `cyber-adcallback-001` · fix.** Start from R2 and keep `partial · yes = safe · no`. Restore the R1 requirement to retain the settlement record **for as long as the same conversion can still receive credit**. The signature-acceptance window, clock skew and agreed retry period are minimums. Preserve the stable partner/event ID, atomic reservation and separate progress tracking for payout and labeling. Add a proposed synthetic test where an already-paid conversion arrives with a fresh valid signature after the normal retry window but while it is still eligible for credit. The expected outcome is exactly one payout and one training label across both deliveries. [OWASP advertising callback guidance](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html)
- What changed: Retention restored from revision 1 in your words: keep the settlement record for as long as the same conversion can still receive credit; the signature-acceptance period, clock skew and agreed retry period are only minimums. Kept: the stable `(partner, stable event ID)` key, its atomic reservation, and separate progress tracking for payout and label. The proposed synthetic test now adds a late delivery: an already-paid conversion sent again with a fresh valid signature after the normal retry window, while still eligible for credit; expected exactly one payout and one training label. The earlier "same event ID with a new timestamp" step is covered by that late delivery. Label unchanged (partial).
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no (unchanged).
- Quotes: unchanged from revision 2.
- Links you gave (not checked word for word by Claude): [OWASP advertising callback guidance](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 2)</summary>

No, only against forgery. That part is sound: the partner signs, and your receiver verifies the HMAC over the full body before reading any field, as the cheat sheet on AI-powered advertising systems asks, and rejects expired callbacks. Double counting is not covered. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`, and its threat table names events re-signed with fresh timestamps to over-credit. A fresh timestamp does not make a new conversion, and two simultaneous deliveries can both pass a check-then-insert. Each callback is money and a training label, so both get counted twice.

Fix it:
- Atomically reserve `(partner, stable event ID)`, for example with a unique constraint, before any payout or label.
- Make it a durable event record tracking each downstream step, payout and label, under its own stable identifier, for example an idempotency key sent with the payout. A retry then does only the missing work: if the payout succeeded and the process stopped before writing the label, it writes the label without paying again.
- Retain them for at least the signature-acceptance period plus clock skew and any agreed retry period, as the guide says.
- Keep settlement separate from labeling.

Test, with synthetic events: send two correctly signed deliveries of one event at once, then the same event ID with a new timestamp; confirm one payout and one label. Then stop the process between payout and label, retry, and confirm the label is written and no second payout is made.

</details>

### Question

Ad partners send us conversion callbacks. Each one pays the partner and also becomes a training label for our bidding model. Each partner signs its callbacks with an HMAC-SHA256 key it shares with us, and our receiver verifies that signature over the exact request body bytes before reading any field. We also reject callbacks older than five minutes and skip duplicates whose `(event_id, timestamp)` pair we have already seen. Are we protected against forged and double-counted callbacks?

### Answer

No, only against forgery. That part is sound: the partner signs, and your receiver verifies the HMAC over the full body before reading any field, as the cheat sheet on AI-powered advertising systems asks, and rejects expired callbacks. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`, and its threat table names events re-signed with fresh timestamps to over-credit. A fresh timestamp doesn't make a new conversion, and two simultaneous deliveries can both pass a check-then-insert, so one conversion is paid and labeled twice.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the label `partial · yes = safe · no`. Make two wording edits in the opening paragraph: 1. Replace “No, only against forgery” with “No, verifying the HMAC authenticates the signed body under the partner’s key. A valid callback can still be counted twice.” 2. Describe the concurrency risk conditionally: “If the duplicate check and insert are separate, simultaneous deliveries could trigger a second payout and a second training label.” Keep the stable partner/event ID, atomic reservation, separate payout and label tracking, retention for the full credit-eligibility period, and all three proposed test cases. Check the revised wording against the pinned OWASP source and run the candidate checker. Return the revised row 7 for my decision.
```

---

## 2. cyber-identitycookie-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 11 in the first sheet. Base version: revision 2. Status: **Revision requested by Yassin Lahssini.** Revision 3 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): **Row 11 · `cyber-identitycookie-001` · fix.** Start from R2. Make the **five-minute security-stamp validation interval explicit in the scenario’s configuration**, keeping the 30-minute ticket lifetime. Update the proposed test: at minute 0, sign in the account under test and a separate control account. Change the first account’s password. At minute 6, send an authenticated request using each original cookie. The changed account’s still-unexpired ticket should be rejected; the control account’s same-age ticket should be accepted. This distinguishes stamp revocation from ordinary expiry and supports `secure · yes = problem · no` for the three controls named in the question. [Microsoft validation interval](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.identity.securitystampvalidatoroptions.validationinterval) · [ASP.NET Core stamp validator](https://github.com/dotnet/aspnetcore/blob/v10.0.0/src/Identity/Core/src/SecurityStampValidator.cs)
- What changed: The question's configuration now sets the five-minute security-stamp validation interval explicitly (`SecurityStampValidatorOptions.ValidationInterval`), with the 30-minute ticket lifetime kept. The test now uses an account under test and a separate control account signed in at minute 0; after the first account's password change, both original cookies are sent at minute 6: the changed account's still-unexpired ticket should be rejected and the control account's same-age ticket accepted, separating stamp revocation from ordinary expiry. The answer says the five-minute interval controls when an existing cookie is next validated. Label unchanged (secure).
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no (unchanged).
- Quotes: unchanged from revision 2.
- Links you gave (not checked word for word by Claude): [Microsoft validation interval](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.identity.securitystampvalidatoroptions.validationinterval); [ASP.NET Core stamp validator](https://github.com/dotnet/aspnetcore/blob/v10.0.0/src/Identity/Core/src/SecurityStampValidator.cs).
- Test in the answer: proposed; Claude did not run it.

### Question before (revision 2)

In our ASP.NET Core app we configure the Identity cookie like this:

```csharp
services.ConfigureApplicationCookie(o => {
    o.Cookie.HttpOnly = true;
    o.Cookie.SecurePolicy = CookieSecurePolicy.Always;
    o.Cookie.SameSite = SameSiteMode.Lax;
    o.ExpireTimeSpan = TimeSpan.FromMinutes(30);
    o.SlidingExpiration = true;
});
```

Password and email changes go through `UserManager` methods that update the security stamp, and security stamp validation is left on. Looking only at the cookie flags, the idle timeout and the security stamp validation, is anything missing?

<details><summary>Answer before (revision 2)</summary>

No, for those three controls nothing in what you show conflicts with the .NET Security cheat sheet. It asks you to set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`, to choose `SameSite` to fit your sign-in flow, and to set an appropriate `ExpireTimeSpan`. It also asks that security-sensitive changes update the user's security stamp and that stamp validation stays enabled; you have both.

Two limits to know, both stated in the guide:
- `HttpOnly` stops scripts from reading the cookie, but does not stop injected scripts from making authenticated requests, so XSS defenses still matter.
- With sliding expiration, activity renews the ticket, so your 30 minutes is an idle limit, not an absolute session limit. An absolute lifetime is a separate control this question does not cover.

A password change updates the stamp at once, but an existing cookie is rejected only at its next stamp validation, so revocation is not necessarily immediate.

Keep it that way:
- If you add federated sign-in, test it before tightening `SameSite`.
- Call `UpdateSecurityStampAsync` for any sensitive change that does not already update the stamp.

Test: sign in on two browsers and change the password in the first. Once stamp validation is due, have the second browser send an authenticated request, and confirm its old cookie is rejected on that request. Inspect the cookie and confirm `HttpOnly`, `Secure` and `SameSite=Lax`.

</details>

### Question (revision 3)

In our ASP.NET Core app we configure the Identity cookie and stamp validation like this:

```csharp
services.ConfigureApplicationCookie(o => {
    o.Cookie.HttpOnly = true;
    o.Cookie.SecurePolicy = CookieSecurePolicy.Always;
    o.Cookie.SameSite = SameSiteMode.Lax;
    o.ExpireTimeSpan = TimeSpan.FromMinutes(30);
    o.SlidingExpiration = true;
});
services.Configure<SecurityStampValidatorOptions>(o =>
    o.ValidationInterval = TimeSpan.FromMinutes(5));
```

Password and email changes go through `UserManager` methods that update the security stamp, and security stamp validation is on, with the five-minute interval shown. Looking only at the cookie flags, the idle timeout and the security stamp validation, is anything missing?

### Answer

No, for those three controls nothing in what you show conflicts with the .NET Security cheat sheet. It asks you to set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`, to choose `SameSite` to fit your sign-in flow, and to set an appropriate `ExpireTimeSpan`. It also asks that security-sensitive changes update the user's security stamp and that stamp validation stays enabled; you have both.

Two limits to know, both stated in the guide:
- `HttpOnly` stops scripts from reading the cookie, but does not stop injected scripts from making authenticated requests, so XSS defenses still matter.
- With sliding expiration, activity renews the ticket, so your 30 minutes is an idle limit, not an absolute session limit. An absolute lifetime is a separate control this question does not cover.

A password change updates the stamp at once, but an existing cookie is rejected only at its next stamp validation, set by your five-minute interval, so revocation is not immediate.

Keep it that way:
- If you add federated sign-in, test it before tightening `SameSite`.
- Call `UpdateSecurityStampAsync` for any sensitive change that does not already update the stamp.

Test: at minute 0, sign in the account under test and a control account, and keep both cookies. Change the first account's password. At minute 6, send an authenticated request with each original cookie. The changed account's still-unexpired ticket should be rejected and the control account's same-age ticket accepted, separating stamp revocation from ordinary expiry. Inspect the cookie for `HttpOnly`, `Secure` and `SameSite=Lax`.

### Claims to check against the source

1. **Claim:** HttpOnly and Secure always
   **Source says:** "Set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`."

2. **Claim:** HttpOnly limit
   **Source says:** "`HttpOnly` prevents script access to the cookie, but does not stop injected scripts from making authenticated requests."

3. **Claim:** Sliding expiration is not an absolute limit
   **Source says:** "With `SlidingExpiration = true`, activity renews the authentication ticket; it is not an absolute session limit."

4. **Claim:** Update the security stamp
   **Source says:** "Ensure security-sensitive changes update the user's security stamp"

5. **Claim:** Revocation at next validation
   **Source says:** "Existing cookies are rejected at the next stamp validation, subject to `SecurityStampValidatorOptions.ValidationInterval`; revocation is not necessarily immediate."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The five-minute validation interval is explicit. Testing both original cookies at minute 6, before either ticket expires, distinguishes password-change revocation from ordinary expiry. Save revision 3 as reviewed.
```
