# Review sheet: batch10_gap_fill.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 10, gap fill to 200, 2026-12-03)

> **Final status (2026-12-03):** all 30 approved and saved: 8 as first drafted, 16 at revision 1, 5 at revision 2, row 22 at revision 3 (summary `batch10_summary_2026-12-03.md`). **Batch 10: 30 of 30 approved; 200 current examples** (214 approved records, 14 superseded). The batch 9 and batch 10 label decisions stay pending for their separate review.

> **Earlier status (2026-12-03, later):** rows 5, 12, 13, 14, 18, 19, 20, 21 approved as written; 16 more approved at revision 1 (`batch10_approval_2026-12-03_part2.md`); rows 2, 4, 6, 7, 22, 24 at revision 2 (`batch10_gap_fill_fixes_r2_review.md`), pending your review. **Batch 10: 24 of 30 approved; 194 current examples.**

> **Earlier status (2026-12-03):** you approved rows 5, 12, 13, 14, 18, 19, 20, 21 as written. They are saved (`batch10_approval_2026-12-03.md`). You marked the other 22 `fix` (your words in the boxes below; copy: `batch10_review_message_2026-12-03.md`). Revision 1 of those 22 is in `batch10_gap_fill_fixes.jsonl`, to review in `batch10_gap_fill_fixes_review.md`. **Batch 10: 8 of 30 approved; 178 current examples.** The batch-wide label decision is separate and pending.

**Historical: the sheet as first sent.** The counts, checks and projection below describe the first draft before your decisions.

- Every answer below is an **AI-generated draft (Claude), pending your review**. Nothing here is approved, and the labels are suggestions.
- **Why 30:** 170 current examples + 30 = the 200 that Phase 2 needs. One batch of 30 instead of 20 + 10, so there is one sheet to review.
- **Focus:** the thinnest categories (vulnerability analysis, web, cryptography, secure coding) and more **secure** code-review answers, many of them shaped like VibeGuard findings on your own sites.
- **Sources (already collected, no download):** 12 MITRE ATT&CK v20.1 detection strategies (all unused before), 15 OWASP cheat sheets (commit `7af0ef1b745f1a38ce905c00c5a592d5b3a515a9`, CC BY-SA 4.0) and 3 examples from 2 Supabase docs pages (Apache-2.0); 29 distinct documents. The collected OWASP set has no unused full cheat sheet left, so every OWASP and Supabase page here already has 1 to 3 current examples; each draft teaches a different point (see "Why this page is reused"). None is in the held-out set.
- **Categories:** web_security 8, vulnerability_analysis 6, secure_coding 4, cryptography 4, identity_security 3, network_security 3, ai_security 2.
- **Quotes:** all 92 quotes were found in the pinned record text (72 word for word, 20 after normalization).
- **Checker (`candidates.py check`):** 0 FAIL, 18 FLAG, all "same document as ... (same split group)". The first build had 2 FAILs (a non-documentation IP address in row 20, an email-like database URL in row 29) and the dataset check found 1 bare opening in row 23; all three were fixed before this sheet.
- **Held-out check:** 64 questions | drafts sharing a held-out document or key: none | highest 5-gram 0.043, highest text ratio 0.35. Closest current training question: 0.06 (cyber-nosniff-001 vs cyber-xxssheader-001-r2).
- **Dataset check on these 30 alone:** 0 FAIL, 0 WARN.
- **Tests in the answers are proposed.** Claude did not run any of them.
- Suggested verdicts: insecure 14, secure 10, not enough info 4, partial 2. Code reviews: 15 (8 secure, 7 insecure).

### Balance projection (hypothetical, not a result)

Only if all 30 are approved as written and their suggested labels are later accepted (and the 20 batch 9 draft labels too), the dataset check over the 170 current examples plus these 30 would give: 200 examples, 0 FAIL, 0 WARN (secure 55 of 200 = 27.5%, not enough info 28 of 200 = 14%, correct answer "no" in 87 of 158 definite yes/no questions = 55%).

A correct label must not be changed to improve these numbers.

## 1. cyber-mfapush-001

