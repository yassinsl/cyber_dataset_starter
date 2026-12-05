# Review sheet: batch10_gap_fill_fixes.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 10, revision 1, 2026-12-03)

> **Final status (2026-12-03):** rows 2, 4, 6, 7, 24 approved at revision 2, row 22 at revision 3 (your exact text). **Batch 10: 30 of 30 approved; 200 current examples** (214 approved records, 14 superseded). The batch 9 and batch 10 label decisions stay pending for their separate review.

> **Earlier status (2026-12-03): decided.** You adopted the revision 1 review ("Yes, adopt it"; copies `batch10_review_message_2026-12-03_part2.md`, `batch10_review_report_r1_2026-12-03.md`). 16 rows are approved at revision 1 and saved (`batch10_approval_2026-12-03_part2.md`). Rows 2, 4, 6, 7, 22, 24 are marked `fix`; revision 2 is in `batch10_gap_fill_fixes_r2_review.md`. **Batch 10: 24 of 30 approved; 194 current examples.** The counts and checks below describe revision 1 when it was sent (historical).

- These are the 22 rows you marked `fix`. Your words are in the first sheet's boxes (`batch10_gap_fill_review.md`), copied from your message (`batch10_review_message_2026-12-03.md`) and the review report you adopted (`batch10_review_report_2026-12-03.md`).
- Each revision is an **AI-generated draft (Claude), pending your review**. Headings use the **original row numbers**. Same IDs, sources and leakage keys (same split groups). The first draft stays unchanged in `batch10_gap_fill.jsonl` for comparison, and each row below shows the earlier text.
- Proposed labels changed only on rows 24, 27 and 28. Row 27 and row 28 use the labels you set. Row 24 follows the note you adopted ("not enough info" unless the question gives the read-back result).
- Your 8 approvals (rows 5, 12, 13, 14, 18, 19, 20, 21) are saved (`batch10_approval_2026-12-03.md`). The batch-wide label decision is separate and pending.

**Checks Claude ran (actual results, 2026-12-03):**

| Check | Result |
|---|---|
| `candidates.py check` on the 22 revisions | 0 FAIL, 10 FLAG, all "same document as ... (same split group)" |
| Same checks on the combined 30 (your 8 approved originals + the 22 revisions) | 0 FAIL, 18 FLAG, all "same document" |
| Quotes against the pinned records | 22 revisions: 70 of 70 found (61 word for word, 9 after normalization). Combined 30: 96 of 96 (76 / 20) |
| Labels | follow the yes/no rules; each answer opens with the expected word. 3 proposed labels changed: rows 24, 27, 28 |
| Held-out questions (64) | no shared document or key; highest 5-gram 0.043, highest text ratio 0.35 |
| Closest other training question | 0.06 (cyber-nosniff-001 vs cyber-xxssheader-001-r2) |
| Dataset check, combined 30 alone, revised labels | 0 FAIL, 2 WARN, both small-sample balance notes: 18 of the 24 definite yes/no questions are "yes = safe"; secure is 7 of 30 (23%), under the 25% minimum. (The first draft alone had 0 WARN.) |
| Outside pages | opened by Claude's page reader on 2026-12-03 and listed per row below. Nothing was downloaded into the dataset; quotes come only from the pinned sources |
| Project tests | 199 pass |

