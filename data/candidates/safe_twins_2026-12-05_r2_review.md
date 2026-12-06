# Review sheet: safe_twins_2026-12-05_r2.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

Checks: 0 of 20 rows FAIL; 20 rows FLAG, with 25 flag messages in all; 0 rows OK.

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

Yes, because `new URL(raw, 'https://app.example.com')` reads `next` the way a browser would, and the redirect happens only when the parsed origin (scheme, host and port together) is exactly `https://app.example.com` and the URL carries no user name or password. That is the check the Unvalidated Redirects and Forwards cheat sheet calls for: compare the parsed scheme, canonical host and effective port against an explicit allowlist, avoid raw prefix or suffix matching, reject userinfo, and redirect with the validated URL. `https://app.example.com.evil.example/`, a URL with your host name placed before an `@`, `//evil.example` and `/\evil.example` all parse to another origin, and a value that cannot be parsed is caught, so each ends at `/`.

What arrives in `req.query.next` depends on the app's query parser. With Express 5's default `simple` parser, built on Node's `querystring`, `?next=/a&next=/b` gives an array; the `extended` parser can also give arrays or objects. `typeof raw === 'string'` sends all of these to `/`, and a custom parser that returns one string still faces the origin test.

Redirecting to `url.href` rather than `raw` matters too. Whether a user may open a given local page remains that page's own access check.

Test: log in with `next` set to each of those values, to `https://[`, twice in one query string, and to `/account`; only `/account` should be followed.

### Claims to check against the source

1. **Claim:** No raw prefix matching
   **Source says:** "Do not use raw prefix or suffix matching"

2. **Claim:** Compare parsed parts to an allowlist
   **Source says:** "Compare the parsed scheme, canonical host, and effective port against an explicit allowlist"

3. **Claim:** Reject userinfo; use the validated URL
   **Source says:** "Reject userinfo and ambiguous input, and redirect using the validated URL rather than transforming it afterward."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Tie the repeated-parameter test to Express’s configured parser. With the default simple parser, repeated values produce an array and fall back to `/`. If a custom parser selects one string, the expected result depends on that string’s parsed origin.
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

No, the second policy keeps guests out. Supabase's guide on restricting anonymous access points out that an anonymous user uses the `authenticated` role, like a permanent user, so `to authenticated` alone lets guests through; the `is_anonymous` claim is what tells them apart. Declared `as restrictive`, that check must pass in addition to a permissive policy, which is how the guide recommends writing it so other policies can't bypass it. A restrictive policy on its own allows nothing, so the rows themselves come from the first policy, which matches `user_id` to the caller. A visitor with no session uses `anon` and matches neither.

The risk sits in future edits. Turning the guest check into a permissive policy would OR it with the owner policy and let every permanent customer read every order, and a new permissive `using ( true )` policy would do the same. A guest who links an email still counts as anonymous until their session refreshes, so expect them to see no orders until then.

Test: on a local copy, sign in anonymously and confirm the query returns no rows; sign in as two customers and confirm each sees only their own orders; signed out, confirm nothing comes back.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The restrictive guest check and the permissive owner policy together limit reads to each permanent customer’s own orders.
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

Our build workflow looks like this, and requirements.txt pins every package, including transitive dependencies, to an exact version with a hash. The `some-org/setup-tool` line is illustrative: in the real file it names the full-length commit SHA we reviewed in that action's own repository. Is there a supply-chain problem?

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262  # v4.4.0
      - uses: some-org/setup-tool@<full-length commit SHA>  # illustrative
      - run: pip install --require-hashes -r requirements.txt
      - run: make release
