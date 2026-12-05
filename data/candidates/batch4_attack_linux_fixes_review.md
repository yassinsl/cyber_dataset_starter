# Review sheet: batch4_attack_linux_fixes.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 4 fix round 1, 2026-11-27)

- Every answer below is an **AI-generated revision (Claude), pending your review**. Nothing here is approved.
- The revisions follow the pasted feedback. That feedback, including its scores and its four "Approve" recommendations, is **AI feedback, not a human review**; it is shown per row only as context.
- **Primary source:** the pinned MITRE ATT&CK v20.1 record of each row. `candidates.py check` checked all 62 quotes under "Claims to check": **62 of 62 match word for word** (none needed normalization). Claims 1 and 2 were also found on the live MITRE page (32 of 32).
- **Changed claims** are listed per row as documented (48), analyst judgment (19) or proposed test (13). Documented claims cite a manual section or source code; their Ctrl+F texts: **48 of 48 found** on the downloaded copies. They are not part of the one-document quote check.
- **Tests are proposals** using synthetic events or harmless fixtures. Claude did not run any of them.
- **Verdict changes:** 6 rows go from secure to partial (cyber-cronpersist-001, cyber-setuid-001, cyber-bashrc-001, cyber-containerescape-001, cyber-binaryfim-001, cyber-systemdtimer-001). One question changes (cyber-sshguess-001, shown in its row).
- Source notes: the Linux kernel file was fetched from master on 2026-11-27 while master pointed to commit 822ba3a8 (the pinned-commit download was rate-limited); the Red Hat AIDE page refused automated download (HTTP 403), so the AIDE claim uses the Debian aide(1) manual and database protection stays analyst judgment.
- **Not revised, still pending you:** cyber-sshkeys-001 (AI feedback "Approve", 5/5/4), cyber-pam-001 (AI feedback "Approve", 5/4/4), cyber-sshdhardening-001 (AI feedback "Approve", 5/5/5), cyber-fileperms-001 (AI feedback "Approve", 5/5/4). Their drafts stay in `batch4_attack_linux.jsonl`.

### Balance projection (hypothetical, not a result)

Only if you accept the 20 batch 3 labels (draft `87878aab6da7`), these 16 revisions with their labels, and the 4 unrevised drafts with theirs:

- Batch 4 verdicts: secure 4, insecure 6, partial 7, not enough info 3.
- Over 70 examples: failures 0; warnings 1: verdict_balance: secure 12 of 70 (17%) is below the 25% minimum; not enough info 8 of 70 (11%) meets the 10% minimum (README target for code review: 40% vulnerable / 40% secure / 20% insufficient).
- All 56 yes/no questions: 28 are "yes = safe" and 28 are "yes = problem". Of those 56, 8 have the answer "can't tell". That leaves 48 with a definite answer: 27 are "yes = safe" and 21 are "yes = problem". Of the 48 definite answers, 28 are "no" and 20 are "yes" (58% "no").
- Answers opening with "No", by verdict: {'insecure': 10, 'secure': 3}; with "Yes": {'insecure': 10, 'partial': 5, 'secure': 5}.

A correct label must not be changed to improve these numbers.

