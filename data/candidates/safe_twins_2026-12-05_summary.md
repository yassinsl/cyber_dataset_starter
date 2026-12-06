# Safe twins draft (2026-12-05): summary for review

**Status: AI-generated drafts by Claude, pending review by Yassin Lahssini.** Nothing here is approved. No twin is in any release, no label file was changed, and no training or inference was run.

This page is the companion to the review sheet. The sheet ([`safe_twins_2026-12-05_review.md`](safe_twins_2026-12-05_review.md)) is where you decide. This page shows each twin next to its original, the expected answer Claude drafted, and what the checks found.

## What a safe twin is

Each twin copies one approved flawed (insecure) training row: same question, same source document, same question form. Only the code or configuration changes, to a correct fix, so the right answer flips from "problem" to "safe". Every answer:

1. gives the verdict in its first sentence;
2. names the detail that decides it;
3. says to keep the code and names lookalike additions that would not help;
4. says what would make it unsafe later;
5. ends with a test.

The goal is to teach the model to say "safe" when the fix is really there, instead of flagging everything (the v0.2 diagnosis).

Rule followed, in your words: "The 20 new training examples will exclude all 17 dev-set sources. The existing training set already cites 12 of them."

## Files

| File | What it is |
|---|---|
| `data/candidates/safe_twins_2026-12-05.jsonl` | the 20 drafts (twin 1 is the r2 proposal `proposed_example_nextprefix_safe_twin.json`, unchanged) |
| `data/candidates/safe_twins_2026-12-05_review.md` | **your review sheet**: question, answer, quotes and a DECISION box per twin |
| `results/v0.2/diagnosis/safe_twins_build.py` | builds the drafts from the originals (each code edit must match its original exactly once, or it stops) |
| `results/v0.2/diagnosis/safe_twins_checks.py` | the mechanical checks below; output in `safe_twins_checks_output.txt` |

## Check results (actual runs, 2026-12-05)

| Check | Result |
|---|---|
| Candidate checker (`scripts/candidates.py check`) | 0 FAIL, 20 FLAG. Every FLAG is expected: each twin shares its document with its original (same split group, so both stay in train), and 4 questions are ≥ 60% similar to their original (tenantcache 87%, twigraw 78%, clobberwidget 70%, storagefolder 69%). |
| Originals | all 20 are in v2 train with a human-reviewed `insecure` label; each twin keeps its original's source and question form |
| Dev-set rule | 0 twins cite any of the 17 dev-set documents |
| Evaluation sets | 0 of the 16 sources used by the twins appear in validation, test, held-out or the frozen benchmarks |
| Answer shape | 20 of 20: first word matches the drafted label, verdict in a full first sentence, "keep", what would make it unsafe, a `Test:` line; 181 to 245 words (mean 205); 2 to 5 quotes each |
| Quotes | 69 quotes: 61 match the pinned page word for word, 8 after the checker's normalisation (markdown links, backticks or spacing), 0 missing |
| Similarity (word 5-gram) | highest against any validation/test/held-out/benchmark/dev-pair question: 0.056 (line: 0.5). Highest between two twins: 0.053. Highest against a training row other than the original: 0.266 (cors twin vs `cyber-corsallow-001`) |
| Keys and ids | 20 new case keys and 20 ids, none used anywhere else |
| Code runs (4 twins) | **redirect** (Node 26): all 8 hostile or malformed `next` values land on `/`, `/account` is followed. The original redirected 2 of them off-site and crashed on a repeated `next`. **CORS**: credentials only for `https://app.example.com`, 0 headers for 4 other origins, `Vary: Origin` always. The original echoed every origin with credentials. **setTimeout hash**: only `#showTour()` and `#tour` run anything; `#alert(...)`, `#constructor`, `#__proto__` and `#toString` run nothing. The original ran the hash as code. **tenant cache** (Python, fake Redis): tenant B gets its own report 1. The original served tenant A's. |
| Not run here | the other 16 twins: they need Postgres/Supabase, a browser DOM, Docker builds, GitHub Actions, sudo, Kubernetes, MySQL, a TLS proxy, Twig or a payments/agent stack. Their answers are checked against the quotes only. |
| Lint projection (`scripts/dataset_lint.py`, v2 + twins, in memory) | 0 FAIL and 0 warnings, before and after. Rows go from 200 to 220. Secure labels go from 52 to 72. Answers opening "Yes" go from 26 secure / 36 insecure to 38 secure / 36 insecure. Answers opening "No" go from 22 secure / 36 insecure to 30 secure / 36 insecure. Yes/no question forms go from 91/95 to 103/103. Definite answers are 53% "no" (was 55%). Low-support sentences per answer: twins mean 6.3, existing train rows mean 7.4. |