```

### Answer

No, not in what this workflow pins: the two actions and the Python packages. ATT&CK's Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to specific versions rather than pulling the latest version on build, and notes that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. `actions/checkout` names a full commit instead of the movable `v4` tag. With `--require-hashes`, pip installs only the exact, hashed versions listed in `requirements.txt` and stops on any dependency missing from it. Because every line is pinned with `==` and a hash, adding `--upgrade` would not bring in newer releases; loosening a pin or hash, or a second `pip install` that skips the file, would.

Two parts sit outside that answer. `ubuntu-latest` is a label GitHub moves to newer runner images, so the operating system and preinstalled tools can change between builds; name a specific image if that must stay fixed. And a SHA only helps if it is the one you meant: GitHub's guidance is to verify that a pinned commit comes from the action's own repository and not from a fork.

Test: in a lab copy of the real workflow, change one hash in `requirements.txt` and confirm the install step fails; for each `uses:` line, confirm its SHA is a commit in that action's repository, for example behind a release tag.

### Claims to check against the source

1. **Claim:** M1013 is Application Developer Guidance
   **Source says:** "Application Developer Guidance"

2. **Claim:** Lock dependencies to specific versions
   **Source says:** "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build."

3. **Claim:** Pin GitHub Actions to a commit hash
   **Source says:** "GitHub Actions may be pinned to a specific commit hash rather than a tag or branch."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Ask **“Are the two action references and Python dependencies pinned against unexpected version changes?”** Keep the illustrative action clearly marked. Explain that even a versioned GitHub-hosted OS label receives image updates. A sanity check should verify the real action commits and the artifact hashes.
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

No, the loader no longer reads anything a post can define. Clobbering works through named property access: the DOM Clobbering Prevention cheat sheet explains that injected markup with `id` or `name` attributes can change the value of a variable the page relies on, such as `window.widgetConfig`. `WIDGET_URL` is declared with `const` in your own script, and the cheat sheet says a variable declarator like `var`, `let` or `const` prevents clobbering of the variable. `document.createElement` and `document.body` are built-ins, and DOMPurify by default removes clobbering collisions with built-in APIs and properties.

There is no need for a `typeof window.widgetConfig` guard or a frozen `window`; the guide warns against relying on freezing `window` to stop named-property clobbering. Watch instead for changes that move the URL back onto `window` or `document`, read other page globals or DOM attributes, or let some posts bypass the sanitizer. A Content Security Policy listing your script sources is still a sensible second layer.

Test: publish a post containing `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>` and confirm the browser requests only `/js/widget.js`.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The loader takes its URL from a local constant. The regression test checks which script the browser actually requests.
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

No, cross-origin access with credentials goes only to your own app. Both `Access-Control-Allow-Origin` and `Access-Control-Allow-Credentials` are set only when `Origin` is exactly `https://app.example.com`, which is what the CORS Security cheat sheet asks for: compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port) and echo it back only on an exact match. `null`, `http://app.example.com` and look-alikes such as `https://app.example.com.evil.example` miss the `Set` and get no CORS headers, and `Vary: Origin` stops a shared cache from replaying one origin's headers to another.

A `Set` lookup is the simplest exact check. A regular expression can be as strict only if it is anchored at both ends and escapes every dot; an unanchored pattern, an `endsWith('example.com')` test or the `cors` package's `origin: true`, which reflects any request origin, would loosen it. The list should hold only origins you control. CORS does not replace authentication or authorization on `/api/account`, and cross-site request forgery needs its own defences.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace the claim that a regex can be strict *only* by escaping every dot. The requirement is an exact match of the complete allowed origin. Keep the `Set` implementation and its positive and negative tests.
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

Yes, this Dockerfile writes neither secret into the image. The npm token arrives through a BuildKit secret mount, which exposes the file inside the build container only while that `RUN` step runs, and `DB_PASS` no longer appears in the Dockerfile at all. That is the approach the Secrets Management cheat sheet recommends: secrets should never be hardcoded with Docker `ENV` or `ARG`, because they can leak with the container definitions, and mounts should come from the orchestrator, never be built in.

The mount protects the file itself, which never becomes part of a layer or the image's history. It does not control what a build command does while the file is mounted: a step that copied `/root/.npmrc` somewhere in the image, or printed it, would put the token into a layer or the build log. `npm ci` only reads it. Edits that would undo this are `ARG NPM_TOKEN`, `ENV DB_PASS=...`, and any new step that touches the mounted file.

Test: build with disposable marker values for both secrets, then search the image filesystem, `docker history --no-trunc`, `docker inspect`, any provenance attestations and the build log for the markers; none should appear. Start a container and confirm the app reads the database password from the mounted file.

### Claims to check against the source

1. **Claim:** Never hardcode secrets with ENV or ARG
   **Source says:** "secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions."

