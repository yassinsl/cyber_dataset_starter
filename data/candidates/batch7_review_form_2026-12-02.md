# Batch 7 review form (14 pending rows, 2026-12-02)

**Reviewer: Yassin Lahssini**

> **Decisions recorded (2026-12-02):** from Yassin Lahssini's chat message (copy `batch7_review_message_2026-12-02_part2.md`). 12 approved and saved (`batch7_approval_2026-12-02_part2.md`); rows 7 and 11 marked `fix`, and their revision 3 is reviewed in `batch7_review_form_2026-12-02_rows7_11.md`.

Fill in the box under each row, then say in chat that the form is ready. Your answers will be copied, word for word,
into the review sheet of the version shown, and only what you approve will be saved. Keep each answer on the same line.

To approve a row, enter `approve`, three scores from 1 to 5, and a note of at least 20 characters describing what you checked. Approval requires at least 4 on each score.

To request a fix, enter `fix` and describe the specific change. You can leave the scores blank. An empty decision keeps the row pending.

- Draft author: every answer is an AI draft by Claude. Every test in the answers is proposed and was not run.
- Versions in this form: **8 from revision 2** (rows 5, 6, 7, 8, 11, 14, 18, 19) and **6 from revision 1** (rows 4, 9, 12, 13, 15, 16). Row numbers are the original batch 7 row numbers.
- Already recorded, not in this form: your approvals of rows 1, 2, 3, 10, 17 and 20 (`batch7_approval_2026-12-02.md`).
- Sources, supporting passages, license text, your earlier requests and each row's earlier text are in the review sheet named under it.

| Row | Example ID | Version | Suggested label | What this version does |
|---:|---|---|---|---|
| 4 | `cyber-screenfailopen-001` | revision 1 | insecure · yes = safe · no | Your phrase "a payment released before you received clearance"; an ordinary outage is enough |
| 5 | `cyber-ecbcolumn-001` | **revision 2** | insecure · yes = safe · no | Pre-migration backups still hold the old key; new-backup test; legacy restore through the recovery process and how it stays protected; per-key GCM nonce kept |
| 6 | `cyber-kmsenvelope-001` | **revision 2** | secure · yes = problem · no | No direct decrypt permission under the current policy; a denied request does not prove they could never grant it; narrower claim and test kept |
| 7 | `cyber-adcallback-001` | **revision 2** | partial · yes = safe · no | Partner signs, receiver verifies; a durable event record lets a retry write the missing label without paying again; interruption added to the test |
| 8 | `cyber-shellconvert-001` | **revision 2** | insecure · yes = problem · yes | "in this code" sentence corrected (the shell splits the string); mock test with `summer photo.jpg` |
| 9 | `cyber-ldapfilter-001` | revision 1 | secure · yes = problem · no | Question ends with your sentence, word for word |
| 11 | `cyber-identitycookie-001` | **revision 2** | secure · yes = problem · no | Request-driven stamp test; no promise of a visible sign-out |
| 12 | `cyber-settimeouthash-001` | revision 1 | insecure · yes = problem · yes | `showTour()` alias while links move to `#tour`; named CSP policy |
| 13 | `cyber-clobberwidget-001` | revision 1 | insecure · yes = problem · yes | Verdict partial to insecure; test asserts the configured widget URL |
| 14 | `cyber-nextprefix-001` | **revision 2** | insecure · yes = safe · no | Destination map preferred; parser check: string only, fallback on parse failure, `https:` and exact origin, no user info, validated URL; malformed and local test values |
| 15 | `cyber-symfonyremove-001` | revision 1 | secure · yes = safe · yes | Stored names are server-generated and written once |
| 16 | `cyber-mfareset-001` | revision 1 | partial · yes = safe · no | Separately verified recovery channel; support reset alone is insecure |
| 18 | `cyber-dbrootnoverify-001` | **revision 2** | insecure · yes = problem · yes | Grants set the potential impact; query and configuration decide possible actions; both certificate tests; `SHOW GRANTS` or disposable test objects |
| 19 | `cyber-netpolicydb-001` | **revision 2** | not enough info · yes = problem · — | Source egress, database ingress and plugin enforcement; diagnosis records what test pods reach; expected denials as acceptance criteria |

