# Review sheet: safe_twins_2026-12-05.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-nextprefix-002-safe

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Unvalidated Redirects and Forwards Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-redirect-001, cyber-nextprefix-001 (same split group)

### Question

After login we send users back to the page they came from:

```javascript
const raw = req.query.next;
let target = '/';
if (typeof raw === 'string') {
  try {
    const url = new URL(raw, 'https://app.example.com');
    if (url.protocol === 'https:' && url.origin === 'https://app.example.com' &&
        !url.username && !url.password) {
      target = url.href;
    }
  } catch {
    // malformed input: keep '/'
  }
}
return res.redirect(target);
```

Does this stop the login page from sending users to other sites?

### Answer

Yes, because it compares the parsed origin, not the raw text. `new URL(raw, 'https://app.example.com')` reads the input the way a browser would, and the redirect happens only when the result's origin (scheme, host and port together) is exactly `https://app.example.com`. That is what the Unvalidated Redirects and Forwards cheat sheet asks for. A look-alike host such as `https://app.example.com.evil.example/`, a URL with your host name before an `@`, `//evil.example` and `/\evil.example` all parse to another origin, so they land on `/`. So do a repeated `next` parameter, which is not a string, and a value that fails to parse. A user name or password in the URL is refused, and the redirect uses the checked `url.href`, not the raw input.

Keep it as it is. A prefix check, a regular expression on the raw string or a list of blocked domains would not make it safer; the guide says not to use raw prefix or suffix matching. It would become unsafe if someone later redirects to `raw` instead of `url.href`, loosens the origin comparison to `startsWith` or `endsWith`, or adds a destination without its own exact-origin entry. Whether this user may open a local path is still up to that page's own access check.

Test: log in with `next` set to `https://app.example.com.evil.example/`, to a URL with your host name before an `@`, to `//evil.example`, to `/\evil.example`, to `https://[` and to `/account`; confirm only `/account` is followed and the others land on `/`. Keep them as regression tests.

### Claims to check against the source

1. **Claim:** No raw prefix matching
   **Source says:** "Do not use raw prefix or suffix matching"

2. **Claim:** Compare parsed parts to an allowlist
   **Source says:** "Compare the parsed scheme, canonical host, and effective port against an explicit allowlist"

3. **Claim:** Reject userinfo; use the validated URL
   **Source says:** "Reject userinfo and ambiguous input, and redirect using the validated URL rather than transforming it afterward."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 2. cyber-anonread-002-safe

**identity_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 e50606a28f7043a2ab7e55a54e9c61d00081d4f50b995d7055f8df2ccae7c765)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-anonread-001, cyber-anonrestrict-001 (same split group)

### Question

We turned on anonymous sign-ins so visitors can try our app as guests. Our `orders` table has RLS, `authenticated` has the `select` grant on it, and these are its read policies, meant for customers. Is there a problem?

```sql
create policy "Customers read their own orders"
on public.orders for select
to authenticated
using ( (select auth.uid()) = user_id );

create policy "Guests cannot read orders"
on public.orders as restrictive for select
to authenticated
using ( (select (auth.jwt()->>'is_anonymous')::boolean) is false );
```

### Answer

No, these policies keep guests out and limit each customer to their own orders. The deciding detail is the second policy. Supabase's guide on restricting anonymous access says an anonymous user uses the `authenticated` role, like a permanent user, so `to authenticated` alone cannot tell guests apart; the `is_anonymous` claim does. Because that policy is `as restrictive`, a row is returned only if it also passes the claim check, and the guide says to make the anonymous-user check restrictive so other policies can't bypass it. The first, permissive policy supplies the rows: only those whose `user_id` is the caller. A visitor with no session uses `anon` and matches neither.

Keep both. Filtering guests again in the app, or adding policies for `anon`, would add nothing the database doesn't already refuse. It would become unsafe if the second policy were made permissive, because Postgres would then combine it with the first using OR and every permanent customer could read every order, or if someone added another permissive policy with `using ( true )`. A guest who links an email is still treated as anonymous until their session refreshes, so expect them to see no orders until then.

Test: on a local copy, sign in anonymously and confirm the query returns no orders; sign in as two test customers and confirm each sees only their own; signed out, confirm nothing is returned.

### Claims to check against the source

1. **Claim:** Anonymous users use the authenticated role
   **Source says:** "An anonymous user uses the `authenticated` role, like a permanent user."

2. **Claim:** Make the anonymous check restrictive
   **Source says:** "Make the anonymous-user check a restrictive policy so other policies can't bypass it."

3. **Claim:** Restrictive alone allows nothing
   **Source says:** "A restrictive policy on its own allows nothing."

4. **Claim:** Linked guests stay anonymous until refresh
   **Source says:** "a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 3. cyber-cipin-002-safe

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: same document as cyber-cipin-001 (same split group)

### Question

Our build workflow looks like this, and requirements.txt pins every package, including transitive dependencies, to an exact version with a hash. Is there a supply-chain problem?

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3f1a9c0e5b7d2f4a6c8e0b1d3f5a7c9e1b2d4f6a  # v4
      - uses: some-org/setup-tool@8e2c4a6f0b1d3e5a7c9f1b3d5e7a9c0e2f4b6d8a
      - run: pip install --require-hashes -r requirements.txt
      - run: make release
