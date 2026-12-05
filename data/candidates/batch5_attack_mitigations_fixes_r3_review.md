# Review sheet: batch5_attack_mitigations_fixes_r3.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 5, revision 3, 2026-12-02)

- One **AI-generated revision (Claude), pending your review**: `cyber-adlogon-001`. Only the question changes, word for word as you pasted it on 2026-12-02. The answer, the ATT&CK quotes and the label are unchanged from revision 2.
- Earlier versions are preserved (original, revision 1, revision 2). The id is unchanged.
- **ATT&CK quotes:** 6 of 6 word for word in the pinned v20.1 record, 6 of 6 on the live MITRE page.
- **Supplemental source:** 1 of 1 Ctrl+F text found (Microsoft, password hash synchronization).
- **The test in the answer is proposed.** Claude did not run it.

## 1. cyber-adlogon-001

**identity_security / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 3 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve revision 3, Codex's scores 5/5/5 (accuracy / evidence / clarity), after the question explicitly named the two rights required for password hash synchronization. Revision 2 had received 5/5/4, because its question could imply it covered every AD replication right. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): In the question, replace the sentence beginning “We enumerated the holders of each domain-level replication right separately” with: “We reviewed the two domain-level permissions required for password hash synchronization. We listed the holders of Replicating Directory Changes and Replicating Directory Changes All separately and justified every grant. Only the domain controllers and our directory sync account hold either permission.” This preserves the important check: an account holding just one permission appears in the inventory. ... Keep its label `secure · yes = problem · no`. [Microsoft password hash synchronization](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)
- What changed: the question sentence "We enumerated the holders of each domain-level replication right separately, Replicating Directory Changes and Replicating Directory Changes All, and justified every grant: only the domain controllers and our directory sync account, which needs both for password hash synchronization, hold either one." is now "We reviewed the two domain-level permissions required for password hash synchronization. We listed the holders of Replicating Directory Changes and Replicating Directory Changes All separately and justified every grant. Only the domain controllers and our directory sync account hold either permission." Nothing else changed.
- Label (Claude suggestion): secure · yes = problem · no (unchanged).
- Primary source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015/), pinned v20.1 record 308069994d2c…; quotes on the live page: 6 of 6.

### Claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Password hash synchronization requires both rights | [Implement password hash synchronization (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization), Detailed description of how password hash synchronization works | "must have Replicate Directory Changes and Replicate Directory Changes All AD permissions" | yes |
| analyst judgment | A search for accounts holding both rights would miss an account holding only one (your correction, kept in the answer). | — | — | — |
| proposed test (not run) | Read-only permission report listing holders of each right separately, every holder justified; RDP refusal for a test service account. | — | — | — |

- Concern: Microsoft's page says "Replicate Directory Changes"; the question uses the AD permission names "Replicating Directory Changes" and "... All", as ATT&CK does. Same two rights.
- Test in the answer: proposed; Claude did not run it.


### Question

In our Active Directory, group policy denies interactive and RDP logon to all service accounts, and on domain controllers only domain admins may use RDP. Domain admins have separate admin accounts that are members of Protected Users, and legacy authentication is disabled. We reviewed the two domain-level permissions required for password hash synchronization. We listed the holders of Replicating Directory Changes and Replicating Directory Changes All separately and justified every grant. Only the domain controllers and our directory sync account hold either permission. Have we missed anything important in these settings?

### Answer

No, for the settings you list I don't see an important omission, because the review covered each replication right on its own. ATT&CK's Active Directory Configuration mitigation (M1015) says to restrict interactive logons (e.g., direct physical or RDP logons) for service accounts or privileged accounts that do not require such access, and to restrict RDP on domain controllers to administrative accounts only. It suggests Protected Users, which can help limit the caching of users' plaintext credentials, disabling legacy authentication, and managing the access control list for "Replicating Directory Changes" and other permissions associated with domain controller replication. Microsoft names the two rights password hash synchronization needs: the connector account must have Replicate Directory Changes and Replicate Directory Changes All AD permissions to obtain the password hashes. A search for accounts holding both would miss an account holding only one, so listing each separately was right.

Keep it that way:
- Protect the sync account and its server as carefully as a domain controller.
- Recheck these rights after installing backup or identity tools.
- Test applications before moving more accounts into Protected Users.

Test: export the domain root's permissions with a read-only report, list the holders of each right separately, and confirm every holder is one you justified; then, in a lab domain, confirm a test service account is refused an RDP logon to a domain controller.

### Claims to check against the source

1. **Claim:** M1015 is Active Directory Configuration
   **Source says:** "Active Directory Configuration"

2. **Claim:** Restrict interactive logons for service and privileged accounts
   **Source says:** "Configure group policies to restrict interactive logons (e.g., direct physical or RDP logons) for service accounts or privileged accounts that do not require such access."

3. **Claim:** RDP to domain controllers for administrative accounts only
   **Source says:** "On sensitive servers (e.g., domain controllers or financial databases), restrict RDP access to administrative accounts only, while all other users are denied access."

4. **Claim:** Protected Users limits caching of plaintext credentials
   **Source says:** "Consider adding users to the "Protected Users" Active Directory security group. This can help limit the caching of users' plaintext credentials."

5. **Claim:** Disable legacy authentication
   **Source says:** "Disable legacy authentication, which does not support MFA, and require the use of modern authentication protocols instead."

6. **Claim:** Manage replication permissions
   **Source says:** "Manage the access control list for "Replicating Directory Changes" and other permissions associated with domain controller replication."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The question names the two permissions needed for password hash synchronization. Reviewing holders of each separately includes accounts that hold only one.
```
