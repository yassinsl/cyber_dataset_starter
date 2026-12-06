# Safe twins r4 (2026-12-06): the four `fix` rows from revision 3

**Status: AI-generated drafts by Claude, pending review by Yassin Lahssini.** These 4 rows are not approved. The 16 rows you approved (11 at r2, 5 at r3) are saved and were not changed. No release, training or inference.

r4 starts from the r3 file you decided on (the builder checks its SHA-256, which begins with your fingerprint `4b8dd4970e96`). It changes only these 4 rows, and only by exact replacements. The exception is row 3's answer, which is rewritten in full for the new question. Ids, sources, quotes and leakage keys are unchanged, and the r4 sheet keeps your row numbers.

| File | What it is |
|---|---|
| `data/candidates/safe_twins_2026-12-05_r4.jsonl` | the 4 revised rows (sha256 `a55af08c…`) |
| `data/candidates/safe_twins_2026-12-05_r4_review.md` | **your review sheet for r4**, rows numbered 3, 6, 8, 19 |
| `results/v0.2/diagnosis/safe_twins_build_r4.py` | the r4 builder (each change, with the old and new text) |
| `results/v0.2/diagnosis/safe_twins_r4_checks_output.txt` | checks on the current 20 (11 r2 + 5 r3 approved, 4 r4 drafts) |
| `results/v0.2/diagnosis/safe_twins_r4_lint_projection.txt` | dataset lint, v2 before and after adding the current 20 (what-if only) |
| `results/v0.2/diagnosis/safe_twins_verify_saved.py` | checks that the 16 approvals are saved once each, as approved |

## Row by row

| Row | Twin | What changed | Label | Words |
|---:|---|---|---|---:|
| 3 | cipin | **Your question, word for word:** "Can either action reference or a listed Python dependency silently move to a newer version while these pins stay in place?" The answer opens "No, both action references name full-length commit SHAs…". The illustrative `some-org/setup-tool` line and the runner-image paragraph are kept. Test: in a clean virtual environment with pip's cache disabled, the install should succeed. Then change the listed hash of the file pip actually downloaded, not another hash on the same line, and the install should fail. `pip download` was dropped. The documented `question_form_change` from r3 is removed. | **secure · yes = problem · no** (back to the original's form) | 249 |
| 6 | dockerenv | Opens with your two sentences word for word, so it no longer guarantees that neither secret was written into the image. The mount is described as temporary, for that `RUN` instruction only. Any command in that step can read the token, including the lifecycle scripts `npm ci` runs, which can come from dependencies. A command or script could persist it (by copying `/root/.npmrc` into the image) or log it. "any new step that touches the mounted file" now reads "any command that copies, logs or exports the mounted file's contents". The build-time and runtime marker tests are unchanged. | secure · yes = safe · yes | 233 |
| 8 | storagefolder | The signed-URL paragraph no longer implies that signed links depend on your server. Creating one needs `select` access to the object, so the owner can create one with their own session (as can your server), and anyone holding the link can download until it expires. The owner policy protects ordinary session requests; it does not prevent an authorized owner from sharing a link. The opening and the signed-out test are unchanged. | secure · yes = safe · yes | 248 |
| 19 | k8ssecret | Your sentence word for word: "Anyone holding a sealing private key or its backup can decrypt values sealed with the corresponding public key." Added: the controller can keep several keys after rotation, each still decrypting what it sealed. If the matching key and all backups are lost, recovery requires an existing plaintext copy or a replacement credential before resealing. Git claim limited to the committed ciphertext ("that committed value does not reveal the password"). "would bypass it" now reads "would bypass the encryption", since "it" no longer had a clear referent. The test is unchanged. | secure · yes = safe · yes | 244 |

## Checks (actual runs)