```

### Answer

No, both kinds of dependency are locked, so each build gets the same code. ATT&CK's Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to specific versions rather than pulling the latest version on build, and that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. Each `uses:` line names a full commit SHA, which identifies fixed content, while a tag or branch can be moved. With `--require-hashes`, pip installs only the exact versions in `requirements.txt` and refuses any package without a matching hash, including a dependency missing from the list.

Keep it. Going back to readable tags such as `@v4`, or adding `--upgrade` to get fixes sooner, would undo the protection; take updates through reviewed pull requests that change the pinned SHA or the locked versions and hashes. It would become unsafe if someone adds an action without a SHA, a second `pip install` without the lock file, or edits a pin without review. Pinning fixes what you run, not whether it is trustworthy, so review each update before it lands.

Test: on a lab runner, change one hash in `requirements.txt` and confirm the install fails; confirm the action commits in the run log match the pinned SHAs.

### Claims to check against the source

1. **Claim:** M1013 is Application Developer Guidance
   **Source says:** "Application Developer Guidance"

2. **Claim:** Lock dependencies to specific versions
   **Source says:** "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build."

3. **Claim:** Pin GitHub Actions to a commit hash
   **Source says:** "GitHub Actions may be pinned to a specific commit hash rather than a tag or branch."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 4. cyber-clobberwidget-002-safe

**web_security / advanced / code_review**  ·  checks: **FLAG**

Source: [DOM Clobbering Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: question 70% similar to cyber-clobberwidget-001
- FLAG: same document as cyber-clobberwidget-001 (same split group)

### Question

Our community pages let members post formatted text. We run every post through DOMPurify with its default settings before inserting it, so `<script>` tags and event handlers never survive. On the same pages, our own code loads a widget:

```javascript
const WIDGET_URL = '/js/widget.js';
const s = document.createElement('script');
s.src = WIDGET_URL;
document.body.appendChild(s);
```

Can a member's post still change which script this page loads?

### Answer

No, a post can't steer this loader, because it no longer reads anything a post can define. Clobbering works through named elements: the DOM Clobbering Prevention cheat sheet explains that injected markup with `id` or `name` attributes can change a variable the page relies on through named property access, such as `window.widgetConfig`. Here the URL is a `const` in your own code, and the cheat sheet says that declaring variables with `var`, `let` or `const` prevents clobbering of the variable. The other names the loader uses, `document.createElement` and `document.body`, are built-ins, and DOMPurify by default removes clobbering collisions with built-in APIs and properties.

Keep it. A `typeof window.widgetConfig` check or freezing `window` would add nothing; the guide says not to rely on freezing `window` against clobbering. It would become unsafe if the URL moves back onto `window` or `document`, if the loader starts reading other page globals or DOM attributes, or if some posts skip the sanitizer. A Content Security Policy that lists your script sources still helps as a second layer.

Test: render a page whose post contains `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>` and confirm the browser requests only `/js/widget.js`.

### Claims to check against the source

1. **Claim:** Injected markup can change variables
   **Source says:** "If attackers are able to inject (non-script) HTML markup in the DOM tree, it can change the value of a variable that the web application relies on due to named property accesses"

2. **Claim:** Declared variables are not clobbered
   **Source says:** "always use a variable declarator like `var`, `let` or `const`, which prevents clobbering of the variable."

3. **Claim:** DOMPurify default covers built-ins
   **Source says:** "By default, DOMPurify removes all clobbering collisions with built-in APIs and properties"

4. **Claim:** Freezing window does not help
   **Source says:** "Do not rely on freezing `window`, `document`, or DOM elements to prevent named-property clobbering."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 5. cyber-cors-002-safe

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [CORS Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/CORS_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-cors-001, cyber-cors-001-r2, cyber-corsallow-001 (same split group)

### Question

Our Node.js API serves `/api/account` to a single-page app at `https://app.example.com`. Users log in with a session cookie. To make CORS work, a developer added this middleware:

```javascript
const allowedOrigins = new Set(['https://app.example.com']);

app.use((req, res, next) => {
  const origin = req.headers.origin;
  if (origin && allowedOrigins.has(origin)) {
    res.setHeader('Access-Control-Allow-Origin', origin);
    res.setHeader('Access-Control-Allow-Credentials', 'true');
  }
  res.append('Vary', 'Origin');
  next();
});
```

Does this middleware create a security problem? If so, what should change?

### Answer

No, this middleware grants cross-origin reads only to your own app. The deciding detail is the exact `Set` lookup: `Access-Control-Allow-Origin` and `Access-Control-Allow-Credentials` are sent only when `Origin` equals `https://app.example.com`, scheme, host and port included. The CORS Security cheat sheet asks for exactly this: compare the `Origin` request header against a fixed allowlist of full origins and only echo it back if it matches exactly. `null`, look-alike hosts such as `https://app.example.com.evil.example` and plain `http://` all fail the lookup and get no CORS headers. `Vary: Origin` stops a cache from serving one origin's headers to another.

