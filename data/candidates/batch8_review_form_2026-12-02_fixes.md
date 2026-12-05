# Batch 8 review form (12 revisions, 2026-12-02)

**Reviewer: Yassin Lahssini**

> **Superseded (2026-12-03):** rows 2, 7, 10, 11 and 16 are marked `fix` below and now have revision 2. Use `batch8_review_form_2026-12-03_pending12.md` for all 12 pending rows.

Fill in the box under each row, then say in chat that the form is ready. Your answers will be copied, word for word,
into `batch8_web_logs_crypto_fixes_review.md`, and only what you approve will be saved. Keep each answer on the same line.

To approve a row, enter `approve`, three scores from 1 to 5, and a note of at least 20 characters describing what you checked. Approval requires at least 4 on each score.

To request a fix, enter `fix` and describe the specific change. You can leave the scores blank. An empty decision keeps the row pending.

- Draft author: every answer is an AI draft by Claude (revision 1). Every test in the answers is proposed and was not run.
- Already saved, not in this form: your approvals of rows 1, 3, 6, 9, 12, 14, 18 and 20 (`batch8_approval_2026-12-02.md`). Row numbers are the original batch 8 row numbers.
- Labels are unchanged suggestions; the verdict-label decision for batch 8 is separate and still pending.
- Your requests, the first-draft text and sources are in `batch8_web_logs_crypto_fixes_review.md`.

| Row | Example ID | Suggested label | What revision 1 changes |
|---:|---|---|---|
| 2 | `cyber-tenantpool-001` | insecure · yes = problem · yes | Rollout on existing pooled connections; reset or replace connections; test starts from a previously used connection and expects fail-closed |
| 4 | `cyber-cachedeception-001` | insecure · yes = problem · yes | Cross-user exposure stated as a condition (same cache entry served to every user); isolated CDN route with fictitious data |
| 5 | `cyber-corsallow-001` | secure · yes = problem · no | Scoped to websites outside the two allowed origins; `/api/account` checks the session on the actual request; simple credentialed GET as the positive test |
| 7 | `cyber-vendoriframe-001` | secure · yes = problem · no | Messages from the sandboxed frame arrive with origin `null`, so the exact-domain check rejects them; use `event.source`, never trust `null`; one valid message in the test |
| 8 | `cyber-securitytxt-001` | partial · yes = safe · no | Missing `Expires` kept; the gap is now "no security-specific escalation path", not untrained staff |
| 10 | `cyber-exploitchain-001` | not enough info · yes = problem · — | No closing as probing; check telemetry coverage and application or database effects; "suspicious requests observed, compromise unconfirmed" |
| 11 | `cyber-dnstunnel-001` | insecure · yes = problem · yes | Containment (isolation or a verified filtering rule) separated from DNS visibility; scoped rotation; only volume compared; `.example` domain |
| 13 | `cyber-spraying-001` | insecure · yes = problem · yes | Two sign-ins are possible takeovers; spray evidence separated from attribution (device, MFA, session activity, owner) |
| 15 | `cyber-tdeonly-001` | partial · yes = safe · no | TDE and disk encryption protect data at rest; exposure depends on the role's permission and what the app can return; permission checked in the test |
| 16 | `cyber-dekleak-001` | insecure · yes = safe · no | Backups on the old key, verify recovery before destroying controlled copies, outside copy cannot be recalled; synthetic test |
| 17 | `cyber-k8ssecret-001` | insecure · yes = safe · no | Rotation and old-password failure are the immediate controls; history cleanup is a follow-up; a clean scan is not proof |
| 19 | `cyber-antiforgery-001` | not enough info · yes = problem · — | Test separates authentication from antiforgery: authenticated missing-token vs valid-token POSTs, global filter confirmed |

---

## 2. cyber-tenantpool-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Source:** [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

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

