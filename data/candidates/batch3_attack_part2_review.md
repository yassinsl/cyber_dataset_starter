# Review sheet: batch3_attack_part2.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-shadowcopy-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0329 Behavioral Detection for T1490 - Inhibit System Recovery](https://attack.mitre.org/detectionstrategies/DET0329)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): the test steps (diskshadow on a disposable lab VM; `vssadmin list shadows` being read-only) are Claude's own.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

To catch ransomware that destroys restore points, our EDR has one custom rule: alert when the exact command line `vssadmin delete shadows /all /quiet` runs. Is that rule enough?

### Answer

No, one exact command line is not enough: the same damage can be done with other built-in tools and other arguments, and the rule misses all of them. ATT&CK's detection strategy for inhibit system recovery (DET0329, T1490) looks for process chains that use native utilities (vssadmin, wbadmin, diskshadow, bcdedit, REAgentC, wmic) with arguments to delete shadow copies, disable recovery, or remove backup catalogs.

Widen the detection to that behavior:
- Use process creation events (Sysmon Event ID 1) for all of those utilities, not one string. ATT&CK notes the command-line pattern can be tuned to catch variations in destructive flags (/all, /quiet, -delete).
- Add the parent process: a chain such as powershell → diskshadow deserves more weight than an administrator's interactive console.
- Watch the Windows Backup log for catalog deletion or corruption, and registry changes (Sysmon Event IDs 13 and 14).
- Correlate these changes within a short time window, because ATT&CK tracks rapid recovery feature changes over short intervals.

Test: on a disposable lab VM, delete a test shadow copy with diskshadow instead of vssadmin and confirm the alert fires; then run the read-only command `vssadmin list shadows` and confirm it does not.

### Claims to check against the source

1. **Claim:** DET0329 detects T1490 Inhibit System Recovery
   **Source says:** "Inhibit System Recovery | T1490"

2. **Claim:** The Windows behavior: native utilities deleting shadow copies, disabling recovery or removing backup catalogs
   **Source says:** "Process chains that use native utilities (vssadmin, wbadmin, diskshadow, bcdedit, REAgentC, wmic) with arguments to delete shadow copies, disable recovery, or remove backup catalogs"

3. **Claim:** The command-line pattern can be tuned for flag variations
   **Source says:** "Can be tuned to catch variations in destructive flags (/all, /quiet, -delete)"

4. **Claim:** Parent-child chains such as powershell to diskshadow
   **Source says:** "Tune based on common parent-child chains (e.g., powershell → diskshadow)"

5. **Claim:** Backup catalog deletion in the Windows Backup log
   **Source says:** "Windows Backup Catalog deletion or catalog corruption"

6. **Claim:** Rapid recovery changes over a short window
   **Source says:** "Used to track rapid recovery feature changes over short intervals"

7. **Claim:** Process creation log source
   **Source says:** "Process Creation (DC0032) WinEventLog:Sysmon EventCode=1"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict and both MITRE quotes. Say that the parent process is one clue. Check the command’s purpose and the server’s normal admin activity before giving it extra weight. For the test, replay synthetic events showing recovery deletion and confirm the alert fires. Replay a normal inventory event and confirm it stays quiet. This tests both cases without deleting a shadow copy
```

---

## 2. cyber-runkey-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0365 Detect Registry and Startup Folder Persistence (Windows)](https://attack.mitre.org/detectionstrategies/DET0365)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): step 4 (compare hash and signature with the rollout package) is Claude's own; "40 laptops" is the scenario.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.

### Question

During a software rollout, our EDR logged a new value under `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` on 40 laptops. It starts `C:\Program Files\Contoso\agent.exe` at logon. Is this malware persistence?

### Answer

I can't tell from the registry event alone: a Run key value is a normal way for software to start at logon and also a common persistence method, so the evidence around it decides. ATT&CK's detection strategy for Run keys and the Startup folder (DET0365, T1547.001) does not alert on the key change by itself: multi-event detection includes registry modification followed by process execution from non-standard directories or abnormal parent-child process relationships.

Check these before you decide:
1. The path against your software baseline. ATT&CK describes the image path as tunable to exclude known software baselines; an approved agent in Program Files that matches the rollout is a different case from a binary in a user folder.
2. Who made the change. Compare the account with your deployment tool's account; ATT&CK suggests filtering by user SID or excluding known admin and script accounts.
3. What ran next. Look for the started process and its parent within the correlation window (ATT&CK's default is 5–10 minutes) and for unusual child processes.
4. Whether the file is the one your rollout shipped, for example by comparing its hash and signature with the package.

If all four match the rollout, add it to the baseline; if any does not, treat it as a possible persistence attempt and investigate that laptop.

### Claims to check against the source

1. **Claim:** DET0365 detects T1547.001 Registry Run Keys / Startup Folder
   **Source says:** "Registry Run Keys / Startup Folder | T1547.001"

2. **Claim:** The detection correlates the registry change with what runs next
   **Source says:** "Multi-event detection includes registry modification followed by process execution from non-standard directories or abnormal parent-child process relationships."

3. **Claim:** The image path is tunable against a software baseline
   **Source says:** "Full path of the binary/script being registered in Run keys. Tunable to exclude known software baselines."

4. **Claim:** Filter by user SID or exclude known admin and script accounts
   **Source says:** "Filter for specific user SIDs or exclude known admin/script accounts."

5. **Claim:** Correlation window of 5-10 minutes
   **Source says:** "Correlate registry key creation and process execution within this window. Defaults between 5–10 minutes."

6. **Claim:** Registry modification log source
   **Source says:** "Windows Registry Key Modification (DC0063) WinEventLog:Sysmon EventCode=13, 14"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict and both quotes. In step 3, check what ran on the same laptop at the affected user’s next sign-in. If nothing appears in the first 10 minutes, mark execution as unknown. In the final sentence, distinguish missing evidence from a real mismatch, such as a file hash that differs from the approved package.
```

---

## 3. cyber-schtask-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0441 Detection of Suspicious Scheduled Task Creation and Execution on Windows](https://attack.mitre.org/detectionstrategies/DET0441)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): the lab test is Claude's own.
- Concern: ATT&CK's TaskNamePattern and CommandLineEntropy fields say "obfuscated"; the answer says "randomized" and "encoded" instead.
- Suggested verdict label (Claude draft, pending you): insecure · open · —.

### Question

We forward Windows Security event 4698 (scheduled task created) to our SIEM, but the only rule alerts when a new task is named `Updater`. Review this detection: what is wrong, and what should it look for instead?

### Answer

The rule matches a name the attacker chooses, so any other name passes without an alert, and the 4698 events are collected but never used. ATT&CK's detection strategy for scheduled tasks (DET0441, T1053.005) detects the creation, modification, or deletion of scheduled tasks through Task Scheduler, WMI, PowerShell, or API-based methods followed by execution from svchost.exe or taskeng.exe.