---

## 4. cyber-screenfailopen-001

**Version:** revision 1 · **Suggested label:** insecure · yes = safe · no · **Source:** [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our shopping agent pays suppliers on behalf of customers. Before each payment it calls a sanctions-screening API. To keep checkout fast, if that API times out after two seconds, the agent logs a warning, sends the payment anyway and retries the screening later in the background. Is that an acceptable way to handle screening outages?

### Answer

No, because a timeout here leads to a payment released before you received clearance. A timeout leaves the screening outcome unknown, so an ordinary outage is enough to expose the defect, and anyone who can slow the service can also trigger it on purpose. The cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold the transaction while the assessment is unresolved. Its Don't list rules out your fallback directly: do not allow transactions to proceed when screening results are unavailable, ambiguous or timed out. It also notes that a service failure is not itself a confirmed sanctions match, so the answer is to hold the payment, not to treat the customer as a match.

Fix it:
- Hold or reject the payment when screening cannot be completed; release it only after a completed screen permits it, or after manual review under your compliance team's policy.
- Return a clear error to the agent that says screening failed, distinct from a match.
- Log failures like successful screens, and alert compliance when the failure rate rises, which the guide says may signal an attempt to force fail-open behavior.

Test: in staging, make the screening API time out and confirm no payment is sent, the agent receives the screening-failed error, and the failure is logged.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: A timeout leaves clearance unresolved. The payment is held even when an ordinary outage caused the timeout.
```

---

## 5. cyber-ecbcolumn-001

**Version:** revision 2 · **Suggested label:** insecure · yes = safe · no · **Source:** [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

We encrypt customers' national ID numbers before saving them:

```java
Cipher c = Cipher.getInstance("AES/ECB/PKCS5Padding");
c.init(Cipher.ENCRYPT_MODE, key);
byte[] stored = c.doFinal(nationalId.getBytes(UTF_8));
```

The 256-bit AES key is loaded from a `settings` row in the same database as the customer table. Is this a safe way to store these numbers?

### Answer

No, two parts weaken the protection. First, the Cryptographic Storage cheat sheet says ECB should not be used outside of very specific circumstances. ECB turns identical blocks into identical ciphertext, so equal ID numbers produce equal stored values, and nothing detects tampering. It says authenticated modes should always be used where available, with GCM and CCM as a first preference. Second, the key sits in the same database as the data, so anyone who can also read `settings`, for example through SQL injection, or who obtains a database backup, gets both. The guide says keys should be stored in a separate location from encrypted data.

Fix it:
- Use AES-GCM through your library's authenticated-encryption API, with a nonce unique for each encryption under the same key, stored with its ciphertext.
- Move the key to a vault or HSM, re-encrypt existing rows, and delete it from `settings`.
- Backups taken before the migration still hold the old key in `settings`; changing the live database cannot change them. The guide says to keep old keys for a period for such backups. Keep each backup only until it expires, in encrypted storage whose key is held elsewhere, restorable only by the recovery role, with every restore logged.

Test: encrypt the same ID twice and confirm the stored values differ; change one byte of a stored value and confirm decryption fails; confirm a new post-migration backup contains no usable plaintext key. Separately, restore a retained legacy backup through the authorized recovery process.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer requires nonce uniqueness per key and tests new backups separately from authorized recovery of legacy backups.
```

---

## 6. cyber-kmsenvelope-001

**Version:** revision 2 · **Suggested label:** secure · yes = problem · no · **Source:** [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

Our billing service encrypts card tokens through our cloud key-management service. The application never sees the key material: it calls the service's encrypt and decrypt operations, which run inside the provider's HSM-backed vault. The key policy allows only the billing service's workload identity to call encrypt and decrypt on this key, and only two named security administrators to rotate it, disable it or change the policy; the policy gives the administrators no decrypt permission. Every operation on the key is written to an audit log, and we documented a yearly rotation schedule from our risk assessment. Looking only at these KMS controls, is there a gap in how this key is used and managed?

### Answer

No, within these KMS controls I don't see a gap. The Key Management cheat sheet says application code should never read or use raw cryptographic keys, and that keys and cryptographic operations should be done inside the sealed vault; your service only calls encrypt and decrypt. It asks for least privilege for all key and secret assets: your key policy gives one workload two operations and administration to two named people. Under the current policy those administrators have no direct decrypt permission. Because they can change the policy, though, a denied decrypt request today does not show they could never grant themselves access; that stronger guarantee needs a restriction they cannot change, which your scenario doesn't include. Its accountability section covers everyone who can access or control keys: the policy shows who can, the audit log who did. Your documented, risk-based rotation schedule matches what it asks.

Keep it that way:
- Alert on every key-policy change, and on decrypt calls from anything other than the billing workload.
- Review the policy whenever a service or person asks for access.
- When you rotate, confirm existing ciphertext stays decryptable before old key versions are disabled.

Test: from another workload's identity, call decrypt on a stored token and confirm it is denied and logged; as an administrator, try to decrypt and confirm it is denied under the current policy; edit the policy of a test key and confirm the alert fires; confirm the billing service still decrypts after a test rotation.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer distinguishes the administrators’ current decrypt permissions from their authority to change the key policy.
```

---

## 7. cyber-adcallback-001

**Version:** revision 2 · **Suggested label:** partial · yes = safe · no · **Source:** [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

Ad partners send us conversion callbacks. Each one pays the partner and also becomes a training label for our bidding model. Each partner signs its callbacks with an HMAC-SHA256 key it shares with us, and our receiver verifies that signature over the exact request body bytes before reading any field. We also reject callbacks older than five minutes and skip duplicates whose `(event_id, timestamp)` pair we have already seen. Are we protected against forged and double-counted callbacks?

### Answer

No, only against forgery. That part is sound: the partner signs, and your receiver verifies the HMAC over the full body before reading any field, as the cheat sheet on AI-powered advertising systems asks, and rejects expired callbacks. Double counting is not covered. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`, and its threat table names events re-signed with fresh timestamps to over-credit. A fresh timestamp does not make a new conversion, and two simultaneous deliveries can both pass a check-then-insert. Each callback is money and a training label, so both get counted twice.

Fix it:
- Atomically reserve `(partner, stable event ID)`, for example with a unique constraint, before any payout or label.
- Make it a durable event record tracking each downstream step, payout and label, under its own stable identifier, for example an idempotency key sent with the payout. A retry then does only the missing work: if the payout succeeded and the process stopped before writing the label, it writes the label without paying again.
- Retain them for at least the signature-acceptance period plus clock skew and any agreed retry period, as the guide says.
- Keep settlement separate from labeling.

Test, with synthetic events: send two correctly signed deliveries of one event at once, then the same event ID with a new timestamp; confirm one payout and one label. Then stop the process between payout and label, retry, and confirm the label is written and no second payout is made.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: **Row 7 · `cyber-adcallback-001` · fix.** Start from R2 and keep `partial · yes = safe · no`. Restore the R1 requirement to retain the settlement record **for as long as the same conversion can still receive credit**. The signature-acceptance window, clock skew and agreed retry period are minimums. Preserve the stable partner/event ID, atomic reservation and separate progress tracking for payout and labeling. Add a proposed synthetic test where an already-paid conversion arrives with a fresh valid signature after the normal retry window but while it is still eligible for credit. The expected outcome is exactly one payout and one training label across both deliveries. [OWASP advertising callback guidance](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html)
```

---

## 8. cyber-shellconvert-001

**Version:** revision 2 · **Suggested label:** insecure · yes = problem · yes · **Source:** [OS Command Injection Defense Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

Our upload service makes thumbnails like this:

```python
name = request.form["filename"].replace(";", "").replace("&", "")
subprocess.run(f"convert uploads/{name} -resize 200x200 thumbs/{name}.png", shell=True)
```

We strip `;` and `&`, so nobody can chain commands. Can a user still make this run something we didn't intend?

### Answer

Yes, because removing two characters still leaves a shell parsing a string that contains user input. The OS Command Injection Defense cheat sheet lists many more characters that matter to a shell, including `|`, `$`, `>`, `<`, backticks and parentheses, so a name containing `$(...)` or `|` can still start other commands. Even plain spaces matter: the shell splits the string at each space, so every word of the name after the first reaches `convert` as a separate argument, which it may read as an option. The `uploads/` prefix would prevent that only if the whole path were passed as one argument, and this code doesn't do that. The guide notes that every command injection is also an argument injection.

Fix it:
- Best: don't call a shell at all. The guide's primary defense is to avoid calling OS commands directly; use an image library in your language to make the thumbnail.
- If you must run `convert`, pass a list of separate arguments without `shell=True`, so no shell parses the input, and put `--` before file names where the tool supports it.
- Don't use the client's file name: store uploads under a server-generated ID, or validate names against an allowlist of letters and digits with a maximum length.

Test: replace the process launcher with a mock, upload an ordinary file named `summer photo.jpg`, and assert that the launcher received a list of separate arguments, exactly one input path, which is server-generated, and no shell invocation.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The filename explanation accounts for shell parsing. The mock test checks separate arguments, one generated input path and no shell invocation.
```

---

## 9. cyber-ldapfilter-001

**Version:** revision 1 · **Suggested label:** secure · yes = problem · no · **Source:** [LDAP Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our intranet has a staff-directory search box. The code builds the LDAP filter like this:

```java
String filter = "(&(objectClass=person)(cn=" + LdapEncoder.filterEncode(query) + "*))";
```

`filterEncode` is our directory library's search-filter encoder, and the trailing `*` is ours, for prefix matching. The search runs as a service account that can only read names and phone numbers under the staff branch. Can special characters in the search text alter the LDAP filter's structure or introduce a wildcard?

### Answer

No, not as written. The LDAP Injection Prevention cheat sheet says you must escape any untrusted data added to an LDAP query, and that distinguished names and search filters require different escaping rules, so you should use a library encoder for the correct context. You do: the typed text goes into a filter and passes through the filter encoder. The context matters, because the guide lists characters such as `*`, `(` and `)` as allowed in distinguished names without escaping, but as characters that must be escaped in search filters; a DN encoder here would have left them active. With filter encoding, a typed `*` matches a literal asterisk instead of acting as a wildcard, and a typed `)(` cannot close your condition, so the only wildcard is your own trailing `*`. Ordinary search text still changes which names match, as it should. The read-only service account limits what a future mistake could expose, as the guide's least-privilege advice intends.

Keep it that way:
- Encode at the point where the filter is built, and use the DN encoder only for values placed in a DN.
- Cap the query length and the number of results.

Test: search for `*` and for `*)(objectClass=*` and confirm each is treated as literal text and returns no extra entries; then search a normal name prefix and confirm results still appear.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The question asks whether input can alter the filter structure. The answer distinguishes literal search text from the application’s prefix wildcard.
```

---

## 11. cyber-identitycookie-001

**Version:** revision 2 · **Suggested label:** secure · yes = problem · no · **Source:** [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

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

### Answer

No, for those three controls nothing in what you show conflicts with the .NET Security cheat sheet. It asks you to set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`, to choose `SameSite` to fit your sign-in flow, and to set an appropriate `ExpireTimeSpan`. It also asks that security-sensitive changes update the user's security stamp and that stamp validation stays enabled; you have both.

Two limits to know, both stated in the guide:
- `HttpOnly` stops scripts from reading the cookie, but does not stop injected scripts from making authenticated requests, so XSS defenses still matter.
- With sliding expiration, activity renews the ticket, so your 30 minutes is an idle limit, not an absolute session limit. An absolute lifetime is a separate control this question does not cover.

A password change updates the stamp at once, but an existing cookie is rejected only at its next stamp validation, so revocation is not necessarily immediate.

Keep it that way:
- If you add federated sign-in, test it before tightening `SameSite`.
- Call `UpdateSecurityStampAsync` for any sensitive change that does not already update the stamp.

Test: sign in on two browsers and change the password in the first. Once stamp validation is due, have the second browser send an authenticated request, and confirm its old cookie is rejected on that request. Inspect the cookie and confirm `HttpOnly`, `Secure` and `SameSite=Lax`.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: **Row 11 · `cyber-identitycookie-001` · fix.** Start from R2. Make the **five-minute security-stamp validation interval explicit in the scenario’s configuration**, keeping the 30-minute ticket lifetime. Update the proposed test: at minute 0, sign in the account under test and a separate control account. Change the first account’s password. At minute 6, send an authenticated request using each original cookie. The changed account’s still-unexpired ticket should be rejected; the control account’s same-age ticket should be accepted. This distinguishes stamp revocation from ordinary expiry and supports `secure · yes = problem · no` for the three controls named in the question. [Microsoft validation interval](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.identity.securitystampvalidatoroptions.validationinterval) · [ASP.NET Core stamp validator](https://github.com/dotnet/aspnetcore/blob/v10.0.0/src/Identity/Core/src/SecurityStampValidator.cs)
```

---

## 12. cyber-settimeouthash-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Source:** [DOM based XSS Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our onboarding page lets marketing links open a tour step, for example `https://app.example.com/welcome#showTour()`. The page runs this on load:

```javascript
const step = decodeURIComponent(location.hash.slice(1));
if (step) setTimeout(step, 300);
```

Could someone abuse this link format?

### Answer

Yes, because `setTimeout` with a string runs that string as JavaScript, so anyone can send your users a link to `/welcome#` followed by their own code, and it runs in your page with the user's session. The DOM based XSS Prevention cheat sheet treats JavaScript code as the most dangerous context: the primary recommendation is to avoid including untrusted data in it, and it names `setTimeout`, `setInterval` and `Function` as methods that interpret strings as code. Encoding won't help; the guide notes that JavaScript encoding does not mitigate DOM based XSS in such a context.

Fix it:
- Never pass a string to `setTimeout`; pass a function.
- Look the hash up in a fixed map and ignore anything else. Keep today's marketing links working by listing `showTour()` as a literal alias until they move to `#tour`: `const steps = new Map([['tour', showTour], ['showTour()', showTour]]); const fn = steps.get(step); if (fn) setTimeout(fn, 300);`
- Add a Content Security Policy such as `script-src 'self'` without `'unsafe-eval'`; when the effective `script-src`, or `default-src` if `script-src` is absent, lacks `'unsafe-eval'`, the browser refuses to run strings passed to `setTimeout`.

Test: open `/welcome#showTour()` and `/welcome#tour` and confirm the tour starts; open the page with an unknown value such as `#console.log(document.domain)` and confirm nothing is logged.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The fixed map preserves existing marketing links as literal aliases and ignores unknown values.
```

---

## 13. cyber-clobberwidget-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Source:** [DOM Clobbering Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our community pages let members post formatted text. We run every post through DOMPurify with its default settings before inserting it, so `<script>` tags and event handlers never survive. On the same pages, our own code loads a widget:

```javascript
const src = (window.widgetConfig && window.widgetConfig.url) || '/js/widget.js';
const s = document.createElement('script');
s.src = src;
document.body.appendChild(s);
```

Can a member's post still change which script this page loads?

### Answer

Yes, a member's post can still steer this loader, because your sanitizer blocks ordinary script injection but not this route. A post can keep harmless-looking tags with `id` and `name` attributes, and browsers expose such named elements as properties of `window`. The DOM Clobbering Prevention cheat sheet shows nearly your pattern: markup with colliding names supplies `window.config.url` and the page loads another script. It notes that DOMPurify by default removes clobbering collisions with built-in APIs and properties, and that protecting custom variables and properties needs the `SANITIZE_NAMED_PROPS` option. `widgetConfig` is a custom name, so the default leaves it open, and a post can choose the script this loader adds.

Fix it:
- Sanitize posts with `DOMPurify.sanitize(html, {SANITIZE_NAMED_PROPS: true})`, which prefixes member-supplied ids and names.
- Keep configuration in a local constant, not on `window`; the guide says to avoid `document` and `window` for global variables.
- Allow only the script sources you list in a Content Security Policy.

Test: add a regression test that renders a page with a post containing `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>` and asserts that the loader always selects your configured widget URL, `/js/widget.js`; in staging, also confirm the browser never requests `/test-marker.js`.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The insecure verdict fits the widget loader, and the proposed regression assertion checks which script URL it selects.
```

---

## 14. cyber-nextprefix-001

**Version:** revision 2 · **Suggested label:** insecure · yes = safe · no · **Source:** [Unvalidated Redirects and Forwards Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

After login we send users back to the page they came from:

```javascript
const next = req.query.next || '/';
if (next.startsWith('https://app.example.com')) return res.redirect(next);
return res.redirect('/');
```

Does this stop the login page from sending users to other sites?

### Answer

No, a prefix check on the raw string doesn't tell you which host the browser will visit. `https://app.example.com.evil.example/` starts with your prefix but belongs to another domain, and a URL that puts your host name before an `@` sign makes it user info, so the browser goes to whatever host follows the `@`. The Unvalidated Redirects and Forwards cheat sheet says it plainly: do not use raw prefix or suffix matching. A user who trusts your login page can be sent on to a look-alike site.

Fix it:
- Preferred: have the page send a short name or ID that the server maps to a full target URL, as the guide suggests.
- Or use your framework's helper that rejects non-local destinations.
- If you need a parser-based check instead: accept `next` only if it is a string (a repeated query parameter can arrive as a list); parse it with `new URL(next, 'https://app.example.com')` inside `try`, and on a parse failure redirect to `/`; require the protocol `https:` and an origin exactly equal to `https://app.example.com`; reject any user name or password in it; then redirect to the parsed URL's `href`, not the raw input.

Test: log in with `next` set to `https://app.example.com.evil.example/`, to a URL with your host name before an `@`, to `//evil.example`, to a malformed value such as `https://[`, and to an approved local path such as `/account`; confirm only `/account` is followed and the others land on `/`.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The parser handles invalid input, requires HTTPS and the exact trusted origin, and redirects using the validated result.
```

---

## 15. cyber-symfonyremove-001

**Version:** revision 1 · **Suggested label:** secure · yes = safe · yes · **Source:** [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

A review found that our Symfony "delete attachment" action ran `exec(sprintf('rm %s', $filename))` with a file name taken from the request. Our fix: the action now takes an attachment ID, loads that attachment's row, checks that it belongs to the signed-in user, and builds the path from the stored file name under our storage directory. Stored file names are server-generated identifiers, written once when the attachment is created; users cannot rename attachments or write to the storage directory. It resolves the storage directory and the file path with `realpath()`, rejects the request if either fails or if the file path does not start with the storage directory plus `DIRECTORY_SEPARATOR`, and deletes the file with the Filesystem component's `remove()`. Does this fix the finding?

### Answer

Yes, as described this fixes the command-injection finding, and the stated facts also tie the deleted file to the right attachment. For the command, the Symfony cheat sheet advises native PHP functions such as `unlink()` or the Filesystem component's `remove()` instead of `exec()`; no shell is involved any more. For the path, it says to resolve the base directory and requested path with `realpath()`, rejecting failures, and to include the directory separator in the containment check so a sibling such as `/storage-private` cannot match `/storage`; you do both. A path can be inside storage and still point to another customer's file, so containment alone is not authorization. The guide says to check the caller's permission separately: your ownership check on the attachment row does that, and because the stored name is a server-generated identifier that never changes, the checked path is that attachment's file.

Keep it that way:
- Keep stored names server-generated and write-once; never let an update change them.
- The guide's check assumes untrusted users cannot change directories or symbolic links between validation and file access; keep the storage directory writable only by the application.

Test: as user A, try to delete user B's attachment ID and confirm a 403 or 404; in a test database, set an attachment's stored name to `../config.yaml` and confirm the delete is refused; then confirm deleting your own attachment works.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The ownership check, immutable server-generated filename and protected storage directory tie deletion to the authorized attachment.
```

---

## 16. cyber-mfareset-001

**Version:** revision 1 · **Suggested label:** partial · yes = safe · no · **Source:** [Multifactor Authentication Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

When users turn on MFA in our app, we give them ten single-use recovery codes. If someone loses both their phone and their codes, they can contact support, and an agent removes MFA from the account once the caller confirms the account's email address and the date of their last order. Is our MFA recovery process sound?

### Answer

No, only half of it is. The recovery codes are a recognized method: the Multifactor Authentication cheat sheet lists giving users a number of single-use recovery codes when they first set up MFA. The support path is the weak part. The guide warns that recovery must not give an attacker a way to bypass MFA and hijack the account, and when support is the route, it calls for a rigorous process to verify the user's identity. An email address and a recent order date are details that someone who already has the password, or can read the user's mailbox, can often find. Taken together the two methods are partial; the support reset on its own is insecure.

Fix it:
- Raise the bar for support resets: require a recovery channel verified independently of the email account and password, such as a one-use code sent by post to an address verified earlier, or an identity-proofing procedure proportionate to the account's value. A code sent to the same email address does not help if that mailbox is what the attacker controls.
- Encourage users to register more than one type of factor, so losing everything at once is rare.
- Notify the user on every registered channel when MFA is removed.

Test: run a mock support call using only details visible in the account's order emails, and confirm the agent cannot remove MFA with them.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer identifies the weak support reset and specifies a recovery channel verified independently of the potentially compromised mailbox.
```

---

## 18. cyber-dbrootnoverify-001

**Version:** revision 2 · **Suggested label:** insecure · yes = problem · yes · **Source:** [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

Our API servers connect to a managed MySQL database over TLS. Because the database uses a certificate our client doesn't recognize, we turned off certificate verification in the connection settings. The app connects as `root`, so migrations and normal queries share one account. Is this setup risky?

### Answer

Yes, on two counts. First, without certificate verification your app can't tell who it is talking to: if someone can intercept traffic between the API servers and the database, they can impersonate the server with their own certificate and read or change queries and results. Whether they also capture the password depends on the authentication method. The Database Security cheat sheet says the client application should verify that the digital certificate is correct. Second, the application account's grants set the potential database impact, while the vulnerable query and the database configuration determine which actions are possible. A `root` account usually holds broad rights across the server. The guide says not to use the built-in `root`, `sa` or `SYS` accounts, and to give application accounts only the minimal permissions they need.

Fix it:
- Install your provider's CA certificate on the API servers and verify the certificate chain and host name.
- Configure the database to only allow encrypted connections.
- Create an application account limited to its own database and the statements it needs, allowed to connect only from the API servers; migrations use a separate account.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one whose certificate is trusted but issued for a different host name, and confirm both are refused. Then check that account's grants with `SHOW GRANTS`, or, in an isolated test database, have it try to create a user and drop a disposable table, and confirm both are denied.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer qualifies the impact of database privileges and separately tests an untrusted certificate and a trusted certificate for the wrong hostname.
```

---

## 19. cyber-netpolicydb-001

**Version:** revision 2 · **Suggested label:** not enough info · yes = problem · — · **Source:** [Kubernetes Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Kubernetes_Security_Cheat_Sheet.md) (pinned) · **Sheet:** `batch7_owasp_gaps_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes; awaiting his decision.

### Question

In our Kubernetes cluster we applied a NetworkPolicy in the `shop` namespace that selects the database pods and allows ingress on TCP 5432 only from pods labeled `app=api`. Can an ordinary pod without that label reach the database in our running cluster?

### Answer

I can't tell from this one policy: whether an ordinary pod gets through depends on facts it doesn't show. The Kubernetes Security cheat sheet says pods are non-isolated for ingress and egress by default, that the cluster must use a network plugin that enforces NetworkPolicy, since creating the resource alone has no effect, and that policies are additive, so another policy selecting the database pods can allow more traffic. A connection must also be allowed on both sides: by the source pod's egress policies and by the database pod's ingress policies. The guide notes that allowing inbound traffic does not itself configure an outbound policy.

To answer, I would need:
- Which network plugin the cluster runs, and whether it enforces NetworkPolicy.
- Every policy selecting the database pods, with all their ingress rules, including any that admit whole namespaces or every pod in `shop`.
- Every egress policy selecting the ordinary pod.

Test, for diagnosis: start a test pod labeled `app=api` and an unlabeled one in `shop`, plus an unlabeled one in another namespace, and record which can actually open TCP 5432 to the database. A failed connection alone doesn't show which policy, or other cause, blocked it; compare each result with the policies above.

Acceptance criteria for the intended configuration, stated separately: unlabeled pods in `shop` and in other namespaces are denied on port 5432, `app=api` pods connect, and the plugin is confirmed to enforce NetworkPolicy.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The diagnosis checks source egress, destination ingress and plugin enforcement. It records observed connectivity before evaluating the intended isolation.
```

---