Test: start with a connection that previously ran the old session-level `set_config` for tenant A, call a route without tenant context on it and read a tenant table; confirm it fails closed (no rows or an error), never tenant A's data. Repeat with two tenants over reused connections.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Add the rollout step to the test itself. Seed an old pooled connection with tenant A, perform the reset or pool replacement, then borrow a connection through the normal request path and check that a context-free request gets no tenant data. The current test goes straight from seeding the old value to expecting denial. [PostgreSQL SET semantics](https://www.postgresql.org/docs/current/sql-set.html)
```

---

## 4. cyber-cachedeception-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Source:** [Web Cache Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Cache_Security_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our CDN has a rule that caches any URL ending in `.css`, `.js` or `.png` for a day, ignoring the origin's `Cache-Control`. Our app's router sends anything under `/account/` to the account page handler, so `/account/settings/x.css` returns the signed-in user's account page (HTML with their name and address). Could the CDN end up showing one user's account page to other people?

### Answer

Yes, the CDN can store one user's account page and serve it to others. This is web cache deception: a personalized URL made to look like a static asset, so the CDN stores sensitive content. If a signed-in user is tricked into opening `/account/settings/x.css`, your router returns their account page, the CDN sees `.css`, ignores your headers and caches it. Whether other people then see it depends on whether the CDN serves that same cache entry to every user of the URL; if its cache key does not separate users, the next request for that URL gets that user's page. The Web Cache Security cheat sheet lists this rule among its Don'ts: caching every URL with a static-looking extension.

Fix it:
- Base cache eligibility on an allowlist of static routes and the response policy, not on the file extension.
- Make `/account/` routes reject unexpected path segments and static-looking suffixes instead of routing them to the same handler.
- Have the CDN check that the extension matches the response `Content-Type` before caching; stop overriding the origin's `Cache-Control`, and send `no-store` on account pages.
- Purge stored entries under `/account/`; the guide notes that changing a route to `no-store` does not delete old entries.

Test: on an isolated CDN route that uses the production cache policy, sign in as a fictitious test user and request `/account/settings/x.css`, then request it again without cookies and confirm you get an error or the sign-in page, never the account page.

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 5. cyber-corsallow-001

**Version:** revision 1 · **Suggested label:** secure · yes = problem · no · **Source:** [CORS Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/CORS_Security_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our API at `https://api.example.com` serves `/api/account` to our two single-page apps, which use a session cookie. CORS is handled like this:

```javascript
const ALLOWED = new Set(['https://app.example.com', 'https://admin.example.com']);
app.use((req, res, next) => {
  res.append('Vary', 'Origin');
  const origin = req.get('Origin');
  if (ALLOWED.has(origin)) {
    res.set('Access-Control-Allow-Origin', origin);
    res.set('Access-Control-Allow-Credentials', 'true');
  }
  if (req.method === 'OPTIONS') return res.sendStatus(204);
  next();
});
```

`/api/account`, like every other route, checks the session on the actual request. Can a website outside our two allowed origins read a signed-in user's `/api/account` response?

### Answer

No, a website outside those two origins can't read it, from what you show. The CORS Security cheat sheet's central rule is to compare the `Origin` header against a fixed allowlist of full origins and echo it back only on an exact match. Your `Set` holds full origins and `has()` is an exact comparison, so look-alike hosts and `null` get no CORS headers, and the browser will not let their scripts read the response. You send `Vary: Origin`, which the guide asks for whenever the allowed origin depends on the request, so a cache cannot serve one origin's headers to another. You also answer preflights without a session, and `/api/account` checks the session on the actual request: a preflight never carries credentials and is not authorization.

Keep it that way:
- Keep the allowlist in code or configuration, never built from request input.
- Enable credentials only for the routes these apps need, and serve public endpoints separately.
- Remember that an allowed app with an XSS flaw could still read these responses.

Test: from a page on a look-alike origin, and from a sandboxed page that sends `Origin: null`, fetch `/api/account` with credentials and confirm the browser blocks the read; then confirm a simple credentialed GET from `https://app.example.com` still succeeds.

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 7. cyber-vendoriframe-001

