# Review sheet: batch3_attack_fixes.jsonl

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

- What changed since your `fix` note:
  - The verdict is kept: `.locked` alone is not enough.
  - Claim 1 now quotes the page text "Data Encrypted for Impact | T1486". To make that possible, the collector now writes the website's labels; the records were rebuilt from the same pinned v20.1 download into `data/raw/attack_v20.1_defense_r2/`, and the first folder is unchanged.
  - "misses most variants" is now "misses encryption that never creates a file ending in `.locked`" (`.locked` is formatted as code, like the rest of the answer).
  - The alert now uses Sysmon Event ID 11, with the sentence "Event ID 11 records a file being created or overwritten".
  - The test now creates enough dummy files within the time window to cross the threshold, and includes a synthetic second signal (a replayed test process-creation event) if the alert needs one, instead of deleting real shadow copies.
  - To stay at 250 words, "from the servers" and "the alert" (in the last sentence) were cut.
- Not backed by a quote (judge this yourself):
  - "Event ID 11 records a file being created or overwritten": from Microsoft's Sysmon page, not this source.
  - The tuning advice and the lab test: Claude's own.
- Concern: claim 8 (log sources) is a table on the ATT&CK page, not one sentence, so search for "EventCode=11" there.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our SOC watches Windows file servers for ransomware with a single rule: alert when a file ending in `.locked` is created. A colleague says this covers ransomware encryption. Is that enough?

### Answer

No, a single fixed-extension rule is not enough: it only catches ransomware that happens to use `.locked`. ATT&CK's detection strategy for data encrypted for impact (DET0215, technique T1486) describes the Windows behavior as high-frequency file write operations using uncommon extensions, followed by ransom note creation, registry tampering, or shadow copy deletion. It also notes that non-standard or randomly generated file extensions may indicate encrypted content, so matching one known name misses encryption that never creates a file ending in `.locked`.

Detect the behavior instead:
- Collect Sysmon process creation (Event ID 1) and file creation (Event ID 11) events. Event ID 11 records a file being created or overwritten.
- Alert on a burst of Event ID 11 events within seconds across a high file count in user document folders and network shares, whatever the extension.
- Correlate that burst with process creation for the tools ATT&CK lists, such as vssadmin, wbadmin, cipher or PowerShell, and flag shadow copy deletion such as `vssadmin delete shadows /all /quiet`.
- Tune the time window, file count and folders to your servers' normal activity, so backups and sync jobs do not drown the alert.

Test: in an isolated lab share, create enough dummy files within the time window to cross the threshold and confirm the alert fires. If the alert also requires a second signal, include a synthetic one, such as a replayed test process-creation event, rather than deleting real shadow copies. Then run a normal backup job and confirm it stays quiet.

### Claims to check against the source

1. **Claim:** DET0215 detects T1486 Data Encrypted for Impact
   **Source says:** "Data Encrypted for Impact | T1486"

2. **Claim:** On Windows, the behavior is a burst of writes with uncommon extensions, then ransom notes, registry tampering or shadow copy deletion
   **Source says:** "High-frequency file write operations using uncommon extensions, followed by ransom note creation, registry tampering, or shadow copy deletion."

3. **Claim:** Encrypted files may get non-standard or random extensions
   **Source says:** "Non-standard or randomly generated file extensions may indicate encrypted content."

4. **Claim:** The command-line tools ATT&CK lists
   **Source says:** "Often uses CLI tools like vssadmin, wbadmin, cipher, or PowerShell."

5. **Claim:** Correlate rapid activity across many files within seconds
   **Source says:** "Correlate rapid writes and renames within seconds across high file count."

6. **Claim:** Focus on user document folders and network shares
   **Source says:** "Focus on user document folders, network shares, or system paths like %System32%."

7. **Claim:** Flag shadow copy deletion
   **Source says:** "Flag common ransomware tools or functions (vssadmin delete shadows /all /quiet)."

8. **Claim:** Log sources: Sysmon process creation (Event ID 1) and file creation (Event ID 11)
   **Source says:** "Process Creation (DC0032) WinEventLog:Sysmon EventCode=1; File Creation (DC0039) WinEventLog:Sysmon EventCode=11"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: I found both passages on MITRE’s page. I checked that the answer explains why watching only for .locked files misses other cases. The proposed test creates dummy files, which matches what Sysmon Event 11 records.
```