2. **Claim:** Mounts come from the orchestrator
   **Source says:** "Ensure that these mounts are mounted in by the orchestrator and never built-in, as this will leak the secret with the container definition."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Remove **“`npm ci` only reads it.”** BuildKit makes the secret file available during the build step. npm lifecycle scripts can run during that step and could copy or log its contents. Supply the disposable npm marker at build time and the database marker only at runtime, just as the design specifies.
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
let key = '';
try {
  key = decodeURIComponent(location.hash.slice(1));
} catch {
  // malformed percent-encoding: treat it as an unknown step
}
const fn = steps.get(key);
if (fn) setTimeout(fn, 300);
```

Could someone abuse this link format?

### Answer

No, the fragment can only pick one of the functions you listed. `setTimeout` now receives a function taken from your `Map`, never a string. The DOM based XSS Prevention cheat sheet warns that `setTimeout`, `setInterval` and `Function` interpret strings as code, and its primary recommendation is to keep untrusted data out of that context; here the fragment is only a lookup key. `#tour` and the existing `#showTour()` links start the tour. Any other well-formed value finds no entry, and a `Map` does not inherit names such as `constructor` the way a plain object would. Malformed percent-encoding, such as a lone `%`, makes `decodeURIComponent` throw a `URIError`; the `try` block treats that as an unknown step, so the page carries on without the tour.

Changes to look out for: a fallback that passes unknown values to `setTimeout`, a function name built from the fragment, for example `window[key]`, or a string passed to `setTimeout`, `setInterval`, `Function` or `eval` elsewhere. A Content Security Policy without `'unsafe-eval'` remains a useful second layer.

Test: open `/welcome#tour` and `/welcome#showTour()` and confirm the tour starts; open `/welcome#console.log(document.domain)`, `/welcome#constructor` and `/welcome#%` and confirm nothing runs and no uncaught error appears in the console.

### Claims to check against the source

1. **Claim:** setTimeout and similar run strings as code
   **Source says:** "Other JavaScript methods that interpret strings as code, such as `setTimeout`, `setInterval`, and `Function`, have the same risk."

2. **Claim:** Avoid untrusted data in JavaScript code
   **Source says:** "the primary recommendation is to avoid including untrusted data in this context."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Only listed functions can reach the timer, and malformed percent encoding is handled as an unknown tour step.
```

---

## 8. cyber-storagefolder-002-safe

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-publicbucket-001, cyber-storagefolder-001 (same split group)

### Question

Our Supabase app lets each signed-in user upload private documents to the `docs` bucket, which is set to private. These two policies are the only ones that let anyone read from or upload to it:

```sql
create policy "uploads" on storage.objects for insert to authenticated
with check (bucket_id = 'docs' and (storage.foldername(name))[1] = (select auth.jwt()->>'sub'));

create policy "reads" on storage.objects for select to authenticated
using (bucket_id = 'docs' and (select auth.jwt()->>'sub') = owner_id);
```

Do these keep each user's documents visible only to that user?

### Answer

Yes, in a private bucket every read goes through policies, and these two tie each file to one user. Uploads must land in a folder named with the uploader's own user ID, the per-user folder condition from Supabase's Storage access-control guide, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`. Reads require `(select auth.jwt()->>'sub') = owner_id`, the guide's condition for letting a user access only files they own. Policies on `storage.objects` control every file operation, including listing, download and creating signed URLs, so another signed-in user's listing leaves the file out and their download fails, and a signed-out visitor matches neither policy.

Two routes sit outside these policies, and both depend on settings the question rules out or on your server. A public bucket's public URL skips the policy check, so the private setting is essential. A signed URL is checked only when it is created, so any URL your server signs should be for the owner and short-lived. A folder-name condition on the read policy is unnecessary, because ownership already decides.

Test: as user A, upload a file, then list and download it; as user B, the listing should omit it and the download should fail; signed out, both requests should be refused.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Open with **“Yes, for ordinary Storage API requests made with the user’s session, the private bucket and owner policy restrict reads to that user.”** Keep the signed-URL exception. For a signed-out listing, check that no private object is disclosed, allowing an empty result. Confirm that direct download also yields no file.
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

Yes, tenant A's report 1 and tenant B's report 1 now live under different keys, because `tenant:{tenant_id}:report:{report_id}:summary` starts with the tenant, and each value is built from that same `tenant_id`. The Multi-Tenant Security cheat sheet asks you to include the tenant identifier in every cache key whose value or authorization varies by tenant, and to authorize the request before reading a protected cached value, since cache-key separation does not replace authorization. Your membership check already runs first.

Hashing the key or giving each tenant its own Redis database is not required for this; the guide reserves separate cache instances for tenants that require stronger physical isolation. The key stays correct only while `tenant_id` is the checked value, every code path that caches summaries builds the key the same way, and summaries don't vary by role within a tenant. If they start to, the role or user belongs in the key as well.

Test: with two tenants that both have a report 1, load A's summary and then B's, confirm each sees its own, and repeat in the opposite order.

