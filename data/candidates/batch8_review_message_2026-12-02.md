# Batch 8 review message (2026-12-02)

**Reviewer: Yassin Lahssini** · sent in chat · reviews `data/candidates/batch8_web_logs_crypto.jsonl` (sha256 `156827b598e18d5a4ab3c61030a5741ddf994261d5f92143be8d171c53d10202`).

Recorded word for word in the sheet boxes: rows 1, 3, 6, 9, 12, 14, 18, 20 as `approve` with his scores and notes; rows 2, 4, 5, 7, 8, 10, 11, 13, 15, 16, 17, 19 as `fix` with his required change as the note. Each row matched by row number and example ID. The batch summary in the sheet header was corrected to his wording.

Copied word for word below.

---

Please apply the following decisions to the original `batch8_web_logs_crypto.jsonl`. The scores are accuracy, evidence, and clarity, in that order.

**Approve these eight rows as written.**

| Row | Example | Scores | Review note |
|---|---|---|---|
| 1 | sessionlogout | 5/5/5 | Clearing the browser cookie leaves the Redis session usable. The proposed check verifies server-side invalidation. |
| 3 | headersnginx | 5/5/5 | In the stated server block, hiding the upstream frame header prevents a duplicate, and `always` covers error responses. |
| 6 | uuidids | 5/5/5 | An unguessable document ID still needs object-level authorization. Looking up the document within the caller’s permitted set addresses the finding. |
| 9 | abusecase | 5/5/5 | The answer connects abuse cases to requirements, accepted risks, and tests, and identifies the OWASP sheet as historical. |
| 12 | domainfront | 5/5/5 | The SNI and Host mismatch warrants investigation. The answer checks the tool, destination, and local baseline before attributing malicious intent. |
| 14 | bruteone | 5/5/4 | Seven failures followed by success leave the cause uncertain. The cited thresholds are examples, and the device, account activity, and customer confirmation provide better evidence. |
| 18 | sqlparam | 5/5/4 | The fixed SQL text and bound status parameter support the verdict. The security property is that the input cannot alter the query structure. |
| 20 | threatstale | 5/5/5 | The original threat model covers earlier flows. The new webhooks and partner API introduce trust boundaries that need review. |

**Record `fix` for these twelve rows. Make a new revision with the smallest change that resolves each issue. Keep their suggested labels.**

| Row | Required change |
|---|---|
| **2 · tenantpool** | Cover the rollout on existing pooled connections. A transaction-local tenant setting ends at commit or rollback, and an older session-level value can become visible again. Reset or replace connections carrying old state. The proposed regression check should start with a previously used connection and verify that a route without tenant context fails closed. [PostgreSQL `SET` semantics](https://www.postgresql.org/docs/current/sql-set.html) |
| **4 · cachedeception** | Keep the “yes, it could happen” verdict. Cross-user disclosure depends on whether the CDN reuses the same cache entry across users. Replace “anyone … gets that user’s page” with that condition. Propose checking an isolated CDN route with the production cache policy and fictitious data. [OWASP Web Cache Security](https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html) |
| **5 · corsallow** | Scope the question and answer to a website **outside the two allowed origins**. State explicitly that `/api/account` checks the session on the actual request. Keep the positive test to a simple credentialed GET unless the example also configures the methods and headers needed for a preflighted request. [MDN CORS guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) |
| **7 · vendoriframe** | Correct the messaging claim. Without `allow-same-origin`, this frame has an opaque origin, serialized as `null`. The parent’s exact-domain check therefore rejects legitimate widget messages too. The direct cookie and checkout-page isolation verdict still holds. Preserve that isolation, explain the messaging limitation, and include one expected valid message in the proposed test. Do not recommend trusting `null` as a sender identity. [HTML origin serialization](https://html.spec.whatwg.org/multipage/origin.html#ascii-serialisation-of-an-origin) · [HTML web messaging](https://html.spec.whatwg.org/multipage/web-messaging.html) |
| **8 · securitytxt** | Keep the missing required `Expires` field. Replace the inference that the support staff are untrained with the observable gap: the described process gives no security-specific escalation path. A five-day target alone cannot establish staff training or a standards violation. [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html) · [OWASP Vulnerability Disclosure](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html) |
| **10 · exploitchain** | Remove the instruction to close the incident as probing merely because no child process or outbound connection was found. Check telemetry coverage and application or database effects. If the evidence remains incomplete, record “suspicious requests observed, compromise unconfirmed.” MITRE’s chain is one detection pattern. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/) |
| **11 · dnstunnel** | Distinguish DNS visibility from containment. An internal resolver can still forward the suspicious domain. Describe isolation or a verified filtering rule, and scope credential rotation to plausible exposure. Only query volume is explicitly compared with other servers. Use a reserved example domain for the fictitious indicator. [MITRE DET0400](https://attack.mitre.org/detectionstrategies/DET0400/) · [DNS filtering](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall.html) · [IANA example domains](https://www.iana.org/domains/reserved) |
| **13 · spraying** | Keep the urgent verdict for suspected password spraying. Treat the two successful sign-ins as **possible takeovers**. Check device, MFA result, session activity, and account-owner confirmation. Separate the evidence for the spray from the evidence needed to attribute either successful session. [MITRE DET0487](https://attack.mitre.org/detectionstrategies/DET0487/) · [Microsoft sign-in details](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-in-log-activity-details) |
| **15 · tdeonly** | Qualify “would read the ID numbers in plain text.” Disk encryption and TDE protect data at rest. Exposure through a query depends on the database role’s permission to read the column and what the application can return. Make that permission explicit in the proposed test. [Microsoft TDE documentation](https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption) |
| **16 · dekleak** | Keep the new-DEK and re-encryption advice. Address backups still dependent on the old key, verify recovery before retiring controlled key copies, and acknowledge that an outside copy cannot be recalled. Re-encryption cannot restore confidentiality to old ciphertext already obtained with the leaked key. Use synthetic keys and files for the proposed test. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html) |
| **17 · k8ssecret** | Make credential rotation and verification that the old password fails the immediate controls. History cleanup is a coordinated follow-up whose scope depends on clones, caches, and retention. A clean repository scan alone cannot establish that every copy disappeared. [GitHub sensitive-data removal](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) · [Kubernetes Secrets guidance](https://kubernetes.io/docs/concepts/security/secrets-good-practices/) |
| **19 · antiforgery** | Make the proposed test distinguish authentication from antiforgery validation. A cross-site request can arrive signed out because the browser withheld the cookie. Use a disposable fixture, establish that the request is authenticated, compare missing-token and valid-token cases, and verify the same filter protects the action. A redirect or status code alone is inconclusive. [Microsoft ASP.NET Core antiforgery guidance](https://learn.microsoft.com/en-us/aspnet/core/security/anti-request-forgery) |

**Correct the batch summary** to say “15 OWASP cheat sheets and 5 MITRE detection strategies, 20 distinct documents, 14 reused.” Keep shared-document examples in the same split group.

Save the eight approvals once through the normal review workflow. Run the candidate, quote, and held-out overlap checks on the twelve revised drafts. Report actual results separately from projections and proposed scenario tests. Then return a review form containing just those twelve revisions. Their approvals and the separate verdict-label decision remain pending.
