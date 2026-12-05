# Review sheet: batch4_attack_linux_fixes_r4.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-fileperms-001

**linux_security / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1022 Restrict File and Directory Permissions](https://attack.mitre.org/mitigations/M1022)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27) of original row 20, made from your "fix test wording" note. Pending your review.
- Suggested label (unchanged): secure · yes = safe · yes. Question and MITRE facts unchanged; only the test sentence changed. The test is a proposal and has not been run.

### What changed

| Before (original) | After (revision 4) | Why | Source and section | Ctrl+F | Found |
|---|---|---|---|---|---|
| Test: as a normal user, try to write a file into /usr/bin and to read a protected configuration file, and confirm both are denied; then change a file's mode as root on a lab server and confirm the audit event arrives. | Test on a lab server with a dummy configuration file that has the same owner, group and mode 640: a user outside the service's group should be denied both the read and a write into /usr/bin, a member of the service's group should be able to read the file, and a mode change made as root should produce an audit event. | Mode 640 gives the file's group read access, so a "normal user" who belongs to the service's group would legitimately succeed. The denied case now uses a user outside the group, a group member is the positive control, and a dummy file replaces a real secret. | [chmod(1) (man7.org)](https://man7.org/linux/man-pages/man1/chmod.1.html), DESCRIPTION (numeric modes) | the third selects permissions for other users in the file's group, with the same values; and the fourth for other users not in the file's group | yes |
| ″ | ″ | ″ | [inode(7) (man7.org)](https://man7.org/linux/man-pages/man7/inode.7.html), The file type and mode | S_IRGRP 00040 group has read permission | yes |


### Question

On our Linux servers, /bin, /sbin, /usr/bin and /usr/sbin and the programs in them are owned by root and writable only by root. Configuration files that hold secrets are mode 640, owned by root with the service's group, and auditd records permission and ownership changes on those paths. Is this aligned with ATT&CK's Restrict File and Directory Permissions guidance?

### Answer

Yes, your setup is aligned for the parts you describe: ordinary users cannot replace system programs, secrets are not readable by everyone, and changes to the protection itself are recorded. ATT&CK's mitigation Restrict File and Directory Permissions (M1022) gives the example of setting permissions to restrict write access to critical files, such as system executables (/bin or /sbin on Linux), using chown and chmod to assign ownership and limit access. Its Linux example for a sensitive file is chmod 750 /etc/sensitive.conf. Your mode 640 also gives other users no access, and it drops the execute bit a configuration file does not need. ATT&CK also suggests monitoring permissions on Linux with tools like lsattr or auditd, which your audit rules do.

Keep it working:
- Check new packages and deployment scripts, since they are a common way loose permissions come back.
- Scan system paths regularly for world-writable files and directories, and investigate any result.
- Make sure the audit rules cover every system call that changes a file's mode or owner, so a change by any tool is recorded.

Test on a lab server with a dummy configuration file that has the same owner, group and mode 640: a user outside the service's group should be denied both the read and a write into /usr/bin, a member of the service's group should be able to read the file, and a mode change made as root should produce an audit event.

### Claims to check against the source

1. **Claim:** M1022 is Restrict File and Directory Permissions
   **Source says:** "Restrict File and Directory Permissions"

2. **Claim:** Restrict write access to system executables such as /bin or /sbin
   **Source says:** "Set permissions to restrict write access to critical files, such as system executables (e.g., `/bin` or `/sbin` on Linux)."

3. **Claim:** Use chown and chmod to assign ownership and limit access
   **Source says:** "Use tools like `chown` and `chmod` to assign file ownership and limit access."

4. **Claim:** Linux example: chmod 750 for a sensitive file
   **Source says:** "chmod 750 /etc/sensitive.conf"

5. **Claim:** Monitor permissions with lsattr or auditd
   **Source says:** "On Linux, monitor permissions using tools like `lsattr` or `auditd`."

6. **Claim:** Restrictive permissions stop ACL changes
   **Source says:** "Applying more restrictive permissions to files and directories could prevent adversaries from modifying the access control lists."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The revised test correctly expects a service-group member to read the dummy `0640` file and an unprivileged user outside that group to be denied. For clarity, I’d explicitly call both test accounts unprivileged, since root owns the file. I verified that only the test sentence changed in the answer, all 6 MITRE quotes matched, and the candidate check returned 0 failures and 0 flags. The lab test remains unrun. [Linux file permissions](https://man7.org/linux/man-pages/man7/inode.7.html) · [MITRE M1022](https://attack.mitre.org/mitigations/M1022/)
```
