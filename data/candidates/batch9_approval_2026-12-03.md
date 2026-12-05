# Batch 9 approval record (2026-12-03)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved 6 batch 9 examples as written ("Approve these six examples as written") and requested fixes for the other 14 (copy: `batch9_review_message_2026-12-03.md`). Each row was matched by row number and example ID before anything was written.

| Row | Example ID | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|
| 2 | `cyber-logclear-001` | 4 / 5 / 5 | The SSH-linked truncations and absence of the expected rotation support suspected concealment. The answer correctly directs the responder to preserve surviving local and forwarded records. [MITRE DET0520](https://attack.mitre.org/detectionstrategies/DET0520/) |
| 10 | `cyber-alb443-001` | 5 / 5 / 5 | The reviewed deployment, public load balancer, expected port, and restricted target group support the maintenance verdict. The exception is scoped to this approved rule. [MITRE DET0424](https://attack.mitre.org/detectionstrategies/DET0424/) · [AWS load balancer security groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-update-security-groups.html) |
| 14 | `cyber-wifscoped-001` | 5 / 5 / 5 | The trust policy checks the repository and production environment. The stated environment protection supplies the branch restriction that the environment-based subject omits. [GitHub OIDC for AWS](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws) |
| 16 | `cyber-modelsandbox-001` | 5 / 5 / 5 | The verdict fits the specific question about production credentials during evaluation. The isolated worker has neither those credentials nor network egress, and the answer identifies mounts and metadata access as boundaries to maintain. [OWASP Secure AI Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html) |
| 18 | `cyber-agenthmac-001` | 5 / 5 / 5 | Either shared-key holder can produce a valid tag. The answer correctly treats signer attribution, freshness, and independent evidence of what happened as separate checks. [OWASP execution-evidence guidance](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html) |
| 20 | `cyber-segmentdmz-001` | 5 / 5 / 5 | An outbound DMZ fits the email relay and webhook worker described. The answer also addresses the specific risk that customer-selected webhook destinations could reach internal services. [OWASP Network Segmentation](https://cheatsheetseries.owasp.org/cheatsheets/Network_Segmentation_Cheat_Sheet.html) |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch9_linux_network_ai.jsonl --reviewer "Yassin Lahssini"`: 6 added; the 14 `fix` rows stayed pending.
- Run a second time: 0 added, all 6 reported as already applied.

## Verified after saving

- Each of the 6 has exactly one brief and one review; question, answer and leakage keys equal the original draft; reviewer, scores and note equal his table.
- Counts: 170 approved records, **156 current examples**; batch 9: 6 of 20 approved, 14 at revision 1 pending his review.
- Example approvals only. The batch 9 label decision is separate and pending.