Keep it. Replacing the `Set` with a regular expression, an `endsWith('example.com')` test or the `cors` package's `origin: true` would weaken it; the guide notes that `origin: true` reflects any request origin. It would become unsafe if the allowlist were built from request data or grew to include origins you don't control. CORS is not access control: `/api/account` must still authenticate and authorize every request, and cross-site request forgery needs its own defences.

Test: send `Origin: https://attacker.example.net`, `Origin: null` and `Origin: http://app.example.com` and confirm no `Access-Control-Allow-Origin` comes back; send `Origin: https://app.example.com` and confirm it is echoed with credentials and `Vary: Origin`.

### Claims to check against the source

1. **Claim:** Exact match against a fixed allowlist
   **Source says:** "Compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port), and only echo it back in `Access-Control-Allow-Origin` if it matches exactly."

2. **Claim:** Don't allow null
   **Source says:** "Don't allow `null`."

3. **Claim:** origin: true reflects any origin
   **Source says:** "Express `cors`: `origin: true` reflects any request origin."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 6. cyber-dockerenv-002-safe

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001, cyber-dockerenv-001 (same split group)

### Question

Our Dockerfile builds the app image like this, and CI pushes the image to our registry:

```dockerfile
# syntax=docker/dockerfile:1
RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci
# DB_PASS is not set in the image: the orchestrator mounts it from our secret manager at run time
```

Is this an acceptable way to handle these secrets?

### Answer

Yes, neither secret becomes part of the image. The npm token reaches the build as a BuildKit secret mount: Docker makes the file available at `/root/.npmrc` only while that `RUN` step runs and does not store it in a layer, the image configuration or the build history. `DB_PASS` is no longer in the Dockerfile at all. The Secrets Management cheat sheet says secrets should never be hardcoded using Docker `ENV` or `ARG`, because they can leak with the container definitions, and that secret mounts should be mounted in by the orchestrator, never built in.

Keep it. Copying `.npmrc` into the image and deleting it in a later step, or passing the token as a build argument, would bring the leak back, even with `rm` afterwards. It would become unsafe if someone adds `ENV DB_PASS=...` or `ARG NPM_TOKEN` for convenience, or if a build step prints the mounted file. Keep the CI secret available only to the build job.

Test: build with disposable marker values for both secrets, then search `docker inspect`, `docker history --no-trunc`, any provenance attestations and the build log for the markers; none should appear. Start a container and confirm the app reads the database password from the mounted file.

### Claims to check against the source

1. **Claim:** Never hardcode secrets with ENV or ARG
   **Source says:** "secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions."

2. **Claim:** Mounts come from the orchestrator
   **Source says:** "Ensure that these mounts are mounted in by the orchestrator and never built-in, as this will leak the secret with the container definition."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 7. cyber-settimeouthash-002-safe

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [DOM based XSS Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-domxss-001, cyber-settimeouthash-001 (same split group)

### Question

Our onboarding page lets marketing links open a tour step, for example `https://app.example.com/welcome#showTour()`. The page runs this on load:

```javascript
const steps = new Map([['tour', showTour], ['showTour()', showTour]]);
const fn = steps.get(decodeURIComponent(location.hash.slice(1)));
if (fn) setTimeout(fn, 300);
```

Could someone abuse this link format?

### Answer

No, the hash can only choose between functions you wrote. The deciding detail is that `setTimeout` now receives a function from your own `Map`, never a string. The DOM based XSS Prevention cheat sheet warns that `setTimeout`, `setInterval` and `Function` interpret strings as code, and its primary recommendation is to avoid including untrusted data in that context. Here the hash is only a lookup key: `#tour` and the old `#showTour()` links start the tour, and any other value finds nothing, so nothing runs.

Keep it, including the `Map`: a plain object would also find inherited names such as `constructor`. Encoding or filtering the hash first would add nothing, since no text from the URL is executed. It would become unsafe if someone adds a fallback that passes unknown values to `setTimeout`, builds the function name from the hash, for example `window[step]`, or passes a string to `setTimeout`, `setInterval`, `Function` or `eval` elsewhere. A Content Security Policy without `'unsafe-eval'` remains a useful second layer.

Test: open `/welcome#tour` and `/welcome#showTour()` and confirm the tour starts; open `/welcome#console.log(document.domain)` and `/welcome#constructor` and confirm nothing runs.

### Claims to check against the source

1. **Claim:** setTimeout and similar run strings as code
   **Source says:** "Other JavaScript methods that interpret strings as code, such as `setTimeout`, `setInterval`, and `Function`, have the same risk."

2. **Claim:** Avoid untrusted data in JavaScript code
   **Source says:** "the primary recommendation is to avoid including untrusted data in this context."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 8. cyber-storagefolder-002-safe

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: question 69% similar to cyber-storagefolder-001
- FLAG: same document as cyber-publicbucket-001, cyber-storagefolder-001 (same split group)

### Question

Our Supabase app lets each signed-in user upload private documents to the `docs` bucket. We created these two policies:

```sql
create policy "uploads" on storage.objects for insert to authenticated
with check (bucket_id = 'docs' and (storage.foldername(name))[1] = (select auth.jwt()->>'sub'));

create policy "reads" on storage.objects for select to authenticated
using (bucket_id = 'docs' and (select auth.jwt()->>'sub') = owner_id);
```

Do these keep each user's documents visible only to that user?

### Answer

Yes, each user can upload only into a folder named with their own user ID and can read only files they own. The deciding details are the two `(select auth.jwt()->>'sub')` comparisons. Supabase's storage access-control guide uses `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')` for per-user folders and `(select auth.jwt()->>'sub') = owner_id` to let a user access only files they own. Policies on `storage.objects` control every file operation, including listing and download, so another signed-in user's listing omits the file and their download fails.

Keep both, and keep `docs` a private bucket. Adding a folder-name test to the read policy would add nothing, because ownership already decides. It would become unsafe if the bucket were made public, since a download through the public URL of a public bucket skips the policy check, if the read policy went back to a shared folder name, or if your server handed out signed URLs without checking the requester, because a signed URL is not checked again when used.

Test: upload as A and confirm A can list and download the file. As B, confirm the listing omits it and the download fails. Signed out, confirm the public URL does not return the file.

### Claims to check against the source

1. **Claim:** Per-user folder condition
   **Source says:** "(storage.foldername(name))[1] = (select auth.jwt()->>'sub')"

2. **Claim:** Owner-only access
   **Source says:** "(select auth.jwt()->>'sub') = owner_id"

3. **Claim:** Policies cover every file operation
   **Source says:** "Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs."

4. **Claim:** Two cases skip the policy check
   **Source says:** "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 9. cyber-tenantcache-002-safe

**vulnerability_analysis / intermediate / code_review**  ·  checks: **FLAG**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: question 87% similar to cyber-tenantcache-001
- FLAG: same document as cyber-tenantbypass-001, cyber-tenantpool-001, cyber-tenantcache-001 (same split group)

### Question

Our multi-tenant SaaS caches report summaries in Redis:

```python
key = f"tenant:{tenant_id}:report:{report_id}:summary"
summary = redis.get(key)
if summary is None:
    summary = build_summary(tenant_id, report_id)
    redis.set(key, summary, ex=300)
