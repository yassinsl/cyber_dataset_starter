# Review sheet: batch4_attack_linux.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 4, ATT&CK v20.1 Linux, 2026-11-27)

- Every answer below is an **AI-generated draft (Claude), pending your review**. Nothing here is approved, and the labels are suggestions.
- **Primary source:** the pinned MITRE ATT&CK v20.1 record of each example. `candidates.py check` checked all 120 quotes under "Claims to check" against the pinned record text: 120 match word for word, and 0 match only after normalization (backticks or quote marks). Claims 1 and 2 of every example were also found on the live MITRE page (40 of 40, copies downloaded on 2026-11-27).
- **Supplemental sources** (official manuals: GNU Bash, systemd, OpenSSH, sudo, Vim, PHP, Linux man-pages) are listed separately. They are **not** part of the one-document quote check. Their Ctrl+F texts: 31 of 31 found on the downloaded pages.
- **Tests in the answers are suggestions.** Claude did not run any of them.
- Suggested verdicts in this batch: secure 10, insecure 6, not enough info 3, partial 1.

### Balance projection (hypothetical, not a result)

Only if you accept the 20 batch 3 labels (draft `87878aab6da7`) **and** approve all 20 examples below with their suggested labels, the dataset check over the 70 examples would give:

- Failures: 0. Warnings: 0 (the secure-share and "No"-opening warnings would both clear).
- Verdicts: insecure 35, partial 6, secure 18, insufficient 8, explanation 3.
- All 56 yes/no questions: 28 are "yes = safe" and 28 are "yes = problem". Of those 56, 8 have the answer "can't tell". That leaves 48 with a definite answer: 27 are "yes = safe" and 21 are "yes = problem". Of the 48 definite answers, 30 are "no" and 18 are "yes" (62% "no").
- Answers that open with "No", by verdict: {'insecure': 10, 'secure': 7}; with "Yes": {'insecure': 10, 'partial': 1, 'secure': 7}.

A correct label must not be changed to improve these numbers.

## 1. cyber-cronpersist-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0290 Cross-Platform Detection of Cron Job Abuse for Persistence and Execution](https://attack.mitre.org/detectionstrategies/DET0290)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0290 Cross-Platform Detection of Cron Job Abuse for Persistence and Execution](https://attack.mitre.org/detectionstrategies/DET0290/), pinned v20.1 record, fingerprint 619237189536…. Ctrl+F claim 1: "Cron | T1053.003"; claim 2: "Detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals." (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "systemd timers and other schedulers are separate techniques; this analytic covers crontab entries only" is Claude's scoping note (systemd timers are T1053.006 in ATT&CK). The allowlist advice and the test are Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

On our Linux servers, only root and our configuration tool may schedule cron jobs. auditd records writes to the system crontab, the cron.d directory and every user's crontab spool file on each distribution we run, plus every execve. The SIEM alerts when a cron entry is created or changed by any other account or by an unusual parent process, links each new entry to the program it starts at its first scheduled run, and gives extra weight to jobs that run every minute. Is there a gap in how we detect cron persistence?

### Answer

No, for cron persistence this design covers what ATT&CK's analytic looks for. ATT&CK's detection strategy for cron (DET0290, T1053.003) detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals, using auditd write and execve events. You watch the files, you limit who may schedule jobs (its RunUser element), you link each entry to what it runs, and you weight every-minute jobs, which ATT&CK gives as an example of suspicious repetition.

Keep it accurate:
- ATT&CK notes that crontab paths may vary across distros or deployments, so recheck the watch list whenever you add a distribution or a different cron package.
- Keep the configuration tool's account and parent process in a narrow allowlist, so its changes stay quiet without hiding other accounts.
- Systemd timers and other schedulers are separate techniques; this analytic covers crontab entries only, so check them with their own rules.

Test: on a lab server, add a harmless every-minute job as a test account and confirm the alert fires and names the program at its first run; then push a job through your configuration tool and confirm it stays quiet.

### Claims to check against the source

1. **Claim:** DET0290 detects T1053.003 Cron
   **Source says:** "Cron | T1053.003"

2. **Claim:** Crontab changes by non-root users or abnormal parents, followed by uncommon binaries at scheduled intervals
   **Source says:** "Detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals."

3. **Claim:** auditd write and execve log sources
   **Source says:** "File Modification (DC0061) auditd:SYSCALL write; Process Creation (DC0032) auditd:SYSCALL execve"

4. **Claim:** Crontab paths vary across distros
   **Source says:** "CronFilePath: System-specific crontab paths may vary across distros or deployments."

5. **Claim:** Define who may schedule jobs
   **Source says:** "RunUser: Define if only root or specific admin users are allowed to schedule jobs."

