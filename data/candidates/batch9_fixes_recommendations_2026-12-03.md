# Batch 9 revision 1: review recommendations (2026-12-03)

**AI recommendations by Claude, not decisions.** Reviewer: Yassin Lahssini. All 14 boxes in `batch9_linux_network_ai_fixes_review.md` and `batch9_review_form_2026-12-03_fixes.md` are still empty; nothing here is recorded as a decision. Claude drafted these revisions, so this is not an independent review.

Scores are accuracy / evidence / clarity. Row numbers are the original batch 9 row numbers.

## Recommendations

| Row | Example ID | Recommended | Note and source |
|---:|---|---|---|
| 1 | `cyber-auditmaint-001` | approve 5/5/5 | All four requested changes made. auditd(8) confirms `/etc/audit/auditd.conf` is the daemon configuration and that auditd writes a shutdown event on stop, so "check what auditd logged around the stop" is supported. [auditd(8)](https://man7.org/linux/man-pages/man8/auditd.8.html) |
| 3 | `cyber-bashhistory-001` | approve 5/5/5 | `cat` with a Python parent, investigation of an unexplained job, preservation before cleanup, restricted evidence and scoped rotation are all in place. No product-behavior claim beyond the pinned record. [MITRE DET0385](https://attack.mitre.org/detectionstrategies/DET0385/) |
| 4 | `cyber-sshpost-001` | fix | Change the bullet "Find which credential authenticated the session (sshd records the key or method), …". The OpenSSH man pages say each connection's authentication is logged, but not that the entry names the key or method. Replacement: "- Find which credential authenticated the session from sshd's log entry for it (sshd logs each connection's authentication; how much detail depends on your logging settings), disable that credential, find out how it was obtained, and check every host that trusts it." [sshd(8)](https://man.openbsd.org/sshd.8) · [sshd_config(5), LogLevel](https://man.openbsd.org/sshd_config.5) |
| 5 | `cyber-setuidchmod-001` | fix | Change "unless something such as a `nosuid` mount or a security module prevents it". execve(2) lists the exact conditions, and a security module is not one of them. Replacement: "With that bit set, running a root-owned binary changes the process's effective user ID to root, unless the file system is mounted `nosuid`, the caller has `no_new_privs` set, or the process is being traced; here the log shows it did: …" [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html) |
| 6 | `cyber-pthhook-001` | approve 5/5/5 | The Python 3.15 docs confirm that `import` lines in `.pth` files still run at startup unless `-S` is used, are deprecated in 3.15, and are ignored when a matching `.start` file exists. The startup claim is scoped as requested. [Python 3.15 `site`](https://docs.python.org/3.15/library/site.html) |
| 7 | `cyber-arpgateway-001` | approve 5/5/5 | Scoped to affected IPv4 traffic. Says the mapping alone doesn't show forwarding, capture or changes. Synthetic or recorded test. RFC 826 not opened; the changed claims follow from the observed mapping. [MITRE DET0387](https://attack.mitre.org/detectionstrategies/DET0387/) |
| 8 | `cyber-dhcprogue-001` | approve 5/5/5 | Separates the assigned DNS server from lookups actually sent there; control offer in the test. RFC 2132 not opened. [MITRE DET0468](https://attack.mitre.org/detectionstrategies/DET0468/) |
| 9 | `cyber-sniffing-001` | approve 5/5/5 | Capture is restricted and preserved; the automatic delete is removed; an unidentified operator leads to proportionate containment. [MITRE DET0314](https://attack.mitre.org/detectionstrategies/DET0314/) |
| 11 | `cyber-secretspike-001` | approve 5/5/5 | AWS confirms `GetSecretValue` reads one secret per call (`BatchGetSecretValue` is separate). It also confirms that revoking a role's sessions denies all current sessions of that role, legitimate ones included, while new sessions work. Both claims match. [GetSecretValue](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html) · [Revoke role sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html) |
| 12 | `cyber-stoplogging-001` | fix | The trail/Event history split is right, but "data events, and anything else only the trail would have captured, are missing" assumes the trail logged data events, and trails don't by default. The question "Is our CloudTrail record of last night complete?" is also ambiguous, since Event history is part of CloudTrail. Replace the question's last sentence with "Does our trail hold a complete record of last night?" Replace the sentence with: "Event history, which is separate from trails, still holds the last 90 days of management events in each region, so check it in every region you use. What the stop cost you is the trail's own copy in your storage and anything only the trail records, such as data events if you had turned them on; trails don't log data events by default." [StopLogging](https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_StopLogging.html) · [Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) · [Data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html) |
| 13 | `cyber-newkeys-001` | fix | The Google bullet misses two ways to add keys. Service-account keys can also be uploaded (`UploadServiceAccountKey`, Admin Activity). OS Login keys can also be added with `ImportSshPublicKey`, which the OS Login audit page doesn't cover. Replace the bullet with: "- In Google Cloud, alert on the Admin Activity audit methods `google.iam.admin.v1.CreateServiceAccountKey` and `google.iam.admin.v1.UploadServiceAccountKey`; Admin Activity logs are always written. OS Login keys can be added with `CreateSshPublicKey`, which Google lists as producing no audit log, or `ImportSshPublicKey`, which its audit page doesn't cover; treat OS Login key additions as uncovered until you validate another source." In the test, change "create a Google Cloud service-account key" to "create and upload a Google Cloud service-account key". [IAM audit logging](https://docs.cloud.google.com/iam/docs/audit-logging) · [Cloud Audit Logs](https://docs.cloud.google.com/logging/docs/audit) · [OS Login REST](https://docs.cloud.google.com/compute/docs/oslogin/rest) · [OS Login audit logs](https://docs.cloud.google.com/compute/docs/oslogin/view-audit-logs) |
| 15 | `cyber-aiexfil-001` | approve 5/5/5 | The curl manual says `-X` only changes the method word, so the answer correctly treats the record as an attempted POST, not a confirmed disclosure. Prevention and detection tests are separated. [curl `-X`](https://curl.se/docs/manpage.html#-X) |
| 17 | `cyber-ciagent-001` | approve 5/5/5 | Internal PR review moves out of the release job; the test uses a dummy canary or a permissions check and confirms the release separately. No product-behavior claim. [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) |
| 19 | `cyber-rootca-001` | approve 5/4/5 | Trust is limited to clients using that store and chain; installing the root isn't proof of interception; independent fingerprint check and rollback through configuration management. Evidence scored 4 because the trust-anchor claim rests on RFC 5280, which Claude did not open. [MITRE DET0056](https://attack.mitre.org/detectionstrategies/DET0056/) · [RFC 5280 §6.1.1](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1) |

**Ready to approve: 10** (rows 1, 3, 6, 7, 8, 9, 11, 15, 17, 19). **Needs another revision: 4** (rows 4, 5, 12, 13). All 14 remain pending your decision.

## Checks Claude ran (actual)

- Each revision compared with your fix request for that row.
- Quotes rechecked against the pinned records: 57 of 57 found (56 word for word, 1 after normalization).
- Labels, leakage keys and IDs unchanged. All 14 review boxes empty.
- Official pages opened on 2026-12-03:
  - auditd(8), execve(2), sshd(8) and sshd_config(5) (the sshd_config tail was summarized, not read word for word), the curl manual;
  - Python 3.15 `site`;
  - AWS: StopLogging, Event history, data events (truncated; the default for management events came from a summary), revoke sessions, GetSecretValue, Secrets Manager CloudTrail monitoring;
  - Google: IAM audit logging (the method sections were read word for word), Cloud Audit Logs, OS Login REST, OS Login audit logs.
- The gcloud `os-login ssh-keys add` page doesn't say which API method it calls, so neither the answer nor the recommendation claims one.

## Not run

Every scenario test in the answers is still a proposal. RFC 826, RFC 2132, RFC 5280 and NIST SP 800-86 were not opened.

The batch 9 verdict-label review is separate and still pending.