### Claims to check against the source

1. **Claim:** Tenant ID in every tenant-varying cache key
   **Source says:** "Include the tenant identifier in every cache key whose value or authorization varies by tenant."

2. **Claim:** Key separation does not replace authorization
   **Source says:** "Authorize the request before reading a protected cached value; cache-key separation does not replace authorization."

3. **Claim:** Separate instances for stronger isolation
   **Source says:** "Use separate cache instances for tenants that require stronger physical isolation."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Membership is checked before the cache read. The test uses the same report ID in two tenants and checks both request orders.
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

Yes, the proxy re-encrypts with certificates from your internal CA, which every managed laptop trusts, and ATT&CK's SSL/TLS Inspection mitigation (M1020) asks for exactly that: use trusted internal or third-party certificates for traffic re-encryption after inspection. Staff no longer see warnings, so a warning that does appear still means something. Banking and health sites pass through undecrypted, in line with M1020's advice to avoid decrypting sensitive or privacy-related traffic such as financial or healthcare websites. Since a laptop only ever sees the proxy's certificate, the proxy's refusal of sites with invalid certificates is what carries the browser's own check through the inspection.

The CA's private signing key is now the most sensitive part of the setup and needs strong protection. Installing the CA on personal devices or adding a second inspection CA would widen trust without improving inspection, and the exclusion list should change only through review.

Test: on a managed lab laptop, confirm an ordinary site loads without a warning and a test banking site is not decrypted; then open a lab site with an expired certificate and confirm the proxy refuses it.

### Claims to check against the source

1. **Claim:** M1020 is SSL/TLS Inspection
   **Source says:** "SSL/TLS Inspection"

2. **Claim:** Use trusted certificates for re-encryption
   **Source says:** "Use trusted internal or third-party certificates for traffic re-encryption after inspection."

3. **Claim:** Avoid decrypting sensitive traffic
   **Source says:** "Avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Say the laptop sees a proxy-issued certificate **on inspected connections**. For the excluded banking example, verify that the connection passes through with the site’s certificate.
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

Our admins edit root-owned configuration files with `sudoedit`; the setuid-root copy of vim they used before (`/usr/local/bin/vim-admin`) has been deleted. Our sudoers file allows `sudoedit` for each admin only on the files they manage and leaves `timestamp_type` at its default, `tty`, so each terminal asks for the password separately. Is this in line with ATT&CK's Operating System Configuration guidance?

### Answer

Yes, on both points the guidance covers. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. Deleting `/usr/local/bin/vim-admin` removed one such program, and `sudoedit` needs no replacement: sudo copies the file, the admin edits the copy with their own privileges, and sudo writes it back. A shell escape from the editor therefore runs as the admin, not as root, and the sudoers rule limits which files each admin can change.

On sudo's time stamp, M1028 says keeping the tty_tickets setting enabled prevents leakage across tty sessions; `timestamp_type=tty`, which replaced it, keeps a separate time stamp per terminal.

Regressions to watch for are a setuid-root editor added back for convenience, a broad rule such as `sudoedit /etc/*`, `sudo vim` in place of `sudoedit` (vim would then run as root), and `timestamp_type=global`.

Test: as an admin, edit an allowed file with `sudoedit` and confirm the change is saved; try a file outside the rule and confirm it is refused; open a second terminal and confirm sudo asks for the password again; run `find / -xdev -perm -4000 -name 'vim*'` and confirm nothing is listed.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Check the former editor path `/usr/local/bin/vim-admin` directly. If retaining `find / -xdev`, describe its root-filesystem scope. A separately mounted `/usr/local` can be skipped.
```

---

## 12. cyber-screenfailopen-002-safe

**ai_security / beginner / explanation**  ·  checks: **FLAG**

Source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-screenfailopen-001, cyber-agentpay-001 (same split group)

### Question

Our shopping agent pays suppliers on behalf of customers. Before each payment it calls a sanctions-screening API. To keep checkout fast, if that API times out after two seconds, the agent logs a warning, holds the payment and retries the screening in the background; the payment is sent only after a completed screen clears it, and the customer sees it as pending. Is that an acceptable way to handle screening outages?

### Answer

Yes, a timeout now leaves the payment held instead of releasing it. The OWASP cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold transaction execution while the required assessment is unresolved; your agent sends the payment only after a completed screen clears it. Showing the payment as pending, rather than treating the customer as a match, also fits the guide's point that a service failure is not itself a confirmed sanctions match.

Timeout length and retry count change how long customers wait, not whether unscreened money moves. The design would fail open again if held payments were released after a number of retries or a deadline, if small amounts skipped screening, or if the agent could mark a payment as cleared itself. Log screening failures alongside normal results and alert compliance when the failure rate rises; the guide notes this may indicate an attack designed to force fail-open behavior.

Test: in staging, make the screening API time out and confirm no payment is sent and it stays pending; then return a clear result and confirm the payment goes out exactly once.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: A timeout leaves the payment pending. The proposed test checks that money moves only after a completed screen clears it.
```

