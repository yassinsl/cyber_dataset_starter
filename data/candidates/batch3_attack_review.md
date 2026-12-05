# Review sheet: batch3_attack.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-ransomdetect-001

**malware_defense / intermediate / log_analysis**  ·  checks: **FLAG**

Source: [MITRE ATT&CK DET0215 Detection of Multi-Platform File Encryption for Impact](https://attack.mitre.org/detectionstrategies/DET0215)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: source wording: this ATT&CK record lists Sysmon EventCode=2 as "File Modification", but Sysmon Event ID 2 is "A process changed a file creation time" (Microsoft Sysmon docs); file overwrites are Event ID 11. Do not repeat the mapping as fact; check every sentence that uses it. The answer does not mention Event ID 2

- Not backed by a quote (judge this yourself): the tuning advice (fit the time window, file count and folders to normal backup and sync activity) and the lab test are Claude's own; "it only catches ransomware that happens to use `.locked`" is a plain reading of the question.
- Concern: the source also lists "File Modification (WinEventLog:Sysmon, EventCode=2)". The answer leaves Event ID 2 out on purpose (see the flag). For overwrites it relies on Event ID 11, which Microsoft's Sysmon page describes as logged "when a file is created or overwritten" (that page is not this example's source).
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our SOC watches Windows file servers for ransomware with a single rule: alert when a file ending in `.locked` is created. A colleague says this covers ransomware encryption. Is that enough?

### Answer

No, a single fixed-extension rule is not enough: it only catches ransomware that happens to use `.locked`. ATT&CK's detection strategy for data encrypted for impact (DET0215, technique T1486) describes the Windows behavior as high-frequency file write operations using uncommon extensions, followed by ransom note creation, registry tampering, or shadow copy deletion. It also notes that non-standard or randomly generated file extensions may indicate encrypted content, so matching one known name misses most variants.

Detect the behavior instead:
- Collect process creation (Sysmon Event ID 1) and file creation (Sysmon Event ID 11) events from the servers.
- Alert on rapid writes and renames within seconds across a high file count, focused on user document folders and network shares, rather than on one extension.
- Correlate that burst with the command-line tools ATT&CK lists, such as vssadmin, wbadmin, cipher or PowerShell, and flag shadow copy deletion such as `vssadmin delete shadows /all /quiet`.
- Tune the time window, file count and folders to your servers' normal activity, so backups and sync jobs do not drown the alert.

Test: in an isolated lab share, rename and rewrite a few hundred dummy files within seconds and confirm the alert fires; then run a normal backup job and confirm it stays quiet.

### Claims to check against the source

1. **Claim:** DET0215 is the ATT&CK detection strategy for T1486 Data Encrypted for Impact
   **Source says:** "Detects: T1486 Data Encrypted for Impact"

2. **Claim:** On Windows, the behavior is a burst of writes with uncommon extensions, then ransom notes, registry tampering or shadow copy deletion
   **Source says:** "High-frequency file write operations using uncommon extensions, followed by ransom note creation, registry tampering, or shadow copy deletion."

3. **Claim:** Encrypted files may get non-standard or random extensions
   **Source says:** "Non-standard or randomly generated file extensions may indicate encrypted content."

4. **Claim:** The command-line tools ATT&CK lists
   **Source says:** "Often uses CLI tools like vssadmin, wbadmin, cipher, or PowerShell."

5. **Claim:** Correlate rapid writes and renames across many files
   **Source says:** "Correlate rapid writes and renames within seconds across high file count."

6. **Claim:** Focus on user document folders and network shares
   **Source says:** "Focus on user document folders, network shares, or system paths like %System32%."

7. **Claim:** Flag shadow copy deletion
   **Source says:** "Flag common ransomware tools or functions (vssadmin delete shadows /all /quiet)."

8. **Claim:** Log sources: Sysmon process creation (1) and file creation (11)
   **Source says:** "Process Creation (WinEventLog:Sysmon, EventCode=1); File Creation (WinEventLog:Sysmon, EventCode=11)"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the verdict that .locked alone is insufficient. For Claim 1, use the exact MITRE page text Data Encrypted for Impact | T1486. Replace “misses most variants” with “misses encryption that never creates a file ending in .locked.” Match the alert and test to the logs: Sysmon Event 11 records file creation or overwrite. Test the burst by creating enough dummy files to cross the threshold. If the alert also requires a second signal, include a synthetic one in the test.
```