## 1. cyber-cronpersist-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0290 Cross-Platform Detection of Cron Job Abuse for Persistence and Execution](https://attack.mitre.org/detectionstrategies/DET0290)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label partial · yes = problem · yes.
- Label: **secure · yes = problem · no → partial · yes = problem · yes**.
- What changed: Verdict secure → partial ("Yes" now means there is a gap). Adds periodic job directories (Debian cron(8)) and changed targets of approved jobs. The positive test no longer needs a test account to schedule jobs under the root-only policy; it replays synthetic events. Dropped the RunUser and every-minute points to stay within 250 words.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0290 Cross-Platform Detection of Cron Job Abuse for Persistence and Execution](https://attack.mitre.org/detectionstrategies/DET0290/), pinned v20.1 record, fingerprint 619237189536…. Ctrl+F claim 1: "Cron | T1053.003"; claim 2: "Detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | Debian runs the periodic directories with run-parts | [cron(8), Debian bookworm manual](https://manpages.debian.org/bookworm/cron/cron.8.en.html), DESCRIPTION (Debian notes on /etc/cron.d and the periodic directories) | `as they are run by run-parts` | yes |
| analyst judgment | A changed target script of an approved entry is outside "new entry" alerting; recording what ran shows it only afterwards. | — | — | — |
| analyst judgment | Compare each run with the approved target; inventory paths per distribution. | — | — | — |
| proposed test (not run) | Replay two synthetic cases: an approved job with an unexpected target change (alert) and an unchanged approved deployment (quiet). | — | — | — |

- Concern: none.


### Question

On our Linux servers, only root and our configuration tool may schedule cron jobs. auditd records writes to the system crontab, the cron.d directory and every user's crontab spool file on each distribution we run, plus every execve. The SIEM alerts when a cron entry is created or changed by any other account or by an unusual parent process, links each new entry to the program it starts at its first scheduled run, and gives extra weight to jobs that run every minute. Is there a gap in how we detect cron persistence?

### Answer

Yes, the rule covers changes to crontabs, but you also need visibility into the scripts your existing jobs run. ATT&CK's detection strategy for cron (DET0290, T1053.003) detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals. Your rule matches that for entries. Two paths fall outside it:
- Periodic job directories. On Debian, for example, cron's manual says the files under /etc/cron.hourly, /etc/cron.daily, /etc/cron.weekly and /etc/cron.monthly are run by run-parts, so adding or changing a script there changes what runs without touching a crontab line.
- Changed targets. An approved entry can keep its line while the script it calls is replaced. Recording what ran shows this after the fact; it does not alert on its own.

Close the gaps:
- Inventory the cron paths on each distribution you run; ATT&CK notes that crontab paths may vary across distros or deployments.
- Watch the periodic directories and the scripts approved jobs call, and alert when one changes outside your configuration tool.
- Compare each run with the approved target, not only with the entry.

Test by replaying synthetic events: an approved job whose target script changes unexpectedly should alert, and an unchanged job deployed by your configuration tool should not.

### Claims to check against the source

1. **Claim:** DET0290 detects T1053.003 Cron
   **Source says:** "Cron | T1053.003"

2. **Claim:** Crontab changes by non-root users or abnormal parents, followed by uncommon binaries at scheduled intervals
   **Source says:** "Detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals."

3. **Claim:** auditd write and execve log sources
   **Source says:** "File Modification (DC0061) auditd:SYSCALL write; Process Creation (DC0032) auditd:SYSCALL execve"

4. **Claim:** Crontab paths vary across distros
   **Source says:** "CronFilePath: System-specific crontab paths may vary across distros or deployments."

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

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 4/4/4; suggested label insecure · yes = safe · no.
- Label: **insecure · yes = safe · no → insecure · yes = safe · no** (unchanged).
- What changed: Verdict unchanged. Separates enable (activation links) from start, makes unit and drop-in changes alert on their own, treats the ExecStart path as a lead, and drops the literal "unmounted volumes" condition. The hand-built service exercise is replaced by paired synthetic records.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0253 Detection of Systemd Service Creation or Modification on Linux](https://attack.mitre.org/detectionstrategies/DET0253/), pinned v20.1 record, fingerprint f78d0fd794d6…. Ctrl+F claim 1: "Systemd Service | T1543.002"; claim 2: "Detects the creation or modification of `.service` unit files in system/user-level directories, combined with execution of `systemctl`, `service`, or dynamically created drop-ins via systemd generators." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | enable creates symlinks from the [Install] section | [systemctl(1) (man7.org)](https://man7.org/linux/man-pages/man1/systemctl.1.html), Unit File Commands: enable | `This will create a set of symlinks, as encoded in the [Install] sections of the indicated unit files.` | yes |
| documented | enable does not also start the unit | [systemctl(1) (man7.org)](https://man7.org/linux/man-pages/man1/systemctl.1.html), Unit File Commands: enable | `Note that this does not have the effect of also starting any of the units being enabled.` | yes |
| documented | Drop-in .conf files alter a unit without modifying the unit file | [systemd.unit(5) (man7.org)](https://man7.org/linux/man-pages/man5/systemd.unit.5.html), DESCRIPTION (drop-in directories) | `without having to modify unit files` | yes |
| analyst judgment | "enable is neither required for a malicious unit nor proof that one ran"; observed execution raises confidence; ExecStart path is a lead, and watched paths or symlinks can be legitimate. | — | — | — |
| proposed test (not run) | Paired synthetic unit, file and process records: known package service (quiet) and unexpected unit change followed by its process (alert). | — | — | — |

- Concern: none.


### Question

To catch malicious systemd services, our only rule alerts when someone runs `systemctl enable`. Is that enough?

### Answer

No, it is not enough: the rule watches one command, while the persistence lives in unit files and in what they run. The systemctl manual says enable creates a set of symlinks, as encoded in a unit's [Install] section, and that it does not have the effect of also starting the unit; starting is a separate operation. So `systemctl enable` is neither required for a malicious unit nor proof that one ran. ATT&CK's detection strategy for systemd services (DET0253, T1543.002) detects the creation or modification of .service unit files in system/user-level directories, combined with execution of systemctl, service, or dynamically created drop-ins via systemd generators.

Build it in layers:
- Alert on unexpected changes to unit files and drop-ins on their own. The systemd.unit manual says .conf files in a drop-in directory such as foo.service.d/ alter a unit's settings without modifying the unit file, so watch those directories too.
- Raise confidence when you observe the unit's process actually running and can tie it to the changed unit.
- Treat the configured ExecStart path as a lead. ATT&CK's examples, such as /tmp or /dev/shm, are suspicious, but a watched path or a symlink can also be legitimate, so check it against your package inventory.
- Keep ATT&CK's enable-then-start pairing as one more signal.

Test with paired synthetic unit, file and process records: a known package's service should stay quiet, and an unexpected unit change followed by its process should alert.

### Claims to check against the source

1. **Claim:** DET0253 detects T1543.002 Systemd Service
   **Source says:** "Systemd Service | T1543.002"

2. **Claim:** Unit-file creation or change plus systemctl, service or generator drop-ins
   **Source says:** "Detects the creation or modification of `.service` unit files in system/user-level directories, combined with execution of `systemctl`, `service`, or dynamically created drop-ins via systemd generators."

3. **Claim:** ExecStart path, entropy, symlinks, /tmp and /dev/shm
   **Source says:** "Detects persistence by analyzing the `ExecStart` path, file entropy, and symlink usage, especially when paired with execution from `/tmp`, `/dev/shm`, or unmounted volumes."

4. **Claim:** enable plus start within a short interval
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

## 3. cyber-ldpreload-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0435 Detection Strategy for Hijack Execution Flow: Dynamic Linker Hijacking](https://attack.mitre.org/detectionstrategies/DET0435)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label partial · yes = safe · no.
- Label: **partial · yes = safe · no → partial · yes = safe · no** (unchanged).
- What changed: Verdict unchanged. Says which sensor can see LD_PRELOAD (not standard audit EXECVE records), adds /proc/pid/environ as a conditional fallback, limits the /etc/ld.so.preload statement to dynamically linked programs, and tests with synthetic events containing the field. Drops ATT&CK's "auditd execve with LD_PRELOAD" log source from the facts.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0435 Detection Strategy for Hijack Execution Flow: Dynamic Linker Hijacking](https://attack.mitre.org/detectionstrategies/DET0435/), pinned v20.1 record, fingerprint ddd9537dd989…. Ctrl+F claim 1: "Dynamic Linker Hijacking | T1574.006"; claim 2: "Key signals include execve events with LD_PRELOAD defined, newly created .so files in user directories, and processes hooking libc functions exhibiting abnormal behavior." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | Audit EXECVE records log argc and each argument (a0, a1, ...) | [Linux kernel source, kernel/auditsc.c, audit_log_execve_info() (commit 822ba3a8; copy fetched from master on 2026-11-27 while master pointed there)](https://github.com/torvalds/linux/blob/822ba3a89c7896b26e4beb70e2ebffb881924dfe/kernel/auditsc.c), audit_log_execve_info() | `audit_log_format(*ab, "argc=%d", context->execve.argc);` | yes |
| analyst judgment | "not its environment": audit_log_execve_info() formats only argc and the arguments; Claude read the function and found no environment field (an absence, so judge it). | — | — | — |
| documented | /proc/pid/environ holds the initial environment from execve | [proc_pid_environ(5) (man7.org)](https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html), DESCRIPTION | `This file contains the initial environment that was set when the currently executing program was started via execve(2).` | yes |
| documented | Reading it needs a ptrace access check | [proc_pid_environ(5) (man7.org)](https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html), DESCRIPTION | `Permission to access this file is governed by a ptrace access mode PTRACE_MODE_READ_FSCREDS check` | yes |
| documented | /etc/ld.so.preload affects all programs executed on the system | [ld.so(8) (man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html), FILES | `causing the specified libraries to be preloaded for all programs that are executed on the system` | yes |
| documented | Binaries need dynamic linking unless built with -static | [ld.so(8) (man7.org)](https://man7.org/linux/man-pages/man8/ld.so.8.html), DESCRIPTION | `Linux binaries require dynamic linking (linking at run time) unless the -static option was given to ld(1) during compilation.` | yes |
| analyst judgment | Short-lived processes may exit before a snapshot; collect only the loader fields because environments can hold secrets. | — | — | — |
| proposed test (not run) | Synthetic process events carrying an LD_PRELOAD field outside the watched directories (alert under the new rules). | — | — | — |

- Concern: ATT&CK's log source says "auditd:SYSCALL execve with LD_PRELOAD or linker-related environment variables set", but standard audit EXECVE records carry arguments, not the environment (kernel audit_log_execve_info). This looks like the same kind of source wording issue as the Sysmon Event ID 2 mapping; the quote was removed from the facts.


### Question

Our EDR alerts when a new `.so` file is created under /tmp or any home directory. Does that cover LD_PRELOAD hijacking on our production servers?

### Answer

It covers one signal, but not LD_PRELOAD hijacking as a whole: a library can be preloaded from a path you don't watch, and nothing checks which processes actually started with it. ATT&CK's detection strategy for dynamic linker hijacking (DET0435, T1574.006) lists key signals including execve events with LD_PRELOAD defined, newly created .so files in user directories, and processes hooking libc functions exhibiting abnormal behavior.

Add the missing parts, with a sensor that can see them:
- Standard Linux Audit EXECVE records log a program's arguments, not its environment, so they cannot show LD_PRELOAD on their own. Use a sensor that records the loader variables at process start, and collect only those fields, since environments can hold secrets.
- As a fallback, /proc/pid/environ shows a running process's initial environment, but reading it needs ptrace-level permission, and short-lived processes may exit before you look.
- Watch /etc/ld.so.preload. The ld.so manual says it causes the listed libraries to be preloaded for all programs executed on the system; that applies to dynamically linked programs, because binaries linked with -static do not use the loader.
- Watch shell initialization scripts and environment exports for new LD_PRELOAD settings.

Test with synthetic process events that carry an LD_PRELOAD field pointing outside your watched directories: they should alert, while today's rule would not.

### Claims to check against the source

1. **Claim:** DET0435 detects T1574.006 Dynamic Linker Hijacking
   **Source says:** "Dynamic Linker Hijacking | T1574.006"

2. **Claim:** Key signals
   **Source says:** "Key signals include execve events with LD_PRELOAD defined, newly created .so files in user directories, and processes hooking libc functions exhibiting abnormal behavior."

3. **Claim:** Shell initialization scripts and exports
   **Source says:** "monitor unexpected setting or modification of LD_PRELOAD in shell initialization scripts or environment exports"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 4. cyber-setuid-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0110 Setuid/Setgid Privilege Abuse Detection (Linux/macOS)](https://attack.mitre.org/detectionstrategies/DET0110)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 2/4/4; suggested label partial · yes = safe · no.
- Label: **secure · yes = safe · yes → partial · yes = safe · no**.
- What changed: Verdict secure → partial. The rule checks only EUID != UID, so a setgid-only program is missed (execve(2)). Adds same-file correlation and resulting-credential checks, and asks to verify the system calls covered. The setuid-only lab test is replaced by three synthetic cases.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0110 Setuid/Setgid Privilege Abuse Detection (Linux/macOS)](https://attack.mitre.org/detectionstrategies/DET0110/), pinned v20.1 record, fingerprint 24af32fd584d…. Ctrl+F claim 1: "Setuid and Setgid | T1548.001"; claim 2: "Correlation of chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | The setgid bit sets the effective group ID on execve | [execve(2) (man7.org)](https://man7.org/linux/man-pages/man2/execve.2.html), DESCRIPTION (effective user and group ID rules) | `the effective group ID of the calling process is set to the group of the program file` | yes |
| documented | S_ISGID sets the process effective group ID on execve | [chmod(2) (man7.org)](https://man7.org/linux/man-pages/man2/chmod.2.html), DESCRIPTION (mode bits) | `set-group-ID (set process effective group ID on execve(2)` | yes |
| documented | chmod, fchmod and fchmodat change permissions | [chmod(2) (man7.org)](https://man7.org/linux/man-pages/man2/chmod.2.html), NAME | `chmod, fchmod, fchmodat - change permissions of a file` | yes |
| analyst judgment | "for the setgid bit, the matching check is the effective group ID"; same-file correlation; verify the system call list on the deployed kernel and sensor. | — | — | — |
| proposed test (not run) | Replay a setuid change + run (alert), a setgid-only change + run (alert) and a benign permission change (quiet). | — | — | — |

- Concern: ATT&CK's own analytic also writes the execution check as "EUID != UID" while naming both bits, so the same group-only gap is in the source.


### Question

Our auditd rules record the whole chmod family of system calls (chmod, fchmod and fchmodat) and every execve. The SIEM alerts when a chmod sets the setuid or setgid bit on a file under /tmp, /var/tmp or /home and that file then runs with an effective user ID different from the real user ID within 15 minutes. Is this a sound detection for setuid and setgid abuse from writable paths?

### Answer

It covers the stated setuid pattern, but it misses a group-only transition. Your rule looks for an effective user ID that differs from the real user ID. The execve manual says that if the set-group-ID bit is set on the program file, the effective group ID of the calling process is set to the group of the program file, so a setgid-only program changes the group and leaves the user ID alone. ATT&CK's detection strategy for setuid and setgid (DET0110, T1548.001) correlates chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths; for the setgid bit, the matching check is the effective group ID.

Fix it:
- Check the resulting credentials of each run: effective user ID and effective group ID, each against its real ID.
- Correlate the permission change and the run on the same file, not only the same directory.
- Verify which permission-change system calls your kernel provides and your sensor records. The manual names chmod, fchmod and fchmodat, but the list on your kernel and sensor is what counts.

Test by replaying synthetic events: a setuid change followed by a run and a setgid-only change followed by a run should both alert, and a benign permission change with no run should not.

### Claims to check against the source

1. **Claim:** DET0110 detects T1548.001 Setuid and Setgid
   **Source says:** "Setuid and Setgid | T1548.001"

2. **Claim:** chmod setting the bits, then privileged execution
   **Source says:** "Correlation of chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths."

3. **Claim:** Suggested path scope
   **Source says:** "FilePathScope: Restrict detection to non-standard locations (e.g., /tmp, /home/*, /var/tmp)"

4. **Claim:** auditd chmod and execve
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

## 5. cyber-sudocache-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0052 Behavioral Detection Strategy for Abuse of Sudo and Sudo Caching](https://attack.mitre.org/detectionstrategies/DET0052)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 4/4/4; suggested label not enough info · yes = problem · —.
- Label: **not enough info · yes = problem · — → not enough info · yes = problem · —** (unchanged).
- What changed: Verdict unchanged. Adds the no-terminal (ppid) case, checks the effective policy, terminal or parent process, the job and its timing, treats the default timeout and time stamp directory as installation-dependent, and replaces "this is ordinary caching" with "consistent with an authorized deployment" when corroborated.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0052 Behavioral Detection Strategy for Abuse of Sudo and Sudo Caching](https://attack.mitre.org/detectionstrategies/DET0052/), pinned v20.1 record, fingerprint c03ed7dd6328…. Ctrl+F claim 1: "Sudo and Sudo Caching | T1548.003"; claim 2: "Correlate command executions involving 'sudo' with elevated effective user ID (euid=0), especially when tty_tickets is disabled or timestamp_timeout is actively abused." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | Cached credentials allow sudo without a password for 5 minutes unless timestamp_timeout overrides it | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), User Authentication (credential caching) | `The user may then use sudo without a password for a short period of time (5 minutes unless overridden by the timestamp_timeout option).` | yes |
| documented | With tty and no terminal, the behavior is the same as ppid | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), timestamp_type: tty | `If no terminal is present, the behavior is the same as ppid.` | yes |
| documented | The default timestamp_type is tty | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), timestamp_type | `The default value is tty.` | yes |
| documented | The default time stamp directory is /run/sudo/ts | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), timestampdir | `The default is /run/sudo/ts.` | yes |
| analyst judgment | "as with many automated jobs"; defaults are installation-dependent; "consistent with an authorized deployment" only when corroborated; attribution stays open without records. | — | — | — |

- Concern: none.


### Question

Our auditd data shows a deploy account ran 30 commands through sudo as root in 10 minutes, and it typed its password only once. Is someone abusing sudo's credential caching?

### Answer

There isn't enough evidence to say yet: one password prompt for many sudo commands is consistent with ordinary sudo credential caching, and these records do not show who intended what. The sudoers manual says the user may then use sudo without a password for a short period of time (5 minutes unless overridden by the timestamp_timeout option). With the default tty type, if no terminal is present, the behavior is the same as ppid: one record per parent process, as with many automated jobs. ATT&CK's detection strategy for sudo and sudo caching (DET0052, T1548.003) correlates sudo command executions with elevated effective user ID (euid=0), especially when tty_tickets is disabled or timestamp_timeout is actively abused.

Check:
1. The effective sudoers policy on that host, including any changes to /etc/sudoers or the files it includes; ATT&CK watches modification of /etc/sudoers.
2. Whether the commands came from one terminal or one parent process, and whether that matches the deployment job.
3. The deployment job's own records and timing.
4. The timeout and time stamp directory actually configured there. The manual gives defaults (5 minutes, /run/sudo/ts), but installations and policies can differ.

If the job records, the policy and the commands line up, the activity is consistent with an authorized deployment. If any of those records is missing, leave the attribution open and keep investigating.

### Claims to check against the source

1. **Claim:** DET0052 detects T1548.003 Sudo and Sudo Caching
   **Source says:** "Sudo and Sudo Caching | T1548.003"

2. **Claim:** sudo with euid=0, tty_tickets disabled or timestamp_timeout abused
   **Source says:** "Correlate command executions involving 'sudo' with elevated effective user ID (euid=0), especially when tty_tickets is disabled or timestamp_timeout is actively abused."

3. **Claim:** sudoers modification and /var/db/sudo writes
   **Source says:** "execve call for modification of /etc/sudoers or writing to /var/db/sudo"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 6. cyber-kmod-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0450 Detection Strategy for Kernel Modules and Extensions Autostart Execution](https://attack.mitre.org/detectionstrategies/DET0450)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label insecure · yes = problem · yes.
- Label: **insecure · yes = problem · yes → insecure · yes = problem · yes** (unchanged).
- What changed: Verdict unchanged. "No record of it" becomes "those three sources would no longer show it". Adds effective restrictions (EPERM, signature enforcement), kernel-side outcomes, and keeps failed attempts apart from completed loads. The lab load test is replaced by recorded allowed and denied events.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0450 Detection Strategy for Kernel Modules and Extensions Autostart Execution](https://attack.mitre.org/detectionstrategies/DET0450/), pinned v20.1 record, fingerprint 36576e8a12c2…. Ctrl+F claim 1: "Kernel Modules and Extensions | T1547.006"; claim 2: "Monitor kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | A load fails with EPERM without CAP_SYS_MODULE or when loading is disabled | [init_module(2) (man7.org)](https://man7.org/linux/man-pages/man2/init_module.2.html), ERRORS: EPERM | `The caller was not privileged (did not have the CAP_SYS_MODULE capability), or module loading is disabled` | yes |
| documented | init_module and finit_module load a kernel module | [init_module(2) (man7.org)](https://man7.org/linux/man-pages/man2/init_module.2.html), NAME | `init_module, finit_module - load a kernel module` | yes |
| documented | With signature enforcement, only validly signed modules load | [Kernel module signing facility (docs.kernel.org)](https://docs.kernel.org/admin-guide/module-signing.html), Non-valid signatures and unsigned modules | `the kernel will only load validly signed modules for which it has a public key.` | yes |
| analyst judgment | "Those three sources would no longer show it" (not "no record anywhere"); a tool run is a request the kernel can refuse; record success or failure; the unload system call was not checked against a manual. | — | — | — |
| proposed test (not run) | Recorded or synthetic events for one allowed and one denied load, each labeled correctly. | — | — | — |

- Concern: none.


### Question

Our hardening guide says only root can load kernel modules, so we decided not to log `insmod`, `modprobe` or changes under /lib/modules. Does that leave a gap?

### Answer

Yes, it leaves a detection gap: those three sources would no longer show a module being loaded, and restricting who may load modules does not tell you when it happens. ATT&CK's detection strategy for kernel modules (DET0450, T1547.006) monitors kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules.

Rebuild it around outcomes:
- Check the effective restrictions. The init_module manual says a load fails with EPERM when the caller lacks the CAP_SYS_MODULE capability or module loading is disabled. The kernel's module-signing guide says that with CONFIG_MODULE_SIG_FORCE or module.sig_enforce=1, the kernel will only load validly signed modules for which it has a public key.
- Record the kernel-side result, for example with audit rules on the module load and unload system calls and their success or failure, because running insmod or modprobe is only a request that the kernel can refuse.
- Correlate those results with the tool runs and with new or changed .ko files under /lib/modules.
- Keep failed attempts separate from completed loads: a refused load is still worth investigating, but it is not a loaded module.

Test with recorded or synthetic events for one allowed load and one denied load, and confirm each is labeled correctly.

### Claims to check against the source

1. **Claim:** DET0450 detects T1547.006 Kernel Modules and Extensions
   **Source says:** "Kernel Modules and Extensions | T1547.006"

2. **Claim:** Monitor load/unload via modprobe, insmod, rmmod or /lib/modules
   **Source says:** "Monitor kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules."

3. **Claim:** osquery: new or changed .ko files in /lib/modules
   **Source says:** "File Modification (DC0061) linux:osquery New or modified kernel object files (.ko) within /lib/modules directory"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 7. cyber-bashrc-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0020 Detect Shell Configuration Modification for Persistence via Event-Triggered Execution](https://attack.mitre.org/detectionstrategies/DET0020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label partial · yes = problem · yes.
- Label: **secure · yes = problem · no → partial · yes = problem · yes**.
- What changed: Verdict secure → partial ("Yes" now means there is a gap). The five-minute window from shell start misses ~/.bash_logout, which runs at exit. The test now checks which profile file the shell actually selects and adds a long-session logout case.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0020 Detect Shell Configuration Modification for Persistence via Event-Triggered Execution](https://attack.mitre.org/detectionstrategies/DET0020/), pinned v20.1 record, fingerprint 8a2c7cabd924…. Ctrl+F claim 1: "Unix Shell Configuration Modification | T1546.004"; claim 2: "Detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | ~/.bash_logout runs when an interactive login shell exits | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), INVOCATION | `bash reads and executes commands from the file ~/.bash_logout, if it exists.` | yes |
| documented | A login shell reads the first of the three profile files that exists | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), INVOCATION | `and reads and executes commands from the first one that exists and is readable.` | yes |
| analyst judgment | "can be hours after the session began"; correlate the logout file with session exit and check that session and account match. | — | — | — |
| proposed test (not run) | Synthetic events: the profile the shell actually selects (alert), a long-session logout (alert), a login with no changes (quiet). | — | — | — |

- Concern: none.


### Question

All accounts on our servers use bash. We monitor writes, renames and deletions of /etc/profile and every script it sources, /etc/bash.bashrc (which bash on our Debian servers also reads), and ~/.bash_profile, ~/.bash_login, ~/.profile, ~/.bashrc and ~/.bash_logout for every account, including root and service accounts. An alert fires when a change is followed, within five minutes of the next shell start, by an unexpected program or a new outbound connection. Is anything missing from our shell-configuration persistence detection?

### Answer

Yes, one timing gap: the file list is complete for bash, but a five-minute window from shell start cannot catch the logout file. The bash manual says that when an interactive login shell exits, bash reads and executes commands from ~/.bash_logout, and that can be hours after the session began. ATT&CK's detection strategy for Unix shell configuration modification (DET0020, T1546.004) detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login.

Fix it:
- Correlate changes to ~/.bash_logout with the session's exit, not its start, and check that the session and account match the changed file.
- Keep the startup files tied to shell start, as you do. A login shell reads only the first of ~/.bash_profile, ~/.bash_login and ~/.profile that exists and is readable, so which file actually runs depends on which ones are present.

Test with synthetic events:
- a change to the profile file the test login shell actually reads (check which of the three exists first), followed by an unexpected program at login (alert);
- a change to ~/.bash_logout in a session that lasts several hours, followed by an unexpected program at logout (alert);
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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 8. cyber-shadowread-001

**incident_response / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0446 Credential Access via /etc/passwd and /etc/shadow Parsing](https://attack.mitre.org/detectionstrategies/DET0446)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label insecure · yes = problem · yes.
- Label: **insecure · yes = problem · yes → insecure · yes = problem · yes** (unchanged).
- What changed: Verdict unchanged ("yes, investigate"). Separates the open request, a successful open, bytes read and exfiltration; drops the claim that web errors suggest an exploit; ties the response to the incident plan; tests with a synthetic event or a dummy file.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0446 Credential Access via /etc/passwd and /etc/shadow Parsing](https://attack.mitre.org/detectionstrategies/DET0446/), pinned v20.1 record, fingerprint 8d4ecf09408a…. Ctrl+F claim 1: "/etc/passwd and /etc/shadow | T1003.008"; claim 2: "Multi-event correlation includes elevated process execution, file access/read on sensitive paths, and anomalous read behaviors tied to non-root or unusual users." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | /etc/shadow must not be readable by regular users | [shadow(5) (man7.org)](https://man7.org/linux/man-pages/man5/shadow.5.html), DESCRIPTION | `This file must not be readable by regular users if password security is to be maintained.` | yes |
| documented | open returns a file descriptor on success | [open(2) (man7.org)](https://man7.org/linux/man-pages/man2/open.2.html), RETURN VALUE | `On success, open(), openat(), and creat() return the new file descriptor (a nonnegative integer).` | yes |
| documented | open returns -1 on error | [open(2) (man7.org)](https://man7.org/linux/man-pages/man2/open.2.html), RETURN VALUE | `On error, -1 is returned and errno is set to indicate the error.` | yes |
| documented | read returns the number of bytes read | [read(2) (man7.org)](https://man7.org/linux/man-pages/man2/read.2.html), RETURN VALUE | `On success, the number of bytes read is returned` | yes |
| analyst judgment | Request, success, bytes read and exfiltration are separate facts; nearby web errors do not prove an exploit; act under the incident plan if access succeeded. | — | — | — |
| proposed test (not run) | A synthetic audit event or a dummy protected file on a lab host, not the real /etc/shadow. | — | — | — |

- Concern: none.


### Question

Our auditd alert shows `awk` opening /etc/shadow for reading, running as the web server account www-data, two minutes after a burst of errors in the web application's log. Is this a problem?

### Answer

Yes, investigate it urgently: a web server account has no normal reason to open /etc/shadow, and the shadow file's manual says it must not be readable by regular users if password security is to be maintained. What the alert shows is a request to open the file for reading. A successful open, bytes actually read and data leaving the host are separate facts, and nearby web errors alone do not prove a web exploit. ATT&CK's detection strategy for /etc/passwd and /etc/shadow (DET0446, T1003.008) describes anomalous read behaviors tied to non-root or unusual users.

Establish each fact:
1. The result of the open. The open manual says it returns the new file descriptor on success and -1 on error. Then look for reads, since read returns the number of bytes read.
2. The identity behind it: the real and effective user, and the file's current owner and permissions.
3. The process tree: what started awk under www-data, and which request came just before.
4. Any copies or outbound transfers afterwards.

If the access succeeded, treat disclosure of the password hashes as possible and act under your incident response plan while you work out the scope.

Test with a synthetic audit event, or with a dummy protected file on a lab host, rather than the real /etc/shadow.

### Claims to check against the source

1. **Claim:** DET0446 detects T1003.008 /etc/passwd and /etc/shadow
   **Source says:** "/etc/passwd and /etc/shadow | T1003.008"

2. **Claim:** Correlation of elevated execution, sensitive reads and unusual users
   **Source says:** "Multi-event correlation includes elevated process execution, file access/read on sensitive paths, and anomalous read behaviors tied to non-root or unusual users."

3. **Claim:** auditd open and read
   **Source says:** "File Access (DC0055) auditd:SYSCALL open, read"

4. **Claim:** The executable varies, for example awk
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

## 9. cyber-sshguess-001

**linux_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0551 Password Guessing via Multi-Source Authentication Failure Correlation](https://attack.mitre.org/detectionstrategies/DET0551)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label secure · yes = safe · yes, if the rule receives the required fields.
- Label: **secure · yes = safe · yes → secure · yes = safe · yes** (unchanged).
- What changed: Question clarified (see below), verdict unchanged. The listener port now comes from the collector's configuration, and accepted logins are ingested too. Adds host/user/address/time correlation, NAT caution, a feed heartbeat, and the rolling vs consecutive difference with an intervening-success fixture.
- **Question changed.** Before: "Our SSH servers listen on port 2222. The SIEM parses sshd's "Failed password" lines from syslog and alerts when one remote host has more than 5 failures in 2 minutes on that port, with a lower threshold for root and service accounts, and it raises the alert to high priority if the same host then logs in successfully. Is this a sound detection for SSH password guessing?"
  After: "Our SSH servers listen on port 2222. The SIEM ingests sshd's failed-password and accepted-login messages from syslog, and the collector tags each event with the server's listener port from its own configuration. It alerts when one remote address has more than 5 failed passwords in 2 minutes against that listener, with a lower threshold for root and service accounts, and raises the alert to high priority if the same address then logs in successfully. Is this a sound detection for SSH password guessing?"
  Effect on the verdict: with failed and accepted logins and the listener port from configuration, the design stays secure; with raw failure lines only, the feedback proposes partial · yes = safe · no.
- Primary source: [MITRE ATT&CK DET0551 Password Guessing via Multi-Source Authentication Failure Correlation](https://attack.mitre.org/detectionstrategies/DET0551/), pinned v20.1 record, fingerprint 656a533e4afd…. Ctrl+F claim 1: "Password Guessing | T1110.001"; claim 2: "Repeated failed SSH login attempts followed by a possible success from the same remote host" (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | auth_log() writes "... from <address> port <n> ..." | [OpenSSH source, auth.c, auth_log() (openssh-portable commit 038aa3f3)](https://github.com/openssh/openssh-portable/blob/038aa3f347cc28fc2f352fc563e9c5319c17b4c9/auth.c), auth_log() | `from %.200s port %d ssh2%s%s` | yes |
| documented | That port value is ssh_remote_port(), the remote (client) port | [OpenSSH source, auth.c, auth_log() (openssh-portable commit 038aa3f3)](https://github.com/openssh/openssh-portable/blob/038aa3f347cc28fc2f352fc563e9c5319c17b4c9/auth.c), auth_log() | `ssh_remote_port(ssh),` | yes |
| documented | Port is the port sshd listens on | [sshd_config(5) (OpenSSH manual, man.openbsd.org)](https://man.openbsd.org/sshd_config), Port | `Port Specifies the port number that sshd(8) listens on.` | yes |
| analyst judgment | NAT or shared addresses can mix users; a collector heartbeat for feed health; rolling count vs consecutive failures. | — | — | — |
| proposed test (not run) | Synthetic sequences: six failures then a success (high), five failures (none), failures interrupted by a success (per the chosen rule). | — | — | — |

- Concern: Without the clarification (raw "Failed password" lines only, port parsed from the message), the feedback proposes partial · yes = safe · no instead.


### Question

Our SSH servers listen on port 2222. The SIEM ingests sshd's failed-password and accepted-login messages from syslog, and the collector tags each event with the server's listener port from its own configuration. It alerts when one remote address has more than 5 failed passwords in 2 minutes against that listener, with a lower threshold for root and service accounts, and raises the alert to high priority if the same address then logs in successfully. Is this a sound detection for SSH password guessing?

### Answer

Yes, for password guessing from a single address this is sound, because the SIEM has both the failures and the successes, plus the listener context. ATT&CK's detection strategy for password guessing (DET0551, T1110.001) looks on Linux for repeated failed SSH login attempts followed by a possible success from the same remote host. Taking port 2222 from the collector's configuration matters: in OpenSSH's authentication log message, the port after the remote address is the client's port, while sshd_config's Port is the port sshd listens on.

Keep it accurate:
- Correlate server, user, remote address and time, so the success you escalate is tied to the failures.
- Treat a success after failures as a lead to confirm with the account owner; one shared address, such as a NAT gateway, can mix several users.
- ATT&CK's example threshold counts consecutive failures, while your rolling count does not reset after a success. Decide which you want and test it.
- Monitor the log feed with a collector heartbeat rather than by the absence of failures, since quiet periods are normal.

Test with synthetic event sequences: six failures then a success (high priority), five failures (no alert), and failures interrupted by a success, checked against the counting rule you chose.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 10. cyber-histclear-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0165 Behavioral Detection of Command History Clearing](https://attack.mitre.org/detectionstrategies/DET0165)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 4/4/4; suggested label not enough info · yes = problem · —.
- Label: **not enough info · yes = problem · — → not enough info · yes = problem · —** (unchanged).
- What changed: Verdict unchanged. The conclusion no longer treats an unset setting or truncation as strong evidence: settings are compared with the known configuration, and only a change tied to the right session and actor supports clearing. Keeps the builtin caveat, now worded "need not".
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0165 Behavioral Detection of Command History Clearing](https://attack.mitre.org/detectionstrategies/DET0165/), pinned v20.1 record, fingerprint d4a3a22c0eec…. Ctrl+F claim 1: "Clear Command History | T1070.003"; claim 2: "Detects adversary behavior clearing command history via `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | With HISTFILE unset or null, history is not saved at exit | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), Shell Variables: HISTFILE | `If HISTFILE is unset or null, the shell does not save the command history when it exits.` | yes |
| documented | history -c is an option of the history builtin | [bash(1) (man7.org)](https://man7.org/linux/man-pages/man1/bash.1.html), SHELL BUILTIN COMMANDS: history | `Clear the history list by deleting all the entries.` | yes |
| analyst judgment | "a session that did not exit normally may never have written it"; missing history is a reason to investigate, not proof; deliberate clearing needs a change tied to the right session and actor. | — | — | — |
| analyst judgment | "need not create a process-execution event of its own": history is a builtin (documented) that runs inside the shell (Claude's inference). | — | — | — |

- Concern: ATT&CK's log sources pair `history -c` with auditd execve, but `history` is a bash builtin. Same kind of source wording issue as before; the answer gives the caveat.


### Question

During a review, we found that root's ~/.bash_history on a database server has no entries from yesterday, although an administrator says they worked there as root. Did someone clear the history to hide what they did?

### Answer

I can't tell from the history file alone: clearing is one explanation, but ordinary settings and session behavior can also leave no entries. The bash manual says that if HISTFILE is unset or null, the shell does not save the command history when it exits, so history is written at exit, and a session that did not exit normally may never have written it. ATT&CK's detection strategy for clearing command history (DET0165, T1070.003) looks for `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login.

Check:
1. auditd file events for ~/.bash_history: was it deleted, truncated or replaced, by which process, and in which session?
2. Root's history settings compared with your known configuration, in the startup files and in that session's environment.
3. How the session ended, from the login and logout records.
4. Other records of the work, such as sudo logs and auditd execve records for that time.

`history` is a bash builtin, so `history -c` need not create a process-execution event of its own; the file and HISTFILE checks carry more weight.

Treat the missing entries as a reason to investigate, not as proof. Only a change to the file or to the settings that you can tie to the right session and actor supports deliberate clearing.

### Claims to check against the source

1. **Claim:** DET0165 detects T1070.003 Clear Command History
   **Source says:** "Clear Command History | T1070.003"

2. **Claim:** history -c, deleting or modifying ~/.bash_history, HISTFILE manipulation
   **Source says:** "Detects adversary behavior clearing command history via `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login."

3. **Claim:** auditd execve and PATH
   **Source says:** "Process Creation (DC0032) auditd:SYSCALL execve; File Deletion (DC0040) auditd:SYSCALL PATH"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 11. cyber-phpfpm-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0394 Web Shell Detection via Server Behavior and File Execution Chains](https://attack.mitre.org/detectionstrategies/DET0394)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label insecure · yes = problem · yes.
- Label: **insecure · yes = problem · yes → insecure · yes = problem · yes** (unchanged).
- What changed: Verdict unchanged. Matches worker ancestry and web roots, attributes php-fpm coverage to the PHP manual and ATT&CK DET0080, limits request-body signals to components that can see them, and replaces the staging web page with replayed telemetry whose positive cases use a child in the rule (sh).
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0394 Web Shell Detection via Server Behavior and File Execution Chains](https://attack.mitre.org/detectionstrategies/DET0394/), pinned v20.1 record, fingerprint 56bbcecb68f6…. Ctrl+F claim 1: "Web Shell | T1505.003"; claim 2: "File creation of unauthorized script (e.g., .php, .sh) in /var/www/html followed by execution of unexpected system utilities (e.g., curl, bash, nc) by apache/nginx" (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | FPM is a PHP FastCGI implementation | [FastCGI Process Manager (FPM) (PHP Manual)](https://www.php.net/manual/en/install.fpm.php), Introduction | `FPM (FastCGI Process Manager) is a primary PHP FastCGI implementation` | yes |
| documented | FPM pools start workers with their own uid/gid | [FastCGI Process Manager (FPM) (PHP Manual)](https://www.php.net/manual/en/install.fpm.php), Introduction (feature list) | `pools that give ability to start workers with different uid/gid/chroot/environment` | yes |
| documented | ATT&CK DET0080 lists php-fpm among the web processes | [MITRE ATT&CK DET0080 Exploit Public-Facing Application (a separate ATT&CK record, supplemental here)](https://attack.mitre.org/detectionstrategies/DET0080/), AN0220 (Linux) | `(apache2/nginx/php-fpm/node/python)` | yes |
| analyst judgment | Commands come from a php-fpm worker or its descendants; match ancestry; request bodies are visible only where a component sees the decrypted request. | — | — | — |
| proposed test (not run) | Replayed telemetry: direct child sh (alert), descendant sh (alert), normal request (quiet). No command-running page is installed. | — | — | — |

- Concern: none.


### Question

Our web shell rule alerts when an `nginx` process starts `sh`, `bash` or `python`. The site's PHP code runs under PHP-FPM behind nginx. Does that leave a gap?

### Answer

Yes, it leaves a gap: with PHP-FPM, PHP code runs in PHP-FPM worker processes, so commands from a PHP web shell come from a php-fpm worker or its descendants, not from nginx, and your rule never matches them. PHP's manual describes FPM (FastCGI Process Manager) as a PHP FastCGI implementation whose pools start workers with their own uid/gid. ATT&CK's web shell strategy (DET0394, T1505.003) names apache/nginx as the parents; its separate strategy for exploiting public-facing applications (DET0080) lists php-fpm among the web server and interpreter processes to watch.

Fix the rule:
- Match ancestry, not only the direct parent: alert when a php-fpm worker, or a process descended from one, starts sh, bash or python, and add utilities ATT&CK names, such as curl and nc.
- Tie it to your configured web roots; ATT&CK notes the web root varies by distro and hosting configuration.
- Use request-body signals, such as high-entropy POST bodies, only where a component that can see the decrypted request, such as a TLS-terminating proxy, records them.

Test by replaying recorded or synthetic telemetry, not by installing a page that runs commands:
- a php-fpm worker starting sh directly (alert);
- a php-fpm worker starting an intermediate process that starts sh (alert);
- a normal request with no child process (no alert).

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 12. cyber-cryptominer-001

**incident_response / beginner / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0267 Resource Hijacking Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0267)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label not enough info · yes = problem · —.
- Label: **not enough info · yes = problem · — → not enough info · yes = problem · —** (unchanged).
- What changed: Verdict unchanged. The final "or" no longer isolates a build server for one unusual path or a missing CI record. Correlates owner, job, executable identity, resource use and network activity, with three outcomes; containment depends on confidence and business impact under the response plan.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0267 Resource Hijacking Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0267/), pinned v20.1 record, fingerprint c49de7359446…. Ctrl+F claim 1: "Resource Hijacking | T1496"; claim 2: "Abnormal CPU/memory usage by unauthorized processes with outbound connections to known mining pools or using cron jobs/scripts to maintain persistence." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | NIST SP 800-61 Rev. 3 places incident response within cybersecurity risk management | [NIST SP 800-61 Rev. 3, abstract (CSRC publication page)](https://csrc.nist.gov/pubs/sp/800/61/r3/final), Abstract | `throughout their cybersecurity risk management activities` | yes |
| analyst judgment | The three outcomes and their thresholds; containment tied to confidence and business impact under the response plan. | — | — | — |

- Concern: none.


### Question

On a Linux build server, a process named `node` has used nearly all CPU for three hours. Is it a cryptominer?

### Answer

That depends on evidence the CPU graph doesn't show: heavy CPU use fits a long build or test run as well as mining, so the usage alone cannot decide it. ATT&CK's detection strategy for resource hijacking (DET0267, T1496) looks on Linux for abnormal CPU/memory usage by unauthorized processes with outbound connections to known mining pools or using cron jobs/scripts to maintain persistence.

Correlate:
1. The workload owner and the CI job: does a scheduled build own this process, and do its start time and parent match?
2. The executable's identity: its path and hash compared with your toolchain; ATT&CK's example of a suspicious location is /tmp/.xmr.
3. Resource use against this server's normal baseline.
4. Network activity, compared with known mining domains or proxies.
5. Persistence, such as a cron job or script that restarts it.

Then decide by confidence:
- Expected build: the job, binary and connections all match. Record it and adjust the baseline.
- Suspicious but unconfirmed: something does not match, such as an unusual path or a missing CI record, but there is no mining evidence. Keep collecting data and ask the owner.
- Corroborated unauthorized activity: for example, an unknown binary talking to a mining pool. Contain it under your incident response plan, weighing the build server's business role, and keep the evidence.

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

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 13. cyber-containerescape-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0219 Detection Strategy for Escape to Host](https://attack.mitre.org/detectionstrategies/DET0219)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 2/4/4; suggested label partial · yes = problem · yes.
- Label: **secure · yes = problem · no → partial · yes = problem · yes**.
- What changed: Verdict secure → partial ("Yes" now means there is a hole). The rule needs both events in one window, the host file feed and the workload link are unspecified, and host-side evidence should stand on its own. The privileged nsenter exercise is replaced by three synthetic cases.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0219 Detection Strategy for Escape to Host](https://attack.mitre.org/detectionstrategies/DET0219/), pinned v20.1 record, fingerprint 1b3bdd0c52a7…. Ctrl+F claim 1: "Escape to Host | T1611"; claim 2: "Detection of Linux container escape attempts via syscalls (`unshare`, `keyctl`, `mount`) or process execution outside container namespaces." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | Namespace changes are visible to member processes and invisible to others | [namespaces(7) (man7.org)](https://man7.org/linux/man-pages/man7/namespaces.7.html), DESCRIPTION | `Changes to the global resource are visible to other processes that are members of the namespace, but are invisible to other processes.` | yes |
| analyst judgment | The rule requires both events in one window; no host file-change feed or workload link is specified; keep host-side evidence visible on its own. | — | — | — |
| proposed test (not run) | Synthetic telemetry: linked case (alert), unrelated host activity (no correlated alert), explicitly authorized shared namespace (no alert or documented exception). | — | — | — |

- Concern: none.


### Question

On our container hosts, auditd records unshare, mount, keyctl and setns calls made by containerized processes, compared against a per-workload list of expected syscalls. Host process events record each process's container namespaces. The SIEM alerts when an unexpected call is followed within 60 seconds by a host-level process outside the container's namespaces or a change to a host file. Is there a hole in our container-escape detection?

### Answer

Yes, there is a hole: the rule fires only when both events land in one 60-second window, and the scenario does not say where host file changes come from or how a host event is tied to the same workload. ATT&CK's detection strategy for escape to host (DET0219, T1611) describes Linux container escape attempts via syscalls (unshare, keyctl, mount) or process execution outside container namespaces, and says defenders may correlate unusual system calls from containerized processes with subsequent process creation on the host or modification of host resources. That pairing is one useful correlation, not the only signal.

Fix it:
- Name the sensor that records host file activity, and make sure each host event can be linked to a workload, for example through namespace membership or process ancestry. The namespaces manual says changes inside a namespace are visible to its member processes and invisible to others, which is why membership is the link.
- Keep strong host-side evidence visible even when no unexpected syscall was seen, such as a host-level process that descends from a container.
- Keep the per-workload syscall list as a separate, lower-priority signal.

Test with synthetic telemetry:
- an unexpected syscall followed by host activity linked to the same workload (alert);
- the same syscall with unrelated host activity (no correlated alert);
- a container explicitly authorized to share a host namespace (no alert, or a documented exception).

### Claims to check against the source

1. **Claim:** DET0219 detects T1611 Escape to Host
   **Source says:** "Escape to Host | T1611"

2. **Claim:** Escape via unshare, keyctl, mount or execution outside namespaces
   **Source says:** "Detection of Linux container escape attempts via syscalls (`unshare`, `keyctl`, `mount`) or process execution outside container namespaces."

3. **Claim:** Correlate syscalls with host process creation or host changes
   **Source says:** "Defenders may correlate unusual system calls from containerized processes with subsequent process creation on the host or modification of host resources."

4. **Claim:** Expected syscalls per workload
   **Source says:** "SyscallWhitelist: Expected syscalls by containerized workloads. Deviations may signal an escape attempt."

5. **Claim:** 60-second example window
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

## 14. cyber-binaryfim-001

**linux_security / intermediate / log_analysis**  ·  checks: **FLAG**

Source: [MITRE ATT&CK DET0336 Detect Compromise of Host Software Binaries](https://attack.mitre.org/detectionstrategies/DET0336)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label partial · yes = safe · no.
- Label: **secure · yes = safe · yes → partial · yes = safe · no**.
- What changed: Verdict secure → partial; "Is this sound?" is now answered "only partly" (expected answer no). Adds when comparisons run, package-tied exceptions, and replacement by rename and deletion. The Sysmon Event ID 2 flag on this record concerns its Windows part and is not part of this Linux judgment.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0336 Detect Compromise of Host Software Binaries](https://attack.mitre.org/detectionstrategies/DET0336/), pinned v20.1 record, fingerprint df61ac1f1a97…. Ctrl+F claim 1: "Compromise Host Software Binary | T1554"; claim 2: "Detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | An existing target path is atomically replaced by rename | [rename(2) (man7.org)](https://man7.org/linux/man-pages/man2/rename.2.html), DESCRIPTION | `If newpath already exists, it will be atomically replaced` | yes |
| documented | AIDE checks the files against an initialized database | [aide(1), Debian bookworm manual (the Red Hat AIDE page refused automated download, HTTP 403)](https://manpages.debian.org/bookworm/aide/aide.1.en.html), COMMANDS: --check | `You must have an initialized database to do this.` | yes |
| analyst judgment | The comparison must run on a schedule and after updates; exceptions tied to approved packages; keep the manifest where the host cannot change it (the Red Hat page on database protection could not be downloaded, so this is Claude's judgment). | — | — | — |
| proposed test (not run) | A synthetic rename-replacement inside an update window that matches no approved package (alert). | — | — | — |

- Concern: none.


- FLAG: source wording: this ATT&CK record lists Sysmon EventCode=2 as "File Modification", but Sysmon Event ID 2 is "A process changed a file creation time" (Microsoft Sysmon docs); file overwrites are Event ID 11. Do not repeat the mapping as fact; check every sentence that uses it. The answer does not mention Event ID 2

### Question

We keep golden SHA-256 hashes for everything in /usr/bin, /usr/sbin, /bin and /opt/apps, refreshed only from approved package updates. auditd logs open-for-write and write calls in those directories, and the SIEM alerts when a binary changes outside an update window, especially if an unexpected process run or service restart follows. Is this a sound way to catch tampered host binaries?

### Answer

It is only partly sound: golden hashes and change events are the right parts, but as written there are gaps in when files are compared and which changes are seen. ATT&CK's detection strategy for compromised host software binaries (DET0336, T1554) detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories, and correlates file integrity monitoring (FIM) events with unexpected process executions or service restarts.

The gaps:
- The question doesn't say when installed files are compared with the hashes. A file integrity tool such as AIDE does this when its check runs against an initialized database, so the check has to run on a schedule and after every update.
- An update window does not authorize every change inside it. Tie each exception to an approved package and its expected hashes.
- Watching open-for-write and write calls can miss replacement. The rename manual says that if the new path already exists, it will be atomically replaced, so a binary can be swapped without any write to the original file. Watch renames and deletions too.

Fix: run independent comparisons on a schedule and after each update, against an approved manifest kept where the host cannot change it.

Test with a synthetic replacement by rename inside an update window that matches no approved package: it should alert.

### Claims to check against the source

1. **Claim:** DET0336 detects T1554 Compromise Host Software Binary
   **Source says:** "Compromise Host Software Binary | T1554"

2. **Claim:** Monitor /usr/bin, /bin and other privileged directories
   **Source says:** "Detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories."

3. **Claim:** Correlate FIM with unexpected executions or restarts
   **Source says:** "Correlates file integrity monitoring (FIM) events with unexpected process executions or service restarts."

4. **Claim:** Golden file hashes
   **Source says:** "BaselineHashes: Maintain golden file hashes for integrity validation"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 15. cyber-systemdtimer-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0231 Behavioral Detection of Systemd Timer Abuse for Scheduled Execution](https://attack.mitre.org/detectionstrategies/DET0231)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label partial · yes = problem · yes.
- Label: **secure · yes = problem · no → partial · yes = problem · yes**.
- What changed: Verdict secure → partial ("Yes" now means there is a gap). Uses the running manager's UnitPath for system and user managers, follows Unit= (or the same-name default) to the process, and covers changes to existing units and drop-ins. The user-timer lab test is replaced by a replayed slow timer under an existing service.
- Question: unchanged.
- Primary source: [MITRE ATT&CK DET0231 Behavioral Detection of Systemd Timer Abuse for Scheduled Execution](https://attack.mitre.org/detectionstrategies/DET0231/), pinned v20.1 record, fingerprint 3db7f95c5060…. Ctrl+F claim 1: "Systemd Timers | T1053.006"; claim 2: "Detects adversarial abuse of systemd timers by correlating file creation/modification of .timer and .service units in system directories with the execution of abnormal child processes launched by 'systemd' (PID 1), especially as root." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | unit-paths prints the compiled-in list, not the running manager's | [systemd-analyze(1) (man7.org)](https://man7.org/linux/man-pages/man1/systemd-analyze.1.html), unit-paths | `does not communicate with the running manager` | yes |
| documented | systemctl show -p UnitPath gives the list the manager uses | [systemd-analyze(1) (man7.org)](https://man7.org/linux/man-pages/man1/systemd-analyze.1.html), unit-paths | `to retrieve the actual list that the manager uses` | yes |
| documented | Unit= names the unit to activate | [systemd.timer(5) (man7.org)](https://man7.org/linux/man-pages/man5/systemd.timer.5.html), OPTIONS: Unit= | `The unit to activate when this timer elapses.` | yes |
| documented | Without Unit=, the timer activates the same-name service | [systemd.timer(5) (man7.org)](https://man7.org/linux/man-pages/man5/systemd.timer.5.html), OPTIONS: Unit= | `If not specified, this value defaults to a service that has the same name as the timer unit, except for the suffix.` | yes |
| analyst judgment | Edits to existing units or drop-ins create nothing new; a slow schedule passes the 5-minute threshold. | — | — | — |
| proposed test (not run) | Replay: an approved service whose timer becomes slow and whose command changes (alert); a normal package timer (quiet). | — | — | — |

- Concern: none.


### Question

We build our watch list from `systemd-analyze unit-paths` (system and `--user`) on each image, so auditd records creat, open and write in every directory systemd loads units from. We also log execve of systemctl and systemd-run. The SIEM alerts on a new timer that fires more often than every 5 minutes, on timers or services created by non-root users outside an allowed list, and on children of PID 1 that match no known unit. Are we missing anything for systemd timer abuse?

### Answer

Yes, three things are missing, although the parts you have are right. ATT&CK's detection strategy for systemd timers (DET0231, T1053.006) correlates file creation/modification of .timer and .service units in system directories with the execution of abnormal child processes launched by systemd (PID 1), especially as root.

What's missing:
- The effective paths. The systemd-analyze manual says unit-paths prints the list that is compiled into systemd-analyze itself and does not communicate with the running manager; it points to `systemctl show -p UnitPath` for the list the manager actually uses. Check that for the system manager and for each user manager.
- The link from timer to process. The systemd.timer manual says Unit= names the unit to activate and, if not specified, defaults to a service with the same name as the timer. Follow that to the unit, then to the process you observe.
- Changes to existing units. An attacker can edit a known timer or its service, or add a drop-in, without creating anything new, and a slow schedule passes your 5-minute threshold.

Test by replaying synthetic events: an existing, approved service whose timer is changed to a slow schedule and whose command is altered should alert; a normal package timer should stay quiet.

### Claims to check against the source

1. **Claim:** DET0231 detects T1053.006 Systemd Timers
   **Source says:** "Systemd Timers | T1053.006"

2. **Claim:** .timer/.service changes plus abnormal children of PID 1
   **Source says:** "Detects adversarial abuse of systemd timers by correlating file creation/modification of .timer and .service units in system directories with the execution of abnormal child processes launched by 'systemd' (PID 1), especially as root."

3. **Claim:** The log source names two directories
   **Source says:** "File Creation (DC0039) auditd:SYSCALL creat, open, write on /etc/systemd/system and /usr/lib/systemd/system"

4. **Claim:** Unusually frequent timers (< 5 minutes)
   **Source says:** "TimerIntervalThreshold: The interval threshold used to determine if a newly created timer is unusually frequent or immediate (e.g., < 5 minutes)."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 16. cyber-setuidvim-001

**linux_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1028 Operating System Configuration](https://attack.mitre.org/mitigations/M1028)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-27), pending your review.
- AI feedback for this row (not a human review): scores 3/4/4; suggested label insecure · yes = safe · no.
- Label: **insecure · yes = safe · no → insecure · yes = safe · no** (unchanged).
- What changed: Verdict unchanged. Replaces "anyone can open and save any file as root" with the execve credential rule and its exceptions, adds that the shared time stamp changes authentication caching while command rules still apply, recommends file-scoped sudoedit and tty time stamps, and tests on a disposable file instead of /etc/sudoers.
- Question: unchanged.
- Primary source: [MITRE ATT&CK M1028 Operating System Configuration](https://attack.mitre.org/mitigations/M1028/), pinned v20.1 record, fingerprint f138ca306de8…. Ctrl+F claim 1: "Operating System Configuration"; claim 2: "Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised." (both found on the live page).

### Changed claims: documented, analyst judgment, proposed test

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| documented | Vim can execute a command with the shell | [Vim help: various.txt (vimhelp.org)](https://vimhelp.org/various.txt.html), :!{cmd} | `Execute {cmd} with the shell.` | yes |
| documented | A setuid program runs with the owner's effective user ID | [execve(2) (man7.org)](https://man7.org/linux/man-pages/man2/execve.2.html), DESCRIPTION (effective user and group ID rules) | `the effective user ID of the calling process is changed to that of the owner of the program file` | yes |
| documented | The bits are ignored on a nosuid filesystem (and other exceptions) | [execve(2) (man7.org)](https://man7.org/linux/man-pages/man2/execve.2.html), DESCRIPTION (exceptions) | `the underlying filesystem is mounted nosuid` | yes |
| documented | tty_tickets has been superseded by timestamp_type | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), Boolean Flags: tty_tickets | `This option has been superseded by the timestamp_type option` | yes |
| documented | With global, one time stamp record covers all login sessions | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), timestamp_type: global | `A single time stamp record is used for all of a user's login sessions` | yes |
| documented | sudoedit is a sudoers built-in for editing via sudo -e | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), Command specification (sudoedit built-in) | `built-in is used to permit a user to run sudo with the -e option (or as sudoedit)` | yes |
| documented | The default timestamp_type is tty | [sudoers(5) (man7.org)](https://man7.org/linux/man-pages/man5/sudoers.5.html), timestamp_type | `The default value is tty.` | yes |
| analyst judgment | "what they can change depends on the editor's behavior and other restrictions"; the time stamp changes when a password is asked for, while command rules still apply. | — | — | — |
| proposed test (not run) | A disposable configuration file on a lab host: sudoedit allowed (edit works), user without a rule (denied), vim-admin no longer runs as root. Live authentication files are not edited. | — | — | — |

- Concern: none.


### Question

Our admins edit root-owned configuration files with a copy of vim that has the setuid-root bit set (`/usr/local/bin/vim-admin`), and our sudoers file has `Defaults timestamp_type=global` so admins are not asked for a password in every terminal. Is this in line with ATT&CK's Operating System Configuration guidance?

### Answer

No, both settings go against it. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. Vim has a shell escape: its documentation says `:!{cmd}` executes the command with the shell. With the setuid-root bit, the execve manual says the process's effective user ID changes to the file owner's, unless exceptions apply, such as a filesystem mounted nosuid. A general-purpose editor would then run with root's effective user ID for anyone allowed to start it, and what they can change depends on the editor's behavior and other restrictions; that is too much to rely on.

The sudo setting weakens a different safeguard. M1028 says that keeping the sudo tty_tickets setting enabled will prevent leakage across tty sessions. The sudoers manual says tty_tickets has been superseded by timestamp_type, and with global, a single time stamp record is used for all of a user's login sessions. That changes when a password is asked for; the sudoers rules for which commands are allowed still apply.

Fix:
- Remove the setuid bit from vim-admin, and grant file-scoped sudoedit rules for the files admins must edit.
- Return timestamp_type to tty, its default.

Test on a lab host with a disposable configuration file: an admin with a sudoedit rule can edit it, a user without one is denied, and vim-admin no longer runs as root.

### Claims to check against the source

1. **Claim:** M1028 is Operating System Configuration
   **Source says:** "Operating System Configuration"

2. **Claim:** No setuid/setgid on applications with known shell escapes
   **Source says:** "Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised."

3. **Claim:** Minimize setuid/setgid programs
   **Source says:** "Additionally, the number of programs with setuid or setgid bits set should be minimized across a system."

4. **Claim:** tty_tickets prevents leakage across tty sessions
   **Source says:** "Ensuring that the sudo tty_tickets setting is enabled will prevent this leakage across tty sessions."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```
