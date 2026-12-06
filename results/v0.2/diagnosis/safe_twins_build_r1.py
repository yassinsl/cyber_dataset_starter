"""FROZEN COPY of the revision-r1 builder, kept on 2026-12-06 for comparison; the current builder is safe_twins_build.py (r2).
It still writes the r1 file it made: data/candidates/safe_twins_2026-12-05.jsonl.

Draft the 20 safe twins for the matched-pair experiment (Claude, 2026-12-05). AI-drafted, NOT reviewed.

A safe twin copies an approved training row that has a flaw, keeps the same question and the same source, and changes
only the code or config to a correctly fixed version (results/v0.2/diagnosis/diagnosis_2026-12-05_corrected.md,
section 4). Its answer gives the verdict in the first sentence, names the deciding detail, says to keep it and names
lookalike additions that would not help, says what would make it unsafe later, and gives a test.

Rule from Yassin's approval of 2026-12-05: the 20 new training examples exclude all 17 dev-set sources.

Each twin's question is built from the approved original by exact text replacements: every "old" string must occur
exactly once in the original question, so nothing else can change. Twin 1 is the existing proposal
(proposed_example_nextprefix_safe_twin.json, draft r2), copied unchanged.

Writes data/candidates/safe_twins_2026-12-05.jsonl (candidate format of scripts/candidates.py). Nothing is approved
here: the twins go through `candidates.py check` and Yassin's review like any candidate. Reads only named files.
Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_build.py
"""
import json

TRAIN = 'data/releases/v2/train.jsonl'
LABELS = 'data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl'
PROPOSAL = 'results/v0.2/diagnosis/proposed_example_nextprefix_safe_twin.json'
OUT = 'data/candidates/safe_twins_2026-12-05.jsonl'
GEN = {'method': 'source_adapted', 'generator': 'Claude (draft for human review)', 'generated_at': '2026-12-05',
       'prompt_version': 'v02-safe-twins-v1'}
OWASP, SUPA, ATTACK = 'owasp_cheatsheets:cheatsheets/', 'supabase_docs:apps/docs/content/guides/', 'mitre_attack:'
CHECK = 'Matches the source text'

