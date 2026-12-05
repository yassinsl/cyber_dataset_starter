# Batch 9 review message, part 2 (2026-12-03)

**Reviewer: Yassin Lahssini** · sent in chat · `fix` for rows 5, 6, 11, 13, 15 (revision 1 sha256 `bf0e09e22f75`, revision 2 sha256 `ce43a84617f7`).

Recorded word for word in the pending-14 form and in the sheet of each starting version; each row matched by row number, ID and version. The other nine rows and their recommendations are untouched; the label review stays pending.

Copied word for word below.

---

Please record `fix` for Batch 9 rows 5, 6, 11, 13, and 15, then make a new revision containing only those five examples. Use the original row numbers and start from the versions listed below. Keep the existing questions and suggested labels.

1. Row 5 · `cyber-setuidchmod-001` · start from revision 2. Replace “here the log shows it did” with: “The execution record shows effective UID 0 and real user `ci-runner`. This is consistent with the setuid bit taking effect. To establish whether the effective UID changed during this execution, check the process credentials immediately before it.” Keep the incident verdict. The observed privileged run and sensitive file read already justify action. [Linux ](https://man7.org/linux/man-pages/man2/execve.2.html)`execve(2)`
2. Row 6 · `cyber-pthhook-001` · start from revision 1. Replace the claim that the outbound connections establish which hook ran with: “The timing and repeated outbound connections make this hook a strong suspect. Check whether the affected interpreter processed this file and whether its command accounts for the destination.” Retain the Python 3.15 qualification about a matching `.start` file and the inert test fixture. [Python ](https://docs.python.org/3.15/library/site.html)`site`[ documentation](https://docs.python.org/3.15/library/site.html)
3. Row 11 · `cyber-secretspike-001` · start from revision 1. Keep the comparison of 60 calls with eight calls. Revise the final triage step: “If a successful call cannot be matched to a pipeline run, check whether the pipeline logs are complete and whether another authorized workload used the role. If unauthorized access is credible, contain it promptly and rotate the secrets successfully read by the suspect session. Account for active deployments when choosing role-wide revocation.” [AWS role-session revocation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html)
4. Row 13 · `cyber-newkeys-001` · start from revision 2. Correct the EC2 sentence: “`CreateKeyPair` creates an EC2 key pair. `ImportKeyPair` registers the public key of an existing pair. Neither operation by itself grants IAM access or installs the key on an existing instance.” The Google Cloud audit-coverage explanation already addresses the earlier review. [AWS ](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ImportKeyPair.html)`ImportKeyPair`
5. Row 15 · `cyber-aiexfil-001` · start from revision 1. Revise the opening: “Yes, act on it now. The process records show the first two steps of MITRE’s pattern: an out-of-scope credential read and execution of a transfer-capable command. Check network telemetry for an outbound connection.” Keep the urgent credential response. Request removal from the destination only if an upload is verified. Keep the prevention test and the synthetic detection test separate. [MITRE DET0927](https://attack.mitre.org/detectionstrategies/DET0927/)

Verify each edit against its linked source and the pinned record. Run the candidate, quote, and held-out overlap checks. Return a five-row review form showing the starting revision, revised wording, source link, and actual check results. Identify any scenario tests that were only proposed.
This message authorizes the five fixes. Leave the nine approval recommendations for my separate decision, and leave the Batch 9 label review pending.