**identity_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0160 Detection Strategy for Multi-Factor Authentication Request Generation (T1621)](https://attack.mitre.org/detectionstrategies/DET0160)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: MFA push flood ending in one approval.
- Primary source: [MITRE ATT&CK DET0160 Detection Strategy for Multi-Factor Authentication Request Generation (T1621)](https://attack.mitre.org/detectionstrategies/DET0160) (MITRE ATT&CK v20.1, record `6609b3a23806…`). Ctrl+F claim 1: "Monitor for excessive or anomalous MFA push notifications or token requests, especially when login attempts originate from unusual IPs or geolocations and do not correspond to legitimate user-initiated sessions.".

- Not backed by a quote (judge this yourself): Number matching as a harder-to-approve prompt, and the response steps, are general practice, not in the record.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our identity provider's sign-in records for one employee show 27 MFA push notifications in 12 minutes last night. Each was triggered by a sign-in attempt from an IP address in a country where we have no staff. The first 26 were denied or timed out, and the 27th was approved. The employee says they tapped Approve just to make the prompts stop. Is this an account takeover?

### Answer

Yes, treat it as one. ATT&CK's detection strategy for MFA request generation looks for exactly this: an excessive number of push prompts for one user, from sign-ins at unusual locations that the user didn't start. Repeated denials followed by a single approval mean someone else most likely holds the employee's first factor and now has a session.

What to do now:
- Revoke the session the approved prompt created, and every other session for the account.
- Reset the employee's first factor and re-register their MFA device, since someone else knows the current one.
- Review what the new session did: mailbox rules, file downloads, new app grants or added MFA devices.
- Block or challenge further sign-ins from that source.

To catch the next one, alert when one user gets more prompts than a set threshold in a short window, as the strategy's tunable threshold suggests, and consider number matching or similar prompts that are harder to approve by reflex.

Test: from a test account, trigger repeated prompts from an unexpected location and confirm the alert fires before anyone approves.

### Claims to check against the source

1. **Claim:** Signal: excessive pushes from unusual locations the user did not start
   **Source says:** "Monitor for excessive or anomalous MFA push notifications or token requests, especially when login attempts originate from unusual IPs or geolocations and do not correspond to legitimate user-initiated sessions."

2. **Claim:** Tunable threshold of prompts per user
   **Source says:** "TimeWindow: Threshold of MFA prompts per user within a short time period"

3. **Claim:** Denied or timed-out approvals
   **Source says:** "Detect anomalous OAuth or SSO logins that repeatedly generate MFA challenges, particularly where MFA approvals are denied or timed out by the user."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Yassin: Treat the unintended MFA approval as an incident immediately. Verify the final sign-in result and session issuance before claiming a successful takeover. Adopted review note: The employee confirms an unintended approval. That warrants immediate containment. Verify the final sign-in result, token or session issuance, and subsequent activity before saying a takeover succeeded. Reset a suspected exposed credential and review MFA registrations. Approving a prompt alone does not establish that the authenticator was compromised. To retain a definite “yes,” ask whether to treat this as a suspected takeover. [MITRE DET0160](https://attack.mitre.org/detectionstrategies/DET0160/) · [Sign-in log details](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-in-log-activity-details)
```

---

## 2. cyber-credstuffing-001

**identity_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0460 Credential Stuffing Detection via Reused Breached Credentials Across Services](https://attack.mitre.org/detectionstrategies/DET0460)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. You marked revision 1 `fix`; **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Topic: credential stuffing that a per-account lockout never sees.
- Primary source: [MITRE ATT&CK DET0460 Credential Stuffing Detection via Reused Breached Credentials Across Services](https://attack.mitre.org/detectionstrategies/DET0460) (MITRE ATT&CK v20.1, record `21131c348a7f…`). Ctrl+F claim 1: "Same source IP performing multiple authentication attempts using known breached username/password combinations across different identities in Azure AD, Okta, or Duo".

- Not backed by a quote (judge this yourself): The response steps for the 12 successful sign-ins are standard incident handling.
- Concern: Question worded "yes = safe" with answer "No".
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Over 30 minutes our sign-in endpoint recorded about 6,000 failed sign-ins spread over 5,800 different email addresses, from around 40 IP addresses in one hosting provider's range. Most addresses were tried once. Twelve sign-ins succeeded. Our only control is a lockout after 10 failures on the same account, and it never triggered. Can we rely on that lockout to protect us here?

### Answer

No, a per-account lockout can't see this pattern. ATT&CK describes credential stuffing as one source trying credential pairs leaked from other services across many different identities in a short time. Each account here got one or two tries, so a 10-failure limit never trips, while the attack is obvious once you group by source.

Treat the 12 successful sign-ins as compromised accounts:
- Revoke their sessions, require a credential reset and tell the owners.
- Check what each session did after signing in.

Then close the gap:
- Count distinct usernames and failures per source IP and per address range in a time window, as the strategy's tunable thresholds describe; grouping by range matters because botnets spread across addresses.
- Check new and changed credentials against a breached-credential list, and offer or require MFA.
- Keep the per-account lockout, since it still stops guessing against a single account.

Test: replay a synthetic burst of failures across many test accounts from one test range and confirm the new alert fires while the lockout stays silent.

### Claims to check against the source

1. **Claim:** Same source, breached pairs, many identities
   **Source says:** "Same source IP performing multiple authentication attempts using known breached username/password combinations across different identities in Azure AD, Okta, or Duo"

2. **Claim:** Threshold on unique usernames
   **Source says:** "UsernameUniquenessThreshold: Minimum number of unique usernames in failed login attempts before triggering alert"

3. **Claim:** Group by IP or range for botnets
   **Source says:** "SourceIPScope: Whether to group by full IP or CIDR block for bursty behavior from botnets"

4. **Claim:** Breached-credential enrichment
   **Source says:** "BreachedCredentialSourceMatch: Optional enrichment using known leaked credentials database"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep the “no” on relying on per-account lockout. The pattern is consistent with credential stuffing or another distributed guessing pattern. The data gives neither the origin of the passwords nor a link from every success to the suspicious sources. Investigate the 12 successes individually and contain linked sessions promptly. [MITRE DET0460](https://attack.mitre.org/detectionstrategies/DET0460/)
```

---

## 3. cyber-cookiereplay-001

**web_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0074 Detect Use of Stolen Web Session Cookies Across Platforms](https://attack.mitre.org/detectionstrategies/DET0074)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: session ID moving from a browser to a script in another country.
- Primary source: [MITRE ATT&CK DET0074 Detect Use of Stolen Web Session Cookies Across Platforms](https://attack.mitre.org/detectionstrategies/DET0074) (MITRE ATT&CK v20.1, record `fb85c8d74869…`). Ctrl+F claim 1: "Session cookie reuse on unmanaged browsers, devices, or client types deviating from user baseline (e.g., switching from Chrome to curl).".

- Not backed by a quote (judge this yourself): Re-authentication for bulk exports and `HttpOnly`/`Secure` cookies are general web practice.
- Concern: Leaves room for the customer scripting with their own session.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our web app's audit trail shows a customer signing in with MFA at 09:02 from Chrome on Windows in Lisbon, which created session `sess_41f…`. At 09:40 the same session ID made 300 requests to `/api/orders/export` with the user agent `python-requests`, from an IP address in another country. There is no sign-in or MFA event for that second client. Is someone using a stolen session cookie?

### Answer

Yes, that is the most likely explanation, so act now. ATT&CK's detection strategy for stolen web session cookies describes a session reused from a device or client type that differs from the user's baseline, such as a switch from Chrome to a scripted client, without a matching login or MFA event. Unless the customer scripts against your API with their own session, which you can ask them, a session ID that jumps from their browser to a script in another country was copied.

Do now:
- Revoke that session on the server and sign the customer out everywhere.
- Review what the export requests returned and treat that data as exposed.
- Look for how the cookie was taken: malware on the customer's device, an XSS bug, or the session ID appearing in URLs or logs.

Harden:
- Alert when a session's user agent or network changes sharply mid-session, with a tolerance for small user-agent differences, as the strategy suggests.
- Require re-authentication for bulk exports.
- Keep session cookies `HttpOnly` and `Secure`.

Test: in staging, copy a test user's session cookie into a script on another network and confirm the alert fires and the export asks for re-authentication.

### Claims to check against the source

1. **Claim:** Session reuse from a different client type
   **Source says:** "Session cookie reuse on unmanaged browsers, devices, or client types deviating from user baseline (e.g., switching from Chrome to curl)."

2. **Claim:** Tokens used without matching MFA or login
   **Source says:** "Anomalous access to cloud web applications using session tokens without corresponding MFA/credential validation, often from unusual locations or device fingerprints."

3. **Claim:** Tolerance for user-agent differences
   **Source says:** "BrowserFingerprintMatch: Tolerance for accepting small differences in user-agent headers"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep “most likely” throughout. A change of client and geography strongly supports suspected replay. Separate the 300 export requests from the data actually returned by checking response, job and download records. Limit any exposure claim to verified successful disclosures. Use synthetic correlated records for the alert test. [MITRE DET0074](https://attack.mitre.org/detectionstrategies/DET0074/)
```

---

## 4. cyber-forgedcookie-001

**web_security / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0171 Detection Strategy for Forged Web Cookies](https://attack.mitre.org/detectionstrategies/DET0171)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. You marked revision 1 `fix`; **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Topic: admin session with no login event, shorter retention than cookie lifetime.
- Primary source: [MITRE ATT&CK DET0171 Detection Strategy for Forged Web Cookies](https://attack.mitre.org/detectionstrategies/DET0171) (MITRE ATT&CK v20.1, record `b7c32781c2e8…`). Ctrl+F claim 1: "Forged cookies in SaaS environments manifest as valid web sessions without matching login activity, MFA enforcement bypass, or cookies reused across multiple devices/IPs.".

- Not backed by a quote (judge this yourself): "Anyone who holds the signing secret can mint a session" and "rotating the secret invalidates existing sessions" describe how signed cookie sessions work; not in the record.
- Concern: Can't-tell verdict.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

Our Express admin panel uses signed cookie sessions: the session data lives in the cookie, signed with a secret from our environment. This week the admin audit trail shows actions from an admin session that has no matching login event. We only keep login events for 14 days, and admin cookies stay valid for 30 days. Has someone forged an admin cookie?

### Answer

I can't tell from this alone, but it deserves a quick check. ATT&CK's detection strategy for forged web cookies treats valid sessions without matching login activity as a sign of forging, because anyone who holds the signing secret can mint a session your server will accept. Here, though, a 30-day cookie and 14 days of login records leave a normal explanation: the admin may have signed in before your records begin.

What would settle it:
- When the session was issued. If the cookie carries an issue time, compare it with your retention window; if it doesn't, add one.
- Whether the signing secret could have leaked: who can read the environment, and whether it ever appeared in a repository, build output or error page.
- Where the session was used from, and whether the same cookie appears from several places at once, which the strategy also lists.

If the secret may have leaked, rotate it. Every existing session becomes invalid, which also ends any forged ones. Consider shorter admin sessions and keeping login events at least as long as a session can live.

Test: after rotating in staging, send a cookie signed with the old secret and confirm the server rejects it.

### Claims to check against the source

1. **Claim:** Valid sessions without matching login
   **Source says:** "Forged cookies in SaaS environments manifest as valid web sessions without matching login activity, MFA enforcement bypass, or cookies reused across multiple devices/IPs."

2. **Claim:** Replay and concurrent use
   **Source says:** "Defenders should look for cookie replay, concurrent sessions from multiple geographies, or session tokens generated by unrecognized apps."

3. **Claim:** Expected cookie issuers
   **Source says:** "AuthorizedCookieIssuers: Expected systems and services that may legitimately mint session cookies."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: A 30-day cookie can outlive 14 days of login history. A cookie’s own issue time is also forgeable if the signing key leaked. Express can retain old keys for verification, so retire the compromised key from every verifier and check rejection of cookies signed by it. Only sessions relying on retired keys are necessarily invalidated. [MITRE DET0171](https://attack.mitre.org/detectionstrategies/DET0171/) · [Express cookie-session](https://expressjs.com/en/resources/middleware/cookie-session/)
```

---

## 5. cyber-idorexport-001

**vulnerability_analysis / intermediate / root_cause**  ·  checks: **FLAG**

Source: [Insecure Direct Object Reference Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-idor-001, cyber-idor-001-r2, cyber-uuidids-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: PDF sub-route without the ownership check its sibling route has.
- Primary source: [Insecure Direct Object Reference Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `123e1b41a797…`). Ctrl+F claim 1: "This verification should be performed for all operations involving object references, including read, create, update, delete, export, and administrative actions.".

- Why this page is reused (checker flag): `cyber-idor-001-r2` reviews one Flask invoice endpoint and `cyber-uuidids-001` covers random IDs as a false fix; this one is about enforcing the check structurally across sub-routes, including exports.

- Not backed by a quote (judge this yourself): The helper-function and middleware patterns are reasoning.
- Concern: Based on a VibeGuard-style finding.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

VibeGuard reports that on our site, `GET /api/invoices/123` returns 403 for another customer's invoice, but `GET /api/invoices/123/pdf` returns that customer's PDF. The PDF route was added later by a different developer. In our Express app, each route handler does its own ownership check. Is this a real access-control bug, and why did it happen?

### Answer

Yes, it's a real insecure direct object reference: the PDF route serves an invoice by ID without checking that it belongs to the caller. The IDOR Prevention Cheat Sheet says the check must cover every operation that uses an object reference, exports included, and should be built into the structure of the app rather than remembered in each handler. That is your root cause: each handler carries its own check, so a new route ships without one unless someone remembers.

Fix now:
- Add the ownership check to the PDF route and deploy.
- Search your access records for PDF requests where the invoice's owner differs from the caller, to see whether this was used.

Fix the cause:
- Load invoices through one function, such as `getInvoiceForUser(user, id)`, that queries by both ID and owner, and use it in every invoice route.
- Or add middleware for `/api/invoices/:id` that loads and authorizes the invoice once for all its sub-routes.
- Review other resources that have several routes in the same way.

Test: add an automated test that calls every invoice route as a second customer and expects 403 or 404, so a new route without the check fails CI.

### Claims to check against the source

1. **Claim:** Check every operation, including export
   **Source says:** "This verification should be performed for all operations involving object references, including read, create, update, delete, export, and administrative actions."

2. **Claim:** Verify every time, structurally
   **Source says:** "Verify the user's permission every time an access attempt is made. Implement this structurally using the recommended approach for your web framework."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: A second customer actually received the PDF. The common invoice loader is a concrete way to enforce ownership for both the detail and export routes. The cross-customer test checks the reported failure. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html)
```

---

## 6. cyber-webmodule-001

**web_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0547 Detection Strategy for T1505 - Server Software Component](https://attack.mitre.org/detectionstrategies/DET0547)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. You marked revision 1 `fix`; **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Topic: unknown nginx module, then shell starts and outbound connections.
- Primary source: [MITRE ATT&CK DET0547 Detection Strategy for T1505 - Server Software Component](https://attack.mitre.org/detectionstrategies/DET0547) (MITRE ATT&CK v20.1, record `bc38e69ea03a…`). Ctrl+F claim 1: "Abuse of extensible server modules (e.g., Apache, Nginx, Tomcat) to load rogue plugins that initiate bash, connect to C2, or spawn reverse shells.".

- Not backed by a quote (judge this yourself): "The attacker likely had root before the restart" is an inference from the module file owner; the response steps are standard incident handling.
- Concern: The question names a port often used by attack tools, as log content only.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

After a weekend, our nginx error log shows a module `ngx_http_stats_ext.so` loaded at a restart on Saturday. It isn't part of any package we installed, and its file under `/usr/lib/nginx/modules/` was created on Saturday by root. Since then, auditd shows nginx worker processes starting `/bin/sh`, and flow records show nginx connecting to an unknown external IP address on port 4444. Is the web server compromised?

### Answer

Yes, handle it as a compromised server. This matches ATT&CK's Linux analytic for malicious server software components: a rogue module loaded into a web server, followed by the server process starting a shell and connecting to an unknown external address. An nginx worker has no reason to run `/bin/sh` or open outbound connections of its own, and the module was written by root, so the attacker likely had root on the host before Saturday's restart.

Do now:
- Isolate the server from the network, capture memory and the module file, then preserve the disks and logs.
- Block the external address and search your other flow records for it.
- Find the initial access: root sessions, `sudo` use and changes before Saturday.
- Rotate every secret the server held, such as TLS keys, database credentials and API keys.
- Rebuild from a known-good image instead of just removing the module.

Keep watching: alert when nginx, apache2 or php-fpm start a shell or connect to new external addresses, and compare loaded modules with your package list after every restart.

Test: in staging, have a test module run a harmless command and confirm both alerts fire.

### Claims to check against the source

1. **Claim:** Rogue server modules that start shells or connect out
   **Source says:** "Abuse of extensible server modules (e.g., Apache, Nginx, Tomcat) to load rogue plugins that initiate bash, connect to C2, or spawn reverse shells."

2. **Claim:** Outbound connections from web server binaries
   **Source says:** "Outbound connections from web server binaries (apache2, nginx, php-fpm) to unknown external IPs"

3. **Claim:** Module registration evidence
   **Source says:** "Module registration or stacktrace logs indicating segmentation faults or unknown module errors"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep incident containment. Nginx can legitimately connect to upstream services. The unfamiliar module, worker shell and unexpected destination together justify the verdict. A privileged file write does not identify the person behind it or date initial access. For the proposed test, include separate shell and connection records if both alerts are expected. [MITRE DET0547](https://attack.mitre.org/detectionstrategies/DET0547/) · [Nginx proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
```

---

## 7. cyber-privesc-001

**vulnerability_analysis / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0514 Detection Strategy for Exploitation for Privilege Escalation](https://attack.mitre.org/detectionstrategies/DET0514)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. You marked revision 1 `fix`; **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Topic: /proc/kallsyms read by a profiling agent.
- Primary source: [MITRE ATT&CK DET0514 Detection Strategy for Exploitation for Privilege Escalation](https://attack.mitre.org/detectionstrategies/DET0514) (MITRE ATT&CK v20.1, record `6099089b70a2…`). Ctrl+F claim 1: "Detects escalation via vulnerable setuid binaries or kernel modules, often chained with unusual access to /proc/kallsyms or /dev/kmem.".

- Not backed by a quote (judge this yourself): That profilers read `/proc/kallsyms` to turn kernel addresses into function names is general Linux knowledge, not in the record.
- Concern: Can't-tell verdict. The agent name `prof-agent` is invented.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

Our Linux EDR raised "possible kernel exploit": a process named `prof-agent`, our eBPF profiling agent, read `/proc/kallsyms` while running as the `monitor` user. There's no other alert on that host. Is someone exploiting the kernel to get root?

### Answer

Not enough to say yet. ATT&CK's detection strategy for exploitation for privilege escalation on Linux looks for unusual access to `/proc/kallsyms` or `/dev/kmem` chained with something more: a vulnerable setuid binary, a kernel module load, or a jump in privilege. On its own, a read of `/proc/kallsyms` by a profiling agent can be routine, since profilers use it to turn kernel addresses into function names. What would make it exploitation is what follows.

Check:
- Whether that `prof-agent` binary is the packaged one: compare its path and hash with your package or image.
- Whether any process from that user, or its children, gained effective UID 0, and whether a kernel module was loaded around the same time.
- Whether the read is new on this host or happens on every server running the agent.

If the binary matches and nothing gained root, tune the rule for the agent's known path, as the strategy's tunable setuid list and time window allow for. If the binary differs or a privilege change followed, isolate the host and investigate.

Test: compare the alert across several hosts running the same agent version to see whether it fires routinely.

### Claims to check against the source

1. **Claim:** Setuid or kernel module escalation chained with kallsyms access
   **Source says:** "Detects escalation via vulnerable setuid binaries or kernel modules, often chained with unusual access to /proc/kallsyms or /dev/kmem."

2. **Claim:** Chain module load with a privilege spike
   **Source says:** "TimeWindow: Allows chaining kernel module load with privilege spike or privilege-sensitive process activity."

3. **Claim:** Effective UID threshold
   **Source says:** "EffectiveUIDThreshold: Default is uid=0, but environments may vary with containerized root-like accounts."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep the inconclusive verdict. Check process ancestry, credentials, module activity and collection coverage before tuning. Scope suppression to a verified agent identity and expected behavior. A familiar path or the absence of a root transition in incomplete logs is insufficient grounds to silence future alerts. [MITRE DET0514](https://attack.mitre.org/detectionstrategies/DET0514/)
```

---

## 8. cyber-npmpostinstall-001

**secure_coding / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0009 Supply-chain tamper in dependencies/dev-tools (manager→write/install→first-run→egress)](https://attack.mitre.org/detectionstrategies/DET0009)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: new transitive npm package runs curl in postinstall during CI.
- Primary source: [MITRE ATT&CK DET0009 Supply-chain tamper in dependencies/dev-tools (manager→write/install→first-run→egress)](https://attack.mitre.org/detectionstrategies/DET0009) (MITRE ATT&CK v20.1, record `313220f9ecc8…`). Ctrl+F claim 1: "These write executable or script files into PATH or project dirs and immediately execute embedded lifecycle hooks (preinstall/postinstall, setup.py, npm scripts) that spawn shells or curl/wget, followed by egress to unfamiliar registries or domains.".

- Not backed by a quote (judge this yourself): `npm ci --ignore-scripts` is npm behavior, not in the record.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Yesterday a dependency update added a new transitive package to our Node project. In today's CI run, right after `npm ci`, the build output shows that package's `postinstall` script running `curl` to a domain we have never seen, and a new executable appeared in `node_modules/.bin`. The CI job has our deploy token in its environment. Is this a supply-chain compromise?

### Answer

Yes, treat it as one until proven otherwise. ATT&CK's Linux analytic for compromised dependencies describes this chain: a package manager installs code, a lifecycle hook such as `postinstall` immediately runs a shell or `curl`, and the build host then reaches an unfamiliar domain. A new package doing all three on its first install is what the strategy is built to catch.

Do now:
- Stop the pipeline and revoke the deploy token and any other secret that job could read; assume they were sent.
- Identify the package and version from the lockfile and the commit that brought it in, and roll that update back.
- Review deployments made after that run, since the token could have been used.
- Block the domain and look for it in other builds and on developer machines that installed the update.

Reduce the risk:
- Run installs with `npm ci --ignore-scripts` where your build allows it, and allow scripts only for packages you have reviewed.
- Give install steps no secrets; pass the deploy token only to the deploy step.

Test: add a local test package whose `postinstall` requests an internal test URL, and confirm the alert fires and the install step fails.

### Claims to check against the source

1. **Claim:** Install, lifecycle hook, then egress
   **Source says:** "These write executable or script files into PATH or project dirs and immediately execute embedded lifecycle hooks (preinstall/postinstall, setup.py, npm scripts) that spawn shells or curl/wget, followed by egress to unfamiliar registries or domains."

2. **Claim:** First-time egress after install
   **Source says:** "First-time egress to new registries/CDNs post-install/build"

3. **Claim:** Watched paths include node_modules/.bin
   **Source says:** "PathScope: Monitor /usr/local/bin, /usr/bin, /opt/*/bin, ~/.local/bin, node_modules/.bin, .venv/bin, .cargo/bin, .gradle, .m2."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Treat the CI job as a suspected compromise and rotate exposed credentials. Check what left the runner before declaring theft. An alert alone cannot fail an install. Test alerting separately from enforcement. Put deployment credentials in an isolated deployment job with reviewed inputs so install-time code cannot reach them. [MITRE DET0009](https://attack.mitre.org/detectionstrategies/DET0009/) · [npm CI settings](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
```

---

## 9. cyber-sshkeyread-001

**cryptography / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0549 Detect Suspicious Access to Private Key Files and Export Attempts Across Platforms](https://attack.mitre.org/detectionstrategies/DET0549)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: upgraded backup agent reads a deploy key every night.
- Primary source: [MITRE ATT&CK DET0549 Detect Suspicious Access to Private Key Files and Export Attempts Across Platforms](https://attack.mitre.org/detectionstrategies/DET0549) (MITRE ATT&CK v20.1, record `f8712ed56fba…`). Ctrl+F claim 1: "User or script-based access to ~/.ssh or other directories containing private keys followed by unusual shell activity or network connections.".

- Not backed by a quote (judge this yourself): The exposure reasoning (keys in backups) is not in the record.
- Concern: Can't-tell verdict.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

Since we upgraded our backup agent last week, auditd on our app server shows the `backup` service account opening `/home/deploy/.ssh/id_ed25519` every night at 01:00, followed by a connection to our backup server. Nobody changed the backup job's file list on purpose. Is someone stealing our deploy key?

### Answer

I can't call it theft from this, but a private key leaving the host every night needs an answer either way. ATT&CK's detection strategy for private keys on Linux watches access to `~/.ssh` and other key directories followed by unusual shell activity or network connections. Here the reader is your backup account and the destination is your own backup server, which fits an upgraded agent that now includes home directories. A tampered agent would look much the same.

To decide:
- Compare the agent's include list and defaults before and after the upgrade.
- Confirm the connection goes only to the backup server, with the same port and volume as before.
- Verify the upgraded agent's package signature or hash against the vendor's release.

Either way, deal with the exposure. If the key is now in backups, anyone with backup access can use it. Exclude `.ssh` directories from the job, remove the key from stored backups where you can, and rotate the deploy key if backups are widely readable.

Test: after the change, run the backup and confirm auditd no longer shows the key being opened.

### Claims to check against the source

1. **Claim:** Key directory access followed by connections
   **Source says:** "User or script-based access to ~/.ssh or other directories containing private keys followed by unusual shell activity or network connections."

2. **Claim:** Key file paths watched
   **Source says:** "FilePathRegex: Directory/file path regex for ~/.ssh, *.pem, *.key, *.p12"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Opening a key and connecting to the backup server does not prove those bytes were copied. Inspect the backup manifest, destination, access controls and key protection. If a recoverable copy exists, assess who can use it and rotate as warranted. Scope any exclusion to the key and the organization’s recovery requirements. [MITRE DET0549](https://attack.mitre.org/detectionstrategies/DET0549/)
```

---

## 10. cyber-sshrootoff-001

**identity_security / beginner / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0465 Detection of Default Account Abuse Across Platforms](https://attack.mitre.org/detectionstrategies/DET0465)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: root login and password SSH disabled, admins use their own keys and sudo.
- Primary source: [MITRE ATT&CK DET0465 Detection of Default Account Abuse Across Platforms](https://attack.mitre.org/detectionstrategies/DET0465) (MITRE ATT&CK v20.1, record `967dd6c0b2c3…`). Ctrl+F claim 1: "Monitoring for SSH logins from default accounts such as 'root', especially when login is via password and not key-based authentication.".

- Not backed by a quote (judge this yourself): `sshd -T` and the override behavior of `Match` blocks and included files are OpenSSH behavior, not in the record.
- Concern: Secure as configured.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our VPS's `sshd_config` now has `PermitRootLogin no`, `PasswordAuthentication no` and `PubkeyAuthentication yes`. Each admin signs in with their own account and SSH key, then uses `sudo`. We also alert on any SSH login as `root`. Is this a reasonable setup for default accounts like root?

### Answer

Yes, this covers what ATT&CK's detection strategy for default accounts focuses on. Its Linux analytic watches for SSH logins from default accounts such as `root`, especially by password rather than key, and it says environments using key-based SSH shouldn't allow password logins for root or other default accounts. You've turned off both root login and password authentication, and named accounts with `sudo` show who did what.

Keep it that way:
- Check the settings sshd actually uses with `sshd -T`, since a `Match` block or an included file can override the main file.
- Look for other default accounts that came with installed software and still have a shell or an authorized key.
- Keep the root-login alert. With root login off, any hit means the configuration changed.

Test: from a test machine, try `ssh root@` your server, then try a password sign-in as an admin user. Both should be refused, and the root attempt should raise your alert.

### Claims to check against the source

1. **Claim:** Watch root SSH logins, especially by password
   **Source says:** "Monitoring for SSH logins from default accounts such as 'root', especially when login is via password and not key-based authentication."

2. **Claim:** No password logins for default accounts
   **Source says:** "SSHMethod: Environments using passwordless SSH should not have password logins enabled for root or other default accounts."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Distinguish attempted and successful root logins. A denied attempt can be normal internet traffic under this policy. A success warrants investigation. State which outcome the alert covers and match the test to it. Check connection-specific effective settings with sshd’s test mode and connection parameters. Check keyboard-interactive authentication if the intent is key-only access. [MITRE DET0465](https://attack.mitre.org/detectionstrategies/DET0465/) · [OpenSSH daemon](https://man.openbsd.org/sshd) · [OpenSSH settings](https://man.openbsd.org/sshd_config)
```

---

## 11. cyber-weakcipher-001

**network_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0339 Detection Strategy for Weaken Encryption on Network Devices](https://attack.mitre.org/detectionstrategies/DET0339)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: VPN IPsec changed from AES-256 to DES without a ticket.
- Primary source: [MITRE ATT&CK DET0339 Detection Strategy for Weaken Encryption on Network Devices](https://attack.mitre.org/detectionstrategies/DET0339) (MITRE ATT&CK v20.1, record `27f663c6248d…`). Ctrl+F claim 1: "Suspicious patterns include changes to cipher suite configurations, unexpected firmware updates affecting crypto libraries, disabling of hardware cryptographic accelerators, or reductions in key length policies.".

- Not backed by a quote (judge this yourself): "DES uses a 56-bit key that can be broken with modest resources" is general cryptography knowledge.
- Concern: Question worded "yes = safe" with answer "No".
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our network device change history shows that at 03:12 last night the site-to-site VPN's IPsec settings on our edge router were changed from AES-256 to DES, using the `netadmin` account. There's no change ticket, the on-call engineer didn't make the change, and tunnel traffic since then uses the weaker cipher. Can we treat this as a routine configuration change?

### Answer

No, an unticketed change that weakens the VPN's encryption is a security incident until someone explains it. ATT&CK's detection strategy for weakened encryption on network devices lists this signal: changes to cipher settings or key lengths, correlated with traffic that moves from strong encryption such as AES-256 to weaker protection. DES uses a 56-bit key that can be broken with modest resources, so treat traffic on that tunnel since 03:12 as readable by anyone who captured it.

Do now:
- Restore the previous IPsec settings from your saved configuration and confirm the tunnel renegotiates with them.
- Disable or reset the `netadmin` account and review every session it had, including other configuration and firmware changes.
- Work out what crossed the tunnel during the window and rotate secrets that travelled over it.

Going forward:
- Keep an approved list of algorithms and key lengths, as the strategy's tunable allowlist suggests, and alert on any change outside it.
- Back up device configurations and compare them after every change.

Test: in a lab, set a test tunnel to a cipher outside the list and confirm the alert fires.

### Claims to check against the source

1. **Claim:** Changes to cipher settings or key lengths
   **Source says:** "Suspicious patterns include changes to cipher suite configurations, unexpected firmware updates affecting crypto libraries, disabling of hardware cryptographic accelerators, or reductions in key length policies."

2. **Claim:** Downgrade from strong encryption
   **Source says:** "Traffic patterns showing downgrade from strong encryption (AES-256) to weaker or plaintext protocols"

3. **Claim:** Approved algorithm list
   **Source says:** "CipherSuiteWhitelist: List of approved encryption algorithms and key lengths; customizable to organizational policy."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep the incident verdict and restore approved encryption. Treat recorded tunnel traffic as potentially exposed. A DES downgrade alone cannot establish capture, successful decryption, or disclosure of content that also traveled over an independently encrypted connection. Scope credential rotation to what could have been exposed. [MITRE DET0339](https://attack.mitre.org/detectionstrategies/DET0339/) · [IETF IPsec algorithms](https://www.rfc-editor.org/rfc/rfc8221)
```

---

## 12. cyber-storedproc-001

**vulnerability_analysis / intermediate / code_review**  ·  checks: **FLAG**

Source: [SQL Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-sqlorder-001, cyber-sqlorder-001-r2, cyber-sqlparam-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: parameterized call to a procedure that runs dynamic SQL.
- Primary source: [SQL Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `49700b629222…`). Ctrl+F claim 1: "While this prevents injection when calling the procedure, the procedure itself might still be vulnerable to SQL injection, as explained in SQL Injection inside stored Procedures and Functions.".

- Why this page is reused (checker flag): `cyber-sqlorder-001-r2` covers a sort direction from the query string and `cyber-sqlparam-001` a parameterized node-postgres query; this one covers dynamic SQL inside a stored procedure.

- Not backed by a quote (judge this yourself): The `sp_executesql` advice and the plain `LIKE` rewrite are SQL Server behavior, not in the sheet.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our .NET app calls this SQL Server stored procedure with `SqlCommand`, `CommandType.StoredProcedure` and a parameter for `@search`:

```sql
CREATE PROCEDURE dbo.SearchProducts @search NVARCHAR(100) AS
BEGIN
  DECLARE @sql NVARCHAR(400) =
    N'SELECT id, name FROM dbo.Products WHERE name LIKE ''%' + @search + N'%''';
  EXEC(@sql);
END
```

Because the app uses parameters and a stored procedure, is the search safe from SQL injection?

### Answer

No, the parameterized call protects only the call; the procedure then builds SQL text from the value. The SQL Injection Prevention Cheat Sheet warns about exactly this: calling a procedure safely is no evidence that the SQL inside it is safe. `EXEC(@sql)` runs a string that contains `@search` as text, so a search value with a quote in it changes the query.

Keep the value a parameter inside the procedure too. Here dynamic SQL isn't needed at all:

```sql
SELECT id, name FROM dbo.Products
WHERE name LIKE N'%' + @search + N'%';
```

If you do need dynamic SQL, for example for a sort column, pass values with `sp_executesql` and its parameter list, and pick identifiers from a fixed mapping rather than from input.

Also follow the cheat sheet's advice on rights: let the application account execute only the procedures it needs, with no direct rights on the tables.

Test: call the search endpoint with a value containing a single quote and confirm it returns normal results or none, never a SQL error; then search the codebase for other procedures that use `EXEC(` with concatenated input.

### Claims to check against the source

1. **Claim:** A safe call does not make the procedure safe
   **Source says:** "While this prevents injection when calling the procedure, the procedure itself might still be vulnerable to SQL injection, as explained in SQL Injection inside stored Procedures and Functions."

2. **Claim:** Bind values; fixed mapping for identifiers
   **Source says:** "Check that untrusted values are bound rather than concatenated into SQL, and that dynamic identifiers and sort directions come from the query's fixed mapping. Preparing the outer call is not evidence that a procedure's internal SQL is safe."

3. **Claim:** Execute-only rights for the app account
   **Source says:** "restrict those accounts to only be able to execute the stored procedures they need. Don't grant them any rights directly to the tables in the database."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The stored procedure concatenates untrusted text after the application binds its parameter. The static SQL rewrite keeps the search value as data, and the dynamic alternative separates values from selectable identifiers. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) · [Microsoft sp_executesql](https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-executesql-transact-sql)
```

---

## 13. cyber-defusedxml-001

**vulnerability_analysis / beginner / code_review**  ·  checks: **FLAG**

Source: [XML External Entity Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-xxe-001, cyber-xxe-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: Python partner invoices parsed with defusedxml and forbid_dtd.
- Primary source: [XML External Entity Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `5396bd0a24e4…`). Ctrl+F claim 1: "For untrusted XML, use the defusedxml parsing interfaces in place of the corresponding standard-library parsing functions.".

- Why this page is reused (checker flag): `cyber-xxe-001-r2` validates a Java `DocumentBuilderFactory` fix; this one is the Python defusedxml setup (secure).

- Not backed by a quote (judge this yourself): The parameter names `forbid_entities` and `forbid_external` are defusedxml API details, not in the sheet.
- Concern: Secure as described.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our Python API accepts XML invoices from partners. The handler rejects bodies over 1 MB, then parses them like this:

```python
from defusedxml.ElementTree import fromstring
root = fromstring(request.get_data(), forbid_dtd=True)
```

We don't need DTDs. Is this a safe way to parse untrusted XML?

### Answer

Yes, this follows the XML External Entity Prevention Cheat Sheet's advice for Python. It recommends defusedxml's parsing functions for untrusted XML in place of the standard-library ones, with entity and external-resource rejection left on and `forbid_dtd=True` where DTDs aren't needed. You do all three, and your size limit covers another point it makes: these functions reject dangerous constructs but don't replace your own resource limits.

Keep it safe:
- Leave defusedxml's other protections at their defaults; don't pass `forbid_entities=False` or `forbid_external=False`.
- Keep Python and its Expat library updated, since the cheat sheet notes the built-in parsers depend on Expat.
- Catch defusedxml's errors and answer with a client error, so rejected documents don't cause server errors.
- Validate the parsed invoice against what you expect, because rejecting dangerous XML doesn't make the content correct.

Test: send a small document with a DOCTYPE, and one with an external entity reference, to a test endpoint. Both should be rejected with a client error, while a normal invoice parses.

### Claims to check against the source

1. **Claim:** Use defusedxml for untrusted XML
   **Source says:** "For untrusted XML, use the defusedxml parsing interfaces in place of the corresponding standard-library parsing functions."

2. **Claim:** Keep rejection on; forbid DTDs when unneeded
   **Source says:** "Keep entity and external-resource rejection enabled, and set forbid_dtd=True on APIs that offer it when DTDs are unnecessary."

3. **Claim:** Not a replacement for resource limits
   **Source says:** "These interfaces reject prohibited constructs; they do not sanitize XML or replace application resource limits."

4. **Claim:** Built-in parsers rely on Expat
   **Source says:** "The built-in parsers rely on Expat, which may be bundled with Python or supplied by the operating system."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The named parser supports DTD rejection and defaults to rejecting entities and external references. The body limit and the normal-invoice test make the answer appropriately scoped to parsing. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html) · [defusedxml options](https://github.com/tiran/defusedxml#defusedxml-python-xml-bomb-protection)
```

---

## 14. cyber-regexmatch-001

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [Input Validation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Input_Validation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-inputval-001, cyber-inputval-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: unanchored Python re.match on usernames.
- Primary source: [Input Validation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Input_Validation_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `e0a71d23a863…`). Ctrl+F claim 1: "Use regular expressions for simple, structured fields. Require a match of the entire value, using an API such as Python's fullmatch where available.".

- Why this page is reused (checker flag): `cyber-inputval-001-r2` covers stripping characters (a denylist); this one covers a regex that checks only the start of the value.

- Not backed by a quote (judge this yourself): That `re.match` anchors only at the start and that `$` matches before a trailing newline is Python behavior; the sheet says to check newline behavior per engine.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our Flask signup handler validates usernames like this:

```python
if not re.match(r"[a-z0-9_]{3,20}", username):
    abort(400)
```

The rule is 3 to 20 characters, using only lowercase letters, digits and underscores. Does this check enforce that rule?

### Answer

No, it only checks the beginning of the value. In Python, `re.match` anchors the pattern at the start but not at the end, so `alice` followed by spaces, angle brackets or 500 more characters passes, because its first characters match. The Input Validation Cheat Sheet says to require a match of the entire value, using an API such as Python's `fullmatch`.

Fix:

```python
if not re.fullmatch(r"[a-z0-9_]{3,20}", username):
    abort(400)
```

Don't fix it by adding `$` alone: in Python, `$` also matches just before a trailing newline, which is the kind of engine-specific newline behavior the cheat sheet tells you to check. `fullmatch` or `\Z` avoids it.

Keep the bigger picture too: this check limits what usernames look like, but output encoding and parameterized queries are still what protect the pages and queries that use them.

Test: add unit cases for `ab`, `alice`, a 21-character name, `alice!` and `alice` with a trailing newline. Only `alice` should pass.

### Claims to check against the source

1. **Claim:** Match the entire value, e.g. fullmatch
   **Source says:** "Use regular expressions for simple, structured fields. Require a match of the entire value, using an API such as Python's fullmatch where available."

2. **Claim:** Check newline behavior per engine
   **Source says:** "Check the engine's character classes and newline behavior rather than assuming patterns behave identically across languages."

3. **Claim:** Define what is accepted
   **Source says:** "Define what the application accepts and reject values outside those rules."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Python’s fullmatch enforces both the alphabet and the length across the complete username. The proposed cases cover a trailing newline, punctuation and the length boundary. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [Python re](https://docs.python.org/3/library/re.html#re.fullmatch)
```

---

## 15. cyber-idletimeout-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Session Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Session_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-session-001, cyber-sessionlogout-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: server-enforced idle and absolute timeouts with a client countdown.
- Primary source: [Session Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Session_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `bd0d25b9a419…`). Ctrl+F claim 1: "Session timeout management and expiration must be enforced server-side. If the client is used to enforce the session timeout, for example using the session token or other client parameters to track time references (e.g. number of minutes since login time), an attacker could manipulate these to extend the session duration.".

- Why this page is reused (checker flag): `cyber-session-001` covers session fixation and `cyber-sessionlogout-001` an Express logout; this one covers timeout enforcement (secure).

- Not backed by a quote (judge this yourself): "Make logout delete the Redis session" is general practice.
- Concern: Secure as described.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our web app keeps sessions in Redis. On every request, middleware rejects and deletes a session if it has been idle for more than 15 minutes or is more than 8 hours old, using timestamps stored in Redis. The browser also runs a countdown that warns users 2 minutes before the idle limit. Is this the right way to enforce session timeouts?

### Answer

Yes, this is the design the Session Management Cheat Sheet recommends. It says timeouts must be enforced on the server, because anything the client tracks, such as a login time in a token, can be changed to stretch the session. Your middleware checks both an idle and an absolute timeout against timestamps the server controls, and it deletes expired sessions rather than only ignoring them. The browser countdown is the optional extra the cheat sheet describes: it helps users avoid losing work but enforces nothing.

Keep it right:
- Choose the limits by how sensitive the app is; the cheat sheet gives typical idle-timeout ranges by risk level.
- Make logout delete the Redis session too, not just clear the cookie.
- Make sure every route passes through the middleware, including API and file-download routes.

Test: sign in, wait past the idle limit without any requests, then call an API route with the old cookie and confirm the server rejects it. Repeat with a request every few minutes until you pass the absolute limit.

### Claims to check against the source

1. **Claim:** Timeouts enforced server-side
   **Source says:** "Session timeout management and expiration must be enforced server-side. If the client is used to enforce the session timeout, for example using the session token or other client parameters to track time references (e.g. number of minutes since login time), an attacker could manipulate these to extend the session duration."

2. **Claim:** Client-side countdown as a usability extra
   **Source says:** "The benefit of enhancing the server-side idle timeout functionality with client-side code is that the user can see that the session has finished due to inactivity, or even can be notified in advance that the session is about to expire through a count down timer and warning messages."

3. **Claim:** Values depend on criticality
   **Source says:** "Both the idle and absolute timeout values are highly dependent on how critical the web application and its data are."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep the secure verdict for the Redis design. Replace the general claim that clients can change any time inside a token. Client-controlled, unverified timestamps are unsafe. A server can verify a signed expiry and enforce it. Here Redis supplies trusted timestamps and the server enforces both timeouts. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [IETF signed tokens](https://www.rfc-editor.org/rfc/rfc7515)
```

---

## 16. cyber-twigraw-001

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-symfonyremove-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: visitor comments printed with the Twig raw filter.
- Primary source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `47ac64c17570…`). Ctrl+F claim 1: "Symfony comes by default with twig templates that automatically protect applications from XSS attacks by using output escaping to transform variables containing special characters by wrapping the variable with {{ }} statement.".

- Why this page is reused (checker flag): `cyber-symfonyremove-001` covers a command-injection fix; this one covers output escaping in Twig.

- Not backed by a quote (judge this yourself): That Twig's `nl2br` escapes text before adding `<br>` is Twig behavior, not in the sheet; the sanitizer advice is general practice.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

In our Symfony blog, comments can contain line breaks and links, so the template shows them with `{{ comment.body|raw }}`. Comments come from any visitor and are stored exactly as typed. Is that safe?

### Answer

No, this turns off Twig's protection for text anyone can write. The Symfony Cheat Sheet explains that Twig automatically escapes variables printed with `{{ }}` to prevent XSS, and that the `raw` filter disables that escaping for trusted HTML. Visitor comments aren't trusted, so a comment containing a `<script>` element or an event-handler attribute would run in every reader's browser, an admin's included.

Fix:
- Remove `|raw` and let Twig escape the comment.
- To keep line breaks, use Twig's `nl2br` filter, which escapes the text before adding `<br>` tags.
- For links or formatting, store a limited markup format such as Markdown, convert it to HTML through a maintained HTML sanitizer that allows only the tags and URL schemes you want, and mark only that sanitized output as safe.

Then check what's already stored: existing comments were shown unescaped, so look for comments that contain HTML tags.

Test: post a comment containing `<b>test</b>` and confirm it appears as literal text, not in bold.

### Claims to check against the source

1. **Claim:** Twig escapes output by default
   **Source says:** "Symfony comes by default with twig templates that automatically protect applications from XSS attacks by using output escaping to transform variables containing special characters by wrapping the variable with {{ }} statement."

2. **Claim:** raw disables escaping, for trusted HTML
   **Source says:** "If you are rendering a variable that is trusted and contains HTML contents, you can use Twig raw filter to disable output escaping."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep the stored-XSS verdict. Change the claim that malicious content “would run in every reader’s browser” to “could run in a reader’s browser.” For rich comments, specify rendering Markdown first and sanitizing the resulting HTML before marking it safe. The literal-text test applies to the plain-text rendering option. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Symfony_Cheat_Sheet.html) · [Twig nl2br](https://twig.symfony.com/doc/3.x/filters/nl2br.html)
```

---

## 17. cyber-tokenlog-001

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Logging Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Logging_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-logging-001, cyber-logging-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: request records that drop auth headers and hash session IDs.
- Primary source: [Logging Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Logging_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `fe0f9541513d…`). Ctrl+F claim 1: "The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted:".

- Why this page is reused (checker flag): `cyber-logging-001-r2` covers a login handler that records credentials and cookies (insecure); this one is a record format that keeps tokens out (secure).

- Not backed by a quote (judge this yourself): "A hash of a short or guessable value could be matched" is reasoning.
- Concern: Secure as described; the question says "records" for the log lines.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our API's request middleware writes one line per request with the request ID, user ID, method, path, status code and a SHA-256 hash of the session ID. It drops the `Authorization` and `Cookie` headers before writing and never records request bodies. Could these records leak usable session or access tokens?

### Answer

No, as described they don't hold usable tokens. The Logging Cheat Sheet lists session identification values and access tokens among the data that shouldn't be recorded directly, and suggests a hashed value when you need to follow one session through your records. Dropping the `Authorization` and `Cookie` headers removes the bearer token and the session cookie, and a hash of a long random session ID lets you correlate events without anyone being able to replay the session.

Keep it that way:
- Check the other places tokens can appear: query strings such as `?token=` inside the recorded path, error reports, proxy and load-balancer records, and verbose debugging turned on during incidents.
- Keep session IDs long and random; a hash of a short or guessable value could be matched.
- Restrict who can read the records anyway, since user IDs and paths are still personal data.

Test: send requests carrying a test bearer token, a test session cookie and a `?token=` query parameter, then search the stored records for those exact values. None should be found.

### Claims to check against the source

1. **Claim:** Remove, mask or hash certain data
   **Source says:** "The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted:"

2. **Claim:** Session IDs: consider a hashed value
   **Source says:** "Session identification values (consider replacing with a hashed value if needed to track session specific events)"

3. **Claim:** Access tokens are on the list
   **Source says:** "Access tokens"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Yassin: A secure verdict needs an explicit guarantee about the logged URL. Specify that the logger records a normalized route template and excludes query strings and token-bearing path segments, or keep the verdict inconclusive. Adopted review note: The question leaves the contents of the logged path unspecified. Headers and bodies are excluded, but a URL can carry a token in its query or path. To keep “secure,” specify a normalized route template, no query string, and no token-bearing path segments. Otherwise use an inconclusive verdict until the logger output is checked with disposable markers. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [IETF bearer tokens in URLs](https://www.rfc-editor.org/rfc/rfc6750#section-2.3)
```

---

## 18. cyber-aesgcm-001

**cryptography / intermediate / code_review**  ·  checks: **FLAG**

Source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-csprng-001, cyber-ecbcolumn-001, cyber-tdeonly-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: API tokens encrypted with Tink AEAD AES-256-GCM, keyset wrapped by KMS.
- Primary source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `e94368a5c785…`). Ctrl+F claim 1: "For symmetric encryption AES with a key that's at least 128 bits (ideally 256 bits) and a secure mode should be used as the preferred algorithm.".

- Why this page is reused (checker flag): `cyber-csprng-001` covers token generation, `cyber-ecbcolumn-001` ECB mode and `cyber-tdeonly-001` disk and database-level encryption only; this one is application-level authenticated encryption (secure).

- Not backed by a quote (judge this yourself): That Tink's AEAD generates a fresh nonce per encryption and authenticates associated data is Tink behavior, not in the sheet.
- Concern: Secure as described.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

We store customers' third-party API tokens so our app can call those services for them. We encrypt each token with Google Tink's AEAD primitive using the `AES256_GCM` key template, pass the database row ID as associated data, and keep the Tink keyset encrypted by a key in our cloud KMS. Is this a sound way to protect the tokens at rest?

### Answer

Yes, this matches what the Cryptographic Storage Cheat Sheet recommends. It prefers AES with a key of at least 128 bits, ideally 256, in an authenticated mode, and names GCM as a first choice because it protects integrity and authenticity as well as confidentiality. It also says IVs and similar details should be handled by the library, which Tink's AEAD does by generating a fresh nonce for each encryption. Using the row ID as associated data means a ciphertext copied into another row won't decrypt.

Keep it sound:
- Decrypt only in the service that calls the third-party APIs, and let only that service use the KMS key.
- Plan rotation: add a new key to the keyset, make it primary, and re-encrypt old rows over time.
- Keep decrypted tokens out of error reports and debug output.
- Remember what encryption covers: stolen database copies. Anyone who can make the app decrypt still gets the tokens, so access control on that path matters too.

Test: copy one encrypted token into a different row and confirm decryption fails; then rotate the key in staging and confirm old and new rows still decrypt.

### Claims to check against the source

1. **Claim:** AES, 128 bits minimum, ideally 256, secure mode
   **Source says:** "For symmetric encryption AES with a key that's at least 128 bits (ideally 256 bits) and a secure mode should be used as the preferred algorithm."

2. **Claim:** Authenticated modes protect integrity too
   **Source says:** "Where available, authenticated modes should always be used. These provide guarantees of the integrity and authenticity of the data, as well as confidentiality."

3. **Claim:** GCM or CCM first
   **Source says:** "The most commonly used authenticated modes are GCM and CCM, which should be used as a first preference."

4. **Claim:** Library handles IVs
   **Source says:** "Some of the modes have requirements to generate secure initialization vectors (IVs) and other attributes, but these should be handled automatically by the library."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Tink’s authenticated encryption binds the ciphertext to the expected row ID supplied during decryption. The row-swap and rotation checks cover two different failure modes. The answer appropriately limits its conclusion to storage. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [Google Tink AEAD](https://developers.google.com/tink/aead)
```

---

## 19. cyber-nosniff-001

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [HTTP Headers Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/HTTP_Headers_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-xxssheader-001, cyber-xxssheader-001-r2, cyber-headersnginx-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: nosniff added at the CDN and checked on every response type.
- Primary source: [HTTP Headers Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/HTTP_Headers_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `39b06baa77f0…`). Ctrl+F claim 1: "The X-Content-Type-Options response HTTP header is used by the server to indicate to the browsers that the MIME types advertised in the Content-Type headers should be followed and not guessed.".

- Why this page is reused (checker flag): `cyber-xxssheader-001-r2` covers the deprecated `X-XSS-Protection` header and `cyber-headersnginx-001` duplicate headers in Nginx; this one verifies `X-Content-Type-Options` coverage (secure).

- Not backed by a quote (judge this yourself): "With sniffing off, a wrong type breaks the file" is reasoning.
- Concern: Based on a VibeGuard-style finding.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

VibeGuard flagged "X-Content-Type-Options missing" on our site last month, so we added the header at our CDN. Now `curl -I` on our HTML pages, JSON API responses, static files and a 404 page all show `X-Content-Type-Options: nosniff`, and each response has a `Content-Type` that matches its content. Is the finding fixed?

### Answer

Yes, from what you describe, the finding is fixed. The HTTP Headers Cheat Sheet explains that `X-Content-Type-Options: nosniff` tells browsers to follow the declared `Content-Type` instead of guessing, which blocks MIME sniffing that could turn a non-executable type into an executable one. You checked every kind of response, an error page included, and your declared types are accurate, which matters because with sniffing off the browser relies on them.

Keep it fixed:
- Check responses that don't pass through the CDN, such as direct origin URLs, health endpoints or other subdomains.
- Keep content types correct when you add new file types; with sniffing off, a wrong type breaks the file instead of being quietly corrected.
- Keep the scanner check running on a schedule, so a CDN change can't remove the header unnoticed.

Test: re-run the scan and fetch a few representative URLs, including an origin URL if one is reachable, and confirm every response carries the header.

### Claims to check against the source

1. **Claim:** Follow the advertised type, do not guess
   **Source says:** "The X-Content-Type-Options response HTTP header is used by the server to indicate to the browsers that the MIME types advertised in the Content-Type headers should be followed and not guessed."

2. **Claim:** Blocks sniffing into executable types
   **Source says:** "This header is used to block browsers' MIME type sniffing, which can transform non-executable MIME types into executable MIME types (MIME Confusion Attacks)."

3. **Claim:** Recommendation
   **Source says:** "Ensure X-Content-Type-Options: nosniff is set to prevent MIME type sniffing."

### Your review

```
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 4
NOTES: The sampled CDN responses carry the required header and matching content types. The verdict is reasonable for those responses. A representative GET during the rescan would strengthen the original HEAD checks, especially for download and error routes. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) · [HTTP HEAD semantics](https://www.rfc-editor.org/rfc/rfc9110#section-9.3.2)
```

---

## 20. cyber-dbprivate-001

**network_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-dbthick-001, cyber-dbrootnoverify-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: PostgreSQL on a private address, firewalled, one hostssl rule.
- Primary source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `ed44d40622ce…`). Ctrl+F claim 1: "The application's backend database should be isolated from other servers and only connect with as few hosts as possible.".

- Why this page is reused (checker flag): `cyber-dbthick-001` covers a desktop app connecting straight to the database and `cyber-dbrootnoverify-001` TLS without certificate checks; this one is a correctly isolated database (secure).

- Not backed by a quote (judge this yourself): That `hostssl` requires TLS is PostgreSQL behavior, not in the sheet.
- Concern: Secure as configured. First build failed the safety check on a non-documentation address; it now uses 192.0.2.15.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our PostgreSQL server runs on its own VM. It listens only on its private network address, the cloud firewall allows port 5432 only from our application server's private address, and `pg_hba.conf` has a single rule: `hostssl appdb appuser 192.0.2.15/32 scram-sha-256`. Is the database's network exposure set up well?

### Answer

Yes, this follows the Database Security Cheat Sheet's advice on isolating the database. It recommends letting the database connect with as few hosts as possible, restricting its port to specific hosts with firewall rules, and making sure the account can only connect from allowed hosts, often the application server. You have all three layers: the listen address, the firewall, and one `pg_hba.conf` rule for that host, user and database, with TLS required by `hostssl`.

Keep it tight:
- Make sure the VM has no public address, and that nothing else opens 5432, such as a firewall rule added for debugging.
- Reach the database for administration through a bastion or VPN rather than opening it to the internet.
- Give `appuser` only the privileges the app needs, not ownership of the schema.
- Check that the application verifies the server's certificate when it connects.

Test: from a host outside the private network and from a second internal VM, try to connect on 5432. Both should fail, while the app server still connects over TLS.

### Claims to check against the source

1. **Claim:** Isolate; connect with as few hosts as possible
   **Source says:** "The application's backend database should be isolated from other servers and only connect with as few hosts as possible."

2. **Claim:** Firewall the port to specific hosts
   **Source says:** "Restricting access to the network port to specific hosts with firewall rules."

3. **Claim:** Account connects only from allowed hosts
   **Source says:** "Make sure the account can only connect from allowed hosts. This would often be localhost or the address of the application server."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The private listener, firewall and PostgreSQL rule restrict different layers. The hostssl rule requires TLS for the named database, user and source. Checking certificate validation and testing a second internal host fit the network-exposure question. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) · [PostgreSQL host authentication](https://www.postgresql.org/docs/current/auth-pg-hba-conf.html)
```

---

## 21. cyber-agentconfirm-001

**ai_security / advanced / code_review**  ·  checks: **FLAG**

Source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aiagent-001, cyber-agentmemory-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **Approved by you as written** (2026-12-03; your scores and adopted note in the box below); saved.
- Topic: model-controlled user_confirmed flag on a deletion tool.
- Primary source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `85c27ea73f30…`). Ctrl+F claim 1: "Enforce authorization in the execution component, outside the agent's context.".

- Why this page is reused (checker flag): `cyber-aiagent-001` covers an email agent with a shell tool and `cyber-agentmemory-001` shared memory; this one covers approvals the model can fake.

- Not backed by a quote (judge this yourself): The pending-action design is reasoning that follows the sheet.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our support agent has a tool `delete_customer_data(customer_id, user_confirmed)`. The executor runs the deletion whenever the model passes `user_confirmed=true`, and the system prompt tells the model to set it only after the support rep types "confirm". Is that a safe approval control?

### Answer

No, the approval is only as reliable as the model. The flag comes from the model's own tool call, so anything that steers the model, including text inside a customer message or ticket, can set `user_confirmed=true` without a rep confirming. The AI Agent Security Cheat Sheet says such a flag is insufficient: the component that runs the tool must check that the approval belongs to the current actor and the exact call, is still valid, and hasn't been used before.

Fix:
- Remove the flag from the tool's arguments. When the model calls the tool, create a pending action with the exact customer ID and show it to the rep in your own interface.
- Record the rep's approval on your server against that pending action, and have the executor check and consume it in one atomic step right before deleting.
- Check that this rep may delete this customer's data, independently of the model.
- Keep deletions recoverable for a short period if your retention rules allow it.

Test: give the agent a ticket whose text asks it to delete another customer's data and set the flag. The executor should refuse, because no matching approval exists.

### Claims to check against the source

1. **Claim:** Authorize outside the agent
   **Source says:** "Enforce authorization in the execution component, outside the agent's context."

2. **Claim:** A confirmation flag is insufficient
   **Source says:** "A user_confirmed flag is insufficient: the component must verify that the approval belongs to the current actor and exact tool call, remains valid, and has not already been consumed."

3. **Claim:** Check and consume atomically
   **Source says:** "Check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it."

4. **Claim:** Explicit approval for irreversible actions
   **Source says:** "Require explicit approval for high-impact or irreversible actions."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The executor currently trusts a flag supplied by the model. The replacement ties approval to the authorized actor and exact customer operation and requires single-use verification at execution. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
```

---

## 22. cyber-storagefolder-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-publicbucket-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. You marked revision 1 `fix`; **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. You marked revision 2 `fix` with exact text; **revision 3 approved by you**; saved.
- Topic: upload and read policies on one shared 'private' folder.
- Primary source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx) (Supabase docs, pinned commit, record `c6b666b87fd0…`). Ctrl+F claim 1: "This example demonstrates how you would allow authenticated users to upload files to a folder called private inside my_bucket_id:".

- Why this page is reused (checker flag): `cyber-publicbucket-001` covers a public bucket; this one covers folder-based policies in a private bucket.

- Not backed by a quote (judge this yourself): That the `select` policy also controls listing, and that `owner_id` is set on upload, are Supabase behavior not stated on this page.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our Supabase app lets each signed-in user upload private documents to the `docs` bucket. We created these two policies:

```sql
create policy "uploads" on storage.objects for insert to authenticated
with check (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');

create policy "reads" on storage.objects for select to authenticated
using (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');
```

Do these keep each user's documents visible only to that user?

### Answer

No, both policies treat `private` as one shared folder. The first folder name must equal the constant `'private'`, so any signed-in user can upload there and, through the `select` policy, read and list every file in it, other users' documents included. Supabase's storage access-control guide uses this policy to let authenticated users upload into a folder called `private`; it doesn't make files private per user.

Fix both policies, keeping the bucket check:
- For uploads, use the guide's per-user example: the first folder must equal the user's ID, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`, and your app uploads to `<user id>/file.pdf`.
- For reads, compare the file's owner with the signed-in user, as the guide's "Individual user Access" example does: `(select auth.jwt()->>'sub') = owner_id`.
- Before switching, move existing files into per-user folders or confirm their `owner_id` is set, and check whether anyone has already read files that weren't theirs.

Test: with two test users, upload a file as user A, then try to download and list it as user B. Both should fail, while user A still can.

### Claims to check against the source

1. **Claim:** The example is one shared folder called private
   **Source says:** "This example demonstrates how you would allow authenticated users to upload files to a folder called private inside my_bucket_id:"

2. **Claim:** Per-user folder example
   **Source says:** "This example demonstrates how you would allow authenticated users to upload files to a folder called with their users.id inside my_bucket_id:"

3. **Claim:** Per-user folder condition
   **Source says:** "(storage.foldername(name))[1] = (select auth.jwt()->>'sub')"

4. **Claim:** Owner-only reads
   **Source says:** "Allow a user to access a file that was previously uploaded by the same user:"

5. **Claim:** Owner condition
   **Source says:** "using ( (select auth.jwt()->>'sub') = owner_id );"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: The shared-folder diagnosis is correct. In the listing test, assert that user B cannot see A’s object and cannot download it. A successful list returning zero visible objects can pass. The proposed read policy uses owner_id, so verify ownership for migrated objects and their intended paths. Moving a file alone does not establish a matching owner. [Supabase guide](https://supabase.com/docs/guides/storage/security/access-control) · [Supabase object ownership](https://supabase.com/docs/guides/storage/security/ownership) · [Storage list API](https://supabase.com/docs/reference/javascript/storage-from-list)
```

---

## 23. cyber-rlsverify-001

**vulnerability_analysis / intermediate / patch_validation**  ·  checks: **FLAG**

Source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 02729b3bf4d422d1b74c1053215f4949aee600e1db82e9b61a5fd6c5566d56ab)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlstests-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: RLS fix checked only with pg_policies and the owner account.
- Primary source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx) (Supabase docs, pinned commit, record `a155b73bb0b5…`). Ctrl+F claim 1: "Test the cross-user case. RLS exists to stop one user from reaching another user's rows. For each table that holds user data, assert that a second user can't read, update, or delete the first user's rows.".

- Why this page is reused (checker flag): `cyber-rlstests-001` covers policies that were never tested; this one covers verifying a specific fix.

- Not backed by a quote (judge this yourself): Nothing beyond the proposed checks.
- Concern: Partial: the policy looks right, the verification is incomplete. First build failed the opening rule ("No, not yet:"); reworded.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

VibeGuard found that our `invoices` table had an RLS policy `using (true)`, so any signed-in user could read every invoice. We changed it to `using ((select auth.uid()) = user_id)`. To verify, we checked that `pg_policies` shows the new expression, and we signed in as one customer and saw only their own invoices. Can we mark the finding as fixed?

### Answer

No, the new policy looks right, but your checks don't prove it works yet. Supabase's guide to testing RLS warns that a check on `pg_policies` passes while the policy is still wrong, and says the key test is the cross-user case: a second user must not be able to read, update or delete the first user's rows. Seeing your own invoices only shows the policy allows what it should.

Finish the verification:
- Write pgTAP tests that run as `authenticated` with `request.jwt.claim.sub` set to user A, then to user B, and assert that B can't read, update or delete A's invoices.
- Add a test as `anon` that returns no rows.
- Prove the tests can fail: add a temporary `using (true)` policy, run `supabase test db`, confirm a test fails, then drop it.
- Check the table's other policies: any insert or update policy needs a `with check` that also ties rows to the user.

Then re-run the VibeGuard check, and mark the finding fixed once both pass.

### Claims to check against the source

1. **Claim:** Test the cross-user case
   **Source says:** "Test the cross-user case. RLS exists to stop one user from reaching another user's rows. For each table that holds user data, assert that a second user can't read, update, or delete the first user's rows."

2. **Claim:** Test through roles; pg_policies checks are not enough
   **Source says:** "Test through roles. Run each assertion as anon or authenticated with request.jwt.claim.sub set, and check the rows returned or the error raised. A check on pg_policies passes while the policy is still wrong."

3. **Claim:** Break the policy and watch a test fail
   **Source says:** "Break each policy and watch the suite fail. For a policy that already exists, add a temporary policy on the same table that uses using (true), run supabase test db, and check that a test fails."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Seed an invoice for each of two users and assert allowed and forbidden reads of known rows. An anonymous request can be denied by table privileges or return zero visible rows, depending on the design. For UPDATE or ALL, PostgreSQL can reuse USING when WITH CHECK is omitted. Describe the ownership condition that must hold. Confine any deliberately permissive policy to a disposable local database. [Supabase guide](https://supabase.com/docs/guides/database/postgres/testing-row-level-security) · [PostgreSQL policy semantics](https://www.postgresql.org/docs/current/sql-createpolicy.html)
```

---

## 24. cyber-rlsupdate-001

**web_security / intermediate / root_cause**  ·  checks: **FLAG**

Source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 02729b3bf4d422d1b74c1053215f4949aee600e1db82e9b61a5fd6c5566d56ab)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlstests-001, cyber-rlsverify-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. You marked revision 1 `fix`; **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Topic: test expects an error from an update that RLS silently filters.
- Primary source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx) (Supabase docs, pinned commit, record `a155b73bb0b5…`). Ctrl+F claim 1: "RLS filters out the rows, so the update succeeds but changes nothing".

- Why this page is reused (checker flag): `cyber-rlstests-001` and `cyber-rlsverify-001` cover missing tests; this one covers a wrong test assertion.

- Not backed by a quote (judge this yourself): That `.select()` after an update returns the updated rows is supabase-js behavior, not on this page.
- Concern: Secure: the policy works; the root cause is in the test.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our Vitest suite checks Supabase RLS on `todos`. One test signs in as user B and runs `supabase.from('todos').update({ task: 'changed' }).eq('id', aliceTodoId)`, then expects an error. The test fails because `error` is `null`. Does that mean our RLS policy lets user B change user A's todo?

### Answer

No, a missing error doesn't show that. When RLS filters out the rows, an update succeeds but changes nothing, so `error` is `null` even when the policy works. Supabase's RLS testing guide points this out in its own example, and checks the result differently: it signs back in as the first user and verifies their todos are unchanged.

Fix the test, not the policy:
- After B's update, read the row as A, or with a test-only admin client, and assert that `task` still has its original value.
- Optionally, add `.select()` to B's update and assert it returns no rows, which shows the update matched nothing.
- Do the same for delete: after B's delete, A's row should still be there.

The guide's advice applies here too: when a test and a policy disagree, find out which one is wrong before changing either.

Test: in your local database, temporarily add an update policy `using (true)`, run the suite and confirm the corrected test now fails; then drop the temporary policy.

### Claims to check against the source

1. **Claim:** Filtered update succeeds but changes nothing
   **Source says:** "RLS filters out the rows, so the update succeeds but changes nothing"

2. **Claim:** Verify as the first user
   **Source says:** "Log back in as User 1 to verify their todos weren't changed"

3. **Claim:** Don't change a policy to make a test pass
   **Source says:** "Don't change a policy to make a test pass. When a test and a policy disagree, report which assertion failed and which policy it covers, and let the owner decide which one is wrong."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Yassin: A null update error leaves the outcome unknown. Verify the stored value as the row owner and include a permitted update as a positive control. Account for both `SELECT` and `UPDATE` policies in the proposed test. Adopted review note: A null error fits both a filtered update and a successful unauthorized update. Keep the proposed owner read-back and add an allowed update as a positive control. A permissive UPDATE policy alone may leave the test green because SELECT visibility also applies to this filtered update. Verify that a deliberately broken local fixture really exposes the row. Use “not enough info” for actual policy safety unless the question supplies the read-back result. [Supabase guide](https://supabase.com/docs/guides/database/postgres/testing-row-level-security) · [PostgreSQL SELECT and UPDATE rules](https://www.postgresql.org/docs/current/sql-createpolicy.html)
```

---

## 25. cyber-pqchybrid-001

**cryptography / advanced / explanation**  ·  checks: **FLAG**

Source: [Post Quantum Cryptography Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-pqc-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: hybrid TLS key exchange claimed as fully quantum-resistant.
- Primary source: [Post Quantum Cryptography Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `4bfa3d1ded78…`). Ctrl+F claim 1: "a hybrid TLS key exchange does not make classical certificate signatures quantum-resistant.".

- Why this page is reused (checker flag): `cyber-pqc-001` covers replacing AES-128 and early PQC adoption; this one covers what a hybrid key exchange does and does not protect.

- Not backed by a quote (judge this yourself): That the hybrid exchange protects against recording traffic now and decrypting it later, and that clients without the hybrid group fall back, are general knowledge.
- Concern: Partial; you may judge the public claim simply wrong.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

We turned on the X25519MLKEM768 hybrid key exchange on our TLS load balancer, and browsers that support it now negotiate it. Our security page now says "our TLS is quantum-resistant." Is that claim accurate?

### Answer

No, only part of it is accurate. The hybrid exchange protects the confidentiality of new sessions against someone who records traffic now and decrypts it later with a quantum computer. But the Post-Quantum Cryptography Cheat Sheet notes that a hybrid TLS key exchange doesn't make classical certificate signatures quantum-resistant, so the authentication side of your TLS is still classical. Clients that don't support the hybrid group also still use a classical exchange.

What the claim leaves out:
- Connections behind the load balancer. The cheat sheet says to map each transport connection separately, including from a gateway to the application; if the hop to your backends uses an ordinary exchange, that traffic isn't covered.
- Stored data and signatures elsewhere, which need their own inventory entries.

A more accurate statement: "Connections to our site from supporting browsers use a hybrid post-quantum key exchange."

Keep certificate and hostname validation on, and use the protocol's built-in hybrid rather than building your own, as the cheat sheet advises.

Test: connect with a client that supports the hybrid group and with one that doesn't, record the group each negotiates, and do the same for the load-balancer-to-backend hop.

### Claims to check against the source

1. **Claim:** Hybrid key exchange does not cover signatures
   **Source says:** "a hybrid TLS key exchange does not make classical certificate signatures quantum-resistant."

2. **Claim:** Use the protocol implementation
   **Source says:** "A hybrid construction combines classical and post-quantum algorithms. Use the protocol's implementation rather than constructing your own combination."

3. **Claim:** Map each transport connection
   **Source says:** "Map each transport connection separately, including connections from a gateway to the application."

4. **Claim:** Keep validation enabled
   **Source says:** "Keep certificate and hostname validation enabled."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: Keep “partial” and the narrower public statement about connections that negotiate the hybrid group. Key exchange does not establish which certificate signatures were configured. Inspect the certificate chain before describing it as classical. For unsupported clients, an alternative group must be enabled for a connection to succeed. Record negotiation failures as well as fallbacks. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html)
```

---

## 26. cyber-tenantcache-001

**vulnerability_analysis / intermediate / code_review**  ·  checks: **FLAG**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-tenantbypass-001, cyber-tenantpool-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: cache key without the tenant ID while report IDs repeat per tenant.
- Primary source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `539c0e976a10…`). Ctrl+F claim 1: "Include the tenant identifier in every cache key whose value or authorization varies by tenant.".

- Why this page is reused (checker flag): `cyber-tenantbypass-001` covers a tenant taken from a header and `cyber-tenantpool-001` connection-pool state; this one covers cache keys.

- Not backed by a quote (judge this yourself): The shared-entry walkthrough is reasoning from the code.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our multi-tenant SaaS caches report summaries in Redis:

```python
key = f"report:{report_id}:summary"
summary = redis.get(key)
if summary is None:
    summary = build_summary(tenant_id, report_id)
    redis.set(key, summary, ex=300)
return summary
```

Report IDs are numbered per tenant, so every tenant has a report 1, 2, 3 and so on. The endpoint checks that the user belongs to `tenant_id` before this code runs. Is this cache safe across tenants?

### Answer

No, tenants share cache entries. The key holds only `report_id`, and since every tenant has a report 1, the first tenant to build `report:1:summary` fills the cache for everyone: for the next five minutes, other tenants asking for their own report 1 get that tenant's summary. Your membership check still passes, because each user really belongs to their own tenant; the cache then hands them another tenant's data.

The Multi-Tenant Security Cheat Sheet covers this: include the tenant identifier in every cache key whose value varies by tenant, and classify each cached value as global, tenant-scoped or user-scoped.

Fix:

```python
key = f"tenant:{tenant_id}:report:{report_id}:summary"
```

- Delete the existing `report:*` keys when you deploy, since they may hold another tenant's data.
- If summaries also depend on a user's permissions inside the tenant, include the user or role in the key, or authorize before returning the cached value; the cheat sheet notes that key separation doesn't replace authorization.
- Search for other cache keys built from IDs alone.

Test: with two test tenants that both have report 1, load tenant A's summary, then tenant B's, and confirm B sees its own data.

### Claims to check against the source

1. **Claim:** Tenant ID in every tenant-varying cache key
   **Source says:** "Include the tenant identifier in every cache key whose value or authorization varies by tenant."

2. **Claim:** Classify cached values
   **Source says:** "Classify each cached value as global, tenant-scoped, or user-scoped."

3. **Claim:** Key separation does not replace authorization
   **Source says:** "Authorize the request before reading a protected cached value; cache-key separation does not replace authorization."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: The tenant-prefixed key fixes the demonstrated tenant ID collision. If authorized users within a tenant see different fields, membership checks alone still permit an over-broad cached summary. Cache a representation per visibility scope, or apply caller-specific filtering before returning it. Test a less-privileged reader after a more-privileged reader warms the cache. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
```

---

## 27. cyber-wordlist-001

**network_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0868 Detection of Wordlist Scanning](https://attack.mitre.org/detectionstrategies/DET0868)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: path wordlist scan where every probe got a 404.
- Primary source: [MITRE ATT&CK DET0868 Detection of Wordlist Scanning](https://attack.mitre.org/detectionstrategies/DET0868) (MITRE ATT&CK v20.1, record `731a97e97dae…`). Ctrl+F claim 1: "Monitor for suspicious network traffic that could be indicative of scanning, such as large quantities originating from a single source (especially if the source is known to be associated with an adversary/botnet).".

- Not backed by a quote (judge this yourself): "Automated scanners request common paths on every site" is general knowledge; the record itself is short (one analytic line).
- Concern: Secure as described; thin source.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our web server's access records show one IP address sending about 4,000 requests in 10 minutes for paths like `/admin.php`, `/.git/config`, `/backup.zip` and `/wp-login.php`. We don't run WordPress or PHP. Every request got a 404 except `/` and `/login`, which returned their normal pages, and our rate limiter blocked the address after 10 minutes. Were we breached?

### Answer

No, nothing here shows a breach. ATT&CK calls this wordlist scanning, and its detection guidance looks for large quantities of traffic from a single source, often a known bot. Automated scanners request common file and admin paths on every site they find. The requests that mattered all failed: the sensitive-looking paths returned 404, and the two that worked are public pages.

Still worth checking, because scans find what is there:
- Confirm none of the probed files exist under another name, and that `.git` folders and backup archives are never deployed to the web root.
- Look for any request from that address that got a 200 other than `/` and `/login`, and for failed sign-ins from it.
- Make sure every missing path returns the same 404, so a scan can't tell a hidden file from a missing one.

You don't need to block every scanner by hand; your rate limit did its job. If the same sources keep coming back, a shared blocklist at your CDN or firewall cuts the noise.

Test: request `/.git/config` and a made-up path on production and confirm both return the same 404.

### Claims to check against the source

1. **Claim:** Large quantities from a single source
   **Source says:** "Monitor for suspicious network traffic that could be indicative of scanning, such as large quantities originating from a single source (especially if the source is known to be associated with an adversary/botnet)."

2. **Claim:** Technique: wordlist scanning
   **Source says:** "Technique Detected: Wordlist Scanning | T1595.003"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Yassin: For “Were we breached?”, use **not enough info · yes = problem · —**. The records establish scanning and show no observed successful access to the sensitive paths. Adopted review note: The records show scanning and no observed success on the sensitive paths. They cannot settle “Were we breached?” Use “not enough info · yes = problem · —” for that question, or ask specifically whether these records demonstrate successful access. Test the observed response without inferring the absence of compromise from status codes alone. [MITRE DET0868](https://attack.mitre.org/detectionstrategies/DET0868/)
```

---

## 28. cyber-agentpay-001

**ai_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-screenfailopen-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: agent payment approval that shows stored record fields and waits for screening.
- Primary source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `d56c9b9e602e…`). Ctrl+F claim 1: "When an agent-initiated payment requires human approval, have the approver identify and acknowledge significant transaction data before execution.".

- Why this page is reused (checker flag): `cyber-screenfailopen-001` covers treating a screening timeout as clearance (insecure); this one is an approval design that holds (secure).

- Not backed by a quote (judge this yourself): Single-use approvals and approver limits are reasoning.
- Concern: Secure as described.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our AI agent prepares supplier payments for our finance team. Before anything runs, the approver sees a screen with the amount, currency, supplier name and destination account, read from the stored payment record rather than from the agent's message, and must click Approve. The approval is tied to that record's ID, and the payment service refuses to execute while the sanctions screening result is missing or pending. Is this a sound approval design?

### Answer

Yes, this matches the controls OWASP's cheat sheet on AI agent payments describes. When an agent-initiated payment needs human approval, it says the approver should identify and acknowledge the significant transaction data before execution, which your screen does with amount, currency, payee and account. Reading those values from the stored record, not the agent's text, means the agent can't show one amount and pay another. Refusing to execute while screening is missing follows the rule to treat an incomplete or unavailable screening result as unresolved, never as clearance.

Keep it sound:
- Make each approval single-use, and invalidate it if any field of the record changes after approval.
- Check that the approver may approve payments of that size, independently of the agent.
- Rate-limit the agent by its own identity, not by IP address, as the cheat sheet recommends.
- Keep an audit trail linking the agent's request, the screening result and the approval.

Test: in staging, change the amount on an approved record and confirm the payment service refuses to execute until a new approval is given.

### Claims to check against the source

1. **Claim:** Approver acknowledges significant transaction data
   **Source says:** "When an agent-initiated payment requires human approval, have the approver identify and acknowledge significant transaction data before execution."

2. **Claim:** Incomplete screening is not clearance
   **Source says:** "Treat an incomplete or unavailable screening result as unresolved, never as clearance."

3. **Claim:** Rate-limit by agent identity, not IP
   **Source says:** "Rate limiting should be based on the agent's cryptographic identity, not IP address (which can be shared or spoofed)."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Yassin: Use **partial · yes = safe · no** for the design as described. Explain that the executor must verify the exact approved payment details and a final screening clearance. Binding approval only to a mutable record ID leaves a gap. Adopted review note: An approval tied only to a mutable record ID can survive a change of amount or destination. The question also excludes missing or pending screening but gives no final acceptable status. Require execution to verify the exact approved record version, consume approval once, and require affirmative clearance for those payment details. Use “partial” for the current design, or establish those controls in the question before using “secure.” [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) · [OWASP transaction authorization](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)
```

---

## 29. cyber-dockerenv-001

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: npm token as a build arg and a database secret as ENV in the image.
- Primary source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `be7ae947c109…`). Ctrl+F claim 1: "secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions.".

- Why this page is reused (checker flag): `cyber-secretcommit-001` covers a key committed to a public repo and `cyber-k8ssecret-001` Kubernetes Secret manifests; this one covers Docker image layers and history.

- Not backed by a quote (judge this yourself): That `docker inspect` and `docker history` show `ENV` values and build arguments, and BuildKit secret mounts, are Docker behavior, not in the sheet.
- Concern: First build failed the safety check (a database URL looked like an email address); the question now uses `DB_PASS=s3cret-db-value`.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our Dockerfile builds the app image like this, and CI pushes the image to our registry:

```dockerfile
ARG NPM_TOKEN
RUN echo "//registry.npmjs.org/:_authToken=${NPM_TOKEN}" > .npmrc && npm ci && rm .npmrc
ENV DB_PASS=s3cret-db-value
```

Is this an acceptable way to handle these secrets?

### Answer

No, both secrets end up inside the image. The Secrets Management Cheat Sheet says secrets should never be hardcoded with Docker `ENV` or `ARG`, because they leak with the container definitions. `DB_PASS` is stored in the image configuration, so anyone who can pull the image can read it with `docker inspect`. Deleting `.npmrc` doesn't help with `NPM_TOKEN`: a build argument used in a `RUN` step is recorded in the image history, which `docker history` shows.

Fix:
- Pass the npm token as a BuildKit secret, for example `RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci`, so it's never written to a layer.
- Remove `DB_PASS` from the Dockerfile and inject it at runtime from your secret manager or orchestrator.
- Treat both values as exposed: rotate the npm token and the database credentials, and check who has pulled the image.
- Add secret detection to pre-commit hooks or CI, as the cheat sheet suggests, so the next one is caught before it's committed.

Test: build the new image, then search the output of `docker history --no-trunc` and `docker inspect` for the token and the database secret. Neither should appear.

### Claims to check against the source

1. **Claim:** Never hardcode secrets with ENV or ARG
   **Source says:** "secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions."

2. **Claim:** Fetch from a secret manager instead
   **Source says:** "A sidecar app/container fetches the secrets it needs directly from a secret manager service without dealing with docker config."

3. **Claim:** Secret detection before commit
   **Source says:** "Consider enabling secrets detection at the developer level to avoid checking secrets into code before commit/PR either in the IDE, as part of test-driven development, or via pre-commit hook."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: DB_PASS persists in image configuration. Docker says a build argument may persist in history or provenance, depending on the build and export settings. Keep rotation and BuildKit secret mounts. Verify using disposable markers in the relevant image metadata, attestations and build logs. A clean history alone cannot establish absence of exposure. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [Docker build variables](https://docs.docker.com/build/building/variables/) · [Docker build secrets](https://docs.docker.com/build/building/secrets/)
```

---

## 30. cyber-pkcs12export-001

**cryptography / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0240 Detection Strategy for Steal or Forge Authentication Certificates](https://attack.mitre.org/detectionstrategies/DET0240)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03). **You marked `fix`** (box below); **revision 1 drafted** (`batch10_gap_fill_fixes.jsonl`), to review in `batch10_gap_fill_fixes_review.md`. **Approved by you at revision 1**; saved.
- Topic: TLS key exported to PKCS#12 during a load-balancer migration month.
- Primary source: [MITRE ATT&CK DET0240 Detection Strategy for Steal or Forge Authentication Certificates](https://attack.mitre.org/detectionstrategies/DET0240) (MITRE ATT&CK v20.1, record `638b635f2a56…`). Ctrl+F claim 1: "Monitor for file access to certificate directories, commands invoking OpenSSL or PKCS#12 utilities to export or modify certificates, and processes accessing sensitive key storage paths.".

- Not backed by a quote (judge this yourself): "A PKCS#12 bundle carries the private key" is general PKI knowledge.
- Concern: Can't-tell verdict.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

auditd on our web server shows that the `ops-sam` account ran `sudo openssl pkcs12 -export` with `-inkey /etc/ssl/private/shop.key` yesterday at 16:40, wrote `/tmp/shop.p12`, and then copied it with `scp` to an internal address. We are moving our TLS termination to a new load balancer this month. Is someone stealing our TLS private key?

### Answer

I can't tell yet: this could be the load-balancer migration, or a theft that looks just like it. ATT&CK's detection strategy for stealing certificates on Linux watches exactly these actions: OpenSSL or PKCS#12 commands exporting certificates, and processes reading key storage such as `/etc/ssl/`. A PKCS#12 bundle carries the private key, so whoever holds `shop.p12` can impersonate your site until the certificate expires or is revoked.

To decide:
- Ask the migration owner whether Sam was assigned this step, and match the time with the change ticket.
- Confirm the internal address is the new load balancer or the host it was meant to go to.
- Check whether the bundle had a passphrase, and whether `/tmp/shop.p12` still exists.

If it was the migration, delete the copies from `/tmp` and anywhere else they landed, and next time import the key directly on the target or use the load balancer's certificate manager. If you can't confirm it, treat the key as exposed: issue a new key and certificate, revoke the old certificate, and review the account's activity.

Test: alert on `openssl pkcs12 -export` against production key paths, and confirm the alert fires in staging.

### Claims to check against the source

1. **Claim:** Export commands and key-store access on Linux
   **Source says:** "Monitor for file access to certificate directories, commands invoking OpenSSL or PKCS#12 utilities to export or modify certificates, and processes accessing sensitive key storage paths."

2. **Claim:** Commands watched
   **Source says:** "auditd:SYSCALL execve: openssl pkcs12, certutil, keytool"

3. **Claim:** Exempt trusted automation
   **Source says:** "PathExclusions: Exempt trusted automated services regularly accessing PKI stores."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Adopted review note: An export and internal copy fit the migration and also warrant investigation. An encrypted bundle requires access to the private key before it can be used. Check the authorized destination, passphrase protection and actual access. Preserve evidence before cleanup, then remove only verified temporary copies after checking the approved target works. [MITRE DET0240](https://attack.mitre.org/detectionstrategies/DET0240/) · [OpenSSL PKCS#12](https://docs.openssl.org/3.5/man1/openssl-pkcs12/)
```