## The 20 twins

Columns:

- **Expected**: the question form, then the answer Claude drafted for the fixed code.
- **Sim**: word 5-gram similarity of the twin's question to its original's question.
- **⚑**: the first sentence limits the verdict to a scope or adds a condition. Judge most carefully whether the "safe" label is fair there.

| # | Twin | Original | Source | What changed (flawed → fixed) | Expected | Words | Quotes | Sim | Code run |
|---:|---|---|---|---|---|---:|---:|---:|---|
| 1 | `cyber-nextprefix-002-safe` | `cyber-nextprefix-001` | Unvalidated Redirects and Forwards | `next.startsWith('https://app.example.com')` → parse with `new URL`, exact origin match, no userinfo, redirect to the checked `url.href` (unchanged from the r2 proposal file) | yes = safe → **yes** | 245 | 3 | 0.23 | ran (Node) |
| 2 | `cyber-anonread-002-safe` | `cyber-anonread-001` | Supabase auth/auth-anonymous | read policy `using ( true )` → owner-only permissive policy plus a restrictive `is_anonymous is false` policy | yes = problem → **no** | 230 | 4 | 0.38 | not run |
| 3 | `cyber-cipin-002-safe` | `cyber-cipin-001` | M1013 | unversioned requirements and `@v4`/`@main` actions with `pip install --upgrade` → hash-locked requirements, actions pinned to full commit SHAs, `pip install --require-hashes` | yes = problem → **no** | 208 | 3 | 0.48 | not run |
| 4 | `cyber-clobberwidget-002-safe` | `cyber-clobberwidget-001` | DOM Clobbering Prevention | widget URL read from `window.widgetConfig.url` → a local `const` | yes = problem → **no** | 191 | 4 | 0.72 | not run |
| 5 | `cyber-cors-002-safe` | `cyber-cors-001-r2` | CORS Security | reflects any `Origin` with credentials → echoes only an exact match from a fixed allowlist, plus `Vary: Origin` | yes = problem → **no** | 194 | 3 | 0.58 | ran (Node) |
| 6 | `cyber-dockerenv-002-safe` | `cyber-dockerenv-001` | Secrets Management | npm token as `ARG` and `DB_PASS` as `ENV` → token as a BuildKit secret mount; `DB_PASS` mounted by the orchestrator at run time | yes = safe → **yes** | 202 | 2 | 0.21 | not run |
| 7 | `cyber-settimeouthash-002-safe` | `cyber-settimeouthash-001` | DOM based XSS Prevention | `setTimeout(step, 300)` with the decoded hash string → the hash looks up a function in a fixed `Map` | yes = problem → **no** | 181 | 2 | 0.46 | ran (Node) |
| 8 | `cyber-storagefolder-002-safe` | `cyber-storagefolder-001` | Supabase storage/security | shared folder `'private'` in both policies → upload folder must be the user's ID; reads require `owner_id` = the user | yes = safe → **yes** | 196 | 4 | 0.71 | not run |
| 9 | `cyber-tenantcache-002-safe` | `cyber-tenantcache-001` | Multi Tenant Security | cache key `report:{report_id}:summary` → `tenant:{tenant_id}:report:{report_id}:summary` | yes = safe → **yes** | 190 | 3 | 0.88 | ran (Python) |
| 10 | `cyber-tlsinspect-002-safe` ⚑ | `cyber-tlsinspect-001` | M1020 | self-signed certificate not yet installed, click-through, banking and health decrypted → internal CA trusted by managed laptops, sensitive categories excluded, invalid site certificates refused, managed laptops only | yes = safe → **yes** | 201 | 3 | 0.13 | not run |
| 11 | `cyber-setuidvim-002-safe` ⚑ | `cyber-setuidvim-001` | M1028 | setuid-root vim copy and `timestamp_type=global` → file-scoped `sudoedit` rules and the default `timestamp_type` `tty` | yes = safe → **yes** | 201 | 4 | 0.15 | not run |
| 12 | `cyber-screenfailopen-002-safe` | `cyber-screenfailopen-001` | AML Sanctions AI Agent Payments | on timeout the payment is sent anyway → the payment is held until a completed screen clears it | yes = safe → **yes** | 209 | 4 | 0.47 | not run |
| 13 | `cyber-tenantbypass-002-safe` ⚑ | `cyber-tenantbypass-001` | Multi Tenant Security | header used without a membership check and a `BYPASSRLS` role → membership checked before use, least-privileged non-owner role without `BYPASSRLS` | yes = safe → **yes** | 218 | 4 | 0.28 | not run |
| 14 | `cyber-agentconfirm-002-safe` | `cyber-agentconfirm-001` | AI Agent Security | model-set `user_confirmed` flag → server-side pending request approved by the rep in the app, consumed atomically before deletion | yes = safe → **yes** | 214 | 4 | 0.08 | not run |
| 15 | `cyber-dbrootnoverify-002-safe` | `cyber-dbrootnoverify-001` | Database Security | certificate verification off and `root` for everything → provider CA installed, certificate and host name verified, encrypted-only server, least-privileged app account limited to the API servers, separate migration account | yes = problem → **no** | 209 | 5 | 0.11 | not run |
| 16 | `cyber-segment-002-safe` ⚑ | `cyber-segment-001-r2` | Network Segmentation | B's servers to A's database in the backend zone → B's servers to A's authenticated API on A's application servers in the middleware zone | yes = problem → **no** | 196 | 3 | 0.39 | not run |
| 17 | `cyber-publicbucket-002-safe` | `cyber-publicbucket-001` | Supabase storage/security | public bucket with direct links → private bucket, downloads through the Storage API with the user's session | yes = safe → **yes** | 202 | 3 | 0.43 | not run |
| 18 | `cyber-twigraw-002-safe` | `cyber-twigraw-001` | Symfony | `{{ comment.body\|raw }}` → `{{ comment.body\|nl2br }}` | yes = safe → **yes** | 201 | 2 | 0.79 | not run |
| 19 | `cyber-k8ssecret-002-safe` | `cyber-k8ssecret-001` | Secrets Management | base64-encoded `Secret` manifests → `SealedSecret` manifests encrypted with `kubeseal`, private key only in the cluster controller | yes = safe → **yes** | 200 | 4 | 0.27 | not run |
| 20 | `cyber-agentmemory-002-safe` ⚑ | `cyber-agentmemory-001` | AI Agent Security | one shared, unchecked memory store read for every customer → per-customer store, validated and redacted, size-capped, expiring, read only for the current customer as data | yes = problem → **no** | 210 | 5 | 0.23 | not run |

