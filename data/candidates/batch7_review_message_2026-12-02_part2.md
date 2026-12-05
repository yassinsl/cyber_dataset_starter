# Batch 7 review message, part 2 (2026-12-02)

**Reviewer: Yassin Lahssini** · sent in chat: approval of 12 rows with scores and notes, and fix requests for rows 7 and 11 · reviews the 14 rows of `batch7_review_form_2026-12-02.md` (8 at revision 2: `batch7_owasp_gaps_fixes_r2.jsonl` sha256 `6eebe053ff180bcb685119b7d3fcf3a9ce1de51837ce116e4dc720c1498ae5a2`; 6 at revision 1: `batch7_owasp_gaps_fixes.jsonl` sha256 `04ce2dbd4327519fc7705f8ad76e5ddf34e641358c73ce56c5530b2fdea5d601`).

Recorded word for word in the form boxes and in the review sheet of each version: 12 `approve` with his scores and notes (each matched by row number, example ID and version), and rows 7 and 11 as `fix` with his paragraph as the note.

Copied word for word below.

---

Claude, I approve the 12 Batch 7 examples listed below with the scores and notes shown. I request fixes for rows 7 and 11. Please record these as my decisions under **Yassin Lahssini** and carry out both fixes.

Use the original Batch 7 row numbers in `data/candidates/batch7_review_form_2026-12-02.md`. Match each example by ID and version before saving. Rows 1, 2, 3, 10, 17 and 20 already have recorded approvals.

| Row | Example ID | Version | Accuracy | Evidence | Clarity | My review note |
|---:|---|---|---:|---:|---:|---|
| 4 | `cyber-screenfailopen-001` | R1 | 5 | 5 | 5 | A timeout leaves clearance unresolved. The payment is held even when an ordinary outage caused the timeout. |
| 5 | `cyber-ecbcolumn-001` | R2 | 5 | 5 | 5 | The answer requires nonce uniqueness per key and tests new backups separately from authorized recovery of legacy backups. |
| 6 | `cyber-kmsenvelope-001` | R2 | 5 | 5 | 5 | The answer distinguishes the administrators’ current decrypt permissions from their authority to change the key policy. |
| 8 | `cyber-shellconvert-001` | R2 | 5 | 5 | 5 | The filename explanation accounts for shell parsing. The mock test checks separate arguments, one generated input path and no shell invocation. |
| 9 | `cyber-ldapfilter-001` | R1 | 5 | 5 | 5 | The question asks whether input can alter the filter structure. The answer distinguishes literal search text from the application’s prefix wildcard. |
| 12 | `cyber-settimeouthash-001` | R1 | 5 | 5 | 5 | The fixed map preserves existing marketing links as literal aliases and ignores unknown values. |
| 13 | `cyber-clobberwidget-001` | R1 | 5 | 5 | 4 | The insecure verdict fits the widget loader, and the proposed regression assertion checks which script URL it selects. |
| 14 | `cyber-nextprefix-001` | R2 | 5 | 5 | 5 | The parser handles invalid input, requires HTTPS and the exact trusted origin, and redirects using the validated result. |
| 15 | `cyber-symfonyremove-001` | R1 | 5 | 5 | 5 | The ownership check, immutable server-generated filename and protected storage directory tie deletion to the authorized attachment. |
| 16 | `cyber-mfareset-001` | R1 | 5 | 5 | 5 | The answer identifies the weak support reset and specifies a recovery channel verified independently of the potentially compromised mailbox. |
| 18 | `cyber-dbrootnoverify-001` | R2 | 5 | 5 | 5 | The answer qualifies the impact of database privileges and separately tests an untrusted certificate and a trusted certificate for the wrong hostname. |
| 19 | `cyber-netpolicydb-001` | R2 | 5 | 5 | 5 | The diagnosis checks source egress, destination ingress and plugin enforcement. It records observed connectivity before evaluating the intended isolation. |

**Row 7 · `cyber-adcallback-001` · fix.** Start from R2 and keep `partial · yes = safe · no`. Restore the R1 requirement to retain the settlement record **for as long as the same conversion can still receive credit**. The signature-acceptance window, clock skew and agreed retry period are minimums. Preserve the stable partner/event ID, atomic reservation and separate progress tracking for payout and labeling. Add a proposed synthetic test where an already-paid conversion arrives with a fresh valid signature after the normal retry window but while it is still eligible for credit. The expected outcome is exactly one payout and one training label across both deliveries. [OWASP advertising callback guidance](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html)

**Row 11 · `cyber-identitycookie-001` · fix.** Start from R2. Make the **five-minute security-stamp validation interval explicit in the scenario’s configuration**, keeping the 30-minute ticket lifetime. Update the proposed test: at minute 0, sign in the account under test and a separate control account. Change the first account’s password. At minute 6, send an authenticated request using each original cookie. The changed account’s still-unexpired ticket should be rejected; the control account’s same-age ticket should be accepted. This distinguishes stamp revocation from ordinary expiry and supports `secure · yes = problem · no` for the three controls named in the question. [Microsoft validation interval](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.identity.securitystampvalidatoroptions.validationinterval) · [ASP.NET Core stamp validator](https://github.com/dotnet/aspnetcore/blob/v10.0.0/src/Identity/Core/src/SecurityStampValidator.cs)

Save the 12 approvals exactly once. Create **revision 3 for rows 7 and 11 only**, check their source passages, and run the candidate checker. Keep both revisions pending my review and identify their scenario tests as proposed unless actually run. These decisions cover example approvals; verdict-label review stays separate.

Finally, verify the saved versions, scores, notes and counts. I expect **18 of 20 Batch 7 examples approved, 2 pending, and 128 current approved examples overall**. Send me the actual results and one review form containing just rows 7 and 11.