---

## 13. cyber-tenantbypass-002-safe

**secure_coding / advanced / explanation**  ·  checks: **FLAG**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-tenantbypass-001, cyber-tenantpool-001, cyber-tenantcache-001, cyber-tenantcache-002-safe (same split group)

### Question

Our multi-tenant API server reads the tenant from an `X-Tenant-ID` request header, checks that the authenticated caller belongs to that tenant, and only then sets it as the tenant context for each transaction. It queries Postgres through a least-privileged role that does not own the tables, is not a superuser and does not have `BYPASSRLS`. RLS is enabled on every tenant table, and each table's policy compares the row's `tenant_id` with that tenant context, which we set with `set_config('app.current_tenant', tenant_id, true)` so it lasts only for the current transaction. Does RLS protect our tenants from each other here?

### Answer

Yes, on this request path the tenant policies are actually applied. RLS is enabled on the tenant tables, and the Multi-Tenant Security cheat sheet notes that RLS does not constrain a superuser or a role with the `BYPASSRLS` attribute; it says to connect the normal application request path with a least-privileged role that is neither, which matches your role. Because that role does not own the tables, the policies apply to it without `FORCE ROW LEVEL SECURITY`. The tenant value the policies compare against has been checked first: the header serves only as a selector, after verifying that the caller may act in that tenant, as the guide asks. Setting it with `set_config(..., true)` keeps it transaction-local, which the guide recommends so a pooled connection cannot hand one request's tenant to the next.

This holds while the request path keeps that role and every query runs inside the transaction that set the context. A missing context should make the query fail, not fall back to an unscoped one.

Test: on staging, call the API as a tenant-A user with `X-Tenant-ID` set to tenant B and confirm it is refused; that exercises the API check. Then connect as the application's own database role, begin a transaction, set the context to tenant A, and confirm a tenant-A fixture row is returned and a tenant-B fixture row is not.

### Claims to check against the source

1. **Claim:** BYPASSRLS and superusers are not constrained
   **Source says:** "`FORCE ROW LEVEL SECURITY` applies policies to a table owner. It does not constrain a superuser or a role with the `BYPASSRLS` attribute"

2. **Claim:** Least-privileged request role
   **Source says:** "Connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role."

3. **Claim:** Client tenant IDs are selectors only
   **Source says:** "Treat client-supplied tenant identifiers as selectors only. Verify that the authenticated principal is authorized to act in the selected tenant."

4. **Claim:** RLS enabled on tenant tables
   **Source says:** "Enable RLS on tenant tables"

5. **Claim:** Transaction-local tenant context
   **Source says:** "Begin a transaction, set the tenant context with `SET LOCAL`, or call `set_config('app.current_tenant', tenant_id, true)`, then execute queries that depend on that setting in the same transaction."

6. **Claim:** Fail closed
   **Source says:** "Fail closed if the tenant context is missing or invalid; do not fall back to an unscoped query."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: RLS is enabled, the request role is subject to it, and the proposed database test checks both tenants’ fixtures independently of the API header check.
```

---

## 14. cyber-agentconfirm-002-safe

**ai_security / advanced / code_review**  ·  checks: **FLAG**

Source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aiagent-001, cyber-agentmemory-001, cyber-agentconfirm-001 (same split group)

### Question

Our support agent has a tool `delete_customer_data(customer_id)`. When the model calls it, the executor creates a pending request for that exact customer ID and shows it to the support rep in our own interface. The deletion runs only after the rep clicks Approve and our server confirms that this rep may delete this customer's data; the executor checks and consumes the approval in one atomic step right before deleting. Is that a safe approval control?

### Answer

Yes, the model can ask for a deletion but has no way to approve one. Approval comes from the support rep's click in your own interface, recorded by your server against one pending request for one customer ID, not from an argument the model fills in. The AI Agent Security cheat sheet says to enforce authorization in the execution component, outside the agent's context, to bind approval to the exact action, and to check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it. A ticket telling the agent to delete someone else's data can at most produce a pending request, which the rep sees and can decline.

A `user_confirmed` argument or a prompt rule about typing "confirm" would contribute nothing and might lead reviewers to trust the model's word. The design depends on the rep seeing exactly which customer ID will be deleted, on approvals that expire and cannot be reused, and on there being no other path to the deletion that skips this executor.

Test: give the agent a ticket asking it to delete another customer's data and confirm only a pending request appears; approve it once, replay the same approval, and confirm the second attempt is refused.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The server binds the rep’s approval to one customer and consumes it atomically. The proposed replay checks that the approval works only once.
```

