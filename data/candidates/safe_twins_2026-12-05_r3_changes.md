# Safe twins r3 (2026-12-06): the nine `fix` rows

**Status: AI-generated drafts by Claude, pending review by Yassin Lahssini.** These 9 rows are not approved. The 11 rows you approved at r2 are saved (`safe_twins_approval_2026-12-06.md`) and were not changed. No release, training or inference.

r3 starts from the r2 file you decided on (the builder checks its SHA-256). It changes only these 9 rows, and only by exact replacements. Ids, sources, quotes and leakage keys are unchanged. The r3 sheet keeps your row numbers.

| File | What it is |
|---|---|
| `data/candidates/safe_twins_2026-12-05_r3.jsonl` | the 9 revised rows (sha256 `4b8dd497…`) |
| `data/candidates/safe_twins_2026-12-05_r3_review.md` | **your review sheet for r3**, rows numbered 1, 3, 5, 6, 8, 10, 11, 19, 20 |
| `results/v0.2/diagnosis/safe_twins_build_r3.py` | the r3 builder (each change, with the old and new text) |
| `results/v0.2/diagnosis/safe_twins_r3_checks_output.txt` | checks on the current 20 (11 approved r2 rows + 9 r3 rows) |
| `results/v0.2/diagnosis/safe_twins_r3_lint_projection.txt` | dataset lint, v2 before and after adding the current 20 (what-if only) |

## Row by row

| Row | Twin | What changed | Expected | Words |
|---:|---|---|---|---:|
| 1 | nextprefix | The test now sends `next` twice under the app's configured parser. With the default `simple` parser the array falls back to `/`. With a custom parser that selects one string, the result follows that string's parsed origin: `/account` is followed and `//evil.example` lands on `/`. The sentence "Redirecting to `url.href` rather than `raw` matters too" was cut to stay under 250 words; the cheat-sheet sentence already says to redirect with the validated URL. | yes = safe → **yes** | 247 |
| 3 | cipin | **Your question, word for word.** The `some-org/setup-tool` line stays marked illustrative. The answer is rewritten for the new question: both action references are full commit SHAs and every package has `==` and a hash. It adds that even a versioned label such as `ubuntu-24.04` receives image updates. The test checks each SHA is a commit in the action's own repository, checks each artifact against its hash (`pip download --require-hashes`), and confirms a changed hash fails the install. | **yes = safe → yes** (changed, see below) | 246 |
| 5 | cors | "only if it is anchored at both ends and escapes every dot" is replaced: the requirement is an exact match of the complete allowed origin, so any replacement, a regex included, must accept exactly those strings. The `Set` code and both tests are unchanged. | yes = problem → **no** | 194 |
| 6 | dockerenv | "`npm ci` only reads it" is removed. BuildKit makes the file readable to everything in that `RUN` step, where npm lifecycle scripts from your packages and their dependencies can run and could copy or log it. The test now uses a disposable npm marker at build time and a database marker mounted only at run time. | yes = safe → **yes** | 231 |
| 8 | storagefolder | Opens with your sentence (your curly apostrophe written straight). The signed-URL exception is kept. Signed-out test: the listing discloses no private object (an empty result is fine), and a direct download returns no file. | yes = safe → **yes** | 217 |
| 10 | tlsinspect | "On inspected connections a laptop sees only the proxy-issued certificate". The test checks that an ordinary site shows the inspection CA's certificate and that the banking site passes through with its own certificate. | yes = safe → **yes** | 203 |
| 11 | setuidvim | The test checks `/usr/local/bin/vim-admin` directly (`ls -l`, no such file). It says that `find / -xdev -perm -4000` stays on the root filesystem and would skip a separately mounted `/usr/local`. | yes = safe → **yes** | 226 |
| 19 | k8ssecret | The claim is limited to the sealed value committed to Git: the repository alone does not reveal the password, and anyone holding the private key, including through a backup, can decrypt every sealed value. The test is unchanged (intended controller recovers the throwaway value; a different-key controller does not). | yes = safe → **yes** | 218 |
| 20 | agentmemory | "your design does each" is replaced. The design validates, redacts, caps size and expires entries, and choosing the store from the authenticated identity isolates memory between customers. Memory is meant to persist across one customer's own sessions. The narrowed question and its label are kept. | yes = problem → **no** | 235 |

