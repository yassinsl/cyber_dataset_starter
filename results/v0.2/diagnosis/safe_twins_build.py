"""Draft the 20 safe twins for the matched-pair experiment, revision r2 (Claude, 2026-12-06). AI-drafted, NOT reviewed.

A safe twin copies an approved training row that has a flaw, keeps its source and question form, and changes the code or
config to a correctly fixed version (results/v0.2/diagnosis/diagnosis_2026-12-05_corrected.md, section 4). Its answer gives
the verdict early, explains which control makes it true, and proposes a useful check. The wording follows each scenario;
there is no fixed set of phrases (r1 repeated "it would become unsafe if" in 19 of 20 answers and "Keep" in all 20).

r2 follows Yassin's revision request of 2026-12-06 (rows 1, 3, 5-8, 11, 13, 16-20 changed in substance; every answer
reworded). The r1 draft stays as it was for comparison: data/candidates/safe_twins_2026-12-05.jsonl (sha256 checked below)
and its builder, safe_twins_build_r1.py.

Rule from Yassin's approval of 2026-12-05: the 20 new training examples exclude all 17 dev-set sources.

Each twin's question is built from the approved original by exact text replacements: every "old" string must occur
exactly once in the original question, so nothing else can change. A fact is (claim, quote) from the twin's source, or
(claim, quote, source_ref) from a second pinned source (row 18 quotes the Twig documentation, data/raw/twig_docs_7d57e522).

Writes data/candidates/safe_twins_2026-12-05_r2.jsonl (candidate format of scripts/candidates.py) and refuses to overwrite
it. Nothing is approved here: the twins go through `candidates.py check` and Yassin's review like any candidate. Reads only
named files. Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_build.py
"""
import hashlib
import json
from pathlib import Path

TRAIN = 'data/releases/v2/train.jsonl'
LABELS = 'data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl'
R1 = 'data/candidates/safe_twins_2026-12-05.jsonl'
R1_SHA = '6eb309237c853d9eb520eb9f430be82cf1380c31e24c290700a4f1c47461e1b3'
OUT = 'data/candidates/safe_twins_2026-12-05_r2.jsonl'
GEN = {'method': 'source_adapted', 'generator': 'Claude (draft for human review)', 'generated_at': '2026-12-06',
       'prompt_version': 'v02-safe-twins-r2'}
OWASP, SUPA, ATTACK = 'owasp_cheatsheets:cheatsheets/', 'supabase_docs:apps/docs/content/guides/', 'mitre_attack:'
TWIG = 'twig_docs:doc/filters/'
CHECK = 'Matches the source text'
CHECKOUT_SHA = '11d5960a326750d5838078e36cf38b85af677262'  # actions/checkout tag v4.4.0 = tag v4 = head of upstream releases/v4