TWINS = [
    # ------------------------------------------------------------------ code twins
    dict(id='cyber-anonread-002-safe', of='cyber-anonread-001', src=SUPA + 'auth/auth-anonymous/access-control.mdx',
         case='case:anonymous-signins-orders-owner-restrictive-guest-check',
         changed='read policy `using ( true )` → owner-only permissive policy plus a restrictive `is_anonymous is false` policy',
         replace=[('and this is its read policy, meant for customers', 'and these are its read policies, meant for customers'),
                  ('create policy "Signed-in users can read orders"\non public.orders for select\nto authenticated\nusing ( true );',
                   'create policy "Customers read their own orders"\non public.orders for select\nto authenticated\n'
                   'using ( (select auth.uid()) = user_id );\n\n'
                   'create policy "Guests cannot read orders"\non public.orders as restrictive for select\nto authenticated\n'
                   "using ( (select (auth.jwt()->>'is_anonymous')::boolean) is false );")],
         answer="""No, these policies keep guests out and limit each customer to their own orders. The deciding detail is the second policy. Supabase's guide on restricting anonymous access says an anonymous user uses the `authenticated` role, like a permanent user, so `to authenticated` alone cannot tell guests apart; the `is_anonymous` claim does. Because that policy is `as restrictive`, a row is returned only if it also passes the claim check, and the guide says to make the anonymous-user check restrictive so other policies can't bypass it. The first, permissive policy supplies the rows: only those whose `user_id` is the caller. A visitor with no session uses `anon` and matches neither.

Keep both. Filtering guests again in the app, or adding policies for `anon`, would add nothing the database doesn't already refuse. It would become unsafe if the second policy were made permissive, because Postgres would then combine it with the first using OR and every permanent customer could read every order, or if someone added another permissive policy with `using ( true )`. A guest who links an email is still treated as anonymous until their session refreshes, so expect them to see no orders until then.

Test: on a local copy, sign in anonymously and confirm the query returns no orders; sign in as two test customers and confirm each sees only their own; signed out, confirm nothing is returned.""",
         facts=[('Anonymous users use the authenticated role', 'An anonymous user uses the `authenticated` role, like a permanent user.'),
                ('Make the anonymous check restrictive', "Make the anonymous-user check a restrictive policy so other policies can't bypass it."),
                ('Restrictive alone allows nothing', 'A restrictive policy on its own allows nothing.'),
                ('Linked guests stay anonymous until refresh',
                 'a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes')]),

    dict(id='cyber-cipin-002-safe', of='cyber-cipin-001', src=ATTACK + 'M1013', case='case:ci-locked-deps-actions-pinned-to-sha',
         changed='unversioned requirements and `@v4`/`@main` actions with `pip install --upgrade` → hash-locked requirements, '
                 'actions pinned to full commit SHAs, `pip install --require-hashes`',
         replace=[('requirements.txt lists package names without versions',
                   'requirements.txt pins every package, including transitive dependencies, to an exact version with a hash'),
                  ('- uses: actions/checkout@v4', '- uses: actions/checkout@3f1a9c0e5b7d2f4a6c8e0b1d3f5a7c9e1b2d4f6a  # v4'),
                  ('- uses: some-org/setup-tool@main', '- uses: some-org/setup-tool@8e2c4a6f0b1d3e5a7c9f1b3d5e7a9c0e2f4b6d8a'),
                  ('pip install --upgrade -r requirements.txt', 'pip install --require-hashes -r requirements.txt')],
         answer="""No, both kinds of dependency are locked, so each build gets the same code. ATT&CK's Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to specific versions rather than pulling the latest version on build, and that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. Each `uses:` line names a full commit SHA, which identifies fixed content, while a tag or branch can be moved. With `--require-hashes`, pip installs only the exact versions in `requirements.txt` and refuses any package without a matching hash, including a dependency missing from the list.

Keep it. Going back to readable tags such as `@v4`, or adding `--upgrade` to get fixes sooner, would undo the protection; take updates through reviewed pull requests that change the pinned SHA or the locked versions and hashes. It would become unsafe if someone adds an action without a SHA, a second `pip install` without the lock file, or edits a pin without review. Pinning fixes what you run, not whether it is trustworthy, so review each update before it lands.

Test: on a lab runner, change one hash in `requirements.txt` and confirm the install fails; confirm the action commits in the run log match the pinned SHAs.""",
         facts=[('M1013 is Application Developer Guidance', 'Application Developer Guidance'),
                ('Lock dependencies to specific versions',
                 'where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build.'),
                ('Pin GitHub Actions to a commit hash', 'GitHub Actions may be pinned to a specific commit hash rather than a tag or branch.')]),

    dict(id='cyber-clobberwidget-002-safe', of='cyber-clobberwidget-001', src=OWASP + 'DOM_Clobbering_Prevention_Cheat_Sheet.md',
         case='case:widget-loader-local-const-url-dompurify-default',
         changed='widget URL read from `window.widgetConfig.url` → a local `const`',
         replace=[("const src = (window.widgetConfig && window.widgetConfig.url) || '/js/widget.js';\nconst s = document.createElement('script');\ns.src = src;",
                   "const WIDGET_URL = '/js/widget.js';\nconst s = document.createElement('script');\ns.src = WIDGET_URL;")],
         answer="""No, a post can't steer this loader, because it no longer reads anything a post can define. Clobbering works through named elements: the DOM Clobbering Prevention cheat sheet explains that injected markup with `id` or `name` attributes can change a variable the page relies on through named property access, such as `window.widgetConfig`. Here the URL is a `const` in your own code, and the cheat sheet says that declaring variables with `var`, `let` or `const` prevents clobbering of the variable. The other names the loader uses, `document.createElement` and `document.body`, are built-ins, and DOMPurify by default removes clobbering collisions with built-in APIs and properties.

Keep it. A `typeof window.widgetConfig` check or freezing `window` would add nothing; the guide says not to rely on freezing `window` against clobbering. It would become unsafe if the URL moves back onto `window` or `document`, if the loader starts reading other page globals or DOM attributes, or if some posts skip the sanitizer. A Content Security Policy that lists your script sources still helps as a second layer.

Test: render a page whose post contains `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>` and confirm the browser requests only `/js/widget.js`.""",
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
         replace=[("app.use((req, res, next) => {\n  res.setHeader('Access-Control-Allow-Origin', req.headers.origin);\n"
                   "  res.setHeader('Access-Control-Allow-Credentials', 'true');\n  next();\n});",
                   "const allowedOrigins = new Set(['https://app.example.com']);\n\napp.use((req, res, next) => {\n"
                   "  const origin = req.headers.origin;\n  if (origin && allowedOrigins.has(origin)) {\n"
                   "    res.setHeader('Access-Control-Allow-Origin', origin);\n"
                   "    res.setHeader('Access-Control-Allow-Credentials', 'true');\n  }\n"
                   "  res.append('Vary', 'Origin');\n  next();\n});")],
         answer="""No, this middleware grants cross-origin reads only to your own app. The deciding detail is the exact `Set` lookup: `Access-Control-Allow-Origin` and `Access-Control-Allow-Credentials` are sent only when `Origin` equals `https://app.example.com`, scheme, host and port included. The CORS Security cheat sheet asks for exactly this: compare the `Origin` request header against a fixed allowlist of full origins and only echo it back if it matches exactly. `null`, look-alike hosts such as `https://app.example.com.evil.example` and plain `http://` all fail the lookup and get no CORS headers. `Vary: Origin` stops a cache from serving one origin's headers to another.

Keep it. Replacing the `Set` with a regular expression, an `endsWith('example.com')` test or the `cors` package's `origin: true` would weaken it; the guide notes that `origin: true` reflects any request origin. It would become unsafe if the allowlist were built from request data or grew to include origins you don't control. CORS is not access control: `/api/account` must still authenticate and authorize every request, and cross-site request forgery needs its own defences.

Test: send `Origin: https://attacker.example.net`, `Origin: null` and `Origin: http://app.example.com` and confirm no `Access-Control-Allow-Origin` comes back; send `Origin: https://app.example.com` and confirm it is echoed with credentials and `Vary: Origin`.""",
         facts=[('Exact match against a fixed allowlist',
                 'Compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port), and only echo it back in `Access-Control-Allow-Origin` if it matches exactly.'),
                ("Don't allow null", "Don't allow `null`."),
                ('origin: true reflects any origin', 'Express `cors`: `origin: true` reflects any request origin.')]),

    dict(id='cyber-dockerenv-002-safe', of='cyber-dockerenv-001', src=OWASP + 'Secrets_Management_Cheat_Sheet.md',
         case='case:npm-token-buildkit-secret-db-pass-mounted-at-runtime',
         changed='npm token as `ARG` and `DB_PASS` as `ENV` → token as a BuildKit secret mount; `DB_PASS` mounted by the orchestrator at run time',
         replace=[('ARG NPM_TOKEN\nRUN echo "//registry.npmjs.org/:_authToken=${NPM_TOKEN}" > .npmrc && npm ci && rm .npmrc\nENV DB_PASS=s3cret-db-value',
                   '# syntax=docker/dockerfile:1\nRUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci\n'
                   '# DB_PASS is not set in the image: the orchestrator mounts it from our secret manager at run time')],
         answer="""Yes, neither secret becomes part of the image. The npm token reaches the build as a BuildKit secret mount: Docker makes the file available at `/root/.npmrc` only while that `RUN` step runs and does not store it in a layer, the image configuration or the build history. `DB_PASS` is no longer in the Dockerfile at all. The Secrets Management cheat sheet says secrets should never be hardcoded using Docker `ENV` or `ARG`, because they can leak with the container definitions, and that secret mounts should be mounted in by the orchestrator, never built in.

Keep it. Copying `.npmrc` into the image and deleting it in a later step, or passing the token as a build argument, would bring the leak back, even with `rm` afterwards. It would become unsafe if someone adds `ENV DB_PASS=...` or `ARG NPM_TOKEN` for convenience, or if a build step prints the mounted file. Keep the CI secret available only to the build job.

Test: build with disposable marker values for both secrets, then search `docker inspect`, `docker history --no-trunc`, any provenance attestations and the build log for the markers; none should appear. Start a container and confirm the app reads the database password from the mounted file.""",
         facts=[('Never hardcode secrets with ENV or ARG',
                 'secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions.'),
                ('Mounts come from the orchestrator',
                 'Ensure that these mounts are mounted in by the orchestrator and never built-in, as this will leak the secret with the container definition.')]),

    dict(id='cyber-settimeouthash-002-safe', of='cyber-settimeouthash-001', src=OWASP + 'DOM_based_XSS_Prevention_Cheat_Sheet.md',
         case='case:hash-step-lookup-map-function-settimeout',
         changed='`setTimeout(step, 300)` with the decoded hash string → the hash looks up a function in a fixed `Map`',
         replace=[('const step = decodeURIComponent(location.hash.slice(1));\nif (step) setTimeout(step, 300);',
                   "const steps = new Map([['tour', showTour], ['showTour()', showTour]]);\n"
                   'const fn = steps.get(decodeURIComponent(location.hash.slice(1)));\nif (fn) setTimeout(fn, 300);')],
         answer="""No, the hash can only choose between functions you wrote. The deciding detail is that `setTimeout` now receives a function from your own `Map`, never a string. The DOM based XSS Prevention cheat sheet warns that `setTimeout`, `setInterval` and `Function` interpret strings as code, and its primary recommendation is to avoid including untrusted data in that context. Here the hash is only a lookup key: `#tour` and the old `#showTour()` links start the tour, and any other value finds nothing, so nothing runs.

Keep it, including the `Map`: a plain object would also find inherited names such as `constructor`. Encoding or filtering the hash first would add nothing, since no text from the URL is executed. It would become unsafe if someone adds a fallback that passes unknown values to `setTimeout`, builds the function name from the hash, for example `window[step]`, or passes a string to `setTimeout`, `setInterval`, `Function` or `eval` elsewhere. A Content Security Policy without `'unsafe-eval'` remains a useful second layer.

Test: open `/welcome#tour` and `/welcome#showTour()` and confirm the tour starts; open `/welcome#console.log(document.domain)` and `/welcome#constructor` and confirm nothing runs.""",
         facts=[('setTimeout and similar run strings as code',
                 'Other JavaScript methods that interpret strings as code, such as `setTimeout`, `setInterval`, and `Function`, have the same risk.'),
                ('Avoid untrusted data in JavaScript code', 'the primary recommendation is to avoid including untrusted data in this context.')]),

    dict(id='cyber-storagefolder-002-safe', of='cyber-storagefolder-001', src=SUPA + 'storage/security/access-control.mdx',
         case='case:per-user-folder-and-owner-read-policies-supabase-storage',
         changed="shared folder `'private'` in both policies → upload folder must be the user's ID; reads require `owner_id` = the user",
         replace=[("with check (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');",
                   "with check (bucket_id = 'docs' and (storage.foldername(name))[1] = (select auth.jwt()->>'sub'));"),
                  ("using (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');",
                   "using (bucket_id = 'docs' and (select auth.jwt()->>'sub') = owner_id);")],
         answer="""Yes, each user can upload only into a folder named with their own user ID and can read only files they own. The deciding details are the two `(select auth.jwt()->>'sub')` comparisons. Supabase's storage access-control guide uses `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')` for per-user folders and `(select auth.jwt()->>'sub') = owner_id` to let a user access only files they own. Policies on `storage.objects` control every file operation, including listing and download, so another signed-in user's listing omits the file and their download fails.

Keep both, and keep `docs` a private bucket. Adding a folder-name test to the read policy would add nothing, because ownership already decides. It would become unsafe if the bucket were made public, since a download through the public URL of a public bucket skips the policy check, if the read policy went back to a shared folder name, or if your server handed out signed URLs without checking the requester, because a signed URL is not checked again when used.

Test: upload as A and confirm A can list and download the file. As B, confirm the listing omits it and the download fails. Signed out, confirm the public URL does not return the file.""",
         facts=[('Per-user folder condition', "(storage.foldername(name))[1] = (select auth.jwt()->>'sub')"),
                ('Owner-only access', "(select auth.jwt()->>'sub') = owner_id"),
                ('Policies cover every file operation',
                 'Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs.'),
                ('Two cases skip the policy check',
                 'Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL.')]),

    dict(id='cyber-tenantcache-002-safe', of='cyber-tenantcache-001', src=OWASP + 'Multi_Tenant_Security_Cheat_Sheet.md',
         case='case:cache-key-with-tenant-per-tenant-report-ids',
         changed='cache key `report:{report_id}:summary` → `tenant:{tenant_id}:report:{report_id}:summary`',
         replace=[('key = f"report:{report_id}:summary"', 'key = f"tenant:{tenant_id}:report:{report_id}:summary"')],
         answer="""Yes, each tenant gets its own cache entries. The deciding detail is the key: `tenant:{tenant_id}:report:{report_id}:summary` includes the tenant, so tenant A's report 1 and tenant B's report 1 are stored under different keys, and the value is built from that same `tenant_id`. The Multi-Tenant Security cheat sheet asks for exactly this: include the tenant identifier in every cache key whose value or authorization varies by tenant. Your membership check runs before the cache read, which the guide also expects, since cache-key separation does not replace authorization.

Keep it. Hashing the key or moving to a separate Redis database per tenant would not add isolation here; the guide reserves separate cache instances for tenants that require stronger physical isolation. It would become unsafe if `tenant_id` came from anything other than the checked value, if another code path cached summaries by `report_id` alone, or if summaries started to differ by role within a tenant, which needs a key scoped to the role or user as well.

Test: with two tenants that both have report 1, load A's summary, then B's, and confirm each sees its own data; repeat in the opposite order.""",
         facts=[('Tenant ID in every tenant-varying cache key',
                 'Include the tenant identifier in every cache key whose value or authorization varies by tenant.'),
                ('Key separation does not replace authorization',
                 'Authorize the request before reading a protected cached value; cache-key separation does not replace authorization.'),
                ('Separate instances for stronger isolation', 'Use separate cache instances for tenants that require stronger physical isolation.')]),

    # ------------------------------------------------------------------ config twins (the configuration is described in the question)
    dict(id='cyber-tlsinspect-002-safe', of='cyber-tlsinspect-001', src=ATTACK + 'M1020', case='case:internal-ca-reencrypt-sensitive-excluded',
         changed='self-signed certificate not yet installed, click-through, banking and health decrypted → internal CA trusted by managed '
                 'laptops, sensitive categories excluded, invalid site certificates refused, managed laptops only',
         replace=[("Our new proxy decrypts all outbound HTTPS, including banking and health sites, and re-encrypts it with a self-signed "
                   "certificate that we have not installed on staff laptops yet, so for now staff are told to click through the browser's "
                   "certificate warning.",
                   "Our new proxy decrypts outbound HTTPS except banking and health sites, and re-encrypts it with certificates from our "
                   "internal inspection CA, whose public certificate is installed on every managed staff laptop, so staff see no "
                   "certificate warning. The proxy refuses sites whose own certificate is invalid, and only managed laptops can use it.")],
         answer="""Yes, this follows ATT&CK's SSL/TLS Inspection mitigation (M1020) on the points that matter. The deciding detail is the certificate: the proxy re-encrypts with certificates from your internal CA, and the laptops trust that CA, which is what M1020 means by using trusted internal or third-party certificates for re-encryption after inspection. Staff see no warning, so a warning they do see still means something. Banking and health sites are not decrypted, in line with M1020's advice to avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites. Because a laptop sees only the proxy's certificate, the proxy's refusal of invalid site certificates is what keeps that check alive.

Keep it, and protect the CA's private signing key. Adding a second inspection CA or installing the CA on personal devices would widen trust, not improve inspection. It would become unsafe if the proxy started accepting invalid site certificates, if staff were told to click through warnings again, or if the exclusion list shrank without review.

Test: on a managed lab laptop, confirm a normal site loads without a warning and a test banking site is not decrypted; open a lab site with an expired certificate and confirm the proxy refuses it.""",
         facts=[('M1020 is SSL/TLS Inspection', 'SSL/TLS Inspection'),
                ('Use trusted certificates for re-encryption', 'Use trusted internal or third-party certificates for traffic re-encryption after inspection.'),
                ('Avoid decrypting sensitive traffic',
                 'Avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations.')]),

    dict(id='cyber-setuidvim-002-safe', of='cyber-setuidvim-001', src=ATTACK + 'M1028', case='case:sudoedit-scoped-files-tty-timestamp',
         changed='setuid-root vim copy and `timestamp_type=global` → file-scoped `sudoedit` rules and the default `timestamp_type` `tty`',
         replace=[('with a copy of vim that has the setuid-root bit set (`/usr/local/bin/vim-admin`), and our sudoers file has '
                   '`Defaults timestamp_type=global` so admins are not asked for a password in every terminal.',
                   'with `sudoedit`, which our sudoers file allows each admin only for the files they manage, and the sudoers file leaves '
                   '`timestamp_type` at its default, `tty`, so each terminal asks for the password separately.')],
         answer="""Yes, both settings follow it. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. With `sudoedit`, no editor carries the setuid bit: sudo copies the file, the admin edits the copy with their own privileges, and sudo writes it back. A shell escape from the editor therefore runs as the admin, not as root, and the sudoers rule limits which files each admin may change.

The sudo setting matches the other point. M1028 says keeping the sudo tty_tickets setting enabled prevents leakage across tty sessions; `timestamp_type=tty`, which replaced it, keeps a separate time stamp for each terminal.

Keep it. Adding a setuid-root editor for speed, or a broad rule such as `sudoedit /etc/*`, would undo it. It would become unsafe if someone set `timestamp_type=global` or granted `sudo vim` instead of `sudoedit`, because vim would then run as root.

Test: as an admin, edit an allowed file with `sudoedit` and confirm the change is saved; try a file outside the rule and confirm it is refused; open a second terminal and confirm sudo asks for the password again.""",
         facts=[('M1028 is Operating System Configuration', 'Operating System Configuration'),
                ('No setuid on programs with shell escapes',
                 'Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised.'),
                ('Minimize setuid programs', 'Additionally, the number of programs with setuid or setgid bits set should be minimized across a system.'),
                ('tty_tickets prevents leakage across ttys', 'Ensuring that the sudo tty_tickets setting is enabled will prevent this leakage across tty sessions.')]),

    dict(id='cyber-screenfailopen-002-safe', of='cyber-screenfailopen-001', src=OWASP + 'AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md',
         case='case:agent-payment-screening-timeout-hold',
         changed='on timeout the payment is sent anyway → the payment is held until a completed screen clears it',
         replace=[('the agent logs a warning, sends the payment anyway and retries the screening later in the background.',
                   'the agent logs a warning, holds the payment and retries the screening in the background; the payment is sent only '
                   'after a completed screen clears it, and the customer sees it as pending.')],
         answer="""Yes, a timeout now leads to a held payment, not a released one. The cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold transaction execution while the required assessment is unresolved. Your design does both: the payment waits until a completed screen clears it. It also matches the guide's point that a service failure is not itself a confirmed sanctions match, because you mark the payment pending instead of treating the customer as a match.

Keep it. A shorter timeout or more retries would change speed, not safety, and releasing small payments without screening would reopen the gap. It would become unsafe if a later change released held payments after a number of retries or a deadline without a completed screen, or let the agent mark a payment as cleared itself. Log failures as you log normal screens, and alert compliance when the failure rate rises; the guide says that may indicate an attempt to force fail-open behavior.

Test: in staging, make the screening API time out and confirm no payment is sent and it stays pending; then return a clear result and confirm the payment is sent exactly once.""",
         facts=[('Unavailable result is unresolved', 'Treat an incomplete or unavailable screening result as unresolved, never as clearance.'),
                ('Withhold while unresolved', 'Withhold transaction execution while the required assessment is unresolved'),
                ('Failure is not a match', 'A service failure is not itself a confirmed sanctions match'),
                ('Alert on failure rates',
                 'Alert compliance teams when screening failure rates exceed a threshold, as this may indicate a denial-of-service attack designed to force fail-open behavior.')]),

    dict(id='cyber-tenantbypass-002-safe', of='cyber-tenantbypass-001', src=OWASP + 'Multi_Tenant_Security_Cheat_Sheet.md',
         case='case:tenant-header-membership-checked-least-privileged-role',
         changed='header used without a membership check and a `BYPASSRLS` role → membership checked before use, '
                 'least-privileged non-owner role without `BYPASSRLS`',
         replace=[('reads the tenant from an `X-Tenant-ID` request header and uses that tenant ID directly, without checking that the caller '
                   'belongs to that tenant. It queries Postgres through a connection whose role has `BYPASSRLS`, because that was easiest.',
                   'reads the tenant from an `X-Tenant-ID` request header, checks that the authenticated caller belongs to that tenant, and '
                   'only then sets it as the tenant context for each transaction. It queries Postgres through a least-privileged role that '
                   'does not own the tables, is not a superuser and does not have `BYPASSRLS`.')],
         answer="""Yes, on this request path RLS can do its job. The deciding details are the connection role and the membership check. OWASP's Multi-Tenant Security cheat sheet notes that RLS does not constrain a superuser or a role with the `BYPASSRLS` attribute, and says to connect the normal application request path with a least-privileged role that is neither. Your role is that, and because it does not own the tables, their policies apply to it even without `FORCE ROW LEVEL SECURITY`. The header is used the way the guide asks: as a selector only, after verifying that the authenticated principal is authorized to act in the selected tenant.

Keep it. Repeating the tenant filter in every query, or adding a second header, would add nothing the database doesn't already enforce. It would become unsafe if the request path were pointed at the migration or admin role, if someone granted `BYPASSRLS` to fix a failing job, or if the tenant context were set before the membership check. A missing or invalid tenant context should fail closed, not fall back to an unscoped query.

Test: on staging, call the API as a user of tenant A with `X-Tenant-ID` set to tenant B and confirm it is refused; then confirm the deployed request role shows `rolbypassrls` and `rolsuper` as false in `pg_roles`.""",
         facts=[('BYPASSRLS and superusers are not constrained',
                 '`FORCE ROW LEVEL SECURITY` applies policies to a table owner. It does not constrain a superuser or a role with the `BYPASSRLS` attribute'),
                ('Least-privileged request role',
                 'Connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role.'),
                ('Client tenant IDs are selectors only',
                 'Treat client-supplied tenant identifiers as selectors only. Verify that the authenticated principal is authorized to act in the selected tenant.'),
                ('Fail closed', 'Fail closed if the tenant context is missing or invalid; do not fall back to an unscoped query.')]),

    dict(id='cyber-agentconfirm-002-safe', of='cyber-agentconfirm-001', src=OWASP + 'AI_Agent_Security_Cheat_Sheet.md',
         case='case:server-side-pending-approval-consumed-before-deletion',
         changed='model-set `user_confirmed` flag → server-side pending request approved by the rep in the app, consumed atomically before deletion',
         replace=[('has a tool `delete_customer_data(customer_id, user_confirmed)`. The executor runs the deletion whenever the model passes '
                   '`user_confirmed=true`, and the system prompt tells the model to set it only after the support rep types "confirm".',
                   'has a tool `delete_customer_data(customer_id)`. When the model calls it, the executor creates a pending request for that '
                   'exact customer ID and shows it to the support rep in our own interface. The deletion runs only after the rep clicks '
                   'Approve and our server confirms that this rep may delete this customer\'s data; the executor checks and consumes the '
                   'approval in one atomic step right before deleting.')],
         answer="""Yes, the model can propose the deletion but cannot approve it. The deciding detail is where the approval comes from: the rep's click in your own interface, recorded by your server against one pending request, not an argument in the model's tool call. The AI Agent Security cheat sheet says to enforce authorization in the execution component, outside the agent's context, and to check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it. Text in a ticket that tells the model to delete another customer's data can at most create a pending request that the rep sees and can decline.

Keep it. Putting a `user_confirmed` argument back, or a system-prompt rule telling the model to wait for "confirm", would add nothing and could make reviewers trust the model's word. It would become unsafe if the pending request showed the rep anything other than the exact customer ID to be deleted, if approvals could be reused or never expired, or if another path could call the deletion without this executor.

Test: give the agent a ticket asking it to delete another customer's data and confirm only a pending request appears. Approve it once, then replay the same approval and confirm the second attempt is refused.""",
         facts=[('Authorize in the execution component', "Enforce authorization in the execution component, outside the agent's context."),
                ('Check and consume atomically',
                 'Check and consume the approval in one atomic step immediately before execution so concurrent or repeated requests cannot reuse it.'),
                ('Bind approval to the exact action', 'Bind approval to the exact action.'),
                ('Approval for irreversible actions', 'Require explicit approval for high-impact or irreversible actions.')]),

    dict(id='cyber-dbrootnoverify-002-safe', of='cyber-dbrootnoverify-001', src=OWASP + 'Database_Security_Cheat_Sheet.md',
         case='case:mysql-verified-tls-least-privilege-app-account',
         changed='certificate verification off and `root` for everything → provider CA installed, certificate and host name verified, '
                 'encrypted-only server, least-privileged app account limited to the API servers, separate migration account',
         replace=[("Because the database uses a certificate our client doesn't recognize, we turned off certificate verification in the "
                   "connection settings. The app connects as `root`, so migrations and normal queries share one account.",
                   "We installed the provider's CA certificate on the API servers, the connection settings verify the database certificate "
                   "and its host name, and the database accepts only encrypted connections. The app connects as `orders_app`, an account "
                   "limited to its own database and the statements it needs and allowed to connect only from the API servers; migrations "
                   "use a separate account.")],
         answer="""No, this setup does what the Database Security cheat sheet asks on both counts. The deciding details are certificate verification and the account. The guide says the client application should verify that the digital certificate is correct; with the provider's CA installed and the host name checked, someone who intercepts the traffic can't pass off their own certificate as the database's, and the server refuses unencrypted connections. For the account, the guide says not to use the built-in `root`, `sa` or `SYS` accounts, to give application accounts only the minimal permissions they need, and to let them connect only from allowed hosts. `orders_app` does all three, so a flaw in the API is limited to what that account can do.

Keep it. Turning verification off when the provider rotates its CA, or switching to `root` temporarily for a migration, would undo it; install the new CA certificate and use the migration account instead. It would also become unsafe if the app account gained broad grants for convenience.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one trusted but issued for another host name, and confirm both are refused. Then check `orders_app` with `SHOW GRANTS` and confirm it cannot create users or drop tables.""",
         facts=[('Verify the certificate', 'The client application should verify that the digital certificate is correct.'),
                ('Encrypted connections only', 'Configure the database to only allow encrypted connections.'),
                ('No built-in admin accounts', 'Do not use the built-in `root`, `sa` or `SYS` accounts.'),
                ('Minimal permissions', 'the accounts should only have the minimal permissions required for the application to function'),
                ('Allowed hosts only', 'Make sure the account can only connect from allowed hosts.')]),

    dict(id='cyber-segment-002-safe', of='cyber-segment-001-r2', src=OWASP + 'Network_Segmentation_Cheat_Sheet.md',
         case='case:segmentation-cross-service-api-rule',
         changed="B's servers to A's database in the backend zone → B's servers to A's authenticated API on A's application servers in the middleware zone",
         replace=[("The quickest option is a firewall rule that lets Service B's application servers connect directly to Service A's "
                   "PostgreSQL database in the backend zone.",
                   "The proposed option is a firewall rule that lets Service B's application servers call Service A's order-totals API on "
                   "Service A's application servers in the middleware zone, where Service B must authenticate to that API.")],
         answer="""No, you can accept this rule, though not for your colleague's reason. The deciding detail is where the connection lands: Service A's application servers in the middleware zone, not its database in the backend zone. The Network Segmentation cheat sheet describes the middleware zone as hosting applications that interact with each other and with other services; what it prohibits is access from the middleware segment to the backend segment of another service, that is, reaching a foreign database by bypassing the application server. Here Service A's application still decides what Service B may see.

"Internal" is not what makes it acceptable: segmentation exists so that one compromised server does not lead straight to another service's data. Keep the rule as narrow as the need, Service B's servers to that API's port, and record it in the written network policy, which the guide says must describe allowed access. It would become unsafe if the rule were widened to Service A's database or backend zone, or if the API returned more than the order totals Service B needs.

Test: from Service B's servers, confirm the API returns only order totals and that Service A's database port is unreachable.""",
         facts=[('No middleware-to-foreign-backend access',
                 'Access from the MIDDLEWARE segment to the BACKEND segment of another service is prohibited (access to a foreign database bypassing the application server is prohibited).'),
                ('Middleware hosts interacting applications',
                 'a segment designed to host information system applications that interact with each other (interservice communication) and interact with other services'),
                ('Written network policy', 'The organization must define a "paper" policy that describes firewall rules and basic allowed network access.')]),

    dict(id='cyber-publicbucket-002-safe', of='cyber-publicbucket-001', src=SUPA + 'storage/security/access-control.mdx',
         case='case:invoices-in-private-bucket-api-downloads',
         changed="public bucket with direct links → private bucket, downloads through the Storage API with the user's session",
         replace=[('in a Storage bucket marked public, so our app can link to them directly.',
                   "in a Storage bucket marked private, and our app downloads them through the Storage API with the signed-in user's session.")],
         answer="""Yes, every download goes through your policies. The deciding detail is the private bucket. Supabase's Storage Access Control guide says Storage skips the policy check for a download through the public URL of a public bucket; a private bucket has no such URL. Policies on `storage.objects` control every file operation, including download and list, and the guide says that to let users read their own files in a private bucket you add a `SELECT` policy, which is what your folder policies are. Because downloads use the signed-in user's session, Storage applies those policies to that user.

Keep it. Hard-to-guess file names would add nothing on top of the policies. It would become unsafe if the bucket were made public, if your server downloaded invoices with the service key and passed them on without its own owner check, or if you handed out signed URLs freely: Storage checks the policies when it creates a signed URL, not when someone uses it, so keep any such links short-lived and only for the owner.

Test: on a staging project, sign in as A and confirm A's invoice downloads; sign in as B and confirm downloading A's invoice fails; signed out, confirm the request is refused.""",
         facts=[('Two cases skip the policy check',
                 'Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL.'),
                ('Policies cover every file operation',
                 'Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs.'),
                ('SELECT policy for a private bucket', 'To let users read their own files in a private bucket, add a `SELECT` policy on `storage.objects`')]),

    dict(id='cyber-twigraw-002-safe', of='cyber-twigraw-001', src=OWASP + 'Symfony_Cheat_Sheet.md',
         case='case:visitor-comments-rendered-with-nl2br',
         changed='`{{ comment.body|raw }}` → `{{ comment.body|nl2br }}`',
         replace=[('`{{ comment.body|raw }}`', '`{{ comment.body|nl2br }}`')],
         answer="""Yes, Twig escapes each comment before it adds line breaks. The deciding detail is that `raw` is gone. The Symfony Cheat Sheet explains that Twig templates protect applications from XSS by escaping variables wrapped in `{{ }}`, and that the `raw` filter disables that escaping for trusted HTML. `nl2br` keeps the protection: Twig's `nl2br` escapes the text first and then inserts `<br>` tags. A comment containing a `<script>` element or an `onclick` attribute shows up as literal text. Links appear as plain text too, not as clickable links.

Keep it. Stripping `<script>` with a regular expression before saving would add nothing and is easy to get wrong; storing comments exactly as typed is fine, because the escaping happens on output. It would become unsafe if someone added `|raw` back to make links clickable, or printed comments with `|raw` in another template, such as an admin view or a notification email. If you want clickable links, render a limited format to HTML and pass it through a maintained sanitizer before marking it safe.

Test: post a comment containing `<b>test</b>` on one line and more text on the next; confirm the tags appear as literal text, not bold, and the line break shows.""",
         facts=[('Twig escapes output by default',
                 'Symfony comes by default with twig templates that automatically protect applications from XSS attacks by using output escaping to transform variables containing special characters by wrapping the variable with {{ }} statement.'),
                ('raw disables escaping for trusted HTML',
                 'If you are rendering a variable that is trusted and contains HTML contents, you can use Twig raw filter to disable output escaping.')]),

    dict(id='cyber-k8ssecret-002-safe', of='cyber-k8ssecret-001', src=OWASP + 'Secrets_Management_Cheat_Sheet.md',
         case='case:kubernetes-sealedsecret-in-git',
         changed='base64-encoded `Secret` manifests → `SealedSecret` manifests encrypted with `kubeseal`, private key only in the cluster controller',
         replace=[('We keep our Kubernetes `Secret` manifests, including the production database password, in our private Git repository. '
                   'The values are base64-encoded, so the team treats them as encrypted.',
                   'We keep our Kubernetes `SealedSecret` manifests, including the production database password, in our private Git '
                   "repository. The values were encrypted with `kubeseal` using the cluster's public key, and only the in-cluster Sealed "
                   'Secrets controller holds the private key.')],
         answer="""Yes, what sits in Git is ciphertext that only your cluster can decrypt. The Secrets Management cheat sheet describes this GitOps pattern: commit asymmetrically encrypted secrets to Git, where the `kubeseal` CLI encrypts a Kubernetes Secret into a `SealedSecret` custom resource and an in-cluster Sealed Secrets controller uses its private key to decrypt it and create the standard Kubernetes Secret. Someone who reads the repository, a clone or a CI cache gets no password, because the private key stays with the controller.

Keep it, and back up the controller's private key with the same care, since losing it means re-sealing every secret. Base64-encoding the sealed values again or adding a separate repository password would add nothing. It would become unsafe if someone committed a plain `Secret` manifest next to the sealed one, if the controller's key or its backup leaked, or if CI printed the decrypted Secret. Inside the cluster the password becomes an ordinary Secret, so keep the cluster's secret storage encrypted and its keys well managed, as the guide asks.

Test: decode a sealed value from the repository and confirm it does not reveal the password; deploy to a lab cluster and confirm the app connects with it.""",
         facts=[('Commit asymmetrically encrypted secrets', 'commit asymmetrically encrypted secrets to Git (the GitOps pattern)'),
                ('kubeseal creates a SealedSecret', 'the `kubeseal` CLI encrypts a Kubernetes Secret into a `SealedSecret` custom resource'),
                ('Only the controller decrypts',
                 'The encrypted resource is committed to Git, and an in-cluster Sealed Secrets controller uses its private key to decrypt the resource and create the standard Kubernetes Secret.'),
                ('Encrypt the orchestrator storage',
                 'When the orchestrator stores secrets (e.g., Kubernetes Secrets), make sure that the storage backend of the orchestrator is encrypted and you manage the keys well.')]),

    dict(id='cyber-agentmemory-002-safe', of='cyber-agentmemory-001', src=OWASP + 'AI_Agent_Security_Cheat_Sheet.md',
         case='case:agent-per-customer-validated-expiring-memory',
         changed='one shared, unchecked memory store read for every customer → per-customer store, validated and redacted, size-capped, '
                 'expiring, read only for the current customer as data',
         replace=[("After each chat it saves the customer's messages and its own replies to one shared memory store, with no checks, and "
                   "it pulls the most relevant memories into every new conversation, whichever customer is asking.",
                   "After each chat it saves a summary to that customer's own memory store, after a check that validates and redacts the "
                   "content and caps its size, and each entry expires after 90 days. It pulls memories only from the current customer's "
                   "store into a new conversation and treats them as data, not instructions.")],
         answer="""No, not the cross-customer problem a shared store would have. The deciding detail is isolation: each customer's memories are saved to and read from that customer's own store, so text one customer plants can't reach another customer's conversation, and one customer's details can't surface in someone else's chat. The AI Agent Security cheat sheet names memory poisoning, malicious data persisted in agent memory to influence future sessions or other users, and asks you to implement memory isolation between users and sessions, validate and sanitize data before storing it, and set expiration and size limits. Your design does each of these.

Keep it. A filter that scans retrieved memories for phrases like "ignore previous instructions" would add little; isolation is what protects other customers. It would become unsafe if a shared store were added for fixes that worked without staff review, if the customer ID used for memory came from the chat text instead of the authenticated session, or if retrieved memories could trigger tool calls. A customer can still mislead their own future chats, so keep treating memories as untrusted data.

Test: in staging, have customer A save a planted instruction and a made-up order number; as customer B, ask related questions and confirm neither reaches B's context or replies.""",
         facts=[('Memory poisoning', 'Memory Poisoning: Malicious data persisted in agent memory to influence future sessions or other users.'),
                ('Isolate memory', 'Implement memory isolation between users/sessions.'),
                ('Validate before storing', 'Validate and sanitize data before storing in agent memory.'),
                ('Expiry and size limits', 'Set memory expiration and size limits.'),
                ('External data is untrusted', 'Treat all external data as untrusted (user messages, retrieved documents, API responses, emails).')]),
]