## Checks (actual runs)

| Check | Result |
|---|---|
| Candidate checker on the r3 sheet | 0 FAIL; **9 flagged rows, 9 flag messages**, all "same document as its original" (expected: each twin stays in its original's split group). For comparison, r2's sheet had 20 flagged rows and 25 messages. |
| Quote matches | r3 rows: 31 of 31 found (29 word for word, 2 after normalisation). Current 20: 74 of 74 (63 + 11). |
| Original-to-twin links, polarity | 20 of 20 originals are human-reviewed `insecure` rows in v2 train, with the same main source. Polarity matches the original's form in 19; row 3 has a documented change (below). |
| 17 excluded dev-set sources | cited by 0 twins |
| Evaluation overlap | 0 of 18 sources shared with validation, test, held-out or benchmarks. Highest question similarity to any of them is 0.056 (line: 0.5). |
| Keys and ids | 20 case keys and 20 ids, none used in any other set |
| Recurring phrases vs the 165 train answers | none (the source-title exemption for "security cheat sheet" still applies, 6 of 20) |
| Source links and license lines | 9 of 9 r3 rows keep every r1 source and license line |
| Unit tests | 204 pass |
| Lint projection | 0 FAIL, 0 warnings |

## Which tests actually ran

| Twin | Real component | Stand-in | Still only proposed |
|---|---|---|---|
| 1 nextprefix | Node 26.10: WHATWG `URL`, `node:querystring` | Express request/response; **a custom parser** (a function picking the first or last value): first gives `/account`, last gives `/` | the login test in the app |
| 5 cors | Node 26.10: the middleware code, `Set` | Express app, HTTP objects | the test against the real server |
| 7 settimeouthash (approved) | Node 26.10: `decodeURIComponent`, `Map`, `URIError` | browser `location`, `setTimeout` | the test in a browser |
| 9 tenantcache (approved) | Python 3.14.7: the cache code | Redis (a dict), `build_summary` | the test with real Redis |
| 3 cipin | GitHub API, earlier today: the `actions/checkout` commit and its v4.4.0 tag | — | the SHA and hash test in your workflow |
| the other 6 r3 rows (6, 8, 10, 11, 19, 20) | — | — | every test (Docker, Supabase, TLS proxy, sudo, Kubernetes, agent stack) |

**Correction (2026-12-06, asked for by Yassin Lahssini):** this table first said "the other 7 r3 rows". That was wrong. Of the 9 r3 rows, rows 1 and 5 had stand-in checks and row 3 had its `actions/checkout` SHA checked, so **six** r3 rows (6, 8, 10, 11, 19, 20) remained proposal-only. Rows 7 and 9 in the table are approved r2 rows, not r3 rows.

## Labels that need your judgment

1. **Row 3, question form.** Your question asks whether the references are pinned, so "yes" now means safe. The row is labelled `secure · yes = safe · yes` (r2: `yes = problem · no`). The verdict is still `secure`, but the question form now differs from the original's reviewed form, `yes_means_insecure`. The row is marked `question_form_change` so the checks accept it. Please confirm; it also makes this twin a looser match for its original.
2. **Row 6.** The "yes" stays, but the answer now says npm lifecycle scripts can read the token during the build. Is "acceptable" still the right verdict without `--ignore-scripts` or a dependency review in the scenario? I did not add either, because you asked not to expand the scenarios.

## Claims based on pages that were read but not pinned (new or changed in r3)

- Row 3: GitHub-hosted runner images, including versioned labels, receive regular updates (GitHub docs). `pip download --require-hashes` checks artifacts against their hashes (pip docs).
- Row 6: BuildKit makes the secret available to the whole `RUN` step (Docker docs). npm runs lifecycle scripts during `npm ci` (npm docs, not one of your links).
- Row 10: on an excluded site the browser sees the site's own certificate (follows from the setup; no source quoted).

Next step is yours: review the 9 rows in `safe_twins_2026-12-05_r3_review.md`. A release, training or inference each still needs your separate yes.