6. **Claim:** Every-minute jobs as suspicious repetition
   **Source says:** "ExecutionFrequency: Threshold for suspicious repetition (e.g., every minute jobs)."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 2. cyber-systemdsvc-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0253 Detection of Systemd Service Creation or Modification on Linux](https://attack.mitre.org/detectionstrategies/DET0253)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0253 Detection of Systemd Service Creation or Modification on Linux](https://attack.mitre.org/detectionstrategies/DET0253/), pinned v20.1 record, fingerprint f78d0fd794d6…. Ctrl+F claim 1: "Systemd Service | T1543.002"; claim 2: "Detects the creation or modification of `.service` unit files in system/user-level directories, combined with execution of `systemctl`, `service`, or dynamically created drop-ins via systemd generators." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [systemctl(1) (systemd manual, freedesktop.org)](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) | Unit File Commands: enable | enable creates symlinks as encoded in the [Install] sections of the unit files | "This will create a set of symlinks, as encoded in the [Install] sections of the indicated unit files." | yes |

- Not backed by a quote (judge this yourself): "writing the unit file and its symlink directly gives the same result" is Claude's inference from the systemctl manual (enable = creating symlinks). The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

To catch malicious systemd services, our only rule alerts when someone runs `systemctl enable`. Is that enough?

### Answer

No, it is not enough: a service can be installed and wired in without that command, and the rule never looks at what the service runs. The systemctl manual says enable creates a set of symlinks, as encoded in the unit's [Install] section, so writing the unit file and its symlink directly gives the same result. ATT&CK's detection strategy for systemd services (DET0253, T1543.002) detects the creation or modification of `.service` unit files in system/user-level directories, combined with execution of `systemctl`, `service`, or dynamically created drop-ins via systemd generators.

Watch the behavior instead:
- Record creation and changes of unit files with auditd (write, open or rename), and use osquery to flag a newly registered unit whose ExecStart points to an unknown binary.
- Analyze the ExecStart path: ATT&CK flags execution from `/tmp`, `/dev/shm`, or unmounted volumes, high file entropy and symlink usage.
- Keep an allowlist of trusted ExecStart paths and of the users allowed to define user-level services.
- Flag `systemctl enable` followed by `systemctl start` within a short interval, rather than either command alone.

Test: on a lab VM, create a unit that runs a harmless script from /tmp, link it by hand without systemctl, and confirm the alert fires; then confirm a package-installed service stays quiet.

### Claims to check against the source

1. **Claim:** DET0253 detects T1543.002 Systemd Service
   **Source says:** "Systemd Service | T1543.002"

2. **Claim:** Unit-file creation or change plus systemctl, service or generator drop-ins
   **Source says:** "Detects the creation or modification of `.service` unit files in system/user-level directories, combined with execution of `systemctl`, `service`, or dynamically created drop-ins via systemd generators."

3. **Claim:** ExecStart path, entropy, symlinks, /tmp and /dev/shm
   **Source says:** "Detects persistence by analyzing the `ExecStart` path, file entropy, and symlink usage, especially when paired with execution from `/tmp`, `/dev/shm`, or unmounted volumes."

4. **Claim:** osquery: new unit with ExecStart pointing to an unknown binary
   **Source says:** "Service Creation (DC0060) linux:osquery newly registered unit file with ExecStart pointing to unknown binary"

5. **Claim:** Allowlist of trusted ExecStart paths
   **Source says:** "ExecStartPathAllowlist: Allowlist of trusted `ExecStart` binary paths"

6. **Claim:** Users allowed to define user-level services
   **Source says:** "UserContextFilter: List of usernames that are authorized to define user-level services"

7. **Claim:** enable plus start within a short interval
   **Source says:** "SystemctlOperationSet: Flags suspicious combinations such as `systemctl enable` + `systemctl start` within short interval"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 3. cyber-sshkeys-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0126 Detection Strategy for SSH Key Injection in Authorized Keys](https://attack.mitre.org/detectionstrategies/DET0126)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0126 Detection Strategy for SSH Key Injection in Authorized Keys](https://attack.mitre.org/detectionstrategies/DET0126/), pinned v20.1 record, fingerprint fb2fc1be2b26…. Ctrl+F claim 1: "SSH Authorized Keys | T1098.004"; claim 2: "Adversary attempts to gain persistence by modifying ~/.ssh/authorized_keys via shell, text editor, echo or redirected output." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [sshd_config(5) (OpenSSH manual, man.openbsd.org)](https://man.openbsd.org/sshd_config) | AuthorizedKeysFile | The default AuthorizedKeysFile is both .ssh/authorized_keys and .ssh/authorized_keys2 | ".ssh/authorized_keys .ssh/authorized_keys2" | yes |
| [sshd_config(5) (OpenSSH manual, man.openbsd.org)](https://man.openbsd.org/sshd_config) | AuthorizedKeysCommand | An AuthorizedKeysCommand is tried after the AuthorizedKeysFile files (keys from another place) | "AuthorizedKeysCommand is tried after the usual AuthorizedKeysFile files" | yes |
| [sshd(8) (OpenSSH manual, man.openbsd.org)](https://man.openbsd.org/sshd) | Options: -T | sshd -T outputs the effective configuration | "output the effective configuration to stdout" | yes |

- Not backed by a quote (judge this yourself): The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

We run sshd with its default AuthorizedKeysFile setting. auditd records every write to `.ssh/authorized_keys` and `.ssh/authorized_keys2` in every home directory, including root's, and to `/etc/skel/.ssh/`. The SIEM links each write to the process that made it within 60 seconds and alerts unless the writer is the account's owner using our key-rotation tool; it raises priority when root writes another user's file or when the write comes from `echo` or a redirect in a shell started by a service. Do we have a blind spot for SSH key persistence?

### Answer

No, for authorized-keys persistence this covers ATT&CK's analytic and the files sshd actually reads. ATT&CK's detection strategy for SSH authorized keys (DET0126, T1098.004) describes adversaries modifying ~/.ssh/authorized_keys via shell, text editor, echo or redirected output, seen in auditd write and execve events. It suggests a short correlation window (e.g., <60s), checking the expected user-to-process link (e.g., root writing to non-root authorized_keys), and covering custom paths such as /etc/skel/.ssh/. Your rule does all three.

Watching authorized_keys2 matters: OpenSSH's manual gives the default AuthorizedKeysFile as ".ssh/authorized_keys .ssh/authorized_keys2", so a watch on the first file alone would miss keys added to the second.

Keep it accurate:
- Recheck the watch list whenever sshd_config changes AuthorizedKeysFile or adds an AuthorizedKeysCommand, because keys can then come from other places.
- Confirm the effective setting with `sshd -T`, which outputs the effective configuration.

Test: as a test account, append a dummy key to authorized_keys2 with echo from a shell and confirm the alert fires; then rotate a key with your tool and confirm it stays quiet.

### Claims to check against the source

1. **Claim:** DET0126 detects T1098.004 SSH Authorized Keys
   **Source says:** "SSH Authorized Keys | T1098.004"

2. **Claim:** Modifying authorized_keys via shell, editor, echo or redirect
   **Source says:** "Adversary attempts to gain persistence by modifying ~/.ssh/authorized_keys via shell, text editor, echo or redirected output."

3. **Claim:** Short correlation window
   **Source says:** "TimeWindow: Temporal window to correlate file writes and suspicious process launches (e.g., <60s)"

4. **Claim:** Expected user-to-process link
   **Source says:** "UserContext: Expected user-to-process correlation (e.g., root writing to non-root authorized_keys)"

5. **Claim:** Custom paths such as /etc/skel/.ssh/
   **Source says:** "TargetPath: Custom SSH path or user home variation (e.g., /etc/skel/.ssh/)"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: I verified all five MITRE quotes against the pinned record. The rule watches both default authorized-key files, links each write to its process, and checks who made the change. That supports the “no blind spot” verdict for the file-based detection described. [MITRE DET0126](https://attack.mitre.org/detectionstrategies/DET0126/) · [OpenSSH authorized-key settings](https://man.openbsd.org/sshd_config#AuthorizedKeysFile) The one clarity point is that /etc/skel/.ssh/ supplies templates for new accounts. The two files sshd checks by default are in each user’s home directory. The proposed lab test was not run.
```

---

## 4. cyber-ldpreload-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0435 Detection Strategy for Hijack Execution Flow: Dynamic Linker Hijacking](https://attack.mitre.org/detectionstrategies/DET0435)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0435 Detection Strategy for Hijack Execution Flow: Dynamic Linker Hijacking](https://attack.mitre.org/detectionstrategies/DET0435/), pinned v20.1 record, fingerprint ddd9537dd989…. Ctrl+F claim 1: "Dynamic Linker Hijacking | T1574.006"; claim 2: "Key signals include execve events with LD_PRELOAD defined, newly created .so files in user directories, and processes hooking libc functions exhibiting abnormal behavior." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [ld.so(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html) | FILES: /etc/ld.so.preload | /etc/ld.so.preload lists shared objects loaded before the program | "File containing a whitespace-separated list of ELF shared objects to be loaded before the program." | yes |
| [ld.so(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html) | FILES: /etc/ld.so.preload | /etc/ld.so.preload has a system-wide effect | "/etc/ld.so.preload has a system-wide effect" | yes |

- Not backed by a quote (judge this yourself): "on production servers, almost any use deserves a look" is Claude's judgment. The test is Claude's own (proposed, not run).
- Concern: the ATT&CK Linux analytic does not name /etc/ld.so.preload; the answer adds it from the ld.so manual (supplemental).
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.


### Question

Our EDR alerts when a new `.so` file is created under /tmp or any home directory. Does that cover LD_PRELOAD hijacking on our production servers?

### Answer

It covers one signal, but not LD_PRELOAD hijacking as a whole: a library can be preloaded from a path you don't watch, and nothing checks whether a process actually started with it. ATT&CK's detection strategy for dynamic linker hijacking (DET0435, T1574.006) lists key signals: execve events with LD_PRELOAD defined, newly created .so files in user directories, and processes hooking libc functions exhibiting abnormal behavior.

Add the missing parts:
- Log execve calls that have LD_PRELOAD or other linker variables set (auditd), or read process environments with osquery.
- Watch for unexpected setting or modification of LD_PRELOAD in shell initialization scripts or environment exports.
- Watch /etc/ld.so.preload as well. The dynamic linker's manual describes it as a list of shared objects to be loaded before the program, with a system-wide effect, so one line there affects every program.
- Correlate a new library with the process that loads it within a set window.
- ATT&CK also lists LD_LIBRARY_PATH and suggests tuning these variables differently for development and production systems; on production servers, almost any use deserves a look.

Test: in a lab, start a harmless program with LD_PRELOAD pointing to a test library in /opt, outside your watched directories, and confirm the new rules alert; today's rule would not.

### Claims to check against the source

1. **Claim:** DET0435 detects T1574.006 Dynamic Linker Hijacking
   **Source says:** "Dynamic Linker Hijacking | T1574.006"

2. **Claim:** Key signals
   **Source says:** "Key signals include execve events with LD_PRELOAD defined, newly created .so files in user directories, and processes hooking libc functions exhibiting abnormal behavior."

3. **Claim:** Shell initialization scripts and exports
   **Source says:** "monitor unexpected setting or modification of LD_PRELOAD in shell initialization scripts or environment exports"

4. **Claim:** auditd execve with linker variables
   **Source says:** "Process Creation (DC0032) auditd:SYSCALL execve with LD_PRELOAD or linker-related environment variables set"

5. **Claim:** osquery process environment
   **Source says:** "Process Metadata (DC0034) linux:osquery process environment variables containing LD_PRELOAD"

6. **Claim:** Tune variables for development vs production
   **Source says:** "WatchedEnvVars: Environment variables like LD_PRELOAD, LD_LIBRARY_PATH. Defenders can tune based on development vs. production systems."

7. **Claim:** Correlation window
   **Source says:** "CorrelationWindow: Timeframe to correlate suspicious library creation with process execution that loads it."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 5. cyber-setuid-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0110 Setuid/Setgid Privilege Abuse Detection (Linux/macOS)](https://attack.mitre.org/detectionstrategies/DET0110)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0110 Setuid/Setgid Privilege Abuse Detection (Linux/macOS)](https://attack.mitre.org/detectionstrategies/DET0110/), pinned v20.1 record, fingerprint 24af32fd584d…. Ctrl+F claim 1: "Setuid and Setgid | T1548.001"; claim 2: "Correlation of chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [chmod(2) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man2/chmod.2.html) | NAME | chmod, fchmod and fchmodat are separate system calls that change permissions | "chmod, fchmod, fchmodat - change permissions of a file" | yes |

- Not backed by a quote (judge this yourself): "a tool may use any of them" is Claude's reasoning from the manual. The list of shipped setuid programs and the test are Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

Our auditd rules record the whole chmod family of system calls (chmod, fchmod and fchmodat) and every execve. The SIEM alerts when a chmod sets the setuid or setgid bit on a file under /tmp, /var/tmp or /home and that file then runs with an effective user ID different from the real user ID within 15 minutes. Is this a sound detection for setuid and setgid abuse from writable paths?

### Answer

Yes, it is a sound detection for that abuse path: it links the permission change to the privileged run, which is the chain ATT&CK describes. ATT&CK's detection strategy for setuid and setgid (DET0110, T1548.001) correlates chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths. Your directories match its suggested scope (/tmp, /home, /var/tmp), and the 15 minutes is the time window it asks you to define. Covering fchmod and fchmodat matters: the Linux manual lists chmod, fchmod and fchmodat as separate system calls that change a file's permissions, and a tool may use any of them.

Keep it strong:
- Add any other user-writable paths on your servers, such as upload or scratch directories, to the scope.
- Keep a list of the setuid programs your distributions ship, so a new setuid file anywhere stands out in a regular review.
- Also review setuid programs run from an unexpected user context, which ATT&CK lists as a signal on its own.

Test: on a lab VM, copy a harmless program to /tmp, set its setuid bit as root, run it as a normal user, and confirm the alert fires; then run `passwd` and confirm it does not.

### Claims to check against the source

1. **Claim:** DET0110 detects T1548.001 Setuid and Setgid
   **Source says:** "Setuid and Setgid | T1548.001"

2. **Claim:** chmod setting the bits, then privileged execution
   **Source says:** "Correlation of chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths."

3. **Claim:** Suggested path scope
   **Source says:** "FilePathScope: Restrict detection to non-standard locations (e.g., /tmp, /home/*, /var/tmp)"

4. **Claim:** Time window between chmod and execution
   **Source says:** "TimeWindow: Time delta between chmod setting setuid/gid and process execution to define a suspicious window"

5. **Claim:** UID != EUID or unexpected user context
   **Source says:** "UserContext: Track execution of setuid binaries where UID != EUID or executed from unexpected user context"

6. **Claim:** auditd chmod and execve
   **Source says:** "Command Execution (DC0064) auditd:SYSCALL chmod, execve"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 6. cyber-sudocache-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0052 Behavioral Detection Strategy for Abuse of Sudo and Sudo Caching](https://attack.mitre.org/detectionstrategies/DET0052)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0052 Behavioral Detection Strategy for Abuse of Sudo and Sudo Caching](https://attack.mitre.org/detectionstrategies/DET0052/), pinned v20.1 record, fingerprint c03ed7dd6328…. Ctrl+F claim 1: "Sudo and Sudo Caching | T1548.003"; claim 2: "Correlate command executions involving 'sudo' with elevated effective user ID (euid=0), especially when tty_tickets is disabled or timestamp_timeout is actively abused." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | Time stamp types: tty | Commands from the same terminal do not require a password for timestamp_timeout minutes (5 by default) | "Commands run from the same terminal will not require a password for timestamp_timeout minutes (5 by default)." | yes |
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | timestamp_type: global | With global, one time stamp record covers all of a user's login sessions | "A single time stamp record is used for all of a user's login sessions, regardless of the terminal or parent process ID." | yes |
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | Boolean Flags: tty_tickets | tty_tickets has been superseded by timestamp_type | "This option has been superseded by the timestamp_type option" | yes |
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | timestamp_type | The default timestamp_type is tty | "The default value is tty." | yes |

- Not backed by a quote (judge this yourself): The two closing outcomes are Claude's structure. Whether this deploy account had a terminal (without one, sudo falls back to per-parent-process records) is not covered by the answer.
- Concern: ATT&CK still names the older tty_tickets flag; current sudo uses timestamp_type (the answer explains both).
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.


### Question

Our auditd data shows a deploy account ran 30 commands through sudo as root in 10 minutes, and it typed its password only once. Is someone abusing sudo's credential caching?

### Answer

There isn't enough evidence to say yet: one password prompt for many sudo commands is how sudo's credential cache normally works, so the count alone proves nothing. The sudoers manual says that commands run from the same terminal will not require a password for timestamp_timeout minutes (5 by default). ATT&CK's detection strategy for sudo and sudo caching (DET0052, T1548.003) correlates sudo command executions with elevated effective user ID (euid=0), especially when tty_tickets is disabled or timestamp_timeout is actively abused.

Check:
1. Whether /etc/sudoers or the files it includes changed recently; ATT&CK watches modification of /etc/sudoers and writes to /var/db/sudo.
2. Whether caching was weakened: an unusually long timestamp_timeout, or timestamp_type set to global, where one time stamp record covers all of a user's login sessions, regardless of the terminal. The tty_tickets flag that ATT&CK names has been superseded by timestamp_type, whose default is tty.
3. Whether the 30 commands match the deploy account's approved scripts, the command allowlist ATT&CK suggests.

If the settings are unchanged and the commands are the usual deployment steps, this is ordinary caching. If the sudoers settings were weakened or the commands are unusual, treat it as possible privilege abuse and investigate the account.

### Claims to check against the source

1. **Claim:** DET0052 detects T1548.003 Sudo and Sudo Caching
   **Source says:** "Sudo and Sudo Caching | T1548.003"

2. **Claim:** sudo with euid=0, tty_tickets disabled or timestamp_timeout abused
   **Source says:** "Correlate command executions involving 'sudo' with elevated effective user ID (euid=0), especially when tty_tickets is disabled or timestamp_timeout is actively abused."

3. **Claim:** sudoers modification and /var/db/sudo writes
   **Source says:** "execve call for modification of /etc/sudoers or writing to /var/db/sudo"

4. **Claim:** Allowlist of approved admin scripts
   **Source says:** "command_allowlist: Filter benign sudo usage (e.g., approved admin scripts)"

5. **Claim:** Tune the session duration
   **Source says:** "timestamp_timeout_threshold: Tune the valid sudo session duration to reduce false positives"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 7. cyber-kmod-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0450 Detection Strategy for Kernel Modules and Extensions Autostart Execution](https://attack.mitre.org/detectionstrategies/DET0450)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0450 Detection Strategy for Kernel Modules and Extensions Autostart Execution](https://attack.mitre.org/detectionstrategies/DET0450/), pinned v20.1 record, fingerprint 36576e8a12c2…. Ctrl+F claim 1: "Kernel Modules and Extensions | T1547.006"; claim 2: "Monitor kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules." (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "an attacker who gains root can load a malicious module, such as a rootkit" and "limiting module loading to root reduces who can do it, but does not show when" are Claude's explanation. The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


### Question

Our hardening guide says only root can load kernel modules, so we decided not to log `insmod`, `modprobe` or changes under /lib/modules. Does that leave a gap?

### Answer

Yes, it leaves a real gap: an attacker who gains root can load a malicious module, such as a rootkit, and you would have no record of it. Limiting module loading to root reduces who can do it, but it does not show when it happens. ATT&CK's detection strategy for kernel modules (DET0450, T1547.006) monitors kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules.

Restore the detection:
- Log execution of insmod, modprobe and rmmod with auditd, and alert on module activity outside approved change windows or by unexpected users.
- Watch /lib/modules for new or changed .ko files (auditd or osquery), adjusting the paths for your kernel versions and distributions.
- Correlate module activity with installation of kernel headers, compilation commands, or downloads of .ko files, which often come before a custom module.
- Investigate unsigned module loading and repeated load attempts, which ATT&CK lists as anomalies.

Test: during a lab change window, load and unload a harmless module with modprobe and confirm both events reach the SIEM; then repeat outside the window and confirm the alert fires.

### Claims to check against the source

1. **Claim:** DET0450 detects T1547.006 Kernel Modules and Extensions
   **Source says:** "Kernel Modules and Extensions | T1547.006"

2. **Claim:** Monitor load/unload via modprobe, insmod, rmmod or /lib/modules
   **Source says:** "Monitor kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules."

3. **Claim:** Correlate with headers, compilation and .ko downloads
   **Source says:** "Correlate with installation of kernel headers, compilation commands, or downloads of .ko files."

4. **Claim:** Unsigned or repeated module loads
   **Source says:** "Detect anomalies in unsigned module loading or repeated module load attempts under non-root users."

5. **Claim:** Alert outside approved change windows
   **Source says:** "TimeWindow: Limit alerts to module activity outside approved change windows"

6. **Claim:** osquery: new or changed .ko files in /lib/modules
   **Source says:** "File Modification (DC0061) linux:osquery New or modified kernel object files (.ko) within /lib/modules directory"

7. **Claim:** Adjust paths per kernel version or distro
   **Source says:** "FilePathRegex: Adjust regex pattern for directories to monitor depending on kernel version or distro"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 8. cyber-bashrc-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0020 Detect Shell Configuration Modification for Persistence via Event-Triggered Execution](https://attack.mitre.org/detectionstrategies/DET0020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0020 Detect Shell Configuration Modification for Persistence via Event-Triggered Execution](https://attack.mitre.org/detectionstrategies/DET0020/), pinned v20.1 record, fingerprint 8a2c7cabd924…. Ctrl+F claim 1: "Unix Shell Configuration Modification | T1546.004"; claim 2: "Detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Bash Startup Files (GNU Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html) | Invoked as an interactive login shell | A login shell reads /etc/profile, then the first of ~/.bash_profile, ~/.bash_login and ~/.profile | "it looks for ~/.bash_profile, ~/.bash_login, and ~/.profile, in that order, and reads and executes commands from the first one that exists and is readable." | yes |
| [Bash Startup Files (GNU Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html) | Invoked as an interactive login shell | A login shell reads ~/.bash_logout when it exits | "Bash reads and executes commands from the file ~/.bash_logout, if it exists." | yes |
| [Bash Startup Files (GNU Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html) | Invoked as an interactive non-login shell | An interactive non-login shell reads ~/.bashrc | "it reads and executes commands from ~/.bashrc, if that file exists." | yes |

- Not backed by a quote (judge this yourself): /etc/bash.bashrc on Debian and the scripts sourced by /etc/profile are part of the scenario (your environment), not taken from a source. "Creating a missing ~/.bash_profile would make bash skip the others" is Claude's inference from the bash manual's "first one that exists" rule. The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

All accounts on our servers use bash. We monitor writes, renames and deletions of /etc/profile and every script it sources, /etc/bash.bashrc (which bash on our Debian servers also reads), and ~/.bash_profile, ~/.bash_login, ~/.profile, ~/.bashrc and ~/.bash_logout for every account, including root and service accounts. An alert fires when a change is followed, within five minutes of the next shell start, by an unexpected program or a new outbound connection. Is anything missing from our shell-configuration persistence detection?

### Answer

No, for bash on these servers the file list and the follow-up check cover what ATT&CK's analytic looks for. ATT&CK's detection strategy for Unix shell configuration modification (DET0020, T1546.004) detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login. Your list also matches the bash manual: a login shell reads /etc/profile, then the first of ~/.bash_profile, ~/.bash_login and ~/.profile that exists; an interactive non-login shell reads ~/.bashrc; and a login shell reads ~/.bash_logout when it exits. Watching all three login files matters, because creating a missing ~/.bash_profile would make bash skip the others.

Keep it accurate:
- Keep root and service accounts in scope; ATT&CK names them as roles worth targeting in its TargetUser element.
- Watch the directories /etc/profile sources from for new files, not only the scripts already there.
- If another shell such as zsh is installed later, add its startup files before anyone uses it.

Test: as a test account, add a line to ~/.profile that starts a harmless program, open a login shell, and confirm the alert fires; then log in as an account with no changes and confirm nothing fires.

### Claims to check against the source

1. **Claim:** DET0020 detects T1546.004 Unix Shell Configuration Modification
   **Source says:** "Unix Shell Configuration Modification | T1546.004"

2. **Claim:** Startup/logout script changes followed by anomalous execution or connections
   **Source says:** "Detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login."

3. **Claim:** auditd open, write, rename and unlink
   **Source says:** "File Modification (DC0061) auditd:SYSCALL AUDIT_SYSCALL (open, write, rename, unlink)"

4. **Claim:** Time window after shell start
   **Source says:** "TimeWindow: Defines how soon after shell startup process execution or network activity is considered suspicious."

5. **Claim:** Root or service accounts as target roles
   **Source says:** "TargetUser: Limits detection to specific user accounts or roles such as root or service accounts."

6. **Claim:** Network activity after the shell starts
   **Source says:** "Network Traffic Content (DC0085) NSM:Flow unexpected network activity initiated shortly after shell session starts"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 9. cyber-shadowread-001

**incident_response / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0446 Credential Access via /etc/passwd and /etc/shadow Parsing](https://attack.mitre.org/detectionstrategies/DET0446)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0446 Credential Access via /etc/passwd and /etc/shadow Parsing](https://attack.mitre.org/detectionstrategies/DET0446/), pinned v20.1 record, fingerprint 8d4ecf09408a…. Ctrl+F claim 1: "/etc/passwd and /etc/shadow | T1003.008"; claim 2: "This may involve access to the files directly via command-line utilities (e.g., cat, less), creation of backup copies, or parsing through post-exploitation frameworks." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [shadow(5) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man5/shadow.5.html) | DESCRIPTION | /etc/shadow must not be readable by regular users | "This file must not be readable by regular users if password security is to be maintained." | yes |

- Not backed by a quote (judge this yourself): "the timing suggests the web application may have been exploited", reading the success from the auditd record, and the response steps are Claude's own; the auditd record fields were not checked against an auditd manual.
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


### Question

Our auditd alert shows `awk` opening /etc/shadow for reading, running as the web server account www-data, two minutes after a burst of errors in the web application's log. Is this a problem?

### Answer

Yes, treat it as a likely security incident: a web server account has no normal reason to read /etc/shadow, and the timing after application errors suggests the web application may have been exploited. The shadow file's manual says it must not be readable by regular users if password security is to be maintained. So either the read succeeded because permissions or privileges are wrong, or it failed and still shows someone trying. ATT&CK's detection strategy for /etc/passwd and /etc/shadow (DET0446, T1003.008) describes reads via command-line utilities, creation of backup copies, and anomalous read behaviors tied to non-root or unusual users.

Next steps:
1. Check whether the open succeeded, using the auditd record's result, and check the file's current owner and mode.
2. Trace the process tree: what started awk under www-data, and which web request came just before.
3. Look for copies of the file and for outbound transfers after the read.
4. If the read succeeded, treat the password hashes as exposed: change the affected passwords and isolate the host while you investigate.

Test after the fix: on a lab host, run the same awk read as www-data and confirm it is denied and still alerts.

### Claims to check against the source

1. **Claim:** DET0446 detects T1003.008 /etc/passwd and /etc/shadow
   **Source says:** "/etc/passwd and /etc/shadow | T1003.008"

2. **Claim:** Reads via utilities, backup copies or frameworks
   **Source says:** "This may involve access to the files directly via command-line utilities (e.g., cat, less), creation of backup copies, or parsing through post-exploitation frameworks."

3. **Claim:** Correlation of elevated execution, sensitive reads and unusual users
   **Source says:** "Multi-event correlation includes elevated process execution, file access/read on sensitive paths, and anomalous read behaviors tied to non-root or unusual users."

4. **Claim:** auditd open and read
   **Source says:** "File Access (DC0055) auditd:SYSCALL open, read"

5. **Claim:** The executable varies, for example awk
   **Source says:** "exe: Executable name used to access credentials (e.g., cat, cp, awk); can vary across environments"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 10. cyber-pam-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0454 Detect Malicious Modification of Pluggable Authentication Modules (PAM)](https://attack.mitre.org/detectionstrategies/DET0454)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0454 Detect Malicious Modification of Pluggable Authentication Modules (PAM)](https://attack.mitre.org/detectionstrategies/DET0454/), pinned v20.1 record, fingerprint aa7294fb239b…. Ctrl+F claim 1: "Pluggable Authentication Modules | T1556.003"; claim 2: "Detects unauthorized modifications to PAM configuration files or shared object modules." (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "up to a week" follows from the weekly schedule. Comparing module hashes with the package manager's records and the test are Claude's own (proposed, not run).
- Concern: PAM module paths differ between distributions; ATT&CK's /lib/security/ is only an example, and the answer says to check the real path.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

We run a file integrity check on /etc/pam.d/ every Sunday night. Is that enough to catch a backdoored PAM setup?

### Answer

No, it is not enough: a weekly check of the configuration alone misses changed module files and can leave a backdoor working for up to a week. ATT&CK's detection strategy for PAM (DET0454, T1556.003) detects unauthorized modifications to PAM configuration files or shared object modules. It correlates file modification events under /etc/pam.d/ or /lib/security/ with unusual authentication activity such as multiple simultaneous logins, off-hours logins, or logons without corresponding physical/VPN access.

Close the gaps:
- Watch the module directories as well as /etc/pam.d/. ATT&CK gives /lib/security/ as an example; check where your distribution actually installs PAM modules and monitor those paths.
- Record changes as they happen with auditd (open and write, plus the execve of the process that made them), instead of once a week.
- Correlate any change with the logins that follow, against each account's normal login frequency and systems.
- Compare module hashes with the files your package manager installed, so a replaced module stands out.

Test: on a lab VM, add a comment line to a file in /etc/pam.d/ and create a test file in the module directory, and confirm both alerts arrive within minutes, not on Sunday.

### Claims to check against the source

1. **Claim:** DET0454 detects T1556.003 Pluggable Authentication Modules
   **Source says:** "Pluggable Authentication Modules | T1556.003"

2. **Claim:** Configuration files or shared object modules
   **Source says:** "Detects unauthorized modifications to PAM configuration files or shared object modules."

3. **Claim:** Correlation with unusual authentication
   **Source says:** "Correlates file modification events under /etc/pam.d/ or /lib/security/ with unusual authentication activity such as multiple simultaneous logins, off-hours logins, or logons without corresponding physical/VPN access."

4. **Claim:** auditd open/write and execve
   **Source says:** "File Modification (DC0061) auditd:SYSCALL open, write; Process Creation (DC0032) auditd:SYSCALL execve"

5. **Claim:** Monitored configuration and module directories
   **Source says:** "MonitoredPaths: List of PAM configuration and module directories monitored (e.g., /etc/pam.d/, /lib/security/)."

6. **Claim:** Baseline of login frequency and systems
   **Source says:** "BaselineAccounts: Expected login frequency and systems per user account; deviations may indicate compromise."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 4
CLARITY: 4
NOTES: MITRE covers both PAM configuration and module files. The one-week delay applies to a persistent change in a monitored configuration file. A change confined to an unmonitored module could go undetected indefinitely. The answer identifies both gaps. [MITRE DET0454](https://attack.mitre.org/detectionstrategies/DET0454/)
```

---

## 11. cyber-sshguess-001

**linux_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0551 Password Guessing via Multi-Source Authentication Failure Correlation](https://attack.mitre.org/detectionstrategies/DET0551)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0551 Password Guessing via Multi-Source Authentication Failure Correlation](https://attack.mitre.org/detectionstrategies/DET0551/), pinned v20.1 record, fingerprint 656a533e4afd…. Ctrl+F claim 1: "Password Guessing | T1110.001"; claim 2: "Repeated failed SSH login attempts followed by a possible success from the same remote host" (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The three "keep it strong" points and the test are Claude's own (proposed, not run). The other patterns (many sources, password spraying) are only named, not sourced.
- Concern: ATT&CK words the threshold as "consecutive failures"; the scenario counts failures in a 2-minute window. Judge whether that difference matters.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

Our SSH servers listen on port 2222. The SIEM parses sshd's "Failed password" lines from syslog and alerts when one remote host has more than 5 failures in 2 minutes on that port, with a lower threshold for root and service accounts, and it raises the alert to high priority if the same host then logs in successfully. Is this a sound detection for SSH password guessing?

### Answer

Yes, for password guessing from a single host it is sound: it counts failures per source and watches for the success that matters most. ATT&CK's detection strategy for password guessing (DET0551, T1110.001) looks on Linux for repeated failed SSH login attempts followed by a possible success from the same remote host, using sshd's "Failed password" entries in syslog. Your choices match its tuning points: a port scope for SSH moved from the default, a closer watch on high-value users such as root and service accounts, and a threshold like >5 in 2 minutes.

Keep it strong:
- Treat a success after failures as an incident to confirm with the account owner, not only as a higher priority.
- Alert when the "Failed password" lines stop arriving, so a broken log feed does not look like a quiet night.
- Guesses spread across many source hosts, or one password tried against many accounts, are different patterns that this per-host count will not catch; give them their own rules.

Test: from a lab client, send six wrong passwords to a test account within two minutes, then log in correctly, and confirm the high-priority alert fires.

### Claims to check against the source

1. **Claim:** DET0551 detects T1110.001 Password Guessing
   **Source says:** "Password Guessing | T1110.001"

2. **Claim:** Failures followed by a possible success from the same host
   **Source says:** "Repeated failed SSH login attempts followed by a possible success from the same remote host"

3. **Claim:** sshd Failed password in syslog
   **Source says:** "User Account Authentication (DC0002) linux:syslog sshd[pid]: Failed password"

4. **Claim:** Port scope for SSH on a non-standard port
   **Source says:** "PortScope: Can be tuned to non-standard ports if SSH is moved from default"

5. **Claim:** High-value users such as root and service accounts
   **Source says:** "UserScope: Filter high-value or restricted users (e.g., root, service)"

6. **Claim:** Threshold such as >5 in 2 minutes
   **Source says:** "AttemptThreshold: Number of consecutive failures before flagging (e.g., >5 in 2 minutes)"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 12. cyber-histclear-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0165 Behavioral Detection of Command History Clearing](https://attack.mitre.org/detectionstrategies/DET0165)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0165 Behavioral Detection of Command History Clearing](https://attack.mitre.org/detectionstrategies/DET0165/), pinned v20.1 record, fingerprint d4a3a22c0eec…. Ctrl+F claim 1: "Clear Command History | T1070.003"; claim 2: "Detects adversary behavior clearing command history via `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Bash History Facilities (GNU Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Bash-History-Facilities.html) | History saved at exit | Bash writes the history list to $HISTFILE when a shell with history enabled exits | "When a shell with history enabled exits, Bash copies the last $HISTSIZE entries from the history list to the file named by $HISTFILE." | yes |
| [Bash History Facilities (GNU Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Bash-History-Facilities.html) | History saved at exit | With HISTFILE unset or null, history is not saved | "If HISTFILE is unset or null, or if the history file is unwritable, the history is not saved." | yes |
| [Bash History Builtins (GNU Bash Reference Manual)](https://www.gnu.org/software/bash/manual/html_node/Bash-History-Builtins.html) | 9.2 Bash History Builtins | history is one of bash's builtin commands | "Bash provides two builtin commands which manipulate the history list and history file." | yes |

- Not backed by a quote (judge this yourself): "a shell killed with SIGKILL never reaches that step" and "history -c does not create an execve record of its own" are Claude's inferences from the bash manual (history is saved at exit; history is a builtin). The checks are Claude's structure.
- Concern: ATT&CK's log sources pair `history -c` with auditd execve, but `history` is a bash builtin and does not start a new program. The answer says so; judge whether to flag this source wording, like the Sysmon Event ID 2 case.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.


### Question

During a review, we found that root's ~/.bash_history on a database server has no entries from yesterday, although an administrator says they worked there as root. Did someone clear the history to hide what they did?

### Answer

I can't tell from the history file alone: clearing is one explanation, but bash also fails to save history in ordinary cases. The bash manual says bash copies the history list to the file named by $HISTFILE when a shell with history enabled exits, and that if HISTFILE is unset or null, the history is not saved. A shell that never exits normally, for example one killed with SIGKILL, never reaches that step. ATT&CK's detection strategy for clearing command history (DET0165, T1070.003) looks for `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login.

Check:
1. auditd file events for ~/.bash_history: was it deleted, truncated or replaced, and by which process?
2. Whether HISTFILE or other history settings were changed in root's startup files or in that session.
3. How the session ended, from the login and logout records.
4. What else shows the administrator's work, such as sudo logs and auditd execve records for that time.

`history` is a bash builtin, so `history -c` runs inside the shell and does not create an execve record of its own; the file and HISTFILE checks carry more weight.

If the file was truncated or HISTFILE was unset soon after login, treat it as likely clearing and widen the investigation.

### Claims to check against the source

1. **Claim:** DET0165 detects T1070.003 Clear Command History
   **Source says:** "Clear Command History | T1070.003"

2. **Claim:** history -c, deleting or modifying ~/.bash_history, HISTFILE manipulation
   **Source says:** "Detects adversary behavior clearing command history via `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login."

3. **Claim:** auditd execve and PATH
   **Source says:** "Process Creation (DC0032) auditd:SYSCALL execve; File Deletion (DC0040) auditd:SYSCALL PATH"

4. **Claim:** Clearing shortly after login
   **Source says:** "TimeWindow: Detect shell history clearing shortly after login or command execution."

5. **Claim:** Elevated sessions without history
   **Source says:** "UserContext: Elevated shell sessions (e.g., root or sudo) without command history may be more suspicious."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 13. cyber-phpfpm-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0394 Web Shell Detection via Server Behavior and File Execution Chains](https://attack.mitre.org/detectionstrategies/DET0394)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0394 Web Shell Detection via Server Behavior and File Execution Chains](https://attack.mitre.org/detectionstrategies/DET0394/), pinned v20.1 record, fingerprint 56bbcecb68f6…. Ctrl+F claim 1: "Web Shell | T1505.003"; claim 2: "File creation of unauthorized script (e.g., .php, .sh) in /var/www/html followed by execution of unexpected system utilities (e.g., curl, bash, nc) by apache/nginx" (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [FastCGI Process Manager (FPM) (PHP Manual)](https://www.php.net/manual/en/install.fpm.php) | Introduction | FPM is a PHP FastCGI implementation | "FPM (FastCGI Process Manager) is a primary PHP FastCGI implementation" | yes |
| [FastCGI Process Manager (FPM) (PHP Manual)](https://www.php.net/manual/en/install.fpm.php) | Introduction (feature list) | FPM pools start workers with their own uid/gid | "pools that give ability to start workers with different uid/gid/chroot/environment" | yes |

- Not backed by a quote (judge this yourself): "a command started by a PHP web shell has a php-fpm worker as its parent, not nginx" is Claude's explanation of how PHP-FPM works; the PHP manual supports that FPM runs PHP in its own worker pools, not the parent relationship itself. The test is Claude's own (proposed, not run).
- Concern: ATT&CK's Linux analytic names only apache/nginx as parents, which misses PHP-FPM setups (ATT&CK's separate DET0080 does list php-fpm). Judge whether to flag this source wording.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


### Question

Our web shell rule alerts when an `nginx` process starts `sh`, `bash` or `python`. The site's PHP code runs under PHP-FPM behind nginx. Does that leave a gap?

### Answer

Yes, it leaves a gap: with PHP-FPM, PHP code runs in PHP-FPM's own worker processes, so a command started by a PHP web shell has a php-fpm worker as its parent, not nginx, and your rule never matches it. PHP's manual describes FPM (FastCGI Process Manager) as a PHP FastCGI implementation whose pools start workers with their own uid/gid. ATT&CK's detection strategy for web shells (DET0394, T1505.003) looks on Linux for file creation of unauthorized script (e.g., .php, .sh) in /var/www/html followed by execution of unexpected system utilities (e.g., curl, bash, nc) by apache/nginx.

Fix the rule:
- Include the php-fpm worker processes as parents, alongside nginx, and add utilities such as curl and nc to the children you watch.
- Record new files in the web root with auditd, and correlate a new script with a process start within a few seconds.
- Watch POST requests to .php files with high-entropy bodies in your network data; ATT&CK notes encoded shells may exceed that threshold.
- Set the web root path for your hosts, since ATT&CK notes it varies by distro and hosting configuration.

Test: on a staging server, place a harmless PHP test page that runs `id`, request it, confirm the alert fires with php-fpm as the parent, and remove the page.

### Claims to check against the source

1. **Claim:** DET0394 detects T1505.003 Web Shell
   **Source says:** "Web Shell | T1505.003"

2. **Claim:** New script in the web root, then unexpected utilities by apache/nginx
   **Source says:** "File creation of unauthorized script (e.g., .php, .sh) in /var/www/html followed by execution of unexpected system utilities (e.g., curl, bash, nc) by apache/nginx"

3. **Claim:** auditd new file in the web root
   **Source says:** "File Creation (DC0039) auditd:SYSCALL new file created in /var/www/html, /srv/http, or similar web root"

4. **Claim:** POST requests with high-entropy bodies
   **Source says:** "Network Traffic Content (DC0085) NSM:Flow POST requests to .php, .jsp, .aspx files with high entropy body"

5. **Claim:** Encoded shells may exceed the entropy threshold
   **Source says:** "PayloadEntropyThreshold: Base64 or XOR encoded shells may exceed this value"

6. **Claim:** Web root varies
   **Source says:** "WebRootPath: Web server root varies by distro and hosting configuration"

7. **Claim:** Correlate file creation with process spawn
   **Source says:** "TimeWindow: Correlate file creation with process spawn within X seconds"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 14. cyber-cryptominer-001

**incident_response / beginner / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0267 Resource Hijacking Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0267)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0267 Resource Hijacking Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0267/), pinned v20.1 record, fingerprint c49de7359446…. Ctrl+F claim 1: "Resource Hijacking | T1496"; claim 2: "Abnormal CPU/memory usage by unauthorized processes with outbound connections to known mining pools or using cron jobs/scripts to maintain persistence." (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): Comparing with CI logs and the two closing outcomes are Claude's own steps.
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.


### Question

On a Linux build server, a process named `node` has used nearly all CPU for three hours. Is it a cryptominer?

### Answer

That depends on evidence the CPU graph doesn't show: heavy CPU use fits a long build or test run as well as mining, so the usage alone cannot decide it. ATT&CK's detection strategy for resource hijacking (DET0267, T1496) looks on Linux for abnormal CPU/memory usage by unauthorized processes with outbound connections to known mining pools or using cron jobs/scripts to maintain persistence.

Check:
1. Where the binary runs from. A build tool lives in your toolchain path; ATT&CK's example of a suspicious location is /tmp/.xmr.
2. Whether the process belongs to a build job: compare its parent process and start time with your CI logs.
3. Its network connections, compared with lists of known mining domains or proxies.
4. Whether a cron job or script keeps restarting it, which ATT&CK names as a persistence sign.
5. The normal CPU baseline for this server, so you know how unusual three hours really is.

If the binary sits in an unusual path, matches no build job, or talks to a mining pool, treat it as hijacking: isolate the server, keep a copy of the binary, and find out how it got there. If it matches a build job and its connections are normal, it is likely a heavy build, and the baseline should reflect it.

### Claims to check against the source

1. **Claim:** DET0267 detects T1496 Resource Hijacking
   **Source says:** "Resource Hijacking | T1496"

2. **Claim:** Abnormal CPU with mining-pool connections or cron persistence
   **Source says:** "Abnormal CPU/memory usage by unauthorized processes with outbound connections to known mining pools or using cron jobs/scripts to maintain persistence."

3. **Claim:** Suspicious binary location such as /tmp/.xmr
   **Source says:** "ProcessPath: Location of resource-heavy binaries (e.g., /tmp/.xmr)"

4. **Claim:** CPU baseline
   **Source says:** "CPUThreshold: Acceptable baseline for CPU overuse"

5. **Claim:** Known mining domains or IPs
   **Source says:** "KnownMiningDomains: List of domains/IPs for known cryptomining services"

6. **Claim:** Outbound traffic to mining pools or proxies
   **Source says:** "Network Traffic Flow (DC0078) NSM:Flow Outbound traffic to mining pools or proxies"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 15. cyber-containerescape-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0219 Detection Strategy for Escape to Host](https://attack.mitre.org/detectionstrategies/DET0219)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0219 Detection Strategy for Escape to Host](https://attack.mitre.org/detectionstrategies/DET0219/), pinned v20.1 record, fingerprint 1b3bdd0c52a7…. Ctrl+F claim 1: "Escape to Host | T1611"; claim 2: "Detection of Linux container escape attempts via syscalls (`unshare`, `keyctl`, `mount`) or process execution outside container namespaces." (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The three "keep it working" points and the nsenter test are Claude's own (proposed, not run). That nsenter uses setns was not checked against a manual.
- Concern: "secure" is scoped to the escape behavior in ATT&CK's analytic; other container risks (for example image or orchestration abuse) are separate techniques.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

On our container hosts, auditd records unshare, mount, keyctl and setns calls made by containerized processes, compared against a per-workload list of expected syscalls. Host process events record each process's container namespaces. The SIEM alerts when an unexpected call is followed within 60 seconds by a host-level process outside the container's namespaces or a change to a host file. Is there a hole in our container-escape detection?

### Answer

No, for the escape behavior ATT&CK describes, this design has the parts it needs: the suspicious syscall, a baseline, and the link to activity on the host. ATT&CK's detection strategy for escape to host (DET0219, T1611) detects Linux container escape attempts via syscalls (`unshare`, `keyctl`, `mount`) or process execution outside container namespaces. It suggests correlating unusual system calls from containerized processes with subsequent process creation on the host or modification of host resources. Your per-workload list is its syscall whitelist, your namespace-aware host process events match its process-creation source, and your 60 seconds matches its example correlation window.

Keep it working:
- Update each workload's expected-syscall list when its image changes, so new legitimate calls do not bury real alerts.
- For workloads that should never make these calls, such as plain web services, alert on the syscall alone instead of waiting for the host-side event.
- Check that the audit rules still load after kernel or runtime upgrades, so the syscall records keep arriving.

Test: in a lab, run a privileged test container that shares the host's PID namespace, use nsenter to run `id` in the host's namespaces, and confirm the alert fires; then confirm normal container starts stay quiet.

### Claims to check against the source

1. **Claim:** DET0219 detects T1611 Escape to Host
   **Source says:** "Escape to Host | T1611"

2. **Claim:** Escape via unshare, keyctl, mount or execution outside namespaces
   **Source says:** "Detection of Linux container escape attempts via syscalls (`unshare`, `keyctl`, `mount`) or process execution outside container namespaces."

3. **Claim:** Correlate syscalls with host process creation or host changes
   **Source says:** "Defenders may correlate unusual system calls from containerized processes with subsequent process creation on the host or modification of host resources."

4. **Claim:** auditd syscalls including setns
   **Source says:** "OS API Execution (DC0021) auditd:SYSCALL unshare, mount, keyctl, setns syscalls executed by containerized processes"

5. **Claim:** Process creation linked to container namespaces
   **Source says:** "Process Creation (DC0032) linux:Sysmon process creation events linked to container namespaces executing host-level binaries"

6. **Claim:** Expected syscalls per workload
   **Source says:** "SyscallWhitelist: Expected syscalls by containerized workloads. Deviations may signal an escape attempt."

7. **Claim:** 60-second example window
   **Source says:** "TimeWindow: Defines correlation window (e.g., 60s) between suspicious syscalls and follow-on host process activity."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 16. cyber-binaryfim-001

**linux_security / intermediate / log_analysis**  ·  checks: **FLAG**

Source: [MITRE ATT&CK DET0336 Detect Compromise of Host Software Binaries](https://attack.mitre.org/detectionstrategies/DET0336)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0336 Detect Compromise of Host Software Binaries](https://attack.mitre.org/detectionstrategies/DET0336/), pinned v20.1 record, fingerprint df61ac1f1a97…. Ctrl+F claim 1: "Compromise Host Software Binary | T1554"; claim 2: "Detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories." (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): Storing hashes off the server, the refresh rule, /usr/local/bin and the test are Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


- FLAG: source wording: this ATT&CK record lists Sysmon EventCode=2 as "File Modification", but Sysmon Event ID 2 is "A process changed a file creation time" (Microsoft Sysmon docs); file overwrites are Event ID 11. Do not repeat the mapping as fact; check every sentence that uses it. The answer does not mention Event ID 2

### Question

We keep golden SHA-256 hashes for everything in /usr/bin, /usr/sbin, /bin and /opt/apps, refreshed only from approved package updates. auditd logs open-for-write and write calls in those directories, and the SIEM alerts when a binary changes outside an update window, especially if an unexpected process run or service restart follows. Is this a sound way to catch tampered host binaries?

### Answer

Yes, this is a sound way to catch tampering with the binaries in those directories: you have both the change event and an independent check against known-good hashes. ATT&CK's detection strategy for compromised host software binaries (DET0336, T1554) detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories, and correlates file integrity monitoring (FIM) events with unexpected process executions or service restarts. Your directory list is its WatchedDirectories element, and your golden hashes are its BaselineHashes.

Keep it trustworthy:
- Store the golden hashes where an attacker on the server cannot change them, such as a separate system, and run the comparison from there.
- Refresh baselines only from approved updates, so a tampered file is never accepted as the new normal.
- Add any other directories your applications run binaries from, such as /usr/local/bin, to both the hash list and the audit rules.

Test: on a lab server, replace a harmless binary in /opt/apps outside an update window and confirm the alert fires; then run an approved package update and confirm the baseline refresh stays quiet.

### Claims to check against the source

1. **Claim:** DET0336 detects T1554 Compromise Host Software Binary
   **Source says:** "Compromise Host Software Binary | T1554"

2. **Claim:** Monitor /usr/bin, /bin and other privileged directories
   **Source says:** "Detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories."

3. **Claim:** Correlate FIM with unexpected executions or restarts
   **Source says:** "Correlates file integrity monitoring (FIM) events with unexpected process executions or service restarts."

4. **Claim:** Customizable watched directories
   **Source says:** "WatchedDirectories: Customize monitored directories (e.g., /usr/bin, /usr/sbin, /opt/apps) for binary tampering"

5. **Claim:** Golden file hashes
   **Source says:** "BaselineHashes: Maintain golden file hashes for integrity validation"

6. **Claim:** auditd open and write
   **Source says:** "File Modification (DC0061) auditd:SYSCALL open, write"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 17. cyber-systemdtimer-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0231 Behavioral Detection of Systemd Timer Abuse for Scheduled Execution](https://attack.mitre.org/detectionstrategies/DET0231)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK DET0231 Behavioral Detection of Systemd Timer Abuse for Scheduled Execution](https://attack.mitre.org/detectionstrategies/DET0231/), pinned v20.1 record, fingerprint 3db7f95c5060…. Ctrl+F claim 1: "Systemd Timers | T1053.006"; claim 2: "Detects adversarial abuse of systemd timers by correlating file creation/modification of .timer and .service units in system directories with the execution of abnormal child processes launched by 'systemd' (PID 1), especially as root." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [systemd-analyze(1) (systemd manual, freedesktop.org)](https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html) | systemd-analyze unit-paths | unit-paths lists every directory units, overrides and symlinks may be loaded from | "This command outputs a list of all directories from which unit files, .d overrides, and .wants, .requires symlinks may be loaded." | yes |
| [systemd-analyze(1) (systemd manual, freedesktop.org)](https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html) | systemd-analyze unit-paths (Example 8) | The list includes runtime paths under /run | "/run/systemd/transient" | yes |
| [systemd-analyze(1) (systemd manual, freedesktop.org)](https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html) | systemd-analyze unit-paths | The list is compiled into systemd-analyze itself | "Note that this verb prints the list that is compiled into systemd-analyze itself" | yes |

- Not backed by a quote (judge this yourself): "systemd-run execve records show timers created on the command line" is Claude's reading of ATT&CK's systemd-run log source. The test is Claude's own (proposed, not run).
- Concern: ATT&CK's log source lists only two unit directories; the answer calls this a gap that the unit-paths list closes.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

We build our watch list from `systemd-analyze unit-paths` (system and `--user`) on each image, so auditd records creat, open and write in every directory systemd loads units from. We also log execve of systemctl and systemd-run. The SIEM alerts on a new timer that fires more often than every 5 minutes, on timers or services created by non-root users outside an allowed list, and on children of PID 1 that match no known unit. Are we missing anything for systemd timer abuse?

### Answer

No, for timer-based scheduling this covers what ATT&CK's analytic correlates, and your path list closes a gap the analytic leaves open. ATT&CK's detection strategy for systemd timers (DET0231, T1053.006) correlates file creation/modification of .timer and .service units in system directories with the execution of abnormal child processes launched by systemd (PID 1), especially as root. Its log sources name /etc/systemd/system and /usr/lib/systemd/system, but systemd loads units from more places: systemd-analyze's manual says unit-paths outputs a list of all directories from which unit files, .d overrides, and .wants, .requires symlinks may be loaded, including runtime paths under /run. Building the watch list from that output covers them.

Keep it accurate:
- Regenerate the list whenever the systemd version or image changes; the manual notes that the list is compiled into systemd-analyze itself.
- Keep the systemd-run execve records, which show timers created on the command line.
- Review the 5-minute threshold and the PID 1 rule for known benign cases, which ATT&CK lists as tunable.

Test: as a test account, create a user timer that runs a harmless script every minute and confirm the alert fires; then confirm an approved package's timer stays quiet.

### Claims to check against the source

1. **Claim:** DET0231 detects T1053.006 Systemd Timers
   **Source says:** "Systemd Timers | T1053.006"

2. **Claim:** .timer/.service changes plus abnormal children of PID 1
   **Source says:** "Detects adversarial abuse of systemd timers by correlating file creation/modification of .timer and .service units in system directories with the execution of abnormal child processes launched by 'systemd' (PID 1), especially as root."

3. **Claim:** The log source names two directories
   **Source says:** "File Creation (DC0039) auditd:SYSCALL creat, open, write on /etc/systemd/system and /usr/lib/systemd/system"

4. **Claim:** execve of systemctl and systemd-run
   **Source says:** "Process Creation (DC0032) auditd:SYSCALL execve logging for /usr/bin/systemctl and systemd-run"

5. **Claim:** Unusually frequent timers (< 5 minutes)
   **Source says:** "TimerIntervalThreshold: The interval threshold used to determine if a newly created timer is unusually frequent or immediate (e.g., < 5 minutes)."

6. **Claim:** PID 1 parent, tunable for benign cases
   **Source says:** "ParentProcessID: Whether the child process has a parent PID of 1, indicating systemd as the invoker. Can be tuned to include known benign cases."

7. **Claim:** Root vs non-root creator
   **Source says:** "UserContext: User under which the timer/service is created or executed (e.g., root vs. non-root)."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 18. cyber-sshdhardening-001

**linux_security / beginner / explanation**  ·  checks: **FLAG**

Source: [MITRE ATT&CK M1042 Disable or Remove Feature or Program](https://attack.mitre.org/mitigations/M1042)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK M1042 Disable or Remove Feature or Program](https://attack.mitre.org/mitigations/M1042/), pinned v20.1 record, fingerprint 75e4efe53926…. Ctrl+F claim 1: "Disable or Remove Feature or Program"; claim 2: "Disable the SSH daemon on systems that do not require it" (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [sshd_config(5) (OpenSSH manual, man.openbsd.org)](https://man.openbsd.org/sshd_config) | AllowGroups | With AllowGroups, login is allowed only for users whose primary or supplementary group matches | "login is allowed only for users whose primary group or supplementary group list matches one of the patterns" | yes |
| [sshd_config(5) (OpenSSH manual, man.openbsd.org)](https://man.openbsd.org/sshd_config) | AllowAgentForwarding | Disabling agent forwarding does not improve security unless users are also denied shell access | "disabling agent forwarding does not improve security unless users are also denied shell access" | yes |
| [sshd(8) (OpenSSH manual, man.openbsd.org)](https://man.openbsd.org/sshd) | Options: -T | sshd -T outputs the effective configuration | "output the effective configuration to stdout" | yes |

- Not backed by a quote (judge this yourself): The test is Claude's own (proposed, not run).
- Concern: "secure" is scoped to M1042's SSH points; other SSH risks (keys, passwords, MFA) are outside this question.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


- FLAG: same document as cyber-addins-001 (same split group)

### Question

Only our two bastion hosts need SSH, so sshd is disabled on every other server. On the bastions, sshd_config sets `PermitRootLogin no`, `AllowGroups ssh-users` and `AllowAgentForwarding no`, and we confirmed the values with `sshd -T`. Does this conflict with ATT&CK's SSH guidance in Disable or Remove Feature or Program?

### Answer

No, it matches that guidance point by point. ATT&CK's mitigation Disable or Remove Feature or Program (M1042) says to disable the SSH daemon on systems that do not require it, and to restrict SSH access for specific users or groups using sshd_config. It adds that setting the PermitRootLogin directive to no will prevent the root user from logging in via SSH, and that agent forwarding should be disabled on systems that do not explicitly require it. Your AllowGroups line is the group restriction: OpenSSH's manual says login is then allowed only for users whose primary or supplementary group matches a pattern. Checking with `sshd -T` was right, because it outputs the effective configuration.

Two points to keep in mind:
- OpenSSH's manual warns that disabling agent forwarding does not improve security unless users are also denied shell access, as they can always install their own forwarders. On bastions where users get a shell, it is one layer, not a guarantee.
- Re-run `sshd -T` after every package update or configuration change, and on any server where sshd could be turned back on.

Test: try to log in as root and as a user outside ssh-users and confirm both are refused; then confirm that a session opened with `ssh -A` has no forwarded agent.

### Claims to check against the source

1. **Claim:** M1042 is Disable or Remove Feature or Program
   **Source says:** "Disable or Remove Feature or Program"

2. **Claim:** Disable the SSH daemon where it is not required
   **Source says:** "Disable the SSH daemon on systems that do not require it"

3. **Claim:** Restrict SSH access for users or groups with sshd_config
   **Source says:** "Disable SSH if it is not necessary on a host or restrict SSH access for specific users/groups using"

4. **Claim:** PermitRootLogin no prevents root login
   **Source says:** "Setting the `PermitRootLogin` directive to `no` will prevent the root user from logging in via SSH."

5. **Claim:** Disable agent forwarding where not required
   **Source says:** "Ensure that agent forwarding is disabled on systems that do not explicitly require this feature to prevent misuse."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Limiting SSH to bastions, restricting login groups and disabling root login align with the cited mitigation. The answer also preserves OpenSSH’s caveat about agent forwarding when users have shell access. [MITRE M1042](https://attack.mitre.org/mitigations/M1042/) · [OpenSSH configuration](https://man.openbsd.org/sshd_config#AllowAgentForwarding)
```

---

## 19. cyber-setuidvim-001

**linux_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1028 Operating System Configuration](https://attack.mitre.org/mitigations/M1028)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK M1028 Operating System Configuration](https://attack.mitre.org/mitigations/M1028/), pinned v20.1 record, fingerprint f138ca306de8…. Ctrl+F claim 1: "Operating System Configuration"; claim 2: "Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised." (both found on the live page).

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [Vim help: various.txt (vimhelp.org)](https://vimhelp.org/various.txt.html) | :!{cmd} | Vim can execute a command with the shell | "Execute {cmd} with the shell." | yes |
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | Boolean Flags: tty_tickets | tty_tickets has been superseded by timestamp_type | "This option has been superseded by the timestamp_type option" | yes |
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | timestamp_type: global | With global, one time stamp record covers all of a user's login sessions | "A single time stamp record is used for all of a user's login sessions, regardless of the terminal or parent process ID." | yes |
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | timestamp_type | The default timestamp_type is tty | "The default value is tty." | yes |
| [sudoers(5) (Sudo project manual, sudo.ws)](https://www.sudo.ws/docs/man/sudoers.man/) | Cmnd_List grammar (Edit_Spec) | sudoers rules can grant sudoedit for named files | "Edit_Spec ::= "sudoedit" file name+" | yes |

- Not backed by a quote (judge this yourself): "anyone who can start it can open and save any file as root ... with no sudo record of it" is Claude's explanation of a setuid-root editor. "A password typed in one session then unlocks sudo in the others" is Claude's reading of the global setting. The test is Claude's own (proposed, not run).
- Concern: M1028 uses the older tty_tickets name; the answer maps it to timestamp_type from the sudoers manual. The answer does not claim that :! gives a root shell (shells may drop privileges); it rests on writing files as root.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

Our admins edit root-owned configuration files with a copy of vim that has the setuid-root bit set (`/usr/local/bin/vim-admin`), and our sudoers file has `Defaults timestamp_type=global` so admins are not asked for a password in every terminal. Is this in line with ATT&CK's Operating System Configuration guidance?

### Answer

No, both settings go against it. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. Vim has a shell escape: its documentation says `:!{cmd}` executes the command with the shell. Worse, a setuid-root editor runs as root, so anyone who can start it can open and save any file as root, including /etc/sudoers or /etc/shadow, with no sudo record of it.

The sudo setting removes another safeguard. M1028 says that keeping the sudo tty_tickets setting enabled will prevent leakage across tty sessions. The sudoers manual says tty_tickets has been superseded by timestamp_type, and with global, a single time stamp record is used for all of a user's login sessions, regardless of the terminal. A password typed in one session then unlocks sudo in the others.

Fix:
- Remove the setuid bit from vim-admin, and give admins sudoers rules for the files they must edit; M1028 recommends restricting root/sudo access and enforcing strong permissions using sudoers files.
- Set timestamp_type back to its default, tty.
- List all setuid and setgid files and remove the bit wherever it is not needed.

Test: as a normal user, confirm vim-admin can no longer save /etc/sudoers, and that sudo in a second terminal asks for the password again.

### Claims to check against the source

1. **Claim:** M1028 is Operating System Configuration
   **Source says:** "Operating System Configuration"

2. **Claim:** No setuid/setgid on applications with known shell escapes
   **Source says:** "Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised."

3. **Claim:** Minimize setuid/setgid programs
   **Source says:** "Additionally, the number of programs with setuid or setgid bits set should be minimized across a system."

4. **Claim:** tty_tickets prevents leakage across tty sessions
   **Source says:** "Ensuring that the sudo tty_tickets setting is enabled will prevent this leakage across tty sessions."

5. **Claim:** Restrict root/sudo access with sudoers files
   **Source says:** "Restrict root/sudo access on Linux/macOS and enforce strong permissions using sudoers files."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 20. cyber-fileperms-001

**linux_security / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1022 Restrict File and Directory Permissions](https://attack.mitre.org/mitigations/M1022)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-27), pending your review.
- Primary source: [MITRE ATT&CK M1022 Restrict File and Directory Permissions](https://attack.mitre.org/mitigations/M1022/), pinned v20.1 record, fingerprint eb0934ab9687…. Ctrl+F claim 1: "Restrict File and Directory Permissions"; claim 2: "Set permissions to restrict write access to critical files, such as system executables (e.g., `/bin` or `/sbin` on Linux)." (both found on the live page).

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "mode 640 also gives other users no access, and drops the execute bit" is Claude's comparison with ATT&CK's 750 example. The three "keep it working" points and the test are Claude's own (proposed, not run).
- Concern: "secure" is scoped to file permissions; it does not judge how the secrets themselves are managed.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

On our Linux servers, /bin, /sbin, /usr/bin and /usr/sbin and the programs in them are owned by root and writable only by root. Configuration files that hold secrets are mode 640, owned by root with the service's group, and auditd records permission and ownership changes on those paths. Is this aligned with ATT&CK's Restrict File and Directory Permissions guidance?

### Answer

Yes, your setup is aligned for the parts you describe: ordinary users cannot replace system programs, secrets are not readable by everyone, and changes to the protection itself are recorded. ATT&CK's mitigation Restrict File and Directory Permissions (M1022) gives the example of setting permissions to restrict write access to critical files, such as system executables (/bin or /sbin on Linux), using chown and chmod to assign ownership and limit access. Its Linux example for a sensitive file is chmod 750 /etc/sensitive.conf. Your mode 640 also gives other users no access, and it drops the execute bit a configuration file does not need. ATT&CK also suggests monitoring permissions on Linux with tools like lsattr or auditd, which your audit rules do.

Keep it working:
- Check new packages and deployment scripts, since they are a common way loose permissions come back.
- Scan system paths regularly for world-writable files and directories, and investigate any result.
- Make sure the audit rules cover every system call that changes a file's mode or owner, so a change by any tool is recorded.

Test: as a normal user, try to write a file into /usr/bin and to read a protected configuration file, and confirm both are denied; then change a file's mode as root on a lab server and confirm the audit event arrives.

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
DECISION: fix
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Keep secure · yes = safe · yes. Mode 0640 grants read access to the service group. A “normal user” can belong to that group, so the test currently predicts a denial for an account that may legitimately succeed. [Linux file permissions](https://man7.org/linux/man-pages/man7/inode.7.html) · [MITRE M1022](https://attack.mitre.org/mitigations/M1022/)
```
