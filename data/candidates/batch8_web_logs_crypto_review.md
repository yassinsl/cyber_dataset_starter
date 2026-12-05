# Review sheet: batch8_web_logs_crypto.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 8, web, logs and cryptography, 2026-12-02)

- Every answer below is an **AI-generated draft (Claude), pending your review**. Nothing here is approved, and the labels are suggestions.
- **Focus:** web checks of the kind VibeGuard runs on your sites, vulnerability analysis, cryptography, network and sign-in logs, and code-review balance (3 secure, 3 insecure and 1 not-enough-info code review; until now no code review had a not-enough-info verdict).
- **Sources (already collected, no new source):** 15 OWASP cheat sheets and 5 MITRE detection strategies, 20 distinct documents, 14 reused *(corrected 2026-12-02 at Yassin Lahssini's request; the first version said 14 OWASP cheat sheets)*. OWASP pages at commit `7af0ef1b745f1a38ce905c00c5a592d5b3a515a9` (CC BY-SA 4.0) and 5 MITRE ATT&CK v20.1 detection strategies (DET0080, DET0400, DET0196, DET0487, DET0463).
- **Categories:** web_security 7, vulnerability_analysis 4, cryptography 3, network_security 2, identity_security 2, secure_coding 2.
- **Documents:** 20 different documents, none in the held-out set. 6 have no current example (the Abuse Case sheet and the 5 ATT&CK records); 14 already serve one or two examples, and each of these drafts teaches a different point (see "Why this page is reused" in its block). Topics that would have repeated an existing example (WAF-only virtual patch, HSTS, post-quantum TLS, Java XXE, CR/LF log injection) were left out.
- **Quotes:** all 103 quotes under "Claims to check" were found in the pinned record text (95 word for word, 8 only after normalization of links, backticks or quote marks).
- **Checker (`candidates.py check`):** 0 FAIL, 14 FLAG, all "same document as ... (same split group)". Such examples stay in one split group, so they never land on both sides of a train/test split.
- **Held-out check:** 64 questions | drafts sharing a held-out document or key: none | highest 5-gram 0.018, highest text ratio 0.33. Closest current training question: 0.18 (cyber-corsallow-001 vs cyber-cors-001-r2).
- **Openings:** a first build had 10 bare openings ("Yes." / "No.") and one sentence that tripped the password-logging rule; all 11 were rewritten before this sheet (data rule 1).
- **Tests in the answers are proposed.** Claude did not run any of them.
- Suggested verdicts: insecure 8, secure 5, not enough info 4, partial 3.

### Balance projection (hypothetical, not a result)

Only if all 20 are approved as written and their suggested labels are later accepted, the dataset check (`dataset_lint`) over the 130 current examples plus these 20 would give: 130 current + batch 8: 150 examples | FAIL 0 | WARN 0 | verdicts {'insecure': 65, 'partial': 22, 'explanation': 3, 'secure': 40, 'insufficient': 20} (secure 40 of 150 = 27%, not enough info 20 of 150 = 13%).

A correct label must not be changed to improve these numbers.

## 1. cyber-sessionlogout-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Session Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Session_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-session-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: logout that clears only the browser cookie.
- Primary source: [Session Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Session_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `bd0d25b9a419…`). Ctrl+F claim 1: "When a session expires, the web application must take active actions to invalidate the session on both sides, client and server. The latter is the most relevant and mandatory from a security perspective.".

- Why this page is reused (checker flag): `cyber-session-001` covers session fixation (no new session ID at login, PHP); this one covers a logout that leaves the server-side session valid.

- Not backed by a quote (judge this yourself): `req.session.destroy()` is the express-session call (library API, not in the sheet); "report an error instead of success if it fails".
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our Express app stores sessions in Redis with `express-session`. The logout route looks like this:

```javascript
app.post('/logout', (req, res) => {
  res.clearCookie('sid');
  res.redirect('/login');
});
```

If someone copied a user's `sid` cookie before the user logged out, can they still use that session afterwards?

### Answer

Yes, a copied `sid` keeps working after this logout: the route only tells the browser to drop its cookie, while the session record in Redis stays valid until it expires on its own. The Session Management cheat sheet says that when a session ends, the application must invalidate it on both sides, client and server, and that the server side is the part that matters for security. On logout it must take active steps using the session framework's own invalidation functions, and once logout completes, none of that session's IDs may be accepted again.

Fix it:
- Call `req.session.destroy()` and clear the cookie only after the store confirms the deletion; report an error instead of success if it fails.
- Keep server-side idle and absolute timeouts, as the guide asks, so abandoned sessions also end.
- Log session destruction together with the logout event.

Test: sign in, copy the `sid` cookie, log out, then send a request with the copied cookie from another client and confirm it is treated as signed out; check that the session's Redis key is gone.

### Claims to check against the source

1. **Claim:** Invalidate on both sides; server side is mandatory
   **Source says:** "When a session expires, the web application must take active actions to invalidate the session on both sides, client and server. The latter is the most relevant and mandatory from a security perspective."

2. **Claim:** Logout must invalidate the server-side session
   **Source says:** "In order to close and invalidate the session on the server side, it is mandatory for the web application to take active actions when the session expires, or the user actively logs out"

3. **Claim:** No ID accepted after logout
   **Source says:** "none of these IDs may be accepted for authentication or renewal of the terminated session."

4. **Claim:** Idle timeout
   **Source says:** "All sessions should implement an idle or inactivity timeout."

5. **Claim:** Absolute timeout
   **Source says:** "All sessions should implement an absolute timeout, regardless of session activity."

6. **Claim:** Log session destruction
   **Source says:** "it is recommended to record session related events, such as the creation, renewal, and destruction of session IDs"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Clearing the browser cookie leaves the Redis session usable. The proposed check verifies server-side invalidation.
```

---

## 2. cyber-tenantpool-001

**web_security / advanced / code_review**  ·  checks: **FLAG**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-tenantbypass-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: session-level RLS tenant setting on pooled connections.
- Primary source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `539c0e976a10…`). Ctrl+F claim 1: "When an application or connection pool reuses a database session without resetting it, session-scoped tenant state can therefore be inherited by the next request.".

- Why this page is reused (checker flag): `cyber-tenantbypass-001` covers a tenant taken from a request header with a `BYPASSRLS` role; this one covers a tenant setting that leaks across pooled connections.

- Not backed by a quote (judge this yourself): That `false` makes `set_config` session-level (PostgreSQL behavior; the sheet quotes the `true` case); "give routes that need no tenant a database role that cannot read tenant tables".
- Concern: Advanced. It assumes, as stated, that every policy reads `current_setting('app.current_tenant')`.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our multi-tenant API uses PostgreSQL row-level security. The policies on every tenant table compare `tenant_id` with `current_setting('app.current_tenant')`. Each request borrows a connection from our pool, and our middleware runs:

```python
tenant_id = verified_claims["tenant_id"]
conn.execute("SELECT set_config('app.current_tenant', %s, false)", (tenant_id,))
```

The pool does not reset connections when they are returned, and a few internal routes, such as a nightly report endpoint, skip this middleware. Could a request end up running with another tenant's context?

### Answer

Yes, a request can inherit the previous tenant's context. The `false` argument makes this a session-level setting, so it stays on the database connection after the request ends. Your pool hands that connection to the next request without resetting it, and a route that skips the middleware then runs with whatever tenant the previous request set. The Multi-Tenant Security cheat sheet describes exactly this: when a connection pool reuses a database session without resetting it, session-scoped tenant state can be inherited by the next request. Taking the tenant from verified claims rather than a header is a good start; the scope of the setting is the problem.

Fix it:
- Begin a transaction and call `set_config('app.current_tenant', tenant_id, true)`; the guide notes that `true` makes it transaction-local. Run the tenant's queries in that transaction.
- Re-establish the tenant context for every transaction, and fail closed when it is missing instead of running an unscoped query.
- Give routes that need no tenant a database role that cannot read tenant tables.

Test: run a request for tenant A, then, on the same pooled connection, call a route that skips the middleware and read a tenant table; confirm it gets no rows or an error, never tenant A's data. Repeat with two tenants over reused connections.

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

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Cover the rollout on existing pooled connections. A transaction-local tenant setting ends at commit or rollback, and an older session-level value can become visible again. Reset or replace connections carrying old state. The proposed regression check should start with a previously used connection and verify that a route without tenant context fails closed. [PostgreSQL `SET` semantics](https://www.postgresql.org/docs/current/sql-set.html)
```

---

## 3. cyber-headersnginx-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [HTTP Headers Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/HTTP_Headers_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-xxssheader-001, cyber-xxssheader-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: one X-Frame-Options value on every Nginx response, error pages included.
- Primary source: [HTTP Headers Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/HTTP_Headers_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `39b06baa77f0…`). Ctrl+F claim 1: "without the `always` option, the header will only be sent for certain status codes".

- Why this page is reused (checker flag): `cyber-xxssheader-001-r2` covers whether to add the deprecated `X-XSS-Protection` header; this one covers setting framing, nosniff and referrer headers once, in one layer, on all status codes.

- Not backed by a quote (judge this yourself): Nginx `add_header` inheritance across `location` blocks (Nginx behavior, not in the sheet; phrased as a check); the `frame-ancestors 'none'` value.
- Concern: Secure only for the single `server` block described.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our Node app sits behind Nginx and already sends `X-Frame-Options: SAMEORIGIN`. We want every response, including 404 and 500 error pages, to carry exactly one `X-Frame-Options: DENY`, plus `nosniff` and a referrer policy. In our single `server` block (no `location` block adds headers of its own) we have:

```nginx
proxy_hide_header X-Frame-Options;
add_header X-Frame-Options "DENY" always;
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
```

Does this give us what we want?

### Answer

Yes, as described, every response gets exactly one `X-Frame-Options: DENY` and the other two headers. The HTTP Headers cheat sheet points out both traps you avoided. Without `always`, Nginx sends a header only for certain status codes, so error pages could go without it. And when Nginx proxies an app that already sends a security header, `add_header` does not replace it: the response carries both copies, possibly conflicting, such as DENY from Nginx and SAMEORIGIN from the app. The guide's fix is yours: drop the upstream copy with `proxy_hide_header` and set the header in one layer. Your values match its recommendations: `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff` and `Referrer-Policy: strict-origin-when-cross-origin`.

Keep it that way:
- Add `frame-ancestors 'none'` to a Content Security Policy; the guide says CSP frame-ancestors obsoletes X-Frame-Options in supporting browsers.
- If you later put an `add_header` inside a `location` block, check that these headers still apply there.

Test: request a normal page, a missing page and a route that returns 500, and confirm each response has exactly one `X-Frame-Options: DENY` plus the other two headers.

### Claims to check against the source

1. **Claim:** Without always, only some status codes
   **Source says:** "without the `always` option, the header will only be sent for certain status codes"

2. **Claim:** add_header does not replace upstream headers
   **Source says:** "When Nginx proxies an application that already sends security headers, `add_header` does not replace them: the response carries both copies, possibly with conflicting values"

3. **Claim:** One layer, or hide the upstream copy
   **Source says:** "Set each header in one layer only, or drop the upstream copy with `proxy_hide_header`"

4. **Claim:** Recommended X-Frame-Options value
   **Source says:** "`X-Frame-Options: DENY`"

5. **Claim:** Recommended nosniff
   **Source says:** "`X-Content-Type-Options: nosniff`"

6. **Claim:** Recommended referrer policy
   **Source says:** "`Referrer-Policy: strict-origin-when-cross-origin`"

7. **Claim:** frame-ancestors obsoletes X-Frame-Options
   **Source says:** "Content Security Policy (CSP) frame-ancestors directive obsoletes X-Frame-Options for supporting browsers"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: In the stated server block, hiding the upstream frame header prevents a duplicate, and `always` covers error responses.
```

---

## 4. cyber-cachedeception-001

**web_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Web Cache Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Cache_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-webcache-001, cyber-webcache-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: web cache deception through an extension-based CDN rule.
- Primary source: [Web Cache Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Cache_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `58d0f50568b5…`). Ctrl+F claim 1: "A dynamic or personalized URL is made to look like a static asset, causing an intermediary to cache sensitive content.".

- Why this page is reused (checker flag): `cyber-webcache-001-r2` covers `no-cache` on an authenticated response; this one covers caching by file extension and static-looking suffixes on account routes.

- Not backed by a quote (judge this yourself): The walk-through (a user tricked into opening the URL, then anyone fetching it) is reasoning from the quoted definition.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our CDN has a rule that caches any URL ending in `.css`, `.js` or `.png` for a day, ignoring the origin's `Cache-Control`. Our app's router sends anything under `/account/` to the account page handler, so `/account/settings/x.css` returns the signed-in user's account page (HTML with their name and address). Could the CDN end up showing one user's account page to other people?

### Answer

Yes, the CDN can store one user's account page and serve it to others. This is web cache deception: a personalized URL made to look like a static asset, so the CDN stores sensitive content. If a signed-in user is tricked into opening `/account/settings/x.css`, your router returns their account page, the CDN sees `.css`, ignores your headers and caches it, and anyone who then requests the same URL gets that user's page from the cache. The Web Cache Security cheat sheet lists this rule among its Don'ts: caching every URL with a static-looking extension.

Fix it:
- Base cache eligibility on an allowlist of static routes and the response policy, not on the file extension.
- Make `/account/` routes reject unexpected path segments and static-looking suffixes instead of routing them to the same handler.
- Have the CDN check that the extension matches the response `Content-Type` before caching; stop overriding the origin's `Cache-Control`, and send `no-store` on account pages.
- Purge stored entries under `/account/`; the guide notes that changing a route to `no-store` does not delete old entries.

Test: through the production CDN path, sign in as a test user and request `/account/settings/x.css`, then request it again without cookies and confirm you get an error or the sign-in page, never the account page.

### Claims to check against the source

1. **Claim:** Web cache deception
   **Source says:** "A dynamic or personalized URL is made to look like a static asset, causing an intermediary to cache sensitive content."

2. **Claim:** Don't cache by static-looking extension
   **Source says:** "Cache every URL with a static-looking extension."

3. **Claim:** Allowlisted routes, not extensions
   **Source says:** "Base cache eligibility on an allowlisted route and response policy, not only on a file extension."

4. **Claim:** Reject static-looking suffixes
   **Source says:** "Make dynamic routes reject unexpected path segments and static-looking suffixes instead of silently routing them to the same handler."

5. **Claim:** Extension must match Content-Type
   **Source says:** "Verify that the URL extension and response `Content-Type` agree before caching a static asset."

6. **Claim:** Review CDN override rules
   **Source says:** "Review CDN rules that override origin `Cache-Control` headers or cache responses by status code, path pattern, or file extension."

7. **Claim:** no-store does not purge old entries
   **Source says:** "Purge previously stored entries when changing a route to `no-store`; the directive does not delete old entries."

8. **Claim:** Test with suffixes on authenticated routes
   **Source says:** "Append static-looking suffixes and unexpected path segments to authenticated routes and verify that they are rejected and not cached."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the “yes, it could happen” verdict. Cross-user disclosure depends on whether the CDN reuses the same cache entry across users. Replace “anyone … gets that user’s page” with that condition. Propose checking an isolated CDN route with the production cache policy and fictitious data. [OWASP Web Cache Security](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html)
```

---

## 5. cyber-corsallow-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [CORS Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/CORS_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-cors-001, cyber-cors-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: CORS with an exact allowlist, `Vary: Origin` and credentials.
- Primary source: [CORS Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/CORS_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `0a5591adcd49…`). Ctrl+F claim 1: "Compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port), and only echo it back in `Access-Control-Allow-Origin` if it matches exactly.".

- Why this page is reused (checker flag): `cyber-cors-001-r2` covers reflecting any Origin with credentials (insecure); this one is the secure counterpart.

- Not backed by a quote (judge this yourself): "An allowed app with an XSS flaw could still read these responses" (reasoning).
- Concern: Secure for cross-origin reads only; CSRF on cookie-authenticated writes is a separate question the answer does not claim to cover.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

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

Every other route checks the session itself. Can another website read a signed-in user's `/api/account` response?

### Answer

No, not from what you show. The CORS Security cheat sheet's central rule is to compare the `Origin` header against a fixed allowlist of full origins and echo it back only on an exact match. Your `Set` holds full origins and `has()` is an exact comparison, so look-alike hosts and `null` get no CORS headers, and the browser will not let their scripts read the response. You send `Vary: Origin`, which the guide asks for whenever the allowed origin depends on the request, so a cache cannot serve one origin's headers to another. You also answer preflights without a session and authorize the real request: a preflight never carries credentials and is not authorization.

Keep it that way:
- Keep the allowlist in code or configuration, never built from request input.
- Enable credentials only for the routes these apps need, and serve public endpoints separately.
- Remember that an allowed app with an XSS flaw could still read these responses.

Test: from a page on a look-alike origin, and from a sandboxed page that sends `Origin: null`, fetch `/api/account` with credentials and confirm the browser blocks the read; confirm `https://app.example.com` still works.

### Claims to check against the source

1. **Claim:** Exact match against a fixed allowlist
   **Source says:** "Compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port), and only echo it back in `Access-Control-Allow-Origin` if it matches exactly."

2. **Claim:** Don't allow null
   **Source says:** "Don't allow `null`."

3. **Claim:** Why Vary: Origin
   **Source says:** "Without it, a cache can serve a response with one origin's CORS headers to a different origin"

4. **Claim:** Preflight is not authorization
   **Source says:** "Don't treat a preflight as authorization."

5. **Claim:** Preflight carries no credentials
   **Source says:** "A preflight `OPTIONS` request never includes credentials"

6. **Claim:** Credentials only where needed
   **Source says:** "Only enable credentials for endpoints and origins that need them, and keep public, unauthenticated endpoints separate."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Scope the question and answer to a website **outside the two allowed origins**. State explicitly that `/api/account` checks the session on the actual request. Keep the positive test to a simple credentialed GET unless the example also configures the methods and headers needed for a preflighted request. [MDN CORS guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
```

---

## 6. cyber-uuidids-001

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Insecure Direct Object Reference Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-idor-001, cyber-idor-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: switching to UUIDs as an IDOR fix.
- Primary source: [Insecure Direct Object Reference Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `123e1b41a797…`). Ctrl+F claim 1: "It occurs due to missing access control checks, which fail to verify whether a user should be allowed to access specific data.".

- Why this page is reused (checker flag): `cyber-idor-001-r2` covers a Flask endpoint with no owner check; this one covers the belief that unguessable IDs fix IDOR.

- Not backed by a quote (judge this yourself): The corrected query with `ownerId` is an example; "apply the same check to the update and delete routes".
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

After a pentest found that customers could open each other's documents by changing a number in the URL, we switched document IDs to random UUIDv4 values:

```javascript
app.get('/api/documents/:docId', requireLogin, async (req, res) => {
  const doc = await Document.findOne({ publicId: req.params.docId });
  if (!doc) return res.sendStatus(404);
  res.json(doc);
});
```

Document links appear in emails and browser history, and customers sometimes paste them into support tickets. Is the finding fixed?

### Answer

No, the finding is not fixed. The UUIDs make IDs practically impossible to guess, but the cause of the finding, a missing ownership check, is still there: any signed-in user who obtains a document's link can open it. The IDOR Prevention cheat sheet says exactly this: complex identifiers can make guessing practically impossible, but access control checks are still essential, and if attackers obtain URLs for objects they may not see, the application should still block them. Your links travel through email, browser history and support tickets, so obtaining one is realistic.

Fix it:
- Look the document up together with its owner, for example `Document.findOne({ publicId: req.params.docId, ownerId: req.user.id })`, or call a shared authorization check that also covers documents shared on purpose.
- Keep the UUIDs as defense in depth, as the guide suggests.
- Apply the same check to the update and delete routes.

Test: create two test accounts, upload a document as the first, then request its URL signed in as the second and confirm a 404 or 403. The guide asks you to verify this denial whether the identifier is predictable or unguessable.

### Claims to check against the source

1. **Claim:** IDOR is a missing access control check
   **Source says:** "It occurs due to missing access control checks, which fail to verify whether a user should be allowed to access specific data."

2. **Claim:** Complex IDs still need access control
   **Source says:** "In some cases, using more complex identifiers like GUIDs can make it practically impossible for attackers to guess valid values. However, even with complex identifiers, access control checks are essential."

3. **Claim:** Obtained URLs must still be blocked
   **Source says:** "If attackers obtain URLs for unauthorized objects, the application should still block their access attempts."

4. **Claim:** Complex IDs are defense in depth
   **Source says:** "use complex identifiers as a defense-in-depth measure, but remember that access control is crucial even with these identifiers"

5. **Claim:** Test regardless of predictability
   **Source says:** "Verify that the application denies unauthorized access regardless of whether the object identifier is predictable or unguessable."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: An unguessable document ID still needs object-level authorization. Looking up the document within the caller’s permitted set addresses the finding.
```

---

## 7. cyber-vendoriframe-001

**web_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Third Party Javascript Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-sri-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: vendor widget isolated in a sandboxed cross-domain iframe.
- Primary source: [Third Party Javascript Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `b7c64d9af0a9…`). Ctrl+F claim 1: "You can also put vendor JavaScript into an iframe from different domain (e.g. static data host).".

- Why this page is reused (checker flag): `cyber-sri-001` covers Subresource Integrity on a vendor script tag; this one covers isolating the vendor code in an iframe.

- Not backed by a quote (judge this yourself): "Leaving out `allow-same-origin` gives the frame an opaque origin" (HTML sandbox behavior, not in the sheet; the sheet's own example keeps `allow-same-origin` on a different domain).
- Concern: Secure as described; it relies on the separate domain and the strict message checks stated in the question.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

We embed a vendor's support-chat widget. Instead of putting their script on our pages, we load it in an iframe served from a separate domain we control for third-party content, `widgets.example-static.net`, with `sandbox="allow-scripts allow-forms"` (no `allow-same-origin`). Our page talks to it only through `postMessage`: we check that `event.origin` is exactly that domain and accept only two message types with fixed fields. Our session cookie is `HttpOnly` and scoped to `www.example.com`. Can the vendor's script read our session cookie or the checkout page?

### Answer

No, not with this setup. The Third Party JavaScript Management cheat sheet describes putting vendor JavaScript in an iframe from a different domain, such as a static data host, as a jail: the vendor script has no direct access to the host page's DOM and cookies. The two documents communicate only through `postMessage`. The guide adds that iframes can be secured further with the `sandbox` attribute; leaving out `allow-same-origin` gives the frame an opaque origin of its own, so it shares no storage even with its own domain. Checking `event.origin` and accepting only fixed message types keeps the widget from steering your page.

Keep it that way:
- Never add the vendor's script tag directly to the host page; that would put it back inside your trust boundary.
- Keep the message schema small and validate every field before using it.
- For high-risk pages such as checkout, the guide also suggests a Content Security Policy alongside the sandbox.

Test: from the widget frame's console, try reading `document.cookie` and `parent.document`, and post an unexpected message type; confirm the cookie read fails or returns none of your cookies, the parent access throws, and your page ignores the message.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Correct the messaging claim. Without `allow-same-origin`, this frame has an opaque origin, serialized as `null`. The parent’s exact-domain check therefore rejects legitimate widget messages too. The direct cookie and checkout-page isolation verdict still holds. Preserve that isolation, explain the messaging limitation, and include one expected valid message in the proposed test. Do not recommend trusting `null` as a sender identity. [HTML origin serialization](https://html.spec.whatwg.org/multipage/origin.html#ascii-serialisation-of-an-origin) · [HTML web messaging](https://html.spec.whatwg.org/multipage/web-messaging.html)
```

---

## 8. cyber-securitytxt-001

**vulnerability_analysis / beginner / explanation**  ·  checks: **FLAG**

Source: [Vulnerability Disclosure Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-payfirstreport-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: security.txt with Contact only and no escalation path.
- Primary source: [Vulnerability Disclosure Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `bc207ee0655d…`). Ctrl+F claim 1: "At minimum include the required Contact and Expires fields; optional fields such as Preferred-Languages, Canonical, Policy, and Hiring improve routing for ethical researchers.".

- Why this page is reused (checker flag): `cyber-payfirstreport-001` covers a pay-first "report"; this one covers the receiving side: security.txt fields, escalation and researcher guidance.

- Not backed by a quote (judge this yourself): "A five-day general support queue does neither" (judgment).
- Concern: Partial. You may judge it insecure because a required field is missing.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

We want security researchers to be able to report problems in our web app. Today we publish `/.well-known/security.txt` containing a single `Contact:` line with our security mailbox. That mailbox is read by our general support team, who file anything that mentions a vulnerability into the normal support queue with a five-day response target. We publish no guidance for researchers. Is our disclosure setup ready?

### Answer

No, it is only partly ready. Publishing security.txt at `/.well-known/` is one of the contact methods the Vulnerability Disclosure cheat sheet recommends, but it says to include at least the required Contact and Expires fields; yours lacks Expires. The bigger gap is what happens next. The guide says frontline staff who monitor the main contact channels should know how to handle security reports and whom to escalate them to; a five-day general support queue does neither. It also suggests publishing guidelines for researchers, such as PGP keys for encrypted communication, a timeline for initial response and triage, and safe harbor provisions.

Fix it:
- Add an `Expires` field, and consider `Policy` and `Preferred-Languages`.
- Route the mailbox to a named security owner, and train support staff to escalate rather than queue.
- Publish a short policy: scope, response and triage timelines, how to send details securely, and safe harbor terms.
- When a report arrives, acknowledge it, give a triage timeline and keep the reporter updated.

Test: send a test report from an outside account to the contact in security.txt and confirm it reaches the security owner and is acknowledged within your published timeline; check that the file has both required fields.

### Claims to check against the source

1. **Claim:** Required security.txt fields
   **Source says:** "At minimum include the required Contact and Expires fields; optional fields such as Preferred-Languages, Canonical, Policy, and Hiring improve routing for ethical researchers."

2. **Claim:** Frontline staff must know how to escalate
   **Source says:** "It is also important to ensure that frontline staff (such as those who monitor the main contact address, web chat and phone lines) are aware of how to handle reports of security issues, and who to escalate these reports to within the organization."

3. **Claim:** Guideline: PGP keys
   **Source says:** "Providing PGP keys for encrypted communication."

4. **Claim:** Guideline: response timeline
   **Source says:** "Establishing a timeline for an initial response and triage."

5. **Claim:** Guideline: safe harbor
   **Source says:** "Establishing safe harbor provisions."

6. **Claim:** Acknowledge and give a triage timeline
   **Source says:** "Acknowledge the vulnerability details and provide a timeline to carry out triage."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the missing required `Expires` field. Replace the inference that the support staff are untrained with the observable gap: the described process gives no security-specific escalation path. A five-day target alone cannot establish staff training or a standards violation. [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html) · [OWASP Vulnerability Disclosure](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)
```

---

## 9. cyber-abusecase-001

**vulnerability_analysis / intermediate / explanation**  ·  checks: **OK**

Source: [Abuse Case Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Abuse_Case_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: abuse-case workshop turned into acceptance criteria.
- Primary source: [Abuse Case Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Abuse_Case_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `802706d1b73c…`). Ctrl+F claim 1: "The output of the workshop will be a list of attacks (abuse cases) for all business features. All abuse cases will have a risk rating that allows for filtering and prioritization.".

- Not backed by a quote (judge this yourself): "Your workshop is a reasonable way to record that output for developers" (judgment).
- Concern: OWASP marks this sheet historical; the answer says so and points to threat modeling.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

For each feature in a sprint, our team holds a short workshop with a penetration tester, an AppSec engineer, the tech lead and a QA analyst. They list technical and business abuse cases (for our checkout: changing an item's price before ordering, reusing a single-use discount code), give each a unique ID and a risk rating, and either turn it into acceptance criteria on the user story or record why the risk is accepted. Our tests reference those IDs. Is this a sound way to turn attack ideas into requirements?

### Answer

Yes, this follows the Abuse Case cheat sheet closely. It proposes a workshop with a penetration tester, technical leaders and a QA analyst that produces a list of abuse cases for every business feature, each with a risk rating for filtering and prioritization, and each marked as technical or business; your price-change case matches its own business example. It says every abuse case needs a unique identifier for tracking, that the ones selected must become security requirements or user-story acceptance criteria, and that accepted risks get a comment explaining why. Linking tests to the IDs matches its advice to check handling with dedicated security tests.

Keep it that way:
- Note that OWASP now marks this cheat sheet as historical, because abuse cases are rarely used in practice, and points to threat modeling; your workshop is a reasonable way to record that output for developers.
- Keep your list of abuse cases and countermeasures across projects, so later workshops start from it.
- Give pentesters the list of handled abuse cases so they can confirm the countermeasures work.

Test: pick one abuse case, such as the reused discount code, and confirm an automated test tries it and is refused; remove the countermeasure in a branch and confirm the test fails.

### Claims to check against the source

1. **Claim:** Workshop output with risk ratings
   **Source says:** "The output of the workshop will be a list of attacks (abuse cases) for all business features. All abuse cases will have a risk rating that allows for filtering and prioritization."

2. **Claim:** Business abuse case example
   **Source says:** "Business flagged abuse case: Ability to arbitrarily modify the price of an article in an online shop prior to passing an order causing the user to pay a lower amount for the wanted article."

3. **Claim:** Unique identifier per abuse case
   **Source says:** "Each abuse case must have a unique identifier in order to allow tracking throughout the whole project/sprint"

4. **Claim:** Selected abuse cases become requirements
   **Source says:** "the abuse cases selected to be addressed must become security requirements in each feature specification section (waterfall) or User Story acceptance criteria (agile)"

5. **Claim:** Explain accepted risk
   **Source says:** "if risk is accepted then add a comment to explain why"

6. **Claim:** Dedicated security tests
   **Source says:** "Dedicated unit, integration or functional security oriented tests."

7. **Claim:** Historical status
   **Source says:** "Reviewers have identified that abuse cases are rarely used in practice."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer connects abuse cases to requirements, accepted risks, and tests, and identifies the OWASP sheet as historical.
```

---

## 10. cyber-exploitchain-001

**vulnerability_analysis / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0080 Exploit Public-Facing Application – multi-signal correlation (request → error → post-exploit process/egress)](https://attack.mitre.org/detectionstrategies/DET0080)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: burst of exploit-like requests answered with 500.
- Primary source: [MITRE ATT&CK DET0080 Exploit Public-Facing Application – multi-signal correlation (request → error → post-exploit process/egress)](https://attack.mitre.org/detectionstrategies/DET0080) (MITRE ATT&CK v20.1, record `4f7708b95f67…`). Ctrl+F claim 1: "Chain: (1) suspicious requests in access logs → (2) spike of 5xx or WAF blocks → (3) web server or interpreter (apache2/nginx/php-fpm/node/python) spawns /bin/sh, curl, wget, socat, or writes webshell → (4) outbound callback.".

- Not backed by a quote (judge this yourself): "Errors alone show neither success nor failure" (reasoning); "find out why the endpoint answers malformed input with 500 instead of 400".
- Concern: The question's log lines contain truncated attack strings (SQL, path traversal, JNDI) as log content only.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

Our nginx access log shows a burst against our public Node API, all from 203.0.113.45 within two minutes:

```
"GET /api/search?q=1'%20union%20select%20... HTTP/1.1" 500
"GET /api/search?q=..%2F..%2Fetc%2Fpasswd HTTP/1.1" 500
"GET /api/search?q=%24%7Bjndi%3A... HTTP/1.1" 500
```

There are about 40 requests like these, all answered with 500. Was our server compromised?

### Answer

I can't tell from the access log alone: it shows the first steps of an attack chain, not whether any step succeeded. ATT&CK's detection strategy for exploiting public-facing applications correlates four signals on Linux: suspicious requests in the access log, a spike of 5xx errors or WAF blocks, the web server or interpreter (here `node`) starting `sh`, `curl`, `wget` or similar tools or writing a web shell, and an outbound callback. You have the first two. Errors alone show neither success nor failure; whether anything ran depends on the last two signals.

To answer, I would need:
- Process events, such as auditd `execve` records, for children of the `node` process around that time.
- Outbound connections from the host or container right after the burst.
- New or changed files in the app's directories.

Test, as a check rather than proof: correlate those sources over a window around the burst, for example 15 minutes, as the strategy suggests. If none show activity, record it as probing, block the source, and find out why the endpoint answers malformed input with 500 instead of 400.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Remove the instruction to close the incident as probing merely because no child process or outbound connection was found. Check telemetry coverage and application or database effects. If the evidence remains incomplete, record “suspicious requests observed, compromise unconfirmed.” MITRE’s chain is one detection pattern. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/)
```

---

## 11. cyber-dnstunnel-001

**network_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0400 Behavioral Detection of DNS Tunneling and Application Layer Abuse](https://attack.mitre.org/detectionstrategies/DET0400)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: long random DNS subdomains from a new cron job.
- Primary source: [MITRE ATT&CK DET0400 Behavioral Detection of DNS Tunneling and Application Layer Abuse](https://attack.mitre.org/detectionstrategies/DET0400) (MITRE ATT&CK v20.1, record `9d91c014d5f9…`). Ctrl+F claim 1: "Detects local daemons or scripts generating outbound DNS queries with long or frequent subdomains, indicative of DNS tunneling via tools like `iodine`, `dnscat2`, or `dig` from cronjobs".

- Not backed by a quote (judge this yourself): The response steps (isolate, preserve evidence, rotate CI credentials, search other hosts) are standard incident handling, not from this record.
- Concern: The domain and labels are made up; no real indicators.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our DNS logs show one Linux build server sending about 900 queries an hour, every hour for three days, all for subdomains of a domain no one recognizes, such as `mzxw6ytboi4dsnzr.gaxl3wtl.example-cdn.net` (long, random-looking labels, mostly TXT lookups). The queries come from a process started by a cron job that was added last week. Our other servers make a few dozen lookups an hour. Is this something to act on?

### Answer

Yes, act on it now: this matches what ATT&CK's DNS tunneling detection strategy looks for on Linux: a local daemon or script generating outbound DNS queries with long or frequent subdomains, including tools started from cron jobs. Your server shows high volume, long encoded-looking labels and a new cron-started process, and both the randomness of the labels and the query rate per client are far above your other servers. DNS used this way can carry command-and-control traffic or exfiltrated data, so treat the server as possibly compromised until shown otherwise.

What to do:
- Isolate the build server, or at least limit its DNS to your internal resolver, and preserve its disk and logs.
- Identify the cron entry, its owner and the binary it runs, and when and how it was added.
- Rotate credentials stored on or passing through the build server, such as CI tokens and deployment keys.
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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Distinguish DNS visibility from containment. An internal resolver can still forward the suspicious domain. Describe isolation or a verified filtering rule, and scope credential rotation to plausible exposure. Only query volume is explicitly compared with other servers. Use a reserved example domain for the fictitious indicator. [MITRE DET0400](https://attack.mitre.org/detectionstrategies/DET0400/) · [DNS filtering](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall.html) · [IANA example domains](https://www.iana.org/domains/reserved)
```

---

## 12. cyber-domainfront-001

**network_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0196 Domain Fronting Behavior via Mismatched TLS SNI and HTTP Host Headers](https://attack.mitre.org/detectionstrategies/DET0196)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: TLS SNI and HTTP Host mismatch from a command-line tool.
- Primary source: [MITRE ATT&CK DET0196 Domain Fronting Behavior via Mismatched TLS SNI and HTTP Host Headers](https://attack.mitre.org/detectionstrategies/DET0196) (MITRE ATT&CK v20.1, record `de78a984e48a…`). Ctrl+F claim 1: "Suspicious outbound HTTPS connections where the TLS Server Name Indication (SNI) does not match the HTTP Host header, indicating potential use of domain fronting to mask C2 traffic via CDNs.".

- Not backed by a quote (judge this yourself): The triage steps (ask the developer, compare with other sessions) are reasoning.
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

Our TLS-inspecting proxy flagged an HTTPS session from a developer laptop: the TLS SNI was `assets.cdn-provider.example`, but the HTTP `Host` header inside was `api.unknown-tool.example`, which the same CDN also serves. The connection came from a command-line tool. Is this laptop being used for domain fronting to hide malicious traffic?

### Answer

I can't tell from this one session. A TLS Server Name Indication that doesn't match the HTTP Host header is the signal ATT&CK's domain fronting detection strategy looks for, because it can hide command-and-control traffic behind a CDN. But the same strategy treats some mismatch as normal: it asks you to set an acceptable mismatch ratio based on legitimate domain usage, keep an allowlist of known CDN front-end domains, and allow known tools that use a different SNI, for example for API tests.

To answer, I would need:
- Which binary made the connection, with its parent process and command line; the strategy enriches these sessions with process lineage.
- Whether this tool and `api.unknown-tool.example` are known in your environment.
- How often this laptop, and others, show the mismatch compared with your baseline.

Test, for triage: look up the process and command line at that timestamp, ask the developer what the tool is, and check other sessions to the same Host. If the tool is unknown or the destination is unexplained, handle it as a possible compromise of the laptop.

### Claims to check against the source

1. **Claim:** SNI/Host mismatch signal
   **Source says:** "Suspicious outbound HTTPS connections where the TLS Server Name Indication (SNI) does not match the HTTP Host header, indicating potential use of domain fronting to mask C2 traffic via CDNs."

2. **Claim:** Acceptable mismatch ratio
   **Source says:** "SNIHostMismatch: Define acceptable mismatch ratio between SNI and HTTP Host fields based on legitimate domain usage patterns."

3. **Claim:** CDN allowlist
   **Source says:** "CDNAllowList: Whitelist of known safe CDN front-end domains"

4. **Claim:** Known tools with alternate SNI
   **Source says:** "AllowedTools: Environmental tuning for known binaries using alternate SNI for testing (e.g., API tests)."

5. **Claim:** Process lineage
   **Source says:** "ProcessContext: Enrich command-line arguments or parent-child lineage to detect abuse."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The SNI and Host mismatch warrants investigation. The answer checks the tool, destination, and local baseline before attributing malicious intent.
```

---

## 13. cyber-spraying-001

**identity_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0487 Distributed Password Spraying via Authentication Failures Across Multiple Accounts](https://attack.mitre.org/detectionstrategies/DET0487)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: failed sign-ins across many accounts, then two successes.
- Primary source: [MITRE ATT&CK DET0487 Distributed Password Spraying via Authentication Failures Across Multiple Accounts](https://attack.mitre.org/detectionstrategies/DET0487) (MITRE ATT&CK v20.1, record `bc0ce178c1ea…`). Ctrl+F claim 1: "A high volume of authentication failures using a single password (or small set) across many different user accounts within a defined time window".

- Not backed by a quote (judge this yourself): The response steps (revoke sessions, reset passwords, MFA) are standard account-takeover handling, not from this record.
- Concern: Uses documentation IP ranges (198.51.100.0/24, 203.0.113.0/24).
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our SaaS app's sign-in log for 02:10 to 02:25 shows 212 failed sign-ins against 187 different accounts, one or two attempts per account, from 14 IP addresses in 198.51.100.0/24 and 203.0.113.0/24. Two of those accounts then signed in successfully from one of the same addresses. Our normal overnight rate is under ten failures. Is this an attack?

### Answer

Yes, this looks like distributed password spraying. ATT&CK's detection strategy describes spraying as a high volume of authentication failures using one password or a small set across many different accounts within a defined time window, and for SaaS applications, failures for dozens of accounts with the same password or login signature. Your log does not show which passwords were tried, but the shape matches: many accounts, one or two tries each, spread over several addresses, in fifteen minutes, against a baseline under ten. The two successes are the urgent part: treat them as likely account takeovers.

What to do:
- For the two accounts: revoke their sessions, reset their passwords, review what they did after signing in, and tell the account owners.
- Block or challenge the 14 addresses, and require MFA for the targeted accounts if it is not already on.
- Alert on failures across many accounts from a small set of addresses within a short window, the correlation the strategy uses.

Test: replay a synthetic version of this pattern in staging (failed sign-ins for many test accounts from a few test addresses) and confirm the alert fires within the window.

### Claims to check against the source

1. **Claim:** Spraying: failures across many accounts
   **Source says:** "A high volume of authentication failures using a single password (or small set) across many different user accounts within a defined time window"

2. **Claim:** SaaS signal
   **Source says:** "SaaS applications receiving authentication failures for dozens of accounts using same password or login signature"

3. **Claim:** Correlation window
   **Source says:** "TimeWindow: Window over which the correlation is measured (e.g., 10 mins)"

4. **Claim:** Distributed sources
   **Source says:** "IPAggregationWindow: Length of time to observe distributed spray attempts from single source"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the urgent verdict for suspected password spraying. Treat the two successful sign-ins as **possible takeovers**. Check device, MFA result, session activity, and account-owner confirmation. Separate the evidence for the spray from the evidence needed to attribute either successful session. [MITRE DET0487](https://attack.mitre.org/detectionstrategies/DET0487/) · [Microsoft sign-in details](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-in-log-activity-details)
```

---

## 14. cyber-bruteone-001

**identity_security / beginner / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0463 Brute Force Authentication Failures with Multi-Platform Log Correlation](https://attack.mitre.org/detectionstrategies/DET0463)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: seven failures then success for one account.
- Primary source: [MITRE ATT&CK DET0463 Brute Force Authentication Failures with Multi-Platform Log Correlation](https://attack.mitre.org/detectionstrategies/DET0463) (MITRE ATT&CK v20.1, record `469ea945a5ea…`). Ctrl+F claim 1: "Multiple authentication failures for valid or invalid users followed by success from same IP/user".

- Not backed by a quote (judge this yourself): The alternative explanation (a forgotten password) and the triage steps are reasoning.
- Concern: Can't-tell verdict; you may prefer "insecure" if your policy treats any failures-then-success as an incident.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

In our app's sign-in log, one customer account shows 7 failed attempts in 3 minutes, then a successful sign-in, all from the same IP address, in the city where this customer usually signs in. No other account had failures from that address that day. Was this account brute-forced?

### Answer

I can't tell from this alone. ATT&CK's brute-force detection strategy looks for multiple authentication failures followed by a success from the same IP or user, which is what you see. But it relies on tunable thresholds: its examples correlate failures over a window of about 5 to 10 minutes and alert after about 10 to 15 failures, and it also weighs whether the request location fits the user. Seven failures from the customer's usual city, with no other accounts targeted, also fits a person who forgot their password.

To answer, I would need:
- Whether this IP address and device have signed in to this account before.
- What happened after the success: password or email changes, new payment details, data exports.
- Whether the customer confirms they signed in.

Test, for triage: compare this session with the account's earlier sign-ins and recent activity. If anything is unfamiliar, or the customer did not sign in, revoke the session and reset the password. Either way, confirm your alert thresholds would catch a faster, larger burst.

### Claims to check against the source

1. **Claim:** Failures followed by success
   **Source says:** "Multiple authentication failures for valid or invalid users followed by success from same IP/user"

2. **Claim:** Failure threshold example
   **Source says:** "FailureThreshold: Count of failed logons before raising an alert (e.g., 10-15)"

3. **Claim:** Time window example
   **Source says:** "TimeWindow: Adjustable window to correlate failed logons, e.g., 5-10 minutes"

4. **Claim:** Location mismatch
   **Source says:** "GeoAnomaly: Mismatch between user location and request location"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Seven failures followed by success leave the cause uncertain. The cited thresholds are examples, and the device, account activity, and customer confirmation provide better evidence.
```

---

## 15. cyber-tdeonly-001

**cryptography / intermediate / explanation**  ·  checks: **FLAG**

Source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-csprng-001, cyber-ecbcolumn-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: disk and transparent database encryption versus SQL injection.
- Primary source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `e94368a5c785…`). Ctrl+F claim 1: "At the application level.".

- Why this page is reused (checker flag): `cyber-csprng-001` (random tokens) and `cyber-ecbcolumn-001` (ECB mode, key in the same database) use the same sheet; this one covers which encryption layer stops which threat.

- Not backed by a quote (judge this yourself): "Transparent database encryption decrypts automatically for every query it accepts" (general behavior; the sheet's example is hardware-level encryption).
- Concern: Partial. You may judge it insecure for the SQL injection part of the question.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

Our customer table stores national ID numbers. The database server uses full-disk encryption (LUKS), and we turned on the database's transparent data encryption. An auditor asks whether this protects the ID numbers, including if someone finds a SQL injection flaw in our web app. Does it?

### Answer

No, only against some threats. The Cryptographic Storage cheat sheet lists the levels where encryption can happen (application, database, filesystem and hardware) and says the right layer depends on the threat model. Its example: hardware-level encryption protects against physical theft of the server but gives no protection if an attacker compromises the server remotely. Disk encryption and transparent database encryption work in a similar way: they protect files and disks taken away from the running system, but the database decrypts automatically for every query it accepts. A SQL injection runs as your application's database account, so it would read the ID numbers in plain text.

Fix it:
- Fix and prevent SQL injection with parameterized queries; that is the control for that threat.
- Add application-level encryption for the ID numbers, with the keys kept outside the database, since the guide says keys should be stored separately from encrypted data.
- Limit which database accounts and queries can read the column.

Test: in a test copy, query the column as the application's database account and confirm you get plaintext today; after adding application-level encryption, confirm the same query returns only ciphertext.

### Claims to check against the source

1. **Claim:** Application level
   **Source says:** "At the application level."

2. **Claim:** Database level (TDE)
   **Source says:** "At the database level (e.g, SQL Server TDE)"

3. **Claim:** Filesystem level
   **Source says:** "At the filesystem level (e.g, BitLocker or LUKS)"

4. **Claim:** Layer depends on threat model; hardware example
   **Source says:** "Which layer(s) are most appropriate will depend on the threat model. For example, hardware level encryption is effective at protecting against the physical theft of the server, but will provide no protection if an attacker is able to compromise the server remotely."

5. **Claim:** Keys apart from data
   **Source says:** "Where possible, encryption keys should be stored in a separate location from encrypted data."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Qualify “would read the ID numbers in plain text.” Disk encryption and TDE protect data at rest. Exposure through a query depends on the database role’s permission to read the column and what the application can return. Make that permission explicit in the proposed test. [Microsoft TDE documentation](https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption)
```

---

## 16. cyber-dekleak-001

**cryptography / advanced / explanation**  ·  checks: **FLAG**

Source: [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-keymgmt-001, cyber-kmsenvelope-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: leaked data key re-wrapped under a new key-encryption key.
- Primary source: [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `de5d97f88039…`). Ctrl+F claim 1: "To retire a Key Encryption Key (KEK), re-wrap stored Data Encryption Keys (DEKs) under the replacement KEK before destroying the old one. Rewrapping leaves the DEKs unchanged and does not reset their cryptoperiods or usage limits. Replacing a DEK for existing ciphertext requires re-encrypting that data.".

- Why this page is reused (checker flag): `cyber-keymgmt-001` (hard-coded key used for two purposes) and `cyber-kmsenvelope-001` (KMS controls) use the same sheet; this one covers recovery after a leaked DEK.

- Not backed by a quote (judge this yourself): "Remove the key from the debug log and its copies, and stop logging key material".
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

We use envelope encryption for customer files: one data encryption key (DEK) encrypts the files, and a key-encryption key (KEK) in our KMS wraps the DEK. A plaintext copy of the DEK turned up in a debug log that a contractor had downloaded. We created a new KEK, re-wrapped the DEK under it and disabled the old KEK. Are the files protected again?

### Answer

No, the files are not protected again. Re-wrapping changed only the key that protects the DEK; the DEK itself, which encrypts the files, is the same key that leaked. Anyone holding the leaked copy can still decrypt any of those files they can get. The Key Management cheat sheet says this directly: re-wrapping stored DEKs under a replacement KEK leaves the DEKs unchanged, and replacing a DEK for existing ciphertext requires re-encrypting the data. It also says to revoke compromised keys promptly and stop using them to protect new data.

Fix it:
- Generate a new DEK, re-encrypt every file the old DEK protected, then destroy all copies of the old DEK, including backups.
- Stop using the old DEK for new files immediately.
- Remove the key from the debug log and its copies, and stop logging key material.
- Follow your compromise-recovery plan: identify all information the key protected and who could have accessed it.

Test: after re-encryption, in an isolated test using the leaked copy as evidence, try to decrypt a sample of stored files with the old DEK and confirm every attempt fails; confirm new files use only the new DEK.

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

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the new-DEK and re-encryption advice. Address backups still dependent on the old key, verify recovery before retiring controlled key copies, and acknowledge that an outside copy cannot be recalled. Re-encryption cannot restore confidentiality to old ciphertext already obtained with the leaked key. Use synthetic keys and files for the proposed test. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html)
```

---

## 17. cyber-k8ssecret-001

**cryptography / beginner / explanation**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: base64 Kubernetes Secrets committed to Git.
- Primary source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `be7ae947c109…`). Ctrl+F claim 1: "commit asymmetrically encrypted secrets to Git (the GitOps pattern)".

- Why this page is reused (checker flag): `cyber-secretcommit-001` covers a Supabase secret key committed to a public repository; this one covers base64 Secrets versus sealed secrets.

- Not backed by a quote (judge this yourself): "Base64 is an encoding, not encryption" (general fact, not quoted); "remove the old values from the repository and its history".
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

We keep our Kubernetes `Secret` manifests, including the production database password, in our private Git repository. The values are base64-encoded, so the team treats them as encrypted. Is this a safe way to store the password?

### Answer

No, base64 is an encoding, not encryption: anyone who can read the repository, its clones or CI caches can decode the password instantly, with no key. The Secrets Management cheat sheet's pattern for keeping secrets in Git is different: commit asymmetrically encrypted secrets, for example with Sealed Secrets, where `kubeseal` encrypts a Kubernetes Secret with the cluster's public key and only an in-cluster controller holds the private key to decrypt it. Its preferred approach keeps runtime secrets out of the pipeline altogether: the deployed service fetches them from a secrets manager using its platform identity.

Fix it:
- Treat the password as exposed: rotate it now, then remove the old values from the repository and its history.
- Store the new one in a secrets manager, or as a `SealedSecret`, and let the cluster or the app fetch it.
- Make sure the cluster's own secret storage is encrypted and its keys are well managed, as the guide asks.

Test: search the repository and its history for the old value and for base64 strings that decode to credentials, and confirm none remain; confirm the app connects with the rotated password delivered through the new path.

### Claims to check against the source

1. **Claim:** Commit only asymmetrically encrypted secrets
   **Source says:** "commit asymmetrically encrypted secrets to Git (the GitOps pattern)"

2. **Claim:** kubeseal encrypts a Secret
   **Source says:** "the `kubeseal` CLI encrypts a Kubernetes Secret into a `SealedSecret` custom resource"

3. **Claim:** In-cluster controller decrypts
   **Source says:** "The encrypted resource is committed to Git, and an in-cluster Sealed Secrets controller uses its private key to decrypt the resource and create the standard Kubernetes Secret."

4. **Claim:** Keep runtime secrets out of the pipeline
   **Source says:** "The recommended approach avoids passing application runtime secrets through the CI/CD pipeline entirely."

5. **Claim:** Encrypt the orchestrator storage
   **Source says:** "When the orchestrator stores secrets (e.g., Kubernetes Secrets), make sure that the storage backend of the orchestrator is encrypted and you manage the keys well."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Make credential rotation and verification that the old password fails the immediate controls. History cleanup is a coordinated follow-up whose scope depends on clones, caches, and retention. A clean repository scan alone cannot establish that every copy disappeared. [GitHub sensitive-data removal](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) · [Kubernetes Secrets guidance](https://kubernetes.io/docs/concepts/security/secrets-good-practices/)
```

---

## 18. cyber-sqlparam-001

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [SQL Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-sqlorder-001, cyber-sqlorder-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: bound parameters in a node-postgres query.
- Primary source: [SQL Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `49700b629222…`). Ctrl+F claim 1: "use parameterized queries for dynamic data values;".

- Why this page is reused (checker flag): `cyber-sqlorder-001-r2` covers an `ORDER BY` built from user input (insecure); this one is a secure bound-parameter query.

- Not backed by a quote (judge this yourself): node-postgres `$1`/`$2` placeholder behavior (library behavior; the sheet's examples use `?`); "validate `status` against your known statuses".
- Concern: The test string is a harmless probe for your own app.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our order history endpoint runs this query with node-postgres:

```javascript
const { rows } = await pool.query(
  'SELECT id, total, created_at FROM orders WHERE customer_id = $1 AND status = $2 ORDER BY created_at DESC',
  [req.user.id, req.query.status]
);
```

`req.user.id` comes from the verified session, and `status` comes straight from the query string. Can a user inject SQL through `status`?

### Answer

No, a user cannot inject SQL through `status`. Both values go to the database as bound parameters (`$1` and `$2`), separately from the SQL text, so whatever a user puts in `status` is compared as a plain value and cannot change the query's structure. That is the SQL Injection Prevention cheat sheet's primary defense: use parameterized queries for dynamic data values, and never escape untrusted values by hand to build SQL. The parts that can't be parameterized, the column names and sort order, are fixed in your code, which is what the guide asks for when they would otherwise come from users. Taking `customer_id` from the session, not from the request, also keeps each user on their own orders.

Keep it that way:
- If you later let users choose the sort column or direction, map their choice to a fixed allowlist rather than inserting it into the string.
- Validate `status` against your known statuses, so bad input gets a clear 400 instead of an empty result.

Test: call the endpoint with `status` set to a value containing quotes and SQL keywords, such as `paid' OR '1'='1`, and confirm it returns no rows (or a 400 once you validate) and never another customer's orders.

### Claims to check against the source

1. **Claim:** Parameterize dynamic values
   **Source says:** "use parameterized queries for dynamic data values;"

2. **Claim:** Never escape by hand
   **Source says:** "Do not manually escape untrusted values to construct SQL queries. Use parameterized queries instead."

3. **Claim:** Allowlist structural parts
   **Source says:** "for structural parts that cannot be parameterized (table names, column names, sort direction), map user choices to a strict allow-list of fixed, application-owned values."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The fixed SQL text and bound status parameter support the verdict. The security property is that the input cannot alter the query structure.
```

---

## 19. cyber-antiforgery-001

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-identitycookie-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Revision 1 drafted (2026-12-02)** after your fix request recorded in the box below: `batch8_web_logs_crypto_fixes.jsonl`. Review it in `batch8_review_form_2026-12-02_fixes.md`.
- Topic: CSRF protection for a POST action whose global setup is not shown.
- Primary source: [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `f023f014273b…`). Ctrl+F claim 1: "When the browser sends credentials automatically, including cookies and Windows, Basic, or Digest authentication, protect state-changing operations with ASP.NET Core antiforgery validation.".

- Why this page is reused (checker flag): `cyber-identitycookie-001` covers cookie flags, idle timeout and stamp validation; this one covers antiforgery validation for a state-changing action.

- Not backed by a quote (judge this yourself): The dependence on the cookie's `SameSite` setting (general browser behavior, not in the sheet).
- Concern: Can't-tell code review: the first not-enough-info code review in the dataset.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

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

Test: in a test environment, sign in, then from a page on a different origin auto-submit a form that posts to `/Account/Delete` without a token, and confirm it is rejected with 400 and the account still exists.

### Claims to check against the source

1. **Claim:** Cookie auth needs antiforgery validation
   **Source says:** "When the browser sends credentials automatically, including cookies and Windows, Basic, or Digest authentication, protect state-changing operations with ASP.NET Core antiforgery validation."

2. **Claim:** Register the global MVC filter
   **Source says:** "In MVC applications, register `AutoValidateAntiforgeryTokenAttribute` globally for unsafe HTTP methods."

3. **Claim:** Do not ignore antiforgery casually
   **Source says:** "Do not add `IgnoreAntiforgeryToken` merely to make a failing request succeed."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Make the proposed test distinguish authentication from antiforgery validation. A cross-site request can arrive signed out because the browser withheld the cookie. Use a disposable fixture, establish that the request is authenticated, compare missing-token and valid-token cases, and verify the same filter protects the action. A redirect or status code alone is inconclusive. [Microsoft ASP.NET Core antiforgery guidance](https://learn.microsoft.com/en-us/aspnet/core/security/anti-request-forgery)
```

---

## 20. cyber-threatstale-001

**vulnerability_analysis / intermediate / explanation**  ·  checks: **FLAG**

Source: [Threat Modeling Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Threat_Modeling_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-threatmodel-001, cyber-threatmodel-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: threat model not updated after new integrations.
- Primary source: [Threat Modeling Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Threat_Modeling_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `5cbc11f46570…`). Ctrl+F claim 1: "Threat modeling is ideally performed early in the SDLC, such as during the design phase.".

- Why this page is reused (checker flag): `cyber-threatmodel-001-r2` explains what threat modeling is for and its four questions; this one covers keeping a model current.

- Not backed by a quote (judge this yourself): The STRIDE examples for the new flows are suggestions.
- Concern: Partial.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

We threat-modeled our web shop 18 months ago, during design: data-flow diagrams, STRIDE for each component, and a list of mitigations that we tracked to completion. Since then we added card payments through a payment provider's webhooks and a public API for partners. Nobody has opened the threat model since. Does it still cover our system?

### Answer

No, only part of it. The Threat Modeling cheat sheet says threat modeling is ideally done early, as you did, but that it is not something performed once and never again: a threat model should be maintained, updated and refined alongside the system. Your model still describes the original components, but the two biggest changes since, payment webhooks and a public partner API, add external entities, data flows and trust boundaries it has never examined. The guide also asks you to keep mitigation decisions current as the system changes.

Fix it:
- Update the data-flow diagrams with the payment provider, the webhook endpoint and the partner API clients.
- Apply STRIDE to the new flows, for example spoofed webhook calls, tampered payment events and partners reading other partners' data.
- Turn agreed mitigations into security requirements, and record why any remaining risk is accepted.
- Add a threat-model review to the design of every significant new feature.

Test: check that each new flow in the updated diagram has at least one listed threat with a mitigation or an accepted-risk decision, and that the next significant feature gets a review before release.

### Claims to check against the source

1. **Claim:** Ideally early in the SDLC
   **Source says:** "Threat modeling is ideally performed early in the SDLC, such as during the design phase."

2. **Claim:** Not a one-time activity
   **Source says:** "Moreover, it is not something that is performed once and never again. A threat model is something that should be maintained, updated and refined alongside the system."

3. **Claim:** Mitigations become requirements
   **Source says:** "Document each threat's response and turn agreed mitigations into actionable security requirements."

4. **Claim:** Record accepted risk
   **Source says:** "Record how the team will implement each mitigation and why it accepts any remaining risk."

5. **Claim:** Keep decisions current
   **Source says:** "Keep these decisions current as the system changes"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The original threat model covers earlier flows. The new webhooks and partner API introduce trust boundaries that need review.
```