| Check | Result |
|---|---|
| Candidate checker on the r4 sheet | 0 FAIL; **4 flagged rows, 4 flag messages**, all "same document as its original" (expected). r3's sheet had 9 rows / 9 messages, r2's 20 rows / 25 messages. |
| Quote matches | r4 rows: 13 of 13 found in the pinned sources (12 word for word, 1 after normalisation: storagefolder). Current 20: 74 of 74 (63 + 11). No quote was added or removed. |
| Original-to-twin links, polarity | 20 of 20 originals are human-reviewed `insecure` rows in v2 train, with the same main source. All 20 match the original's question form; documented form changes: none. |
| 17 excluded dev-set sources | cited by 0 twins |
| Evaluation overlap | 0 of 18 sources shared with validation, test, held-out or benchmarks. Highest question similarity is 0.056 (anonread, an approved row; line: 0.5). The highest for an r4 row is storagefolder, 0.047. |
| Keys and ids | 20 case keys and 20 ids, none used in any other set |
| Recurring phrases vs the 165 train answers | none (source-title exemption "security cheat sheet", 6 of 20) |
| Source links and license lines | 4 of 4 r4 rows keep every r1 source and license line |
| Unit tests | 204 pass |
| Lint projection | 0 FAIL, 0 warnings; same balance as the r2 projection (forms 103/103, definite "no" 53%) |

## Tests: actually run vs proposed

**In this revision (r4): no new test was run.** Each test in the 4 r4 answers is proposed only.

| Twin (row) | Actually run | Proposed only |
|---|---|---|
| cipin (3) | earlier today: the `actions/checkout` commit and its v4.4.0 tag, via the GitHub API (not rerun for r4) | the SHA check of each `uses:` line in your file; the clean-environment install; the invalidated-hash install |
| dockerenv (6) | — | the build-time npm marker search; the runtime database marker |
| storagefolder (8) | — | user A / user B / signed-out listing and download |
| k8ssecret (19) | — | sealing a throwaway value; the different-key controller |

**Across the current 20:**
- Real components ran with stand-ins for 4 twins:
  - Node 26.10: nextprefix (WHATWG `URL`, `node:querystring`, a custom-parser stand-in), cors (the middleware code) and settimeouthash (`decodeURIComponent`, `Map`, `URIError`).
  - Python 3.14.7: tenantcache.
- 1 twin had a fact checked by API: cipin's `actions/checkout` SHA.
- The other 15 twins have proposed tests only.

**Correction to the r3 report:** it said "the other 7 r3 rows" were proposal-only. The right number is **six** (rows 6, 8, 10, 11, 19, 20): rows 1 and 5 had stand-in checks and row 3 had its SHA checked. `safe_twins_2026-12-05_r3_changes.md` now says so, with a dated correction note.

## Pages you linked: read today, not pinned

I read these pages to check the r4 wording. I did not save copies, and no quote in the dataset comes from them (pinning would need your yes).

- **pip, Secure installs:**
  - Supports: requirements must be pinned with `==` (or a URL or path); hashes are required for all dependencies, and an unlisted dependency is an error; a package may list several hashes; hash checking also works with `pip download`.
  - Not on the page: what happens on a hash mismatch, and anything about a clean environment. The page says the locally built wheel cache is also used in hash-checking mode. Disabling the cache is your test design, so pip can't install a file it already has.
- **Docker, Build secrets:**
  - Supports: a secret mount makes the secret temporarily available inside the build container for the duration of the build instruction; build args and environment variables persist in the final image.
  - Not on the page: what other commands in the same step can do with the secret. That part is reasoning.
- **npm, Scripts:**
  - Supports: `npm ci` runs `preinstall`, `install`, `postinstall`, `prepublish`, `preprepare`, `prepare` and `postprepare`.
  - Not on the page: it does not plainly say that dependencies' own install scripts run. Row 6's "which can come from your dependencies" rests on npm's general behaviour, not on this page. Please judge it, or tell me to drop those words.
- **Supabase, `create_signed_url`:**
  - Supports: the objects table needs `select` permission; a signed URL shares a file for a fixed amount of time.
  - The downloads guide adds that a single signed URL cannot be revoked except by deleting, moving or renaming the object. This is not in the answer.
  - Our pinned access-control page already says Storage checks policies when it creates a signed URL.
- **Sealed Secrets README:**
  - Supports: keys are renewed every 30 days and old keys are not deleted, so older SealedSecrets can still be decrypted; a leaked key compromises everything sealed with it; if the keys are lost, you regenerate the passwords and seal them again.
  - Not in the README: "an existing plaintext copy". That half of the recovery sentence is your wording and follows from the logic.

Next step is yours: review the 4 rows in `safe_twins_2026-12-05_r4_review.md`. A release, training or inference each still needs your separate yes.