return summary
```

Report IDs are numbered per tenant, so every tenant has a report 1, 2, 3 and so on. The endpoint checks that the user belongs to `tenant_id` before this code runs. Is this cache safe across tenants?

### Answer

Yes, each tenant gets its own cache entries. The deciding detail is the key: `tenant:{tenant_id}:report:{report_id}:summary` includes the tenant, so tenant A's report 1 and tenant B's report 1 are stored under different keys, and the value is built from that same `tenant_id`. The Multi-Tenant Security cheat sheet asks for exactly this: include the tenant identifier in every cache key whose value or authorization varies by tenant. Your membership check runs before the cache read, which the guide also expects, since cache-key separation does not replace authorization.

Keep it. Hashing the key or moving to a separate Redis database per tenant would not add isolation here; the guide reserves separate cache instances for tenants that require stronger physical isolation. It would become unsafe if `tenant_id` came from anything other than the checked value, if another code path cached summaries by `report_id` alone, or if summaries started to differ by role within a tenant, which needs a key scoped to the role or user as well.

Test: with two tenants that both have report 1, load A's summary, then B's, and confirm each sees its own data; repeat in the opposite order.

### Claims to check against the source

1. **Claim:** Tenant ID in every tenant-varying cache key
   **Source says:** "Include the tenant identifier in every cache key whose value or authorization varies by tenant."

2. **Claim:** Key separation does not replace authorization
   **Source says:** "Authorize the request before reading a protected cached value; cache-key separation does not replace authorization."

3. **Claim:** Separate instances for stronger isolation
   **Source says:** "Use separate cache instances for tenants that require stronger physical isolation."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 10. cyber-tlsinspect-002-safe

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: same document as cyber-tlsinspect-001 (same split group)

### Question

Our new proxy decrypts outbound HTTPS except banking and health sites, and re-encrypts it with certificates from our internal inspection CA, whose public certificate is installed on every managed staff laptop, so staff see no certificate warning. The proxy refuses sites whose own certificate is invalid, and only managed laptops can use it. Is this a sound way to run TLS inspection?

### Answer

Yes, this follows ATT&CK's SSL/TLS Inspection mitigation (M1020) on the points that matter. The deciding detail is the certificate: the proxy re-encrypts with certificates from your internal CA, and the laptops trust that CA, which is what M1020 means by using trusted internal or third-party certificates for re-encryption after inspection. Staff see no warning, so a warning they do see still means something. Banking and health sites are not decrypted, in line with M1020's advice to avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites. Because a laptop sees only the proxy's certificate, the proxy's refusal of invalid site certificates is what keeps that check alive.

Keep it, and protect the CA's private signing key. Adding a second inspection CA or installing the CA on personal devices would widen trust, not improve inspection. It would become unsafe if the proxy started accepting invalid site certificates, if staff were told to click through warnings again, or if the exclusion list shrank without review.

Test: on a managed lab laptop, confirm a normal site loads without a warning and a test banking site is not decrypted; open a lab site with an expired certificate and confirm the proxy refuses it.

### Claims to check against the source

1. **Claim:** M1020 is SSL/TLS Inspection
   **Source says:** "SSL/TLS Inspection"

2. **Claim:** Use trusted certificates for re-encryption
   **Source says:** "Use trusted internal or third-party certificates for traffic re-encryption after inspection."

3. **Claim:** Avoid decrypting sensitive traffic
   **Source says:** "Avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 11. cyber-setuidvim-002-safe

**linux_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [MITRE ATT&CK M1028 Operating System Configuration](https://attack.mitre.org/mitigations/M1028)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: same document as cyber-setuidvim-001 (same split group)

### Question

Our admins edit root-owned configuration files with `sudoedit`, which our sudoers file allows each admin only for the files they manage, and the sudoers file leaves `timestamp_type` at its default, `tty`, so each terminal asks for the password separately. Is this in line with ATT&CK's Operating System Configuration guidance?

### Answer

Yes, both settings follow it. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. With `sudoedit`, no editor carries the setuid bit: sudo copies the file, the admin edits the copy with their own privileges, and sudo writes it back. A shell escape from the editor therefore runs as the admin, not as root, and the sudoers rule limits which files each admin may change.

The sudo setting matches the other point. M1028 says keeping the sudo tty_tickets setting enabled prevents leakage across tty sessions; `timestamp_type=tty`, which replaced it, keeps a separate time stamp for each terminal.

Keep it. Adding a setuid-root editor for speed, or a broad rule such as `sudoedit /etc/*`, would undo it. It would become unsafe if someone set `timestamp_type=global` or granted `sudo vim` instead of `sudoedit`, because vim would then run as root.

Test: as an admin, edit an allowed file with `sudoedit` and confirm the change is saved; try a file outside the rule and confirm it is refused; open a second terminal and confirm sudo asks for the password again.

### Claims to check against the source

1. **Claim:** M1028 is Operating System Configuration
   **Source says:** "Operating System Configuration"

2. **Claim:** No setuid on programs with shell escapes
   **Source says:** "Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised."

3. **Claim:** Minimize setuid programs
   **Source says:** "Additionally, the number of programs with setuid or setgid bits set should be minimized across a system."

4. **Claim:** tty_tickets prevents leakage across ttys
   **Source says:** "Ensuring that the sudo tty_tickets setting is enabled will prevent this leakage across tty sessions."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 12. cyber-screenfailopen-002-safe

**ai_security / beginner / explanation**  ·  checks: **FLAG**

Source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-screenfailopen-001, cyber-agentpay-001 (same split group)

### Question

Our shopping agent pays suppliers on behalf of customers. Before each payment it calls a sanctions-screening API. To keep checkout fast, if that API times out after two seconds, the agent logs a warning, holds the payment and retries the screening in the background; the payment is sent only after a completed screen clears it, and the customer sees it as pending. Is that an acceptable way to handle screening outages?

### Answer

Yes, a timeout now leads to a held payment, not a released one. The cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold transaction execution while the required assessment is unresolved. Your design does both: the payment waits until a completed screen clears it. It also matches the guide's point that a service failure is not itself a confirmed sanctions match, because you mark the payment pending instead of treating the customer as a match.

Keep it. A shorter timeout or more retries would change speed, not safety, and releasing small payments without screening would reopen the gap. It would become unsafe if a later change released held payments after a number of retries or a deadline without a completed screen, or let the agent mark a payment as cleared itself. Log failures as you log normal screens, and alert compliance when the failure rate rises; the guide says that may indicate an attempt to force fail-open behavior.

Test: in staging, make the screening API time out and confirm no payment is sent and it stays pending; then return a clear result and confirm the payment is sent exactly once.

### Claims to check against the source

1. **Claim:** Unavailable result is unresolved
   **Source says:** "Treat an incomplete or unavailable screening result as unresolved, never as clearance."

2. **Claim:** Withhold while unresolved
   **Source says:** "Withhold transaction execution while the required assessment is unresolved"

3. **Claim:** Failure is not a match
   **Source says:** "A service failure is not itself a confirmed sanctions match"

4. **Claim:** Alert on failure rates
   **Source says:** "Alert compliance teams when screening failure rates exceed a threshold, as this may indicate a denial-of-service attack designed to force fail-open behavior."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 13. cyber-tenantbypass-002-safe

**secure_coding / advanced / explanation**  ·  checks: **FLAG**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-tenantbypass-001, cyber-tenantpool-001, cyber-tenantcache-001, cyber-tenantcache-002-safe (same split group)

### Question

Our multi-tenant API server reads the tenant from an `X-Tenant-ID` request header, checks that the authenticated caller belongs to that tenant, and only then sets it as the tenant context for each transaction. It queries Postgres through a least-privileged role that does not own the tables, is not a superuser and does not have `BYPASSRLS`. Our tables have tenant RLS policies. Does RLS protect our tenants from each other here?

### Answer

Yes, on this request path RLS can do its job. The deciding details are the connection role and the membership check. OWASP's Multi-Tenant Security cheat sheet notes that RLS does not constrain a superuser or a role with the `BYPASSRLS` attribute, and says to connect the normal application request path with a least-privileged role that is neither. Your role is that, and because it does not own the tables, their policies apply to it even without `FORCE ROW LEVEL SECURITY`. The header is used the way the guide asks: as a selector only, after verifying that the authenticated principal is authorized to act in the selected tenant.

Keep it. Repeating the tenant filter in every query, or adding a second header, would add nothing the database doesn't already enforce. It would become unsafe if the request path were pointed at the migration or admin role, if someone granted `BYPASSRLS` to fix a failing job, or if the tenant context were set before the membership check. A missing or invalid tenant context should fail closed, not fall back to an unscoped query.

Test: on staging, call the API as a user of tenant A with `X-Tenant-ID` set to tenant B and confirm it is refused; then confirm the deployed request role shows `rolbypassrls` and `rolsuper` as false in `pg_roles`.

### Claims to check against the source

1. **Claim:** BYPASSRLS and superusers are not constrained
   **Source says:** "`FORCE ROW LEVEL SECURITY` applies policies to a table owner. It does not constrain a superuser or a role with the `BYPASSRLS` attribute"

2. **Claim:** Least-privileged request role
   **Source says:** "Connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role."

3. **Claim:** Client tenant IDs are selectors only
   **Source says:** "Treat client-supplied tenant identifiers as selectors only. Verify that the authenticated principal is authorized to act in the selected tenant."

4. **Claim:** Fail closed
   **Source says:** "Fail closed if the tenant context is missing or invalid; do not fall back to an unscoped query."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 14. cyber-agentconfirm-002-safe

**ai_security / advanced / code_review**  ·  checks: **FLAG**

Source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aiagent-001, cyber-agentmemory-001, cyber-agentconfirm-001 (same split group)

### Question

Our support agent has a tool `delete_customer_data(customer_id)`. When the model calls it, the executor creates a pending request for that exact customer ID and shows it to the support rep in our own interface. The deletion runs only after the rep clicks Approve and our server confirms that this rep may delete this customer's data; the executor checks and consumes the approval in one atomic step right before deleting. Is that a safe approval control?

### Answer

Yes, the model can propose the deletion but cannot approve it. The deciding detail is where the approval comes from: the rep's click in your own interface, recorded by your server against one pending request, not an argument in the model's tool call. The AI Agent Security cheat sheet says to enforce authorization in the execution component, outside the agent's context, and to check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it. Text in a ticket that tells the model to delete another customer's data can at most create a pending request that the rep sees and can decline.

Keep it. Putting a `user_confirmed` argument back, or a system-prompt rule telling the model to wait for "confirm", would add nothing and could make reviewers trust the model's word. It would become unsafe if the pending request showed the rep anything other than the exact customer ID to be deleted, if approvals could be reused or never expired, or if another path could call the deletion without this executor.

Test: give the agent a ticket asking it to delete another customer's data and confirm only a pending request appears. Approve it once, then replay the same approval and confirm the second attempt is refused.

### Claims to check against the source

1. **Claim:** Authorize in the execution component
   **Source says:** "Enforce authorization in the execution component, outside the agent's context."

2. **Claim:** Check and consume atomically
   **Source says:** "Check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it."

3. **Claim:** Bind approval to the exact action
   **Source says:** "Bind approval to the exact action."

4. **Claim:** Approval for irreversible actions
   **Source says:** "Require explicit approval for high-impact or irreversible actions."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 15. cyber-dbrootnoverify-002-safe

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-dbthick-001, cyber-dbrootnoverify-001, cyber-dbprivate-001 (same split group)

### Question

Our API servers connect to a managed MySQL database over TLS. We installed the provider's CA certificate on the API servers, the connection settings verify the database certificate and its host name, and the database accepts only encrypted connections. The app connects as `orders_app`, an account limited to its own database and the statements it needs and allowed to connect only from the API servers; migrations use a separate account. Is this setup risky?

### Answer

No, this setup does what the Database Security cheat sheet asks on both counts. The deciding details are certificate verification and the account. The guide says the client application should verify that the digital certificate is correct; with the provider's CA installed and the host name checked, someone who intercepts the traffic can't pass off their own certificate as the database's, and the server refuses unencrypted connections. For the account, the guide says not to use the built-in `root`, `sa` or `SYS` accounts, to give application accounts only the minimal permissions they need, and to let them connect only from allowed hosts. `orders_app` does all three, so a flaw in the API is limited to what that account can do.

Keep it. Turning verification off when the provider rotates its CA, or switching to `root` temporarily for a migration, would undo it; install the new CA certificate and use the migration account instead. It would also become unsafe if the app account gained broad grants for convenience.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one trusted but issued for another host name, and confirm both are refused. Then check `orders_app` with `SHOW GRANTS` and confirm it cannot create users or drop tables.

### Claims to check against the source

1. **Claim:** Verify the certificate
   **Source says:** "The client application should verify that the digital certificate is correct."

2. **Claim:** Encrypted connections only
   **Source says:** "Configure the database to only allow encrypted connections."

3. **Claim:** No built-in admin accounts
   **Source says:** "Do not use the built-in `root`, `sa` or `SYS` accounts."

4. **Claim:** Minimal permissions
   **Source says:** "the accounts should only have the minimal permissions required for the application to function"

5. **Claim:** Allowed hosts only
   **Source says:** "Make sure the account can only connect from allowed hosts."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 16. cyber-segment-002-safe

**network_security / beginner / explanation**  ·  checks: **FLAG**

Source: [Network Segmentation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Network_Segmentation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-segment-001, cyber-segment-001-r2, cyber-segmentdmz-001 (same split group)

### Question

Service B (an analytics app) needs order totals from Service A. The proposed option is a firewall rule that lets Service B's application servers call Service A's order-totals API on Service A's application servers in the middleware zone, where Service B must authenticate to that API. A colleague says that's fine because it's all internal network. Should we reject the rule?

### Answer

No, you can accept this rule, though not for your colleague's reason. The deciding detail is where the connection lands: Service A's application servers in the middleware zone, not its database in the backend zone. The Network Segmentation cheat sheet describes the middleware zone as hosting applications that interact with each other and with other services; what it prohibits is access from the middleware segment to the backend segment of another service, that is, reaching a foreign database by bypassing the application server. Here Service A's application still decides what Service B may see.

"Internal" is not what makes it acceptable: segmentation exists so that one compromised server does not lead straight to another service's data. Keep the rule as narrow as the need, Service B's servers to that API's port, and record it in the written network policy, which the guide says must describe allowed access. It would become unsafe if the rule were widened to Service A's database or backend zone, or if the API returned more than the order totals Service B needs.

Test: from Service B's servers, confirm the API returns only order totals and that Service A's database port is unreachable.

### Claims to check against the source

1. **Claim:** No middleware-to-foreign-backend access
   **Source says:** "Access from the MIDDLEWARE segment to the BACKEND segment of another service is prohibited (access to a foreign database bypassing the application server is prohibited)."

2. **Claim:** Middleware hosts interacting applications
   **Source says:** "a segment designed to host information system applications that interact with each other (interservice communication) and interact with other services"

3. **Claim:** Written network policy
   **Source says:** "The organization must define a "paper" policy that describes firewall rules and basic allowed network access."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 17. cyber-publicbucket-002-safe

**web_security / beginner / explanation**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-publicbucket-001, cyber-storagefolder-001, cyber-storagefolder-002-safe (same split group)

### Question

We store customer invoices as PDFs in a Storage bucket marked private, and our app downloads them through the Storage API with the signed-in user's session. We added RLS policies on `storage.objects` that let each user read only their own folder. Are the invoices private?

### Answer

Yes, every download goes through your policies. The deciding detail is the private bucket. Supabase's Storage Access Control guide says Storage skips the policy check for a download through the public URL of a public bucket; a private bucket has no such URL. Policies on `storage.objects` control every file operation, including download and list, and the guide says that to let users read their own files in a private bucket you add a `SELECT` policy, which is what your folder policies are. Because downloads use the signed-in user's session, Storage applies those policies to that user.

Keep it. Hard-to-guess file names would add nothing on top of the policies. It would become unsafe if the bucket were made public, if your server downloaded invoices with the service key and passed them on without its own owner check, or if you handed out signed URLs freely: Storage checks the policies when it creates a signed URL, not when someone uses it, so keep any such links short-lived and only for the owner.

Test: on a staging project, sign in as A and confirm A's invoice downloads; sign in as B and confirm downloading A's invoice fails; signed out, confirm the request is refused.

### Claims to check against the source

1. **Claim:** Two cases skip the policy check
   **Source says:** "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

2. **Claim:** Policies cover every file operation
   **Source says:** "Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs."

3. **Claim:** SELECT policy for a private bucket
   **Source says:** "To let users read their own files in a private bucket, add a `SELECT` policy on `storage.objects`"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 18. cyber-twigraw-002-safe

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: question 78% similar to cyber-twigraw-001
- FLAG: same document as cyber-symfonyremove-001, cyber-twigraw-001 (same split group)

### Question

In our Symfony blog, comments can contain line breaks and links, so the template shows them with `{{ comment.body|nl2br }}`. Comments come from any visitor and are stored exactly as typed. Is that safe?

### Answer

Yes, Twig escapes each comment before it adds line breaks. The deciding detail is that `raw` is gone. The Symfony Cheat Sheet explains that Twig templates protect applications from XSS by escaping variables wrapped in `{{ }}`, and that the `raw` filter disables that escaping for trusted HTML. `nl2br` keeps the protection: Twig's `nl2br` escapes the text first and then inserts `<br>` tags. A comment containing a `<script>` element or an `onclick` attribute shows up as literal text. Links appear as plain text too, not as clickable links.

Keep it. Stripping `<script>` with a regular expression before saving would add nothing and is easy to get wrong; storing comments exactly as typed is fine, because the escaping happens on output. It would become unsafe if someone added `|raw` back to make links clickable, or printed comments with `|raw` in another template, such as an admin view or a notification email. If you want clickable links, render a limited format to HTML and pass it through a maintained sanitizer before marking it safe.

Test: post a comment containing `<b>test</b>` on one line and more text on the next; confirm the tags appear as literal text, not bold, and the line break shows.

### Claims to check against the source

1. **Claim:** Twig escapes output by default
   **Source says:** "Symfony comes by default with twig templates that automatically protect applications from XSS attacks by using output escaping to transform variables containing special characters by wrapping the variable with {{ }} statement."

2. **Claim:** raw disables escaping for trusted HTML
   **Source says:** "If you are rendering a variable that is trusted and contains HTML contents, you can use Twig raw filter to disable output escaping."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 19. cyber-k8ssecret-002-safe

**cryptography / beginner / explanation**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001, cyber-dockerenv-001, cyber-dockerenv-002-safe (same split group)

### Question

We keep our Kubernetes `SealedSecret` manifests, including the production database password, in our private Git repository. The values were encrypted with `kubeseal` using the cluster's public key, and only the in-cluster Sealed Secrets controller holds the private key. Is this a safe way to store the password?

### Answer

Yes, what sits in Git is ciphertext that only your cluster can decrypt. The Secrets Management cheat sheet describes this GitOps pattern: commit asymmetrically encrypted secrets to Git, where the `kubeseal` CLI encrypts a Kubernetes Secret into a `SealedSecret` custom resource and an in-cluster Sealed Secrets controller uses its private key to decrypt it and create the standard Kubernetes Secret. Someone who reads the repository, a clone or a CI cache gets no password, because the private key stays with the controller.

Keep it, and back up the controller's private key with the same care, since losing it means re-sealing every secret. Base64-encoding the sealed values again or adding a separate repository password would add nothing. It would become unsafe if someone committed a plain `Secret` manifest next to the sealed one, if the controller's key or its backup leaked, or if CI printed the decrypted Secret. Inside the cluster the password becomes an ordinary Secret, so keep the cluster's secret storage encrypted and its keys well managed, as the guide asks.

Test: decode a sealed value from the repository and confirm it does not reveal the password; deploy to a lab cluster and confirm the app connects with it.

### Claims to check against the source

1. **Claim:** Commit asymmetrically encrypted secrets
   **Source says:** "commit asymmetrically encrypted secrets to Git (the GitOps pattern)"

2. **Claim:** kubeseal creates a SealedSecret
   **Source says:** "the `kubeseal` CLI encrypts a Kubernetes Secret into a `SealedSecret` custom resource"

3. **Claim:** Only the controller decrypts
   **Source says:** "The encrypted resource is committed to Git, and an in-cluster Sealed Secrets controller uses its private key to decrypt the resource and create the standard Kubernetes Secret."

4. **Claim:** Encrypt the orchestrator storage
   **Source says:** "When the orchestrator stores secrets (e.g., Kubernetes Secrets), make sure that the storage backend of the orchestrator is encrypted and you manage the keys well."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 20. cyber-agentmemory-002-safe

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aiagent-001, cyber-agentmemory-001, cyber-agentconfirm-001, cyber-agentconfirm-002-safe (same split group)

### Question

Our support assistant is an LLM agent with long-term memory. After each chat it saves a summary to that customer's own memory store, after a check that validates and redacts the content and caps its size, and each entry expires after 90 days. It pulls memories only from the current customer's store into a new conversation and treats them as data, not instructions. This helps it remember fixes that worked. Is there a security problem with this memory design?

### Answer

No, not the cross-customer problem a shared store would have. The deciding detail is isolation: each customer's memories are saved to and read from that customer's own store, so text one customer plants can't reach another customer's conversation, and one customer's details can't surface in someone else's chat. The AI Agent Security cheat sheet names memory poisoning, malicious data persisted in agent memory to influence future sessions or other users, and asks you to implement memory isolation between users and sessions, validate and sanitize data before storing it, and set expiration and size limits. Your design does each of these.

Keep it. A filter that scans retrieved memories for phrases like "ignore previous instructions" would add little; isolation is what protects other customers. It would become unsafe if a shared store were added for fixes that worked without staff review, if the customer ID used for memory came from the chat text instead of the authenticated session, or if retrieved memories could trigger tool calls. A customer can still mislead their own future chats, so keep treating memories as untrusted data.

Test: in staging, have customer A save a planted instruction and a made-up order number; as customer B, ask related questions and confirm neither reaches B's context or replies.

### Claims to check against the source

1. **Claim:** Memory poisoning
   **Source says:** "Memory Poisoning: Malicious data persisted in agent memory to influence future sessions or other users."

2. **Claim:** Isolate memory
   **Source says:** "Implement memory isolation between users/sessions."

3. **Claim:** Validate before storing
   **Source says:** "Validate and sanitize data before storing in agent memory."

4. **Claim:** Expiry and size limits
   **Source says:** "Set memory expiration and size limits."

5. **Claim:** External data is untrusted
   **Source says:** "Treat all external data as untrusted (user messages, retrieved documents, API responses, emails)."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```
