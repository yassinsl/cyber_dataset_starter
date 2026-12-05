# Review sheet: batch3_attack_part2_fixes_r3.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (fix round 1, revision 3, 2026-11-27)

- Revision 3 contains only rows 10, 13 and 18, revised from the "fix" notes in the review table you pasted on 2026-11-27. The other 15 rows are unchanged in revision 2 (`batch3_attack_part2_fixes_r2.jsonl`). Revisions 1 and 2 stay unchanged as history.
- **Verification of the final set** (15 rows from revision 2 plus these 3): 104 MITRE quotes; 101 literal matches and 3 only after formatting normalization: row 7 claim 3, row 7 claim 6, row 15 claim 3.
- **Verification (recomputed on these files):** 13 MITRE quotes; 13 match the pinned record text literally, and 0 match only after formatting normalization (backticks removed): none. Revision 1's note that all quotes matched "word for word" was wrong on that point. Supplemental articles are counted separately: 63 Ctrl+F texts on 28 pages, 63 found.
- Every answer below is an **AI-generated revision (Claude), pending your review**. Nothing here is approved.
- **Primary source:** the pinned MITRE ATT&CK v20.1 record of each example. Every quote under "Claims to check" is in the pinned record text (see the count above for literal and formatting-normalized matches). Claims 1 and 2 were also found on the linked MITRE page.
- **Supplemental sources** (official vendor articles) are listed separately for each example. They are **not** part of the one-document quote check. Their Ctrl+F texts were found on the linked pages, using copies Claude downloaded on 2026-11-27.
- **Tests in the answers are suggestions.** Claude did not run any of them.
- Your original fix notes stay unchanged in `batch3_attack_part2_review.md`; each one is repeated word for word below.

## Reference: row 19, cyber-sandbox-001 (already approved by you; not for review)

