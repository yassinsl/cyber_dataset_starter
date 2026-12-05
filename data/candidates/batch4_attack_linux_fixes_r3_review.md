# Review sheet: batch4_attack_linux_fixes_r3.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 4 revision 3, 2026-11-27)

- **Revision 3 holds only rows 4, 8, 11, 12 and 13.** Each is an AI-generated revision (Claude), pending your review. Labels, questions and MITRE facts are unchanged from revision 2; only the answer wording below changed.
- **For the other 11 revised rows, use revision 2** (`batch4_attack_linux_fixes_r2_review.md`): row 1 (cronpersist), row 2 (systemdsvc), row 5 (setuid), row 6 (sudocache), row 7 (kmod), row 9 (shadowread), row 14 (cryptominer), row 15 (containerescape), row 16 (binaryfim), row 17 (systemdtimer), row 19 (setuidvim). Claude rechecked them and found no error.
- **Original rows 3, 10, 18 and 20** (sshkeys, pam, sshdhardening, fileperms) are unrevised drafts in `batch4_attack_linux_review.md` / `batch4_attack_linux.jsonl`.
- Checks run: candidates.py check on revision 3: 0 failures, 0 flags. MITRE quotes 18 of 18 word for word. Ctrl+F texts for the corrected wording: 11 of 11 found. Proposed tests are not run.
- 70-example preview (hypothetical, current draft labels): failures 0, warnings 1: verdict_balance: secure 12 of 70 (17%) is below the 25% minimum; not enough info 8 of 70 (11%) meets the 10% minimum (README target for code review: 40% vulnerable / 40% secure / 20% insufficient). Of those 56, 8 have the answer "can't tell". That leaves 48 with a definite answer: 27 are "yes = safe" and 21 are "yes = problem".

## 1. cyber-ldpreload-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0435 Detection Strategy for Hijack Execution Flow: Dynamic Linker Hijacking](https://attack.mitre.org/detectionstrategies/DET0435)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review. Original batch row 4.
- Suggested label (unchanged from revision 2): partial · yes = safe · no. Question unchanged from revision 2.

### What changed from revision 2

