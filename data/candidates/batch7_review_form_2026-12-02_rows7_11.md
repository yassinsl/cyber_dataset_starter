# Batch 7 review form (rows 7 and 11, revision 3, 2026-12-02)

**Reviewer: Yassin Lahssini**

> **Decisions recorded (2026-12-02):** from Yassin Lahssini's chat message (copy `batch7_review_message_2026-12-02_part3.md`). Row 11 approved and saved (`batch7_approval_2026-12-02_part3.md`); row 7 marked `fix`, and its revision 4 is reviewed in `batch7_review_form_2026-12-02_row7.md`.

Fill in the box under each row, then say in chat that the form is ready. Your answers will be copied, word for word,
into `batch7_owasp_gaps_fixes_r3_review.md`, and only what you approve will be saved. Keep each answer on the same line.

To approve a row, enter `approve`, three scores from 1 to 5, and a note of at least 20 characters describing what you checked. Approval requires at least 4 on each score.

To request a fix, enter `fix` and describe the specific change. You can leave the scores blank. An empty decision keeps the row pending.

- Draft author: both answers are AI drafts by Claude. The tests in them are proposed and were not run.
- Batch 7 so far: 18 of 20 approved and saved; these 2 are the rest. Row numbers are the original batch 7 row numbers.
- Your fix requests, the revision 2 text and the sources are in `batch7_owasp_gaps_fixes_r3_review.md`.

| Row | Example ID | Version | Suggested label | What changed from revision 2 |
|---:|---|---|---|---|
| 7 | `cyber-adcallback-001` | revision 3 | partial · yes = safe · no | Settlement record kept while the conversion can still receive credit (guide periods are minimums); late re-delivery with a fresh valid signature added to the test |
| 11 | `cyber-identitycookie-001` | revision 3 | secure · yes = problem · no | Five-minute validation interval in the configuration; test with a control account at minute 6 separates stamp revocation from expiry |

---

## 7. cyber-adcallback-001

**Version:** revision 3 · **Suggested label:** partial · yes = safe · no · **Source:** [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r3_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 3 applies the requested changes; awaiting his decision.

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

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the label `partial · yes = safe · no`. Make two wording edits in the opening paragraph: 1. Replace “No, only against forgery” with “No, verifying the HMAC authenticates the signed body under the partner’s key. A valid callback can still be counted twice.” 2. Describe the concurrency risk conditionally: “If the duplicate check and insert are separate, simultaneous deliveries could trigger a second payout and a second training label.” Keep the stable partner/event ID, atomic reservation, separate payout and label tracking, retention for the full credit-eligibility period, and all three proposed test cases. Check the revised wording against the pinned OWASP source and run the candidate checker. Return the revised row 7 for my decision.
```

---

## 11. cyber-identitycookie-001

**Version:** revision 3 · **Suggested label:** secure · yes = problem · no · **Source:** [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r3_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 3 applies the requested changes; awaiting his decision.

### Question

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The five-minute validation interval is explicit. Testing both original cookies at minute 6, before either ticket expires, distinguishes password-change revocation from ordinary expiry. Save revision 3 as reviewed.
```

---
