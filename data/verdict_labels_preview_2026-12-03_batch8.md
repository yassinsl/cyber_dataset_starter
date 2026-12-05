# Label preview for batch 8 (draft acef83532ab6, 2026-12-03)

**Status: All 20 Batch 8 labels approved and recorded in entry 6.**

**Reviewer: Yassin Lahssini** · Draft author: Claude

- **What this was:** a preview of the verdict labels Claude suggested for the 20 approved batch 8 examples, drafted in `data/verdict_labels_draft_2026-12-03_batch8.jsonl` (sha256 `acef83532ab614c8a59bae77bf57906baae64e9ff72777ff76eda6f583e1ee57`). Yassin Lahssini approved all 20 on 2026-12-03 (entry 6; see "Decision" below).
- **Where each label came from:** the suggested label of the exact version Yassin approved, found by matching the saved question and answer (8 original, 7 revision 1, 5 revision 2).
- **Checks done before approval:** exactly one matching version per example; every label followed the yes/no rules; every batch 8 answer opened with the word matching its expected answer. No problems.
- **Earlier words (reference only):** rows 4, 7 and 13 quote verdict words from Yassin's review of 2026-12-02, and each draft agreed. They were not label approvals; entry 6 is the single label approval.
- **Label files:** while this preview was pending, the reviewed set (`data/verdict_labels_reviewed_2026-12-02_batch7.jsonl`, 144 rows) and the checker's default were left unchanged. Since the approval, `data/verdict_labels_reviewed_2026-12-03_batch8.jsonl` (164 rows) is the **checker's current default** (`scripts/dataset_lint.py`).

**How to read a label:** `verdict · question type · expected answer`. "yes = safe" means a "yes" answer says the setup is safe; "yes = problem" means a "yes" answer says there is a problem. The expected answer is "yes", "no", or "—" for "can't tell". "Answer opens" in the table shows the actual first words of each answer.

## The 20 labels (suggested by Claude, approved in entry 6)

| Row | Example | Version approved | Question asked | Answer opens | Label (verdict · question type · expected answer) | Verdict words you used earlier |
|---:|---|---|---|---|---|---|
| 1 | `cyber-sessionlogout-001` | original | If someone copied a user's `sid` cookie before the user logged out, can they still use that session afterwards? | Yes, a copied `sid` keeps working after this logout: the route only tells the … | **insecure · yes = problem · yes** | — |
| 2 | `cyber-tenantpool-001` | revision 2 | Could a request end up running with another tenant's context? | Yes, a request can inherit the previous tenant's context. The `false` argument makes this … | **insecure · yes = problem · yes** | — |
| 3 | `cyber-headersnginx-001` | original | Does this give us what we want? | Yes, as described, every response gets exactly one `X-Frame-Options: DENY` and the other two … | **secure · yes = safe · yes** | — |
| 4 | `cyber-cachedeception-001` | revision 1 | Could the CDN end up showing one user's account page to other people? | Yes, the CDN can store one user's account page and serve it to others. … | **insecure · yes = problem · yes** | "Keep the “yes, it could happen” verdict." (2026-12-02) |
| 5 | `cyber-corsallow-001` | revision 1 | Can a website outside our two allowed origins read a signed-in user's `/api/account` response? | No, a website outside those two origins can't read it, from what you show. … | **secure · yes = problem · no** | — |
| 6 | `cyber-uuidids-001` | original | Is the finding fixed? | No, the finding is not fixed. The UUIDs make IDs practically impossible to guess, … | **insecure · yes = safe · no** | — |
| 7 | `cyber-vendoriframe-001` | revision 2 | Can the vendor's script read our session cookie or the checkout page? | No, not with this setup. The Third Party JavaScript Management cheat sheet describes putting … | **secure · yes = problem · no** | "The direct cookie and checkout-page isolation verdict still holds." (2026-12-02) |
| 8 | `cyber-securitytxt-001` | revision 1 | Is our disclosure setup ready? | No, it is only partly ready. Publishing security.txt at `/.well-known/` is one of the … | **partial · yes = safe · no** | — |
| 9 | `cyber-abusecase-001` | original | Is this a sound way to turn attack ideas into requirements? | Yes, this follows the Abuse Case cheat sheet closely. It proposes a workshop with … | **secure · yes = safe · yes** | — |
| 10 | `cyber-exploitchain-001` | revision 2 | Was our server compromised? | I can't tell from the access log alone: it shows the first steps of … | **not enough info · yes = problem · —** | — |
| 11 | `cyber-dnstunnel-001` | revision 2 | Is this something to act on? | Yes, act on it now: this matches what ATT&CK's DNS tunneling detection strategy looks … | **insecure · yes = problem · yes** | — |
| 12 | `cyber-domainfront-001` | original | Is this laptop being used for domain fronting to hide malicious traffic? | I can't tell from this one session. A TLS Server Name Indication that doesn't … | **not enough info · yes = problem · —** | — |
| 13 | `cyber-spraying-001` | revision 1 | Is this an attack? | Yes, this looks like distributed password spraying. ATT&CK's detection strategy describes spraying as a … | **insecure · yes = problem · yes** | "Keep the urgent verdict for suspected password spraying." (2026-12-02) |
| 14 | `cyber-bruteone-001` | original | Was this account brute-forced? | I can't tell from this alone. ATT&CK's brute-force detection strategy looks for multiple authentication … | **not enough info · yes = problem · —** | — |
| 15 | `cyber-tdeonly-001` | revision 1 | An auditor asks whether this protects the ID numbers, including if someone finds a SQL injection flaw in our web app. Does it? | No, only against some threats. The Cryptographic Storage cheat sheet lists the levels where … | **partial · yes = safe · no** | — |
| 16 | `cyber-dekleak-001` | revision 2 | Are the files protected again? | No, the files are not protected again. Re-wrapping changed only the key that protects … | **insecure · yes = safe · no** | — |
| 17 | `cyber-k8ssecret-001` | revision 1 | Is this a safe way to store the password? | No, base64 is an encoding, not encryption: anyone who can read the repository, its … | **insecure · yes = safe · no** | — |
| 18 | `cyber-sqlparam-001` | original | Can a user inject SQL through `status`? | No, a user cannot inject SQL through `status`. Both values go to the database … | **secure · yes = problem · no** | — |
| 19 | `cyber-antiforgery-001` | revision 1 | Could another website make a signed-in user's browser delete their account? | I can't tell from this controller alone, because the protection that matters is configured … | **not enough info · yes = problem · —** | — |
| 20 | `cyber-threatstale-001` | original | Does it still cover our system? | No, only part of it. The Threat Modeling cheat sheet says threat modeling is … | **partial · yes = safe · no** | — |

