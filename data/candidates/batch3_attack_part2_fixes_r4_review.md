# Review sheet: batch3_attack_part2_fixes_r4.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (fix round 1, revision 4, 2026-11-27)

- Revision 4 contains only row 6, revised from your in-chat review decision "fix" on 2026-11-27. Revisions 1-3 stay unchanged as history; rows 10, 13 and 18 are in revision 3.
- **Verification of the final set** (row 6 from revision 4, rows 10, 13 and 18 from revision 3, the rest from revision 2): 104 MITRE quotes; 101 literal matches and 3 only after formatting normalization: row 7 claim 3, row 7 claim 6, row 15 claim 3.
- **Verification (recomputed on these files):** 6 MITRE quotes; 6 match the pinned record text literally, and 0 match only after formatting normalization (backticks removed): none. Revision 1's note that all quotes matched "word for word" was wrong on that point. Supplemental articles are counted separately: 64 Ctrl+F texts on 29 pages, 64 found.
- Every answer below is an **AI-generated revision (Claude), pending your review**. Nothing here is approved.
- **Primary source:** the pinned MITRE ATT&CK v20.1 record of each example. Every quote under "Claims to check" is in the pinned record text (see the count above for literal and formatting-normalized matches). Claims 1 and 2 were also found on the linked MITRE page.
- **Supplemental sources** (official vendor articles) are listed separately for each example. They are **not** part of the one-document quote check. Their Ctrl+F texts were found on the linked pages, using copies Claude downloaded on 2026-11-27.
- **Tests in the answers are suggestions.** Claude did not run any of them.
- Your original fix notes stay unchanged in `batch3_attack_part2_review.md`; each one is repeated word for word below.

## Reference: row 19, cyber-sandbox-001 (already approved by you; not for review)

- Primary source: [Application Isolation and Sandboxing, M1048 (MITRE ATT&CK)](https://attack.mitre.org/mitigations/M1048/). Ctrl+F: "Route email attachments to a sandbox environment to detect and block malware before delivering emails to end-users." and "Browser sandboxes can be used to mitigate some of the impact of exploitation, but sandbox escapes may still exist." (both found on the page).
- Supplemental: [Microsoft Edge channel overview (Microsoft Learn)](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-channels), section "Stable Channel". Ctrl+F: "Security and quality updates ship as needed." (found). It supports: Microsoft ships Edge security updates as needed (timely security updates are Microsoft's, not a MITRE schedule).
- Your approval and its review entry in `data/reviews.jsonl` are unchanged; the approved text is not in this fixes file.

## 1. cyber-phishattach-001

**malware_defense / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0236 Detection Strategy for Spearphishing Attachment across OS Platforms](https://attack.mitre.org/detectionstrategies/DET0236)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- Your first fix note (word for word, from batch3_attack_part2_review.md): Keep the verdict and both quotes. Explain how to trace the emailed attachment to the file opened on the recipient’s device, then link the Office child process to its outbound connection using the host and ProcessGuid. Treat the Office parent-child pair as suspicious evidence. Test with synthetic events: a linked chain should alert, while the same events in the same 15 minutes with the connection coming from an unrelated process should stay quiet for this rule.
- Your in-chat fix note (2026-11-27, word for word): Both Ctrl+F passages match MITRE. My earlier review missed one link: the hash connects the email attachment to a file on disk, and ProcessGuid connects the child process to its network connection. Neither shows that Word or Excel opened that file. Keep the “yes” verdict for the design. Add one sentence asking the analyst to verify which Office process opened the matched file, using file-access telemetry when available. If that evidence is missing, leave the full chain unconfirmed. Add a negative test where Office opens a different document on the same device within the same 15 minutes.
- What changed since your `fix` note: Revision 4: adds a check of which Office process opened the matched file (file-access telemetry such as event 4663, when available); a hash link alone is said not to show this. If any link lacks evidence, the full chain stays unconfirmed. A second negative test was added: Office opens a different document on the same device within the same 15 minutes. The "yes" verdict is kept. Some sentences were shortened to stay within 250 words. Earlier: Explains how to link the attachment to the endpoint file, and the child process to its connection, by host and ProcessGuid. The parent-child pair is treated as suspicious evidence. Sysmon 3 is network connection and 22 is DNS. The test uses linked versus unrelated synthetic events within the same 15 minutes. Verdict and claims 1-2 kept. Revision 2: A file name alone is now said to be unable to show that the endpoint file came from the email. Microsoft Defender is the platform example: a common file hash when both records contain it, plus recipient, device and timing. If the evidence is not enough, the link stays unconfirmed. The extension/window bullet was cut to stay within 250 words; the 15 minutes is still in the test.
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
| [4663(S): An attempt was made to access an object (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4663) | Event Description | Event 4663 records that an operation was performed on an object, such as a file, and includes the process name; it is logged only if the object's SACL is set to audit that access | "This event indicates that a specific operation was performed on an object." | yes |

- Not backed by a quote (judge this yourself): the synthetic tests are Claude's own (proposed, not run). Defender and Windows event 4663 are platform examples; other products were not checked. 
- Concern: event 4663 needs object-access auditing on that folder (Microsoft: "This event generates only if object’s SACL has required ACE"), so it is often missing; the answer then leaves the chain unconfirmed. In both Defender tables, SHA256 "is usually not populated".
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

We built a detection chain for malicious attachments: an inbound email with an attachment, the attachment saved to disk, Word or Excel starting PowerShell or cmd, and an outbound connection from that process, all within 15 minutes. Is this a sound design?

### Answer

Yes, the design is sound for the chain you describe. ATT&CK's detection strategy for spearphishing attachments (DET0236, T1566.001) correlates suspicious email delivery with subsequent file creation and abnormal process execution, and its behavior chain includes inbound email metadata → attachment stored on disk → process execution → outbound network activity.

Make each link explicit:
- Link the attachment to the file on the recipient's device (Sysmon Event ID 11). A file name alone cannot show that the file came from the email. In Microsoft Defender, for example, attachment and device file records can be joined on a common file hash, when both contain it, plus recipient, device and timing.
- Verify which Office process opened that file, using file-access telemetry when available, such as Windows event 4663 on an audited folder; a hash link alone does not show it.
- Link the Office child process to its outbound connection by host and ProcessGuid: Sysmon gives each process a ProcessGUID (Event ID 1), and each network connection (Event ID 3, off by default) records it. Event ID 22 is DNS, not a connection.
- Treat Office starting PowerShell or cmd as evidence that raises priority, not as proof.
- If any link lacks evidence, leave the full chain unconfirmed.

Test: replay synthetic events. A fully linked chain should alert. Two cases should not confirm the chain: the connection comes from an unrelated process, or Office opens a different document on the same device within the same 15 minutes.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both Ctrl+F passages match MITRE. Revision 4 closes the missing link: when file auditing is configured, event 4663 can identify the file accessed and the Office process that accessed it. If that evidence is missing, the answer correctly leaves the chain unconfirmed. The proposed synthetic test checks both ways unrelated activity could be mistaken for the same incident: Office opens a different document, or a different process makes the connection. [MITRE DET0236](https://attack.mitre.org/detectionstrategies/DET0236/) · [Microsoft event 4663](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4663)
```