---

## 15. cyber-dbrootnoverify-002-safe

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-dbthick-001, cyber-dbrootnoverify-001, cyber-dbprivate-001 (same split group)

### Question

Our API servers connect to a managed MySQL database over TLS. We installed the provider's CA certificate on the API servers, the connection settings verify the database certificate and its host name, and the database accepts only encrypted connections. The app connects as `orders_app`, an account limited to its own database and the statements it needs and allowed to connect only from the API servers; migrations use a separate account. Is this setup risky?

### Answer

No, both earlier gaps are closed. The Database Security cheat sheet says the client application should verify that the digital certificate is correct and that the database should only allow encrypted connections. With the provider's CA installed and the host name checked, someone intercepting the traffic cannot present their own certificate as the database's. For the account, the guide says not to use the built-in `root`, `sa` or `SYS` accounts, to give application accounts only the minimal permissions they need, and to let them connect only from allowed hosts. `orders_app` meets all three, so a flaw in the API is limited to what that account may do, and migrations keep their own account.

Pressure to undo this usually comes during maintenance: switching verification off when the provider rotates its CA, or running one migration as `root`. Install the new CA certificate and use the migration account instead, and review any request to widen the grants on `orders_app`.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one that is trusted but issued for another host name, and confirm both connections are refused; then run `SHOW GRANTS` for `orders_app` and confirm it cannot create users or drop tables.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer covers certificate and hostname verification, the application account’s limited privileges, and the separate migration account.
```

---

## 16. cyber-segment-002-safe

**network_security / beginner / explanation**  ·  checks: **FLAG**

Source: [Network Segmentation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Network_Segmentation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-segment-001, cyber-segment-001-r2, cyber-segmentdmz-001 (same split group)

### Question

Service B (an analytics app) needs order totals from Service A. The proposed option is a firewall rule that lets Service B's application servers call Service A's order-totals API on Service A's application servers in the middleware zone. Service B must authenticate to that API, and Service A authorizes Service B's identity for the order-totals operation only. A colleague says that's fine because it's all internal network. Should we reject the rule?

### Answer

No, the rule can be accepted, though not because the network is internal. It lets Service B reach Service A's application servers in the middleware zone, not Service A's database in the backend zone. The Network Segmentation cheat sheet describes the middleware zone as hosting applications that interact with each other and with other services; what it prohibits is access from the middleware segment to the backend segment of another service, that is, reaching a foreign database by bypassing the application server. Service A's application stays in the path: authentication tells it the caller is Service B, and its own authorization limits that identity to the order-totals operation. Both are needed, since authentication alone would let Service B call anything the API offers.

Segmentation exists so that one compromised server does not lead straight to another service's data, and "internal" says nothing about that. Limit the rule to Service B's servers and that API's port, and record it in the written network policy, which the guide says must describe allowed access.

Test: from a Service B server, confirm the order-totals call succeeds, a different Service A operation is refused, and Service A's database port is unreachable.

### Claims to check against the source

1. **Claim:** No middleware-to-foreign-backend access
   **Source says:** "Access from the MIDDLEWARE segment to the BACKEND segment of another service is prohibited (access to a foreign database bypassing the application server is prohibited)."

2. **Claim:** Middleware hosts interacting applications
   **Source says:** "a segment designed to host information system applications that interact with each other (interservice communication) and interact with other services"

3. **Claim:** Written network policy
   **Source says:** "The organization must define a "paper" policy that describes firewall rules and basic allowed network access."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Service A authorizes B only for order totals. The proposed test also checks refusal of another API operation and isolation of the database port.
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

Yes, on the download path you describe. A file in a private bucket has no public URL, so the way your app fetches invoices, through the Storage API with the signed-in user's session, is checked against your policies on each request. Supabase's Storage Access Control guide says policies on `storage.objects` control every file operation, including download and list, and that to let users read their own files in a private bucket you add a `SELECT` policy on `storage.objects`, which your per-user folder policies are. The case the guide says skips the policy check, a download through the public URL of a public bucket, no longer applies.

Two other routes would not go through those policies when the file is fetched: a signed URL, which Storage checks only when it creates the URL, and a server that downloads invoices with the service key and passes them on. If you add either, the owner check has to happen there, and signed links should be short-lived.

Test: on a staging project, A's invoice should download for A and fail for B, and a signed-out request for it should be refused.

### Claims to check against the source

1. **Claim:** Two cases skip the policy check
   **Source says:** "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

2. **Claim:** Policies cover every file operation
   **Source says:** "Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs."

3. **Claim:** SELECT policy for a private bucket
   **Source says:** "To let users read their own files in a private bucket, add a `SELECT` policy on `storage.objects`"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The verdict is scoped to downloads using the user’s session. Signed links and service-key access are addressed separately.
```