Build the rule on behavior:
- Use task creation (4698) and task modification (4702) together, and link each task to what it runs next: the process started under svchost.exe or taskeng.exe (Sysmon Event ID 1).
- Give extra weight to hidden or anomalous tasks, especially those created under SYSTEM or a user context that does not normally create tasks.
- Flag randomized or unusual task names against your own naming conventions instead of one fixed name.
- Flag task actions that run long encoded command lines, for example PowerShell with base64 content.
- Correlate creation and first execution within a short window, so a task that is created and fires at once stands out.

Test: on a lab machine, create a task with a random name that runs a harmless script, and confirm the alert fires; then confirm that the tasks your management tools create are not flagged.

### Claims to check against the source

1. **Claim:** DET0441 detects T1053.005 Scheduled Task
   **Source says:** "Scheduled Task | T1053.005"

2. **Claim:** Creation, modification or deletion followed by execution from svchost or taskeng
   **Source says:** "Detects the creation, modification, or deletion of scheduled tasks through Task Scheduler, WMI, PowerShell, or API-based methods followed by execution from svchost.exe or taskeng.exe."

3. **Claim:** Hidden or anomalous tasks, especially under SYSTEM
   **Source says:** "Includes detection of hidden or anomalous scheduled tasks, especially those created under SYSTEM or suspicious user contexts."

4. **Claim:** Task creation 4698 and modification 4702 log sources
   **Source says:** "Scheduled Job Creation (DC0001) WinEventLog:Security EventCode=4698; Scheduled Job Modification (DC0012) WinEventLog:Security EventCode=4702"

5. **Claim:** Group creation and execution in a time window
   **Source says:** "Defines threshold for grouping task creation and associated execution within suspicious time proximity."

6. **Claim:** Flag encoded command lines
   **Source says:** "Flags tasks executing heavily obfuscated PowerShell or binary blobs via base64 or encoding."

7. **Claim:** Flag randomized or unusual task names
   **Source says:** "Allows defenders to flag obfuscated, randomized, or suspicious task names outside normal conventions."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Remove the claim that 4698 is unused. Explain that the rule checks only the task name. Either creation (4698) or update (4702) can start the check. Verify that the SIEM also receives 4702 and Sysmon process event 1. In the test, run the harmless task within the chosen time window and confirm that the alert links it to the process it launched.
```

---

## 4. cyber-pslog-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0455 Abuse of PowerShell for Arbitrary Execution](https://attack.mitre.org/detectionstrategies/DET0455)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "turn on script block logging" (the source lists the PowerShell events, not the setting) and the lab test are Claude's own.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

Our only PowerShell alert fires when `powershell.exe` starts with `-enc`. Process creation logging is on, but PowerShell script block logging (event 4104) is off. Is our PowerShell coverage enough?

### Answer

It covers one useful pattern, but it is not enough: one command-line flag misses most of the behavior ATT&CK describes, and without script block logging you cannot see what a script did. ATT&CK's detection strategy for PowerShell (DET0455, T1059.001) detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, potentially followed by network connections or child process spawning. It also supports detection of both direct (powershell.exe) and indirect (.NET automation) invocations, which a rule on powershell.exe alone never sees.

Improve it in this order:
1. Turn on script block logging and collect PowerShell events 4103 and 4104, so the script content is recorded.
2. Keep the -enc rule and add the other flags ATT&CK lists, such as -nop.
3. Alert on abnormal parents, for example Excel, Word or mshta starting PowerShell.
4. Use module load events (Sysmon Event ID 7) to spot rare .NET assemblies, and correlate with network connections or child processes that follow.
5. Use the script block length threshold to filter noise from short routine scripts.

Test: on a lab machine, run a harmless script without -enc and confirm event 4104 records it; then start PowerShell from Excel and confirm the parent-process alert fires.

### Claims to check against the source

1. **Claim:** DET0455 detects T1059.001 PowerShell
   **Source says:** "PowerShell | T1059.001"

2. **Claim:** Behavioral chains: encoded commands, unusual parents, suspicious modules
   **Source says:** "Detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, potentially followed by network connections or child process spawning."

3. **Claim:** Direct and indirect invocations
   **Source says:** "Supports detection of both direct (powershell.exe) and indirect (.NET automation) invocations."

4. **Claim:** Command-line flags such as -enc and -nop
   **Source says:** "Regex pattern for encoded, obfuscated, or hidden PowerShell arguments (e.g., '-enc', '-nop')."

5. **Claim:** Abnormal parents such as Excel, Word or mshta
   **Source says:** "Filter based on abnormal parents like Excel, WinWord, or mshta spawning PowerShell."

6. **Claim:** Rare .NET assemblies
   **Source says:** "Tuneable to monitor rare or never-before-seen .NET assemblies tied to PowerShell abuse."

7. **Claim:** Script block length threshold for event 4104
   **Source says:** "Adjustable threshold for length of script blocks logged by Event ID 4104 (useful for filtering noise)."

8. **Claim:** PowerShell event log sources
   **Source says:** "Command Execution (DC0064) WinEventLog:PowerShell EventCode=4103, 4104, 4105, 4106"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict and both quotes. Separate the settings for 4104 and 4103. Replace “you cannot see what a script did” with “without 4104, you can lose visibility into the script’s contents, although process logs can still show child processes it started.” Remove “most” because the source gives no coverage percentage. In the harmless test, verify that the expected script text appears in event 4104 in the SIEM.
```

---

## 5. cyber-officechild-001