| Revision 2 wording | Revision 3 wording | Why | Source and section | Ctrl+F | Found |
|---|---|---|---|---|---|
| For example, Falco documents proc.env[NAME]. | For example, Falco documents proc.env[ENV_NAME] for reading one named variable. | Falco's field is written proc.env[ENV_NAME]; "proc.env[NAME]" is not the documented form. | [Falco supported fields (falco.org)](https://falco.org/docs/reference/rules/supported-fields/), Field class: process, proc.env | `e.g. proc.env[ENV_NAME]` | yes |
| The ld.so manual says it lists libraries for programs using that dynamic loader. Statically linked programs do not use it, and secure execution restricts environment-based preloading. | The ld.so manual describes it as a list of shared objects loaded before the program, with a system-wide effect; that reaches programs using this loader, not statically linked ones. The manual also says secure-execution mode restricts what LD_PRELOAD can preload. | The manual does not say "for programs using that dynamic loader"; revision 2 attributed Codex's qualification to it and dropped the system-wide effect, which is why the file matters. The secure-execution point concerns the LD_PRELOAD variable, so it is now marked as separate. | [ld.so(8) (man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html), FILES: /etc/ld.so.preload | `File containing a whitespace-separated list of ELF shared objects to be loaded before the program.` | yes |
| ″ | ″ | ″ | [ld.so(8) (man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html), FILES: /etc/ld.so.preload | `/etc/ld.so.preload has a system-wide effect` | yes |
| ″ | ″ | ″ | [ld.so(8) (man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html), DESCRIPTION | `unless the -static option was given to ld(1) during compilation.` | yes |
| ″ | ″ | ″ | [ld.so(8) (man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html), ENVIRONMENT: LD_PRELOAD | `In secure-execution mode, preload pathnames containing slashes are ignored.` | yes |


### Question

Our EDR alerts when a new `.so` file is created under /tmp or any home directory. Does that cover LD_PRELOAD hijacking on our production servers?

### Answer

It covers one signal, but not LD_PRELOAD hijacking as a whole: a library can be preloaded from a path you don't watch, and nothing checks which processes actually started with it. MITRE DET0435 identifies unexpected loader settings at execution, new shared libraries and abnormal process behavior as signals. Finding a setting does not establish that the loader honored it.

Add the missing parts, with a sensor that can see them:
- Standard Linux Audit EXECVE records log a program's arguments, not its environment, so they cannot show LD_PRELOAD on their own. For example, Falco documents proc.env[ENV_NAME] for reading one named variable. Verify on your deployed driver that an exec event includes the selected LD_PRELOAD field. Export only that field or a presence indicator; environment blocks can contain secrets.
- As a fallback, /proc/pid/environ shows a running process's initial environment, but access is subject to a ptrace access check, and short-lived processes may exit before you look.
- Watch /etc/ld.so.preload. The ld.so manual describes it as a list of shared objects loaded before the program, with a system-wide effect; that reaches programs using this loader, not statically linked ones. The manual also says secure-execution mode restricts what LD_PRELOAD can preload.
- Watch shell initialization scripts and environment exports for new LD_PRELOAD settings.

Test with synthetic process events that carry an LD_PRELOAD field naming an unapproved library outside your watched directories: the new rule should flag the setting. Include an approved setting as a negative control if your policy permits one.

### Claims to check against the source

1. **Claim:** DET0435 detects T1574.006 Dynamic Linker Hijacking
   **Source says:** "Dynamic Linker Hijacking | T1574.006"

2. **Claim:** Key signals
   **Source says:** "Key signals include execve events with LD_PRELOAD defined, newly created .so files in user directories, and processes hooking libc functions exhibiting abnormal behavior."

3. **Claim:** Shell initialization scripts and exports
   **Source says:** "monitor unexpected setting or modification of LD_PRELOAD in shell initialization scripts or environment exports"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Standard Linux Audit execution records capture arguments. Falco can report a named environment variable. Seeing LD_PRELOAD establishes that the setting was present. Confirming that the library loaded requires separate evidence. [Linux Audit source](https://github.com/torvalds/linux/blob/v6.12/kernel/auditsc.c) · [Falco fields](https://falco.org/docs/reference/rules/supported-fields/) · [Linux loader manual](https://man7.org/linux/man-pages/man8/ld.so.8.html)
```

---

## 2. cyber-bashrc-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0020 Detect Shell Configuration Modification for Persistence via Event-Triggered Execution](https://attack.mitre.org/detectionstrategies/DET0020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review. Original batch row 8.
- Suggested label (unchanged from revision 2): partial · yes = problem · yes. Question unchanged from revision 2.

### What changed from revision 2

| Revision 2 wording | Revision 3 wording | Why | Source and section | Ctrl+F | Found |
|---|---|---|---|---|---|
| Yes, the five-minute startup window can miss logout activity in longer sessions. | Yes, the five-minute startup window can miss logout activity in longer login sessions. | ~/.bash_logout is read only when a login shell exits. | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), INVOCATION | `When an interactive login shell exits, or a non-interactive login shell executes the exit builtin command` | yes |
| Correlate changes to ~/.bash_logout with the session's exit, not its start, and check that the session and account match the changed file. | Correlate changes to ~/.bash_logout with the exit of a login shell, not its start, and check that the session and account match the changed file; non-login shells do not read it. | Revision 2 said "the session's exit". Bash reads ~/.bash_logout only for login shells, so a non-login session would never run it. | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), INVOCATION | `bash reads and executes commands from the file ~/.bash_logout, if it exists.` | yes |
| - a change to ~/.bash_logout in a session that lasts several hours, followed by an unexpected program at logout (alert); | - a change to ~/.bash_logout in an interactive login session that lasts several hours, followed by an unexpected program when that login shell exits (alert); | With a non-login session as the fixture, ~/.bash_logout never runs, so the expected alert would be wrong. | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), INVOCATION | `When an interactive login shell exits` | yes |


### Question

All accounts on our servers use bash. We monitor writes, renames and deletions of /etc/profile and every script it sources, /etc/bash.bashrc (which bash on our Debian servers also reads), and ~/.bash_profile, ~/.bash_login, ~/.profile, ~/.bashrc and ~/.bash_logout for every account, including root and service accounts. An alert fires when a change is followed, within five minutes of the next shell start, by an unexpected program or a new outbound connection. Is anything missing from our shell-configuration persistence detection?

### Answer

Yes, the five-minute startup window can miss logout activity in longer login sessions. The listed files cover common interactive and login cases. If noninteractive Bash runs here, also inventory any startup file selected by BASH_ENV. The bash manual says that when an interactive login shell exits, bash reads and executes commands from ~/.bash_logout, and that can be hours after the session began. ATT&CK's detection strategy for Unix shell configuration modification (DET0020, T1546.004) detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login.

Fix it:
- Correlate changes to ~/.bash_logout with the exit of a login shell, not its start, and check that the session and account match the changed file; non-login shells do not read it.
- Keep the startup files tied to shell start, as you do. A login shell reads only the first of ~/.bash_profile, ~/.bash_login and ~/.profile that exists and is readable, so which file actually runs depends on which ones are present.

Test with synthetic events:
- a change to the profile file the test login shell actually reads (use the first existing, readable profile in Bash's search order), followed by an unexpected program at login (alert);
- a change to ~/.bash_logout in an interactive login session that lasts several hours, followed by an unexpected program when that login shell exits (alert);
- a login with no changes (quiet).

### Claims to check against the source

1. **Claim:** DET0020 detects T1546.004 Unix Shell Configuration Modification
   **Source says:** "Unix Shell Configuration Modification | T1546.004"

2. **Claim:** Startup/logout script changes followed by anomalous execution or connections
   **Source says:** "Detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login."

3. **Claim:** auditd open, write, rename and unlink
   **Source says:** "File Modification (DC0061) auditd:SYSCALL AUDIT_SYSCALL (open, write, rename, unlink)"

4. **Claim:** Time window after shell start
   **Source says:** "TimeWindow: Defines how soon after shell startup process execution or network activity is considered suspicious."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Bash reads the first existing, readable user login profile at startup and reads ~/.bash_logout when an interactive login shell exits. A five-minute startup window can miss activity at the end of a long session. The proposed tests cover both times. [Bash manual](https://man7.org/linux/man-pages/man1/bash.1.html) · [MITRE DET0020](https://attack.mitre.org/detectionstrategies/DET0020/)
```

---

## 3. cyber-sshguess-001

**linux_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0551 Password Guessing via Multi-Source Authentication Failure Correlation](https://attack.mitre.org/detectionstrategies/DET0551)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review. Original batch row 11.
- Suggested label (unchanged from revision 2): secure · yes = safe · yes. Question unchanged from revision 2.

### What changed from revision 2

| Revision 2 wording | Revision 3 wording | Why | Source and section | Ctrl+F | Found |
|---|---|---|---|---|---|
| Separately exercise a high-value account at its lower threshold and a sequence with an intervening success. | Separately, for a root or service account, failures just above its lower threshold but not more than 5 should alert, which shows the lower threshold works; also replay a sequence with an intervening success. | Revision 2 gave no expected result for the high-value case, and "at its lower threshold" leaves unclear whether reaching the threshold or exceeding it should alert. | — (analyst judgment: test expectation) | — | — |


### Question

Our SSH servers listen on port 2222. The SIEM ingests sshd's failed-password and accepted-login messages from syslog, and the collector tags each event with the server's listener port from its own configuration. It alerts when one remote address has more than 5 failed passwords in 2 minutes against that listener, with a lower threshold for root and service accounts, and raises the alert to high priority if the same address then logs in successfully. Is this a sound detection for SSH password guessing?

### Answer

Yes, for password guessing from a single address this is sound, because the SIEM has both the failures and the successes, plus the listener context. ATT&CK's detection strategy for password guessing (DET0551, T1110.001) looks on Linux for repeated failed SSH login attempts followed by a possible success from the same remote host. Taking port 2222 from the collector's configuration matters: in OpenSSH's authentication log message, the port after the remote address is the client's port, while sshd_config's Port is the port sshd listens on.

Keep it accurate:
- Correlate server, user, remote address and time, so the success you escalate is tied to the failures.
- Treat a success after failures as a lead to confirm with the account owner; one shared address, such as a NAT gateway, can mix several users.
- ATT&CK's example threshold counts consecutive failures, while your rolling count does not reset after a success. Decide which you want and test it.
- Monitor the log feed with a collector heartbeat rather than by the absence of failures, since quiet periods are normal.

Test with synthetic event sequences: on an ordinary account, use six failures within two minutes and then a success from the same address (high priority); five alone should remain below that account's threshold. Separately, for a root or service account, failures just above its lower threshold but not more than 5 should alert, which shows the lower threshold works; also replay a sequence with an intervening success.

### Claims to check against the source

1. **Claim:** DET0551 detects T1110.001 Password Guessing
   **Source says:** "Password Guessing | T1110.001"

2. **Claim:** Failures followed by a possible success from the same host
   **Source says:** "Repeated failed SSH login attempts followed by a possible success from the same remote host"

3. **Claim:** Port scope for SSH on a non-standard port
   **Source says:** "PortScope: Can be tuned to non-standard ports if SSH is moved from default"

4. **Claim:** Threshold such as >5 in 2 minutes
   **Source says:** "AttemptThreshold: Number of consecutive failures before flagging (e.g., >5 in 2 minutes)"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: OpenSSH logs the remote client’s port in the authentication message. The collector independently supplies the server’s listener port. The six-versus-five test checks the ordinary-account threshold, and the separate privileged-account case checks the lower threshold. [OpenSSH authentication source](https://github.com/openssh/openssh-portable/blob/V_9_9_P2/auth.c) · [MITRE DET0551](https://attack.mitre.org/detectionstrategies/DET0551/)
```

---

## 4. cyber-histclear-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0165 Behavioral Detection of Command History Clearing](https://attack.mitre.org/detectionstrategies/DET0165)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review. Original batch row 12.
- Suggested label (unchanged from revision 2): not enough info · yes = problem · —. Question unchanged from revision 2.

### What changed from revision 2

| Revision 2 wording | Revision 3 wording | Why | Source and section | Ctrl+F | Found |
|---|---|---|---|---|---|
| The bash manual says that if HISTFILE is unset or null, the shell does not save the command history when it exits, and an open or interrupted session may not yet have saved its entries. History can also be written during a session. | The bash manual says that if HISTFILE is unset or null, the shell does not save the command history when it exits. A session that is still open or was interrupted may also not have saved its entries yet, and history can be written during a session as well, for example with history -a. | Revision 2's sentence attributed "an open or interrupted session may not yet have saved its entries" to the bash manual; that part is analyst judgment. Mid-session writing is now tied to the documented history -a option. | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), Shell Variables: HISTFILE | `If HISTFILE is unset or null, the shell does not save the command history when it exits.` | yes |
| ″ | ″ | ″ | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), SHELL BUILTIN COMMANDS: history -a | `history lines to the history file. These are history lines entered since the beginning of the current bash session` | yes |


### Question

During a review, we found that root's ~/.bash_history on a database server has no entries from yesterday, although an administrator says they worked there as root. Did someone clear the history to hide what they did?

### Answer

I can't tell from the history file alone: clearing is one explanation, but ordinary settings and session behavior can also leave no entries. The bash manual says that if HISTFILE is unset or null, the shell does not save the command history when it exits. A session that is still open or was interrupted may also not have saved its entries yet, and history can be written during a session as well, for example with history -a. ATT&CK's detection strategy for clearing command history (DET0165, T1070.003) looks for `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login.

Check:
1. auditd file events for ~/.bash_history: was it deleted, truncated or replaced, by which process, and in which session?
2. Root's history settings compared with your known configuration, using startup files and any reliable shell-session records. A shell variable can be set without being exported; a process-environment snapshot alone cannot reconstruct a past session.
3. How the session ended, from the login and logout records.
4. Other records of the work, such as sudo logs and auditd execve records for that time.

`history` is a bash builtin, so `history -c` need not create a process-execution event of its own; the file and HISTFILE checks carry more weight.

Treat the missing entries as a reason to investigate, not as proof. A documented authorized change may explain them. If independent records show deliberate clearing, investigate who performed it and why. Otherwise keep the cause open.

### Claims to check against the source

1. **Claim:** DET0165 detects T1070.003 Clear Command History
   **Source says:** "Clear Command History | T1070.003"

2. **Claim:** history -c, deleting or modifying ~/.bash_history, HISTFILE manipulation
   **Source says:** "Detects adversary behavior clearing command history via `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login."

3. **Claim:** auditd execve and PATH
   **Source says:** "Process Creation (DC0032) auditd:SYSCALL execve; File Deletion (DC0040) auditd:SYSCALL PATH"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Bash history settings and session timing can explain missing entries. The history builtin can run within the shell, so independent file and session records matter before attributing deliberate clearing. [Bash manual](https://man7.org/linux/man-pages/man1/bash.1.html) · [MITRE DET0165](https://attack.mitre.org/detectionstrategies/DET0165/)
```

---

## 5. cyber-phpfpm-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0394 Web Shell Detection via Server Behavior and File Execution Chains](https://attack.mitre.org/detectionstrategies/DET0394)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review. Original batch row 13.
- Suggested label (unchanged from revision 2): insecure · yes = problem · yes. Question unchanged from revision 2.

### What changed from revision 2

| Revision 2 wording | Revision 3 wording | Why | Source and section | Ctrl+F | Found |
|---|---|---|---|---|---|
| inspect those children of PHP-FPM workers and their descendants. | watch sh, bash and python, plus utilities such as curl and nc, when a PHP-FPM worker or one of its descendants starts them. | Revision 2's "those children" has nothing to refer to, so the rule no longer says what it watches. The new text restores the shells from the question and the utilities ATT&CK names. | [MITRE ATT&CK DET0394 (the row's pinned primary record)](https://attack.mitre.org/detectionstrategies/DET0394/), AN1109 (Linux) | `execution of unexpected system utilities (e.g., curl, bash, nc)` | yes |


### Question

Our web shell rule alerts when an `nginx` process starts `sh`, `bash` or `python`. The site's PHP code runs under PHP-FPM behind nginx. Does that leave a gap?

### Answer

Yes, it leaves a gap: with PHP-FPM, PHP code runs in PHP-FPM worker processes, so PHP-initiated child processes can descend from a PHP-FPM worker. An nginx-only parent rule misses that execution path. PHP's manual describes FPM (FastCGI Process Manager) as a PHP FastCGI implementation whose pools start workers with their own uid/gid. ATT&CK's web shell strategy (DET0394, T1505.003) names apache/nginx as the parents; its separate strategy for exploiting public-facing applications (DET0080) lists php-fpm among the web server and interpreter processes to watch.

Fix the rule:
- Match ancestry, not only the direct parent: watch sh, bash and python, plus utilities such as curl and nc, when a PHP-FPM worker or one of its descendants starts them. Alert on unexpected combinations for the pool, accounting for any approved application jobs.
- Tie it to your configured web roots; ATT&CK notes the web root varies by distro and hosting configuration.
- If available at the TLS termination point, use a derived request-body indicator as supporting evidence. Never log passwords, session tokens or raw request bodies for this rule.

Test by replaying recorded or synthetic telemetry, not by installing a page that runs commands:
- an unexpected direct shell child of a worker (alert);
- an unexpected shell descendant through an intermediate process (alert);
- a verified routine job with its expected child and action (quiet).

### Claims to check against the source

1. **Claim:** DET0394 detects T1505.003 Web Shell
   **Source says:** "Web Shell | T1505.003"

2. **Claim:** New script in the web root, then unexpected utilities by apache/nginx
   **Source says:** "File creation of unauthorized script (e.g., .php, .sh) in /var/www/html followed by execution of unexpected system utilities (e.g., curl, bash, nc) by apache/nginx"

3. **Claim:** POST requests with high-entropy bodies
   **Source says:** "Network Traffic Content (DC0085) NSM:Flow POST requests to .php, .jsp, .aspx files with high entropy body"

4. **Claim:** Web root varies
   **Source says:** "WebRootPath: Web server root varies by distro and hosting configuration"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: PHP-FPM uses worker processes. A rule limited to direct children of nginx misses children started by those workers. The proposed test covers a direct child, a descendant and a verified routine job. [PHP-FPM manual](https://www.php.net/manual/en/install.fpm.php) · [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/)
```
