# Batch 6 handover (2026-12-02, revision 3, then approved)

**Update (2026-12-02): Yassin Lahssini approved all 20 rows below, and they are saved** (20 newly saved, 0 already present, 0 discrepancies). See `data/candidates/batch6_approval_2026-12-02.md`. The "Status" column below was written before his decisions; batch 6 dataset labels remain pending.

**Reviewer: Yassin Lahssini**

Current state: batch 5 examples were approved; batch 5 labels and batch 6 decisions remain pending. Every batch 6 answer is an AI draft by Claude.
Every test in the answers is **proposed and was not run**. Earlier review history for each row stays in its review sheet.

Files:
- **original:** `batch6_vibeguard_findings.jsonl`; sheet `batch6_vibeguard_findings_review.md`
- **revision 1:** `batch6_vibeguard_findings_fixes.jsonl`; sheet `batch6_vibeguard_findings_fixes_review.md`
- **revision 2:** `batch6_vibeguard_findings_fixes_r2.jsonl`; sheet `batch6_vibeguard_findings_fixes_r2_review.md`
- **revision 3:** `batch6_vibeguard_findings_fixes_r3.jsonl`; sheet `batch6_vibeguard_findings_fixes_r3_review.md`
- **one form for all 20:** `batch6_review_form_2026-12-02.md`

| # | Example ID | Version to review | Suggested label | What this version does | Status |
|---|---|---|---|---|---|
| 1 | cyber-rlsoff-001 | **revision 3** | insecure · yes = problem · yes | Opening states the remaining assumption (Data API exposes `public`); test matches the repaired grants | Revision requested by Yassin Lahssini |
| 2 | cyber-rlspublicread-001 | original | secure · yes = safe · yes | Carried forward unchanged | Awaiting Yassin Lahssini's decision |
| 3 | cyber-rlsnoto-001 | original | insecure · yes = safe · no | Carried forward unchanged | Awaiting Yassin Lahssini's decision |
| 4 | cyber-autoexpose-001 | **revision 2** | partial · yes = safe · no | Says exactly what was verified; other older tables need a per-table schema and grant check | Revision requested by Yassin Lahssini |
| 5 | cyber-viewinvoker-001 | revision 1 | secure · yes = problem · no | Owner-privilege default versus `security_invoker` (PostgreSQL 15) | Awaiting Yassin Lahssini's decision |
| 6 | cyber-rlstests-001 | revision 1 | not enough info · yes = safe · — | Asks "Do these policies actually isolate each user's data?" | Awaiting Yassin Lahssini's decision |
| 7 | cyber-colprivilege-001 | revision 1 | insecure · yes = problem · yes | PostgreSQL reuses `using`; fix narrows update rights or moves roles | Awaiting Yassin Lahssini's decision |
| 8 | cyber-frontendkey-001 | revision 1 | secure · yes = problem · no | Every exposed table with private data was reviewed | Awaiting Yassin Lahssini's decision |
| 9 | cyber-tenantbypass-001 | revision 1 | insecure · yes = safe · no | API uses the header's tenant ID without a membership check | Awaiting Yassin Lahssini's decision |
| 10 | cyber-pubkeyfound-001 | revision 1 | not enough info · yes = problem · — | Asks "Given only this scan result, …?" | Awaiting Yassin Lahssini's decision |
| 11 | cyber-secretkeyclient-001 | revision 1 | insecure · yes = problem · yes | Build test uses a unique harmless stand-in value | Awaiting Yassin Lahssini's decision |
| 12 | cyber-rotatelegacy-001 | **revision 3** | secure · yes = safe · yes | "reduced the risk of an outage" (no uptime result in the scenario) | Revision requested by Yassin Lahssini |
| 13 | cyber-rotatepartial-001 | original | partial · yes = problem · yes | Carried forward unchanged | Awaiting Yassin Lahssini's decision |
| 14 | cyber-secretcommit-001 | **revision 2** | insecure · yes = safe · no | Active misuse: revoke now, fix the leak path, then deploy; same harmless server-side request with each key | Revision requested by Yassin Lahssini |
| 15 | cyber-getsession-001 | **revision 2** | insecure · yes = safe · no | Both findings kept; RLS protects independently only under the verified caller's identity with a role subject to RLS | Revision requested by Yassin Lahssini |
| 16 | cyber-getclaims-001 | revision 1 | secure · yes = problem · no | Queries run as the verified caller, RLS enforced, no secret key | Awaiting Yassin Lahssini's decision |
| 17 | cyber-anonread-001 | revision 1 | insecure · yes = problem · yes | `select` grant stated; guest versus no-session visitor tested | Awaiting Yassin Lahssini's decision |
| 18 | cyber-anonrestrict-001 | **revision 3** | secure · yes = safe · yes | Stale-token explanation corrected; evidence quotes the "If your policies check the `is_anonymous` claim" condition; three insert tests | Revision requested by Yassin Lahssini |
| 19 | cyber-publicbucket-001 | original | insecure · yes = safe · no | Carried forward unchanged | Awaiting Yassin Lahssini's decision |
| 20 | cyber-pageshell-001 | **revision 2** | not enough info · yes = problem · — | HTTP 200 shows the shell loaded; exposure depends on the signed-out role's grants | Revision requested by Yassin Lahssini |

## Actual results (2026-12-02)
- `candidates.py check`, revision 3 (3 rows): **0 FAIL, 0 FLAG**. Revision 2 (5 rows): 0 FAIL, 0 FLAG.
- `candidates.py check`, combined 20 (4 original, 9 revision 1, 4 revision 2, 3 revision 3; temporary output): **0 FAIL, 7 FLAG**, all "same document … (same split group)".
  Split groups: RLS guide (rlsoff, rlsnoto, viewinvoker); Securing your API (rlspublicread, autoexpose); API keys (pubkeyfound, secretkeyclient);
  rotation guide (rotatelegacy, rotatepartial); server-side guide (getsession, getclaims); anonymous access (anonread, anonrestrict).
- Quote matches, combined 20: 80 word for word, 12 only after formatting normalization (backticks, links or quote marks), 0 missing. Revision 3: 16 word for word, 3 normalized.
- Each id appears exactly once; the form's questions, answers and labels match the selected files exactly. **No label changed.**
- Project tests: 199 passed (project Python); 197 passed, 2 skipped (system Python), last run after revision 2; revision 3 changed data files only.
