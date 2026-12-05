# Batch 8 review message, part 2 (2026-12-03)

**Reviewer: Yassin Lahssini** · sent in chat · approves rows 2, 7, 10, 11, 16 at revision 2 (`batch8_web_logs_crypto_fixes_r2.jsonl`, sha256 `b72a2bf48768efff3a7b325f2d92732a2ba1c6e3d1aa8873173cf20837d7a670`).

Recorded word for word in `batch8_web_logs_crypto_fixes_r2_review.md` and `batch8_review_form_2026-12-03_pending12.md`, each row matched by row number, ID and version. The seven revision 1 approvals in the form are unchanged.

Copied word for word below.

---

I approve the following five Batch 8 examples at revision 2. Use the original Batch 8 row numbers. Scores are accuracy, evidence, and clarity, in that order.

| Row | Example | Decision | Scores | Review note |
|---|---|---|---|---|
| 2 | `cyber-tenantpool-001` | approve | 5/5/5 | The proposed test seeds the old tenant value, performs the rollout reset, and borrows through the normal pool path before checking that no tenant data is returned. [PostgreSQL SET](https://www.postgresql.org/docs/current/sql-set.html) |
| 7 | `cyber-vendoriframe-001` | approve | 5/5/5 | The answer correctly predicts that the exact-domain check rejects even a correctly shaped message from the opaque origin. The cookie and checkout-page isolation verdict fits the question. [HTML origin serialization](https://html.spec.whatwg.org/multipage/browsers.html#ascii-serialisation-of-an-origin) |
| 10 | `cyber-exploitchain-001` | approve | 5/5/4 | The answer treats the access log as evidence of suspicious requests, checks telemetry coverage and application or database effects, and keeps compromise unconfirmed when evidence is incomplete. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/) |
| 11 | `cyber-dnstunnel-001` | approve | 5/5/5 | Resolver block logs and the absence of forwarding verify the domain block even if the client keeps querying. The later return to baseline is a separate recovery check. [DNS Firewall rule actions](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-actions.html) |
| 16 | `cyber-dekleak-001` | approve | 5/5/5 | The answer scopes the old-key test to migrated copies and retains controlled recovery access for immutable backups until expiry or verified replacement. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html#escrow-and-backup) |

Save these five approvals through the normal review workflow. Correct the form title, summary table, and individual status lines so they reflect the saved decisions. Preserve the seven revision 1 approvals already recorded.

After saving, verify that each Batch 8 ID has exactly one current approved example, its answer matches the approved version, and the totals are **20 of 20 Batch 8 examples approved and 150 current examples overall**. Report the actual totals. The separate Batch 8 verdict-label review remains pending.
