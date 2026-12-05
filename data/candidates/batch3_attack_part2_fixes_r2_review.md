# Review sheet: batch3_attack_part2_fixes_r2.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (fix round 1, revision 2, 2026-11-27)

- Revision 2 applies your six source fixes (rows 1, 6, 8, 10, 16 and 18) and keeps row 14's opening. Revision 1 stays unchanged as history: `batch3_attack_part2_fixes.jsonl` and `batch3_attack_part2_fixes_review.md`.
- **Verification (recomputed on these files):** 104 MITRE quotes; 101 match the pinned record text literally, and 3 match only after formatting normalization (backticks removed): row 7 claim 3, row 7 claim 6, row 15 claim 3. Revision 1's note that all quotes matched "word for word" was wrong on that point. Supplemental articles are counted separately: 60 Ctrl+F texts on 27 pages, 60 found.
- Every answer below is an **AI-generated revision (Claude), pending your review**. Nothing here is approved.
- **Primary source:** the pinned MITRE ATT&CK v20.1 record of each example. Every quote under "Claims to check" is in the pinned record text (see the count above for literal and formatting-normalized matches). Claims 1 and 2 were also found on the linked MITRE page.
- **Supplemental sources** (official vendor articles) are listed separately for each example. They are **not** part of the one-document quote check. Their Ctrl+F texts were found on the linked pages, using copies Claude downloaded on 2026-11-27.
- **Tests in the answers are suggestions.** Claude did not run any of them.
- Your original fix notes stay unchanged in `batch3_attack_part2_review.md`; each one is repeated word for word below.

## Reference: row 19, cyber-sandbox-001 (already approved by you; not for review)

