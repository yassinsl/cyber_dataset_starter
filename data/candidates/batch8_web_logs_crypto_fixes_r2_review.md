# Review sheet: batch8_web_logs_crypto_fixes_r2.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 8, revision 2, 2026-12-03)

- **Revision requested by Yassin Lahssini** (message of 2026-12-03, copy `batch8_review_message_2026-12-03.md`) for original rows 2, 7, 10, 11 and 16, each from revision 1. Each is an **AI-generated draft (Claude), pending your review**. You can fill these boxes here or in `batch8_review_form_2026-12-03_pending12.md`.
- **Actual checks:** `candidates.py check` 0 FAIL, 3 FLAG (same document); quotes 27 of 27 found (22 word for word, 5 after normalization), 2 added on row 16 (both word for word); labels, questions and leakage keys unchanged; no held-out document or key. Combined 12 pending (7 revision 1 + 5 revision 2): 0 FAIL, 9 FLAG.
- **Tests in the answers are proposed.** Claude did not run any of them. Links you gave are listed per row; Claude did not check them word for word.

## 1. cyber-tenantpool-001

**web_security / advanced / code_review**  ·  checks: **FLAG**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-tenantbypass-001 (same split group)


- Row 2 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Add the rollout step to the test itself. Seed an old pooled connection with tenant A, perform the reset or pool replacement, then borrow a connection through the normal request path and check that a context-free request gets no tenant data. The current test goes straight from seeding the old value to expecting denial. [PostgreSQL SET semantics](https://www.postgresql.org/docs/current/sql-set.html)
- What changed: The test now includes the rollout step: seed an old pooled connection with tenant A, run the reset or pool replacement, then borrow a connection through the normal request path and check that a request without tenant context gets no tenant data.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).
- Links you gave (not checked word for word by Claude): [PostgreSQL SET semantics](https://www.postgresql.org/docs/current/sql-set.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

Yes, a request can inherit the previous tenant's context. The `false` argument makes this a session-level setting, so it stays on the database connection after the request ends. Your pool hands that connection to the next request without resetting it, and a route that skips the middleware then runs with whatever tenant the previous request set. The Multi-Tenant Security cheat sheet describes exactly this: when a connection pool reuses a database session without resetting it, session-scoped tenant state can be inherited by the next request.

Fix it:
- Begin a transaction and call `set_config('app.current_tenant', tenant_id, true)`; the guide notes that `true` makes it transaction-local. Run the tenant's queries in that transaction.
- Re-establish the tenant context for every transaction, and fail closed when it is missing instead of running an unscoped query.
- Cover the rollout: pooled connections still carry the old session-level value, and a transaction-local setting lasts only until commit or rollback, after which that older value is visible again. Reset or replace those connections, for example by recycling the pool on deploy.
- Give routes that need no tenant a database role that cannot read tenant tables.

Test: start with a connection that previously ran the old session-level `set_config` for tenant A, call a route without tenant context on it and read a tenant table; confirm it fails closed (no rows or an error), never tenant A's data. Repeat with two tenants over reused connections.

</details>

### Question

Our multi-tenant API uses PostgreSQL row-level security. The policies on every tenant table compare `tenant_id` with `current_setting('app.current_tenant')`. Each request borrows a connection from our pool, and our middleware runs:

```python
tenant_id = verified_claims["tenant_id"]
conn.execute("SELECT set_config('app.current_tenant', %s, false)", (tenant_id,))
```

The pool does not reset connections when they are returned, and a few internal routes, such as a nightly report endpoint, skip this middleware. Could a request end up running with another tenant's context?

### Answer

Yes, a request can inherit the previous tenant's context. The `false` argument makes this a session-level setting, so it stays on the database connection after the request ends. Your pool hands that connection to the next request without resetting it, and a route that skips the middleware then runs with whatever tenant the previous request set. The Multi-Tenant Security cheat sheet describes exactly this: when a connection pool reuses a database session without resetting it, session-scoped tenant state can be inherited by the next request.

Fix it:
- Begin a transaction and call `set_config('app.current_tenant', tenant_id, true)`; the guide notes that `true` makes it transaction-local. Run the tenant's queries in that transaction.
- Re-establish the tenant context for every transaction, and fail closed when it is missing instead of running an unscoped query.
- Cover the rollout: pooled connections still carry the old session-level value, and a transaction-local setting lasts only until commit or rollback, after which that older value is visible again. Reset or replace those connections, for example by recycling the pool on deploy.
- Give routes that need no tenant a database role that cannot read tenant tables.

Test: seed a pooled connection with the old session-level `set_config` for tenant A, run your reset or pool replacement, then borrow a connection through the normal request path and call a route without tenant context that reads a tenant table; confirm it gets no tenant data (no rows or an error). Repeat with two tenants over reused connections.

### Claims to check against the source

1. **Claim:** Pooled sessions inherit session-scoped tenant state
   **Source says:** "When an application or connection pool reuses a database session without resetting it, session-scoped tenant state can therefore be inherited by the next request."

2. **Claim:** true makes set_config transaction-local
   **Source says:** "The `true` argument makes `set_config` transaction-local"

3. **Claim:** Re-establish context every transaction
   **Source says:** "Re-establish the tenant context for every transaction. Never assume a newly borrowed connection has the correct setting."

4. **Claim:** Fail closed
   **Source says:** "Fail closed if the tenant context is missing or invalid; do not fall back to an unscoped query."

5. **Claim:** Test connection reuse
   **Source says:** "Run requests for two tenants over reused connections and prove the second request cannot observe the first request's tenant context."

6. **Claim:** SET persists; SET LOCAL lasts for the transaction
   **Source says:** "A normal `SET` persists until the session ends after its transaction commits, while `SET LOCAL` lasts only for the current transaction."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The proposed test seeds the old tenant value, performs the rollout reset, and borrows through the normal pool path before checking that no tenant data is returned. [PostgreSQL SET](https://www.postgresql.org/docs/current/sql-set.html)
```

---

## 2. cyber-vendoriframe-001

**web_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Third Party Javascript Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-sri-001 (same split group)


- Row 7 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Remove the advice to trust event.source plus message type as sender authentication. event.source identifies the frame’s browsing context, which can survive navigation to another document. For the scenario as written, keep the isolation verdict and say that even a correctly shaped widget message is rejected by the current origin check. That gives the test a clear expected result without introducing a new trust assumption. [HTML web messaging](https://html.spec.whatwg.org/multipage/web-messaging.html) · [WindowProxy and navigation](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy)
- What changed: The advice to accept messages by `event.source` plus message type is removed (a frame's browsing context can survive navigation to another document). For the scenario as written, the answer keeps the isolation verdict and says the current origin check rejects even a correctly shaped widget message; the test now expects that rejection.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no (unchanged).
- Links you gave (not checked word for word by Claude): [HTML web messaging](https://html.spec.whatwg.org/multipage/web-messaging.html); [WindowProxy and navigation](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

No, not with this setup. The Third Party JavaScript Management cheat sheet describes putting vendor JavaScript in an iframe from a different domain, such as a static data host, as a jail: the vendor script has no direct access to the host page's DOM and cookies. The two documents communicate only through `postMessage`. The guide adds that iframes can be secured further with the `sandbox` attribute; leaving out `allow-same-origin` gives the frame an opaque origin, so it shares no storage even with its own domain. One limitation follows: the widget's messages arrive with `event.origin` set to `null`, so your exact-domain check also rejects its legitimate messages. That breaks messaging, not isolation. Don't accept `null` as a sender identity; instead check that `event.source` is your widget frame's window, then accept only the fixed message types.

Keep it that way:
- Never add the vendor's script tag directly to the host page; that would put it back inside your trust boundary.
- Keep the message schema small and validate every field before using it.
- For high-risk pages such as checkout, the guide also suggests a Content Security Policy alongside the sandbox.

Test: from the widget frame's console, try reading `document.cookie` and `parent.document`, then post one expected message type and one unexpected type; confirm the cookie read fails or returns none of your cookies, the parent access throws, and, after the `event.source` change, your page accepts the expected message and ignores the other.

</details>

### Question

We embed a vendor's support-chat widget. Instead of putting their script on our pages, we load it in an iframe served from a separate domain we control for third-party content, `widgets.example-static.net`, with `sandbox="allow-scripts allow-forms"` (no `allow-same-origin`). Our page talks to it only through `postMessage`: we check that `event.origin` is exactly that domain and accept only two message types with fixed fields. Our session cookie is `HttpOnly` and scoped to `www.example.com`. Can the vendor's script read our session cookie or the checkout page?

### Answer

No, not with this setup. The Third Party JavaScript Management cheat sheet describes putting vendor JavaScript in an iframe from a different domain, such as a static data host, as a jail: the vendor script has no direct access to the host page's DOM and cookies. The two documents communicate only through `postMessage`. The guide adds that iframes can be secured further with the `sandbox` attribute; leaving out `allow-same-origin` gives the frame an opaque origin, so it shares no storage even with its own domain. One limitation follows: the widget's messages arrive with `event.origin` set to `null`, so your exact-domain check rejects even a correctly shaped widget message. That breaks messaging, not isolation. Don't accept `null` as a sender identity.

Keep it that way:
- Never add the vendor's script tag directly to the host page; that would put it back inside your trust boundary.
- Keep the message schema small and validate every field before using it.
- For high-risk pages such as checkout, the guide also suggests a Content Security Policy alongside the sandbox.

Test: from the widget frame's console, try reading `document.cookie` and `parent.document`, then post one correctly shaped message of an expected type; confirm the cookie read fails or returns none of your cookies, the parent access throws, and your page rejects the message because its origin is `null`.

### Claims to check against the source

1. **Claim:** Iframe on a different domain
   **Source says:** "You can also put vendor JavaScript into an iframe from different domain (e.g. static data host)."

2. **Claim:** The iframe works as a jail
   **Source says:** "It will work as a "jail" and vendor JavaScript will not have direct access to the host page DOM and cookies."

3. **Claim:** Communicate through postMessage
   **Source says:** "The host main page and sandbox iframe can communicate between each other via the postMessage mechanism."

4. **Claim:** Use the sandbox attribute
   **Source says:** "Also, iframes can be secured with the iframe sandbox attribute."

5. **Claim:** CSP for high-risk applications
   **Source says:** "For high risk applications, consider the use of Content Security Policy (CSP) in addition to iframe sandboxing."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer correctly predicts that the exact-domain check rejects even a correctly shaped message from the opaque origin. The cookie and checkout-page isolation verdict fits the question. [HTML origin serialization](https://html.spec.whatwg.org/multipage/browsers.html#ascii-serialisation-of-an-origin)
```

---

## 3. cyber-exploitchain-001

**vulnerability_analysis / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0080 Exploit Public-Facing Application – multi-signal correlation (request → error → post-exploit process/egress)](https://attack.mitre.org/detectionstrategies/DET0080)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 10 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Replace “whether anything ran depends on the last two signals.” Use “A child process or outbound connection would strengthen the evidence. Application or database activity may also show an effect.” This makes the opening consistent with the revised conclusion that compromise remains unconfirmed when evidence is incomplete. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/)
- What changed: "whether anything ran depends on the last two signals" is replaced with your two sentences, word for word, so the opening matches the conclusion that compromise stays unconfirmed when evidence is incomplete.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).
- Links you gave (not checked word for word by Claude): [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

I can't tell from the access log alone: it shows the first steps of an attack chain, not whether any step succeeded. ATT&CK's detection strategy for exploiting public-facing applications gives one detection pattern, correlating four signals on Linux: suspicious requests in the access log, a spike of 5xx errors or WAF blocks, the web server or interpreter (here `node`) starting `sh`, `curl`, `wget` or similar tools or writing a web shell, and an outbound callback. You have the first two. Errors alone show neither success nor failure; whether anything ran depends on the last two signals.

To answer, I would need:
- Process events, such as auditd `execve` records, for children of the `node` process around that time.
- Outbound connections from the host or container right after the burst.
- New or changed files in the app's directories.
- Whether process and network telemetry was actually recorded for that host and window.
- Application and database effects: error details, unusual queries, changed data.

Test, as a check rather than proof: confirm each source was recording, then correlate them over a window around the burst, for example 15 minutes, as the strategy suggests. Finding no child process or callback does not close the case; if the evidence stays incomplete, record "suspicious requests observed, compromise unconfirmed". Either way, block the source and find out why the endpoint answers malformed input with 500 instead of 400.

</details>

### Question

Our nginx access log shows a burst against our public Node API, all from 203.0.113.45 within two minutes:

```
"GET /api/search?q=1'%20union%20select%20... HTTP/1.1" 500
"GET /api/search?q=..%2F..%2Fetc%2Fpasswd HTTP/1.1" 500
"GET /api/search?q=%24%7Bjndi%3A... HTTP/1.1" 500
```

There are about 40 requests like these, all answered with 500. Was our server compromised?

### Answer

I can't tell from the access log alone: it shows the first steps of an attack chain, not whether any step succeeded. ATT&CK's detection strategy for exploiting public-facing applications gives one detection pattern, correlating four signals on Linux: suspicious requests in the access log, a spike of 5xx errors or WAF blocks, the web server or interpreter (here `node`) starting `sh`, `curl`, `wget` or similar tools or writing a web shell, and an outbound callback. You have the first two. Errors alone show neither success nor failure. A child process or outbound connection would strengthen the evidence. Application or database activity may also show an effect.

To answer, I would need:
- Process events, such as auditd `execve` records, for children of the `node` process around that time.
- Outbound connections from the host or container right after the burst.
- New or changed files in the app's directories.
- Whether process and network telemetry was actually recorded for that host and window.
- Application and database effects: error details, unusual queries, changed data.

Test, as a check rather than proof: confirm each source was recording, then correlate them over a window around the burst, for example 15 minutes, as the strategy suggests. Finding no child process or callback does not close the case; if the evidence stays incomplete, record "suspicious requests observed, compromise unconfirmed". Either way, block the source and find out why the endpoint answers malformed input with 500 instead of 400.

### Claims to check against the source

1. **Claim:** Linux correlation chain
   **Source says:** "Chain: (1) suspicious requests in access logs → (2) spike of 5xx or WAF blocks → (3) web server or interpreter (apache2/nginx/php-fpm/node/python) spawns /bin/sh, curl, wget, socat, or writes webshell → (4) outbound callback."

2. **Claim:** Exploit-like input patterns
   **Source says:** "SuspiciousPatterns: Regex set for exploit-like inputs"

3. **Claim:** Process creation from auditd
   **Source says:** "Process Creation (DC0032) auditd:SYSCALL execve"

4. **Claim:** Correlation window
   **Source says:** "TimeWindow: Correlation horizon between request, error, process spawn, and egress (e.g., 15 minutes)."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The answer treats the access log as evidence of suspicious requests, checks telemetry coverage and application or database effects, and keeps compromise unconfirmed when evidence is incomplete. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/)
```

---

## 4. cyber-dnstunnel-001

**network_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0400 Behavioral Detection of DNS Tunneling and Application Layer Abuse](https://attack.mitre.org/detectionstrategies/DET0400)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 11 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Change what the DNS containment check measures. A client can keep sending queries while the resolver successfully blocks them. Verify that the resolver logs the block and prevents forwarding to the suspect domain. A return to normal client query volume is a separate check after cleanup. [DNS Firewall block actions](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-actions.html)
- What changed: The containment check now measures the resolver: it logs each block and forwards nothing to the suspect domain, while the client may keep sending queries. The return to normal query volume stays in the after-cleanup test, separate from containment.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).
- Links you gave (not checked word for word by Claude): [DNS Firewall block actions](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-actions.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

Yes, act on it now: this matches what ATT&CK's DNS tunneling detection strategy looks for on Linux: a local daemon or script generating outbound DNS queries with long or frequent subdomains, including tools started from cron jobs. Your server shows high volume, long encoded-looking labels and a new cron-started process. Its query rate is far above your other servers, and the labels look random, which the strategy also scores. DNS used this way can carry command-and-control traffic or exfiltrated data, so treat the server as possibly compromised until shown otherwise.

What to do:
- Contain it: isolate the build server from the network, or block the domain with a filtering rule on your resolvers and verify the queries stop. Sending its DNS only to your internal resolver gives visibility, not containment, because the resolver can still forward the queries. Preserve its disk and logs.
- Identify the cron entry, its owner and the binary it runs, and when and how it was added.
- Rotate the credentials the server or the cron job could have read, such as CI tokens and deployment keys stored on it.
- Search other hosts for the same domain and cron entry.

Test, after cleanup: confirm the cron entry and binary are gone, the query rate is back to your baseline, and an alert fires when any host sends long random subdomains at a similar rate.

</details>

### Question

Our DNS logs show one Linux build server sending about 900 queries an hour, every hour for three days, all for subdomains of a domain no one recognizes, such as `mzxw6ytboi4dsnzr.gaxl3wtl.sync-cdn.example` (long, random-looking labels, mostly TXT lookups). The queries come from a process started by a cron job that was added last week. Our other servers make a few dozen lookups an hour. Is this something to act on?

### Answer

Yes, act on it now: this matches what ATT&CK's DNS tunneling detection strategy looks for on Linux: a local daemon or script generating outbound DNS queries with long or frequent subdomains, including tools started from cron jobs. Your server shows high volume, long encoded-looking labels and a new cron-started process. Its query rate is far above your other servers, and the labels look random, which the strategy also scores. DNS used this way can carry command-and-control traffic or exfiltrated data, so treat the server as possibly compromised until shown otherwise.

What to do:
- Contain it: isolate the build server from the network, or block the domain with a filtering rule on your resolvers and verify that the resolver logs each block and forwards nothing to that domain; the server may keep sending queries meanwhile. Sending its DNS only to your internal resolver gives visibility, not containment, because the resolver can still forward the queries. Preserve its disk and logs.
- Identify the cron entry, its owner and the binary it runs, and when and how it was added.
- Rotate the credentials the server or the cron job could have read, such as CI tokens and deployment keys stored on it.
- Search other hosts for the same domain and cron entry.

Test, after cleanup: confirm the cron entry and binary are gone, the query rate is back to your baseline, and an alert fires when any host sends long random subdomains at a similar rate.

### Claims to check against the source

1. **Claim:** Linux DNS tunneling signal
   **Source says:** "Detects local daemons or scripts generating outbound DNS queries with long or frequent subdomains, indicative of DNS tunneling via tools like `iodine`, `dnscat2`, or `dig` from cronjobs"

2. **Claim:** Randomness in labels
   **Source says:** "randomness in DNS labels"

3. **Claim:** Query rate per client
   **Source says:** "QueryRatePerClient: Tunable burst rate per IP per second"

4. **Claim:** Used for command and control
   **Source says:** "used to establish command and control via DNS tunneling"

5. **Claim:** Used for exfiltration or beaconing
   **Source says:** "often used for data exfiltration or beaconing"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Resolver block logs and the absence of forwarding verify the domain block even if the client keeps querying. The later return to baseline is a separate recovery check. [DNS Firewall rule actions](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-actions.html)
```

---

## 5. cyber-dekleak-001

**cryptography / advanced / explanation**  ·  checks: **FLAG**

Source: [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-keymgmt-001, cyber-kmsenvelope-001 (same split group)


- Row 16 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Tie old-key retirement to every backup that still needs it. Restoring one migrated backup proves that copy works. An immutable backup still encrypted under the old DEK needs controlled recovery access until it expires or has a verified replacement. Scope “the old key opens none” to migrated copies, and verify recovery for each retained backup class before retiring its last required key. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html#escrow-and-backup)
- What changed: Old-key retirement is now tied to every backup that still needs it: an immutable backup keeps controlled recovery access to the old key until it expires or has a verified replacement, and the key is retired only after recovery is verified for each retained backup class. "The old key opens none" is scoped to migrated copies. Two quotes added (controlled access for recovery; lost keys mean lost data). The bullet "Stop using the old DEK for new files immediately" was removed to stay within 250 words; the answer still quotes the guide on no longer using compromised keys for new data.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).
- Quote added: "Retain only tightly controlled access needed for recovery or migration of previously protected data." (word for word in the pinned page).
- Quote added: "Data that has been encrypted with lost cryptographic keys will never be recovered." (word for word in the pinned page).
- Links you gave (not checked word for word by Claude): [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html#escrow-and-backup).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

No, the files are not protected again. Re-wrapping changed only the key that protects the DEK; the DEK itself, which encrypts the files, is the same key that leaked. Anyone holding the leaked copy can still decrypt any of those files they can get. That outside copy can't be recalled, and re-encryption can't restore confidentiality to files someone already obtained under the leaked key; treat those as exposed. The Key Management cheat sheet says this directly: re-wrapping stored DEKs under a replacement KEK leaves the DEKs unchanged, and replacing a DEK for existing ciphertext requires re-encrypting the data. It also says to revoke compromised keys promptly and stop using them to protect new data.

Fix it:
- Generate a new DEK and re-encrypt every file the old DEK protected, including copies in backups; keep any backup that must stay as it is under tight control until it expires.
- Verify that you can restore and decrypt with the new DEK before destroying the copies of the old DEK that you control.
- Stop using the old DEK for new files immediately.
- Remove the key from the debug log and its copies, and stop logging key material.
- Follow your compromise-recovery plan: identify all information the key protected and who could have accessed it.

Test: with synthetic keys and files, re-encrypt under a new DEK, then confirm the old DEK opens none of the stored files and a restored backup decrypts with the new one.

</details>

### Question

We use envelope encryption for customer files: one data encryption key (DEK) encrypts the files, and a key-encryption key (KEK) in our KMS wraps the DEK. A plaintext copy of the DEK turned up in a debug log that a contractor had downloaded. We created a new KEK, re-wrapped the DEK under it and disabled the old KEK. Are the files protected again?

### Answer

No, the files are not protected again. Re-wrapping changed only the key that protects the DEK; the DEK itself, which encrypts the files, is the same key that leaked. Anyone holding the leaked copy can still decrypt any of those files they can get. That outside copy can't be recalled, and re-encryption can't restore confidentiality to files someone already obtained under the leaked key; treat those as exposed. The Key Management cheat sheet says this directly: re-wrapping stored DEKs under a replacement KEK leaves the DEKs unchanged, and replacing a DEK for existing ciphertext requires re-encrypting the data. It also says to revoke compromised keys promptly and stop using them to protect new data.

Fix it:
- Generate a new DEK and re-encrypt every file the old DEK protected, including backup copies you can migrate.
- An immutable backup still encrypted under the old DEK needs controlled recovery access to that key until it expires or has a verified replacement. Retire the old key only after verifying recovery for each backup class that still needs it.
- Remove the key from the debug log and its copies, and stop logging key material.
- Follow your compromise-recovery plan: identify all information the key protected and who could have accessed it.

Test: with synthetic keys and files, re-encrypt, then confirm the old DEK opens none of the migrated copies, a restored migrated backup decrypts with the new one, and each retained backup class still restores before its last required key is retired.

### Claims to check against the source

1. **Claim:** Re-wrapping leaves DEKs unchanged; replacing a DEK needs re-encryption
   **Source says:** "To retire a Key Encryption Key (KEK), re-wrap stored Data Encryption Keys (DEKs) under the replacement KEK before destroying the old one. Rewrapping leaves the DEKs unchanged and does not reset their cryptoperiods or usage limits. Replacing a DEK for existing ciphertext requires re-encrypting that data."

2. **Claim:** Revoke compromised keys
   **Source says:** "Revoke compromised keys promptly and stop using them to protect new data."

3. **Claim:** Destroy all copies
   **Source says:** "Destroy all copies of secret and private keys, including backup, archived, escrowed, and memory copies"

4. **Claim:** Compromise-recovery plan
   **Source says:** "A compromise-recovery plan is essential for restoring cryptographic security services in the event of a key compromise."

5. **Claim:** Identify affected information
   **Source says:** "Identification of all information that may be compromised as a result of the incident."

6. **Claim:** Keep only controlled access for recovery
   **Source says:** "Retain only tightly controlled access needed for recovery or migration of previously protected data."

7. **Claim:** Lost keys mean lost data
   **Source says:** "Data that has been encrypted with lost cryptographic keys will never be recovered."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer scopes the old-key test to migrated copies and retains controlled recovery access for immutable backups until expiry or verified replacement. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html#escrow-and-backup)
```