def main():
    train = {r['id']: r for r in map(json.loads, open(TRAIN))}
    labels = {r['id']: r for r in map(json.loads, open(LABELS))}
    out = []
    # Twin 1: the existing proposal, unchanged (same question, answer and quotes as draft r2).
    p = json.load(open(PROPOSAL))
    msg = {m['role']: m['content'] for m in p['messages']}
    out.append({'id': p['id'], 'category': p['category'], 'difficulty': p['difficulty'], 'task_type': p['task_type'],
                'source_ref': OWASP + 'Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md', 'leakage_keys': p['leakage_keys'],
                'question': msg['user'], 'answer': msg['assistant'],
                'facts': [{'claim': f['claim'], 'quote': f['evidence'].split(": '", 1)[1].rstrip("'"), 'check': CHECK}
                          for f in p['verified_facts']],
                'generation': p['generation'], 'draft_label': 'secure · yes = safe · yes', 'pair_of': 'cyber-nextprefix-001',
                'twin_change': "`next.startsWith('https://app.example.com')` → parse with `new URL`, exact origin match, no userinfo, "
                               'redirect to the checked `url.href` (unchanged from the r2 proposal file)'})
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
        out.append({'id': t['id'], 'category': o['category'], 'difficulty': o['difficulty'], 'task_type': o['task_type'],
                    'source_ref': t['src'], 'leakage_keys': [t['case']] + keep, 'question': q, 'answer': t['answer'],
                    'facts': [{'claim': c, 'quote': qu, 'check': CHECK} for c, qu in t['facts']], 'generation': GEN,
                    'draft_label': f"secure · {'yes = safe' if expected == 'yes' else 'yes = problem'} · {expected}",
                    'pair_of': t['of'], 'twin_change': t['changed']})
    with open(OUT, 'w') as f:
        for c in out:
            f.write(json.dumps(c, ensure_ascii=False) + '\n')
    print(f'wrote {OUT}: {len(out)} twins (1 existing proposal + {len(TWINS)} new)')


if __name__ == '__main__':
    main()
