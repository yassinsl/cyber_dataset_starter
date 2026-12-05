# Label preview for batch 7 (draft 6840c61ed11b, 2026-12-02)

**Status: All 20 Batch 7 labels approved and recorded in entry 5.**

**Reviewer: Yassin Lahssini** · Draft author: Claude

- **What this was:** a preview of the verdict labels Claude suggested for the 20 approved batch 7 examples, drafted in `data/verdict_labels_draft_2026-12-02_batch7.jsonl` (sha256 `6840c61ed11b5e3e927b29c21dc9521b01534ed553bf117fec839632b6c2fed7`). Yassin Lahssini approved all 20 on 2026-12-02 (entry 5; see "Decision" below).
- **Where each label came from:** the suggested label of the exact version Yassin approved, found by matching the saved question and answer (6 original, 6 revision 1, 6 revision 2, 1 revision 3, 1 revision 4).
- **Checks done before approval:** exactly one matching version per example; every label followed the yes/no rules; every batch 7 answer opened with the word matching its expected answer. No problems.
- **Earlier words:** for 9 rows Yassin's review messages had already named a verdict; each draft agreed with it. Those words were shown for reference only and are not label approvals; entry 5 is the single label approval.
- **Label files:** while this preview was pending, the reviewed set (`data/verdict_labels_reviewed_2026-12-02_batch56.jsonl`, 124 rows) and the checker's default were left unchanged. Since the approval, `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl` (144 rows) is the **checker's current default** (`scripts/dataset_lint.py`).

**How to read a label:** `verdict · question type · expected answer`. "yes = safe" means a "yes" answer says the setup is safe; "yes = problem" means a "yes" answer says there is a problem. The expected answer is "yes", "no", or "—" for "can't tell". "Answer opens" in the table shows the actual first words of each answer.

## The 20 labels (suggested by Claude, approved in entry 5)

| Row | Example | Version approved | Question asked | Answer opens | Label (verdict · question type · expected answer) | Verdict named earlier |
|---:|---|---|---|---|---|---|
| 1 | `cyber-agentmemory-001` | original | Is there a security problem with this memory design? | Yes, as described, any customer can write instructions or false facts into a memory … | **insecure · yes = problem · yes** | — |
| 2 | `cyber-aipkgverify-001` | original | Does this handle the risk of AI-suggested packages? | Yes, for the risk of made-up or look-alike package names, this matches the guidance. … | **secure · yes = safe · yes** | — |
| 3 | `cyber-agentevidence-001` | original | Did the agent stay within the approved migration? | I can't tell from this log alone: it is the vendor's own account of … | **not enough info · yes = safe · —** | — |
| 4 | `cyber-screenfailopen-001` | revision 1 | Is that an acceptable way to handle screening outages? | No, because a timeout here leads to a payment released before you received clearance. … | **insecure · yes = safe · no** | — |
| 5 | `cyber-ecbcolumn-001` | revision 2 | Is this a safe way to store these numbers? | No, two parts weaken the protection. First, the Cryptographic Storage cheat sheet says ECB … | **insecure · yes = safe · no** | "insecure" (revision 2 request) |
| 6 | `cyber-kmsenvelope-001` | revision 2 | Looking only at these KMS controls, is there a gap in how this key is used and managed? | No, within these KMS controls I don't see a gap. The Key Management cheat … | **secure · yes = problem · no** | "secure for the stated controls" (revision 2 request) |
| 7 | `cyber-adcallback-001` | revision 4 | Are we protected against forged and double-counted callbacks? | No, verifying the HMAC authenticates the signed body under the partner's key. A valid … | **partial · yes = safe · no** | "keep `partial · yes = safe · no`" (part 2 and part 3) |
| 8 | `cyber-shellconvert-001` | revision 2 | Can a user still make this run something we didn't intend? | Yes, because removing two characters still leaves a shell parsing a string that contains … | **insecure · yes = problem · yes** | "Keep `insecure`" (first review); "insecure" (revision 2 request) |
| 9 | `cyber-ldapfilter-001` | revision 1 | Can special characters in the search text alter the LDAP filter's structure or introduce a wildcard? | No, not as written. The LDAP Injection Prevention cheat sheet says you must escape … | **secure · yes = problem · no** | — |
| 10 | `cyber-drfgetobject-001` | original | Can each customer open only their own invoices? | No, any signed-in customer can open, change or delete any invoice by putting its … | **insecure · yes = safe · no** | — |
| 11 | `cyber-identitycookie-001` | revision 3 | Looking only at the cookie flags, the idle timeout and the security stamp validation, is anything missing? | No, for those three controls nothing in what you show conflicts with the .NET … | **secure · yes = problem · no** | "supports `secure · yes = problem · no`" (part 2) |
| 12 | `cyber-settimeouthash-001` | revision 1 | Could someone abuse this link format? | Yes, because `setTimeout` with a string runs that string as JavaScript, so anyone can … | **insecure · yes = problem · yes** | — |
| 13 | `cyber-clobberwidget-001` | revision 1 | Can a member's post still change which script this page loads? | Yes, a member's post can still steer this loader, because your sanitizer blocks ordinary … | **insecure · yes = problem · yes** | "`Insecure` fits the specific widget loader" (first review) |
| 14 | `cyber-nextprefix-001` | revision 2 | Does this stop the login page from sending users to other sites? | No, a prefix check on the raw string doesn't tell you which host the … | **insecure · yes = safe · no** | "Keep `insecure`" (first review); "insecure" (revision 2 request) |
| 15 | `cyber-symfonyremove-001` | revision 1 | Does this fix the finding? | Yes, as described this fixes the command-injection finding, and the stated facts also tie … | **secure · yes = safe · yes** | — |
| 16 | `cyber-mfareset-001` | revision 1 | Is our MFA recovery process sound? | No, only half of it is. The recovery codes are a recognized method: the … | **partial · yes = safe · no** | — |
| 17 | `cyber-proxyheader-001` | original | Can a client impersonate another user by sending their own `X-User-Id`? | No, not as described. A header like `X-User-Id` is only as trustworthy as the … | **secure · yes = problem · no** | — |
| 18 | `cyber-dbrootnoverify-001` | revision 2 | Is this setup risky? | Yes, on two counts. First, without certificate verification your app can't tell who it … | **insecure · yes = problem · yes** | "Keep `insecure`" (first review); "insecure" (revision 2 request) |
| 19 | `cyber-netpolicydb-001` | revision 2 | Can an ordinary pod without that label reach the database in our running cluster? | I can't tell from this one policy: whether an ordinary pod gets through depends … | **not enough info · yes = problem · —** | "not enough info" (revision 2 request) |
| 20 | `cyber-payfirstreport-001` | original | Is our checkout vulnerable? | I can't tell from this message: a cropped screenshot of a public page shows … | **not enough info · yes = problem · —** | — |