- Primary source: [Application Isolation and Sandboxing, M1048 (MITRE ATT&CK)](https://attack.mitre.org/mitigations/M1048/). Ctrl+F: "Route email attachments to a sandbox environment to detect and block malware before delivering emails to end-users." and "Browser sandboxes can be used to mitigate some of the impact of exploitation, but sandbox escapes may still exist." (both found on the page).
- Supplemental: [Microsoft Edge channel overview (Microsoft Learn)](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-channels), section "Stable Channel". Ctrl+F: "Security and quality updates ship as needed." (found). It supports: Microsoft ships Edge security updates as needed (timely security updates are Microsoft's, not a MITRE schedule).
- Your approval and its review entry in `data/reviews.jsonl` are unchanged; the approved text is not in this fixes file.

## 1. cyber-shadowcopy-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0329 Behavioral Detection for T1490 - Inhibit System Recovery](https://attack.mitre.org/detectionstrategies/DET0329)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict and both MITRE quotes. Say that the parent process is one clue. Check the command’s purpose and the server’s normal admin activity before giving it extra weight. For the test, replay synthetic events showing recovery deletion and confirm the alert fires. Replay a normal inventory event and confirm it stays quiet. This tests both cases without deleting a shadow copy
- What changed since your `fix` note: The parent process is now one clue, compared with normal admin activity (MITRE does not rank a PowerShell parent above an interactive console). The test now replays synthetic recovery-deletion and normal inventory events instead of deleting a shadow copy. Verdict and claims 1-2 kept. Revision 2: The test now says that `vssadmin list shadows` only lists existing shadow copies, and cites Microsoft for it.
- Primary source: [MITRE ATT&CK DET0329 Behavioral Detection for T1490 - Inhibit System Recovery](https://attack.mitre.org/detectionstrategies/DET0329/), pinned v20.1 record, fingerprint 33f18519f163…. Ctrl+F claim 1: "Inhibit System Recovery | T1490"; claim 2: "Process chains that use native utilities (vssadmin, wbadmin, diskshadow, bcdedit, REAgentC, wmic) with arguments to delete shadow copies, disable recovery, or remove backup catalogs" (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 1: Process creation | Process creation events carry the full command line | "The full command line provides context on the process execution." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 13: RegistryEvent (Value Set) | Event IDs 13 and 14 record registry value changes and renames | "This Registry event type identifies Registry value modifications." | yes |
| [vssadmin list shadows (Microsoft Learn, Windows commands)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/vssadmin-list-shadows) | Introduction | `vssadmin list shadows` lists existing shadow copies (the read-only comparison in the proposed test) | "Lists all existing shadow copies" | yes |

- Not backed by a quote (judge this yourself): "check what the command was for and compare it with normal administration" and the synthetic-event test are Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

To catch ransomware that destroys restore points, our EDR has one custom rule: alert when the exact command line `vssadmin delete shadows /all /quiet` runs. Is that rule enough?

### Answer

No, one exact command line is not enough: the same damage can be done with other built-in tools and other arguments, and the rule misses all of them. ATT&CK's detection strategy for inhibit system recovery (DET0329, T1490) looks for process chains that use native utilities (vssadmin, wbadmin, diskshadow, bcdedit, REAgentC, wmic) with arguments to delete shadow copies, disable recovery, or remove backup catalogs.

Widen the detection to that behavior:
- Use process creation events (Sysmon Event ID 1) for all of those utilities, not one string. ATT&CK notes the command-line pattern can be tuned to catch variations in destructive flags (/all, /quiet, -delete).
- Treat the parent process as one clue, not a verdict. Before giving a chain such as powershell → diskshadow extra weight, check what the command was for and compare it with this server's normal administration.
- Watch the Windows Backup log for catalog deletion or corruption, and registry value changes (Sysmon Event IDs 13 and 14).
- Correlate these changes within a short time window, because ATT&CK tracks rapid recovery feature changes over short intervals.

Test: replay synthetic events into the SIEM. A process creation event showing recovery deletion, such as diskshadow deleting shadow copies, should alert; a normal inventory event such as `vssadmin list shadows`, which only lists existing shadow copies, should stay quiet. This tests both cases without deleting a real shadow copy.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: I found both Ctrl+F passages on MITRE’s page. They support the main verdict: one exact command line gives incomplete coverage. Microsoft also confirms that vssadmin list shadows lists existing copies, so it’s a good comparison for routine activity. [MITRE DET0329](https://attack.mitre.org/detectionstrategies/DET0329/) · [Microsoft command reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/vssadmin-list-shadows) The clarity point is small: Sysmon Event 1 shows which command started. Confirming that a shadow copy was actually deleted takes additional evidence. The proposed replay is appropriate for testing whether the alert fires. [Microsoft Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events)
```

---

## 2. cyber-runkey-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0365 Detect Registry and Startup Folder Persistence (Windows)](https://attack.mitre.org/detectionstrategies/DET0365)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict and both quotes. In step 3, check what ran on the same laptop at the affected user’s next sign-in. If nothing appears in the first 10 minutes, mark execution as unknown. In the final sentence, distinguish missing evidence from a real mismatch, such as a file hash that differs from the approved package.
- What changed since your `fix` note: Step 3 now checks the same laptop at the affected user's next sign-in and marks execution unknown if nothing appears in the first 10 minutes; the 5-10 minutes is named as the analytic's correlation window. The ending separates missing evidence from a real mismatch (a hash that differs from the package). Verdict and claims 1-2 kept.
- Primary source: [MITRE ATT&CK DET0365 Detect Registry and Startup Folder Persistence (Windows)](https://attack.mitre.org/detectionstrategies/DET0365/), pinned v20.1 record, fingerprint 91571824c0e0…. Ctrl+F claim 1: "Registry Run Keys / Startup Folder | T1547.001"; claim 2: "Multi-event detection includes registry modification followed by process execution from non-standard directories or abnormal parent-child process relationships." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Run and RunOnce Registry Keys (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys) | Introduction | A Run key starts its program when the user logs on | "The Run key makes the program run every time the user logs on" | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 13: RegistryEvent (Value Set) | Sysmon Event ID 13 records registry value changes such as a new Run value | "This Registry event type identifies Registry value modifications." | yes |

- Not backed by a quote (judge this yourself): step 4 (compare hash and signature with the package) and "record it as unknown" are Claude's own; "40 laptops" is the scenario.
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.


### Question

During a software rollout, our EDR logged a new value under `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` on 40 laptops. It starts `C:\Program Files\Contoso\agent.exe` at logon. Is this malware persistence?

### Answer

I can't tell from the registry event alone: a Run key value is a normal way for software to start at logon and also a common persistence method, so the evidence around it decides. ATT&CK's detection strategy for Run keys and the Startup folder (DET0365, T1547.001) does not alert on the key change by itself: multi-event detection includes registry modification followed by process execution from non-standard directories or abnormal parent-child process relationships.

Check these before you decide:
1. The path against your software baseline. ATT&CK describes the image path as tunable to exclude known software baselines; an approved agent in Program Files that matches the rollout differs from a binary in a user folder.
2. Who made the change. Compare the account with your deployment tool's account; ATT&CK suggests filtering by user SID or excluding known admin and script accounts.
3. What ran next. A Run key starts its program when the user logs on, so check what started on the same laptop at the affected user's next sign-in. The analytic correlates within 5–10 minutes; if nothing appears in the first 10 minutes, mark execution as unknown.
4. Whether the file matches the package, for example by its hash and signature.

If every check matches, add it to the baseline. A real mismatch, such as a file hash that differs from the approved package, means a possible persistence attempt: investigate that laptop. Missing evidence is not a mismatch; record it as unknown.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE’s page. The “not enough info” verdict is correct: the Run key shows that the agent was registered to start at logon, but that alone cannot tell you whether it belongs to the rollout. MITRE’s 5–10 minutes is a correlation window. Windows can delay startup after sign-in, so missing process evidence leaves execution unknown. A hash that differs from the approved package is a concrete reason to investigate. [MITRE DET0365](https://attack.mitre.org/detectionstrategies/DET0365/) · [Microsoft Run and RunOnce keys](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys)
```

---

## 3. cyber-schtask-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0441 Detection of Suspicious Scheduled Task Creation and Execution on Windows](https://attack.mitre.org/detectionstrategies/DET0441)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Remove the claim that 4698 is unused. Explain that the rule checks only the task name. Either creation (4698) or update (4702) can start the check. Verify that the SIEM also receives 4702 and Sysmon process event 1. In the test, run the harmless task within the chosen time window and confirm that the alert links it to the process it launched.
- What changed since your `fix` note: Removed the claim that 4698 is unused: the rule reads 4698 but checks only the task name. Creation (4698) or update (4702) can start the check; the SIEM must also receive 4702 and Sysmon 1. The test now confirms the alert links the task to the process it launched.
- Primary source: [MITRE ATT&CK DET0441 Detection of Suspicious Scheduled Task Creation and Execution on Windows](https://attack.mitre.org/detectionstrategies/DET0441/), pinned v20.1 record, fingerprint f65fa66ba1b0…. Ctrl+F claim 1: "Scheduled Task | T1053.005"; claim 2: "Detects the creation, modification, or deletion of scheduled tasks through Task Scheduler, WMI, PowerShell, or API-based methods followed by execution from svchost.exe or taskeng.exe." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [4698(S): A scheduled task was created (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4698) | Event Description; Task Content field | Event 4698 is written for each new scheduled task and includes the task XML | "This event generates every time a new scheduled task is created." | yes |
| [4702(S): A scheduled task was updated (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4702) | Event Description | Event 4702 is written when a scheduled task is updated | "This event generates every time scheduled task was updated/changed." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 1: Process creation | Sysmon Event ID 1 records the process a task launches | "The process creation event provides extended information about a newly created process." | yes |

- Not backed by a quote (judge this yourself): "the attacker chooses the name" and the lab test are Claude's own.
- Concern: ATT&CK's TaskNamePattern and CommandLineEntropy fields say "obfuscated"; the answer says "randomized" and "encoded" instead.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · open · —.


### Question

We forward Windows Security event 4698 (scheduled task created) to our SIEM, but the only rule alerts when a new task is named `Updater`. Review this detection: what is wrong, and what should it look for instead?

### Answer

The rule checks only the task name, which the attacker chooses, so a task with any other name passes without an alert. ATT&CK's detection strategy for scheduled tasks (DET0441, T1053.005) detects the creation, modification, or deletion of scheduled tasks through Task Scheduler, WMI, PowerShell, or API-based methods followed by execution from svchost.exe or taskeng.exe.

Build the rule on behavior:
- Start the check on either task creation (Security event 4698) or task update (4702), and verify that the SIEM receives 4702 and Sysmon process creation events (Event ID 1), not only 4698.
- Link each task to what it runs next: the process started under svchost.exe or taskeng.exe.
- Give extra weight to hidden or anomalous tasks, especially those created under SYSTEM or a user context that does not normally create tasks.
- Flag randomized or unusual task names against your own naming conventions instead of one fixed name.
- Flag task actions that run long encoded command lines, for example PowerShell with base64 content; the task XML in 4698 shows the action.
- Correlate creation or update with execution within a short time window.

Test: on a lab machine, create a task with a random name that runs a harmless script, run it within your chosen time window, and confirm the alert links the task to the process it launched; then confirm that your management tools' tasks are not flagged.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE’s page. The answer correctly identifies the gap: a task with any name other than Updater falls outside the current rule. Event 4698 records task creation and includes the configured action, 4702 records updates, and Sysmon Event 1 records process creation. The proposed test checks whether the alert links the task’s configured action to the process that actually ran. [MITRE DET0441](https://attack.mitre.org/detectionstrategies/DET0441/) · [Microsoft 4698](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4698) · [Microsoft 4702](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4702) · [Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events)
```

---

## 4. cyber-pslog-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0455 Abuse of PowerShell for Arbitrary Execution](https://attack.mitre.org/detectionstrategies/DET0455)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict and both quotes. Separate the settings for 4104 and 4103. Replace “you cannot see what a script did” with “without 4104, you can lose visibility into the script’s contents, although process logs can still show child processes it started.” Remove “most” because the source gives no coverage percentage. In the harmless test, verify that the expected script text appears in event 4104 in the SIEM.
- What changed since your `fix` note: 4104 (script block logging, script contents) and 4103 (module logging, cmdlet names and output) are separate settings. "Most" is removed, and "you cannot see what a script did" is replaced with your sentence. The test checks that the marker text reaches the SIEM. Verdict and claims 1-2 kept.
- Primary source: [MITRE ATT&CK DET0455 Abuse of PowerShell for Arbitrary Execution](https://attack.mitre.org/detectionstrategies/DET0455/), pinned v20.1 record, fingerprint 6cb1a74f7fe7…. Ctrl+F claim 1: "PowerShell | T1059.001"; claim 2: "Detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, potentially followed by network connections or child process spawning." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Debug PowerShell scripts run by Custom Script Extension or Run Command (Microsoft Learn)](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/debug-customscriptextension-runcommand-scripts) | Script block logging; Module logging | Event 4104 contains the contents of the script | `The "4104" events contain the contents of the script.` | yes |
| [Debug PowerShell scripts run by Custom Script Extension or Run Command (Microsoft Learn)](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/debug-customscriptextension-runcommand-scripts) | Module logging | Event 4103 includes the cmdlet name and output | `The "4103" event includes the cmdlet name and output.` | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 7: Image loaded | Sysmon module load events are off by default | "This event is disabled by default and needs to be configured" | yes |

- Not backed by a quote (judge this yourself): "a rule on powershell.exe alone never sees indirect invocations" is Claude's reasoning; the marker-string test is Claude's own. The Microsoft article is written for Azure VM scripts, but its description of events 4103 and 4104 is general.
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.


### Question

Our only PowerShell alert fires when `powershell.exe` starts with `-enc`. Process creation logging is on, but PowerShell script block logging (event 4104) is off. Is our PowerShell coverage enough?

### Answer

It covers one useful pattern, but it is not enough: one command-line flag covers only part of the behavior ATT&CK describes, and without 4104, you can lose visibility into the script's contents, although process logs can still show child processes it started. ATT&CK's detection strategy for PowerShell (DET0455, T1059.001) detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, potentially followed by network connections or child process spawning. It also supports detection of both direct (powershell.exe) and indirect (.NET automation) invocations, which a rule on powershell.exe alone never sees.

Improve it in this order:
1. Turn on script block logging, which records the script's contents in event 4104.
2. Decide separately on module logging, which records cmdlet names and output in event 4103.
3. Keep the -enc rule and add the other flags ATT&CK lists, such as -nop.
4. Alert on abnormal parents, for example Excel, Word or mshta starting PowerShell.
5. Enable Sysmon module load events (Event ID 7, off by default) to spot rare .NET assemblies, and correlate with child processes or connections that follow.

Test: on a lab machine, run a harmless script that contains a unique marker string, without -enc, and confirm the marker text appears in event 4104 in the SIEM; then start PowerShell from Excel and confirm the parent-process alert fires.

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

7. **Claim:** PowerShell event log sources
   **Source says:** "Command Execution (DC0064) WinEventLog:PowerShell EventCode=4103, 4104, 4105, 4106"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Both Ctrl+F passages match MITRE’s page. The answer correctly separates module logging (4103, cmdlet names and output) from script block logging (4104, script content). The proposed marker test checks that the content reaches the SIEM. One phrase costs a clarity point: “never sees” applies to indirect invocations that run without starting powershell.exe. A direct launch can still match the existing alert. [MITRE DET0455](https://attack.mitre.org/detectionstrategies/DET0455/) · [Microsoft PowerShell logging](https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/debug-customscriptextension-runcommand-scripts)
```

---

## 5. cyber-officechild-001

**malware_defense / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0294 User Execution – Malicious File via download/open → spawn chain (T1204.002)](https://attack.mitre.org/detectionstrategies/DET0294)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict and both quotes. Limit each exception to a verified admin workflow, including the expected parent, child and action. For the test, replay a file-write event and an unusual signed child process from the same Office process. Confirm that the alert fires. Then replay the approved workflow and confirm it stays quiet.
- What changed since your `fix` note: Exceptions are now limited to a verified admin workflow (expected parent, child and action); a trusted signature alone is called too broad. The test now replays synthetic events (an unusual signed child should alert; the approved workflow should stay quiet). The Defender ASR rule is added as optional prevention. Verdict and claims 1-2 kept.
- Primary source: [MITRE ATT&CK DET0294 User Execution – Malicious File via download/open → spawn chain (T1204.002)](https://attack.mitre.org/detectionstrategies/DET0294/), pinned v20.1 record, fingerprint 25eac62b46b3…. Ctrl+F claim 1: "Malicious File | T1204.002"; claim 2: "The handler application (Word/PDF reader/archiver) creates a file in user-controlled paths (Downloads, Temp, Desktop) and then spawns a new or unusual child process (e.g., powershell.exe, wscript.exe, cmd.exe, regsvr32.exe, rundll32.exe, msiexec.exe)." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [ASR rules reference (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) | Block all Office applications from creating child processes | Defender has an ASR rule that blocks Office apps from creating child processes | "This rule blocks Office apps from creating child processes." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 11: FileCreate | Sysmon Event ID 11 records the file the Office app writes | "File create operations are logged when a file is created or overwritten." | yes |

- Not backed by a quote (judge this yourself): "a signed tool can still be misused" and the synthetic test are Claude's reasoning.
- Concern: ATT&CK's own SignerAllowList field suggests suppressing trusted signers; on your instruction the answer narrows that to a verified workflow.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


### Question

Our mail gateway blocks `.exe` attachments, so the SOC turned off the alert for Word and Excel starting child processes because it was noisy. Does that leave a gap?

### Answer

Yes, it leaves a real gap: blocking .exe attachments stops one file type, but a malicious document or shortcut can still start code through the application that opens it. ATT&CK's detection strategy for malicious files (DET0294, T1204.002) watches for exactly that chain: the handler application (Word/PDF reader/archiver) creates a file in user-controlled paths (Downloads, Temp, Desktop) and then spawns a new or unusual child process (e.g., powershell.exe, wscript.exe, cmd.exe, regsvr32.exe, rundll32.exe, msiexec.exe). Its list of extensions to flag also includes lnk, js, vbs, hta, iso, docm and xlsm, which an .exe block does not cover.

Turn the alert back on and reduce the noise instead:
- Correlate the file write (Sysmon Event ID 11) and the child process (Event ID 1) within a short window; ATT&CK's example is 0–5 minutes.
- Allow exceptions only for a verified admin workflow, defined by its expected parent, child and action. A trusted signature alone is too broad, because a signed tool can still be misused.
- Consider Microsoft Defender's rule "Block all Office applications from creating child processes" as prevention alongside the alert.

Test: replay synthetic events. A file write followed by an unusual, validly signed child process from the same Office process should alert; then replay the approved admin workflow, with its expected parent, child and action, and confirm it stays quiet.

### Claims to check against the source

1. **Claim:** DET0294 detects T1204.002 Malicious File
   **Source says:** "Malicious File | T1204.002"

2. **Claim:** The handler application writes a file and spawns an unusual child
   **Source says:** "The handler application (Word/PDF reader/archiver) creates a file in user-controlled paths (Downloads, Temp, Desktop) and then spawns a new or unusual child process (e.g., powershell.exe, wscript.exe, cmd.exe, regsvr32.exe, rundll32.exe, msiexec.exe)."

3. **Claim:** Extensions to flag go beyond .exe
   **Source says:** "Extensions and double-extension patterns to flag (exe,scr,lnk,pif,cpl,js,vbs,bat,cmd,ps1,hta,iso,lnk->cmd,docm,xlsm,pdf->exe, etc.)."

4. **Claim:** Correlation window example 0-5 minutes
   **Source says:** "Seconds/minutes to correlate file write to child spawn (e.g., 0–5m)."

5. **Claim:** Trusted signers to suppress benign tools
   **Source says:** "Trusted code signers/publishers to suppress benign admin tools."

6. **Claim:** File and process creation log sources
   **Source says:** "File Creation (DC0039) WinEventLog:Sysmon EventCode=11; Process Creation (DC0032) WinEventLog:Sysmon EventCode=1"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE’s page. Blocking .exe attachments leaves a gap because a document can still cause Office to write a file and launch an unusual child process. The answer correctly links Sysmon Event 11 (file creation or overwrite) with Event 1 (process creation). The proposed replay tests the key distinction: an unusual signed child should alert, while a verified admin workflow should stay quiet. [MITRE DET0294](https://attack.mitre.org/detectionstrategies/DET0294/) · [Microsoft Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) · [Microsoft Defender ASR rules](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference)
```

---

## 6. cyber-phishattach-001

**malware_defense / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0236 Detection Strategy for Spearphishing Attachment across OS Platforms](https://attack.mitre.org/detectionstrategies/DET0236)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict and both quotes. Explain how to trace the emailed attachment to the file opened on the recipient’s device, then link the Office child process to its outbound connection using the host and ProcessGuid. Treat the Office parent-child pair as suspicious evidence. Test with synthetic events: a linked chain should alert, while the same events in the same 15 minutes with the connection coming from an unrelated process should stay quiet for this rule.
- What changed since your `fix` note: Explains how to link the attachment to the endpoint file, and the child process to its connection, by host and ProcessGuid. The parent-child pair is treated as suspicious evidence. Sysmon 3 is network connection and 22 is DNS. The test uses linked versus unrelated synthetic events within the same 15 minutes. Verdict and claims 1-2 kept. Revision 2: A file name alone is now said to be unable to show that the endpoint file came from the email. Microsoft Defender is the platform example: a common file hash when both records contain it, plus recipient, device and timing. If the evidence is not enough, the link stays unconfirmed. The extension/window bullet was cut to stay within 250 words; the 15 minutes is still in the test.
- Primary source: [MITRE ATT&CK DET0236 Detection Strategy for Spearphishing Attachment across OS Platforms](https://attack.mitre.org/detectionstrategies/DET0236/), pinned v20.1 record, fingerprint 74122656b55f…. Ctrl+F claim 1: "Spearphishing Attachment | T1566.001"; claim 2: "Detection of spearphishing attachments by correlating suspicious email delivery with subsequent file creation and abnormal process execution (e.g., Office spawning PowerShell or CMD)." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 1: Process creation | Each process gets a ProcessGUID for correlation | "The ProcessGUID field is a unique value for this process across a domain to make event correlation easier." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 3: Network connection | Network connections are linked to their process; logging is off by default | "Each connection is linked to a process through the ProcessId and ProcessGuid fields." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 22: DNSEvent (DNS query) | Event ID 22 is a DNS query | "This event is generated when a process executes a DNS query" | yes |
| [EmailAttachmentInfo table in the advanced hunting schema (Microsoft Defender XDR, Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailattachmentinfo-table) | Table columns: SHA256, RecipientEmailAddress, Timestamp | Email attachment records have a SHA256 column, which Microsoft says is usually not populated, plus recipient and time | "This field is usually not populated" | yes |
| [EmailAttachmentInfo table in the advanced hunting schema (Microsoft Defender XDR, Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-emailattachmentinfo-table) | Table columns: RecipientEmailAddress | Email attachment records include the recipient | "Email address of the recipient" | yes |
| [DeviceFileEvents table in the advanced hunting schema (Microsoft Defender XDR, Microsoft Learn)](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicefileevents-table) | Table columns: DeviceName, SHA1, SHA256 | Device file records include the device and the file hashes | "Fully qualified domain name (FQDN) of the device" | yes |

- Not backed by a quote (judge this yourself): the synthetic test is Claude's own (proposed, not run). Defender is one platform example; other mail and endpoint products were not checked.
- Concern: in both Defender tables, Microsoft says the SHA256 column "is usually not populated", so a hash join may often be impossible; the answer says to leave the link unconfirmed then. The source lists Sysmon EventCode=22 under "Network Connection Creation"; the answer says it records DNS queries (Microsoft Sysmon, Event ID 22).
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

We built a detection chain for malicious attachments: an inbound email with an attachment, the attachment saved to disk, Word or Excel starting PowerShell or cmd, and an outbound connection from that process, all within 15 minutes. Is this a sound design?

### Answer

Yes, the design is sound for the chain you describe: it follows the behavior chain ATT&CK describes instead of relying on one indicator. ATT&CK's detection strategy for spearphishing attachments (DET0236, T1566.001) correlates suspicious email delivery with subsequent file creation and abnormal process execution, and its behavior chain includes inbound email metadata → attachment stored on disk → process execution → outbound network activity.

Make each link explicit:
- Link the attachment to the file on the recipient's device (Sysmon Event ID 11). A file name alone cannot show that the file came from the email. In Microsoft Defender, for example, attachment and device file records can be joined on a common file hash when both records contain it, together with the recipient, device and timing. If the evidence is not enough, leave that link unconfirmed.
- Link the Office child process to its outbound connection by host and ProcessGuid. Sysmon process creation (Event ID 1) gives each process a ProcessGUID, and each network connection (Event ID 3) is linked to its process through ProcessId and ProcessGuid. Event ID 3 is off by default; Event ID 22 records DNS queries, not connections.
- Treat the Office parent-child pair, such as winword.exe → powershell.exe, as suspicious evidence that raises priority, not as proof alone.

Test: replay synthetic events. A fully linked chain should alert. The same events within the same 15 minutes, but with the connection coming from an unrelated process, should stay quiet for this rule.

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
ACCURACY: 4
EVIDENCE: 5
CLARITY: 4
NOTES: Both Ctrl+F passages match MITRE. My earlier review missed one link: the hash connects the email attachment to a file on disk, and ProcessGuid connects the child process to its network connection. Neither shows that Word or Excel opened that file. Keep the “yes” verdict for the design. Add one sentence asking the analyst to verify which Office process opened the matched file, using file-access telemetry when available. If that evidence is missing, leave the full chain unconfirmed. Add a negative test where Office opens a different document on the same device within the same 15 minutes. [MITRE DET0236](https://attack.mitre.org/detectionstrategies/DET0236/) · [Microsoft file-access event 4663](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4663)
```

---

## 7. cyber-svccreate-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0552 Detection of Windows Service Creation or Modification](https://attack.mitre.org/detectionstrategies/DET0552)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict. Replace “misses most of them” with “can miss services created by other methods.” For winhelp, check the service installation record for the image path and configured account, then verify the signature of svc.exe separately. Sysmon Event 6 covers driver loads. Test the revised rule by replaying a service installation event with the stated path and account and checking that it alerts.
- What changed since your `fix` note: "Misses most of them" is now "can miss services created by other methods". The missed alert is said not to show how the service was installed. The answer uses 4697 for the installation, path and configured account, and verifies the signature separately. Sysmon 6 is about drivers. The test replays a synthetic 4697. Claim 2 now quotes a part of the sentence without code formatting, so Ctrl+F works.
- Primary source: [MITRE ATT&CK DET0552 Detection of Windows Service Creation or Modification](https://attack.mitre.org/detectionstrategies/DET0552/), pinned v20.1 record, fingerprint 88ec561ed4c0…. Ctrl+F claim 1: "Windows Service | T1543.003"; claim 2: "and service execution under SYSTEM with unsigned or anomalous binary paths." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [4697(S): A service was installed in the system (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4697) | Event Description; Service File Name; Service Account | Event 4697 records a service installation with its file path | "This is the fully rooted path to the file that the Service Control Manager will execute to start the service." | yes |
| [4697(S): A service was installed in the system (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4697) | Service Account | Event 4697 records the account the service was configured to run as | "The security context that the service will run as when started." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 6: Driver loaded | Sysmon Event ID 6 records driver loads | "The driver loaded events provides information about a driver being loaded on the system." | yes |

- Not backed by a quote (judge this yourself): "4697 does not record the signature" is Claude's reading of the field list on the 4697 page; the synthetic test is Claude's own.
- Concern: none; `winhelp` is one of ATT&CK's own example names in its ServiceNamePattern field.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


### Question

Our service-creation rule only alerts when `sc.exe create` appears on a command line. Last week a service named `winhelp` appeared with the image path `C:\Users\Public\svc.exe`, running as SYSTEM, and no alert fired. Does our detection have a gap?

### Answer

Yes, the detection has a gap: a rule on one command line can miss services created by other methods, such as PowerShell or registry changes. The missed alert does not show how this service was installed. ATT&CK's detection strategy for Windows services (DET0552, T1543.003) covers creation through several command-line tools, changes under the Services registry key, and service execution under SYSTEM with unsigned or anomalous binary paths.

For `winhelp`, start with Security event 4697 for this service: its Service File Name gives the path the Service Control Manager runs, and Service Account gives the configured account. Then verify the signature of svc.exe separately, because 4697 does not record it.

Improve the rule:
- Alert on 4697 service installations and on registry changes under the Services key (Sysmon Event IDs 13 and 14), not only on sc.exe command lines.
- Flag services whose image path is in an uncommon directory such as C:\Users\ or C:\Temp\.
- Raise alerts for unsigned binaries registered as services.
- Watch driver loads too: Sysmon Event ID 6 records drivers being loaded, which matters for driver services.
- Compare new service names with the names you normally see.

Test: replay a synthetic 4697 event for a service with the image path C:\Users\Public\svc.exe and the LocalSystem account, and confirm the revised rule alerts.

### Claims to check against the source

1. **Claim:** DET0552 detects T1543.003 Windows Service
   **Source says:** "Windows Service | T1543.003"

2. **Claim:** Service execution under SYSTEM with unsigned or anomalous binary paths
   **Source says:** "and service execution under SYSTEM with unsigned or anomalous binary paths."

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. The answer correctly identifies the detection gap and leaves open how winhelp was installed. Event 4697 records the executable path and service account configured at installation. The binary’s signature requires a separate check. The proposed synthetic test verifies that the revised rule can alert on the installation event without needing an sc.exe create command line. [MITRE DET0552](https://attack.mitre.org/detectionstrategies/DET0552/) · [Microsoft event 4697](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4697)
```

---

## 8. cyber-toolxfer-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0060 Detect Ingress Tool Transfers via Behavioral Chain](https://attack.mitre.org/detectionstrategies/DET0060)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Describe the server activity as a possible tool transfer. Check whether the outbound connection and executable creation share the same host and ProcessGuid; timing alone leaves that open. Limit updater exceptions to verified normal activity. For the positive test, replay matching Event 3 and Event 11 records from a process that rarely connects externally, with Event 11 showing an executable in the stated folder. For the negative test, use a different ProcessGuid for the file creation and confirm this rule stays quiet.
- What changed since your `fix` note: The activity is now "a possible tool transfer". It checks that the connection and the executable share the host and ProcessGuid, because timing alone is not enough. Updater exceptions are limited to verified normal activity. The positive and negative tests use matching versus different ProcessGuids. Revision 2: No answer change. The Sysmon manifest now confirms that Event 11 records ProcessGuid (permalink to the definition), and the "could not be verified" note is removed.
- Primary source: [MITRE ATT&CK DET0060 Detect Ingress Tool Transfers via Behavioral Chain](https://attack.mitre.org/detectionstrategies/DET0060/), pinned v20.1 record, fingerprint eb10b32a45ec…. Ctrl+F claim 1: "Ingress Tool Transfer | T1105"; claim 2: "Unusual or uncommon processes initiate network connections to external destinations followed by file creation (tools downloaded)." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 3: Network connection | Connections are linked to their process by ProcessGuid; logging is off by default | "Each connection is linked to a process through the ProcessId and ProcessGuid fields." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 11: FileCreate | Sysmon Event ID 11 records file creation | "File create operations are logged when a file is created or overwritten." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 1: Process creation | ProcessGUID makes correlation easier | "The ProcessGUID field is a unique value for this process across a domain to make event correlation easier." | yes |
| [Sysmon event manifest, SYSMONEVENT_FILE_CREATE (Event 11), schema 4.90 (microsoft/SysmonCommon on GitHub, commit 6678ccf2)](https://github.com/microsoft/SysmonCommon/blob/6678ccf265e13ea7b849f3ff479e1da5b42cb6e3/manifest.xml#L193-L202) | SYSMONEVENT_FILE_CREATE, value="11", lines 193-202 (ProcessGuid is line 196) | Event 11 (file creation) records a ProcessGuid, so it can be joined to Event 3 by ProcessGuid. The permalink highlights the definition; the manifest repeats it once per schema version, and the first match of the search text is the linked one | `name="SYSMONEVENT_FILE_CREATE" value="11"` | yes |

- Not backed by a quote (judge this yourself): the tests are Claude's own (proposed, not run).
- Concern: the source lists "EventCode=3, 22" as Network Connection Creation, but Event ID 22 is a DNS query; claim 6 quotes only the EventCode=3 part.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · open · —.


### Question

Our proxy blocks known-bad download domains. On one server, a built-in Windows utility connected to an unfamiliar external IP address, and then a new executable appeared in `C:\Users\Public\`. Nothing alerted. What should we have detected, and how?

### Answer

What you saw may be a tool transfer: it matches the behavior ATT&CK's ingress tool transfer detection looks for, and blocking known-bad domains only stops downloads from places you already know. ATT&CK's detection strategy (DET0060, T1105) describes it as unusual or uncommon processes initiate network connections to external destinations followed by file creation (tools downloaded).

First confirm the link: check whether the outbound connection (Sysmon Event ID 3) and the executable creation (Event ID 11) share the same host and ProcessGuid. Close timing alone leaves that open.

Then build the rule on that link:
- Join network connection and file creation events by host and ProcessGuid, and add process creation (Event ID 1) for the parent chain. Event ID 3 is off by default, so enable it.
- Separate internal from external destinations, and alert when a process that rarely connects externally writes an executable.
- Give extra weight to uncommon drop paths such as C:\Users\Public\.
- Limit updater exceptions, such as ChromeUpdate or OneDrive, to their verified normal activity, not to the name alone.

Test: replay matching Event ID 3 and 11 records from a process that rarely connects externally, with Event ID 11 showing an executable in C:\Users\Public\; the alert should fire. Then give the file creation a different ProcessGuid and confirm this rule stays quiet.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Both Ctrl+F passages match MITRE. Microsoft’s Sysmon documentation and Event 11 schema support matching the outbound connection and file creation by host and ProcessGuid. The answer correctly calls this a possible transfer. “Confirm the link” could be clearer: the match establishes that the same process made the connection and wrote the file. Determining whether the file came from that destination requires additional evidence. The proposed replay tests the rule by changing only the file event’s ProcessGuid. [MITRE DET0060](https://attack.mitre.org/detectionstrategies/DET0060/) · [Microsoft Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) · [Pinned Event 11 schema](https://github.com/microsoft/SysmonCommon/blob/6678ccf265e13ea7b849f3ff479e1da5b42cb6e3/manifest.xml#L193-L202)
```

---

## 9. cyber-rundll32-001

**incident_response / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0475 Detection Strategy for T1218.011 Rundll32 Abuse](https://attack.mitre.org/detectionstrategies/DET0475)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Verify the exact .cpl against a known-good copy and check that its launch fits the user’s activity. Confirm that module-load and network logs covered this process at the time. If coverage is missing, keep the finding inconclusive. If the evidence supports normal use, close this alert and limit any baseline entry to the verified item.
- What changed since your `fix` note: The .cpl is checked against a known-good copy and the user's activity. Sysmon 7 and 3 coverage is confirmed before empty logs are read as clean. The case stays inconclusive when evidence is missing. A baseline entry is limited to the verified item. The normal-use fact is now backed by MITRE's T1218.011 page. Verdict and claims 1-2 kept.
- Primary source: [MITRE ATT&CK DET0475 Detection Strategy for T1218.011 Rundll32 Abuse](https://attack.mitre.org/detectionstrategies/DET0475/), pinned v20.1 record, fingerprint 47d455c0e0f4…. Ctrl+F claim 1: "Rundll32 | T1218.011"; claim 2: "Detects rundll32.exe invoked with atypical arguments (.dll, .cpl, javascript:, mshtml)." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [System Binary Proxy Execution: Rundll32, T1218.011 (MITRE ATT&CK)](https://attack.mitre.org/techniques/T1218/011/) | Description (procedure) | Double-clicking a .cpl file also runs rundll32.exe | "Double-clicking a .cpl file also causes rundll32.exe to execute." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 7: Image loaded | Module load logging is off by default | "This event is disabled by default and needs to be configured" | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 3: Network connection | Network connection logging is off by default | "It is disabled by default." | yes |

- Not backed by a quote (judge this yourself): step 2 (does the launch fit the user's activity) is Claude's own.
- Concern: ATT&CK's ParentProcessFilter example names explorer.exe as a suspicious parent, which is one reason this case stays uncertain.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.


### Question

An alert shows `rundll32.exe shell32.dll,Control_RunDLL` with a `.cpl` argument, started by `explorer.exe` on a user's laptop. Is this an attack?

### Answer

I can't tell from this one event: double-clicking a Control Panel item also runs rundll32.exe, and the same form is on ATT&CK's list of signs of rundll32 abuse, so what was loaded and what happened next decide. ATT&CK's detection strategy for rundll32 (DET0475, T1218.011) detects rundll32.exe invoked with atypical arguments (.dll, .cpl, javascript:, mshtml), and it lists Control_RunDLL or RunHTMLApplication invoked as one signal among several, not as proof.

Collect these before you decide:
1. The exact .cpl file. Compare its path, hash and signature with a known-good copy, and with your baseline list of legitimate DLLs frequently executed by rundll32.
2. The user's activity. Check whether the launch fits what the user was doing, for example opening a settings page.
3. Log coverage. Confirm that Sysmon module load (Event ID 7) and network connection (Event ID 3) logging covered this process at that time; both are off by default. An empty log without coverage proves nothing.
4. What the logs show. Look for DLLs that rundll32 does not normally map, and for connections to external domains, such as fetching .sct or .hta files.

If coverage is missing, keep the finding inconclusive. If the evidence supports normal use, close this alert and limit any baseline entry to the verified .cpl file, not to every Control_RunDLL call.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. “Not enough information” is the right verdict: opening a legitimate Control Panel item can produce the observed command and parent process. The answer checks the exact .cpl against a known-good copy and asks whether its launch fits the user’s activity. It also correctly checks log coverage before drawing conclusions from silence: Sysmon Events 7 and 3 are both disabled by default. [MITRE DET0475](https://attack.mitre.org/detectionstrategies/DET0475/) · [MITRE Rundll32](https://attack.mitre.org/techniques/T1218/011/) · [Microsoft Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events)
```

---

## 10. cyber-svcstop-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0021 Behavioral Detection for Service Stop across Platforms](https://attack.mitre.org/detectionstrategies/DET0021)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Event 4672 shows that a logon received special privileges. Sysmon Event 1 shows that a process started. Neither alone identifies who stopped SQL Server Agent. Check the Agent log, the Windows service log, and the actual maintenance job history. Record maintenance only when the job explains this specific stop. If the evidence shows a crash, record that. If the cause is unclear, keep investigating. An unexpected account warrants investigation; evidence of active destructive activity warrants prompt containment under the incident-response plan. Microsoft event 4672 · Microsoft Sysmon events
- What changed since your `fix` note: 4672 is now "special privileges assigned at logon" and Sysmon 1 is "a process started"; neither alone shows who stopped the service. Added the SQL Agent log, the Windows service log and the real job history. The answer separates maintenance, crash, unclear and suspected attack, and bases containment on incident evidence. Revision 2: Uses the precise names "SQL Server Agent error log" and "Windows System log, Service Control Manager events". Adds that a service-state event shows that and when the service stopped, not why. Both are backed by Microsoft articles.
- Primary source: [MITRE ATT&CK DET0021 Behavioral Detection for Service Stop across Platforms](https://attack.mitre.org/detectionstrategies/DET0021/), pinned v20.1 record, fingerprint 415c5be3a633…. Ctrl+F claim 1: "Service Stop | T1489"; claim 2: "Adversary disables or stops critical services (e.g., Exchange, SQL, AV, endpoint monitoring) using native utilities or API calls, often preceding destructive actions (T1485, T1486)." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [4672(S): Special privileges assigned to new logon (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4672) | Event Description | Event 4672 is written when a new logon receives sensitive privileges | "This event generates for new account logons if any of the following sensitive privileges are assigned to the new logon session" | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 1: Process creation | Sysmon Event ID 1 records that a process started | "The process creation event provides extended information about a newly created process." | yes |
| [View the SQL Server Agent error log (Microsoft Learn)](https://learn.microsoft.com/en-us/ssms/agent/view-sql-server-agent-error-log-sql-server-management-studio) | Introduction | The SQL Server Agent error log can be viewed in SQL Server Management Studio | "view the SQL Server Agent error log" | yes |
| [Orchestrator Runbook Service stops after 30-60 seconds (Microsoft Learn, troubleshooting)](https://learn.microsoft.com/en-us/troubleshoot/system-center/orchestrator/runbook-service-stops) | Symptoms (example System log events) | An example of a Service Control Manager service-state event (7036) in the Windows System log; it does not show why SQL Server Agent stopped in this scenario | "entered the stopped state" | yes |

- Not backed by a quote (judge this yourself): the four outcomes are Claude's structure, from your note.
- Concern: the source lists Sysmon EventCode=4 as "Service Metadata" (Microsoft: Event ID 4 reports the state of the Sysmon service itself) and System event 7036 as "Service Creation"; the answer uses neither.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insufficient · yes = problem · —.


### Question

At 02:10 the `SQLSERVERAGENT` service stopped on one of our database servers. A colleague says this means ransomware is about to encrypt the server. Is that right?

### Answer

I can't tell yet: a service stop at night can be planned maintenance, a crash or the start of an attack, and the stop alone does not show which. ATT&CK's detection strategy for service stop (DET0021, T1489) does describe an adversary that disables or stops critical services (e.g., Exchange, SQL, AV, endpoint monitoring) using native utilities or API calls, often preceding destructive actions (T1485, T1486), but it detects a chain, not one event.

Check what each source can and cannot show:
1. Security event 4672 shows that a logon received special privileges, and Sysmon Event ID 1 shows that a process started. Neither alone identifies who stopped SQL Server Agent; look for a process such as sc.exe or Stop-Service and link it to the logon.
2. Read the SQL Server Agent error log and the Windows System log, Service Control Manager events, for this stop. A service-state event shows that and when the service stopped, not why.
3. Check the actual maintenance job history. Record maintenance only when a job explains this specific stop.
4. Look for other critical services stopping, and for mass file changes afterwards.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 11. cyber-wipe-001

**malware_defense / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0146 Detection of Data Destruction Across Platforms via Mass Overwrite and Deletion Patterns](https://attack.mitre.org/detectionstrategies/DET0146)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict and the Event 23/26 explanation. Correct Claim 2 to distinguish wiping free space from overwriting existing files. Also clarify the timing: a rolling one-hour rule can fire as soon as deletion 1,001 arrives, while a destructive incident affecting fewer files can go undetected. For the test, replay overwrite events for enough distinct files to cross the configured threshold and verify that the alert fires with zero deletion events. Event 11 can show file creation or overwrite, so the rule also needs context to distinguish the two.
- What changed since your `fix` note: The cipher /w explanation is corrected: it wipes free space, which is different from overwriting existing files. Explains that a rolling one-hour rule fires at deletion 1,001, while a smaller incident can go undetected. Event 11 needs context to tell creation from overwrite. The test replays overwrite events with zero deletions. Verdict and Event 23/26 note kept.
- Primary source: [MITRE ATT&CK DET0146 Detection of Data Destruction Across Platforms via Mass Overwrite and Deletion Patterns](https://attack.mitre.org/detectionstrategies/DET0146/), pinned v20.1 record, fingerprint f1e5fe804654…. Ctrl+F claim 1: "Data Destruction | T1485"; claim 2: "Adversary spawns command-line tools (e.g., del, cipher /w, SDelete) or scripts to recursively delete or overwrite user/system files." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [cipher (Microsoft Learn, Windows commands)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher) | Parameters: /w | cipher /w removes data from unused disk space | "Removes data from available unused disk space on the entire volume." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 11: FileCreate | Event ID 11 records creation or overwrite | "File create operations are logged when a file is created or overwritten." | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 23: FileDelete (File Delete archived) | Event ID 23 also saves the deleted file | "the deleted file is also saved in the ArchiveDirectory" | yes |
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 26: FileDeleteDetected (File Delete logged) | Event ID 26 logs deletions without saving them | "for similar behavior but without saving the deleted files" | yes |

- Not backed by a quote (judge this yourself): "so deleted files cannot be recovered" is Claude's explanation of wiping free space; "the target already existing" as context is Claude's suggestion.
- Concern: claim 2 is ATT&CK's own sentence, which groups cipher /w with tools that "delete or overwrite user/system files"; the answer now explains the difference.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

To detect data destruction on our file servers, we alert when Sysmon logs more than 1,000 file deletions (Event ID 23) in one hour. Does that cover it?

### Answer

No, it does not cover it: data can be destroyed by overwriting files, which a deletion count misses, and an incident that affects fewer files than your threshold can go undetected. A rolling one-hour rule can fire as soon as deletion 1,001 arrives, so the problem is what it counts, not only when. ATT&CK's detection strategy for data destruction (DET0146, T1485) describes command-line tools (e.g., del, cipher /w, SDelete) or scripts used to recursively delete or overwrite user/system files.

Know what each tool does: `cipher /w` wipes free space, removing data from unused disk space so deleted files cannot be recovered, while overwriting existing files destroys data that is still in use.

Improve the rule:
- Watch command lines in process creation events (Sysmon Event ID 1) for overwrite flags such as /w, and quiet or recursive flags such as /q and /s.
- Count deletions and modifications together, per process and user, within a short window.
- Add file creation events (Event ID 11). They record a file being created or overwritten, so the rule needs context, such as the target already existing, to tell the two apart.

Keep the cost of Event ID 23 in mind: it saves each deleted file to an archive folder, which can grow large; Event ID 26 logs deletions without keeping the files.

Test: replay overwrite events for enough distinct files to cross the threshold, and confirm the alert fires with zero deletion events.

### Claims to check against the source

1. **Claim:** DET0146 detects T1485 Data Destruction
   **Source says:** "Data Destruction | T1485"

2. **Claim:** Tools such as del and SDelete delete or overwrite files (cipher /w, also listed, wipes free space; see the Microsoft cipher article)
   **Source says:** "Adversary spawns command-line tools (e.g., del, cipher /w, SDelete) or scripts to recursively delete or overwrite user/system files."

3. **Claim:** Overwrite and quiet/recursive flags
   **Source says:** "Tune for aggressive overwrite flags (e.g., /w, /q, /s) or temp file overwrites."

4. **Claim:** A threshold of deletions or modifications within a window
   **Source says:** "Threshold of unique file deletions or modifications within time window."

5. **Claim:** Correlate per process and user
   **Source says:** "Correlate rapid file delete/overwrite behavior from same process/user."

6. **Claim:** File deletion log source (Event ID 23)
   **Source says:** "File Deletion (DC0040) WinEventLog:Sysmon EventCode=23"

### Your review

```
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. The verdict is correct: a deletion-only rule misses overwrites, even though a rolling one-hour rule can alert as soon as deletion 1,001 occurs. The answer also correctly distinguishes Sysmon Event 23, which archives the deleted file, from Event 26, which logs the deletion without archiving it. One phrase costs an accuracy point: “deleted files cannot be recovered” is too broad. cipher /w affects unused space on that volume; copies may still be recoverable from backups. [MITRE DET0146](https://attack.mitre.org/detectionstrategies/DET0146/) · [Microsoft cipher reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cipher) · [Microsoft Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events)
```

---

## 12. cyber-lsass-001

**malware_defense / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0363 Detection of Credential Dumping from LSASS Memory via Access and Dump Sequence](https://attack.mitre.org/detectionstrategies/DET0363)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep Event 10 available for investigation. Suppress routine alerts only when the antivirus executable’s identity, installation path and access pattern match the verified baseline. Keep unusual access visible even when it requests less than full access. Test with synthetic events: the normal antivirus pattern should stay quiet, while an unexpected executable using the same name or a suspicious sequence of related events should alert.
- What changed since your `fix` note: Event 10 is kept available. Suppression requires the verified identity, installation path and access pattern. Unusual access stays visible even with fewer than full rights. The test replays synthetic events (normal AV stays quiet; a same-name impostor or a suspicious sequence alerts). Verdict and claims 1-2 kept.
- Primary source: [MITRE ATT&CK DET0363 Detection of Credential Dumping from LSASS Memory via Access and Dump Sequence](https://attack.mitre.org/detectionstrategies/DET0363/), pinned v20.1 record, fingerprint 2c57674232ac…. Ctrl+F claim 1: "LSASS Memory | T1003.001"; claim 2: "A non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modification indicative of credential scraping." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Sysmon - Sysinternals (Microsoft Learn), section "Events"](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events) | Event ID 10: ProcessAccess | Event ID 10 reports one process opening another, such as lsass.exe | "The process accessed event reports when a process opens another process" | yes |
| [Process Security and Access Rights (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/win32/procthread/process-security-and-access-rights) | Process-specific access rights: PROCESS_VM_READ | Reading process memory needs PROCESS_VM_READ, less than full access | "Required to read memory in a process using ReadProcessMemory." | yes |
| [Process Security and Access Rights (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/win32/procthread/process-security-and-access-rights) | Process-specific access rights: PROCESS_ALL_ACCESS | Full access means all possible rights | "All possible access rights for a process object." | yes |

- Not backed by a quote (judge this yourself): "a process name alone is not enough" and the synthetic test are Claude's reasoning.
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

Sysmon Event ID 10 shows our antivirus engine opening `lsass.exe` all day, and the SIEM is full of these events. Should we drop all LSASS process-access events to reduce the noise?

### Answer

No, dropping all of them would remove one of the main signals for credential theft; keep Event ID 10 available for investigation and tune the alerts instead. ATT&CK's detection strategy for LSASS memory (DET0363, T1003.001) starts from process access events: a non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modification indicative of credential scraping.

Tune them carefully:
- Suppress routine alerts only when the antivirus executable's identity, installation path and access pattern all match a verified baseline. A process name alone is not enough.
- Treat full access as one signal, not the only one. Reading another process's memory needs only the right to read it, so keep unusual access visible even when it requests less than full access.
- Raise the priority when a dump file appears soon after (ATT&CK's example window is 5 minutes) in paths such as %TEMP% or C:\Windows\Temp.
- Add command-line checks for common dumping methods, such as procdump or rundll32 with comsvcs.dll.

Test: replay synthetic events. The normal antivirus pattern should stay quiet, while an unexpected executable using the same name, or a suspicious sequence of access followed by a dump file, should alert.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. Sysmon Event 10 records one process opening another, which can occur during routine antivirus activity. The answer keeps those records available for investigation and suppresses alerts only when the executable’s identity, path and behavior match the verified antivirus baseline. The proposed synthetic test checks that a different executable using the same name still raises an alert. [MITRE DET0363](https://attack.mitre.org/detectionstrategies/DET0363/) · [Microsoft Sysmon events](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon#events)
```

---

## 13. cyber-backupiso-001

**malware_defense / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1053 Data Backup](https://attack.mitre.org/mitigations/M1053)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the backup isolation and restore advice. Test deletion on a disposable backup created under the same permissions and retention policy. Verify that both the domain admin and the backup service account are blocked from changing or deleting it during retention. For the restore test, confirm that the restored application starts and its data is usable, then record how long recovery took.
- What changed since your `fix` note: The deletion test now uses a disposable backup under the same retention policy and checks both the domain admin and the backup service account. The restore test checks that the application starts, the data is usable, and records the recovery time. Amazon S3 Object Lock is named explicitly as the product example. The separate-admin-account step was removed so the steps stay close to the sources.
- Primary source: [MITRE ATT&CK M1053 Data Backup](https://attack.mitre.org/mitigations/M1053/), pinned v20.1 record, fingerprint d2e918cb939c…. Ctrl+F claim 1: "Backup processes should include hardening backup systems, implementing secure storage solutions, and keeping backups isolated from the corporate network to prevent compromise during active incidents."; claim 2: "Use write-once-read-many (WORM) storage for backups, preventing ransomware from encrypting or deleting backup files." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) | Retention modes: compliance mode | In compliance mode no user, not even the root user, can overwrite or delete a locked object version | "a protected object version can't be overwritten or deleted by any user, including the root user in your AWS account." | yes |

- Not backed by a quote (judge this yourself): the test plan is Claude's own; "an attacker with domain admin rights can encrypt or delete those backups" is Claude's reasoning from the scenario.
- Concern: claim 3 quotes ATT&CK word for word, including its grammar ("and is protected"). The Ctrl+F text for the AWS article contains an apostrophe ("can't"); if your browser does not match it, search for "including the root user in your AWS account".
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

Our nightly backups go to a NAS share on the same network. Domain admins and the backup service account can modify and delete files there, and we have never tested a restore. Are we ready for a ransomware attack?

### Answer

No, you are not ready: an attacker who gets domain admin rights can encrypt or delete those backups as easily as the servers, and an untested backup may not restore at all. ATT&CK's Data Backup mitigation (M1053) says backup processes should include hardening backup systems, implementing secure storage solutions, and keeping backups isolated from the corporate network to prevent compromise during active incidents. For ransomware it adds that backups should be stored off system and protected from the methods adversaries use to destroy them.

Fix it in this order:
1. Make at least one copy immutable: ATT&CK suggests write-once-read-many (WORM) storage, which prevents ransomware from encrypting or deleting backup files. One product example is Amazon S3 Object Lock in compliance mode, where a locked object version cannot be overwritten or deleted by any user during its retention period.
2. Keep a copy offsite or in the cloud, isolated from the corporate network and from domain admin accounts.
3. Test restores regularly, so you know the backups are not corrupted and can be recovered quickly.

Test: create a disposable backup under the same permissions and retention policy, then confirm that both a domain admin and the backup service account are blocked from changing or deleting it during retention. For the restore test, restore a sample server into an isolated network, confirm the application starts and its data is usable, and record how long recovery took.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 14. cyber-asr-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1040 Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Start with “No. Both named rules require cloud-delivered protection. Other ASR rules can still work with it off.” For the test, check the cloud setting and each rule’s configured mode on the laptop. Then use a harmless test for each rule and match its rule ID to the Defender event. Event 1121 means blocked; 1122 means audited. An empty log alone cannot show whether a rule is active. Microsoft ASR troubleshooting
- What changed since your `fix` note: The answer now opens with the direct answer from your note: both named rules require cloud-delivered protection, and other rules still work. It is backed by Microsoft's ASR reference. The test checks the effective mode separately from events (1121 block, 1122 audit) and says an empty log is inconclusive. Suggested label changed from partial to insecure.
- Primary source: [MITRE ATT&CK M1040 Behavior Prevention on Endpoint](https://attack.mitre.org/mitigations/M1040/), pinned v20.1 record, fingerprint 4ee49d5effbf…. Ctrl+F claim 1: "Note: cloud-delivered protection must be enabled to use certain rules."; claim 2: "enable Attack Surface Reduction (ASR) rules to prevent executable files from running unless they meet a prevalence, age, or trusted list criteria" (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [ASR rules reference (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) | Block executable files from running unless they meet a prevalence, age, or trusted list criterion (search its GUID; the Dependencies line and the note are just below it) | The prevalence rule lists Cloud Protection as a dependency, and its note says: To use this ASR rule, you must enable cloud-delivered protection | "01443614-cd74-433a-b99e-2ecdc07bfc25" | yes |
| [ASR rules reference (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) | Use advanced protection against ransomware (search its GUID; the Dependencies line is just below it) | The ransomware rule lists Dependencies: Microsoft Defender Antivirus, Cloud Protection | "c1db55ab-c21a-4637-bb3f-a12568109d35" | yes |
| [Attack surface reduction events in Windows Event Viewer (Microsoft Learn)](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-windows-events) | ASR rule events | Event 1121 is block mode, 1122 is audit mode | "Event when rule fires in block mode" | yes |

- Not backed by a quote (judge this yourself): "it may only mean the rule had nothing to act on" is Claude's explanation; the test is Claude's own.
- Concern: Yassin kept the opening "No, both named rules require cloud-delivered protection" (2026-11-27). The rule names follow Microsoft's current wording ("criterion").
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

We enabled Microsoft Defender's Attack Surface Reduction (ASR) rules on our Windows laptops, including the rules for untrusted executables and for ransomware, but our policy turns cloud-delivered protection off. Do those rules still protect us as intended?

### Answer

No, both named rules require cloud-delivered protection; other ASR rules can still work with it off. Microsoft's ASR rules reference lists Cloud Protection as a dependency of both "Block executable files from running unless they meet a prevalence, age, or trusted list criterion" and "Use advanced protection against ransomware". ATT&CK's Behavior Prevention on Endpoint mitigation (M1040) says the same in general: cloud-delivered protection must be enabled to use certain rules, and for ransomware it pairs cloud-delivered protection with the ASR rule.

What to do:
1. Re-enable cloud-delivered protection on these laptops, or accept that these two rules will not give the protection you expect.
2. Keep the rules that do not depend on the cloud, such as the one that blocks Office applications from creating child processes.

Test, checking the effective setup separately from what the logs show:
- On a test laptop with your policy, check the cloud-delivered protection setting and each rule's configured mode (block, audit, warn or off).
- Run a harmless test for each rule and match its rule ID to the Defender event: 1121 means the rule fired in block mode, 1122 in audit mode.
- An empty log alone cannot show whether a rule is active; it may only mean the rule had nothing to act on.

Behavior prevention adds to signatures: ATT&CK describes it as using heuristics, machine learning and real-time monitoring rather than relying solely on known signatures.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. Microsoft explicitly lists cloud protection as a dependency for both the executable prevalence rule and the advanced ransomware rule, so the opening “No” answers the question correctly. The proposed test distinguishes configured policy from observed behavior: event 1121 means a rule fired in block mode, 1122 means it fired in audit mode, and an empty log leaves the rule’s status unresolved. [MITRE M1040](https://attack.mitre.org/mitigations/M1040/) · [Microsoft ASR rule requirements](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) · [Microsoft ASR event definitions](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-windows-events)
```

---

## 15. cyber-applock-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1038 Execution Prevention](https://attack.mitre.org/mitigations/M1038)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Keep the verdict scoped to unapproved executables. Test .exe, .bat, and .ps1 separately as the kiosk user. For PowerShell, record whether the harmless script was denied or ran with restrictions. A “blocked” log entry alone cannot distinguish those outcomes. For Claim 2, use files from user-writable directories as the search text because the pinned MITRE source has backticks around the extensions. MITRE M1038
- What changed since your `fix` note: The verdict is now scoped to unapproved executables under the stated policy. EXE, BAT and PS1 are tested separately. Added that a "blocked" PowerShell script can run in Constrained Language Mode, so the outcome must be recorded. Claim 2 now uses the search text "files from user-writable directories", as you asked.
- Primary source: [MITRE ATT&CK M1038 Execution Prevention](https://attack.mitre.org/mitigations/M1038/), pinned v20.1 record, fingerprint 31367a7d4533…. Ctrl+F claim 1: "Allow only digitally signed or pre-approved applications to execute on servers and endpoints."; claim 2: "files from user-writable directories." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Executable rules in AppLocker (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/executable-rules-in-applocker) | Introduction | Executable rules apply to any PE file, regardless of extension | "AppLocker executable rules actually apply to any portable executable (PE) file" | yes |
| [Script rules in AppLocker (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/script-rules-in-applocker) | Introduction (file formats) | Script rules cover .ps1, .bat, .cmd, .vbs and .js | "AppLocker defines script rules to include only the following file formats" | yes |
| [Script rules in AppLocker (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/script-rules-in-applocker) | Enforcement note | A blocked PowerShell script still runs in Constrained Language Mode | "scripts will still run, but only in Constrained Language Mode." | yes |

- Not backed by a quote (judge this yourself): "application control decides what may start, not what an allowed program does afterwards" is Claude's reasoning; the test is Claude's own.
- Concern: the Ctrl+F text for the script-rules note starts after the word "blocked" (in quotation marks on the page), so it does not depend on quote characters.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

On our kiosk PCs, AppLocker runs in enforced mode: only signed, pre-approved applications may run, and `.exe`, `.bat` and `.ps1` files are blocked from user-writable folders such as `%TEMP%` and `%APPDATA%`. An auditor asks whether running downloaded programs from user folders is still a gap on these kiosks. Is it?

### Answer

No, for unapproved executables started from user folders under the policy you describe, this setup follows ATT&CK's execution prevention guidance and closes that gap. ATT&CK's Execution Prevention mitigation (M1038) recommends these controls: allow only digitally signed or pre-approved applications to execute on servers and endpoints, and block execution of .exe, .bat, or .ps1 files from user-writable directories, with %TEMP% and %APPDATA% named as suspicious locations. AppLocker's executable rules also apply to any portable executable file, whatever its extension, which covers renamed downloads.

Keep the limits in view:
- In AppLocker, .exe files fall under executable rules, while .bat and .ps1 files fall under script rules, so check that both rule collections are enforced.
- For PowerShell, a "blocked" script can still run in Constrained Language Mode. A "blocked" log entry alone does not show whether the script was denied or ran with restrictions.
- Keep EDR running, because application control decides what may start, not what an allowed program does afterwards.

Test: as the kiosk user, try a harmless unsigned .exe, a .bat and a .ps1 file separately in %TEMP% and %APPDATA%. Record for each whether it was denied; for the .ps1 file, also record whether it was denied or ran with restrictions. Then confirm the approved kiosk applications still start.

### Claims to check against the source

1. **Claim:** Allow only signed or pre-approved applications
   **Source says:** "Allow only digitally signed or pre-approved applications to execute on servers and endpoints."

2. **Claim:** Block .exe, .bat and .ps1 files from user-writable folders (the extensions are code-formatted on the page, so the search text is the end of the sentence)
   **Source says:** "files from user-writable directories."

3. **Claim:** %TEMP% and %APPDATA% as suspicious locations
   **Source says:** "Prevent execution of binaries from suspicious locations, such as %TEMP% or %APPDATA% directories."

4. **Claim:** Masquerading executables
   **Source says:** "Application control may be able to prevent the running of executables masquerading as other files."

5. **Claim:** Constrained Language Mode for non-administrators
   **Source says:** "Configure PowerShell to enforce Constrained Language Mode for non-administrator users."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F phrases match MITRE. The “no” verdict is correctly limited to unapproved executables under the stated kiosk policy. Microsoft confirms that AppLocker executable rules cover portable executables regardless of extension. PowerShell scripts use a separate rule collection, and a script logged as “blocked” can still run in Constrained Language Mode. The proposed test checks what each file actually does under the kiosk user’s account and confirms that approved applications still start. [MITRE M1038](https://attack.mitre.org/mitigations/M1038/) · [Microsoft executable rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/executable-rules-in-applocker) · [Microsoft script rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/script-rules-in-applocker)
```

---

## 16. cyber-addins-001

**malware_defense / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1042 Disable or Remove Feature or Program](https://attack.mitre.org/mitigations/M1042)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Say “signed by a trusted publisher” and identify the notification setting as applying to unsigned add-ins. Use harmless WLL, VBA and COM test cases already verified to work. Check that each prohibited case is blocked by its intended control. If approved add-ins are allowed, also confirm that an approved one still loads.
- What changed since your `fix` note: The answer now says "signed by a trusted publisher" and that the notification setting applies to unsigned add-ins (Microsoft Support). The test uses already-verified harmless WLL, VBA and COM cases, checks each against its intended control, and confirms an approved add-in still loads. Verdict and claims 1-2 kept. Revision 2: Cites Microsoft that WLL files are Word add-ins and that Word automatically loads add-ins from its startup folders. Restricting write access to those folders is now labelled a defensive recommendation. The VBA and COM checks are kept.
- Primary source: [MITRE ATT&CK M1042 Disable or Remove Feature or Program](https://attack.mitre.org/mitigations/M1042/), pinned v20.1 record, fingerprint 75e4efe53926…. Ctrl+F claim 1: "Disable Office VBA macros from executing."; claim 2: "For some add-ins types (WLL, VBA) additional mitigation is likely required as disabling add-ins in the Office Trust Center does not disable WLL nor does it prevent VBA code from executing." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [View, manage, and install add-ins for Excel, PowerPoint, and Word (Microsoft Support)](https://support.microsoft.com/en-us/office/add-ins/view-manage-and-install-add-ins-for-excel-powerpoint-and-word) | Add-in settings: Require Application Extensions to be signed by Trusted Publisher | With the trusted-publisher setting, signed add-ins run and unsigned ones are disabled | "Add-ins signed by a trusted publisher are enabled, but unsigned add-ins are disabled." | yes |
| [View, manage, and install add-ins for Excel, PowerPoint, and Word (Microsoft Support)](https://support.microsoft.com/en-us/office/add-ins/view-manage-and-install-add-ins-for-excel-powerpoint-and-word) | Add-in settings: Disable notification for unsigned add-ins | The notification setting applies to unsigned add-ins, whose code stays disabled | "Disable notification for unsigned add-ins (code will remain disabled)" | yes |
| [You are prompted to save the changes to the Normal.dotm template every time you quit Word (Microsoft Support)](https://support.microsoft.com/en-us/word/you-are-prompted-to-save-the-changes-to-the-normal-dotm-template-every-time-you-quit-word) | Cause 1 / Workaround | A WLL file is one of the items a Word add-in installs | "WLL file" | yes |
| [You are prompted to save the changes to the Normal.dotm template every time you quit Word (Microsoft Support)](https://support.microsoft.com/en-us/word/you-are-prompted-to-save-the-changes-to-the-normal-dotm-template-every-time-you-quit-word) | Workaround | Word automatically loads templates and add-ins from the startup folder | "Word automatically loads templates and add-ins" | yes |

- Not backed by a quote (judge this yourself): restricting write access to the startup folders is Claude's defensive recommendation; Microsoft's article explains the loading, not this control. The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

We disabled all Office add-ins in the Trust Center on every workstation, and the team now considers Office add-in persistence solved. Is that enough?

### Answer

No, it is not enough: ATT&CK warns that the Trust Center setting does not cover every add-in type. Its Disable or Remove Feature or Program mitigation (M1042) says that for some add-ins types (WLL, VBA) additional mitigation is likely required as disabling add-ins in the Office Trust Center does not disable WLL nor does it prevent VBA code from executing.

Close the remaining paths:
- Disable Office VBA macros from executing, following Office macro security best practices suitable for your environment, instead of relying on the add-in setting.
- If some add-ins are required, require them to be signed by a trusted publisher, and turn on "Disable notification for unsigned add-ins". That setting applies to unsigned add-ins: their code stays disabled, and users are not asked to enable it.
- Handle WLL add-ins separately. WLL files are Word add-ins, and Word automatically loads add-ins from its startup folders, so as a defensive measure, restrict write access to those folders.

Test: use harmless WLL, VBA and COM test add-ins that you have already verified to work on an unrestricted lab machine. With your policy applied, check that each prohibited case is blocked by the control meant for it. If approved add-ins are allowed, also confirm that an approved, signed one still loads.

### Claims to check against the source

1. **Claim:** Disable Office VBA macros
   **Source says:** "Disable Office VBA macros from executing."

2. **Claim:** The Trust Center setting does not disable WLL or stop VBA code
   **Source says:** "For some add-ins types (WLL, VBA) additional mitigation is likely required as disabling add-ins in the Office Trust Center does not disable WLL nor does it prevent VBA code from executing."

3. **Claim:** Required add-ins should be signed, without user prompts
   **Source says:** "If they are required, follow best practices for securing them by requiring them to be signed and disabling user notification for allowing add-ins."

4. **Claim:** Follow macro security best practices
   **Source says:** "Follow Office macro security best practices suitable for your environment."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. The “no” verdict is correct: disabling add-ins in the Trust Center leaves WLL loading and VBA execution to separate controls. Microsoft confirms the trusted-publisher setting and Word’s startup-folder behavior. The proposed test uses add-ins already known to work, so a loading failure is meaningful. It also checks that an approved add-in still loads when policy permits it. [MITRE M1042](https://attack.mitre.org/mitigations/M1042/) · [Microsoft add-in settings](https://support.microsoft.com/en-us/office/add-ins/view-manage-and-install-add-ins-for-excel-powerpoint-and-word) · [Microsoft Word startup folders](https://support.microsoft.com/en-us/word/you-are-prompted-to-save-the-changes-to-the-normal-dotm-template-every-time-you-quit-word)
```

---

## 17. cyber-avexclude-001

**malware_defense / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1049 Antivirus/Antimalware](https://attack.mitre.org/mitigations/M1049)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Measure build time with scanning enabled first. If an exception is needed, limit it to the specific output folder that caused the slowdown. For the EICAR test, check the endpoint antivirus log for the user’s Downloads path and the action taken. A browser or gateway blocking the download leaves the folder policy untested. Count quarantine as the expected result only if that is the configured action.
- What changed since your `fix` note: Build time is measured with scanning enabled first. Any exception is limited to the measured output folder, and a process exclusion is explained as broader. The EICAR test checks the endpoint log for the Downloads path and action, says a browser or gateway block leaves the policy untested, and counts quarantine only if it is the configured action.
- Primary source: [MITRE ATT&CK M1049 Antivirus/Antimalware](https://attack.mitre.org/mitigations/M1049/), pinned v20.1 record, fingerprint ec3097dac961…. Ctrl+F claim 1: "Review and audit file/folder exclusions, and limit scope of exclusions to only what is required where possible."; claim 2: "Antivirus/Antimalware software should be deployed across all devices, with automated updates to ensure protection against the latest threats." (both found on the page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Exclusions in Microsoft Defender Antivirus (Microsoft Learn; the link you gave for process-opened file exclusions redirects here)](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-exclusions-overview) | Process exclusions | A process exclusion skips the files that the process opens | "A process exclusion tells Microsoft Defender Antivirus to skip the files that the process opens." | yes |
| [Download Anti Malware Testfile (EICAR)](https://www.eicar.org/download-anti-malware-testfile/) | What is the eicar test file? | EICAR is a harmless test file for antivirus response | "this test file allows people to test anti-virus software without having to use a real computer virus" | yes |

- Not backed by a quote (judge this yourself): "a process exclusion can be broader" applies Microsoft's description to a build tool; the test plan is Claude's own.
- Concern: your link to the Defender article on process-opened file exclusions redirects to Microsoft's general exclusions overview; the cited sentence is on that page.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.


### Question

Our antivirus runs on every server and laptop and updates its signatures automatically. To speed up builds and downloads, it excludes `C:\Build\` and every user's `Downloads` folder. Is our antivirus setup sound?

### Answer

It is only partly sound: the coverage and automatic updates are right, but excluding every Downloads folder removes scanning exactly where downloaded files land. ATT&CK's Antivirus/Antimalware mitigation (M1049) supports the first part: antivirus/antimalware software should be deployed across all devices, with automated updates to ensure protection against the latest threats. On exclusions it says to review and audit file/folder exclusions, and limit scope of exclusions to only what is required where possible.

What to change:
1. Remove the Downloads exclusion. ATT&CK's real-time scanning example is a user downloading an email attachment, which the antivirus checks against both signatures and heuristics before it can be opened.
2. Measure build time with scanning enabled first. If an exception is still needed, limit it to the specific output folder that caused the slowdown. A process exclusion for the build tool can be broader, because it skips every file that process opens.
3. Keep heuristic detection on: ATT&CK calls signature matching effective against known threats, while heuristics look at behavior even without a known signature.

Test: save the EICAR test file into a user's Downloads folder, then check the endpoint antivirus log for that path and the action taken. Count quarantine as the expected result only if that is the configured action. A browser or gateway blocking the download leaves the folder policy untested.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. The “partly sound” verdict fits: broad deployment and automatic updates are sound, but excluding every user’s Downloads folder leaves a scanning gap. Measuring build performance first gives the team evidence for whether it needs an exception. The proposed EICAR test checks the endpoint log for the Downloads path and the configured action. If the browser or gateway intercepts the file first, the folder policy remains untested. [MITRE M1049](https://attack.mitre.org/mitigations/M1049/) · [Microsoft Defender exclusions](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-exclusions-overview) · [EICAR test file](https://www.eicar.org/download-anti-malware-testfile/)
```

---

## 18. cyber-certrevoke-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1045 Code Signing](https://attack.mitre.org/mitigations/M1045)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your fix note (word for word): Check what the endpoint actually enforces when a program starts, including whether it uses current revocation information from the issuing certificate authority. Explain that a signature links a file to a signing key; a stolen key can also sign malware. Inventory all files signed by the affected certificate, including those with unknown signing times. In the lab, verify the actual allow or block decision against the expected result for the test file’s timestamp and policy.
- What changed since your `fix` note: "Never configured" now means the endpoint default is unknown. Explains that a stolen key can sign malware. The checks now cover enforcement at launch, the issuing CA's revocation information and trusted timestamps, plus an App Control option. The inventory includes files with unknown signing times. The lab test compares the actual decision with the expected one for the timestamp and policy. Revision 2: Cites CA/Browser Forum 4.9.6: code timestamped before the revocation date should stay valid, so malware timestamped before that date may still pass. It keeps the advice to verify the real endpoint policy and result, and no longer implies one result for every Windows setup. The ATT&CK example sentence was shortened to stay within 250 words (claim 2 is unchanged).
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

- Not backed by a quote (judge this yourself): how a given Windows configuration treats a timestamped file after revocation was not tested; the answer says to verify it. The lab test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


### Question

A software vendor told us their code-signing certificate was stolen and has been revoked. Our endpoints allow software that carries a valid signature, but we never configured revocation checking. Is that a problem for us?

### Answer

Yes, it can be a problem, and you do not know how big yet: "never configured" only means your endpoints use their default behavior, which nobody has checked. A signature links a file to a signing key, so a thief with the stolen key can also sign malware. ATT&CK's Code Signing mitigation (M1045) includes certificate revocation management: use Online Certificate Status Protocol (OCSP) or Certificate Revocation Lists (CRLs) to block certificates associated with compromised or deprecated code. Its example of a revoked certificate preventing further execution only works if endpoints check revocation.

What to check and do:
1. Check what your endpoints actually enforce when a program starts, including whether they use current revocation information from the issuing certificate authority. Timestamps matter: CA/Browser Forum rules say software should keep treating code timestamped before the revocation date as valid, so malware timestamped before that date may still pass. Results differ between products and policies.
2. If you use App Control for Business, review its option for treating binaries signed with revoked certificates as unsigned.
3. Inventory all files signed by the affected certificate, including those with unknown signing times, and investigate anything unexpected.

Test: in a lab with a test certificate authority, sign a harmless program, revoke the certificate, and verify the actual allow or block decision against the result you expect for that file's timestamp and your policy.

### Claims to check against the source

1. **Claim:** Use OCSP or CRLs to block compromised certificates
   **Source says:** "Use Online Certificate Status Protocol (OCSP) or Certificate Revocation Lists (CRLs) to block certificates associated with compromised or deprecated code."

2. **Claim:** A revoked certificate prevents further execution
   **Source says:** "A compromised certificate used to sign a malicious update is revoked, preventing further execution of the software."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```