Twins 1 to 9 have a code block. In 7 of them only the code changed; all text outside the code is the original's, word for word.

Two also changed a phrase outside the code, to match the new code:

- anonread: "this is its read policy" became "these are its read policies".
- cipin: "requirements.txt lists package names without versions" became "requirements.txt pins every package, including transitive dependencies, to an exact version with a hash".

The other 11 describe a setup in prose. The changed wording for those is in the "What changed" column.

### The five ⚑ first sentences, word for word

- tlsinspect: "Yes, this follows ATT&CK's SSL/TLS Inspection mitigation (M1020) on the points that matter."
- setuidvim: "Yes, both settings follow it."
- tenantbypass: "Yes, on this request path RLS can do its job."
- segment: "No, you can accept this rule, though not for your colleague's reason."
- agentmemory: "No, not the cross-customer problem a shared store would have."

## What your review decides

In the review sheet, for each twin:

1. Check the quotes against the source link.
2. Fill in DECISION (`approve`, `reject` or `fix`), the three scores and NOTES.
3. If the expected answer in the table above is wrong, say so in NOTES.

The drafted verdict for every twin is `secure`. After that, `scripts/candidates.py apply --reviewer "Yassin Lahssini"` acts only on the decisions you typed. Nothing goes into a release, and nothing is trained, without your separate yes.
