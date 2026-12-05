# Batch 9 approval record, part 2 (2026-12-03)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved five batch 9 examples as written in revision 3 (copy `batch9_review_message_2026-12-03_part3.md`). Each row was matched by row number, example ID and version before anything was written.

| Row | Example ID | Version | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|---|
| 5 | `cyber-setuidchmod-001` | revision 3 | 5 / 5 / 4 | The execution record establishes effective UID 0. The answer correctly identifies the pre-execution credentials as the evidence needed to determine whether the UID changed during that execution. [Linux `execve(2)`](https://man7.org/linux/man-pages/man2/execve.2.html) |
| 6 | `cyber-pthhook-001` | revision 3 | 5 / 5 / 5 | The repeated connections make the hook a strong suspect. The answer checks whether the interpreter processed that file and whether its command accounts for the destination, including the Python 3.15 startup behavior. [Python `site` documentation](https://docs.python.org/3.15/library/site.html) |
| 11 | `cyber-secretspike-001` | revision 3 | 5 / 5 / 5 | The answer checks log completeness and other authorized workloads before escalating an unmatched call. It scopes rotation to secrets successfully read by the suspect session and accounts for active deployments when considering revocation. [AWS role-session revocation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html) |
| 13 | `cyber-newkeys-001` | revision 3 | 5 / 5 / 5 | The EC2 explanation correctly distinguishes creating a key pair from registering an existing public key. The Google Cloud section accurately identifies the OS Login audit coverage gap. [AWS `ImportKeyPair`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportKeyPair.html) · [Google OS Login audit coverage](https://docs.cloud.google.com/compute/docs/oslogin/view-audit-logs) |
| 15 | `cyber-aiexfil-001` | revision 3 | 5 / 5 / 4 | The answer identifies the credential read and transfer-capable command as observed. It calls for network evidence to establish a connection and makes the removal request conditional on a verified upload. [MITRE DET0927](https://attack.mitre.org/detectionstrategies/DET0927/) |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch9_linux_network_ai_fixes_r3.jsonl --reviewer "Yassin Lahssini"`: 5 added.
- Run a second time: 0 added, all 5 reported as already applied.

## Verified after saving

- Each of the 5 has exactly one brief and one review; the saved question and answer equal revision 3 exactly and differ from the original, revision 1 and revision 2; reviewer, scores and note equal his table.
- Counts: 175 approved records (14 superseded versions), **161 current examples**; batch 9: 11 of 20 approved (rows 2, 5, 6, 10, 11, 13, 14, 15, 16, 18, 20).
- Pending: rows 1, 3, 4, 7, 8, 9, 12, 17, 19 (example decisions) and the batch 9 label review. 199 project tests pass.
