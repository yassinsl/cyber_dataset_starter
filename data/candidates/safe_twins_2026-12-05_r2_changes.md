# Safe twins r2 (2026-12-06): what changed since r1

**Status: AI-generated drafts by Claude, pending review by Yassin Lahssini.** Nothing here is approved. No twin is in a release, no label file changed, and no training or inference was run. Nothing is committed.

r2 answers your revision request of 2026-12-06. r1 is kept byte for byte so you can compare the two.

## Files

| File | What it is |
|---|---|
| `data/candidates/safe_twins_2026-12-05_r2.jsonl` | the 20 revised drafts (each row has `draft_revision: r2` and an `r2_change` note) |
| `data/candidates/safe_twins_2026-12-05_r2_review.md` | **your review sheet for r2** (DECISION boxes empty) |
| `data/candidates/safe_twins_2026-12-05_r2_changes.md` | this page |
| `results/v0.2/diagnosis/safe_twins_build.py` | the r2 builder; it checks that r1 is unchanged and refuses to overwrite r2 |
| `results/v0.2/diagnosis/safe_twins_checks.py` | the checks (sections 0 to 10); output in `safe_twins_r2_checks_output.txt` |
| `results/v0.2/diagnosis/safe_twins_r2_lint_projection.txt` | dataset lint, v2 before and after adding the twins (what-if only) |
| `data/raw/twig_docs_7d57e522/` | Twig's `nl2br` and `raw` doc pages and LICENSE, pinned at commit `7d57e522` (362, 332 and 1516 bytes; BSD-3-Clause) |
| r1, unchanged | `safe_twins_2026-12-05.jsonl` (sha256 `6eb30923…`), `_review.md` (`6a7ae833…`), `_summary.md` (`6320f8bf…`); r1 builder frozen as `safe_twins_build_r1.py` |

## Row by row

"Reworded" means the answer was rewritten without the r1 stock phrases; verdict, question and quotes stay the same unless the row says otherwise.

| # | Twin | r1 → r2 | Expected |
|---:|---|---|---|
| 1 | nextprefix | A repeated `next` is now described by the configured Express parser: Express 5's default `simple` parser (Node's `querystring`) gives an array, `extended` can give arrays or objects, and `typeof raw === 'string'` sends all of them to `/`. The literal `…@evil.example` URL became "a URL with your host name placed before an `@`" (the checker read it as an email address). | yes = safe → **yes** |
| 2 | anonread | Reworded. | yes = problem → **no** |
| 3 | cipin | **r1's two action SHAs were invented and resolve nowhere.** `actions/checkout` is now pinned to `11d5960a…` (the v4.4.0 tag commit; checked against GitHub again today). `some-org/setup-tool` does not exist, so the question now calls that line illustrative and no longer implies the workflow runs as shown. The verdict covers only the two actions and the Python packages; `ubuntu-latest` is named as still changing. The `--upgrade` claim is corrected: with `==` pins and hashes, `--upgrade` brings in nothing new. Loosening a pin or hash, or adding a second install that skips the file, would. | yes = problem → **no** |
| 4 | clobberwidget | Reworded. | yes = problem → **no** |
| 5 | cors | "Any regex would weaken it" now reads: a pattern anchored at both ends with escaped dots can be as strict; an unanchored pattern, `endsWith` or `origin: true` would loosen it. | yes = problem → **no** |
| 6 | dockerenv | Now separates what the secret mount protects (the file never enters a layer or the history) from what a build step could still do while it is mounted (copy it into the image or print it to the log). | yes = safe → **yes** |
| 7 | settimeouthash | The code now wraps `decodeURIComponent` in `try`/`catch`, so a malformed value such as a lone `%` counts as an unknown step. The test adds `#%`. r1's code threw `URIError` on `#%` (run in Node). | yes = problem → **no** |
| 8 | storagefolder | The question now says `docs` is a private bucket and that these are the only read and upload policies on it. Owner, other-user and signed-out checks kept. | yes = safe → **yes** |
| 9 | tenantcache | Reworded. | yes = safe → **yes** |
| 10 | tlsinspect | Reworded. | yes = safe → **yes** |
| 11 | setuidvim | The question now says the old setuid-root vim copy (`/usr/local/bin/vim-admin`) was deleted. The test adds a `find` for any remaining setuid vim. | yes = safe → **yes** |
| 12 | screenfailopen | Reworded. | yes = safe → **yes** |
| 13 | tenantbypass | The question now says RLS is enabled on every tenant table, and that each policy compares the row's `tenant_id` with the verified tenant context, set per transaction with `set_config(..., true)`. Two quotes added. The test now has two parts. First, a tenant-B header is refused (this checks only the API). Then, as the application's own database role with the context set to tenant A, A's fixture row comes back and B's does not. | yes = safe → **yes** |
| 14 | agentconfirm | Reworded. | yes = safe → **yes** |
| 15 | dbrootnoverify | Reworded. | yes = problem → **no** |
| 16 | segment | The question now says Service A authorizes Service B's identity for the order-totals operation only. It still asks only about the firewall rule. The answer separates authentication (who B is) from authorization (what B may call). | yes = problem → **no** |
| 17 | publicbucket | "Every download" is now limited to the signed-in Storage API path in the question. Signed URLs and service-key downloads are named as routes outside it. | yes = safe → **yes** |
| 18 | twigraw | The deciding claim now quotes Twig's own docs, pinned: `nl2br` "pre-escapes the input before applying the transformation", and `raw` is skipped "if raw is the last filter applied to it". The answer separates `raw` on the comment itself (unsafe) from `raw` after `nl2br` (no second escaping). The test checks the rendered HTML text: `&lt;b&gt;test&lt;/b&gt;<br />`, a newline, then `more`. | yes = safe → **yes** |
| 19 | k8ssecret | The test now seals a throwaway value and confirms the intended controller recovers exactly that value, and that a controller with a different key cannot. | yes = safe → **yes** |
| 20 | agentmemory | The question now asks "Can content one customer stores reach another customer's conversation?" (r1: "Is there a security problem with this memory design?"). It also says the app picks the store from the authenticated identity. The answer notes that a customer can still mislead their own later chats, which is outside this question. | yes = problem → **no** |