**malware_defense / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0294 User Execution – Malicious File via download/open → spawn chain (T1204.002)](https://attack.mitre.org/detectionstrategies/DET0294)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): the lab test (a test document that writes and starts a harmless script) is Claude's own.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our mail gateway blocks `.exe` attachments, so the SOC turned off the alert for Word and Excel starting child processes because it was noisy. Does that leave a gap?

### Answer

Yes, it leaves a real gap: blocking .exe attachments stops one file type, but a malicious document or shortcut can still start code through the application that opens it. ATT&CK's detection strategy for malicious files (DET0294, T1204.002) watches for exactly that chain: the handler application (Word/PDF reader/archiver) creates a file in user-controlled paths (Downloads, Temp, Desktop) and then spawns a new or unusual child process (e.g., powershell.exe, wscript.exe, cmd.exe, regsvr32.exe, rundll32.exe, msiexec.exe). Its list of extensions to flag also includes lnk, js, vbs, hta, iso, docm and xlsm, which an .exe block does not cover.

Turn the alert back on and reduce the noise instead:
- Correlate the file write and the child process within a short window (ATT&CK's example is 0–5 minutes), instead of alerting on every child process.
- Keep a list of the applications that normally open attachments in your organization, to reduce false positives or add weight.
- Suppress trusted code signers and publishers, so known admin tools stop alerting.
- Use file creation (Sysmon Event ID 11) and process creation (Event ID 1) together.

Test: in a lab, open a test document that writes a harmless script to Downloads and starts it with wscript.exe, and confirm the alert fires; open a normal document and confirm it stays quiet.

### Claims to check against the source

1. **Claim:** DET0294 detects T1204.002 Malicious File
   **Source says:** "Malicious File | T1204.002"

2. **Claim:** The handler application writes a file and spawns an unusual child
   **Source says:** "The handler application (Word/PDF reader/archiver) creates a file in user-controlled paths (Downloads, Temp, Desktop) and then spawns a new or unusual child process (e.g., powershell.exe, wscript.exe, cmd.exe, regsvr32.exe, rundll32.exe, msiexec.exe)."

3. **Claim:** Extensions to flag go beyond .exe
   **Source says:** "Extensions and double-extension patterns to flag (exe,scr,lnk,pif,cpl,js,vbs,bat,cmd,ps1,hta,iso,lnk->cmd,docm,xlsm,pdf->exe, etc.)."

4. **Claim:** Correlation window example 0-5 minutes
   **Source says:** "Seconds/minutes to correlate file write to child spawn (e.g., 0–5m)."

5. **Claim:** Apps that normally open attachments
   **Source says:** "List of user-facing apps that commonly open attachments for your org (reduce FPs or add weight)."

6. **Claim:** Trusted signers to suppress benign tools
   **Source says:** "Trusted code signers/publishers to suppress benign admin tools."

7. **Claim:** File and process creation log sources
   **Source says:** "File Creation (DC0039) WinEventLog:Sysmon EventCode=11; Process Creation (DC0032) WinEventLog:Sysmon EventCode=1"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict and both quotes. Limit each exception to a verified admin workflow, including the expected parent, child and action. For the test, replay a file-write event and an unusual signed child process from the same Office process. Confirm that the alert fires. Then replay the approved workflow and confirm it stays quiet.
```

---

## 6. cyber-phishattach-001

**malware_defense / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0236 Detection Strategy for Spearphishing Attachment across OS Platforms](https://attack.mitre.org/detectionstrategies/DET0236)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "Sysmon logs network connections only if your configuration enables them" comes from Microsoft's Sysmon page (Event ID 3 "is disabled by default"); the lab test is Claude's own.
- Concern: the source lists Sysmon EventCode=22 under "Network Connection Creation", but Microsoft says Event ID 22 is a DNS query; the answer uses only Event ID 3.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

We built a detection chain for malicious attachments: an inbound email with an attachment, the attachment saved to disk, Word or Excel starting PowerShell or cmd, and an outbound connection from that process, all within 15 minutes. Is this a sound design?

### Answer

Yes, the design is sound: it follows the behavior chain ATT&CK describes instead of relying on one indicator. ATT&CK's detection strategy for spearphishing attachments (DET0236, T1566.001) correlates suspicious email delivery with subsequent file creation and abnormal process execution, and its behavior chain includes inbound email metadata → attachment stored on disk → process execution → outbound network activity. Your four steps match that chain.

To keep it working:
- Maintain the list of high-risk extensions you watch, for example .exe, .js, .vbs, .docm and .xlsm.
- Keep the parent-child pairs you treat as malicious, such as winword.exe → powershell.exe, in line with how your users really work.
- Treat the 15 minutes as a tunable correlation window between email receipt, file creation and process execution, and adjust it from real cases.
- Check that each stage is logged: mail metadata from your mail platform, file creation (Sysmon Event ID 11), process creation (Event ID 1) and network connections (Event ID 3). Sysmon logs network connections only if your configuration enables them.

Test: send a harmless .docm test file to a lab mailbox, open it on a lab machine so it starts a benign PowerShell command that contacts an internal test server, and confirm the chain alert fires once; then confirm an ordinary attachment that starts nothing stays quiet.

### Claims to check against the source

1. **Claim:** DET0236 detects T1566.001 Spearphishing Attachment
   **Source says:** "Spearphishing Attachment | T1566.001"

2. **Claim:** Correlate email delivery, file creation and abnormal process execution
   **Source says:** "Detection of spearphishing attachments by correlating suspicious email delivery with subsequent file creation and abnormal process execution (e.g., Office spawning PowerShell or CMD)."

3. **Claim:** The four-step behavior chain
   **Source says:** "Behavior chain includes inbound email metadata → attachment stored on disk → process execution → outbound network activity."

4. **Claim:** High-risk extensions to monitor
   **Source says:** "List of high-risk extensions to monitor (e.g., .exe, .js, .vbs, .docm, .xlsm)."

5. **Claim:** Parent-child pairs such as winword to powershell
   **Source says:** "Process lineage patterns considered malicious (e.g., winword.exe → powershell.exe)."

6. **Claim:** A tunable correlation window
   **Source says:** "Correlation window between email receipt, file creation, and process execution."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict and both quotes. Explain how to trace the emailed attachment to the file opened on the recipient’s device, then link the Office child process to its outbound connection using the host and ProcessGuid. Treat the Office parent-child pair as suspicious evidence. Test with synthetic events: a linked chain should alert, while the same events in the same 15 minutes with the connection coming from an unrelated process should stay quiet for this rule.
```

---

## 7. cyber-svccreate-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0552 Detection of Windows Service Creation or Modification](https://attack.mitre.org/detectionstrategies/DET0552)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): the lab test and "investigate that host" are Claude's own.
- Concern: none; `winhelp` is one of ATT&CK's own examples of a suspicious service name.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our service-creation rule only alerts when `sc.exe create` appears on a command line. Last week a service named `winhelp` appeared with the image path `C:\Users\Public\svc.exe`, running as SYSTEM, and no alert fired. Does our detection have a gap?

### Answer

Yes, the detection has a gap: services can be created without sc.exe, so a rule on one command line misses most of them. ATT&CK's detection strategy for Windows services (DET0552, T1543.003) detects creation or modification of Windows Services through command-line tools (e.g., sc.exe, powershell.exe), Registry key changes under HKLM\System\CurrentControlSet\Services, and service execution under SYSTEM with unsigned or anomalous binary paths.

Your case shows signals it describes: an unusual name, a binary in a user-writable folder, and SYSTEM execution. Cover them directly:
- Collect service installation events (Security event 4697) and registry changes under the Services key (Sysmon Event IDs 13 and 14), not only command lines.
- Flag services whose image path is in an uncommon directory such as C:\Users\ or C:\Temp\.
- Raise alerts for unsigned binaries registered as services.
- Watch driver loads (Sysmon Event ID 6), because ATT&CK also detects privilege escalation through driver installation.
- Compare new service names with the names you normally see, and correlate parent-child lineage.

Treat the `winhelp` service itself as suspicious and investigate that host.

Test: on a lab machine, register a harmless unsigned program from C:\Users\Public\ as a service through PowerShell instead of sc.exe, and confirm the alert fires.

### Claims to check against the source

1. **Claim:** DET0552 detects T1543.003 Windows Service
   **Source says:** "Windows Service | T1543.003"

2. **Claim:** Creation through several tools, the Services registry key, and SYSTEM execution with unsigned paths
   **Source says:** "Detects creation or modification of Windows Services through command-line tools (e.g., sc.exe, powershell.exe), Registry key changes under HKLM\System\CurrentControlSet\Services, and service execution under SYSTEM with unsigned or anomalous binary paths."

3. **Claim:** Flag image paths in uncommon directories
   **Source says:** "Flag services whose image path resides in uncommon directories (e.g., C:\Users\, C:\Temp\)"

4. **Claim:** Alert on unsigned service binaries
   **Source says:** "Raise alerts for unsigned binaries registered as services"

5. **Claim:** Service installation event 4697
   **Source says:** "Service Creation (DC0060) WinEventLog:Security EventCode=4697"

6. **Claim:** Driver installation
   **Source says:** "Detects privilege escalation via driver installation or CreateServiceW usage."

7. **Claim:** Lineage and rare service names
   **Source says:** "Correlates parent-child lineage, startup behavior, and rare service names."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict. Replace “misses most of them” with “can miss services created by other methods.” For winhelp, check the service installation record for the image path and configured account, then verify the signature of svc.exe separately. Sysmon Event 6 covers driver loads. Test the revised rule by replaying a service installation event with the stated path and account and checking that it alerts.
```

---

## 8. cyber-toolxfer-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0060 Detect Ingress Tool Transfers via Behavioral Chain](https://attack.mitre.org/detectionstrategies/DET0060)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "make sure your Sysmon configuration enables network connection logging" comes from Microsoft's Sysmon page (Event ID 3 "is disabled by default"); the investigation steps and the lab test are Claude's own.
- Concern: the source lists "EventCode=3, 22" as Network Connection Creation, but Event ID 22 is a DNS query; claim 6 quotes only the EventCode=3 part.
- Suggested verdict label (Claude draft, pending you): insecure · open · —.

### Question

Our proxy blocks known-bad download domains. On one server, a built-in Windows utility connected to an unfamiliar external IP address, and then a new executable appeared in `C:\Users\Public\`. Nothing alerted. What should we have detected, and how?

### Answer

Blocking known-bad domains only stops downloads from places you already know about; what you saw is the behavior ATT&CK uses to detect ingress tool transfer, and it needs its own rule. ATT&CK's detection strategy (DET0060, T1105) describes it as unusual or uncommon processes initiate network connections to external destinations followed by file creation (tools downloaded).

Detect that sequence:
- Join network connection events (Sysmon Event ID 3) to file creation events (Event ID 11) from the same process, and add process creation (Event ID 1) for the parent chain. Make sure your Sysmon configuration enables network connection logging.
- Separate internal from external destinations, and alert when a process that rarely talks to the internet connects out and then writes an executable.
- Give extra weight to uncommon drop paths such as C:\Users\Public\.
- Exclude known good updaters, such as ChromeUpdate or OneDrive, so normal updates do not drown the rule.

Then investigate this server: find which process made the connection, what the new file is, and whether it ran.

Test: on a lab server, use a built-in tool to download a harmless file from an external test host into C:\Users\Public\ and confirm the alert fires; then let a normal updater run and confirm it is excluded.

### Claims to check against the source

1. **Claim:** DET0060 detects T1105 Ingress Tool Transfer
   **Source says:** "Ingress Tool Transfer | T1105"

2. **Claim:** Unusual processes connect out, then create files
   **Source says:** "Unusual or uncommon processes initiate network connections to external destinations followed by file creation (tools downloaded)."

3. **Claim:** Uncommon drop paths such as C:\Users\Public\
   **Source says:** "Focus on uncommon file drop paths (e.g., C:\Users\Public\)"

4. **Claim:** Tune for known good updaters
   **Source says:** "Tune for known good updaters (e.g., ChromeUpdate, OneDrive)"

5. **Claim:** Internal versus external destinations
   **Source says:** "Allow filtering by internal vs external IP blocks"

6. **Claim:** Network connection log source (Sysmon Event ID 3)
   **Source says:** "Network Connection Creation (DC0082) WinEventLog:Sysmon EventCode=3"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Describe the server activity as a possible tool transfer. Check whether the outbound connection and executable creation share the same host and ProcessGuid; timing alone leaves that open. Limit updater exceptions to verified normal activity. For the positive test, replay matching Event 3 and Event 11 records from a process that rarely connects externally, with Event 11 showing an executable in the stated folder. For the negative test, use a different ProcessGuid for the file creation and confirm this rule stays quiet.
```

---

## 9. cyber-rundll32-001

**incident_response / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0475 Detection Strategy for T1218.011 Rundll32 Abuse](https://attack.mitre.org/detectionstrategies/DET0475)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "Control Panel items normally run this way" is Claude's knowledge of Windows; step 4 (context) is Claude's own.
- Concern: ATT&CK's ParentProcessFilter example names explorer.exe as a suspicious parent, which is one reason this case stays uncertain.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.

### Question

An alert shows `rundll32.exe shell32.dll,Control_RunDLL` with a `.cpl` argument, started by `explorer.exe` on a user's laptop. Is this an attack?

### Answer

I can't tell from this one event: Control Panel items normally run this way, and the same form is on ATT&CK's list of signs of rundll32 abuse, so what was loaded and what happened next decide. ATT&CK's detection strategy for rundll32 (DET0475, T1218.011) detects rundll32.exe invoked with atypical arguments (.dll, .cpl, javascript:, mshtml), and it lists Control_RunDLL or RunHTMLApplication invoked as one signal among several, not as proof.

Collect these before you decide:
1. Which .cpl file ran and from where. Compare it with your baseline list of legitimate DLLs frequently executed by rundll32, and check whether it came from a system folder, a user folder or a network share.
2. What rundll32 loaded. Module load events (Sysmon Event ID 7) show DLLs that rundll32 does not normally map into memory.
3. Network activity. ATT&CK notes rundll32 reaching out to external domains, for example to fetch .sct or .hta files; check that process's connections.
4. The context. A user opening a settings page looks different from the same command at an unusual time or from a script.

If the .cpl is a standard system item, nothing unusual was loaded and there were no external connections, close the alert as benign and add it to the baseline; otherwise escalate.

### Claims to check against the source

1. **Claim:** DET0475 detects T1218.011 Rundll32
   **Source says:** "Rundll32 | T1218.011"

2. **Claim:** Rundll32 with atypical arguments, including .cpl
   **Source says:** "Detects rundll32.exe invoked with atypical arguments (.dll, .cpl, javascript:, mshtml)."

3. **Claim:** Control_RunDLL is one listed signal
   **Source says:** "Control_RunDLL or RunHTMLApplication invoked."

4. **Claim:** A baseline of legitimate DLLs
   **Source says:** "Baseline list of legitimate DLLs frequently executed by rundll32 in the environment."

5. **Claim:** DLLs not normally loaded by rundll32
   **Source says:** "DLLs not normally loaded by rundll32 are mapped into memory."

6. **Claim:** External connections from rundll32
   **Source says:** "Rundll32 reaches out to external domains (e.g., fetching .sct or .hta)."

7. **Claim:** Module load log source
   **Source says:** "Module Load (DC0016) WinEventLog:Sysmon EventCode=7"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Verify the exact .cpl against a known-good copy and check that its launch fits the user’s activity. Confirm that module-load and network logs covered this process at the time. If coverage is missing, keep the finding inconclusive. If the evidence supports normal use, close this alert and limit any baseline entry to the verified item.
```

---

## 10. cyber-svcstop-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0021 Behavioral Detection for Service Stop across Platforms](https://attack.mitre.org/detectionstrategies/DET0021)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): step 5 (change calendar) and "isolate the server" are Claude's own.
- Concern: the source lists Sysmon EventCode=4 as "Service Metadata" (Microsoft: Event ID 4 reports the state of the Sysmon service itself) and System event 7036 as "Service Creation"; the answer uses neither.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.

### Question

At 02:10 the `SQLSERVERAGENT` service stopped on one of our database servers. A colleague says this means ransomware is about to encrypt the server. Is that right?

### Answer

I can't tell yet: a service stop at night can be planned maintenance, a crash or the start of an attack, and the stop alone does not show which. ATT&CK's detection strategy for service stop (DET0021, T1489) does describe an adversary that disables or stops critical services (e.g., Exchange, SQL, AV, endpoint monitoring) using native utilities or API calls, often preceding destructive actions (T1485, T1486), so the concern is reasonable, but it detects a chain, not one event.

Check the chain it describes:
1. Elevated context first. Look for special-privilege logons (Security event 4672) shortly before the stop; ATT&CK measures the time span between elevated privilege use and critical service stop.
2. How it was stopped. Find the process that stopped it (Sysmon Event ID 1), such as stop-service or sc.exe, and its parent process.
3. What else stopped. Several critical services at once, especially security tools, is a stronger sign than one database agent.
4. What followed. Look for mass file changes or deletions after the stop.
5. Your change calendar. A scheduled maintenance job at 02:10 under the expected account explains it.

If the stop came from an unexpected account or tool, or other services and file activity followed, treat it as a possible attack and isolate the server; otherwise record it as maintenance.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Event 4672 shows that a logon received special privileges. Sysmon Event 1 shows that a process started. Neither alone identifies who stopped SQL Server Agent. Check the Agent log, the Windows service log, and the actual maintenance job history. Record maintenance only when the job explains this specific stop. If the evidence shows a crash, record that. If the cause is unclear, keep investigating. An unexpected account warrants investigation; evidence of active destructive activity warrants prompt containment under the incident-response plan. Microsoft event 4672 · Microsoft Sysmon events
```

---

## 11. cyber-wipe-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0146 Detection of Data Destruction Across Platforms via Mass Overwrite and Deletion Patterns](https://attack.mitre.org/detectionstrategies/DET0146)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): the Event ID 23 and 26 note comes from Microsoft's Sysmon page (23 saves deleted files to an archive folder; 26 logs deletions without saving them); "1,000 per hour" is the scenario.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

To detect data destruction on our file servers, we alert when Sysmon logs more than 1,000 file deletions (Event ID 23) in one hour. Does that cover it?

### Answer

No, it does not cover it: data can be destroyed by overwriting files, which a deletion count misses, and an hourly total reacts late. ATT&CK's detection strategy for data destruction (DET0146, T1485) describes an adversary that spawns command-line tools (e.g., del, cipher /w, SDelete) or scripts to recursively delete or overwrite user/system files.

Improve the rule:
- Watch command lines in process creation events (Sysmon Event ID 1) for overwrite flags such as /w, and quiet or recursive flags such as /q and /s.
- Count deletions and modifications together, per process and user, within a short window instead of per hour; ATT&CK tunes a threshold of unique file deletions or modifications within the window.
- Focus on sensitive locations such as system folders, Documents and database paths.
- Add file creation events (Event ID 11), because overwrite activity can show up there too.

Check the cost of Event ID 23 as well: Microsoft's Sysmon documentation says it also saves each deleted file to an archive folder, which can grow very large on a busy file server; Event ID 26 logs deletions without keeping the files.

Test: in a lab share, run a tool that overwrites a few hundred dummy files without deleting them, and confirm the alert fires within the window.

### Claims to check against the source

1. **Claim:** DET0146 detects T1485 Data Destruction
   **Source says:** "Data Destruction | T1485"

2. **Claim:** Tools such as cipher /w and SDelete delete or overwrite files
   **Source says:** "Adversary spawns command-line tools (e.g., del, cipher /w, SDelete) or scripts to recursively delete or overwrite user/system files."

3. **Claim:** Overwrite and quiet/recursive flags
   **Source says:** "Tune for aggressive overwrite flags (e.g., /w, /q, /s) or temp file overwrites."

4. **Claim:** A threshold of deletions or modifications within a window
   **Source says:** "Threshold of unique file deletions or modifications within time window."

5. **Claim:** Correlate per process and user
   **Source says:** "Correlate rapid file delete/overwrite behavior from same process/user."

6. **Claim:** Sensitive locations
   **Source says:** "Filter file deletion activity to sensitive locations (e.g., %System32%, Documents, DB paths)."

7. **Claim:** File deletion log source (Event ID 23)
   **Source says:** "File Deletion (DC0040) WinEventLog:Sysmon EventCode=23"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict and the Event 23/26 explanation. Correct Claim 2 to distinguish wiping free space from overwriting existing files. Also clarify the timing: a rolling one-hour rule can fire as soon as deletion 1,001 arrives, while a destructive incident affecting fewer files can go undetected. For the test, replay overwrite events for enough distinct files to cross the configured threshold and verify that the alert fires with zero deletion events. Event 11 can show file creation or overwrite, so the rule also needs context to distinguish the two.
```

---

## 12. cyber-lsass-001

**malware_defense / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0363 Detection of Credential Dumping from LSASS Memory via Access and Dump Sequence](https://attack.mitre.org/detectionstrategies/DET0363)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "review the allowlist regularly" and the lab test with an approved test tool are Claude's own.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Sysmon Event ID 10 shows our antivirus engine opening `lsass.exe` all day, and the SIEM is full of these events. Should we drop all LSASS process-access events to reduce the noise?

### Answer

No, dropping all of them would remove one of the main signals for credential theft; reduce the noise by allowlisting the known tools instead. ATT&CK's detection strategy for LSASS memory (DET0363, T1003.001) starts from process access events (Sysmon Event ID 10): a non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modification indicative of credential scraping.

Keep the events and tune them:
- Allowlist known legitimate tools, such as your antivirus or EDR, by process, so their access no longer alerts.
- Alert when any other process opens lsass.exe with full access, and raise the priority when a dump file appears soon after (ATT&CK's example window is 5 minutes) in paths such as %TEMP% or C:\Windows\Temp.
- Add command-line checks for common dumping methods, such as procdump or rundll32 with comsvcs.dll.
- Review the allowlist regularly, so a trusted tool's name cannot become a blind spot.

Test: on a lab machine, run an approved test tool that opens lsass.exe with full access, and confirm the alert fires; confirm that your antivirus engine's access stays silent.

### Claims to check against the source

1. **Claim:** DET0363 detects T1003.001 LSASS Memory
   **Source says:** "LSASS Memory | T1003.001"

2. **Claim:** An abnormal process opens lsass with full access, then dumps
   **Source says:** "A non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modification indicative of credential scraping."

3. **Claim:** Allowlist known AV/EDR tools
   **Source says:** "Allowlist known legitimate tools (e.g., AV/EDR) accessing lsass.exe."

4. **Claim:** A window of about 5 minutes
   **Source says:** "Defines time between LSASS access and dump file creation or registry modification (e.g., 5 minutes)."

5. **Claim:** Dump file paths
   **Source says:** "Paths where memory dumps are written, e.g., %TEMP%, C:\Windows\Temp."

6. **Claim:** Common dumping syntax
   **Source says:** "Common dumping syntax like rundll32, procdump, comsvcs.dll, Invoke-Mimikatz."

7. **Claim:** Process access log source (Event ID 10)
   **Source says:** "Process Access (DC0035) WinEventLog:Sysmon EventCode=10"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep Event 10 available for investigation. Suppress routine alerts only when the antivirus executable’s identity, installation path and access pattern match the verified baseline. Keep unusual access visible even when it requests less than full access. Test with synthetic events: the normal antivirus pattern should stay quiet, while an unexpected executable using the same name or a suspicious sequence of related events should alert.
```

---

## 13. cyber-backupiso-001

**malware_defense / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1053 Data Backup](https://attack.mitre.org/mitigations/M1053)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): step 3 (a separate account not used for daily administration) and the delete-refusal test are Claude's own.
- Concern: claim 3 quotes ATT&CK word for word, including its grammar ("and is protected").
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our nightly backups go to a NAS share on the same network. Domain admins and the backup service account can modify and delete files there, and we have never tested a restore. Are we ready for a ransomware attack?

### Answer

No, you are not ready: an attacker who gets domain admin rights can encrypt or delete those backups as easily as the servers, and an untested backup may not restore at all. ATT&CK's Data Backup mitigation (M1053) says backup processes should include hardening backup systems, implementing secure storage solutions, and keeping backups isolated from the corporate network to prevent compromise during active incidents. For ransomware it adds that backups should be stored off system and protected from the methods adversaries use to destroy them.

Fix it in this order:
1. Make at least one copy immutable: ATT&CK suggests write-once-read-many (WORM) storage, which prevents ransomware from encrypting or deleting backup files.
2. Keep a copy offsite or in the cloud, isolated from the corporate network and from domain admin accounts.
3. Limit who can delete backups to a separate account that is not used for daily administration.
4. Test restores regularly, so you know the backups are not corrupted and can be recovered quickly.

Test: restore a sample server from the immutable copy into an isolated network and time it; then try to delete that copy with a domain admin account and confirm it is refused.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the backup isolation and restore advice. Test deletion on a disposable backup created under the same permissions and retention policy. Verify that both the domain admin and the backup service account are blocked from changing or deleting it during retention. For the restore test, confirm that the restored application starts and its data is usable, then record how long recovery took.
```

---

## 14. cyber-asr-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1040 Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): step 2 (check each rule in Microsoft's ASR documentation) and the test are Claude's own; that the two rules you picked depend on cloud protection follows ATT&CK's notes, not a rule-by-rule list.
- Concern: ATT&CK's wording says "On Windows 10"; the answer says "Windows laptops".
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

We enabled Microsoft Defender's Attack Surface Reduction (ASR) rules on our Windows laptops, including the rules for untrusted executables and for ransomware, but our policy turns cloud-delivered protection off. Do those rules still protect us as intended?

### Answer

They protect you only partly: some ASR rules keep working, but ATT&CK notes that cloud-delivered protection must be enabled for certain rules, and its guidance ties the two you picked to it. In ATT&CK's Behavior Prevention on Endpoint mitigation (M1040), the advice for user execution is to enable ASR rules to prevent executable files from running unless they meet a prevalence, age, or trusted list criteria, followed by the note that cloud-delivered protection must be enabled to use certain rules. For ransomware it says to enable cloud-delivered protection and ASR rules to block the execution of files that resemble ransomware.

What to do:
1. Re-enable cloud-delivered protection on these laptops, or accept that these two rules will not give the protection you expect.
2. Check each enabled rule's requirements in Microsoft's ASR documentation, and record which rules depend on the cloud.
3. Keep the rules that stop Office applications from creating child processes and from writing executable content to disk, which ATT&CK also lists.

Behavior prevention adds to signatures: ATT&CK describes it as using heuristics, machine learning and real-time monitoring rather than relying solely on known signatures.

Test: on a test laptop with your policy, check Defender's ASR events to see which rules are active and blocking, first with cloud protection off and then on.

### Claims to check against the source

1. **Claim:** Cloud-delivered protection is required for certain rules
   **Source says:** "Note: cloud-delivered protection must be enabled to use certain rules."

2. **Claim:** The rule for executables that do not meet prevalence, age or trusted-list criteria
   **Source says:** "enable Attack Surface Reduction (ASR) rules to prevent executable files from running unless they meet a prevalence, age, or trusted list criteria"

3. **Claim:** Cloud-delivered protection plus ASR for ransomware
   **Source says:** "enable cloud-delivered protection and Attack Surface Reduction (ASR) rules to block the execution of files that resemble ransomware."

4. **Claim:** Office child processes and executable content
   **Source says:** "enable Attack Surface Reduction (ASR) rules to prevent Office applications from creating child processes and from writing potentially malicious executable content to disk."

5. **Claim:** Behavior prevention goes beyond signatures
   **Source says:** "Rather than relying solely on known signatures, this approach leverages heuristics, machine learning, and real-time monitoring to identify anomalous patterns indicative of an attack."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Start with “No. Both named rules require cloud-delivered protection. Other ASR rules can still work with it off.” For the test, check the cloud setting and each rule’s configured mode on the laptop. Then use a harmless test for each rule and match its rule ID to the Defender event. Event 1121 means blocked; 1122 means audited. An empty log alone cannot show whether a rule is active. Microsoft ASR troubleshooting
```

---

## 15. cyber-applock-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1038 Execution Prevention](https://attack.mitre.org/mitigations/M1038)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "scripts can run without a file in those folders" and "application control decides what may start, not what an allowed program does afterwards" are Claude's reasoning; the test is Claude's own.
- Concern: the "secure" verdict covers only the auditor's question (programs started from user folders).
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

On our kiosk PCs, AppLocker runs in enforced mode: only signed, pre-approved applications may run, and `.exe`, `.bat` and `.ps1` files are blocked from user-writable folders such as `%TEMP%` and `%APPDATA%`. An auditor asks whether running downloaded programs from user folders is still a gap on these kiosks. Is it?

### Answer

No, for programs started from user folders this setup follows ATT&CK's execution prevention guidance and closes that gap. ATT&CK's Execution Prevention mitigation (M1038) recommends these controls: allow only digitally signed or pre-approved applications to execute on servers and endpoints, and block execution of .exe, .bat, or .ps1 files from user-writable directories, with %TEMP% and %APPDATA% named as suspicious locations. It also notes that application control may be able to prevent the running of executables masquerading as other files, which covers renamed downloads.

That answers the auditor's question. Keep the rest of the guidance in view:
- Scripts can run without a file in those folders, so configure PowerShell Constrained Language Mode for non-administrator users.
- Block built-in tools the kiosks do not need, such as diskshadow.exe, which ATT&CK names for this purpose.
- Keep EDR running, because application control decides what may start, not what an allowed program does afterwards.

Test: as a kiosk user, copy a harmless unsigned program and a .ps1 script into %TEMP% and %APPDATA%, and confirm AppLocker blocks both; then confirm the approved kiosk applications still start.

### Claims to check against the source

1. **Claim:** Allow only signed or pre-approved applications
   **Source says:** "Allow only digitally signed or pre-approved applications to execute on servers and endpoints."

2. **Claim:** Block .exe, .bat and .ps1 in user-writable folders
   **Source says:** "Block execution of .exe, .bat, or .ps1 files from user-writable directories."

3. **Claim:** %TEMP% and %APPDATA% as suspicious locations
   **Source says:** "Prevent execution of binaries from suspicious locations, such as %TEMP% or %APPDATA% directories."

4. **Claim:** Masquerading executables
   **Source says:** "Application control may be able to prevent the running of executables masquerading as other files."

5. **Claim:** Constrained Language Mode for non-administrators
   **Source says:** "Configure PowerShell to enforce Constrained Language Mode for non-administrator users."

6. **Claim:** Block unneeded utilities such as diskshadow
   **Source says:** "Consider using application control configured to block execution of utilities such as diskshadow.exe that may not be required for a given system or network to prevent potential misuse by adversaries."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict scoped to unapproved executables. Test .exe, .bat, and .ps1 separately as the kiosk user. For PowerShell, record whether the harmless script was denied or ran with restrictions. A “blocked” log entry alone cannot distinguish those outcomes. For Claim 2, use files from user-writable directories as the search text because the pinned MITRE source has backticks around the extensions. MITRE M1038
```

---

## 16. cyber-addins-001

**malware_defense / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1042 Disable or Remove Feature or Program](https://attack.mitre.org/mitigations/M1042)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): controlling the Word startup folders for WLL add-ins, and the COM add-in in the test, are Claude's own.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

We disabled all Office add-ins in the Trust Center on every workstation, and the team now considers Office add-in persistence solved. Is that enough?

### Answer

No, it is not enough: ATT&CK warns that the Trust Center setting does not cover every add-in type. Its Disable or Remove Feature or Program mitigation (M1042) says that for some add-ins types (WLL, VBA) additional mitigation is likely required as disabling add-ins in the Office Trust Center does not disable WLL nor does it prevent VBA code from executing.

Close the remaining paths:
- Disable Office VBA macros from executing, following Office macro security best practices suitable for your environment, instead of relying on the add-in setting.
- If some add-ins are required, require them to be signed and disable user notification for allowing add-ins, so users cannot approve new ones.
- Handle WLL add-ins separately, for example by controlling the Word startup folders they load from.
- Remove other Office features you do not use, in line with the mitigation's aim to disable or remove unnecessary and potentially vulnerable software, features, or services.

Test: on a lab workstation with your policy, place a harmless test add-in of each type (WLL, VBA, COM) where Office loads it, start Office, and confirm none of them runs.

### Claims to check against the source

1. **Claim:** Disable Office VBA macros
   **Source says:** "Disable Office VBA macros from executing."

2. **Claim:** The Trust Center setting does not disable WLL or stop VBA code
   **Source says:** "For some add-ins types (WLL, VBA) additional mitigation is likely required as disabling add-ins in the Office Trust Center does not disable WLL nor does it prevent VBA code from executing."

3. **Claim:** Required add-ins should be signed, without user prompts
   **Source says:** "If they are required, follow best practices for securing them by requiring them to be signed and disabling user notification for allowing add-ins."

4. **Claim:** Follow macro security best practices
   **Source says:** "Follow Office macro security best practices suitable for your environment."

5. **Claim:** Remove unnecessary features
   **Source says:** "Disable or remove unnecessary and potentially vulnerable software, features, or services to reduce the attack surface and prevent abuse by adversaries."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Say “signed by a trusted publisher” and identify the notification setting as applying to unsigned add-ins. Use harmless WLL, VBA and COM test cases already verified to work. Check that each prohibited case is blocked by its intended control. If approved add-ins are allowed, also confirm that an approved one still loads.
```

---

## 17. cyber-avexclude-001

**malware_defense / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1049 Antivirus/Antimalware](https://attack.mitre.org/mitigations/M1049)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): the EICAR test file and narrowing the build exclusion to paths or processes are Claude's own.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

Our antivirus runs on every server and laptop and updates its signatures automatically. To speed up builds and downloads, it excludes `C:\Build\` and every user's `Downloads` folder. Is our antivirus setup sound?

### Answer

It is only partly sound: the coverage and automatic updates are right, but excluding every Downloads folder removes scanning exactly where downloaded files land. ATT&CK's Antivirus/Antimalware mitigation (M1049) supports the first part: antivirus/antimalware software should be deployed across all devices, with automated updates to ensure protection against the latest threats. On exclusions it says to review and audit file/folder exclusions, and limit scope of exclusions to only what is required where possible.

What to change:
1. Remove the Downloads exclusion. ATT&CK's real-time scanning example is a user downloading an email attachment, which the antivirus checks against both signatures and heuristics before it can be opened.
2. Narrow the build exclusion to the specific build output paths or processes that need it, and review it on a schedule.
3. Make sure heuristic and behavioral detection are on, not only signatures: ATT&CK calls signature matching effective against known threats, while heuristics look at the behavior and characteristics of files and processes even without a known signature.

Test: with the new policy, download the EICAR test file into a user's Downloads folder and confirm it is quarantined; run a build and measure whether the narrowed exclusion keeps it fast enough.

### Claims to check against the source

1. **Claim:** Review and limit exclusions
   **Source says:** "Review and audit file/folder exclusions, and limit scope of exclusions to only what is required where possible."

2. **Claim:** Deploy everywhere with automated updates
   **Source says:** "Antivirus/Antimalware software should be deployed across all devices, with automated updates to ensure protection against the latest threats."

3. **Claim:** Real-time scanning of a downloaded attachment
   **Source says:** "When a user downloads an email attachment, the antivirus solution scans the file in real-time, checking it against both signatures and heuristics to detect any malicious content before it can be opened."

4. **Claim:** Signatures are effective against known threats
   **Source says:** "This method is effective against known threats."

5. **Claim:** Heuristics work without a known signature
   **Source says:** "Deploy heuristic algorithms that analyze behavior and characteristics of files and processes to identify potential malware, even if it doesn’t match a known signature."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Measure build time with scanning enabled first. If an exception is needed, limit it to the specific output folder that caused the slowdown. For the EICAR test, check the endpoint antivirus log for the user’s Downloads path and the action taken. A browser or gateway blocking the download leaves the folder policy untested. Count quarantine as the expected result only if that is the configured action.
```

---

## 18. cyber-certrevoke-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1045 Code Signing](https://attack.mitre.org/mitigations/M1045)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "can still look validly signed without revocation checking", steps 2 and 3, and the test are Claude's reasoning.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

A software vendor told us their code-signing certificate was stolen and has been revoked. Our endpoints allow software that carries a valid signature, but we never configured revocation checking. Is that a problem for us?

### Answer

Yes, it is a problem: without revocation checking, malware signed with the stolen certificate can still look validly signed to your endpoints. ATT&CK's Code Signing mitigation (M1045) includes certificate revocation management: use Online Certificate Status Protocol (OCSP) or Certificate Revocation Lists (CRLs) to block certificates associated with compromised or deprecated code. Its own example is that a compromised certificate used to sign a malicious update is revoked, preventing further execution of the software, and that only works if endpoints check revocation.

What to do now:
1. Turn on revocation checking (OCSP or CRL) wherever your endpoints and application control verify signatures, and make sure they can reach the vendor's revocation servers.
2. Until that is in place, block the stolen certificate explicitly in your application-control or EDR policy.
3. Search your fleet for software signed with that certificate after the date the vendor gives for the theft, and investigate anything you find.
4. Keep requiring signatures from external vendors before deployment; a signature still shows where good software came from.

Test: in a lab with a test certificate authority, revoke a test certificate, sign a harmless program with it, and confirm the program is blocked once revocation checking is on.

### Claims to check against the source

1. **Claim:** Use OCSP or CRLs to block compromised certificates
   **Source says:** "Use Online Certificate Status Protocol (OCSP) or Certificate Revocation Lists (CRLs) to block certificates associated with compromised or deprecated code."

2. **Claim:** A revoked certificate prevents further execution
   **Source says:** "A compromised certificate used to sign a malicious update is revoked, preventing further execution of the software."

3. **Claim:** Require signed software from vendors
   **Source says:** "Require software from external vendors to be signed with valid certificates before deployment."

4. **Claim:** What code signing is for
   **Source says:** "Code Signing is a security process that ensures the authenticity and integrity of software by digitally signing executables, scripts, and other code artifacts."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Check what the endpoint actually enforces when a program starts, including whether it uses current revocation information from the issuing certificate authority. Explain that a signature links a file to a signing key; a stolen key can also sign malware. Inventory all files signed by the affected certificate, including those with unknown signing times. In the lab, verify the actual allow or block decision against the expected result for the test file’s timestamp and policy.
```

---

## 19. cyber-sandbox-001

**malware_defense / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1048 Application Isolation and Sandboxing](https://attack.mitre.org/mitigations/M1048)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Not backed by a quote (judge this yourself): "hold each attachment until the verdict", "install urgent updates as soon as they are released" and the test are Claude's own.
- Concern: none.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our email gateway sends every attachment to a sandbox before delivery, users browse with Microsoft Edge's built-in sandbox, and we still install browser updates every month. Is this aligned with ATT&CK's guidance on isolation and sandboxing?

### Answer

Yes, this is aligned: you use both kinds of sandboxing ATT&CK describes, and you keep patching, which its warning about escapes calls for. ATT&CK's Application Isolation and Sandboxing mitigation (M1048) lists email attachment sandboxing, to route email attachments to a sandbox environment to detect and block malware before delivering emails to end-users, and browsers with built-in sandboxing features such as Google Chrome or Microsoft Edge. It also says browser sandboxes can be used to mitigate some of the impact of exploitation, but sandbox escapes may still exist, so the monthly updates are a necessary part of the design, not an extra.

Keep it strong:
- Check that the gateway really holds each attachment until the verdict, rather than delivering first and scanning later.
- Install urgent browser security updates as soon as they are released, not only on the monthly cycle.
- Consider endpoint sandboxing for downloaded files as well, which ATT&CK also lists.

Test: send a harmless test attachment that your sandbox is configured to flag, and confirm it is held and never reaches the mailbox; then confirm a normal attachment is delivered after the scan.

### Claims to check against the source

1. **Claim:** Route attachments to a sandbox before delivery
   **Source says:** "Route email attachments to a sandbox environment to detect and block malware before delivering emails to end-users."

2. **Claim:** Sandbox escapes may still exist
   **Source says:** "Browser sandboxes can be used to mitigate some of the impact of exploitation, but sandbox escapes may still exist."

3. **Claim:** Browsers with built-in sandboxing
   **Source says:** "Use browsers with built-in sandboxing features (e.g., Google Chrome, Microsoft Edge) or deploy enhanced browser security frameworks that limit the execution scope of active content."

4. **Claim:** Endpoint sandboxing for downloads
   **Source says:** "Run all downloaded files and applications in a restricted environment to monitor their behavior for malicious activity."

5. **Claim:** The goal of isolation
   **Source says:** "The goal is to contain threats and minimize their impact."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: I found both passages in M1048. I checked that MITRE recommends scanning attachments before delivery and lists Edge as a browser with built-in sandboxing. The answer also explains why urgent browser updates should not wait for the monthly cycle.
```
