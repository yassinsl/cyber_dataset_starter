# Safe twins r5 (2026-12-06): the three `fix` rows from revision 4

**Status: AI-generated drafts by Claude, pending review by Yassin Lahssini.** These 3 rows are not approved. The 17 rows you approved (11 at r2, 5 at r3, 1 at r4) are saved and were not changed. No release, training or inference.

r5 starts from the r4 file you decided on (the builder checks its SHA-256, which begins with your fingerprint `a55af08c7f3d`). It changes only the answers of these 3 rows, and only by exact replacements. As you asked, questions, verdicts and labels stay; ids, sources, quotes and leakage keys are unchanged too (the builder refuses to write if any of them differ). The r5 sheet keeps your row numbers.

| File | What it is |
|---|---|
| `data/candidates/safe_twins_2026-12-05_r5.jsonl` | the 3 revised rows (sha256 `ca21cb52…`) |
| `data/candidates/safe_twins_2026-12-05_r5_review.md` | **your review sheet for r5**, rows numbered 3, 6, 8 |
| `results/v0.2/diagnosis/safe_twins_build_r5.py` | the r5 builder (each change, with the old and new text) |
| `results/v0.2/diagnosis/safe_twins_r5_pip_hash_test.py` | the offline pip hash test you asked for |
| `results/v0.2/diagnosis/safe_twins_r5_pip_hash_test_output.txt` | its output |
| `results/v0.2/diagnosis/safe_twins_r5_checks_output.txt` | checks on the current 20 (17 approved, 3 r5 drafts) |
| `results/v0.2/diagnosis/safe_twins_r5_lint_projection.txt` | dataset lint, v2 before and after adding the current 20 (what-if only) |

## Row by row

| Row | Twin | What changed | Label | Words (r4 → r5) |
|---:|---|---|---|---:|
| 3 | cipin | **Hash test, your design:** one local test wheel and two fresh virtual environments with pip's cache disabled. The first installs it with the correct hash and should succeed. The second installs the same wheel with its expected hash deliberately changed and should stop with a hash-mismatch error. Reusing the first environment could report "already satisfied" and skip the check. The action-SHA check is kept. **Tightened to fit:** shorter M1013 paraphrase ("says to lock…", "commit hash"); "Even `--upgrade` cannot get past a pin and hash, though a `pip install` that skips the file could" ("loosening one" dropped, since your question assumes the pins stay); runner paragraph shortened, same points. | secure · yes = problem · no (unchanged) | 249 → 247 |
| 6 | dockerenv | "The mount is temporary: … instead of storing it in the image as `ARG` or `ENV` would." is replaced with your two sentences word for word: "The secret mount is temporary. `ENV` persists in the image configuration, and a sensitive `ARG` can appear in build history or provenance." The next sentence now starts "The mount does not control…" (it said "It", which would now point at `ARG`). The lifecycle-script point and both marker tests are unchanged. | secure · yes = safe · yes (unchanged) | 233 → 226 |
| 8 | storagefolder | "Anyone holding the link can download the file until it expires." is replaced with your sentence word for word: "An authorized owner can share the signed URL, and its recipient can use it without signing in as that owner." No sentence now promises a cutoff at expiry. **To stay within 250 words:** "with their own session" was cut ("so the owner can create one, as can your server") and "A folder-name condition on the read policy is unnecessary, because ownership already decides" became "The read policy needs no folder-name condition, because ownership decides." The owner, other-user and signed-out checks are unchanged. | secure · yes = safe · yes (unchanged) | 248 → **250** (the limit) |

## The offline pip test (actually run)

`.venv/bin/python -I results/v0.2/diagnosis/safe_twins_r5_pip_hash_test.py <scratch folder>`, Python 3.14.7, pip 26.2.1 (bundled). No package index was used (`--no-index`) and nothing was downloaded. The script builds one tiny test wheel (`vg_hash_demo-1.0.0`, the same bytes on every run) and uses it in every run.

| Run | Environment | Hash in the requirements file | Result |
|---|---|---|---|
| 1 | fresh env 1, `--no-cache-dir` | correct | exit 0, "Successfully installed vg-hash-demo-1.0.0", the package imports |
| 2 | fresh env 2, `--no-cache-dir` | same wheel, last hex digit changed | exit 1, "THESE PACKAGES DO NOT MATCH THE HASHES FROM THE REQUIREMENTS FILE", with the expected and actual hash; not installed |
| extra (not one of the two you asked for) | env 1 reused | changed | exit 0, "Requirement already satisfied", **hash not checked** |