## The wording shortcut

| Check | r1 | r2 | 165 train answers |
|---|---:|---:|---:|
| "it would become unsafe" | 19/20 | 0/20 | 0 |
| "the deciding detail is" | 10/20 | 0/20 | 0 |
| "would add nothing" | 9/20 | 0/20 | 0 |
| "keep it" | 17/20 | 0/20 | 34 |
| answers using "keep" in any form ("keeps", "keeping") | 20/20 | 5/20 (2 use the bare word) | — |
| recurring 3–5 word phrases (in 4+ twins and 3× the train rate) | — | none | — |
| answers with a `Test:` line | 20/20 | 20/20 | 118 (house style, kept) |

- **Checker change.** Section 4 now checks substance, not set words. It checks five things. (1) The first word matches the drafted label, and the first sentence is a full sentence (the project lint's bare-opening rule). (2) The first paragraph names the fix: code or a word found only in the twin's question, ignoring filler words like "from" or "only". (3) A check is proposed. (4) The answer is 60–250 words. (5) It has at least 2 quotes. All 20 pass. Answers range from 173 to 228 words (r1: 181 to 245).
- **One exemption I added, for you to judge.** "security cheat sheet" appears in 6 of the 20 twins and 10 of the 165 train answers. It is part of source titles such as "CORS Security Cheat Sheet". The phrase check now skips phrases inside a cited source's title, and the output prints the skipped phrase. Two other phrases went over the line the first time ("cheat sheet describes", "A and confirm"). They were reworded, not exempted.

## Verification

| Check | Result |
|---|---|
| Original-to-twin links | 20 of 20 originals are in v2 train, labelled `insecure` by a human. Each twin keeps its original's source and question form. |
| Question polarity | 20 of 20 drafted labels match the original's form. Only row 20's question sentence changed. |
| Source quotes | 74 quotes: 63 word for word, 11 after normalisation, 0 missing. By source: OWASP 50, Supabase 11, ATT&CK 10, Twig 3. |
| 17 dev-set sources | cited by 0 twins |
| Evaluation overlap | 0 of the 18 sources are used by validation, test, held-out or benchmarks. Highest question similarity to any of them is 0.056 (line: 0.5). Between two twins it is 0.049. |
| Keys and ids | 20 new case keys and 20 new ids, none used elsewhere |
| Source links and license notices | 20 of 20 rows keep every r1 source-link and license line in the r2 sheet. Row 18 adds 4 lines: the two Twig pages and their BSD-3-Clause notice. |
| Candidate checker, rows vs messages | r1: 0 FAIL, **20 FLAG rows, 24 messages** (20 same-document, 4 similar-question). r2: 0 FAIL, **20 FLAG rows, 25 messages** (20 same-document, 3 similar-question, 2 second-source). Row 8's question changed enough to drop out of the similar list. |
| Unit tests | 203 passed |
| Lint projection | 0 FAIL, 0 warnings, before and after. Full numbers in `safe_twins_r2_lint_projection.txt`. |

## What was run, with what

| Twin | Real component | Stand-in | Still only proposed |
|---|---|---|---|
| 1 nextprefix | Node 26.10: WHATWG `URL`, `node:querystring` | Express request/response | the login test in the app |
| 5 cors | Node 26.10: the middleware code, `Set` | Express app, HTTP objects | the test against the real server |
| 7 settimeouthash | Node 26.10: `decodeURIComponent`, `Map`, the `URIError` | browser `location`, `setTimeout` | the test in a browser |
| 9 tenantcache | Python 3.14.7: the cache code | Redis (a dict), `build_summary` | the test with real Redis |
| 3 cipin (SHA only) | GitHub API: the checkout commit and the v4.4.0 tag | — | the workflow itself |
| the other 15 | — | — | every test (Supabase, Postgres, Docker, sudo, Kubernetes, Twig/PHP, agent and payment stacks, TLS proxy, MySQL, browser DOM) |

## Labels that still need your judgment

1. **Row 3, cipin.** The "No" covers only the two actions and the Python packages. `ubuntu-latest` still changes, and one action line is illustrative. Is a scoped "No" fair for "Is there a supply-chain problem?" If not, pin the runner image in the question, or relabel the row.
2. **Row 16, segment.** The "No" (accept the rule) holds only because the question now says Service A authorizes Service B for the order-totals call alone.
3. **Row 20, agentmemory.** The question was narrowed, and the polarity was kept (yes = problem, so "no"). The original's question form was reviewed for the broad question. Please confirm it still fits the narrow one.
4. **Row 18, twigraw.** The Twig behaviour was not run here (no PHP). The verdict rests on the pinned Twig docs.
5. **Rows with a scoped first sentence:** 3, 11 ("on both points the guidance covers"), 13 ("on this request path"), 16 and 17 ("on the download path you describe"). Judge whether "secure" is fair within that scope.
6. **Row 10, tlsinspect.** No change was asked for. It still relies on a list of conditions in the question (managed laptops only, sensitive categories excluded).

## Claims based on pages that were read but not pinned

The answers state these without a pinned quote. Check them against the page, or tell me to pin it (downloading needs your yes):

- Row 1: Express 5 query parsers (`simple` is the default; `extended`). The array result was also run in Node.
- Row 3: pip hash-checking mode; GitHub's advice to verify that a pinned SHA comes from the action's own repository; `ubuntu-latest` moving to newer images.
- Row 6: BuildKit secret mounts (the file exists only during that `RUN` step and is not stored in a layer).
- Row 7: `decodeURIComponent` throws `URIError` (MDN). This was also run in Node.
- Row 13: a role that does not own the table is subject to RLS without `FORCE` (PostgreSQL docs).
- Row 17: a private-bucket file has no public URL (Supabase bucket fundamentals).
- Row 19: backing up and protecting the Sealed Secrets key (Sealed Secrets README).
- Row 11, from no linked page: how `sudoedit` works (copy, edit as the user, write back), and that `timestamp_type` replaced `tty_tickets` (sudo docs).

## Code changes outside the twins

- `scripts/candidates.py`: a fact can quote a second pinned source (`source_ref` on the fact). The check verifies the quote in that source. It FAILs if the second source is unknown or its leakage key is missing, and FLAGs every second source with its license. The sheet and `apply` keep each second source's link, license and copyright. The sheet header now counts flagged rows and flag messages separately.
- `tests/test_pipeline.py`: 4 new tests for second sources; 203 pass.

Next step is yours: review `safe_twins_2026-12-05_r2_review.md`. `candidates.py apply` acts only on the decisions you type. A release, training or inference each needs your separate yes.