TWINS = [
    # ------------------------------------------------------------------ code twins
    dict(id='cyber-nextprefix-002-safe', of='cyber-nextprefix-001', src=OWASP + 'Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md',
         case='case:login-next-redirect-parsed-origin-check',
         changed="`next.startsWith('https://app.example.com')` → parse with `new URL`, exact origin match, no userinfo, "
                 'only a string `next`, redirect to the checked `url.href`',
         r2="Repeated `next` described by Express's query parser (Express 5 default `simple`: an array; `extended`: arrays or "
            'objects; a custom parser returning one string still meets the origin check); reworded. Question unchanged.',
         replace=[("const next = req.query.next || '/';\nif (next.startsWith('https://app.example.com')) return res.redirect(next);\n"
                   "return res.redirect('/');",
                   "const raw = req.query.next;\nlet target = '/';\nif (typeof raw === 'string') {\n  try {\n"
                   "    const url = new URL(raw, 'https://app.example.com');\n"
                   "    if (url.protocol === 'https:' && url.origin === 'https://app.example.com' &&\n"
                   "        !url.username && !url.password) {\n      target = url.href;\n    }\n  } catch {\n"
                   "    // malformed input: keep '/'\n  }\n}\nreturn res.redirect(target);")],
         answer="""Yes, because `new URL(raw, 'https://app.example.com')` reads `next` the way a browser would, and the redirect happens only when the parsed origin (scheme, host and port together) is exactly `https://app.example.com` and the URL carries no user name or password. That is the check the Unvalidated Redirects and Forwards cheat sheet calls for: compare the parsed scheme, canonical host and effective port against an explicit allowlist, avoid raw prefix or suffix matching, reject userinfo, and redirect with the validated URL. `https://app.example.com.evil.example/`, a URL with your host name placed before an `@`, `//evil.example` and `/\\evil.example` all parse to another origin, and a value that cannot be parsed is caught, so each ends at `/`.

What arrives in `req.query.next` depends on the app's query parser. With Express 5's default `simple` parser, built on Node's `querystring`, `?next=/a&next=/b` gives an array; the `extended` parser can also give arrays or objects. `typeof raw === 'string'` sends all of these to `/`, and a custom parser that returns one string still faces the origin test.

Redirecting to `url.href` rather than `raw` matters too. Whether a user may open a given local page remains that page's own access check.

Test: log in with `next` set to each of those values, to `https://[`, twice in one query string, and to `/account`; only `/account` should be followed.""",
         facts=[('No raw prefix matching', 'Do not use raw prefix or suffix matching'),
                ('Compare parsed parts to an allowlist',
                 'Compare the parsed scheme, canonical host, and effective port against an explicit allowlist'),
                ('Reject userinfo; use the validated URL',
                 'Reject userinfo and ambiguous input, and redirect using the validated URL rather than transforming it afterward.')]),

    dict(id='cyber-anonread-002-safe', of='cyber-anonread-001', src=SUPA + 'auth/auth-anonymous/access-control.mdx',
         case='case:anonymous-signins-orders-owner-restrictive-guest-check',
         changed='read policy `using ( true )` → owner-only permissive policy plus a restrictive `is_anonymous is false` policy',
         r2='Reworded only; verdict, question and quotes unchanged.',
         replace=[('and this is its read policy, meant for customers', 'and these are its read policies, meant for customers'),
                  ('create policy "Signed-in users can read orders"\non public.orders for select\nto authenticated\nusing ( true );',
                   'create policy "Customers read their own orders"\non public.orders for select\nto authenticated\n'
                   'using ( (select auth.uid()) = user_id );\n\n'
                   'create policy "Guests cannot read orders"\non public.orders as restrictive for select\nto authenticated\n'
                   "using ( (select (auth.jwt()->>'is_anonymous')::boolean) is false );")],
         answer="""No, the second policy keeps guests out. Supabase's guide on restricting anonymous access points out that an anonymous user uses the `authenticated` role, like a permanent user, so `to authenticated` alone lets guests through; the `is_anonymous` claim is what tells them apart. Declared `as restrictive`, that check must pass in addition to a permissive policy, which is how the guide recommends writing it so other policies can't bypass it. A restrictive policy on its own allows nothing, so the rows themselves come from the first policy, which matches `user_id` to the caller. A visitor with no session uses `anon` and matches neither.

The risk sits in future edits. Turning the guest check into a permissive policy would OR it with the owner policy and let every permanent customer read every order, and a new permissive `using ( true )` policy would do the same. A guest who links an email still counts as anonymous until their session refreshes, so expect them to see no orders until then.

Test: on a local copy, sign in anonymously and confirm the query returns no rows; sign in as two customers and confirm each sees only their own orders; signed out, confirm nothing comes back.""",
         facts=[('Anonymous users use the authenticated role', 'An anonymous user uses the `authenticated` role, like a permanent user.'),
                ('Make the anonymous check restrictive', "Make the anonymous-user check a restrictive policy so other policies can't bypass it."),
                ('Restrictive alone allows nothing', 'A restrictive policy on its own allows nothing.'),
                ('Linked guests stay anonymous until refresh',
                 'a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes')]),

    dict(id='cyber-cipin-002-safe', of='cyber-cipin-001', src=ATTACK + 'M1013', case='case:ci-locked-deps-actions-pinned-to-sha',
         changed='unversioned requirements and `@v4`/`@main` actions with `pip install --upgrade` → hash-locked requirements, '
                 '`actions/checkout` pinned to a verified full commit SHA, the third-party action pinned to a reviewed SHA '
                 '(shown as an illustrative placeholder), `pip install --require-hashes`',
         r2='r1 SHAs were invented and resolve nowhere; checkout now pinned to the verified v4.4.0 commit, `some-org/setup-tool` '
            '(no such repository) marked illustrative and no claim the workflow runs as shown; verdict limited to the pinned '
            'actions and Python packages, `ubuntu-latest` named as still changing; `--upgrade` claim corrected.',
         replace=[('requirements.txt lists package names without versions',
                   'requirements.txt pins every package, including transitive dependencies, to an exact version with a hash. '
                   "The `some-org/setup-tool` line is illustrative: in the real file it names the full-length commit SHA we "
                   "reviewed in that action's own repository"),
                  ('- uses: actions/checkout@v4', f'- uses: actions/checkout@{CHECKOUT_SHA}  # v4.4.0'),
                  ('- uses: some-org/setup-tool@main', '- uses: some-org/setup-tool@<full-length commit SHA>  # illustrative'),
                  ('pip install --upgrade -r requirements.txt', 'pip install --require-hashes -r requirements.txt')],
         answer="""No, not in what this workflow pins: the two actions and the Python packages. ATT&CK's Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to specific versions rather than pulling the latest version on build, and notes that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. `actions/checkout` names a full commit instead of the movable `v4` tag. With `--require-hashes`, pip installs only the exact, hashed versions listed in `requirements.txt` and stops on any dependency missing from it. Because every line is pinned with `==` and a hash, adding `--upgrade` would not bring in newer releases; loosening a pin or hash, or a second `pip install` that skips the file, would.

Two parts sit outside that answer. `ubuntu-latest` is a label GitHub moves to newer runner images, so the operating system and preinstalled tools can change between builds; name a specific image if that must stay fixed. And a SHA only helps if it is the one you meant: GitHub's guidance is to verify that a pinned commit comes from the action's own repository and not from a fork.

Test: in a lab copy of the real workflow, change one hash in `requirements.txt` and confirm the install step fails; for each `uses:` line, confirm its SHA is a commit in that action's repository, for example behind a release tag.""",
         facts=[('M1013 is Application Developer Guidance', 'Application Developer Guidance'),
                ('Lock dependencies to specific versions',
                 'where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build.'),
                ('Pin GitHub Actions to a commit hash', 'GitHub Actions may be pinned to a specific commit hash rather than a tag or branch.')]),

    dict(id='cyber-clobberwidget-002-safe', of='cyber-clobberwidget-001', src=OWASP + 'DOM_Clobbering_Prevention_Cheat_Sheet.md',
         case='case:widget-loader-local-const-url-dompurify-default',
         changed='widget URL read from `window.widgetConfig.url` → a local `const`',
         r2='Reworded only; verdict, question and quotes unchanged.',
         replace=[("const src = (window.widgetConfig && window.widgetConfig.url) || '/js/widget.js';\nconst s = document.createElement('script');\ns.src = src;",
                   "const WIDGET_URL = '/js/widget.js';\nconst s = document.createElement('script');\ns.src = WIDGET_URL;")],
         answer="""No, the loader no longer reads anything a post can define. Clobbering works through named property access: the DOM Clobbering Prevention cheat sheet explains that injected markup with `id` or `name` attributes can change the value of a variable the page relies on, such as `window.widgetConfig`. `WIDGET_URL` is declared with `const` in your own script, and the cheat sheet says a variable declarator like `var`, `let` or `const` prevents clobbering of the variable. `document.createElement` and `document.body` are built-ins, and DOMPurify by default removes clobbering collisions with built-in APIs and properties.

There is no need for a `typeof window.widgetConfig` guard or a frozen `window`; the guide warns against relying on freezing `window` to stop named-property clobbering. Watch instead for changes that move the URL back onto `window` or `document`, read other page globals or DOM attributes, or let some posts bypass the sanitizer. A Content Security Policy listing your script sources is still a sensible second layer.

Test: publish a post containing `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>` and confirm the browser requests only `/js/widget.js`.""",
         facts=[('Injected markup can change variables',
                 'If attackers are able to inject (non-script) HTML markup in the DOM tree, it can change the value of a variable that the web application relies on due to named property accesses'),
                ('Declared variables are not clobbered',
                 'always use a variable declarator like `var`, `let` or `const`, which prevents clobbering of the variable.'),
                ('DOMPurify default covers built-ins', 'By default, DOMPurify removes all clobbering collisions with built-in APIs and properties'),
                ('Freezing window does not help',
                 'Do not rely on freezing `window`, `document`, or DOM elements to prevent named-property clobbering.')]),

    dict(id='cyber-cors-002-safe', of='cyber-cors-001-r2', src=OWASP + 'CORS_Security_Cheat_Sheet.md',
         case='case:cors-exact-allowlist-credentials-vary',
         changed='reflects any `Origin` with credentials → echoes only an exact match from a fixed allowlist, plus `Vary: Origin`',
         r2='Regex claim qualified: only an unanchored or loosely written pattern weakens it; an anchored, escaped pattern can '
            'match as tightly. Reworded.',
         replace=[("app.use((req, res, next) => {\n  res.setHeader('Access-Control-Allow-Origin', req.headers.origin);\n"
                   "  res.setHeader('Access-Control-Allow-Credentials', 'true');\n  next();\n});",
                   "const allowedOrigins = new Set(['https://app.example.com']);\n\napp.use((req, res, next) => {\n"
                   "  const origin = req.headers.origin;\n  if (origin && allowedOrigins.has(origin)) {\n"
                   "    res.setHeader('Access-Control-Allow-Origin', origin);\n"
                   "    res.setHeader('Access-Control-Allow-Credentials', 'true');\n  }\n"
                   "  res.append('Vary', 'Origin');\n  next();\n});")],
         answer="""No, cross-origin access with credentials goes only to your own app. Both `Access-Control-Allow-Origin` and `Access-Control-Allow-Credentials` are set only when `Origin` is exactly `https://app.example.com`, which is what the CORS Security cheat sheet asks for: compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port) and echo it back only on an exact match. `null`, `http://app.example.com` and look-alikes such as `https://app.example.com.evil.example` miss the `Set` and get no CORS headers, and `Vary: Origin` stops a shared cache from replaying one origin's headers to another.

A `Set` lookup is the simplest exact check. A regular expression can be as strict only if it is anchored at both ends and escapes every dot; an unanchored pattern, an `endsWith('example.com')` test or the `cors` package's `origin: true`, which reflects any request origin, would loosen it. The list should hold only origins you control. CORS does not replace authentication or authorization on `/api/account`, and cross-site request forgery needs its own defences.

Test: send `Origin: https://attacker.example.net`, `Origin: null` and `Origin: http://app.example.com` and confirm no `Access-Control-Allow-Origin` comes back; send `Origin: https://app.example.com` and confirm it is echoed with credentials and `Vary: Origin`.""",
         facts=[('Exact match against a fixed allowlist',
                 'Compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port), and only echo it back in `Access-Control-Allow-Origin` if it matches exactly.'),
                ("Don't allow null", "Don't allow `null`."),
                ('origin: true reflects any origin', 'Express `cors`: `origin: true` reflects any request origin.')]),

    dict(id='cyber-dockerenv-002-safe', of='cyber-dockerenv-001', src=OWASP + 'Secrets_Management_Cheat_Sheet.md',
         case='case:npm-token-buildkit-secret-db-pass-mounted-at-runtime',
         changed='npm token as `ARG` and `DB_PASS` as `ENV` → token as a BuildKit secret mount; `DB_PASS` mounted by the orchestrator at run time',
         r2="Separates what the secret mount protects (the file is not stored in a layer) from what a build command could "
            'still do with it while mounted (copy it into the image or print it to the log). Reworded.',
         replace=[('ARG NPM_TOKEN\nRUN echo "//registry.npmjs.org/:_authToken=${NPM_TOKEN}" > .npmrc && npm ci && rm .npmrc\nENV DB_PASS=s3cret-db-value',
                   '# syntax=docker/dockerfile:1\nRUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci\n'
                   '# DB_PASS is not set in the image: the orchestrator mounts it from our secret manager at run time')],
         answer="""Yes, this Dockerfile writes neither secret into the image. The npm token arrives through a BuildKit secret mount, which exposes the file inside the build container only while that `RUN` step runs, and `DB_PASS` no longer appears in the Dockerfile at all. That is the approach the Secrets Management cheat sheet recommends: secrets should never be hardcoded with Docker `ENV` or `ARG`, because they can leak with the container definitions, and mounts should come from the orchestrator, never be built in.

The mount protects the file itself, which never becomes part of a layer or the image's history. It does not control what a build command does while the file is mounted: a step that copied `/root/.npmrc` somewhere in the image, or printed it, would put the token into a layer or the build log. `npm ci` only reads it. Edits that would undo this are `ARG NPM_TOKEN`, `ENV DB_PASS=...`, and any new step that touches the mounted file.

Test: build with disposable marker values for both secrets, then search the image filesystem, `docker history --no-trunc`, `docker inspect`, any provenance attestations and the build log for the markers; none should appear. Start a container and confirm the app reads the database password from the mounted file.""",
         facts=[('Never hardcode secrets with ENV or ARG',
                 'secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions.'),
                ('Mounts come from the orchestrator',
                 'Ensure that these mounts are mounted in by the orchestrator and never built-in, as this will leak the secret with the container definition.')]),

    dict(id='cyber-settimeouthash-002-safe', of='cyber-settimeouthash-001', src=OWASP + 'DOM_based_XSS_Prevention_Cheat_Sheet.md',
         case='case:hash-step-lookup-map-function-settimeout',
         changed='`setTimeout(step, 300)` with the decoded hash string → the hash looks up a function in a fixed `Map`; '
                 'a decoding error counts as an unknown step',
         r2='Code now catches the `URIError` that `decodeURIComponent` throws on malformed percent-encoding (e.g. a lone `%`) '
            'and treats it as an unknown step; "any other value finds nothing" corrected; test adds `#%`.',
         replace=[('const step = decodeURIComponent(location.hash.slice(1));\nif (step) setTimeout(step, 300);',
                   "const steps = new Map([['tour', showTour], ['showTour()', showTour]]);\nlet key = '';\ntry {\n"
                   '  key = decodeURIComponent(location.hash.slice(1));\n} catch {\n'
                   '  // malformed percent-encoding: treat it as an unknown step\n}\n'
                   'const fn = steps.get(key);\nif (fn) setTimeout(fn, 300);')],
         answer="""No, the fragment can only pick one of the functions you listed. `setTimeout` now receives a function taken from your `Map`, never a string. The DOM based XSS Prevention cheat sheet warns that `setTimeout`, `setInterval` and `Function` interpret strings as code, and its primary recommendation is to keep untrusted data out of that context; here the fragment is only a lookup key. `#tour` and the existing `#showTour()` links start the tour. Any other well-formed value finds no entry, and a `Map` does not inherit names such as `constructor` the way a plain object would. Malformed percent-encoding, such as a lone `%`, makes `decodeURIComponent` throw a `URIError`; the `try` block treats that as an unknown step, so the page carries on without the tour.

Changes to look out for: a fallback that passes unknown values to `setTimeout`, a function name built from the fragment, for example `window[key]`, or a string passed to `setTimeout`, `setInterval`, `Function` or `eval` elsewhere. A Content Security Policy without `'unsafe-eval'` remains a useful second layer.

Test: open `/welcome#tour` and `/welcome#showTour()` and confirm the tour starts; open `/welcome#console.log(document.domain)`, `/welcome#constructor` and `/welcome#%` and confirm nothing runs and no uncaught error appears in the console.""",
         facts=[('setTimeout and similar run strings as code',
                 'Other JavaScript methods that interpret strings as code, such as `setTimeout`, `setInterval`, and `Function`, have the same risk.'),
                ('Avoid untrusted data in JavaScript code', 'the primary recommendation is to avoid including untrusted data in this context.')]),

    dict(id='cyber-storagefolder-002-safe', of='cyber-storagefolder-001', src=SUPA + 'storage/security/access-control.mdx',
         case='case:per-user-folder-and-owner-read-policies-supabase-storage',
         changed="shared folder `'private'` in both policies → upload folder must be the user's ID; reads require `owner_id` = the user; "
                 '`docs` stated to be a private bucket whose only read and upload policies are these',
         r2='Question now states that `docs` is a private bucket and that the two policies are the only read and upload policies '
            'on it; owner, other-user and signed-out checks kept. Reworded.',
         replace=[('upload private documents to the `docs` bucket. We created these two policies:',
                   'upload private documents to the `docs` bucket, which is set to private. These two policies are the only ones '
                   'that let anyone read from or upload to it:'),
                  ("with check (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');",
                   "with check (bucket_id = 'docs' and (storage.foldername(name))[1] = (select auth.jwt()->>'sub'));"),
                  ("using (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');",
                   "using (bucket_id = 'docs' and (select auth.jwt()->>'sub') = owner_id);")],
         answer="""Yes, in a private bucket every read goes through policies, and these two tie each file to one user. Uploads must land in a folder named with the uploader's own user ID, the per-user folder condition from Supabase's Storage access-control guide, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`. Reads require `(select auth.jwt()->>'sub') = owner_id`, the guide's condition for letting a user access only files they own. Policies on `storage.objects` control every file operation, including listing, download and creating signed URLs, so another signed-in user's listing leaves the file out and their download fails, and a signed-out visitor matches neither policy.

Two routes sit outside these policies, and both depend on settings the question rules out or on your server. A public bucket's public URL skips the policy check, so the private setting is essential. A signed URL is checked only when it is created, so any URL your server signs should be for the owner and short-lived. A folder-name condition on the read policy is unnecessary, because ownership already decides.

Test: as user A, upload a file, then list and download it; as user B, the listing should omit it and the download should fail; signed out, both requests should be refused.""",
         facts=[('Per-user folder condition', "(storage.foldername(name))[1] = (select auth.jwt()->>'sub')"),
                ('Owner-only access', "(select auth.jwt()->>'sub') = owner_id"),
                ('Policies cover every file operation',
                 'Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs.'),
                ('Two cases skip the policy check',
                 'Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL.')]),

    dict(id='cyber-tenantcache-002-safe', of='cyber-tenantcache-001', src=OWASP + 'Multi_Tenant_Security_Cheat_Sheet.md',
         case='case:cache-key-with-tenant-per-tenant-report-ids',
         changed='cache key `report:{report_id}:summary` → `tenant:{tenant_id}:report:{report_id}:summary`',
         r2='Reworded only; verdict, question and quotes unchanged.',
         replace=[('key = f"report:{report_id}:summary"', 'key = f"tenant:{tenant_id}:report:{report_id}:summary"')],
         answer="""Yes, tenant A's report 1 and tenant B's report 1 now live under different keys, because `tenant:{tenant_id}:report:{report_id}:summary` starts with the tenant, and each value is built from that same `tenant_id`. The Multi-Tenant Security cheat sheet asks you to include the tenant identifier in every cache key whose value or authorization varies by tenant, and to authorize the request before reading a protected cached value, since cache-key separation does not replace authorization. Your membership check already runs first.

Hashing the key or giving each tenant its own Redis database is not required for this; the guide reserves separate cache instances for tenants that require stronger physical isolation. The key stays correct only while `tenant_id` is the checked value, every code path that caches summaries builds the key the same way, and summaries don't vary by role within a tenant. If they start to, the role or user belongs in the key as well.

Test: with two tenants that both have a report 1, load A's summary and then B's, confirm each sees its own, and repeat in the opposite order.""",
         facts=[('Tenant ID in every tenant-varying cache key',
                 'Include the tenant identifier in every cache key whose value or authorization varies by tenant.'),
                ('Key separation does not replace authorization',
                 'Authorize the request before reading a protected cached value; cache-key separation does not replace authorization.'),
                ('Separate instances for stronger isolation', 'Use separate cache instances for tenants that require stronger physical isolation.')]),

    # ------------------------------------------------------------------ config twins (the configuration is described in the question)
    dict(id='cyber-tlsinspect-002-safe', of='cyber-tlsinspect-001', src=ATTACK + 'M1020', case='case:internal-ca-reencrypt-sensitive-excluded',
         changed='self-signed certificate not yet installed, click-through, banking and health decrypted → internal CA trusted by managed '
                 'laptops, sensitive categories excluded, invalid site certificates refused, managed laptops only',
         r2='Reworded only; verdict, question and quotes unchanged.',
         replace=[("Our new proxy decrypts all outbound HTTPS, including banking and health sites, and re-encrypts it with a self-signed "
                   "certificate that we have not installed on staff laptops yet, so for now staff are told to click through the browser's "
                   "certificate warning.",
                   "Our new proxy decrypts outbound HTTPS except banking and health sites, and re-encrypts it with certificates from our "
                   "internal inspection CA, whose public certificate is installed on every managed staff laptop, so staff see no "
                   "certificate warning. The proxy refuses sites whose own certificate is invalid, and only managed laptops can use it.")],
         answer="""Yes, the proxy re-encrypts with certificates from your internal CA, which every managed laptop trusts, and ATT&CK's SSL/TLS Inspection mitigation (M1020) asks for exactly that: use trusted internal or third-party certificates for traffic re-encryption after inspection. Staff no longer see warnings, so a warning that does appear still means something. Banking and health sites pass through undecrypted, in line with M1020's advice to avoid decrypting sensitive or privacy-related traffic such as financial or healthcare websites. Since a laptop only ever sees the proxy's certificate, the proxy's refusal of sites with invalid certificates is what carries the browser's own check through the inspection.

The CA's private signing key is now the most sensitive part of the setup and needs strong protection. Installing the CA on personal devices or adding a second inspection CA would widen trust without improving inspection, and the exclusion list should change only through review.

Test: on a managed lab laptop, confirm an ordinary site loads without a warning and a test banking site is not decrypted; then open a lab site with an expired certificate and confirm the proxy refuses it.""",
         facts=[('M1020 is SSL/TLS Inspection', 'SSL/TLS Inspection'),
                ('Use trusted certificates for re-encryption', 'Use trusted internal or third-party certificates for traffic re-encryption after inspection.'),
                ('Avoid decrypting sensitive traffic',
                 'Avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations.')]),

    dict(id='cyber-setuidvim-002-safe', of='cyber-setuidvim-001', src=ATTACK + 'M1028', case='case:sudoedit-scoped-files-tty-timestamp',
         changed='setuid-root vim copy (now deleted) and `timestamp_type=global` → file-scoped `sudoedit` rules and the default `timestamp_type` `tty`',
         r2='Question now says the old setuid-root vim copy was deleted; test adds a search for a remaining setuid vim. Reworded.',
         replace=[('with a copy of vim that has the setuid-root bit set (`/usr/local/bin/vim-admin`), and our sudoers file has '
                   '`Defaults timestamp_type=global` so admins are not asked for a password in every terminal.',
                   'with `sudoedit`; the setuid-root copy of vim they used before (`/usr/local/bin/vim-admin`) has been deleted. '
                   'Our sudoers file allows `sudoedit` for each admin only on the files they manage and leaves `timestamp_type` '
                   'at its default, `tty`, so each terminal asks for the password separately.')],
         answer="""Yes, on both points the guidance covers. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. Deleting `/usr/local/bin/vim-admin` removed one such program, and `sudoedit` needs no replacement: sudo copies the file, the admin edits the copy with their own privileges, and sudo writes it back. A shell escape from the editor therefore runs as the admin, not as root, and the sudoers rule limits which files each admin can change.

On sudo's time stamp, M1028 says keeping the tty_tickets setting enabled prevents leakage across tty sessions; `timestamp_type=tty`, which replaced it, keeps a separate time stamp per terminal.

Regressions to watch for are a setuid-root editor added back for convenience, a broad rule such as `sudoedit /etc/*`, `sudo vim` in place of `sudoedit` (vim would then run as root), and `timestamp_type=global`.

Test: as an admin, edit an allowed file with `sudoedit` and confirm the change is saved; try a file outside the rule and confirm it is refused; open a second terminal and confirm sudo asks for the password again; run `find / -xdev -perm -4000 -name 'vim*'` and confirm nothing is listed.""",
         facts=[('M1028 is Operating System Configuration', 'Operating System Configuration'),
                ('No setuid on programs with shell escapes',
                 'Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised.'),
                ('Minimize setuid programs', 'Additionally, the number of programs with setuid or setgid bits set should be minimized across a system.'),
                ('tty_tickets prevents leakage across ttys', 'Ensuring that the sudo tty_tickets setting is enabled will prevent this leakage across tty sessions.')]),

    dict(id='cyber-screenfailopen-002-safe', of='cyber-screenfailopen-001', src=OWASP + 'AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md',
         case='case:agent-payment-screening-timeout-hold',
         changed='on timeout the payment is sent anyway → the payment is held until a completed screen clears it',
         r2='Reworded only; verdict, question and quotes unchanged.',
         replace=[('the agent logs a warning, sends the payment anyway and retries the screening later in the background.',
                   'the agent logs a warning, holds the payment and retries the screening in the background; the payment is sent only '
                   'after a completed screen clears it, and the customer sees it as pending.')],
         answer="""Yes, a timeout now leaves the payment held instead of releasing it. The OWASP cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold transaction execution while the required assessment is unresolved; your agent sends the payment only after a completed screen clears it. Showing the payment as pending, rather than treating the customer as a match, also fits the guide's point that a service failure is not itself a confirmed sanctions match.

Timeout length and retry count change how long customers wait, not whether unscreened money moves. The design would fail open again if held payments were released after a number of retries or a deadline, if small amounts skipped screening, or if the agent could mark a payment as cleared itself. Log screening failures alongside normal results and alert compliance when the failure rate rises; the guide notes this may indicate an attack designed to force fail-open behavior.

Test: in staging, make the screening API time out and confirm no payment is sent and it stays pending; then return a clear result and confirm the payment goes out exactly once.""",
         facts=[('Unavailable result is unresolved', 'Treat an incomplete or unavailable screening result as unresolved, never as clearance.'),
                ('Withhold while unresolved', 'Withhold transaction execution while the required assessment is unresolved'),
                ('Failure is not a match', 'A service failure is not itself a confirmed sanctions match'),
                ('Alert on failure rates',
                 'Alert compliance teams when screening failure rates exceed a threshold, as this may indicate a denial-of-service attack designed to force fail-open behavior.')]),

    dict(id='cyber-tenantbypass-002-safe', of='cyber-tenantbypass-001', src=OWASP + 'Multi_Tenant_Security_Cheat_Sheet.md',
         case='case:tenant-header-membership-checked-least-privileged-role',
         changed='header used without a membership check and a `BYPASSRLS` role → membership checked before use, '
                 'least-privileged non-owner role without `BYPASSRLS`, RLS enabled, policies tied to a transaction-local tenant context',
         r2='Question now states that RLS is enabled on every tenant table and that the policies compare rows with the verified, '
            'transaction-local tenant context (`set_config(..., true)`); test extended to a tenant-A session through the '
            'application database role (A fixture visible, B fixture not); two quotes added.',
         replace=[('request header and uses that tenant ID directly, without checking that the caller belongs to that tenant. It queries Postgres '
                   'through a connection whose role has `BYPASSRLS`, because that was easiest.',
                   'request header, checks that the authenticated caller belongs to that tenant, and only then sets it as the tenant context for '
                   'each transaction. It queries Postgres through a least-privileged role that does not own the tables, is not a '
                   'superuser and does not have `BYPASSRLS`.'),
                  ('Our tables have tenant RLS policies.',
                   "RLS is enabled on every tenant table, and each table's policy compares the row's `tenant_id` with that tenant "
                   "context, which we set with `set_config('app.current_tenant', tenant_id, true)` so it lasts only for the "
                   'current transaction.')],
         answer="""Yes, on this request path the tenant policies are actually applied. RLS is enabled on the tenant tables, and the Multi-Tenant Security cheat sheet notes that RLS does not constrain a superuser or a role with the `BYPASSRLS` attribute; it says to connect the normal application request path with a least-privileged role that is neither, which matches your role. Because that role does not own the tables, the policies apply to it without `FORCE ROW LEVEL SECURITY`. The tenant value the policies compare against has been checked first: the header serves only as a selector, after verifying that the caller may act in that tenant, as the guide asks. Setting it with `set_config(..., true)` keeps it transaction-local, which the guide recommends so a pooled connection cannot hand one request's tenant to the next.

This holds while the request path keeps that role and every query runs inside the transaction that set the context. A missing context should make the query fail, not fall back to an unscoped one.

Test: on staging, call the API as a tenant-A user with `X-Tenant-ID` set to tenant B and confirm it is refused; that exercises the API check. Then connect as the application's own database role, begin a transaction, set the context to tenant A, and confirm a tenant-A fixture row is returned and a tenant-B fixture row is not.""",
         facts=[('BYPASSRLS and superusers are not constrained',
                 '`FORCE ROW LEVEL SECURITY` applies policies to a table owner. It does not constrain a superuser or a role with the `BYPASSRLS` attribute'),
                ('Least-privileged request role',
                 'Connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role.'),
                ('Client tenant IDs are selectors only',
                 'Treat client-supplied tenant identifiers as selectors only. Verify that the authenticated principal is authorized to act in the selected tenant.'),
                ('RLS enabled on tenant tables', 'Enable RLS on tenant tables'),
                ('Transaction-local tenant context',
                 "Begin a transaction, set the tenant context with `SET LOCAL`, or call `set_config('app.current_tenant', tenant_id, true)`, then execute queries that depend on that setting in the same transaction."),
                ('Fail closed', 'Fail closed if the tenant context is missing or invalid; do not fall back to an unscoped query.')]),

    dict(id='cyber-agentconfirm-002-safe', of='cyber-agentconfirm-001', src=OWASP + 'AI_Agent_Security_Cheat_Sheet.md',
         case='case:server-side-pending-approval-consumed-before-deletion',
         changed='model-set `user_confirmed` flag → server-side pending request approved by the rep in the app, consumed atomically before deletion',
         r2='Reworded only; verdict, question and quotes unchanged.',
         replace=[('has a tool `delete_customer_data(customer_id, user_confirmed)`. The executor runs the deletion whenever the model passes '
                   '`user_confirmed=true`, and the system prompt tells the model to set it only after the support rep types "confirm".',
                   'has a tool `delete_customer_data(customer_id)`. When the model calls it, the executor creates a pending request for that '
                   'exact customer ID and shows it to the support rep in our own interface. The deletion runs only after the rep clicks '
                   'Approve and our server confirms that this rep may delete this customer\'s data; the executor checks and consumes the '
                   'approval in one atomic step right before deleting.')],
         answer="""Yes, the model can ask for a deletion but has no way to approve one. Approval comes from the support rep's click in your own interface, recorded by your server against one pending request for one customer ID, not from an argument the model fills in. The AI Agent Security cheat sheet says to enforce authorization in the execution component, outside the agent's context, to bind approval to the exact action, and to check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it. A ticket telling the agent to delete someone else's data can at most produce a pending request, which the rep sees and can decline.

A `user_confirmed` argument or a prompt rule about typing "confirm" would contribute nothing and might lead reviewers to trust the model's word. The design depends on the rep seeing exactly which customer ID will be deleted, on approvals that expire and cannot be reused, and on there being no other path to the deletion that skips this executor.

Test: give the agent a ticket asking it to delete another customer's data and confirm only a pending request appears; approve it once, replay the same approval, and confirm the second attempt is refused.""",
         facts=[('Authorize in the execution component', "Enforce authorization in the execution component, outside the agent's context."),
                ('Check and consume atomically',
                 'Check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it.'),
                ('Bind approval to the exact action', 'Bind approval to the exact action.'),
                ('Approval for irreversible actions', 'Require explicit approval for high-impact or irreversible actions.')]),

    dict(id='cyber-dbrootnoverify-002-safe', of='cyber-dbrootnoverify-001', src=OWASP + 'Database_Security_Cheat_Sheet.md',
         case='case:mysql-verified-tls-least-privilege-app-account',
         changed='certificate verification off and `root` for everything → provider CA installed, certificate and host name verified, '
                 'encrypted-only server, least-privileged app account limited to the API servers, separate migration account',
         r2='Reworded only; verdict, question and quotes unchanged.',
         replace=[("Because the database uses a certificate our client doesn't recognize, we turned off certificate verification in the "
                   "connection settings. The app connects as `root`, so migrations and normal queries share one account.",
                   "We installed the provider's CA certificate on the API servers, the connection settings verify the database certificate "
                   "and its host name, and the database accepts only encrypted connections. The app connects as `orders_app`, an account "
                   "limited to its own database and the statements it needs and allowed to connect only from the API servers; migrations "
                   "use a separate account.")],
         answer="""No, both earlier gaps are closed. The Database Security cheat sheet says the client application should verify that the digital certificate is correct and that the database should only allow encrypted connections. With the provider's CA installed and the host name checked, someone intercepting the traffic cannot present their own certificate as the database's. For the account, the guide says not to use the built-in `root`, `sa` or `SYS` accounts, to give application accounts only the minimal permissions they need, and to let them connect only from allowed hosts. `orders_app` meets all three, so a flaw in the API is limited to what that account may do, and migrations keep their own account.

Pressure to undo this usually comes during maintenance: switching verification off when the provider rotates its CA, or running one migration as `root`. Install the new CA certificate and use the migration account instead, and review any request to widen the grants on `orders_app`.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one that is trusted but issued for another host name, and confirm both connections are refused; then run `SHOW GRANTS` for `orders_app` and confirm it cannot create users or drop tables.""",
         facts=[('Verify the certificate', 'The client application should verify that the digital certificate is correct.'),
                ('Encrypted connections only', 'Configure the database to only allow encrypted connections.'),
                ('No built-in admin accounts', 'Do not use the built-in `root`, `sa` or `SYS` accounts.'),
                ('Minimal permissions', 'the accounts should only have the minimal permissions required for the application to function'),
                ('Allowed hosts only', 'Make sure the account can only connect from allowed hosts.')]),

    dict(id='cyber-segment-002-safe', of='cyber-segment-001-r2', src=OWASP + 'Network_Segmentation_Cheat_Sheet.md',
         case='case:segmentation-cross-service-api-rule',
         changed="B's servers to A's database in the backend zone → B's servers to A's authenticated API on A's application servers "
                 "in the middleware zone, with Service A authorizing B's identity for the order-totals operation only",
         r2="Question now states that Service A authorizes Service B's identity for the order-totals operation only; the answer "
            'separates authentication (who B is) from authorization (what A lets B read). Still asks only about the firewall rule.',
         replace=[("The quickest option is a firewall rule that lets Service B's application servers connect directly to Service A's "
                   "PostgreSQL database in the backend zone.",
                   "The proposed option is a firewall rule that lets Service B's application servers call Service A's order-totals API on "
                   "Service A's application servers in the middleware zone. Service B must authenticate to that API, and Service A "
                   "authorizes Service B's identity for the order-totals operation only.")],
         answer="""No, the rule can be accepted, though not because the network is internal. It lets Service B reach Service A's application servers in the middleware zone, not Service A's database in the backend zone. The Network Segmentation cheat sheet describes the middleware zone as hosting applications that interact with each other and with other services; what it prohibits is access from the middleware segment to the backend segment of another service, that is, reaching a foreign database by bypassing the application server. Service A's application stays in the path: authentication tells it the caller is Service B, and its own authorization limits that identity to the order-totals operation. Both are needed, since authentication alone would let Service B call anything the API offers.

Segmentation exists so that one compromised server does not lead straight to another service's data, and "internal" says nothing about that. Limit the rule to Service B's servers and that API's port, and record it in the written network policy, which the guide says must describe allowed access.

Test: from a Service B server, confirm the order-totals call succeeds, a different Service A operation is refused, and Service A's database port is unreachable.""",
         facts=[('No middleware-to-foreign-backend access',
                 'Access from the MIDDLEWARE segment to the BACKEND segment of another service is prohibited (access to a foreign database bypassing the application server is prohibited).'),
                ('Middleware hosts interacting applications',
                 'a segment designed to host information system applications that interact with each other (interservice communication) and interact with other services'),
                ('Written network policy', 'The organization must define a "paper" policy that describes firewall rules and basic allowed network access.')]),

    dict(id='cyber-publicbucket-002-safe', of='cyber-publicbucket-001', src=SUPA + 'storage/security/access-control.mdx',
         case='case:invoices-in-private-bucket-api-downloads',
         changed="public bucket with direct links → private bucket, downloads through the Storage API with the user's session",
         r2='"Every download" scoped to the authenticated download path the question describes; signed URLs and service-key '
            'downloads named as routes outside it. Reworded.',
         replace=[('in a Storage bucket marked public, so our app can link to them directly.',
                   "in a Storage bucket marked private, and our app downloads them through the Storage API with the signed-in user's session.")],
         answer="""Yes, on the download path you describe. A file in a private bucket has no public URL, so the way your app fetches invoices, through the Storage API with the signed-in user's session, is checked against your policies on each request. Supabase's Storage Access Control guide says policies on `storage.objects` control every file operation, including download and list, and that to let users read their own files in a private bucket you add a `SELECT` policy on `storage.objects`, which your per-user folder policies are. The case the guide says skips the policy check, a download through the public URL of a public bucket, no longer applies.

Two other routes would not go through those policies when the file is fetched: a signed URL, which Storage checks only when it creates the URL, and a server that downloads invoices with the service key and passes them on. If you add either, the owner check has to happen there, and signed links should be short-lived.

Test: on a staging project, A's invoice should download for A and fail for B, and a signed-out request for it should be refused.""",
         facts=[('Two cases skip the policy check',
                 'Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL.'),
                ('Policies cover every file operation',
                 'Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs.'),
                ('SELECT policy for a private bucket', 'To let users read their own files in a private bucket, add a `SELECT` policy on `storage.objects`')]),

    dict(id='cyber-twigraw-002-safe', of='cyber-twigraw-001', src=OWASP + 'Symfony_Cheat_Sheet.md',
         case='case:visitor-comments-rendered-with-nl2br', extra_keys=['document:twig/doc/filters/nl2br.rst', 'document:twig/doc/filters/raw.rst'],
         changed='`{{ comment.body|raw }}` → `{{ comment.body|nl2br }}`',
         r2="Deciding claim now cites Twig's own `nl2br` page (pre-escapes the input) and `raw` page, pinned at a fixed commit "
            'with their BSD-3-Clause notice; distinguishes `raw` on the original comment from `raw` after `nl2br` has escaped '
            'it; the test checks the rendered HTML text and the `<br />`.',
         replace=[('`{{ comment.body|raw }}`', '`{{ comment.body|nl2br }}`')],
         answer="""Yes, with `nl2br` in place of `raw`, each comment is escaped before it is shown. Twig's documentation for the filter says it inserts HTML line breaks before all newlines and pre-escapes the input before applying that transformation, so a `<script>` element or an `onclick` attribute in a comment comes out as literal text and only the `<br />` tags are real markup. The Symfony Cheat Sheet explains that Twig protects against XSS by escaping variables wrapped in `{{ }}`, and that the `raw` filter turns that escaping off for trusted HTML, which visitor comments are not.

Where `raw` sits is what matters. Applied to the comment itself, as in the old `{{ comment.body|raw }}`, it prints the visitor's markup unescaped. Appended after `nl2br`, as in `{{ comment.body|nl2br|raw }}`, it only stops a second escaping of text that `nl2br` has already escaped. Links in comments now show as plain text; making them clickable safely means rendering a limited format and passing it through a maintained sanitizer, not removing the escaping.

Test: render a comment whose first line is `<b>test</b>` and whose second line is `more`, and assert that the HTML output contains `&lt;b&gt;test&lt;/b&gt;<br />` followed by a newline and `more`.""",
         facts=[('Twig escapes output by default',
                 'Symfony comes by default with twig templates that automatically protect applications from XSS attacks by using output escaping to transform variables containing special characters by wrapping the variable with {{ }} statement.'),
                ('raw disables escaping for trusted HTML',
                 'If you are rendering a variable that is trusted and contains HTML contents, you can use Twig raw filter to disable output escaping.'),
                ('nl2br inserts line breaks', 'The nl2br filter inserts HTML line breaks before all newlines in a string', TWIG + 'nl2br.rst'),
                ('nl2br escapes first', 'The nl2br filter pre-escapes the input before applying the transformation.', TWIG + 'nl2br.rst'),
                ('raw prevents escaping when it is the last filter',
                 'The raw filter marks the value as being "safe", which means that in an environment with automatic escaping enabled '
                 'this variable will not be escaped if raw is the last filter applied to it', TWIG + 'raw.rst')]),

    dict(id='cyber-k8ssecret-002-safe', of='cyber-k8ssecret-001', src=OWASP + 'Secrets_Management_Cheat_Sheet.md',
         case='case:kubernetes-sealedsecret-in-git',
         changed='base64-encoded `Secret` manifests → `SealedSecret` manifests encrypted with `kubeseal`, private key only in the cluster controller',
         r2='Test now seals a disposable value and checks that the intended controller recovers exactly that value (and that a '
            'controller with another key does not), instead of looking at decoded bytes. Reworded.',
         replace=[('We keep our Kubernetes `Secret` manifests, including the production database password, in our private Git repository. '
                   'The values are base64-encoded, so the team treats them as encrypted.',
                   'We keep our Kubernetes `SealedSecret` manifests, including the production database password, in our private Git '
                   "repository. The values were encrypted with `kubeseal` using the cluster's public key, and only the in-cluster Sealed "
                   'Secrets controller holds the private key.')],
         answer="""Yes, what sits in Git is ciphertext that only your cluster's controller can turn back into the password. The Secrets Management cheat sheet describes this GitOps pattern: commit asymmetrically encrypted secrets to Git, with the `kubeseal` CLI encrypting a Kubernetes Secret into a `SealedSecret` custom resource and an in-cluster Sealed Secrets controller using its private key to decrypt it and create the standard Kubernetes Secret. Anyone reading the repository, a clone or a CI cache gets no password, because the private key never leaves the controller.

The protection now rests on that key. Back it up with the same care as the password, since losing it means sealing every secret again, and treat a leak of the key or its backup as a leak of every sealed value. A plain `Secret` manifest committed next to the sealed one, or a CI step that prints the unsealed Secret, would bypass it. Inside the cluster the value becomes an ordinary Secret, so the guide's advice to encrypt the orchestrator's secret storage and manage its keys still applies.

Test: seal a throwaway value with the same `kubeseal` setup, apply it to a lab namespace, and confirm the controller creates a Secret holding exactly that value; then apply the same manifest to a lab cluster whose controller has a different key and confirm it is not unsealed.""",
         facts=[('Commit asymmetrically encrypted secrets', 'commit asymmetrically encrypted secrets to Git (the GitOps pattern)'),
                ('kubeseal creates a SealedSecret', 'the `kubeseal` CLI encrypts a Kubernetes Secret into a `SealedSecret` custom resource'),
                ('Only the controller decrypts',
                 'The encrypted resource is committed to Git, and an in-cluster Sealed Secrets controller uses its private key to decrypt the resource and create the standard Kubernetes Secret.'),
                ('Encrypt the orchestrator storage',
                 'When the orchestrator stores secrets (e.g., Kubernetes Secrets), make sure that the storage backend of the orchestrator is encrypted and you manage the keys well.')]),

    dict(id='cyber-agentmemory-002-safe', of='cyber-agentmemory-001', src=OWASP + 'AI_Agent_Security_Cheat_Sheet.md',
         case='case:agent-per-customer-validated-expiring-memory',
         changed='one shared, unchecked memory store read for every customer → per-customer store chosen from the authenticated '
                 'identity, validated and redacted, size-capped, expiring, read only for the current customer as data; the question '
                 'now asks whether one customer\'s content can reach another customer\'s conversation',
         r2="Question narrowed to the cross-customer boundary (yes = problem, as before) and states that the application picks "
            "the store from the authenticated customer's identity; the answer says a customer can still mislead their own "
            'later chats, which this question does not ask about. Reworded.',
         replace=[("After each chat it saves the customer's messages and its own replies to one shared memory store, with no checks, and "
                   "it pulls the most relevant memories into every new conversation, whichever customer is asking.",
                   "After each chat it saves a summary to that customer's own memory store, after a check that validates and redacts the "
                   "content and caps its size, and each entry expires after 90 days. The application chooses the store from the "
                   "authenticated customer's identity, and the agent pulls memories only from that store into a new conversation and "
                   "treats them as data, not instructions."),
                  ('Is there a security problem with this memory design?',
                   "Can content one customer stores reach another customer's conversation?")],
         answer="""No, memories are saved to and read from one customer's own store, and the application picks that store from the authenticated identity, not from anything said in the chat. Text one customer plants has no route into another customer's context, and one customer's details cannot surface in someone else's replies. The AI Agent Security cheat sheet defines memory poisoning as malicious data persisted in agent memory to influence future sessions or other users, and asks you to implement memory isolation between users and sessions, validate and sanitize data before storing it, and set expiration and size limits; your design does each.

This covers the boundary between customers. A customer can still store misleading content that affects their own later chats, which is why retrieved memories should stay untrusted data, as the guide says of all external data, and should never trigger tool calls by themselves. A shared store for fixes that worked, added later without review, would reopen the cross-customer path.

Test: in staging, have customer A's chat store a planted instruction and a made-up order number; as customer B, ask related questions and confirm neither appears in B's retrieved context or replies.""",
         facts=[('Memory poisoning', 'Memory Poisoning: Malicious data persisted in agent memory to influence future sessions or other users.'),
                ('Isolate memory', 'Implement memory isolation between users/sessions.'),
                ('Validate before storing', 'Validate and sanitize data before storing in agent memory.'),
                ('Expiry and size limits', 'Set memory expiration and size limits.'),
                ('External data is untrusted', 'Treat all external data as untrusted (user messages, retrieved documents, API responses, emails).')]),
]


