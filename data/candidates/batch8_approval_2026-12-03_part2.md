# Batch 8 approval record, part 3 (2026-12-03)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved five batch 8 examples at revision 2 ("I approve the following five Batch 8 examples at revision 2"); copy word for word in `batch8_review_message_2026-12-03_part2.md`. Each row was matched by row number, example ID and version before anything was written.

| Row | Example ID | Version | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|---|
| 2 | `cyber-tenantpool-001` | revision 2 | 5 / 5 / 5 | The proposed test seeds the old tenant value, performs the rollout reset, and borrows through the normal pool path before checking that no tenant data is returned. [PostgreSQL SET](https://www.postgresql.org/docs/current/sql-set.html) |
| 7 | `cyber-vendoriframe-001` | revision 2 | 5 / 5 / 5 | The answer correctly predicts that the exact-domain check rejects even a correctly shaped message from the opaque origin. The cookie and checkout-page isolation verdict fits the question. [HTML origin serialization](https://html.spec.whatwg.org/multipage/browsers.html#ascii-serialisation-of-an-origin) |
| 10 | `cyber-exploitchain-001` | revision 2 | 5 / 5 / 4 | The answer treats the access log as evidence of suspicious requests, checks telemetry coverage and application or database effects, and keeps compromise unconfirmed when evidence is incomplete. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/) |
| 11 | `cyber-dnstunnel-001` | revision 2 | 5 / 5 / 5 | Resolver block logs and the absence of forwarding verify the domain block even if the client keeps querying. The later return to baseline is a separate recovery check. [DNS Firewall rule actions](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-actions.html) |
| 16 | `cyber-dekleak-001` | revision 2 | 5 / 5 / 5 | The answer scopes the old-key test to migrated copies and retains controlled recovery access for immutable backups until expiry or verified replacement. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html#escrow-and-backup) |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch8_web_logs_crypto_fixes_r2.jsonl --reviewer "Yassin Lahssini"`: 5 added; nothing pending.
- Run a second time: 0 added, all 5 reported as already applied.

## Verified after saving (all 20 batch 8 rows)

- Every batch 8 ID has exactly one brief and one review, is a current approved example, and its saved answer equals the version he approved: 8 original, 7 revision 1, 5 revision 2. Scores and notes match his decisions.
- **Batch 8: 20 of 20 approved. 150 current examples** (164 approved records). No duplicate IDs.
- The seven revision 1 approvals are unchanged. Example approvals only; the batch 8 verdict-label review is separate and pending.