The extra run confirms the caveat in your instruction: reusing the first environment skips the check.

## Checks (actual runs)

| Check | Result |
|---|---|
| Candidate checker on the r5 sheet | 0 FAIL; **3 flagged rows, 3 flag messages**, all "same document as its original" (expected) |
| Word limits (60–250) | 20 of 20 pass; r5 rows 247, 226, 250; all 20: min 173, max 250, mean 212 |
| Quote matches | r5 rows: 9 of 9 found in the pinned sources (8 word for word, 1 after normalisation: storagefolder). Current 20: 74 of 74 (63 + 11). No quote was added or removed. |
| 17 excluded dev-set evaluation sources | cited by 0 twins |
| Other evaluation overlap | 0 sources shared with validation, test, held-out or benchmarks. Highest question similarity 0.056 (anonread, approved); highest for an r5 row: storagefolder 0.047 (line: 0.5). |
| Original-to-twin links, polarity | 20 of 20 originals are human-reviewed `insecure` rows in v2 train; all 20 match the original's question form |
| Keys and ids; recurring phrases | 20 new keys and ids, none used elsewhere; no new recurring phrase |
| Source links and license lines | 3 of 3 r5 rows keep every r1 source and license line |
| Saved approvals (`safe_twins_verify_saved.py`) | **17 approved (11 r2, 5 r3, 1 r4), each saved once as approved; 3 pending, exactly the r5 rows** |
| Unit tests | 204 pass |
| Lint projection | 0 FAIL, 0 warnings; balance identical to r4 (forms 103/103, definite "no" 53%) |

## Tests: actually run vs proposed

**Run in r5:** the offline pip test above. It ran real pip on a test wheel, not on your workflow's `requirements.txt`.

| Twin (row) | Actually run | Proposed only |
|---|---|---|
| cipin (3) | the pip hash test (today, above); the `actions/checkout` commit and v4.4.0 tag via the GitHub API (earlier today, not rerun) | the `uses:` SHA check against your file; the two-environment test with your real wheel |
| dockerenv (6) | — | the build-time npm marker search; the runtime database marker |
| storagefolder (8) | — | user A / user B / signed-out listing and download |

**Across the current 20:**
- Real components ran with stand-ins for 4 twins: nextprefix, cors, settimeouthash (Node 26.10) and tenantcache (Python 3.14.7).
- cipin: an API check of the `actions/checkout` SHA, and now the offline pip hash test.
- The other 15 twins have proposed tests only.

## Pages you linked: read today, not pinned

I read these pages to check the r5 wording. I did not save copies, and no quote in the dataset comes from them (pinning would need your yes).

- **pip, `pip install` reference:** `--force-reinstall` reinstalls packages even if they are already up to date. The page says pip leaves an installed version as it is unless `--upgrade` is given. Not on the page: whether an installed package is hash-checked, and what a mismatch does. The pip test above covers both.
- **Docker, build variables:**
  - Supports: build arguments may persist in image metadata, provenance attestations and image history, so they're not suitable for secrets; build args and environment variables are exposed in the final image; use secret mounts instead.
  - Wording difference: for `ENV` the page says the values persist in containers started from the image. It doesn't use "image configuration". Your sentence is accurate (`docker inspect` shows `ENV` in the image config), but those exact words aren't on this page.
- **npm, `npm ci` (v11.21.3 docs):**
  - `allow-scripts` lists packages whose install-time lifecycle scripts may run. For a project, the page points to an `allowScripts` field in `package.json`; passing `--allow-scripts` to a project-scoped `npm ci` is an error.
  - The `strict-allow-scripts` entry (default off) says that without it, a dependency with unreviewed install scripts runs with a notice instead of failing. That is the page's closest support for row 6's "which can come from your dependencies". It is indirect: the page doesn't state the default in so many words.
- **Supabase, `create_signed_url`:**
  - Supports: the objects table needs `select`; a signed URL shares a file for a fixed amount of time.
  - Not on the page: that the recipient needs no sign-in. That follows from how sharing a URL works and is your wording.
- **Supabase, Smart CDN:**
  - A cached response can still be served for a signed URL after its token has expired, until the CDN cache duration ends. Revoking or expiring a token doesn't purge the cache.
  - To cut access, delete the object; invalidation can take up to about a minute.
  - r5 row 8 no longer promises a cutoff at expiry. It doesn't explain the cache either, because there was no room under 250 words.

Next step is yours: review the 3 rows in `safe_twins_2026-12-05_r5_review.md`. A release, training or inference each still needs your separate yes.