- Primary source: [Application Isolation and Sandboxing, M1048 (MITRE ATT&CK)](https://attack.mitre.org/mitigations/M1048/). Ctrl+F: "Route email attachments to a sandbox environment to detect and block malware before delivering emails to end-users." and "Browser sandboxes can be used to mitigate some of the impact of exploitation, but sandbox escapes may still exist." (both found on the page).
- Supplemental: [Microsoft Edge channel overview (Microsoft Learn)](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-channels), section "Stable Channel". Ctrl+F: "Security and quality updates ship as needed." (found). It supports: Microsoft ships Edge security updates as needed (timely security updates are Microsoft's, not a MITRE schedule).
- Your approval and its review entry in `data/reviews.jsonl` are unchanged; the approved text is not in this fixes file.

## 1. cyber-svcstop-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0021 Behavioral Detection for Service Stop across Platforms](https://attack.mitre.org/detectionstrategies/DET0021)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your first fix note (word for word, from batch3_attack_part2_review.md): Event 4672 shows that a logon received special privileges. Sysmon Event 1 shows that a process started. Neither alone identifies who stopped SQL Server Agent. Check the Agent log, the Windows service log, and the actual maintenance job history. Record maintenance only when the job explains this specific stop. If the evidence shows a crash, record that. If the cause is unclear, keep investigating. An unexpected account warrants investigation; evidence of active destructive activity warrants prompt containment under the incident-response plan. Microsoft event 4672 · Microsoft Sysmon events
- Fix note from the review table you pasted (2026-11-27, word for word): Stop-Service is a PowerShell cmdlet. Telling the analyst to find a process named Stop-Service in Sysmon Event 1 sends them looking for the wrong thing. Say to identify the PowerShell host process and use script or command logs, when available, to establish whether the cmdlet ran. Keep the four possible outcomes. [Microsoft Stop-Service documentation](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/stop-service)
- What changed since your `fix` note: Revision 3: Stop-Service is now described as a PowerShell cmdlet, not a process. The analyst identifies sc.exe or the PowerShell host process in Event ID 1, and uses PowerShell script or command logs, when available, to establish whether the cmdlet ran. The four outcomes are kept. Earlier: 4672 is now "special privileges assigned at logon" and Sysmon 1 is "a process started"; neither alone shows who stopped the service. Added the SQL Agent log, the Windows service log and the real job history. The answer separates maintenance, crash, unclear and suspected attack, and bases containment on incident evidence. Revision 2: Uses the precise names "SQL Server Agent error log" and "Windows System log, Service Control Manager events". Adds that a service-state event shows that and when the service stopped, not why. Both are backed by Microsoft articles.
- Primary source: [MITRE ATT&CK DET0021 Behavioral Detection for Service Stop across Platforms](https://attack.mitre.org/detectionstrategies/DET0021/), pinned v20.1 record, fingerprint 415c5be3a633…. Ctrl+F claim 1: "Service Stop | T1489"; claim 2: "Adversary disables or stops critical services (e.g., Exchange, SQL, AV, endpoint monitoring) using native utilities or API calls, often preceding destructive actions (T1485, T1486)." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [4672(S): Special privileges assigned to new logon (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672) | Event Description | Event 4672 is written when a new logon receives sensitive privileges | "This event generates for new account logons if any of the following sensitive privileges are assigned to the new logon session" | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 1: Process creation | Sysmon Event ID 1 records that a process started | "The process creation event provides extended information about a newly created process." | yes |
| [View the SQL Server Agent error log (Microsoft Learn)](https://learn.microsoft.com/en-us/ssms/agent/view-sql-server-agent-error-log-sql-server-management-studio) | Introduction | The SQL Server Agent error log can be viewed in SQL Server Management Studio | "view the SQL Server Agent error log" | yes |
| [Orchestrator Runbook Service stops after 30-60 seconds (Microsoft Learn, troubleshooting)](https://learn.microsoft.com/en-us/troubleshoot/system-center/orchestrator/runbook-service-stops) | Symptoms (example System log events) | An example of a Service Control Manager service-state event (7036) in the Windows System log; it does not show why SQL Server Agent stopped in this scenario | "entered the stopped state" | yes |
| [Stop-Service (Microsoft Learn, PowerShell module Microsoft.PowerShell.Management)](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/stop-service) | Description | Stop-Service is a cmdlet that sends a stop message to the Windows Service Controller | "sends a stop message to the Windows Service Controller" | yes |

- Not backed by a quote (judge this yourself): the four outcomes are Claude's structure, from your note.
- Concern: the source lists Sysmon EventCode=4 as "Service Metadata" (Microsoft: Event ID 4 reports the state of the Sysmon service itself) and System event 7036 as "Service Creation"; the answer uses neither.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.


### Question

At 02:10 the `SQLSERVERAGENT` service stopped on one of our database servers. A colleague says this means ransomware is about to encrypt the server. Is that right?

### Answer

I can't tell yet: a service stop at night can be planned maintenance, a crash or the start of an attack, and the stop alone does not show which. ATT&CK's detection strategy for service stop (DET0021, T1489) does describe an adversary that disables or stops critical services (e.g., Exchange, SQL, AV, endpoint monitoring) using native utilities or API calls, often preceding destructive actions (T1485, T1486), but it detects a chain, not one event.

Check what each source can and cannot show:
1. Security event 4672 shows that a logon received special privileges, and Sysmon Event ID 1 shows that a process started. Neither alone identifies who stopped SQL Server Agent. Look for sc.exe or a PowerShell host process, such as powershell.exe, in Event ID 1. Stop-Service is a PowerShell cmdlet, not a process, so use PowerShell script or command logs, when available, to establish whether it ran.
2. Read the SQL Server Agent error log and the Windows System log, Service Control Manager events, for this stop. A service-state event shows that and when the service stopped, not why.
3. Check the actual maintenance job history. Record maintenance only when a job explains this specific stop.
4. Look for other critical services stopping and later mass file changes.

Then decide:
- Maintenance: a job explains this exact stop.
- Crash: the logs show a failure.
- Unclear: keep investigating.
- Suspected attack: an unexpected account warrants investigation, and evidence of active destructive activity warrants prompt containment under your incident-response plan.

### Claims to check against the source

1. **Claim:** DET0021 detects T1489 Service Stop
   **Source says:** "Service Stop | T1489"

2. **Claim:** Adversaries stop critical services such as SQL before destructive actions
   **Source says:** "Adversary disables or stops critical services (e.g., Exchange, SQL, AV, endpoint monitoring) using native utilities or API calls, often preceding destructive actions (T1485, T1486)."

3. **Claim:** The behavioral chain
   **Source says:** "Behavioral chain: Elevated execution context + stop-service or sc.exe or ChangeServiceConfigW + terminated or disabled service + possible follow-up file manipulation."

4. **Claim:** Time between elevated privilege use and the stop
   **Source says:** "Time span between elevated privilege use and critical service stop"

5. **Claim:** SQLSERVERAGENT is a service of interest
   **Source says:** "Service names of interest (e.g., MSExchangeIS, SQLSERVERAGENT)"

6. **Claim:** Special-privilege logon event 4672
   **Source says:** "Logon Session Metadata (DC0088) WinEventLog:Security EventCode=4672"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Both Ctrl+F passages match MITRE. The service stop alone leaves the cause unknown. Revision 3 fixes the earlier error: Sysmon Event 1 can show that a PowerShell host started, while PowerShell logs can help establish whether Stop-Service ran. One phrase could be clearer: classify the stop as a crash only when the logs show that SQL Server Agent itself terminated unexpectedly. A failed database job alone would not establish that. [MITRE DET0021](https://attack.mitre.org/detectionstrategies/DET0021/) · [Microsoft Stop-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/stop-service) · [Microsoft Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events)
```

---

## 2. cyber-backupiso-001

**malware_defense / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1053 Data Backup](https://attack.mitre.org/mitigations/M1053)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your first fix note (word for word, from batch3_attack_part2_review.md): Keep the backup isolation and restore advice. Test deletion on a disposable backup created under the same permissions and retention policy. Verify that both the domain admin and the backup service account are blocked from changing or deleting it during retention. For the restore test, confirm that the restored application starts and its data is usable, then record how long recovery took.
- Fix note from the review table you pasted (2026-11-27, word for word): Keep the disposable-backup test and test both accounts. For the S3 example, verify that the original locked version still exists and can be restored. A delete request without a version ID can return success and create a delete marker while the protected version survives. Expecting every delete request to be refused could make a working control look broken. [AWS S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
- What changed since your `fix` note: Revision 3: the deletion test now has both accounts try to change or delete the disposable backup, then checks that the protected version still exists and can be restored. It explains that an S3 delete without a version ID can return success and add a delete marker while the locked version survives. The S3 sentence in step 1 and the off-system sentence were shortened to stay within 250 words. Earlier: The deletion test now uses a disposable backup under the same retention policy and checks both the domain admin and the backup service account. The restore test checks that the application starts, the data is usable, and records the recovery time. Amazon S3 Object Lock is named explicitly as the product example. The separate-admin-account step was removed so the steps stay close to the sources.
- Primary source: [MITRE ATT&CK M1053 Data Backup](https://attack.mitre.org/mitigations/M1053/), pinned v20.1 record, fingerprint d2e918cb939c…. Ctrl+F claim 1: "Backup processes should include hardening backup systems, implementing secure storage solutions, and keeping backups isolated from the corporate network to prevent compromise during active incidents."; claim 2: "Use write-once-read-many (WORM) storage for backups, preventing ransomware from encrypting or deleting backup files." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) | Retention modes: compliance mode | In compliance mode no user, not even the root user, can overwrite or delete a locked object version | "a protected object version can't be overwritten or deleted by any user, including the root user in your AWS account." | yes |
| [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) | Managing delete markers: Simple DELETE request | A DELETE without a version ID returns 200 OK and adds a delete marker; the locked version is not deleted | "returns a 200 OK response and inserts a delete marker" | yes |
| [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) | Retention: new versions of a protected object | The existing protected version stays locked | "The existing protected version of the object remains locked" | yes |

- Not backed by a quote (judge this yourself): the test plan is Claude's own; "an attacker with domain admin rights can encrypt or delete those backups" is Claude's reasoning from the scenario.
- Concern: claim 3 quotes ATT&CK word for word, including its grammar ("and is protected"). For the AWS compliance-mode sentence, search for "including the root user in your AWS account" (the full sentence contains an apostrophe).
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

Our nightly backups go to a NAS share on the same network. Domain admins and the backup service account can modify and delete files there, and we have never tested a restore. Are we ready for a ransomware attack?

### Answer

No, you are not ready: an attacker who gets domain admin rights can encrypt or delete those backups as easily as the servers, and an untested backup may not restore at all. ATT&CK's Data Backup mitigation (M1053) says backup processes should include hardening backup systems, implementing secure storage solutions, and keeping backups isolated from the corporate network to prevent compromise during active incidents. For ransomware, it adds keeping backups off system and protected from destruction.

Fix it in this order:
1. Make at least one copy immutable: ATT&CK suggests write-once-read-many (WORM) storage, which prevents ransomware from encrypting or deleting backup files. One product example is Amazon S3 Object Lock in compliance mode, where no user can overwrite or delete a locked version during retention.
2. Keep a copy offsite or in the cloud, isolated from the corporate network and domain admin accounts.
3. Test restores regularly, so you know the backups are not corrupted and can be recovered quickly.

Test: create a disposable backup under the same permissions and retention policy. Have both a domain admin and the backup service account try to change or delete it during retention, then confirm the protected version still exists and can be restored. With S3 Object Lock, a delete request without a version ID can succeed by adding a delete marker while the locked version survives, so check the version, not the response. For the restore test, confirm the restored application starts and its data is usable, and record the recovery time.

### Claims to check against the source

1. **Claim:** Backups should be hardened and isolated from the corporate network
   **Source says:** "Backup processes should include hardening backup systems, implementing secure storage solutions, and keeping backups isolated from the corporate network to prevent compromise during active incidents."

2. **Claim:** WORM storage prevents encryption or deletion of backups
   **Source says:** "Use write-once-read-many (WORM) storage for backups, preventing ransomware from encrypting or deleting backup files."

3. **Claim:** Backups stored off system and protected against destruction
   **Source says:** "Ensure backups are stored off system and is protected from common methods adversaries may use to gain access and destroy the backups to prevent recovery."

4. **Claim:** Test restores regularly
   **Source says:** "Regularly test data restoration processes to ensure that backups are not corrupted and can be recovered quickly."

5. **Claim:** Offsite or cloud copies
   **Source says:** "Use cloud-based solutions like AWS S3, Azure Backup, or physical offsite storage to maintain a copy of critical data."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. The “no” verdict is justified: both accounts can delete the backups, and recovery has never been tested. Revision 3 fixes the S3 test. A delete request without a version ID can succeed by adding a delete marker while the locked backup version survives. The proposed test uses a disposable backup, checks both accounts, and verifies that the original version restores to a working application with usable data. [MITRE M1053](https://attack.mitre.org/mitigations/M1053/) · [AWS S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
```

---

## 3. cyber-certrevoke-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1045 Code Signing](https://attack.mitre.org/mitigations/M1045)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your first fix note (word for word, from batch3_attack_part2_review.md): Check what the endpoint actually enforces when a program starts, including whether it uses current revocation information from the issuing certificate authority. Explain that a signature links a file to a signing key; a stolen key can also sign malware. Inventory all files signed by the affected certificate, including those with unknown signing times. In the lab, verify the actual allow or block decision against the expected result for the test file’s timestamp and policy.
- Fix note from the review table you pasted (2026-11-27, word for word): "We never configured it" leaves the effective policy unknown. Align the label, answer and action: if the question is whether these endpoints currently accept revoked signatures, use not enough info. If the lesson needs a definite insecure, state that testing confirmed the endpoints accept the affected signer. Add what to do in that case: enforce a block for the compromised signer and verify it on an affected endpoint. Keep the trusted-timestamp qualification. [CA/Browser Forum requirements](https://cabforum.org/working-groups/code-signing/requirements/)
- What changed since your `fix` note: Revision 3: the verdict is now "not enough info", because "never configured" leaves the effective policy unknown. The answer adds what to do if testing shows the endpoints accept the affected signer: enforce a block for that signer and verify it on an affected endpoint. The trusted-timestamp qualification is kept. Suggested label changed from insecure to not enough info. Earlier: "Never configured" now means the endpoint default is unknown. Explains that a stolen key can sign malware. The checks now cover enforcement at launch, the issuing CA's revocation information and trusted timestamps, plus an App Control option. The inventory includes files with unknown signing times. The lab test compares the actual decision with the expected one for the timestamp and policy. Revision 2: Cites CA/Browser Forum 4.9.6: code timestamped before the revocation date should stay valid, so malware timestamped before that date may still pass. It keeps the advice to verify the real endpoint policy and result, and no longer implies one result for every Windows setup. The ATT&CK example sentence was shortened to stay within 250 words (claim 2 is unchanged).
- Primary source: [MITRE ATT&CK M1045 Code Signing](https://attack.mitre.org/mitigations/M1045/), pinned v20.1 record, fingerprint 8703ccca68ae…. Ctrl+F claim 1: "Use Online Certificate Status Protocol (OCSP) or Certificate Revocation Lists (CRLs) to block certificates associated with compromised or deprecated code."; claim 2: "A compromised certificate used to sign a malicious update is revoked, preventing further execution of the software." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Code Signing Baseline Requirements (CA/Browser Forum)](https://cabforum.org/working-groups/code-signing/requirements/) | Definitions: Key Compromise | A compromised key is one an unauthorized person has had access to | "A Private Key is said to be compromised if its value has been disclosed to an unauthorized person" | yes |
| [Code Signing Baseline Requirements (CA/Browser Forum)](https://cabforum.org/working-groups/code-signing/requirements/) | 4.9.1.1 Reasons for Revoking a Subscriber Certificate | CAs must revoke within 24 hours after a key compromise | "The CA SHALL revoke a Certificate within 24 hours" | yes |
| [Code Signing Baseline Requirements (CA/Browser Forum)](https://cabforum.org/working-groups/code-signing/requirements/) | 7.3 OCSP profile | A CA may later use a more appropriate revocation date, which affects timestamped files | "then the CA MAY use that revocation date in subsequent OCSP responses" | yes |
| [Code Signing Baseline Requirements (CA/Browser Forum)](https://cabforum.org/working-groups/code-signing/requirements/) | Definitions: Timestamp Authority | A timestamp asserts that data existed at a specified time | "existed at the specified time" | yes |
| [Understand App Control for Business policy rules and file rules (Microsoft Learn; the WDAC link you gave redirects here)](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/select-types-of-rules-to-create) | Table 1: rule options, Enabled:Revoked Expired As Unsigned | App Control can treat binaries signed with revoked certificates as unsigned | "Revoked Expired As Unsigned" | yes |
| [Code Signing Baseline Requirements (CA/Browser Forum)](https://cabforum.org/working-groups/code-signing/requirements/) | 4.9.6 Revocation checking requirement for relying parties | Software should continue to treat code timestamped before the revocation date as valid | "timestamp dated before the revocation date" | yes |
| [Code Signing Baseline Requirements (CA/Browser Forum)](https://cabforum.org/working-groups/code-signing/requirements/) | 4.9.5 (revocation date for key compromise) | For a key compromise, the revocation date should be the earliest date of suspected compromise | "the earliest date of suspected compromise" | yes |

- Not backed by a quote (judge this yourself): "enforce a block for the compromised signer in your application-control or EDR policy" is the remediation from your note; the exact rule type depends on the product, which Claude did not check. How a given Windows configuration treats timestamped files after revocation was not tested. The lab test is proposed, not run.
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.


### Question

A software vendor told us their code-signing certificate was stolen and has been revoked. Our endpoints allow software that carries a valid signature, but we never configured revocation checking. Is that a problem for us?

### Answer

I can't tell yet whether your endpoints accept the revoked signatures: "never configured" leaves the effective policy unknown, so test it first. A signature links a file to a signing key, so a thief with the stolen key can also sign malware. ATT&CK's Code Signing mitigation (M1045) includes certificate revocation management: use Online Certificate Status Protocol (OCSP) or Certificate Revocation Lists (CRLs) to block certificates associated with compromised or deprecated code. Its example of a revoked certificate preventing further execution only works if endpoints check revocation.

Find out:
1. What your endpoints enforce when a program starts, including whether they use current revocation information from the issuing certificate authority. Timestamps matter: CA/Browser Forum rules say software should keep treating code timestamped before the revocation date as valid, so files timestamped before that date may still pass. Results differ between products and policies.
2. Which files are signed by the affected certificate, including those with unknown signing times.

If testing shows that your endpoints accept the affected signer, enforce a block for the compromised signer in your application-control or EDR policy, and verify the block on an affected endpoint. App Control for Business also has an option to treat binaries signed with revoked certificates as unsigned. Investigate any unexpected signed files.

Test: in a lab with a test certificate authority, sign a harmless program, revoke the certificate, and verify the actual allow or block decision against the result you expect for that file's timestamp and your policy.

### Claims to check against the source

1. **Claim:** Use OCSP or CRLs to block compromised certificates
   **Source says:** "Use Online Certificate Status Protocol (OCSP) or Certificate Revocation Lists (CRLs) to block certificates associated with compromised or deprecated code."

2. **Claim:** A revoked certificate prevents further execution
   **Source says:** "A compromised certificate used to sign a malicious update is revoked, preventing further execution of the software."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. “Not enough information” is the right verdict: “never configured” leaves open what the endpoints actually enforce. A trusted timestamp before the effective revocation date can affect whether a signed file is accepted. The proposed test checks the actual allow-or-block result, and the answer gives a concrete next step if the affected signer is still accepted: block it and verify enforcement on an affected endpoint. [MITRE M1045](https://attack.mitre.org/mitigations/M1045/) · [CA/Browser Forum §§4.9.5–4.9.6](https://cabforum.org/working-groups/code-signing/requirements/) · [Microsoft App Control policy rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/select-types-of-rules-to-create)
```