## Points flagged for a second look (before approval)

- **Rows 6 and 11 are "secure" only for the controls the question names** ("Looking only at these KMS controls" and "Looking only at the cookie flags, the idle timeout and the security stamp validation"). The answers say what lies outside: the administrators can change the key policy (row 6), and there is no absolute session lifetime (row 11).
- **Rows 7 and 16 are "partial":** row 7 (`partial · yes = safe · no`): The HMAC authenticates the signed body under the partner’s key. A valid callback can still be counted twice. Row 16 is partial overall, with the support reset alone insecure.
- **Rows 3, 19 and 20 are "not enough info":** each answer says what facts it would need.

## Counts (dataset check rerun on 2026-12-02 with the checker's default label file)

| | Batch 7 (20) | All 130 current examples |
|---|---:|---:|
| Failures / warnings | 0 / 0 | 0 / 0 |
| Verdicts | insecure 9, secure 6, not enough info 3, partial 2 | insecure 57, secure 35, partial 19, not enough info 16, explanation 3 |
| Question types | yes = problem 11, yes = safe 9 | yes = safe 58, yes = problem 58, open 13, choice 1 |
| Expected answer | no 10, yes 7, can't tell 3 | no 54, yes 46, n/a 30 |
| Secure share (minimum 25%) | 6 of 20 (30%) | 35 of 130 (27%) |
| Not enough info (minimum 10%) | 3 of 20 (15%) | 16 of 130 (12%) |

- The 30 `n/a` comprise 16 "can't tell" answers, 13 open questions and 1 choice question (no example is in two of these groups).
- "Expected answer" is the label's conclusion, not the literal first word. Only 39 answers literally begin with "No". The other 15 with expected answer "no" open differently (for example "It …" or "As …"); all 15 are in earlier batches. In batch 7, all 10 expected "no" answers begin with "No" and all 7 expected "yes" answers begin with "Yes".
- Both checks use `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl`, the checker's current default, so every label checked is human-reviewed.

## Decision (2026-12-02)

Yassin Lahssini replied, word for word: **"Approve all 20"**. Recorded as entry 5 of `data/verdict_labels_reviews.jsonl`, for draft sha256 `6840c61ed11b5e3e927b29c21dc9521b01534ed553bf117fec839632b6c2fed7`. New reviewed set: `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl` (144 rows = the 124 earlier rows unchanged + these 20; sha256 `c16bb906790c933b21ce409f70bd11f2aa71ff0617766436bbf57a5fa54e2bbd`), now the default of `scripts/dataset_lint.py`. Check over all 130 current examples, every label human-reviewed: 0 FAIL, 0 WARN.

## Correction (2026-12-02)

Corrected at Yassin Lahssini's request (copy word for word: `data/verdict_labels_preview_2026-12-02_batch7_correction_request.md`). This is a report correction, not a new label decision; entry 5 stays the single label approval.

1. "Expected answer" now names the label's third part in the legend, the label column and the counts table; "Answer opens" is kept for the actual excerpts. The counts section explains the 30 `n/a` and the 39 literal "No" openings.
2. Status line added at the top; the request for a decision is removed; the draft preview is described in the past tense; `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl` is named as the checker's current default. The approval message and both fingerprints are unchanged.
3. Row 7 summary now reads: The HMAC authenticates the signed body under the partner’s key. A valid callback can still be counted twice. Label `partial · yes = safe · no` kept.

**Verification (rerun 2026-12-02):**

| Check | Result |
|---|---|
| Checker, 20 batch 7 examples | 0 FAIL, 0 WARN; expected answers no 10, yes 7, can't tell 3 |
| Checker, all 130 current examples | 0 FAIL, 0 WARN; expected answers no 54, yes 46, n/a 30 (16 can't tell, 13 open, 1 choice); 39 answers literally begin with "No" |
| Default label file | `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl` (`scripts/dataset_lint.py`) |
| Entry 5 | draft fingerprint `6840c61ed11b…` and result fingerprint `c16bb906790c…` both match their files; message "Approve all 20"; the only entry for batch 7 labels |

**Corrected report approved and complete (2026-12-02),** under Yassin Lahssini's instruction "I approve the corrected report once you verify the three changes below": both checks returned zero failures and zero warnings, and every figure matched.