## Points flagged for a second look (before approval)

- **Rows 5, 7 and 18 are "secure" only within their questions:** row 5 for websites outside the two allowed origins; row 7 for the cookie and checkout page (the answer says the current origin check also rejects the widget's own messages); row 18 for SQL injection through `status`.
- **Rows 8, 15 and 20 are "partial":** security.txt lacks `Expires` and an escalation path; disk and database encryption protect data at rest but not query access; the threat model covers only the original flows.
- **Rows 10, 12, 14 and 19 are "not enough info":** each answer lists what it would need. Row 19 is the dataset's first not-enough-info code review.
- **Row 16** uses "yes = safe" with expected answer "no" ("Are the files protected again?").

## Counts (dataset check rerun on 2026-12-03 with the checker's default label file)

| | Batch 8 (20) | All 150 current examples |
|---|---:|---:|
| Failures / warnings | 0 / 0 | 0 / 0 |
| Verdicts | insecure 8, secure 5, not enough info 4, partial 3 | insecure 65, secure 40, partial 22, not enough info 20, explanation 3 |
| Question types | yes = problem 12, yes = safe 8 | yes = problem 70, yes = safe 66, open 13, choice 1 |
| Expected answer | no 9, yes 7, can't tell 4 | no 63, yes 53, n/a 34 |
| Secure share (minimum 25%) | 5 of 20 (25%) | 40 of 150 (27%) |
| Not enough info (minimum 10%) | 4 of 20 (20%) | 20 of 150 (13%) |

- The 34 `n/a` comprise 20 "can't tell" answers, 13 open questions and 1 choice question (no example is in two of these groups).
- "Expected answer" is the label's conclusion, not the literal first word. Across all 150, 48 answers literally begin with "No" and 53 with "Yes"; the other 15 with expected answer "no" open differently, all in batches before batch 7. In batch 8, all 9 expected "no" answers begin with "No" and all 7 expected "yes" answers begin with "Yes".
- Both checks use `data/verdict_labels_reviewed_2026-12-03_batch8.jsonl`, the checker's current default, so every label checked is human-reviewed.

## Decision (2026-12-03)

Yassin Lahssini wrote, word for word: **"I approve all 20 Batch 8 verdict labels in draft `acef83532ab6` as written. Please record this label decision once, build the new reviewed label set, and make it the checker’s default. Update the preview to show the approval, rerun the check on all 150 current examples using the new default, and report the actual failures and warnings."**

Recorded once, as entry 6 of `data/verdict_labels_reviews.jsonl`, for draft sha256 `acef83532ab614c8a59bae77bf57906baae64e9ff72777ff76eda6f583e1ee57`. New reviewed set: `data/verdict_labels_reviewed_2026-12-03_batch8.jsonl` (164 rows = the 144 earlier rows unchanged + these 20; sha256 `c0ec1a0a2a7a3cc716c5601f07ac4eca229f9c2742d4d4dbd6513b023e3baf32`), now the default of `scripts/dataset_lint.py`.

**Check rerun with the new default (2026-12-03, actual results):**

| Check | Result |
|---|---|
| Batch 8 (20 examples) | 0 FAIL, 0 WARN; expected answers no 9, yes 7, can't tell 4 |
| All 150 current examples, every label human-reviewed | 0 FAIL, 0 WARN; expected answers no 63, yes 53, n/a 34 |
| Entry 6 | draft and result fingerprints both match their files; the only entry for this draft |
