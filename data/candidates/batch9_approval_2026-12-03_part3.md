# Batch 9 approval record, part 3 (2026-12-03)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved nine batch 9 examples as written: rows 1, 3, 7, 8, 9, 17, 19 at revision 1 and rows 4, 12 at revision 2 (copy `batch9_review_message_2026-12-03_part4.md`). Each row was matched by row number, example ID and the revision he named before anything was written. His words were filled into the pending-14 form and into the review sheet of that revision only.

| Row | Example ID | Version | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|---|
| 1 | `cyber-auditmaint-001` | revision 1 | 5 / 5 / 5 | The maintenance exception requires a matching host, change, account, and timely restart. The answer checks independent records and identifies the correct audit daemon configuration file. [Linux auditd manual](https://man7.org/linux/man-pages/man8/auditd.8.html) |
| 3 | `cyber-bashhistory-001` | revision 1 | 5 / 5 / 5 | The answer identifies `cat` as the reader and Python as its parent. It preserves the job and restricts access to potentially sensitive evidence while the team investigates authorization. [MITRE DET0385](https://attack.mitre.org/detectionstrategies/DET0385/) |
| 4 | `cyber-sshpost-001` | revision 2 | 5 / 5 / 4 | The answer calls for linking the commands to the SSH session and leaves download success unconfirmed. Bastion enforcement and post-login alerting have separate proposed tests. [OpenSSH authentication](https://man.openbsd.org/sshd#AUTHENTICATION) |
| 7 | `cyber-arpgateway-001` | revision 1 | 5 / 5 / 5 | The false gateway mapping identifies the destination MAC for affected laptops’ gateway-routed IPv4 frames. Whether the desktop captured, altered, or forwarded them remains open. [RFC 826](https://www.rfc-editor.org/rfc/rfc826) |
| 8 | `cyber-dhcprogue-001` | revision 1 | 5 / 5 / 5 | The unauthorized lease warrants action. The answer checks the effective resolver and actual DNS traffic before attributing any lookup to the assigned server. [RFC 2132, DNS server option](https://www.rfc-editor.org/rfc/rfc2132.html#section-3.8) |
| 9 | `cyber-sniffing-001` | revision 1 | 5 / 5 / 5 | The logs support capture activity while authorization remains uncertain. The answer protects the capture and checks retention before cleanup. [MITRE DET0314](https://attack.mitre.org/detectionstrategies/DET0314/) |
| 12 | `cyber-stoplogging-001` | revision 2 | 5 / 5 / 5 | The question asks about the stopped trail. The answer identifies its delivery gap and correctly directs the responder to the separate 90-day regional management-event history. [AWS CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) |
| 17 | `cyber-ciagent-001` | revision 1 | 5 / 5 / 5 | The reviewer moves into its own job with limited permissions. A dummy canary or permissions check tests separation without exposing a production credential. [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) |
| 19 | `cyber-rootca-001` | revision 1 | 5 / 5 / 5 | The answer scopes exposure to clients that accept the CA and traffic passing through the proxy. Independent fingerprint verification and deployment records support the rollback decision. [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1) |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch9_linux_network_ai_fixes_r2.jsonl --reviewer "Yassin Lahssini"`: 2 added (rows 4, 12); rows 5 and 13 skipped (already saved at revision 3).
- `python scripts/candidates.py apply --candidates data/candidates/batch9_linux_network_ai_fixes.jsonl --reviewer "Yassin Lahssini"`: 7 added (rows 1, 3, 7, 8, 9, 17, 19); the 7 rows already saved at a later revision skipped.
- Run a second time: 0 added for both files.

## Verified after saving (actual results)

- Each of the 9 has exactly one brief and one review. The saved question and answer equal the revision he named exactly and match no other version. Reviewer, scores and note equal his table.
- Counts: 184 approved records (14 superseded versions), **170 current examples**. **Batch 9: 20 of 20 approved.**
- Dataset check over the 170 current examples (`dataset_lint`, label default `verdict_labels_reviewed_2026-12-03_batch8.jsonl`, batch 9 with its draft labels): 0 FAIL, 0 WARN. Every batch 9 answer opens with the word its draft label expects.
- 199 project tests pass.

## Still pending

- The batch 9 verdict-label review (20 draft labels), which is a separate decision.
- Every scenario test in the answers is a proposal; none was run.
