# Batch 6 approval record (2026-12-02)

- **Reviewer:** Yassin Lahssini (human review). He approved all 20 batch 6 examples with the scores and notes below, sent as a table in chat.
- **Draft author:** Claude (AI drafts and revisions). Recorded by Claude, copying his decisions word for word; Claude made no decision.
- **Saved with the normal workflow:** decisions written into the empty review boxes of the sheet holding each selected version, then `python scripts/candidates.py apply --candidates <file> --reviewer "Yassin Lahssini"` once per sheet.
- **Before saving:** none of the 20 ids was in `briefs.jsonl`, `reviews.jsonl` or `rejected.jsonl` (104 rows each in briefs and reviews).
- **Result:** 20 newly saved, 0 already present, 0 discrepancies. `briefs.jsonl` and `reviews.jsonl` now have 124 rows each (sha256 `87707c4393c0…`, `eb525d0f6eb6…`). A retry of all four saves added nothing.
- **Licenses:** 18 rows from pinned Supabase docs (Apache-2.0; attribution with page, commit and "Copyright 2024 Supabase", adaptation notice, full license text); 2 rows from pinned OWASP cheat sheets (CC-BY-SA-4.0).
- **Not decided here:** batch 6 dataset labels stay pending (as do batch 5 labels). Scenario tests in the answers stay proposed; none was run.

| Row | Example ID | Version saved | Candidate file | Decision | Acc / Evid / Clar | Note (his words) |
|---|---|---|---|---|---|---|
| 1 | cyber-rlsoff-001 | revision 3 | `batch6_vibeguard_findings_fixes_r3.jsonl` | approve | 5/5/5 | The opening names all three conditions for exposure. The test distinguishes a missing grant from a policy that returns zero rows. |
| 2 | cyber-rlspublicread-001 | original | `batch6_vibeguard_findings.jsonl` | approve | 5/5/5 | Both browser roles have read-only access, and the feed is explicitly intended for public reading. |
| 3 | cyber-rlsnoto-001 | original | `batch6_vibeguard_findings.jsonl` | approve | 5/5/5 | The omitted `TO` clause includes `anon`. Its existing `SELECT` grant and the always-true policy explain why signed-out visitors can read. |
| 4 | cyber-autoexpose-001 | revision 2 | `batch6_vibeguard_findings_fixes_r2.jsonl` | approve | 5/5/4 | The evidence establishes that `billing_runs` is readable. Each other older table gets its own schema and grant check. |
| 5 | cyber-viewinvoker-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | The PostgreSQL 15 example accounts for the caller’s permissions on both the view and the underlying table. |
| 6 | cyber-rlstests-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | The verdict stays open until tests show that each user can access their own records and cannot access another user’s records. |
| 7 | cyber-colprivilege-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | The row-ownership policy still permits edits to the owner’s `role` column. Both proposed fixes address who may change that column. |
| 8 | cyber-frontendkey-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | The conclusion rests on the stated review of all exposed private tables, their grants and their user-specific policies. |
| 9 | cyber-tenantbypass-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | The answer identifies both defects: the server trusts a client-selected tenant and queries with a role that bypasses RLS. |
| 10 | cyber-pubkeyfound-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | Finding a publishable key alone leaves private-data access unknown. The answer identifies the grants and policies needed to decide. |
| 11 | cyber-secretkeyclient-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | The client component exposes the secret. A harmless unique marker gives the proposed build test a meaningful result. |
| 12 | cyber-rotatelegacy-001 | revision 3 | `batch6_vibeguard_findings_fixes_r3.jsonl` | approve | 5/5/5 | Both legacy keys are accounted for. The revision describes reduced outage risk without claiming an observed uptime result. |
| 13 | cyber-rotatepartial-001 | original | `batch6_vibeguard_findings.jsonl` | approve | 5/5/5 | Moving the backend leaves the compromised legacy key usable until retirement. The answer also accounts for the mobile dependency. |
| 14 | cyber-secretcommit-001 | revision 2 | `batch6_vibeguard_findings_fixes_r2.jsonl` | approve | 5/5/5 | Active misuse calls for immediate revocation. The proposed server-side test uses the same harmless operation with each key. |
| 15 | cyber-getsession-001 | revision 2 | `batch6_vibeguard_findings_fixes_r2.jsonl` | approve | 5/5/5 | The answer checks both caller identity and admin membership, and explains which database role must be used for RLS to apply. |
| 16 | cyber-getclaims-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | The server verifies the caller and admin membership before loading data. The database also enforces policies under that caller’s identity. |
| 17 | cyber-anonread-001 | revision 1 | `batch6_vibeguard_findings_fixes.jsonl` | approve | 5/5/5 | An anonymously signed-in guest receives the `authenticated` role. The proposed test checks guests, signed-out visitors and two customers. |
| 18 | cyber-anonrestrict-001 | revision 3 | `batch6_vibeguard_findings_fixes_r3.jsonl` | approve | 5/5/5 | The corrected explanation ties the refresh delay to the token claim. The helper reads current account status, and the insert policies also enforce authorship. |
| 19 | cyber-publicbucket-001 | original | `batch6_vibeguard_findings.jsonl` | approve | 5/5/5 | A public invoice URL permits direct download despite folder policies. The proposed test checks both signed-out denial and continued owner access. |
| 20 | cyber-pageshell-001 | revision 2 | `batch6_vibeguard_findings_fixes_r2.jsonl` | approve | 5/5/5 | HTTP 200 establishes that the page shell loaded. The proposed check looks for private data returned or an unauthorized action that succeeds. |