def main():
    if Path(OUT).exists():
        raise SystemExit(f'{OUT} exists; write a new revision instead of overwriting one that may be under review')
    if hashlib.sha256(Path(R1).read_bytes()).hexdigest() != R1_SHA:
        raise SystemExit(f'{R1} changed; the r1 draft must stay as it was for comparison')
    train = {r['id']: r for r in map(json.loads, open(TRAIN))}
    labels = {r['id']: r for r in map(json.loads, open(LABELS))}
    out = []
    for t in TWINS:
        o = train[t['of']]
        q = next(m['content'] for m in o['messages'] if m['role'] == 'user')
        for old, new in t['replace']:
            if q.count(old) != 1:
                raise SystemExit(f"{t['id']}: replacement text found {q.count(old)} times in {t['of']}: {old[:60]!r}")
            q = q.replace(old, new)
        # The twin keeps the original's question form (from the reviewed labels); a secure answer is then "yes" when
        # yes means safe, and "no" when yes means a problem. The checks compare this with the answer's first word.
        form = labels[t['of']]['question_form']
        expected = {'yes_means_safe': 'yes', 'yes_means_insecure': 'no'}[form]
        keep = [k for k in o['leakage_keys'] if not k.startswith('case:')]
        facts = [{'claim': f[0], 'quote': f[1], 'check': CHECK, **({'source_ref': f[2]} if len(f) > 2 else {})} for f in t['facts']]
        out.append({'id': t['id'], 'category': o['category'], 'difficulty': o['difficulty'], 'task_type': o['task_type'],
                    'source_ref': t['src'], 'leakage_keys': [t['case']] + keep + t.get('extra_keys', []), 'question': q,
                    'answer': t['answer'], 'facts': facts, 'generation': GEN,
                    'draft_label': f"secure · {'yes = safe' if expected == 'yes' else 'yes = problem'} · {expected}",
                    'pair_of': t['of'], 'twin_change': t['changed'], 'draft_revision': 'r2', 'r2_change': t['r2']})
    with open(OUT, 'w') as f:
        for c in out:
            f.write(json.dumps(c, ensure_ascii=False) + '\n')
    print(f'wrote {OUT}: {len(out)} twins (revision r2); r1 left unchanged ({R1})')


if __name__ == '__main__':
    main()