**Version:** revision 1 · **Suggested label:** secure · yes = problem · no · **Source:** [Third Party Javascript Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

We embed a vendor's support-chat widget. Instead of putting their script on our pages, we load it in an iframe served from a separate domain we control for third-party content, `widgets.example-static.net`, with `sandbox="allow-scripts allow-forms"` (no `allow-same-origin`). Our page talks to it only through `postMessage`: we check that `event.origin` is exactly that domain and accept only two message types with fixed fields. Our session cookie is `HttpOnly` and scoped to `www.example.com`. Can the vendor's script read our session cookie or the checkout page?

### Answer

No, not with this setup. The Third Party JavaScript Management cheat sheet describes putting vendor JavaScript in an iframe from a different domain, such as a static data host, as a jail: the vendor script has no direct access to the host page's DOM and cookies. The two documents communicate only through `postMessage`. The guide adds that iframes can be secured further with the `sandbox` attribute; leaving out `allow-same-origin` gives the frame an opaque origin, so it shares no storage even with its own domain. One limitation follows: the widget's messages arrive with `event.origin` set to `null`, so your exact-domain check also rejects its legitimate messages. That breaks messaging, not isolation. Don't accept `null` as a sender identity; instead check that `event.source` is your widget frame's window, then accept only the fixed message types.

Keep it that way:
- Never add the vendor's script tag directly to the host page; that would put it back inside your trust boundary.
- Keep the message schema small and validate every field before using it.
- For high-risk pages such as checkout, the guide also suggests a Content Security Policy alongside the sandbox.

Test: from the widget frame's console, try reading `document.cookie` and `parent.document`, then post one expected message type and one unexpected type; confirm the cookie read fails or returns none of your cookies, the parent access throws, and, after the `event.source` change, your page accepts the expected message and ignores the other.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Remove the advice to trust event.source plus message type as sender authentication. event.source identifies the frame’s browsing context, which can survive navigation to another document. For the scenario as written, keep the isolation verdict and say that even a correctly shaped widget message is rejected by the current origin check. That gives the test a clear expected result without introducing a new trust assumption. [HTML web messaging](https://html.spec.whatwg.org/multipage/web-messaging.html) · [WindowProxy and navigation](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy)
```

---

## 8. cyber-securitytxt-001

**Version:** revision 1 · **Suggested label:** partial · yes = safe · no · **Source:** [Vulnerability Disclosure Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

We want security researchers to be able to report problems in our web app. Today we publish `/.well-known/security.txt` containing a single `Contact:` line with our security mailbox. That mailbox is read by our general support team, who file anything that mentions a vulnerability into the normal support queue with a five-day response target. We publish no guidance for researchers. Is our disclosure setup ready?

### Answer

No, it is only partly ready. Publishing security.txt at `/.well-known/` is one of the contact methods the Vulnerability Disclosure cheat sheet recommends, but it says to include at least the required Contact and Expires fields; yours lacks Expires. The bigger gap is what happens next. The guide says frontline staff who monitor the main contact channels should know how to handle security reports and whom to escalate them to; the process you describe has no security-specific escalation path, because reports go into the normal support queue. It also suggests publishing guidelines for researchers, such as PGP keys for encrypted communication, a timeline for initial response and triage, and safe harbor provisions.

Fix it:
- Add an `Expires` field, and consider `Policy` and `Preferred-Languages`.
- Route the mailbox to a named security owner, and give support staff a documented path for escalating security reports to that owner.
- Publish a short policy: scope, response and triage timelines, how to send details securely, and safe harbor terms.
- When a report arrives, acknowledge it, give a triage timeline and keep the reporter updated.

Test: send a test report from an outside account to the contact in security.txt and confirm it reaches the security owner and is acknowledged within your published timeline; check that the file has both required fields.

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 10. cyber-exploitchain-001

**Version:** revision 1 · **Suggested label:** not enough info · yes = problem · — · **Source:** [MITRE ATT&CK DET0080 Exploit Public-Facing Application – multi-signal correlation (request → error → post-exploit process/egress)](https://attack.mitre.org/detectionstrategies/DET0080) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our nginx access log shows a burst against our public Node API, all from 203.0.113.45 within two minutes:

```
"GET /api/search?q=1'%20union%20select%20... HTTP/1.1" 500
"GET /api/search?q=..%2F..%2Fetc%2Fpasswd HTTP/1.1" 500
"GET /api/search?q=%24%7Bjndi%3A... HTTP/1.1" 500
```

There are about 40 requests like these, all answered with 500. Was our server compromised?

### Answer

I can't tell from the access log alone: it shows the first steps of an attack chain, not whether any step succeeded. ATT&CK's detection strategy for exploiting public-facing applications gives one detection pattern, correlating four signals on Linux: suspicious requests in the access log, a spike of 5xx errors or WAF blocks, the web server or interpreter (here `node`) starting `sh`, `curl`, `wget` or similar tools or writing a web shell, and an outbound callback. You have the first two. Errors alone show neither success nor failure; whether anything ran depends on the last two signals.

To answer, I would need:
- Process events, such as auditd `execve` records, for children of the `node` process around that time.
- Outbound connections from the host or container right after the burst.
- New or changed files in the app's directories.
- Whether process and network telemetry was actually recorded for that host and window.
- Application and database effects: error details, unusual queries, changed data.

Test, as a check rather than proof: confirm each source was recording, then correlate them over a window around the burst, for example 15 minutes, as the strategy suggests. Finding no child process or callback does not close the case; if the evidence stays incomplete, record "suspicious requests observed, compromise unconfirmed". Either way, block the source and find out why the endpoint answers malformed input with 500 instead of 400.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace “whether anything ran depends on the last two signals.” Use “A child process or outbound connection would strengthen the evidence. Application or database activity may also show an effect.” This makes the opening consistent with the revised conclusion that compromise remains unconfirmed when evidence is incomplete. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/)
```

---

## 11. cyber-dnstunnel-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Source:** [MITRE ATT&CK DET0400 Behavioral Detection of DNS Tunneling and Application Layer Abuse](https://attack.mitre.org/detectionstrategies/DET0400) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our DNS logs show one Linux build server sending about 900 queries an hour, every hour for three days, all for subdomains of a domain no one recognizes, such as `mzxw6ytboi4dsnzr.gaxl3wtl.sync-cdn.example` (long, random-looking labels, mostly TXT lookups). The queries come from a process started by a cron job that was added last week. Our other servers make a few dozen lookups an hour. Is this something to act on?

### Answer

Yes, act on it now: this matches what ATT&CK's DNS tunneling detection strategy looks for on Linux: a local daemon or script generating outbound DNS queries with long or frequent subdomains, including tools started from cron jobs. Your server shows high volume, long encoded-looking labels and a new cron-started process. Its query rate is far above your other servers, and the labels look random, which the strategy also scores. DNS used this way can carry command-and-control traffic or exfiltrated data, so treat the server as possibly compromised until shown otherwise.

What to do:
- Contain it: isolate the build server from the network, or block the domain with a filtering rule on your resolvers and verify the queries stop. Sending its DNS only to your internal resolver gives visibility, not containment, because the resolver can still forward the queries. Preserve its disk and logs.
- Identify the cron entry, its owner and the binary it runs, and when and how it was added.
- Rotate the credentials the server or the cron job could have read, such as CI tokens and deployment keys stored on it.
- Search other hosts for the same domain and cron entry.

Test, after cleanup: confirm the cron entry and binary are gone, the query rate is back to your baseline, and an alert fires when any host sends long random subdomains at a similar rate.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Change what the DNS containment check measures. A client can keep sending queries while the resolver successfully blocks them. Verify that the resolver logs the block and prevents forwarding to the suspect domain. A return to normal client query volume is a separate check after cleanup. [DNS Firewall block actions](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-actions.html)
```

---

## 13. cyber-spraying-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Source:** [MITRE ATT&CK DET0487 Distributed Password Spraying via Authentication Failures Across Multiple Accounts](https://attack.mitre.org/detectionstrategies/DET0487) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our SaaS app's sign-in log for 02:10 to 02:25 shows 212 failed sign-ins against 187 different accounts, one or two attempts per account, from 14 IP addresses in 198.51.100.0/24 and 203.0.113.0/24. Two of those accounts then signed in successfully from one of the same addresses. Our normal overnight rate is under ten failures. Is this an attack?

### Answer

Yes, this looks like distributed password spraying. ATT&CK's detection strategy describes spraying as a high volume of authentication failures using one password or a small set across many different accounts within a defined time window, and for SaaS applications, failures for dozens of accounts with the same password or login signature. Your log does not show which passwords were tried, but the shape matches: many accounts, one or two tries each, spread over several addresses, in fifteen minutes, against a baseline under ten. The two successes are the urgent part: treat them as possible takeovers. The spray pattern alone doesn't show that the attacker made either sign-in; the shared address is a lead, but the device, the MFA result, what each session did and the account owner's answer decide it.

What to do:
- For the two accounts: as a precaution, revoke their sessions and reset their passwords; then check the device and MFA result of each sign-in, review what each session did, and ask the account owners whether it was them.
- Block or challenge the 14 addresses, and require MFA for the targeted accounts if it is not already on.
- Alert on failures across many accounts from a small set of addresses within a short window, the correlation the strategy uses.

Test: replay a synthetic version of this pattern in staging (failed sign-ins for many test accounts from a few test addresses) and confirm the alert fires within the window.

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 15. cyber-tdeonly-001

**Version:** revision 1 · **Suggested label:** partial · yes = safe · no · **Source:** [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our customer table stores national ID numbers. The database server uses full-disk encryption (LUKS), and we turned on the database's transparent data encryption. An auditor asks whether this protects the ID numbers, including if someone finds a SQL injection flaw in our web app. Does it?

### Answer

No, only against some threats. The Cryptographic Storage cheat sheet lists the levels where encryption can happen (application, database, filesystem and hardware) and says the right layer depends on the threat model. Its example: hardware-level encryption protects against physical theft of the server but gives no protection if an attacker compromises the server remotely. Disk encryption and transparent database encryption work in a similar way: they protect data at rest, such as files and disks taken away from the running system, but the database decrypts automatically for the queries it accepts. A SQL injection runs with your application's database role, so if that role may read the column, an injected query can expose the ID numbers in plain text, as far as the application can return them.

Fix it:
- Fix and prevent SQL injection with parameterized queries; that is the control for that threat.
- Add application-level encryption for the ID numbers, with the keys kept outside the database, since the guide says keys should be stored separately from encrypted data.
- Limit which database accounts and queries can read the column.

Test: in a test copy with fictitious ID numbers, check that the application's database role has permission to read the column, query it as that role and confirm you get plaintext today; after adding application-level encryption, confirm the same query returns only ciphertext.

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 16. cyber-dekleak-001

**Version:** revision 1 · **Suggested label:** insecure · yes = safe · no · **Source:** [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

We use envelope encryption for customer files: one data encryption key (DEK) encrypts the files, and a key-encryption key (KEK) in our KMS wraps the DEK. A plaintext copy of the DEK turned up in a debug log that a contractor had downloaded. We created a new KEK, re-wrapped the DEK under it and disabled the old KEK. Are the files protected again?

### Answer

No, the files are not protected again. Re-wrapping changed only the key that protects the DEK; the DEK itself, which encrypts the files, is the same key that leaked. Anyone holding the leaked copy can still decrypt any of those files they can get. That outside copy can't be recalled, and re-encryption can't restore confidentiality to files someone already obtained under the leaked key; treat those as exposed. The Key Management cheat sheet says this directly: re-wrapping stored DEKs under a replacement KEK leaves the DEKs unchanged, and replacing a DEK for existing ciphertext requires re-encrypting the data. It also says to revoke compromised keys promptly and stop using them to protect new data.

Fix it:
- Generate a new DEK and re-encrypt every file the old DEK protected, including copies in backups; keep any backup that must stay as it is under tight control until it expires.
- Verify that you can restore and decrypt with the new DEK before destroying the copies of the old DEK that you control.
- Stop using the old DEK for new files immediately.
- Remove the key from the debug log and its copies, and stop logging key material.
- Follow your compromise-recovery plan: identify all information the key protected and who could have accessed it.

Test: with synthetic keys and files, re-encrypt under a new DEK, then confirm the old DEK opens none of the stored files and a restored backup decrypts with the new one.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Tie old-key retirement to every backup that still needs it. Restoring one migrated backup proves that copy works. An immutable backup still encrypted under the old DEK needs controlled recovery access until it expires or has a verified replacement. Scope “the old key opens none” to migrated copies, and verify recovery for each retained backup class before retiring its last required key. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html#escrow-and-backup)
```

---

## 17. cyber-k8ssecret-001

**Version:** revision 1 · **Suggested label:** insecure · yes = safe · no · **Source:** [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

We keep our Kubernetes `Secret` manifests, including the production database password, in our private Git repository. The values are base64-encoded, so the team treats them as encrypted. Is this a safe way to store the password?

### Answer

No, base64 is an encoding, not encryption: anyone who can read the repository, its clones or CI caches can decode the password instantly, with no key. The Secrets Management cheat sheet's pattern for keeping secrets in Git is different: commit asymmetrically encrypted secrets, for example with Sealed Secrets, where `kubeseal` encrypts a Kubernetes Secret with the cluster's public key and only an in-cluster controller holds the private key to decrypt it. Its preferred approach keeps runtime secrets out of the pipeline altogether: the deployed service fetches them from a secrets manager using its platform identity.

Fix it:
- Treat the password as exposed: rotate it now and confirm the old password no longer works. These are the immediate controls.
- As a coordinated follow-up, remove the old values from the repository history; how far that reaches depends on clones, caches and retention.
- Store the new one in a secrets manager, or as a `SealedSecret`, and let the cluster or the app fetch it.
- Make sure the cluster's own secret storage is encrypted and its keys are well managed, as the guide asks.

Test: confirm that a connection with the old password fails and that the app connects with the rotated password delivered through the new path. A clean repository scan afterwards helps, but it cannot show that every copy is gone.

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 19. cyber-antiforgery-001

**Version:** revision 1 · **Suggested label:** not enough info · yes = problem · — · **Source:** [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md) · **Sheet:** `batch8_web_logs_crypto_fixes_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 1 applies the requested changes; awaiting his decision.

### Question

Our ASP.NET Core MVC app signs users in with the Identity cookie. This action deletes the signed-in user's account:

```csharp
[Authorize]
public class AccountController : Controller
{
    [HttpPost]
    public async Task<IActionResult> Delete()
    {
        await _users.DeleteAsync(await _users.GetUserAsync(User));
        return RedirectToAction("Goodbye");
    }
}
```

Could another website make a signed-in user's browser delete their account?

### Answer

I can't tell from this controller alone, because the protection that matters is configured elsewhere. Your users authenticate with a cookie the browser sends automatically, so the .NET Security cheat sheet says state-changing actions like this need ASP.NET Core antiforgery validation. For MVC it recommends registering `AutoValidateAntiforgeryTokenAttribute` globally for unsafe HTTP methods; if your startup code does that, this POST is checked even without an attribute on the action. If it doesn't, nothing here validates a token, and a page on another site could submit a form to this action, subject to the cookie's `SameSite` setting.

To answer, I would need:
- Your MVC setup in `Program.cs`, and whether it adds `AutoValidateAntiforgeryTokenAttribute` to the global filters.
- Whether an `IgnoreAntiforgeryToken` attribute applies to this controller or action.
- The Identity cookie's `SameSite` setting.

Test, with a disposable test account: send two POSTs to `/Account/Delete` that both carry its sign-in cookie, for example from an integration-test client, one without an antiforgery token and one with a valid token. Confirm the server treats both as authenticated, that the first fails antiforgery validation and the account remains, and that the second deletes it; check that the global filter, not an attribute added for the test, protects the action. A cross-site browser test alone is inconclusive: the browser may withhold the cookie, and a redirect or status code doesn't show which check failed.

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---