**Projection (hypothetical, not a result):** if the 22 revisions are approved and all draft labels are later accepted (batch 9's 20 too), the dataset check over 200 examples gives 0 FAIL, 0 WARN. Compared with the first draft: secure 55 → 52 (26%), partial 27 → 28, not enough info 28 → 30, insecure 87 and explanation 3 unchanged; yes/no questions with a definite answer 158 → 156, of which "no" 87 → 86 (55%).

**Not run:** every scenario test in the answers is proposed only.

## 1. cyber-mfapush-001

**identity_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0160 Detection Strategy for Multi-Factor Authentication Request Generation (T1621)](https://attack.mitre.org/detectionstrategies/DET0160)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Yassin: Treat the unintended MFA approval as an incident immediately. Verify the final sign-in result and session issuance before claiming a successful takeover. Adopted review note: The employee confirms an unintended approval. That warrants immediate containment. Verify the final sign-in result, token or session issuance, and subsequent activity before saying a takeover succeeded. Reset a suspected exposed credential and review MFA registrations. Approving a prompt alone does not establish that the authenticator was compromised. To retain a definite “yes,” ask whether to treat this as a suspected takeover. [MITRE DET0160](https://attack.mitre.org/detectionstrategies/DET0160/) · [Sign-in log details](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-in-log-activity-details)
- What changed: The question now asks whether to treat this as a suspected takeover. The answer treats it as an incident at once, but calls the takeover successful only after the sign-in record shows the sign-in completed and a session or token was issued. The password is reset as likely exposed; instead of re-registering the MFA device, the registered methods are reviewed, since the approval alone does not show the authenticator was compromised. The test uses synthetic records.
- Proposed verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| Sign-in records show whether the sign-in succeeded or failed, its authentication details, and identifiers for the session and the issued token | [Microsoft Entra sign-in log activity details](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-in-log-activity-details) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

Our identity provider's sign-in records for one employee show 27 MFA push notifications in 12 minutes last night. Each was triggered by a sign-in attempt from an IP address in a country where we have no staff. The first 26 were denied or timed out, and the 27th was approved. The employee says they tapped Approve just to make the prompts stop. Is this an account takeover?

<details><summary>Answer before (first draft)</summary>

Yes, treat it as one. ATT&CK's detection strategy for MFA request generation looks for exactly this: an excessive number of push prompts for one user, from sign-ins at unusual locations that the user didn't start. Repeated denials followed by a single approval mean someone else most likely holds the employee's first factor and now has a session.

What to do now:
- Revoke the session the approved prompt created, and every other session for the account.
- Reset the employee's first factor and re-register their MFA device, since someone else knows the current one.
- Review what the new session did: mailbox rules, file downloads, new app grants or added MFA devices.
- Block or challenge further sign-ins from that source.

To catch the next one, alert when one user gets more prompts than a set threshold in a short window, as the strategy's tunable threshold suggests, and consider number matching or similar prompts that are harder to approve by reflex.

Test: from a test account, trigger repeated prompts from an unexpected location and confirm the alert fires before anyone approves.

</details>

### Question (revision 1)

Our identity provider's sign-in records for one employee show 27 MFA push notifications in 12 minutes last night. Each was triggered by a sign-in attempt from an IP address in a country where we have no staff. The first 26 were denied or timed out, and the 27th was approved. The employee says they tapped Approve just to make the prompts stop. Should we treat this as a suspected account takeover?

### Answer

Yes, treat it as an incident now, before you know whether the takeover succeeded. ATT&CK's detection strategy for MFA request generation looks for exactly this: an excessive number of push prompts for one user, from sign-ins at unusual locations that the user didn't start. A run of denials or timeouts followed by one approval suggests someone else has the employee's password and was pushing until a prompt got through.

Do now:
- Revoke the employee's sessions and reset their password, since it is probably exposed.
- Open the sign-in record for the approved attempt: did the sign-in complete, and was a session or token issued? Call it a successful takeover only if it was.
- If it was, review what that session did next: mailbox rules, file downloads, new app grants.
- Review the MFA methods registered on the account and remove any the employee doesn't recognize. The approval alone doesn't show the authenticator itself was compromised.
- Block or challenge further sign-ins from that source.

To catch the next one, alert when one user gets more prompts than a set threshold in a short window, as the strategy's tunable threshold suggests, and consider number matching.

Test: replay synthetic sign-in records with repeated prompts for a test account from an unexpected location, and confirm the alert fires before any approval.

### Claims to check against the source

1. **Claim:** Signal: excessive pushes from unusual locations the user did not start
   **Source says:** "Monitor for excessive or anomalous MFA push notifications or token requests, especially when login attempts originate from unusual IPs or geolocations and do not correspond to legitimate user-initiated sessions."

2. **Claim:** Tunable threshold of prompts per user
   **Source says:** "TimeWindow: Threshold of MFA prompts per user within a short time period"

3. **Claim:** Denied or timed-out approvals
   **Source says:** "Detect anomalous OAuth or SSO logins that repeatedly generate MFA challenges, particularly where MFA approvals are denied or timed out by the user."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The employee’s account of the unintended approval supports immediate containment. The revised question asks about suspected takeover, and the answer checks the outcome of the sign-in before calling it successful. [MITRE DET0160](https://attack.mitre.org/detectionstrategies/DET0160/) · [Microsoft Entra sign-in logs](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-in-log-activity-details)
```

---

## 2. cyber-credstuffing-001

**identity_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0460 Credential Stuffing Detection via Reused Breached Credentials Across Services](https://attack.mitre.org/detectionstrategies/DET0460)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **You marked `fix`** (box below); **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Your request (word for word from the box): Adopted review note: Keep the “no” on relying on per-account lockout. The pattern is consistent with credential stuffing or another distributed guessing pattern. The data gives neither the origin of the passwords nor a link from every success to the suspicious sources. Investigate the 12 successes individually and contain linked sessions promptly. [MITRE DET0460](https://attack.mitre.org/detectionstrategies/DET0460/)
- What changed: Kept the "no" on relying on the lockout. The pattern is now described as consistent with credential stuffing or another distributed guessing attack; the answer no longer says the passwords leaked from other services, and notes the records do not link every success to the suspicious range. The 12 successes are investigated one by one, with prompt containment for any linked or unexplained.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

- Outside pages: none needed; the change rests on the pinned source and the reasoning in "What changed".

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, a per-account lockout can't see this pattern. ATT&CK describes credential stuffing as one source trying credential pairs leaked from other services across many different identities in a short time. Each account here got one or two tries, so a 10-failure limit never trips, while the attack is obvious once you group by source.

Treat the 12 successful sign-ins as compromised accounts:
- Revoke their sessions, require a credential reset and tell the owners.
- Check what each session did after signing in.

Then close the gap:
- Count distinct usernames and failures per source IP and per address range in a time window, as the strategy's tunable thresholds describe; grouping by range matters because botnets spread across addresses.
- Check new and changed credentials against a breached-credential list, and offer or require MFA.
- Keep the per-account lockout, since it still stops guessing against a single account.

Test: replay a synthetic burst of failures across many test accounts from one test range and confirm the new alert fires while the lockout stays silent.

</details>

### Question

Over 30 minutes our sign-in endpoint recorded about 6,000 failed sign-ins spread over 5,800 different email addresses, from around 40 IP addresses in one hosting provider's range. Most addresses were tried once. Twelve sign-ins succeeded. Our only control is a lockout after 10 failures on the same account, and it never triggered. Can we rely on that lockout to protect us here?

### Answer

No, a per-account lockout can't see this pattern. ATT&CK's analytic describes one source trying known breached username and password pairs across many different identities. Each account here got one or two tries, so a 10-failure limit never trips, while the pattern is obvious once you group by source. Your records fit credential stuffing or another distributed guessing attack; they don't show where the passwords came from, or that every success came from that range.

Investigate the 12 successes one by one:
- Compare each one's source address, device and timing with the suspicious range and the owner's usual sign-ins.
- For any linked to the attack, or that you can't explain, revoke the sessions promptly, require a password reset, tell the owner and check what the session did.

Then close the gap:
- Count distinct usernames and failures per source IP and per address range in a time window, as the strategy's tunable thresholds describe; grouping by range matters because botnets spread across addresses.
- Check new and changed passwords against a breached-credential list, and offer or require MFA.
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
NOTES: Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Replace “each account here got one or two tries” with “most addresses were tried once, and no account triggered the configured lockout.” The aggregate counts allow some addresses to have received three or more attempts. Keep the checks on the 12 successes. A threshold limits repeated failures and cannot guarantee it stops all guessing. [MITRE DET0460](https://attack.mitre.org/detectionstrategies/DET0460/)
```

---

## 3. cyber-cookiereplay-001

**web_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0074 Detect Use of Stolen Web Session Cookies Across Platforms](https://attack.mitre.org/detectionstrategies/DET0074)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Keep “most likely” throughout. A change of client and geography strongly supports suspected replay. Separate the 300 export requests from the data actually returned by checking response, job and download records. Limit any exposure claim to verified successful disclosures. Use synthetic correlated records for the alert test. [MITRE DET0074](https://attack.mitre.org/detectionstrategies/DET0074/)
- What changed: "Most likely" is kept throughout (the session "was most likely copied"). The 300 export requests are now separated from the data actually returned (response, job and download records), and exposure is limited to verified disclosures. The alert test replays synthetic correlated records instead of copying a real cookie; the re-authentication check is a separate test.
- Proposed verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

- Outside pages: none needed; the change rests on the pinned source and the reasoning in "What changed".

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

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

</details>

### Question

Our web app's audit trail shows a customer signing in with MFA at 09:02 from Chrome on Windows in Lisbon, which created session `sess_41f…`. At 09:40 the same session ID made 300 requests to `/api/orders/export` with the user agent `python-requests`, from an IP address in another country. There is no sign-in or MFA event for that second client. Is someone using a stolen session cookie?

### Answer

Yes, that is the most likely explanation, so act now. ATT&CK's detection strategy for stolen web session cookies describes a session reused from a client type that differs from the user's baseline, such as a switch from Chrome to a scripted client, without a matching login or MFA event. Unless the customer scripts against your API with their own session, which you can ask them, a session that jumps from their browser to a script in another country was most likely copied.

Do now:
- Revoke that session on the server and sign the customer out everywhere.
- Work out what the 300 export requests actually returned, using response codes, export job records and download records. Treat data from successful exports as exposed, and limit any disclosure claim to what you verified.
- Look for how the cookie was taken: malware on the customer's device, an XSS bug, or the session ID appearing in URLs or logs.

Harden:
- Alert when a session's user agent or network changes sharply mid-session, with a tolerance for small user-agent differences, as the strategy suggests.
- Require re-authentication for bulk exports, and keep session cookies `HttpOnly` and `Secure`.

Test: replay synthetic, correlated records of one test session used from a browser and then from a scripted client on another network, and confirm the alert fires. Separately, confirm a bulk export asks for re-authentication.

### Claims to check against the source

1. **Claim:** Session reuse from a different client type
   **Source says:** "Session cookie reuse on unmanaged browsers, devices, or client types deviating from user baseline (e.g., switching from Chrome to curl)."

2. **Claim:** Tokens used without matching MFA or login
   **Source says:** "Anomalous access to cloud web applications using session tokens without corresponding MFA/credential validation, often from unusual locations or device fingerprints."

3. **Claim:** Tolerance for user-agent differences
   **Source says:** "BrowserFingerprintMatch: Tolerance for accepting small differences in user-agent headers"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The same session appearing from a different client and country supports suspected replay. The revision uses export and download records to scope disclosure and separates the detection test from the reauthentication test. [MITRE DET0074](https://attack.mitre.org/detectionstrategies/DET0074/)
```

---

## 4. cyber-forgedcookie-001

**web_security / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0171 Detection Strategy for Forged Web Cookies](https://attack.mitre.org/detectionstrategies/DET0171)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **You marked `fix`** (box below); **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Your request (word for word from the box): Adopted review note: A 30-day cookie can outlive 14 days of login history. A cookie’s own issue time is also forgeable if the signing key leaked. Express can retain old keys for verification, so retire the compromised key from every verifier and check rejection of cookies signed by it. Only sessions relying on retired keys are necessarily invalidated. [MITRE DET0171](https://attack.mitre.org/detectionstrategies/DET0171/) · [Express cookie-session](https://expressjs.com/en/resources/middleware/cookie-session/)
- What changed: Notes that an issue time inside the cookie is forgeable if the secret leaked; recommends a server-side login record tied to a session ID instead. Rotation now retires the old key from every verifier, because cookie-session keeps verifying with older keys, and says only cookies signed with that key are invalidated (no longer "every existing session"). The test checks every instance.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| cookie-session keeps the session data in the client-side cookie, signs new cookies with `keys[0]` and still verifies with the other keys | [Express cookie-session](https://expressjs.com/en/resources/middleware/cookie-session/) | opened by Claude's page reader, 2026-12-03; supports the claim |
| cookie-session does not itself put an issue time in the cookie; expiry comes from cookie options, and the page suggests storing your own expiry in the session and checking it on the server | [Express cookie-session](https://expressjs.com/en/resources/middleware/cookie-session/) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

I can't tell from this alone, but it deserves a quick check. ATT&CK's detection strategy for forged web cookies treats valid sessions without matching login activity as a sign of forging, because anyone who holds the signing secret can mint a session your server will accept. Here, though, a 30-day cookie and 14 days of login records leave a normal explanation: the admin may have signed in before your records begin.

What would settle it:
- When the session was issued. If the cookie carries an issue time, compare it with your retention window; if it doesn't, add one.
- Whether the signing secret could have leaked: who can read the environment, and whether it ever appeared in a repository, build output or error page.
- Where the session was used from, and whether the same cookie appears from several places at once, which the strategy also lists.

If the secret may have leaked, rotate it. Every existing session becomes invalid, which also ends any forged ones. Consider shorter admin sessions and keeping login events at least as long as a session can live.

Test: after rotating in staging, send a cookie signed with the old secret and confirm the server rejects it.

</details>

### Question

Our Express admin panel uses signed cookie sessions: the session data lives in the cookie, signed with a secret from our environment. This week the admin audit trail shows actions from an admin session that has no matching login event. We only keep login events for 14 days, and admin cookies stay valid for 30 days. Has someone forged an admin cookie?

### Answer

I can't tell from this alone, but it deserves a quick check. ATT&CK's detection strategy for forged web cookies treats valid sessions without matching login activity as a sign of forging, because anyone who holds the signing secret can mint a session your server will accept. Here, though, a 30-day cookie can outlive 14 days of login records, so the admin may simply have signed in before your records begin.

What would settle it:
- Whether the secret could have leaked: who can read the environment, and whether it ever appeared in a repository, build output or error page.
- Where the session was used from, and whether the same cookie appears from several places at once, which the strategy also lists.
- An issue time inside the cookie proves little if the secret leaked, since a forger can set it too. Record a random session ID with each login event, carry it in the cookie, and keep login events as long as a session can live.

If the secret may have leaked, rotate it and retire the old one everywhere. Express's cookie-session signs with the first entry in its `keys` list but accepts the others for verification, so remove the compromised key from every instance's list. Only cookies signed with that key stop working.

Test: after rotating in staging, send a cookie signed with the old key to every instance and confirm each rejects it.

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
NOTES: Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Replace the advice to log a raw session ID with “log a salted hash of the session ID or a separate, non-authenticating audit ID, and correlate it with a server-side issuance record.” A correlation match alone cannot validate admin privileges asserted inside a cookie if its signing key leaked. Keep the 14/30-day comparison and the all-instance key-retirement test. [MITRE DET0171](https://attack.mitre.org/detectionstrategies/DET0171/) · [Express cookie-session](https://expressjs.com/en/resources/middleware/cookie-session/) · [OWASP session logging](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
```

---

## 6. cyber-webmodule-001

**web_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0547 Detection Strategy for T1505 - Server Software Component](https://attack.mitre.org/detectionstrategies/DET0547)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **You marked `fix`** (box below); **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Your request (word for word from the box): Adopted review note: Keep incident containment. Nginx can legitimately connect to upstream services. The unfamiliar module, worker shell and unexpected destination together justify the verdict. A privileged file write does not identify the person behind it or date initial access. For the proposed test, include separate shell and connection records if both alerts are expected. [MITRE DET0547](https://attack.mitre.org/detectionstrategies/DET0547/) · [Nginx proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
- What changed: Containment kept. The answer now says nginx can legitimately connect to upstream servers, and that the unpackaged module, the worker shell and the unexpected destination together justify the verdict. Removed the inference that the attacker "likely had root before Saturday": a root-level file write does not identify who did it or date initial access. The test now uses two separate synthetic records, one per alert.
- Proposed verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| nginx's proxy module passes requests to another (upstream) server, so outbound connections from nginx can be legitimate | [nginx proxy module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, handle it as a compromised server. This matches ATT&CK's Linux analytic for malicious server software components: a rogue module loaded into a web server, followed by the server process starting a shell and connecting to an unknown external address. An nginx worker has no reason to run `/bin/sh` or open outbound connections of its own, and the module was written by root, so the attacker likely had root on the host before Saturday's restart.

Do now:
- Isolate the server from the network, capture memory and the module file, then preserve the disks and logs.
- Block the external address and search your other flow records for it.
- Find the initial access: root sessions, `sudo` use and changes before Saturday.
- Rotate every secret the server held, such as TLS keys, database credentials and API keys.
- Rebuild from a known-good image instead of just removing the module.

Keep watching: alert when nginx, apache2 or php-fpm start a shell or connect to new external addresses, and compare loaded modules with your package list after every restart.

Test: in staging, have a test module run a harmless command and confirm both alerts fire.

</details>

### Question

After a weekend, our nginx error log shows a module `ngx_http_stats_ext.so` loaded at a restart on Saturday. It isn't part of any package we installed, and its file under `/usr/lib/nginx/modules/` was created on Saturday by root. Since then, auditd shows nginx worker processes starting `/bin/sh`, and flow records show nginx connecting to an unknown external IP address on port 4444. Is the web server compromised?

### Answer

Yes, handle it as a compromised server. This matches ATT&CK's Linux analytic for malicious server software components: a rogue module loaded into a web server, followed by the server process starting a shell and connecting to an unknown external address. One sign alone could have an explanation, since nginx workers do connect to upstream servers when they proxy. Together, an unpackaged module, a worker starting `/bin/sh` and a connection to an address that isn't one of your upstreams justify containment. Writing the module took root-level access, but that doesn't tell you who did it or when access began.

Do now:
- Isolate the server from the network, capture memory and the module file, then preserve the disks and logs.
- Block the external address and search your other flow records for it.
- Find the initial access from evidence: root sessions, `sudo` use and changes before and around Saturday.
- Rotate every secret the server held, such as TLS keys, database credentials and API keys.
- Rebuild from a known-good image instead of just removing the module.

Keep watching: alert when nginx, apache2 or php-fpm start a shell or connect to external addresses outside their upstream list, and compare loaded modules with your package list after every restart.

Test: replay two synthetic records, one of an nginx worker starting a shell and one of a worker connecting to a test address outside the upstream list, and confirm each alert fires.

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
NOTES: Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: The scenario says the external peer is unfamiliar. The answer calls it a confirmed non-upstream. Say to compare it with the configured upstreams and observed traffic before making that claim. Describe the file creation as recorded under root, without inferring that only root could write the directory. The combined module, shell and connection evidence already warrants containment. [MITRE DET0547](https://attack.mitre.org/detectionstrategies/DET0547/) · [Nginx upstreams](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
```

---

## 7. cyber-privesc-001

**vulnerability_analysis / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0514 Detection Strategy for Exploitation for Privilege Escalation](https://attack.mitre.org/detectionstrategies/DET0514)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **You marked `fix`** (box below); **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Your request (word for word from the box): Adopted review note: Keep the inconclusive verdict. Check process ancestry, credentials, module activity and collection coverage before tuning. Scope suppression to a verified agent identity and expected behavior. A familiar path or the absence of a root transition in incomplete logs is insufficient grounds to silence future alerts. [MITRE DET0514](https://attack.mitre.org/detectionstrategies/DET0514/)
- What changed: Inconclusive verdict kept. Before tuning, the answer now checks process ancestry, credentials, module activity and collection coverage. Suppression is scoped to a verified agent identity and its expected behavior, not to a familiar path; it says a missing root transition in incomplete records proves nothing.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

- Outside pages: none needed; the change rests on the pinned source and the reasoning in "What changed".

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Not enough to say yet. ATT&CK's detection strategy for exploitation for privilege escalation on Linux looks for unusual access to `/proc/kallsyms` or `/dev/kmem` chained with something more: a vulnerable setuid binary, a kernel module load, or a jump in privilege. On its own, a read of `/proc/kallsyms` by a profiling agent can be routine, since profilers use it to turn kernel addresses into function names. What would make it exploitation is what follows.

Check:
- Whether that `prof-agent` binary is the packaged one: compare its path and hash with your package or image.
- Whether any process from that user, or its children, gained effective UID 0, and whether a kernel module was loaded around the same time.
- Whether the read is new on this host or happens on every server running the agent.

If the binary matches and nothing gained root, tune the rule for the agent's known path, as the strategy's tunable setuid list and time window allow for. If the binary differs or a privilege change followed, isolate the host and investigate.

Test: compare the alert across several hosts running the same agent version to see whether it fires routinely.

</details>

### Question

Our Linux EDR raised "possible kernel exploit": a process named `prof-agent`, our eBPF profiling agent, read `/proc/kallsyms` while running as the `monitor` user. There's no other alert on that host. Is someone exploiting the kernel to get root?

### Answer

Not enough to say yet. ATT&CK's detection strategy for exploitation for privilege escalation on Linux looks for unusual access to `/proc/kallsyms` or `/dev/kmem` chained with something more: a vulnerable setuid binary, a kernel module load, or a jump in privilege. On its own, a read of `/proc/kallsyms` by a profiling agent can be routine, since profilers use it to turn kernel addresses into function names. What would make it exploitation is what surrounds it.

Check, before any tuning:
- Process ancestry: was `prof-agent` started by its service unit, and is the binary the packaged one (path, hash or signature)?
- Credentials: its user, effective UID and capabilities, and whether it or any child gained effective UID 0.
- Module activity: any kernel module loaded around the same time.
- Coverage: whether your EDR collected from that host without gaps. No root transition in incomplete records proves nothing.

If everything matches, scope any exception to that verified identity (binary hash or signature, service unit and user) doing that read, not to its path alone, using the strategy's tunable settings. If anything differs, isolate the host and investigate.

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
NOTES: Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Replace “if anything differs, isolate the host” with a response tied to the finding. Check a changed hash against the signed deployment and investigate collection gaps. Escalate or isolate promptly for credible signs of compromise, such as unauthorized privileged execution or a verified agent integrity failure. Keep the narrow exception for the verified process and expected read. [MITRE DET0514](https://attack.mitre.org/detectionstrategies/DET0514/)
```

---

## 8. cyber-npmpostinstall-001

**secure_coding / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0009 Supply-chain tamper in dependencies/dev-tools (manager→write/install→first-run→egress)](https://attack.mitre.org/detectionstrategies/DET0009)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Treat the CI job as a suspected compromise and rotate exposed credentials. Check what left the runner before declaring theft. An alert alone cannot fail an install. Test alerting separately from enforcement. Put deployment credentials in an isolated deployment job with reviewed inputs so install-time code cannot reach them. [MITRE DET0009](https://attack.mitre.org/detectionstrategies/DET0009/) · [npm CI settings](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
- What changed: Treated as a suspected compromise; credentials are rotated now, and the answer checks what left the runner (egress records) before calling it theft, instead of "assume they were sent". The deploy token moves to an isolated deploy job with reviewed inputs. The test now separates alerting from blocking, since an alert cannot fail an install.
- Proposed verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| `ignore-scripts` makes npm skip scripts specified in package.json files | [npm ci (npm v11)](https://docs.npmjs.com/cli/v11/commands/npm-ci/) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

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

</details>

### Question

Yesterday a dependency update added a new transitive package to our Node project. In today's CI run, right after `npm ci`, the build output shows that package's `postinstall` script running `curl` to a domain we have never seen, and a new executable appeared in `node_modules/.bin`. The CI job has our deploy token in its environment. Is this a supply-chain compromise?

### Answer

Yes, treat it as a suspected compromise until proven otherwise. ATT&CK's Linux analytic for compromised dependencies describes this chain: a package manager installs code, a lifecycle hook such as `postinstall` immediately runs a shell or `curl`, and the build host then reaches an unfamiliar domain. A new package doing all three on its first install is what the strategy is built to catch.

Do now:
- Stop the pipeline and rotate the deploy token and any other secret the job could read, since the script ran where it could read them.
- Check what actually left the runner, using egress or proxy records, before concluding they were stolen.
- Identify the package and version from the lockfile and the commit that brought it in, and roll that update back.
- Review deployments made after that run, and look for the domain in other builds and on developer machines.

Reduce the risk:
- Run installs with `npm ci --ignore-scripts` where your build allows it, and allow scripts only for packages you have reviewed.
- Keep the deploy token out of the install job: use a separate deploy job with reviewed inputs that runs no dependency install scripts.

Test alerting and blocking separately. Replay synthetic records of a `postinstall` script calling `curl` and confirm the alert fires. An alert alone can't stop an install, so also install a local test package whose `postinstall` requests an internal test URL with scripts blocked, and confirm it doesn't run.

### Claims to check against the source

1. **Claim:** Install, lifecycle hook, then egress
   **Source says:** "These write executable or script files into PATH or project dirs and immediately execute embedded lifecycle hooks (preinstall/postinstall, setup.py, npm scripts) that spawn shells or curl/wget, followed by egress to unfamiliar registries or domains."

2. **Claim:** First-time egress after install
   **Source says:** "First-time egress to new registries/CDNs post-install/build"

3. **Claim:** Watched paths include node_modules/.bin
   **Source says:** "PathScope: Monitor /usr/local/bin, /usr/bin, /opt/*/bin, ~/.local/bin, node_modules/.bin, .venv/bin, .cargo/bin, .gradle, .m2."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The draft treats the accessible deployment credential as exposed, calls for checking egress before claiming theft, and isolates installation from deployment. Its tests now distinguish triggering an alert from actually preventing the script from running. [MITRE DET0009](https://attack.mitre.org/detectionstrategies/DET0009/) · [npm CI](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
```

---

## 9. cyber-sshkeyread-001

**cryptography / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0549 Detect Suspicious Access to Private Key Files and Export Attempts Across Platforms](https://attack.mitre.org/detectionstrategies/DET0549)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Opening a key and connecting to the backup server does not prove those bytes were copied. Inspect the backup manifest, destination, access controls and key protection. If a recoverable copy exists, assess who can use it and rotate as warranted. Scope any exclusion to the key and the organization’s recovery requirements. [MITRE DET0549](https://attack.mitre.org/detectionstrategies/DET0549/)
- What changed: Removed "a private key leaving the host every night": opening the key and connecting does not prove the bytes were copied. The answer checks the backup manifest, destination, access to backups and key protection, rotates only if a recoverable copy is reachable by more people than accepted, and scopes the exclusion to the key and the recovery plan. The test checks the manifest.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

- Outside pages: none needed; the change rests on the pinned source and the reasoning in "What changed".

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

I can't call it theft from this, but a private key leaving the host every night needs an answer either way. ATT&CK's detection strategy for private keys on Linux watches access to `~/.ssh` and other key directories followed by unusual shell activity or network connections. Here the reader is your backup account and the destination is your own backup server, which fits an upgraded agent that now includes home directories. A tampered agent would look much the same.

To decide:
- Compare the agent's include list and defaults before and after the upgrade.
- Confirm the connection goes only to the backup server, with the same port and volume as before.
- Verify the upgraded agent's package signature or hash against the vendor's release.

Either way, deal with the exposure. If the key is now in backups, anyone with backup access can use it. Exclude `.ssh` directories from the job, remove the key from stored backups where you can, and rotate the deploy key if backups are widely readable.

Test: after the change, run the backup and confirm auditd no longer shows the key being opened.

</details>

### Question

Since we upgraded our backup agent last week, auditd on our app server shows the `backup` service account opening `/home/deploy/.ssh/id_ed25519` every night at 01:00, followed by a connection to our backup server. Nobody changed the backup job's file list on purpose. Is someone stealing our deploy key?

### Answer

I can't call it theft from this, and the records don't yet show the key was copied either. ATT&CK's detection strategy for private keys on Linux watches access to `~/.ssh` and other key directories followed by unusual shell activity or network connections. Here the reader is your backup account and the destination is your own backup server, which fits an upgraded agent that now includes home directories; a tampered agent could look similar. Opening the file and then connecting doesn't prove the key's bytes went over that connection.

To decide:
- Check the backup manifest or catalog: is `id_ed25519` in last night's backup set?
- Compare the agent's include list and defaults before and after the upgrade, and verify its package signature or hash against the vendor's release.
- Confirm the connection goes only to the backup server, with the same port and volume as before.

If a recoverable copy exists, check who can restore or read those backups, whether the key has a passphrase and how the backups are protected, then rotate the key if that access is wider than you accept. Exclude the key in line with your recovery plan: a deploy key can usually be reissued rather than restored.

Test: after the change, run the backup and confirm the manifest no longer lists the key.

### Claims to check against the source

1. **Claim:** Key directory access followed by connections
   **Source says:** "User or script-based access to ~/.ssh or other directories containing private keys followed by unusual shell activity or network connections."

2. **Claim:** Key file paths watched
   **Source says:** "FilePathRegex: Directory/file path regex for ~/.ssh, *.pem, *.key, *.p12"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: A file open and a subsequent connection do not establish a key transfer. The revision checks the backup manifest, recoverability, destination and access before deciding how to handle the key. [MITRE DET0549](https://attack.mitre.org/detectionstrategies/DET0549/)
```

---

## 10. cyber-sshrootoff-001

**identity_security / beginner / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0465 Detection of Default Account Abuse Across Platforms](https://attack.mitre.org/detectionstrategies/DET0465)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Distinguish attempted and successful root logins. A denied attempt can be normal internet traffic under this policy. A success warrants investigation. State which outcome the alert covers and match the test to it. Check connection-specific effective settings with sshd’s test mode and connection parameters. Check keyboard-interactive authentication if the intent is key-only access. [MITRE DET0465](https://attack.mitre.org/detectionstrategies/DET0465/) · [OpenSSH daemon](https://man.openbsd.org/sshd) · [OpenSSH settings](https://man.openbsd.org/sshd_config)
- What changed: Attempted and successful root logins are now separate: refused attempts are counted as routine noise, a success is investigated, and the test matches each case. Effective settings are checked per connection with `sshd -T -C`. Adds `KbdInteractiveAuthentication no` (or `AuthenticationMethods publickey`) for key-only access. Verdict unchanged.
- Proposed verdict label (Claude draft, pending you): secure · yes = safe · yes (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| `sshd -T` prints the effective configuration; with `-C` (user, host, addr and other keywords) it applies the matching `Match` blocks first | [OpenBSD sshd(8)](https://man.openbsd.org/sshd) | opened by Claude's page reader, 2026-12-03; supports the claim |
| `KbdInteractiveAuthentication` defaults to yes; `AuthenticationMethods` can require a single method list | [OpenBSD sshd_config(5)](https://man.openbsd.org/sshd_config) | opened by Claude's page reader, 2026-12-03; supports the claim |
| Keyboard-interactive sign-in can prompt for a password (through PAM) | general OpenSSH and PAM behavior | not backed by a quote; Claude's general knowledge, please check |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, this covers what ATT&CK's detection strategy for default accounts focuses on. Its Linux analytic watches for SSH logins from default accounts such as `root`, especially by password rather than key, and it says environments using key-based SSH shouldn't allow password logins for root or other default accounts. You've turned off both root login and password authentication, and named accounts with `sudo` show who did what.

Keep it that way:
- Check the settings sshd actually uses with `sshd -T`, since a `Match` block or an included file can override the main file.
- Look for other default accounts that came with installed software and still have a shell or an authorized key.
- Keep the root-login alert. With root login off, any hit means the configuration changed.

Test: from a test machine, try `ssh root@` your server, then try a password sign-in as an admin user. Both should be refused, and the root attempt should raise your alert.

</details>

### Question

Our VPS's `sshd_config` now has `PermitRootLogin no`, `PasswordAuthentication no` and `PubkeyAuthentication yes`. Each admin signs in with their own account and SSH key, then uses `sudo`. We also alert on any SSH login as `root`. Is this a reasonable setup for default accounts like root?

### Answer

Yes, this is a reasonable setup for default accounts like root. ATT&CK's Linux analytic for default accounts watches SSH logins from accounts such as `root`, especially by password rather than key, and says environments using key-based SSH shouldn't allow password logins for root or other default accounts. You've turned off root login and password authentication, and named accounts with `sudo` show who did what.

Make the alert precise:
- Separate attempts from successes. With root login off, refused root attempts are routine internet noise; count them rather than paging. A successful root login means the setting changed or was bypassed, so investigate it at once.

Keep it that way:
- Check the settings sshd applies to a given connection with `sshd -T -C user=root,host=HOST,addr=ADDR`, since `Match` blocks apply per connection.
- If you mean key-only access, also set `KbdInteractiveAuthentication no`, or `AuthenticationMethods publickey`, because keyboard-interactive sign-in can still prompt for a password.
- Look for other default accounts that came with installed software and still have a shell or an authorized key.

Test: try `ssh root@` your server from a test machine and confirm it's refused and counted, not paged. Then replay a synthetic record of a successful root login and confirm the alert fires.

### Claims to check against the source

1. **Claim:** Watch root SSH logins, especially by password
   **Source says:** "Monitoring for SSH logins from default accounts such as 'root', especially when login is via password and not key-based authentication."

2. **Claim:** No password logins for default accounts
   **Source says:** "SSHMethod: Environments using passwordless SSH should not have password logins enabled for root or other default accounts."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The test now expects different outcomes for a denied root attempt and a successful root login. The connection-specific configuration check and keyboard-interactive caveat support the key-only recommendation. [MITRE DET0465](https://attack.mitre.org/detectionstrategies/DET0465/) · [OpenSSH settings](https://man.openbsd.org/sshd_config) · [OpenSSH daemon](https://man.openbsd.org/sshd)
```

---

## 11. cyber-weakcipher-001

**network_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0339 Detection Strategy for Weaken Encryption on Network Devices](https://attack.mitre.org/detectionstrategies/DET0339)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Keep the incident verdict and restore approved encryption. Treat recorded tunnel traffic as potentially exposed. A DES downgrade alone cannot establish capture, successful decryption, or disclosure of content that also traveled over an independently encrypted connection. Scope credential rotation to what could have been exposed. [MITRE DET0339](https://attack.mitre.org/detectionstrategies/DET0339/) · [IETF IPsec algorithms](https://www.rfc-editor.org/rfc/rfc8221)
- What changed: Incident verdict and restoring approved encryption kept. Recorded tunnel traffic is "potentially exposed"; the downgrade alone does not show capture or decryption, and traffic with its own encryption kept it. Credential rotation is scoped to what crossed without its own encryption. Dropped the unsourced "broken with modest resources" claim; DES status now rests on RFC 8221.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| DES is not acceptable for IPsec ESP: RFC 8221 lists ENCR_DES as MUST NOT | [RFC 8221 (IPsec algorithm requirements)](https://www.rfc-editor.org/rfc/rfc8221) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, an unticketed change that weakens the VPN's encryption is a security incident until someone explains it. ATT&CK's detection strategy for weakened encryption on network devices lists this signal: changes to cipher settings or key lengths, correlated with traffic that moves from strong encryption such as AES-256 to weaker protection. DES uses a 56-bit key that can be broken with modest resources, so treat traffic on that tunnel since 03:12 as readable by anyone who captured it.

Do now:
- Restore the previous IPsec settings from your saved configuration and confirm the tunnel renegotiates with them.
- Disable or reset the `netadmin` account and review every session it had, including other configuration and firmware changes.
- Work out what crossed the tunnel during the window and rotate secrets that travelled over it.

Going forward:
- Keep an approved list of algorithms and key lengths, as the strategy's tunable allowlist suggests, and alert on any change outside it.
- Back up device configurations and compare them after every change.

Test: in a lab, set a test tunnel to a cipher outside the list and confirm the alert fires.

</details>

### Question

Our network device change history shows that at 03:12 last night the site-to-site VPN's IPsec settings on our edge router were changed from AES-256 to DES, using the `netadmin` account. There's no change ticket, the on-call engineer didn't make the change, and tunnel traffic since then uses the weaker cipher. Can we treat this as a routine configuration change?

### Answer

No, an unticketed change that weakens the VPN's encryption is a security incident until someone explains it. ATT&CK's detection strategy for weakened encryption on network devices lists this signal: changes to cipher settings or key lengths, correlated with traffic that moves from strong encryption such as AES-256 to weaker protection. DES is no longer acceptable for IPsec, so treat tunnel traffic since 03:12 as potentially exposed to anyone who recorded it. The downgrade alone doesn't show that anyone captured or decrypted it, and traffic with its own encryption, such as HTTPS or SSH inside the tunnel, kept that protection.

Do now:
- Restore the approved IPsec settings from your saved configuration and confirm the tunnel renegotiates with them.
- Disable or reset the `netadmin` account and review every session it had, including other configuration and firmware changes.
- Work out what crossed the tunnel during the window, and rotate credentials that crossed it without their own encryption.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The unapproved DES downgrade warrants investigation. The answer distinguishes potential exposure from observed decryption and correctly accounts for independently encrypted traffic inside the tunnel. [MITRE DET0339](https://attack.mitre.org/detectionstrategies/DET0339/) · [IETF IPsec algorithms](https://www.rfc-editor.org/rfc/rfc8221)
```

---

## 15. cyber-idletimeout-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Session Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Session_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-session-001, cyber-sessionlogout-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Keep the secure verdict for the Redis design. Replace the general claim that clients can change any time inside a token. Client-controlled, unverified timestamps are unsafe. A server can verify a signed expiry and enforce it. Here Redis supplies trusted timestamps and the server enforces both timeouts. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [IETF signed tokens](https://www.rfc-editor.org/rfc/rfc7515)
- What changed: Secure verdict kept. Replaced the general claim that anything in a token can be changed: the risk is client-controlled timestamps the server does not verify, while a server can enforce a signed expiry it verifies. States that here Redis supplies trusted timestamps and the server enforces both timeouts.
- Proposed verdict label (Claude draft, pending you): secure · yes = safe · yes (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| A signature lets the server detect changes to signed data such as an expiry (JWS integrity protection) | [RFC 7515 (JSON Web Signature)](https://www.rfc-editor.org/rfc/rfc7515) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, this is the design the Session Management Cheat Sheet recommends. It says timeouts must be enforced on the server, because anything the client tracks, such as a login time in a token, can be changed to stretch the session. Your middleware checks both an idle and an absolute timeout against timestamps the server controls, and it deletes expired sessions rather than only ignoring them. The browser countdown is the optional extra the cheat sheet describes: it helps users avoid losing work but enforces nothing.

Keep it right:
- Choose the limits by how sensitive the app is; the cheat sheet gives typical idle-timeout ranges by risk level.
- Make logout delete the Redis session too, not just clear the cookie.
- Make sure every route passes through the middleware, including API and file-download routes.

Test: sign in, wait past the idle limit without any requests, then call an API route with the old cookie and confirm the server rejects it. Repeat with a request every few minutes until you pass the absolute limit.

</details>

### Question

Our web app keeps sessions in Redis. On every request, middleware rejects and deletes a session if it has been idle for more than 15 minutes or is more than 8 hours old, using timestamps stored in Redis. The browser also runs a countdown that warns users 2 minutes before the idle limit. Is this the right way to enforce session timeouts?

### Answer

Yes, this is the design the Session Management Cheat Sheet recommends. It says timeouts must be enforced on the server: if the client is used to track time references, an attacker could change them to extend the session. That risk is about timestamps the client controls and the server doesn't verify; a server can enforce a signed expiry it verifies. Here Redis supplies the timestamps, and your middleware enforces both the idle and the absolute timeout and deletes expired sessions rather than only ignoring them. The browser countdown is the optional extra the cheat sheet describes: it helps users avoid losing work but enforces nothing.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Redis supplies the timestamps used by the server to enforce both deadlines. The answer accurately distinguishes unverified client timestamps from signed expiry values that the server validates. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [IETF signed tokens](https://www.rfc-editor.org/rfc/rfc7515)
```

---

## 16. cyber-twigraw-001

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-symfonyremove-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Keep the stored-XSS verdict. Change the claim that malicious content “would run in every reader’s browser” to “could run in a reader’s browser.” For rich comments, specify rendering Markdown first and sanitizing the resulting HTML before marking it safe. The literal-text test applies to the plain-text rendering option. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Symfony_Cheat_Sheet.html) · [Twig nl2br](https://twig.symfony.com/doc/3.x/filters/nl2br.html)
- What changed: Stored-XSS verdict kept. "Would run in every reader's browser" is now "could run in a reader's browser". The fix is split into a plain-text option and a rich option that renders Markdown first, then sanitizes the resulting HTML before marking it safe. The literal-text test now applies to the plain-text option; the rich option has its own check.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| Twig's `nl2br` filter pre-escapes its input before adding line breaks | [Twig nl2br filter](https://twig.symfony.com/doc/3.x/filters/nl2br.html) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, this turns off Twig's protection for text anyone can write. The Symfony Cheat Sheet explains that Twig automatically escapes variables printed with `{{ }}` to prevent XSS, and that the `raw` filter disables that escaping for trusted HTML. Visitor comments aren't trusted, so a comment containing a `<script>` element or an event-handler attribute would run in every reader's browser, an admin's included.

Fix:
- Remove `|raw` and let Twig escape the comment.
- To keep line breaks, use Twig's `nl2br` filter, which escapes the text before adding `<br>` tags.
- For links or formatting, store a limited markup format such as Markdown, convert it to HTML through a maintained HTML sanitizer that allows only the tags and URL schemes you want, and mark only that sanitized output as safe.

Then check what's already stored: existing comments were shown unescaped, so look for comments that contain HTML tags.

Test: post a comment containing `<b>test</b>` and confirm it appears as literal text, not in bold.

</details>

### Question

In our Symfony blog, comments can contain line breaks and links, so the template shows them with `{{ comment.body|raw }}`. Comments come from any visitor and are stored exactly as typed. Is that safe?

### Answer

No, this turns off Twig's protection for text anyone can write. The Symfony Cheat Sheet explains that Twig automatically escapes variables printed with `{{ }}` to prevent XSS, and that the `raw` filter disables that escaping for trusted HTML. Visitor comments aren't trusted, so a comment containing a `<script>` element or an event-handler attribute could run in a reader's browser, an admin's included.

Fix it with one of two options:
- Plain text: remove `|raw` and show line breaks with `{{ comment.body|nl2br }}`; Twig's `nl2br` escapes the text before adding `<br>` tags.
- Rich comments: store a limited markup format such as Markdown, render it to HTML first, then pass that HTML through a maintained sanitizer that allows only the tags and URL schemes you want, and mark only the sanitized output as safe.

Then check what's already stored: existing comments were shown unescaped, so look for comments that contain HTML tags.

Test: with the plain-text option, post a comment containing `<b>test</b>` and confirm it appears as literal text, not in bold. With the rich option, confirm a `<script>` element and an `onclick` attribute are removed while an allowed link remains.

### Claims to check against the source

1. **Claim:** Twig escapes output by default
   **Source says:** "Symfony comes by default with twig templates that automatically protect applications from XSS attacks by using output escaping to transform variables containing special characters by wrapping the variable with {{ }} statement."

2. **Claim:** raw disables escaping, for trusted HTML
   **Source says:** "If you are rendering a variable that is trusted and contains HTML contents, you can use Twig raw filter to disable output escaping."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The plain-text route uses Twig escaping. The rich-text route sanitizes the rendered HTML and restricts allowed URL schemes. Each rendering option now has its own expected test result. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Symfony_Cheat_Sheet.html) · [Twig nl2br](https://twig.symfony.com/doc/3.x/filters/nl2br.html)
```

---

## 17. cyber-tokenlog-001

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Logging Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Logging_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-logging-001, cyber-logging-001-r2 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Yassin: A secure verdict needs an explicit guarantee about the logged URL. Specify that the logger records a normalized route template and excludes query strings and token-bearing path segments, or keep the verdict inconclusive. Adopted review note: The question leaves the contents of the logged path unspecified. Headers and bodies are excluded, but a URL can carry a token in its query or path. To keep “secure,” specify a normalized route template, no query string, and no token-bearing path segments. Otherwise use an inconclusive verdict until the logger output is checked with disposable markers. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [IETF bearer tokens in URLs](https://www.rfc-editor.org/rfc/rfc6750#section-2.3)
- What changed: The question now guarantees the logged URL: a normalized route template, no query string, and no token-bearing path segments, so the secure verdict holds. The answer explains that the template is what keeps the URL safe, and the test uses disposable markers and checks that only the template is stored.
- Proposed verdict label (Claude draft, pending you): secure · yes = problem · no (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| A URL carrying an access token is likely to be logged, so bearer tokens should not go in URLs | [RFC 6750 section 2.3 (bearer tokens in URLs)](https://www.rfc-editor.org/rfc/rfc6750#section-2.3) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

Our API's request middleware writes one line per request with the request ID, user ID, method, path, status code and a SHA-256 hash of the session ID. It drops the `Authorization` and `Cookie` headers before writing and never records request bodies. Could these records leak usable session or access tokens?

<details><summary>Answer before (first draft)</summary>

No, as described they don't hold usable tokens. The Logging Cheat Sheet lists session identification values and access tokens among the data that shouldn't be recorded directly, and suggests a hashed value when you need to follow one session through your records. Dropping the `Authorization` and `Cookie` headers removes the bearer token and the session cookie, and a hash of a long random session ID lets you correlate events without anyone being able to replay the session.

Keep it that way:
- Check the other places tokens can appear: query strings such as `?token=` inside the recorded path, error reports, proxy and load-balancer records, and verbose debugging turned on during incidents.
- Keep session IDs long and random; a hash of a short or guessable value could be matched.
- Restrict who can read the records anyway, since user IDs and paths are still personal data.

Test: send requests carrying a test bearer token, a test session cookie and a `?token=` query parameter, then search the stored records for those exact values. None should be found.

</details>

### Question (revision 1)

Our API's request middleware writes one line per request with the request ID, user ID, method, route template (such as `/orders/{id}`; never the raw URL, so no query string), status code and a SHA-256 hash of the session ID. None of our routes carries a token in a path segment. It drops the `Authorization` and `Cookie` headers before writing and never records request bodies. Could these records leak usable session or access tokens?

### Answer

No, as described they don't hold usable tokens. The Logging Cheat Sheet lists session identification values and access tokens among the data that shouldn't be recorded directly, and suggests a hashed value when you need to follow one session through your records. Dropping the `Authorization` and `Cookie` headers removes the bearer token and the session cookie, and a hash of a long random session ID lets you correlate events without anyone being able to replay the session.

The route template is what keeps the URL safe. If the logger ever recorded the raw URL, a token sent in a query string or path segment would be stored, which is why the bearer-token standard discourages tokens in URLs.

Keep it that way:
- Check the other places tokens can appear: error reports, proxy and load-balancer records, and verbose debugging turned on during incidents.
- Keep session IDs long and random; a hash of a short or guessable value could be matched.
- Restrict who can read the records anyway, since user IDs and paths are still personal data.

Test: send requests carrying disposable marker values as a bearer token, a session cookie and a `?token=` query parameter, then search the stored records for the markers. None should be found, and the path field should show only the template.

### Claims to check against the source

1. **Claim:** Remove, mask or hash certain data
   **Source says:** "The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted:"

2. **Claim:** Session IDs: consider a hashed value
   **Source says:** "Session identification values (consider replacing with a hashed value if needed to track session specific events)"

3. **Claim:** Access tokens are on the list
   **Source says:** "Access tokens"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The question now specifies route templates and excludes raw URLs and token-bearing path segments. The disposable-marker test checks the actual log output. The verdict is scoped to this middleware. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [IETF bearer tokens](https://www.rfc-editor.org/rfc/rfc6750#section-2.3)
```

---

## 22. cyber-storagefolder-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-publicbucket-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **You marked `fix`** (box below); **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. Revision 3 (your exact replacements) **approved by you**; saved.
- Your request (word for word from the box): Adopted review note: The shared-folder diagnosis is correct. In the listing test, assert that user B cannot see A’s object and cannot download it. A successful list returning zero visible objects can pass. The proposed read policy uses owner_id, so verify ownership for migrated objects and their intended paths. Moving a file alone does not establish a matching owner. [Supabase guide](https://supabase.com/docs/guides/storage/security/access-control) · [Supabase object ownership](https://supabase.com/docs/guides/storage/security/ownership) · [Storage list API](https://supabase.com/docs/reference/javascript/storage-from-list)
- What changed: Shared-folder diagnosis kept. The listing test now asserts that B cannot see A's object and cannot download it, because a successful empty listing would pass. For the owner-based read policy, migrated files must have an `owner_id` that matches their folder's user; moving a file alone does not set a matching owner.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| The owner of a moved or copied object is the user who moved it; objects created with the service key have no owner set | [Supabase Storage ownership](https://supabase.com/docs/guides/storage/security/ownership) | opened by Claude's page reader, 2026-12-03; supports the claim |
| A listing can succeed while returning nothing you may see (the list page gives no RLS details; this rests on PostgreSQL silently skipping rows a policy filters out) | [Supabase Storage list API](https://supabase.com/docs/reference/javascript/storage-from-list) | opened by Claude's page reader, 2026-12-03; the page does not state this point |
| Rows filtered out by a policy are silently suppressed, with no error | [PostgreSQL CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, both policies treat `private` as one shared folder. The first folder name must equal the constant `'private'`, so any signed-in user can upload there and, through the `select` policy, read and list every file in it, other users' documents included. Supabase's storage access-control guide uses this policy to let authenticated users upload into a folder called `private`; it doesn't make files private per user.

Fix both policies, keeping the bucket check:
- For uploads, use the guide's per-user example: the first folder must equal the user's ID, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`, and your app uploads to `<user id>/file.pdf`.
- For reads, compare the file's owner with the signed-in user, as the guide's "Individual user Access" example does: `(select auth.jwt()->>'sub') = owner_id`.
- Before switching, move existing files into per-user folders or confirm their `owner_id` is set, and check whether anyone has already read files that weren't theirs.

Test: with two test users, upload a file as user A, then try to download and list it as user B. Both should fail, while user A still can.

</details>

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
- Check existing files before switching. A moved or copied file belongs to whoever moved it, and files created with the service key have no owner, so moving alone doesn't give the right owner. Confirm each file's `owner_id` matches the user its folder names.
- Check whether anyone already read files that weren't theirs.

Test: with two test users, upload a file as user A. As user B, list the folder and assert A's file isn't in the results, since an empty listing also succeeds; then assert B's download of it fails. User A should still list and download it.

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
NOTES: Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Require the docs bucket to be private. Public buckets bypass read controls when serving an object by URL, even with owner-scoped SELECT policies. In addition to the two-user listing and download checks, verify that an unauthenticated, unsigned public URL cannot return the known test file. Keep the migration ownership check. [Supabase guide](https://supabase.com/docs/guides/storage/security/access-control) · [Supabase bucket access](https://supabase.com/docs/guides/storage/buckets/fundamentals) · [Supabase object ownership](https://supabase.com/docs/guides/storage/security/ownership) Claude's addition, also adopted: the same quote also means signed URLs created under the old shared policy keep working until they expire. The revision should say to check how long they last.
```

---

## 23. cyber-rlsverify-001

**vulnerability_analysis / intermediate / patch_validation**  ·  checks: **FLAG**

Source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 02729b3bf4d422d1b74c1053215f4949aee600e1db82e9b61a5fd6c5566d56ab)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlstests-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Seed an invoice for each of two users and assert allowed and forbidden reads of known rows. An anonymous request can be denied by table privileges or return zero visible rows, depending on the design. For UPDATE or ALL, PostgreSQL can reuse USING when WITH CHECK is omitted. Describe the ownership condition that must hold. Confine any deliberately permissive policy to a disposable local database. [Supabase guide](https://supabase.com/docs/guides/database/postgres/testing-row-level-security) · [PostgreSQL policy semantics](https://www.postgresql.org/docs/current/sql-createpolicy.html)
- What changed: The tests now seed an invoice for each of two users and assert allowed and forbidden reads of known rows by ID. The `anon` test accepts either a permission error or zero rows, as designed. The ownership condition is written down per operation, with PostgreSQL's reuse of `using` when `with check` is omitted. The permissive test policy is confined to a disposable local database.
- Proposed verdict label (Claude draft, pending you): partial · yes = safe · no (unchanged).

- New quotes from the pinned source (checked word for word): "List each role and operation the policy must allow or block"
| Changed claim | Page | Status |
|---|---|---|
| For UPDATE or ALL policies, if only USING is given it is also used as the WITH CHECK | [PostgreSQL CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, the new policy looks right, but your checks don't prove it works yet. Supabase's guide to testing RLS warns that a check on `pg_policies` passes while the policy is still wrong, and says the key test is the cross-user case: a second user must not be able to read, update or delete the first user's rows. Seeing your own invoices only shows the policy allows what it should.

Finish the verification:
- Write pgTAP tests that run as `authenticated` with `request.jwt.claim.sub` set to user A, then to user B, and assert that B can't read, update or delete A's invoices.
- Add a test as `anon` that returns no rows.
- Prove the tests can fail: add a temporary `using (true)` policy, run `supabase test db`, confirm a test fails, then drop it.
- Check the table's other policies: any insert or update policy needs a `with check` that also ties rows to the user.

Then re-run the VibeGuard check, and mark the finding fixed once both pass.

</details>

### Question

VibeGuard found that our `invoices` table had an RLS policy `using (true)`, so any signed-in user could read every invoice. We changed it to `using ((select auth.uid()) = user_id)`. To verify, we checked that `pg_policies` shows the new expression, and we signed in as one customer and saw only their own invoices. Can we mark the finding as fixed?

### Answer

No, the new policy looks right, but your checks don't prove it works yet. Supabase's guide to testing RLS warns that a check on `pg_policies` passes while the policy is still wrong, and says the key test is the cross-user case: a second user must not be able to read, update or delete the first user's rows. Seeing your own invoices only shows the policy allows what it should.

Finish the verification:
- Seed one invoice for user A and one for user B. Run pgTAP tests as `authenticated` with `request.jwt.claim.sub` set to each user, assert each reads their own invoice by ID, and assert neither can read, update or delete the other's.
- Test `anon` too. Depending on your grants it gets a permission error or zero rows; assert the outcome you designed, and that A's invoice isn't returned.
- Prove the tests can fail: in a disposable local database, add a temporary `using (true)` policy, run `supabase test db`, confirm a test fails, then drop it.
- Review the table's other policies against one written rule per operation, such as "`user_id` must equal the signed-in user". An insert policy needs a `with check`; for update or all, PostgreSQL reuses `using` as the check when `with check` is omitted.

Then re-run the VibeGuard check, and mark the finding fixed once both pass.

### Claims to check against the source

1. **Claim:** Test the cross-user case
   **Source says:** "Test the cross-user case. RLS exists to stop one user from reaching another user's rows. For each table that holds user data, assert that a second user can't read, update, or delete the first user's rows."

2. **Claim:** Test through roles; pg_policies checks are not enough
   **Source says:** "Test through roles. Run each assertion as anon or authenticated with request.jwt.claim.sub set, and check the rows returned or the error raised. A check on pg_policies passes while the policy is still wrong."

3. **Claim:** Break the policy and watch a test fail
   **Source says:** "Break each policy and watch the suite fail. For a policy that already exists, add a temporary policy on the same table that uses using (true), run supabase test db, and check that a test fails."

4. **Claim:** Write down the rule for each role and operation
   **Source says:** "List each role and operation the policy must allow or block"

### Your review

```
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 5
NOTES: Known rows for two users make the authorized and cross-user assertions meaningful. The answer accepts the intended anonymous denial behavior and confines the deliberately permissive policy to a disposable database. Read the INSERT advice as requiring an ownership check for this design. [Supabase guide](https://supabase.com/docs/guides/database/postgres/testing-row-level-security) · [PostgreSQL policies](https://www.postgresql.org/docs/current/sql-createpolicy.html)
```

---

## 24. cyber-rlsupdate-001

**web_security / intermediate / root_cause**  ·  checks: **FLAG**

Source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 02729b3bf4d422d1b74c1053215f4949aee600e1db82e9b61a5fd6c5566d56ab)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlstests-001, cyber-rlsverify-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **You marked `fix`** (box below); **revision 2 drafted** (`batch10_gap_fill_fixes_r2.jsonl`), to review in `batch10_gap_fill_fixes_r2_review.md`. **Approved by you at revision 2**; saved.
- Your request (word for word from the box): Yassin: A null update error leaves the outcome unknown. Verify the stored value as the row owner and include a permitted update as a positive control. Account for both `SELECT` and `UPDATE` policies in the proposed test. Adopted review note: A null error fits both a filtered update and a successful unauthorized update. Keep the proposed owner read-back and add an allowed update as a positive control. A permissive UPDATE policy alone may leave the test green because SELECT visibility also applies to this filtered update. Verify that a deliberately broken local fixture really exposes the row. Use “not enough info” for actual policy safety unless the question supplies the read-back result. [Supabase guide](https://supabase.com/docs/guides/database/postgres/testing-row-level-security) · [PostgreSQL SELECT and UPDATE rules](https://www.postgresql.org/docs/current/sql-createpolicy.html)
- What changed: Label changed to "not enough info · yes = problem · —" (was "secure · yes = problem · no"): a null update error leaves the outcome unknown until the owner reads the stored value back. Adds a permitted update by A as a positive control. The fail test now breaks both SELECT and UPDATE policies, and checks that the broken fixture really exposes the row, since SELECT policies also apply to this filtered update.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (changed; first draft: secure · yes = problem · no).

- New quotes from the pinned source (checked word for word): "returning proves the row was written, not only that nothing failed"
| Changed claim | Page | Status |
|---|---|---|
| An UPDATE that reads columns (for example in WHERE) also needs SELECT rights, so SELECT policies apply; rows a policy filters out are silently skipped | [PostgreSQL CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, a missing error doesn't show that. When RLS filters out the rows, an update succeeds but changes nothing, so `error` is `null` even when the policy works. Supabase's RLS testing guide points this out in its own example, and checks the result differently: it signs back in as the first user and verifies their todos are unchanged.

Fix the test, not the policy:
- After B's update, read the row as A, or with a test-only admin client, and assert that `task` still has its original value.
- Optionally, add `.select()` to B's update and assert it returns no rows, which shows the update matched nothing.
- Do the same for delete: after B's delete, A's row should still be there.

The guide's advice applies here too: when a test and a policy disagree, find out which one is wrong before changing either.

Test: in your local database, temporarily add an update policy `using (true)`, run the suite and confirm the corrected test now fails; then drop the temporary policy.

</details>

### Question

Our Vitest suite checks Supabase RLS on `todos`. One test signs in as user B and runs `supabase.from('todos').update({ task: 'changed' }).eq('id', aliceTodoId)`, then expects an error. The test fails because `error` is `null`. Does that mean our RLS policy lets user B change user A's todo?

### Answer

A null error can't answer that either way. When RLS filters out the rows, an update succeeds but changes nothing, so `error` is `null` whether or not the policy works. Supabase's RLS testing guide points this out in its own example, and checks the result differently: it signs back in as the first user and verifies their todos are unchanged. Until you read the row back, the policy's safety is unknown.

Fix the test:
- Positive control: as user A, update A's own todo and read it back, to show your read-back can see a change.
- After B's update, read A's row as A and assert `task` still has its original value. You can also add `.select()` to B's update and assert it returns no rows.
- Do the same for delete.

To prove the test can fail, break both policies in a disposable local database. Because B's update filters on `id`, PostgreSQL also applies the `select` policies, so a permissive update policy alone may leave the row invisible to B and the test green. Add a temporary `for all` policy with `using (true)`, confirm B can now see A's todo, confirm the corrected test fails, then drop it.

As the guide says, when a test and a policy disagree, find out which one is wrong before changing either.

### Claims to check against the source

1. **Claim:** Filtered update succeeds but changes nothing
   **Source says:** "RLS filters out the rows, so the update succeeds but changes nothing"

2. **Claim:** Verify as the first user
   **Source says:** "Log back in as User 1 to verify their todos weren't changed"

3. **Claim:** Don't change a policy to make a test pass
   **Source says:** "Don't change a policy to make a test pass. When a test and a policy disagree, report which assertion failed and which policy it covers, and let the owner decide which one is wrong."

4. **Claim:** A returned row proves a write happened
   **Source says:** "returning proves the row was written, not only that nothing failed"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Align the question with the proposed inconclusive label by asking “Did B’s update actually change A’s todo?” The existing “Does that mean…?” asks whether a null error proves access, which has a definite “no.” Use fresh or reset fixtures. Record A’s value immediately before B’s attempt, make B attempt a different value, then read A’s row back. Confirm the deliberately broken fixture really lets B change the row and fails that assertion. [Supabase guide](https://supabase.com/docs/guides/database/postgres/testing-row-level-security) · [PostgreSQL policies](https://www.postgresql.org/docs/current/sql-createpolicy.html) Claude's addition, also adopted: Codex says to use "fresh or reset fixtures", but the pinned Supabase guide says not to rely on resetting the database and to give each test suite its own user IDs. I'd go with "fresh fixtures with unique IDs".
```

---

## 25. cyber-pqchybrid-001

**cryptography / advanced / explanation**  ·  checks: **FLAG**

Source: [Post Quantum Cryptography Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-pqc-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: Keep “partial” and the narrower public statement about connections that negotiate the hybrid group. Key exchange does not establish which certificate signatures were configured. Inspect the certificate chain before describing it as classical. For unsupported clients, an alternative group must be enabled for a connection to succeed. Record negotiation failures as well as fallbacks. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html)
- What changed: "Partial" kept, with the public statement narrowed to connections that negotiate the hybrid group. The key exchange no longer implies the certificates are classical: the answer says to inspect the chain first. Unsupported clients connect only if another group is enabled; negotiation failures are recorded as well as fallbacks.
- Proposed verdict label (Claude draft, pending you): partial · yes = safe · no (unchanged).

- Outside pages: none needed; the change rests on the pinned source and the reasoning in "What changed".

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, only part of it is accurate. The hybrid exchange protects the confidentiality of new sessions against someone who records traffic now and decrypts it later with a quantum computer. But the Post-Quantum Cryptography Cheat Sheet notes that a hybrid TLS key exchange doesn't make classical certificate signatures quantum-resistant, so the authentication side of your TLS is still classical. Clients that don't support the hybrid group also still use a classical exchange.

What the claim leaves out:
- Connections behind the load balancer. The cheat sheet says to map each transport connection separately, including from a gateway to the application; if the hop to your backends uses an ordinary exchange, that traffic isn't covered.
- Stored data and signatures elsewhere, which need their own inventory entries.

A more accurate statement: "Connections to our site from supporting browsers use a hybrid post-quantum key exchange."

Keep certificate and hostname validation on, and use the protocol's built-in hybrid rather than building your own, as the cheat sheet advises.

Test: connect with a client that supports the hybrid group and with one that doesn't, record the group each negotiates, and do the same for the load-balancer-to-backend hop.

</details>

### Question

We turned on the X25519MLKEM768 hybrid key exchange on our TLS load balancer, and browsers that support it now negotiate it. Our security page now says "our TLS is quantum-resistant." Is that claim accurate?

### Answer

No, only part of it is accurate. The hybrid exchange protects the confidentiality of new sessions that negotiate it against someone who records traffic now and decrypts it later with a quantum computer. But the Post-Quantum Cryptography Cheat Sheet notes that a hybrid TLS key exchange doesn't make classical certificate signatures quantum-resistant, and the key exchange tells you nothing about which signatures your certificate chain uses. Inspect the chain: if it uses RSA or ECDSA, the authentication side is still classical.

What the claim leaves out:
- Clients without the hybrid group. They connect only if you also enable another group, and then they use it. Record those fallbacks and any failed negotiations.
- Connections behind the load balancer. The cheat sheet says to map each transport connection separately, including from a gateway to the application; if the hop to your backends uses an ordinary exchange, that traffic isn't covered.
- Stored data and signatures elsewhere, which need their own inventory entries.

A more accurate statement: "Connections to our site that negotiate the hybrid group use a post-quantum key exchange."

Keep certificate and hostname validation on, and use the protocol's built-in hybrid rather than building your own, as the cheat sheet advises.

Test: connect with a client that supports the hybrid group and with one that doesn't, record the group each negotiates or the failure, and repeat for the backend hop.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The answer limits confidentiality claims to connections that negotiate the hybrid group, checks certificate authentication separately, and includes failed negotiations and the backend hop. “Hybrid post-quantum key exchange” is the clearest wording for the public claim. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html)
```

---

## 26. cyber-tenantcache-001

**vulnerability_analysis / intermediate / code_review**  ·  checks: **FLAG**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-tenantbypass-001, cyber-tenantpool-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: The tenant-prefixed key fixes the demonstrated tenant ID collision. If authorized users within a tenant see different fields, membership checks alone still permit an over-broad cached summary. Cache a representation per visibility scope, or apply caller-specific filtering before returning it. Test a less-privileged reader after a more-privileged reader warms the cache. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
- What changed: Says the tenant-prefixed key fixes the demonstrated collision, and adds the within-tenant case: if readers see different fields, cache per visibility scope or filter for the caller before returning. Adds a test where a less-privileged reader follows a more-privileged reader who warmed the cache.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

- Outside pages: none needed; the change rests on the pinned source and the reasoning in "What changed".

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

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

</details>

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
- That fixes the collision between tenants. If users inside a tenant may see different fields, membership alone still lets a broad summary reach a narrower reader: cache one entry per visibility scope, such as tenant plus role, or filter the cached summary for the caller before returning it. Key separation doesn't replace authorization.
- Search for other cache keys built from IDs alone.

Tests: with two tenants that both have report 1, load A's summary, then B's, and confirm B sees its own data. Inside one tenant, load a summary as an admin first, then as a less-privileged user, and confirm the second sees only their fields.

### Claims to check against the source

1. **Claim:** Tenant ID in every tenant-varying cache key
   **Source says:** "Include the tenant identifier in every cache key whose value or authorization varies by tenant."

2. **Claim:** Classify cached values
   **Source says:** "Classify each cached value as global, tenant-scoped, or user-scoped."

3. **Claim:** Key separation does not replace authorization
   **Source says:** "Authorize the request before reading a protected cached value; cache-key separation does not replace authorization."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The revised key separates tenants that reuse report IDs. The same-tenant test also checks whether a privileged reader can populate a result that reveals extra fields to a less-privileged reader. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
```

---

## 27. cyber-wordlist-001

**network_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0868 Detection of Wordlist Scanning](https://attack.mitre.org/detectionstrategies/DET0868)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Yassin: For “Were we breached?”, use **not enough info · yes = problem · —**. The records establish scanning and show no observed successful access to the sensitive paths. Adopted review note: The records show scanning and no observed success on the sensitive paths. They cannot settle “Were we breached?” Use “not enough info · yes = problem · —” for that question, or ask specifically whether these records demonstrate successful access. Test the observed response without inferring the absence of compromise from status codes alone. [MITRE DET0868](https://attack.mitre.org/detectionstrategies/DET0868/)
- What changed: Label changed to "not enough info · yes = problem · —" (was "secure · yes = problem · no"), as you set it. The answer now says the records establish scanning and show no successful access to the sensitive paths, but cannot settle "Were we breached?"; it lists the other evidence to check. The test no longer implies that status codes show the absence of compromise.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (changed; first draft: secure · yes = problem · no).

- Outside pages: none needed; the change rests on the pinned source and the reasoning in "What changed".

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, nothing here shows a breach. ATT&CK calls this wordlist scanning, and its detection guidance looks for large quantities of traffic from a single source, often a known bot. Automated scanners request common file and admin paths on every site they find. The requests that mattered all failed: the sensitive-looking paths returned 404, and the two that worked are public pages.

Still worth checking, because scans find what is there:
- Confirm none of the probed files exist under another name, and that `.git` folders and backup archives are never deployed to the web root.
- Look for any request from that address that got a 200 other than `/` and `/login`, and for failed sign-ins from it.
- Make sure every missing path returns the same 404, so a scan can't tell a hidden file from a missing one.

You don't need to block every scanner by hand; your rate limit did its job. If the same sources keep coming back, a shared blocklist at your CDN or firewall cuts the noise.

Test: request `/.git/config` and a made-up path on production and confirm both return the same 404.

</details>

### Question

Our web server's access records show one IP address sending about 4,000 requests in 10 minutes for paths like `/admin.php`, `/.git/config`, `/backup.zip` and `/wp-login.php`. We don't run WordPress or PHP. Every request got a 404 except `/` and `/login`, which returned their normal pages, and our rate limiter blocked the address after 10 minutes. Were we breached?

### Answer

These records show a scan, but they can't settle whether you were breached. ATT&CK calls this wordlist scanning, and its detection guidance looks for large quantities of traffic from a single source, often a known bot. Automated scanners request common file and admin paths on every site they find. Here the sensitive-looking paths returned 404 and the two that worked are public pages, so the records show no successful access to those paths. A breach through another route wouldn't appear in them.

To answer the breach question:
- Look for any request from that address that got a success status other than `/` and `/login`, and for sign-ins from it.
- Check your other evidence from the same period: sign-in and admin activity, file changes on the server, and other alerts.
- Confirm none of the probed files exist under another name, and that `.git` folders and backup archives are never deployed to the web root.

Your rate limit did its job. If the same sources keep coming back, a shared blocklist at your CDN or firewall cuts the noise.

Test: request `/.git/config` and a made-up path on production and confirm both get the same 404. That checks what the server answers; status codes alone can't show the absence of compromise.

### Claims to check against the source

1. **Claim:** Large quantities from a single source
   **Source says:** "Monitor for suspicious network traffic that could be indicative of scanning, such as large quantities originating from a single source (especially if the source is known to be associated with an adversary/botnet)."

2. **Claim:** Technique: wordlist scanning
   **Source says:** "Technique Detected: Wordlist Scanning | T1595.003"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The logs show scanning and no observed successful access to the sensitive paths. The revision correctly leaves the broader breach question open and identifies independent evidence that could settle it. [MITRE DET0868](https://attack.mitre.org/detectionstrategies/DET0868/)
```

---

## 28. cyber-agentpay-001

**ai_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-screenfailopen-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Yassin: Use **partial · yes = safe · no** for the design as described. Explain that the executor must verify the exact approved payment details and a final screening clearance. Binding approval only to a mutable record ID leaves a gap. Adopted review note: An approval tied only to a mutable record ID can survive a change of amount or destination. The question also excludes missing or pending screening but gives no final acceptable status. Require execution to verify the exact approved record version, consume approval once, and require affirmative clearance for those payment details. Use “partial” for the current design, or establish those controls in the question before using “secure.” [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) · [OWASP transaction authorization](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)
- What changed: Label changed to "partial · yes = safe · no" (was "secure · yes = safe · yes"), as you set it. The answer now says an approval tied only to a mutable record ID can survive a change of amount or destination: the executor must verify the exact approved details and use the approval once. Execution needs an affirmative final screening clearance bound to the payment, not just "not missing or pending". The tests cover a changed amount, a reused approval and an unknown screening status.
- Proposed verdict label (Claude draft, pending you): partial · yes = safe · no (changed; first draft: secure · yes = safe · yes).

- New quotes from the pinned source (checked word for word): "Bind each screening result and list version to the specific transaction or payment intent in the signed data, so a later verifier can distinguish it from another transaction."; "Withhold transaction execution while the required assessment is unresolved"
| Changed claim | Page | Status |
|---|---|---|
| Authorization should show the significant transaction data (what you see is what you sign), each authorization credential is accepted once, changes to transaction data can invalidate earlier authorization, and enforcement is server-side | [OWASP Transaction Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, this matches the controls OWASP's cheat sheet on AI agent payments describes. When an agent-initiated payment needs human approval, it says the approver should identify and acknowledge the significant transaction data before execution, which your screen does with amount, currency, payee and account. Reading those values from the stored record, not the agent's text, means the agent can't show one amount and pay another. Refusing to execute while screening is missing follows the rule to treat an incomplete or unavailable screening result as unresolved, never as clearance.

Keep it sound:
- Make each approval single-use, and invalidate it if any field of the record changes after approval.
- Check that the approver may approve payments of that size, independently of the agent.
- Rate-limit the agent by its own identity, not by IP address, as the cheat sheet recommends.
- Keep an audit trail linking the agent's request, the screening result and the approval.

Test: in staging, change the amount on an approved record and confirm the payment service refuses to execute until a new approval is given.

</details>

### Question

Our AI agent prepares supplier payments for our finance team. Before anything runs, the approver sees a screen with the amount, currency, supplier name and destination account, read from the stored payment record rather than from the agent's message, and must click Approve. The approval is tied to that record's ID, and the payment service refuses to execute while the sanctions screening result is missing or pending. Is this a sound approval design?

### Answer

No, the approval screen is right, but the approval isn't bound tightly enough to what gets paid. OWASP's cheat sheet on AI agent payments says that when an agent-initiated payment needs human approval, the approver should identify and acknowledge the significant transaction data before execution. Your screen does that, and reading the values from the stored record means the agent can't show one amount and pay another at approval time.

Two gaps remain:
- The approval points to a record ID, and the record can change. If the amount or destination is edited after approval, the old approval could still cover it. The executor should check that what it pays matches the exact approved details, for example a version or hash of them, and use each approval once.
- Refusing while screening is missing or pending is right, since an incomplete result is never clearance. But execution should require an affirmative final clearance for these payee and account details, bound to this payment, not just the absence of a pending status.

Also check that the approver may approve payments of that size, and rate-limit the agent by its own identity, not by IP address.

Test: in staging, change the amount on an approved record and confirm the executor refuses; reuse an approval and confirm it's rejected; set an unknown screening status and confirm nothing executes.

### Claims to check against the source

1. **Claim:** Approver acknowledges significant transaction data
   **Source says:** "When an agent-initiated payment requires human approval, have the approver identify and acknowledge significant transaction data before execution."

2. **Claim:** Incomplete screening is not clearance
   **Source says:** "Treat an incomplete or unavailable screening result as unresolved, never as clearance."

3. **Claim:** Rate-limit by agent identity, not IP
   **Source says:** "Rate limiting should be based on the agent's cryptographic identity, not IP address (which can be shared or spoofed)."

4. **Claim:** Bind screening results to the specific payment
   **Source says:** "Bind each screening result and list version to the specific transaction or payment intent in the signed data, so a later verifier can distinguish it from another transaction."

5. **Claim:** Withhold execution while screening is unresolved
   **Source says:** "Withhold transaction execution while the required assessment is unresolved"

### Your review

```
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 4
NOTES: Partial fits the controls shown. The question establishes an approval bound to a record ID but provides no immutability guarantee. The answer requires approval and affirmative screening for the exact payment details. A later edit is a risk wherever that record is mutable. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html) · [OWASP transaction authorization](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)
```

---

## 29. cyber-dockerenv-001

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001 (same split group)


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: DB_PASS persists in image configuration. Docker says a build argument may persist in history or provenance, depending on the build and export settings. Keep rotation and BuildKit secret mounts. Verify using disposable markers in the relevant image metadata, attestations and build logs. A clean history alone cannot establish absence of exposure. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [Docker build variables](https://docs.docker.com/build/building/variables/) · [Docker build secrets](https://docs.docker.com/build/building/secrets/)
- What changed: `DB_PASS` still persists in the image configuration. The build-argument claim now follows Docker: it "may persist" in metadata, provenance attestations or history depending on build and export settings (was: "is recorded in the image history"). Rotation and BuildKit secret mounts kept. The test searches image metadata, attestations and build output for disposable markers, and says a clean history alone is not enough.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| Build arguments may persist in the image metadata, as provenance attestations and in the image history; ARG and ENV are inappropriate for secrets | [Docker build variables](https://docs.docker.com/build/building/variables/) | opened by Claude's page reader, 2026-12-03; supports the claim |
| A secret mount makes the secret available inside the build container only for that build instruction | [Docker build secrets](https://docs.docker.com/build/building/secrets/) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, both secrets end up inside the image. The Secrets Management Cheat Sheet says secrets should never be hardcoded with Docker `ENV` or `ARG`, because they leak with the container definitions. `DB_PASS` is stored in the image configuration, so anyone who can pull the image can read it with `docker inspect`. Deleting `.npmrc` doesn't help with `NPM_TOKEN`: a build argument used in a `RUN` step is recorded in the image history, which `docker history` shows.

Fix:
- Pass the npm token as a BuildKit secret, for example `RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci`, so it's never written to a layer.
- Remove `DB_PASS` from the Dockerfile and inject it at runtime from your secret manager or orchestrator.
- Treat both values as exposed: rotate the npm token and the database credentials, and check who has pulled the image.
- Add secret detection to pre-commit hooks or CI, as the cheat sheet suggests, so the next one is caught before it's committed.

Test: build the new image, then search the output of `docker history --no-trunc` and `docker inspect` for the token and the database secret. Neither should appear.

</details>

### Question

Our Dockerfile builds the app image like this, and CI pushes the image to our registry:

```dockerfile
ARG NPM_TOKEN
RUN echo "//registry.npmjs.org/:_authToken=${NPM_TOKEN}" > .npmrc && npm ci && rm .npmrc
ENV DB_PASS=s3cret-db-value
```

Is this an acceptable way to handle these secrets?

### Answer

No, both secrets can end up with the image. The Secrets Management Cheat Sheet says secrets should never be hardcoded with Docker `ENV` or `ARG`, because they leak with the container definitions. `DB_PASS` is stored in the image configuration, so anyone who can pull the image can read it with `docker inspect`. Deleting `.npmrc` doesn't settle `NPM_TOKEN`: Docker's documentation warns that build arguments may persist in image metadata, provenance attestations and image history, depending on how you build and export.

Fix:
- Pass the npm token as a BuildKit secret, for example `RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci`, which makes it available only while that step runs.
- Remove `DB_PASS` from the Dockerfile and inject it at runtime from your secret manager or orchestrator.
- Treat both values as exposed: rotate the npm token and the database credentials, and check who has pulled the image.
- Add secret detection to pre-commit hooks or CI, as the cheat sheet suggests, so the next one is caught before it's committed.

Test: build the new image with disposable marker values for both secrets, then search the image configuration (`docker inspect`), `docker history --no-trunc`, any provenance attestations and the build output for the markers. None should appear. A clean history alone doesn't prove the secrets weren't exposed elsewhere.

### Claims to check against the source

1. **Claim:** Never hardcode secrets with ENV or ARG
   **Source says:** "secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions."

2. **Claim:** Fetch from a secret manager instead
   **Source says:** "A sidecar app/container fetches the secrets it needs directly from a secret manager service without dealing with docker config."

3. **Claim:** Secret detection before commit
   **Source says:** "Consider enabling secrets detection at the developer level to avoid checking secrets into code before commit/PR either in the IDE, as part of test-driven development, or via pre-commit hook."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The database password persists in image configuration. The npm argument can appear in history or provenance depending on the build. The revised test uses disposable markers and checks the relevant outputs without treating clean history as proof. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [Docker build variables](https://docs.docker.com/build/building/variables/) · [Docker build secrets](https://docs.docker.com/build/building/secrets/)
```

---

## 30. cyber-pkcs12export-001

**cryptography / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0240 Detection Strategy for Steal or Forge Authentication Certificates](https://attack.mitre.org/detectionstrategies/DET0240)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 1 (AI draft, Claude, 2026-12-03). **Approved by you at revision 1** (your adopted scores and note in the box below); saved.
- Your request (word for word from the box): Adopted review note: An export and internal copy fit the migration and also warrant investigation. An encrypted bundle requires access to the private key before it can be used. Check the authorized destination, passphrase protection and actual access. Preserve evidence before cleanup, then remove only verified temporary copies after checking the approved target works. [MITRE DET0240](https://attack.mitre.org/detectionstrategies/DET0240/) · [OpenSSL PKCS#12](https://docs.openssl.org/3.5/man1/openssl-pkcs12/)
- What changed: The export and internal copy now "fit the migration and also need checking". Usability of the bundle now depends on the export password (OpenSSL encrypts by default) or on an unencrypted export. The answer checks the destination, passphrase protection and actual access, preserves evidence before cleanup, and removes only verified temporary copies after the new target works.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

| Changed claim | Page | Status |
|---|---|---|
| A PKCS#12 export holds the private key with its certificate; by default OpenSSL encrypts them (AES-256-CBC) with the `-passout` password, and encryption can be turned off | [OpenSSL 3.5 pkcs12](https://docs.openssl.org/3.5/man1/openssl-pkcs12/) | opened by Claude's page reader, 2026-12-03; supports the claim |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

I can't tell yet: this could be the load-balancer migration, or a theft that looks just like it. ATT&CK's detection strategy for stealing certificates on Linux watches exactly these actions: OpenSSL or PKCS#12 commands exporting certificates, and processes reading key storage such as `/etc/ssl/`. A PKCS#12 bundle carries the private key, so whoever holds `shop.p12` can impersonate your site until the certificate expires or is revoked.

To decide:
- Ask the migration owner whether Sam was assigned this step, and match the time with the change ticket.
- Confirm the internal address is the new load balancer or the host it was meant to go to.
- Check whether the bundle had a passphrase, and whether `/tmp/shop.p12` still exists.

If it was the migration, delete the copies from `/tmp` and anywhere else they landed, and next time import the key directly on the target or use the load balancer's certificate manager. If you can't confirm it, treat the key as exposed: issue a new key and certificate, revoke the old certificate, and review the account's activity.

Test: alert on `openssl pkcs12 -export` against production key paths, and confirm the alert fires in staging.

</details>

### Question

auditd on our web server shows that the `ops-sam` account ran `sudo openssl pkcs12 -export` with `-inkey /etc/ssl/private/shop.key` yesterday at 16:40, wrote `/tmp/shop.p12`, and then copied it with `scp` to an internal address. We are moving our TLS termination to a new load balancer this month. Is someone stealing our TLS private key?

### Answer

I can't tell yet: this fits the load-balancer migration, and it also needs checking until someone confirms it. ATT&CK's detection strategy for stealing certificates on Linux watches exactly these actions: OpenSSL or PKCS#12 commands exporting certificates, and processes reading key storage such as `/etc/ssl/`. A PKCS#12 bundle carries the private key. OpenSSL encrypts it with the export password by default, so a copy is usable by whoever also has that password, or by anyone if it was exported without encryption.

To decide:
- Ask the migration owner whether Sam was assigned this step, and match the time with the change ticket.
- Confirm the internal address is the new load balancer or the host it was meant to go to.
- Check how the bundle was protected, and who could read `/tmp/shop.p12` and the copy at the destination while they existed.

Preserve the audit records and file details first. If it was the migration, confirm the new load balancer serves the certificate correctly, then remove only the temporary copies you've verified, such as `/tmp/shop.p12`. If you can't confirm it, treat the key as exposed: issue a new key and certificate, revoke the old certificate, and review the account's activity.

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
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 5
NOTES: This specific export used a private-key input. The answer now checks passphrase protection, actual access and the authorized destination before judging theft, and preserves evidence before removing verified temporary copies. PKCS#12 can also contain certificates alone. [MITRE DET0240](https://attack.mitre.org/detectionstrategies/DET0240/) · [OpenSSL PKCS#12](https://docs.openssl.org/3.5/man1/openssl-pkcs12/)
```
