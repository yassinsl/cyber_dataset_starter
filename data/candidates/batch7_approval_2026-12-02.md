# Batch 7 approvals (2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin sent a table with scores and a review note for rows 1, 2, 3, 10, 17 and 20 (no decision word), then asked for fixes on the other 14. Asked "Are rows 1, 2, 3, 10, 17 and 20 approvals with your scores?", he replied: "Yes, approve all 6". Full message, word for word: `data/candidates/batch7_review_message_2026-12-02.md`.

| Row | ID | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|
| 1 | cyber-agentmemory-001 | 5/5/5 | The shared store creates two risks: one customer’s information can reach another, and untrusted instructions can persist across conversations. The proposed test checks both the retrieved context and the reply. [OWASP AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) |
| 2 | cyber-aipkgverify-001 | 5/5/4 | The verdict is explicitly scoped to invented or look-alike package names. Registry review, an approved list, an age check and version pinning address that risk. For a clearer test, exercise the age and allowlist rules separately. [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) |
| 3 | cyber-agentevidence-001 | 5/5/4 | The vendor’s signature authenticates its account of the run. Independent records are still needed to establish what the agent did. In comparing database logs, attribute statements to the agent’s run so unrelated overnight activity is interpreted correctly. [OWASP Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) |
| 10 | cyber-drfgetobject-001 | 5/5/5 | The custom detail lookup bypasses both the owner-filtered queryset and the object-permission check. Removing the override restores both protections through DRF’s normal lookup. [DRF generic views](https://www.django-rest-framework.org/api-guide/generic-views/) |
| 17 | cyber-proxyheader-001 | 5/5/5 | The answer uses all three relevant facts: the gateway strips the incoming header, the service authenticates the gateway specifically, and the service authorizes the requested record and action. [OWASP Identity Propagation](https://cheatsheetseries.owasp.org/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.html) |
| 20 | cyber-payfirstreport-001 | 5/5/5 | A public screenshot and a payment demand establish neither a vulnerability nor a scam. The answer appropriately requests details, preserves the report and keeps the finding open. [OWASP Vulnerability Disclosure](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html) |

- Saved with `candidates.py apply --reviewer "Yassin Lahssini"` on 2026-12-02: 6 added, 0 rejected, 14 still pending (fix). A second run added nothing.
- Check after saving: each saved review has his scores and note, and each saved brief has the same question and answer as the approved draft; license CC-BY-SA-4.0.
- Data files after saving: `data/briefs.jsonl` sha256 `e4800126e2f2…`, `data/reviews.jsonl` sha256 `93ba74f1e2f7…` (130 approved records, **116 current examples**).
- Verdict labels for these 6 are not yet reviewed (separate step, as for batches 5 and 6).