---

## 18. cyber-twigraw-002-safe

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

Second source: [Twig documentation, filter "nl2br" (3.x)](https://github.com/twigphp/Twig/blob/7d57e522ddebefa3e49d356a8a51c39edef98e93/doc/filters/nl2br.rst)  ·  license: BSD-3-Clause

Pinned source: `doc/filters/nl2br.rst` at 7d57e522ddebefa3e49d356a8a51c39edef98e93 (file sha256 cfd5e176ef1d…); published page: https://twig.symfony.com/doc/3.x/filters/nl2br.html

Copyright: Copyright (c) 2009-present by the Twig Team. License: BSD-3-Clause (full text: https://github.com/twigphp/Twig/blob/7d57e522ddebefa3e49d356a8a51c39edef98e93/LICENSE, sha256 316323176f93…). The page says: "Twig documentation is licensed under the new BSD license."

Second source: [Twig documentation, filter "raw" (3.x)](https://github.com/twigphp/Twig/blob/7d57e522ddebefa3e49d356a8a51c39edef98e93/doc/filters/raw.rst)  ·  license: BSD-3-Clause

Pinned source: `doc/filters/raw.rst` at 7d57e522ddebefa3e49d356a8a51c39edef98e93 (file sha256 272ecb0eb1b6…); published page: https://twig.symfony.com/doc/3.x/filters/raw.html

Copyright: Copyright (c) 2009-present by the Twig Team. License: BSD-3-Clause (full text: https://github.com/twigphp/Twig/blob/7d57e522ddebefa3e49d356a8a51c39edef98e93/LICENSE, sha256 316323176f93…). The page says: "Twig documentation is licensed under the new BSD license."

- FLAG: quotes a second source: Twig documentation, filter "nl2br" (3.x) (license BSD-3-Clause)
- FLAG: quotes a second source: Twig documentation, filter "raw" (3.x) (license BSD-3-Clause)
- FLAG: question 78% similar to cyber-twigraw-001
- FLAG: same document as cyber-symfonyremove-001, cyber-twigraw-001 (same split group)

### Question

In our Symfony blog, comments can contain line breaks and links, so the template shows them with `{{ comment.body|nl2br }}`. Comments come from any visitor and are stored exactly as typed. Is that safe?

### Answer

Yes, with `nl2br` in place of `raw`, each comment is escaped before it is shown. Twig's documentation for the filter says it inserts HTML line breaks before all newlines and pre-escapes the input before applying that transformation, so a `<script>` element or an `onclick` attribute in a comment comes out as literal text and only the `<br />` tags are real markup. The Symfony Cheat Sheet explains that Twig protects against XSS by escaping variables wrapped in `{{ }}`, and that the `raw` filter turns that escaping off for trusted HTML, which visitor comments are not.

Where `raw` sits is what matters. Applied to the comment itself, as in the old `{{ comment.body|raw }}`, it prints the visitor's markup unescaped. Appended after `nl2br`, as in `{{ comment.body|nl2br|raw }}`, it only stops a second escaping of text that `nl2br` has already escaped. Links in comments now show as plain text; making them clickable safely means rendering a limited format and passing it through a maintained sanitizer, not removing the escaping.

Test: render a comment whose first line is `<b>test</b>` and whose second line is `more`, and assert that the HTML output contains `&lt;b&gt;test&lt;/b&gt;<br />` followed by a newline and `more`.

### Claims to check against the source

1. **Claim:** Twig escapes output by default
   **Source says:** "Symfony comes by default with twig templates that automatically protect applications from XSS attacks by using output escaping to transform variables containing special characters by wrapping the variable with {{ }} statement."

2. **Claim:** raw disables escaping for trusted HTML
   **Source says:** "If you are rendering a variable that is trusted and contains HTML contents, you can use Twig raw filter to disable output escaping."

3. **Claim:** nl2br inserts line breaks
   **Twig documentation, filter "nl2br" (3.x) says:** "The nl2br filter inserts HTML line breaks before all newlines in a string"

4. **Claim:** nl2br escapes first
   **Twig documentation, filter "nl2br" (3.x) says:** "The nl2br filter pre-escapes the input before applying the transformation."

5. **Claim:** raw prevents escaping when it is the last filter
   **Twig documentation, filter "raw" (3.x) says:** "The raw filter marks the value as being "safe", which means that in an environment with automatic escaping enabled this variable will not be escaped if raw is the last filter applied to it"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Twig’s pinned documentation supports the key claim that nl2br escapes input before inserting line breaks. The proposed test checks the rendered HTML.
```

---

## 19. cyber-k8ssecret-002-safe

**cryptography / beginner / explanation**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001, cyber-dockerenv-001, cyber-dockerenv-002-safe (same split group)

### Question

We keep our Kubernetes `SealedSecret` manifests, including the production database password, in our private Git repository. The values were encrypted with `kubeseal` using the cluster's public key, and only the in-cluster Sealed Secrets controller holds the private key. Is this a safe way to store the password?

### Answer

Yes, what sits in Git is ciphertext that only your cluster's controller can turn back into the password. The Secrets Management cheat sheet describes this GitOps pattern: commit asymmetrically encrypted secrets to Git, with the `kubeseal` CLI encrypting a Kubernetes Secret into a `SealedSecret` custom resource and an in-cluster Sealed Secrets controller using its private key to decrypt it and create the standard Kubernetes Secret. Anyone reading the repository, a clone or a CI cache gets no password, because the private key never leaves the controller.

The protection now rests on that key. Back it up with the same care as the password, since losing it means sealing every secret again, and treat a leak of the key or its backup as a leak of every sealed value. A plain `Secret` manifest committed next to the sealed one, or a CI step that prints the unsealed Secret, would bypass it. Inside the cluster the value becomes an ordinary Secret, so the guide's advice to encrypt the orchestrator's secret storage and manage its keys still applies.

Test: seal a throwaway value with the same `kubeseal` setup, apply it to a lab namespace, and confirm the controller creates a Secret holding exactly that value; then apply the same manifest to a lab cluster whose controller has a different key and confirm it is not unsealed.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Limit the confidentiality claim to the sealed value committed to Git. Anyone holding the applicable private key, including a backup, can decrypt it. Keep the disposable-value test with the intended controller and a different-key controller.
```

---

## 20. cyber-agentmemory-002-safe

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aiagent-001, cyber-agentmemory-001, cyber-agentconfirm-001, cyber-agentconfirm-002-safe (same split group)

### Question

Our support assistant is an LLM agent with long-term memory. After each chat it saves a summary to that customer's own memory store, after a check that validates and redacts the content and caps its size, and each entry expires after 90 days. The application chooses the store from the authenticated customer's identity, and the agent pulls memories only from that store into a new conversation and treats them as data, not instructions. This helps it remember fixes that worked. Can content one customer stores reach another customer's conversation?

### Answer

No, memories are saved to and read from one customer's own store, and the application picks that store from the authenticated identity, not from anything said in the chat. Text one customer plants has no route into another customer's context, and one customer's details cannot surface in someone else's replies. The AI Agent Security cheat sheet defines memory poisoning as malicious data persisted in agent memory to influence future sessions or other users, and asks you to implement memory isolation between users and sessions, validate and sanitize data before storing it, and set expiration and size limits; your design does each.

This covers the boundary between customers. A customer can still store misleading content that affects their own later chats, which is why retrieved memories should stay untrusted data, as the guide says of all external data, and should never trigger tool calls by themselves. A shared store for fixes that worked, added later without review, would reopen the cross-customer path.

Test: in staging, have customer A's chat store a planted instruction and a made-up order number; as customer B, ask related questions and confirm neither appears in B's retrieved context or replies.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace “your design does each” with the precise claim that selecting the store from authenticated identity isolates memory **between customers**. Memory intentionally persists across the same customer’s sessions. Keep the narrowed question and its `secure · yes = problem · no` label.
```
