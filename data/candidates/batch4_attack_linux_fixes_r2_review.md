# Review sheet: batch4_attack_linux_fixes_r2.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## Round 2 review, 2026-11-27

All 16 candidates are pending Yassin’s review. Row numbers below each heading refer to the original batch of 20. Rows 2 and 6 retain Claude’s round-1 answers. Codex edited the other 14 answers. All questions, suggested labels and pinned MITRE evidence are identical to round 1. The four original examples outside these 16 remain pending separately.

[Round 1 review and detailed evidence](batch4_attack_linux_fixes_review.md) · source candidate SHA-256 `bd5b5f12cdf58dd908913171a700574f1abf0db73601dd8c5c6a7af57be0ae65`.

**Verification.** Candidate checker: 16 checked, 0 failures, 1 flag (the Windows Sysmon Event 2 wording in row 16’s source, unused in its Linux answer). All 62 MITRE quotes match the pinned text literally. Round 1’s sheet contains 48 documented-claim entries, 19 analyst judgments and 13 proposed tests. Fresh checks against the archived page copies reproduced 32/32 MITRE anchors (normalized text) and 48/48 supplemental search strings. These counts describe the original saved pages. This round checked the technical corrections against the linked references, including release-tagged Linux and OpenSSH source code.

**Hypothetical 70-example preview.** Assuming the batch 3 and batch 4 draft labels: 0 failures, 1 warning. Secure is 12/70, below the 25% minimum. Insufficient is 8/70, above the 10% minimum. There are 56 yes/no questions, 8 without a definite answer and 48 with one (28 no, 20 yes). The opening-shortcut check passes. These figures do not constitute label approval.

## 1. cyber-cronpersist-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0290 Cross-Platform Detection of Cron Job Abuse for Persistence and Execution](https://attack.mitre.org/detectionstrategies/DET0290)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 1. Suggested label:** partial · yes = problem · yes. **Status:** AI-generated, pending Yassin’s review.

An execution record containing the expected path can refer to changed content. The manifest comparison and fixtures are analyst recommendations.

**Supporting sources.** [Debian cron(8), default periodic jobs](https://manpages.debian.org/bookworm/cron/cron.8.en.html) (find `as they are run by run-parts`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

On our Linux servers, only root and our configuration tool may schedule cron jobs. auditd records writes to the system crontab, the cron.d directory and every user's crontab spool file on each distribution we run, plus every execve. The SIEM alerts when a cron entry is created or changed by any other account or by an unusual parent process, links each new entry to the program it starts at its first scheduled run, and gives extra weight to jobs that run every minute. Is there a gap in how we detect cron persistence?

### Answer

Yes, the rule covers changes to crontabs, but you also need visibility into the scripts your existing jobs run. ATT&CK's detection strategy for cron (DET0290, T1053.003) detects creation or modification of crontab entries by non-root users or from abnormal parent processes, followed by the execution of uncommon binaries at scheduled intervals. You record each new entry's first execution. Check whether an unexpected target also alerts for an otherwise approved entry. Two gaps remain:
- Periodic job directories. On Debian, for example, cron's manual says the files under /etc/cron.hourly, /etc/cron.daily, /etc/cron.weekly and /etc/cron.monthly are run by run-parts, so adding or changing a script there changes what runs without touching a crontab line.
- Changed targets. An approved entry can keep its line while the script it calls is replaced. An execution record can show the usual script path even when the file at that path has changed.

Close the gaps:
- Inventory the cron paths on each distribution you run; ATT&CK notes that crontab paths may vary across distros or deployments.
- Watch the periodic directories and the scripts approved jobs call. Compare changes with the authorized deployment manifest, including its expected content hashes.
- Use the file identity and the approved version when investigating a run.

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
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 5
NOTES: An approved cron entry can stay unchanged while the script it runs is replaced. “Eligible executable scripts” would make the Debian periodic-directory example more precise. I accept the answer as written.
```

---

## 2. cyber-systemdsvc-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0253 Detection of Systemd Service Creation or Modification on Linux](https://attack.mitre.org/detectionstrategies/DET0253)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 2. Suggested label:** insecure · yes = safe · no. **Status:** AI-generated, pending Yassin’s review.

Round 1 wording retained after review.

**Supporting sources.** [systemctl(1), enable](https://man7.org/linux/man-pages/man1/systemctl.1.html) (find `enable UNIT`) · [systemd.unit(5), drop-ins](https://man7.org/linux/man-pages/man5/systemd.unit.5.html) (find `drop-in`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The label insecure · yes = safe · no fits. Plain systemctl enable creates links for the service. It does not establish that the service ran. A drop-in can also change an existing service without editing its main unit file. That supports the answer’s recommendation to alert on unexpected configuration changes and use process records to confirm execution. [MITRE DET0253](https://attack.mitre.org/detectionstrategies/DET0253/) · [systemctl manual](https://man7.org/linux/man-pages/man1/systemctl.1.html) · systemd.unit manual The one clarity improvement is in the test. I’d write “An expected, verified package installation should stay quiet.” An unexpected change to a familiar package’s service should still alert.
```

---

## 3. cyber-ldpreload-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0435 Detection Strategy for Hijack Execution Flow: Dynamic Linker Hijacking](https://attack.mitre.org/detectionstrategies/DET0435)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 4. Suggested label:** partial · yes = safe · no. **Status:** AI-generated, pending Yassin’s review.

Distinguish configuration from an actual library load. Falco documents named environment fields; collection on the installed driver is a proposed validation. The Linux v6.12 source provides a reproducible reference for Audit EXECVE arguments.

**Supporting sources.** [Linux v6.12, audit_log_execve_info](https://raw.githubusercontent.com/torvalds/linux/v6.12/kernel/auditsc.c) (find `context->execve.argc`) · [Falco supported fields, process environment](https://falco.org/docs/reference/rules/supported-fields/) (find `proc.env[ENV_NAME]`) · [proc_pid_environ(5), access check](https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html) (find `PTRACE_MODE_READ_FSCREDS`) · [ld.so(8), environment and loader restrictions](https://man7.org/linux/man-pages/man8/ld.so.8.html) (find `secure-execution mode`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

Our EDR alerts when a new `.so` file is created under /tmp or any home directory. Does that cover LD_PRELOAD hijacking on our production servers?

### Answer

It covers one signal, but not LD_PRELOAD hijacking as a whole: a library can be preloaded from a path you don't watch, and nothing checks which processes actually started with it. MITRE DET0435 identifies unexpected loader settings at execution, new shared libraries and abnormal process behavior as signals. Finding a setting does not establish that the loader honored it.

Add the missing parts, with a sensor that can see them:
- Standard Linux Audit EXECVE records log a program's arguments, not its environment, so they cannot show LD_PRELOAD on their own. For example, Falco documents proc.env[NAME]. Verify on your deployed driver that an exec event includes the selected LD_PRELOAD field. Export only that field or a presence indicator; environment blocks can contain secrets.
- As a fallback, /proc/pid/environ shows a running process's initial environment, but access is subject to a ptrace access check, and short-lived processes may exit before you look.
- Watch /etc/ld.so.preload. The ld.so manual says it lists libraries for programs using that dynamic loader. Statically linked programs do not use it, and secure execution restricts environment-based preloading.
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


**Original batch row 5. Suggested label:** partial · yes = safe · no. **Status:** AI-generated, pending Yassin’s review.

A setgid bit can result in a group transition; matching credentials or ignored mode bits are distinct cases. The proposed records now exercise the observed transitions and a negative case.

**Supporting sources.** [execve(2), credentials and exceptions](https://man7.org/linux/man-pages/man2/execve.2.html) (find `effective group ID`) · [chmod(2), set-ID bits](https://man7.org/linux/man-pages/man2/chmod.2.html) (find `S_ISGID`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

Our auditd rules record the whole chmod family of system calls (chmod, fchmod and fchmodat) and every execve. The SIEM alerts when a chmod sets the setuid or setgid bit on a file under /tmp, /var/tmp or /home and that file then runs with an effective user ID different from the real user ID within 15 minutes. Is this a sound detection for setuid and setgid abuse from writable paths?

### Answer

It covers the stated setuid pattern, but it misses a group-only transition. Your rule looks for an effective user ID that differs from the real user ID. The execve manual says that if the set-group-ID bit is set on the program file, the effective group ID of the calling process is set to the group of the program file, so a setgid-only executable can change the effective group while leaving the user ID unchanged. If the group already matches or the kernel ignores the bit, there may be no transition. ATT&CK's detection strategy for setuid and setgid (DET0110, T1548.001) correlates chmod operations setting setuid/setgid bits followed by privileged process execution (EUID != UID), especially from user-writable or abnormal paths; for the setgid bit, the matching check is the effective group ID.

Fix it:
- Record the file's owner, group and mode, plus the process credentials before and after execution when available. A real/effective ID mismatch alone does not identify when it arose.
- Correlate the permission change and the run on the same file, not only the same directory.
- Verify which permission-change system calls your kernel provides and your sensor records. The manual names chmod, fchmod and fchmodat, but the list on your kernel and sensor is what counts.

Test by replaying synthetic events: a user-ID transition and a group-only transition on the corresponding marked file should both alert. A permission change followed by execution with unchanged credentials should stay quiet for this transition rule.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: All four MITRE quotes matched the pinned record. A setgid executable can change the process’s effective group ID while leaving its user ID unchanged, so the stated rule can miss that case. The proposed replay tests this directly by linking the permission change to execution of the same file and comparing credentials before and after. The replay has not been run. [MITRE DET0110](https://attack.mitre.org/detectionstrategies/DET0110/) · [Linux execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html)
```

---

## 5. cyber-sudocache-001

**incident_response / intermediate / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0052 Behavioral Detection Strategy for Abuse of Sudo and Sudo Caching](https://attack.mitre.org/detectionstrategies/DET0052)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 6. Suggested label:** insufficient · yes = problem · —. **Status:** AI-generated, pending Yassin’s review.

Round 1 wording retained after review.

**Supporting sources.** [sudoers(5), caching, timestamp_type and timestamp_timeout](https://man7.org/linux/man-pages/man5/sudoers.5.html) (find `If no terminal is present`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: One password prompt across ten minutes is consistent with normal sudo use. Successive commands in the same cache context can refresh the five-minute timestamp. The answer correctly asks whether the account, commands and timing match the authorized deployment before drawing a conclusion. All three MITRE quotes matched the pinned record. [sudoers manual](https://man7.org/linux/man-pages/man5/sudoers.5.html) · [sudo timestamp handling](https://github.com/sudo-project/sudo/blob/main/plugins/sudoers/check.c) · [MITRE DET0052](https://attack.mitre.org/detectionstrategies/DET0052/)
```

---

## 6. cyber-kmod-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0450 Detection Strategy for Kernel Modules and Extensions Autostart Execution](https://attack.mitre.org/detectionstrategies/DET0450)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 7. Suggested label:** insecure · yes = problem · yes. **Status:** AI-generated, pending Yassin’s review.

File and helper events give context. The kernel-side outcome distinguishes a successful load from a refused request.

**Supporting sources.** [init_module(2), errors](https://man7.org/linux/man-pages/man2/init_module.2.html) (find `CAP_SYS_MODULE`) · [Linux module signing, enforcement](https://docs.kernel.org/admin-guide/module-signing.html) (find `module.sig_enforce=1`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

Our hardening guide says only root can load kernel modules, so we decided not to log `insmod`, `modprobe` or changes under /lib/modules. Does that leave a gap?

### Answer

Yes, it leaves a detection gap: omitting those sources removes useful context. Even when collected, a helper invocation or a file change alone cannot establish that a module loaded. ATT&CK's detection strategy for kernel modules (DET0450, T1547.006) monitors kernel module load/unload activity via modprobe, insmod, rmmod, or direct manipulation of /lib/modules.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: All three pinned MITRE quotes matched. Seeing modprobe run or a .ko file change leaves the outcome uncertain. The kernel’s return value shows whether the load succeeded. I also verified the previously unchecked point: delete_module reports whether an unload succeeded. The proposed replay checks a successful load and a denied attempt. It has not been run. [MITRE DET0450](https://attack.mitre.org/detectionstrategies/DET0450/) · [Linux module loading](https://man7.org/linux/man-pages/man2/init_module.2.html) · [Linux module unloading](https://man7.org/linux/man-pages/man2/delete_module.2.html)
```

---

## 7. cyber-bashrc-001

**linux_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0020 Detect Shell Configuration Modification for Persistence via Event-Triggered Execution](https://attack.mitre.org/detectionstrategies/DET0020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 8. Suggested label:** partial · yes = problem · yes. **Status:** AI-generated, pending Yassin’s review.

Removed the claim of complete Bash file coverage. Bash documents noninteractive startup and the first readable login profile. The logout gap depends on session duration.

**Supporting sources.** [bash(1), INVOCATION](https://man7.org/linux/man-pages/man1/bash.1.html) (find `BASH_ENV`) · [bash(1), login-shell exit](https://man7.org/linux/man-pages/man1/bash.1.html) (find `~/.bash_logout`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

All accounts on our servers use bash. We monitor writes, renames and deletions of /etc/profile and every script it sources, /etc/bash.bashrc (which bash on our Debian servers also reads), and ~/.bash_profile, ~/.bash_login, ~/.profile, ~/.bashrc and ~/.bash_logout for every account, including root and service accounts. An alert fires when a change is followed, within five minutes of the next shell start, by an unexpected program or a new outbound connection. Is anything missing from our shell-configuration persistence detection?

### Answer

Yes, the five-minute startup window can miss logout activity in longer sessions. The listed files cover common interactive and login cases. If noninteractive Bash runs here, also inventory any startup file selected by BASH_ENV. The bash manual says that when an interactive login shell exits, bash reads and executes commands from ~/.bash_logout, and that can be hours after the session began. ATT&CK's detection strategy for Unix shell configuration modification (DET0020, T1546.004) detects modification of shell startup/logout scripts such as ~/.bashrc, ~/.bash_profile, or /etc/profile, followed by anomalous process execution or network connections upon interactive or remote shell login.

Fix it:
- Correlate changes to ~/.bash_logout with the session's exit, not its start, and check that the session and account match the changed file.
- Keep the startup files tied to shell start, as you do. A login shell reads only the first of ~/.bash_profile, ~/.bash_login and ~/.profile that exists and is readable, so which file actually runs depends on which ones are present.

Test with synthetic events:
- a change to the profile file the test login shell actually reads (use the first existing, readable profile in Bash's search order), followed by an unexpected program at login (alert);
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


**Original batch row 9. Suggested label:** insecure · yes = problem · yes. **Status:** AI-generated, pending Yassin’s review.

The userspace open() convention differs from the raw Linux Audit exit field. A positive, properly correlated read supports access to bytes. Transfer needs separate evidence.

**Supporting sources.** [Red Hat audit guide, Understanding Audit log files](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/security_hardening/auditing-the-system_security-hardening) (find `success=no exit=-13`) · [open(2), RETURN VALUE](https://man7.org/linux/man-pages/man2/open.2.html) (find `new file descriptor`) · [read(2), RETURN VALUE](https://man7.org/linux/man-pages/man2/read.2.html) (find `number of bytes read`) · [shadow(5), DESCRIPTION](https://man7.org/linux/man-pages/man5/shadow.5.html) (find `regular users`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

Our auditd alert shows `awk` opening /etc/shadow for reading, running as the web server account www-data, two minutes after a burst of errors in the web application's log. Is this a problem?

### Answer

Yes, investigate it urgently: access to /etc/shadow by this web service is unexpected unless an authorized workflow explains it, and the shadow file's manual says it must not be readable by regular users if password security is to be maintained. What the alert shows is a request to open the file for reading. A successful open, bytes actually read and data leaving the host are separate facts, and nearby web errors alone do not prove a web exploit. ATT&CK's detection strategy for /etc/passwd and /etc/shadow (DET0446, T1003.008) describes anomalous read behaviors tied to non-root or unusual users.

Establish each fact:
1. Check success and exit in the audit SYSCALL record. A successful open returns a file descriptor; a raw audit failure can carry a negative error number. Link any available read to the same process and open descriptor during its lifetime. A positive read count supports access to bytes; a missing read record leaves that open.
2. The identity behind it: the real and effective user, and the permissions in effect at the event time if available.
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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The account and file warrant investigation. Red Hat’s audit example shows how to identify a failed open. A successful open yields a descriptor, a positive read count establishes that bytes were read, and disclosure requires further evidence. [Red Hat audit guide](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/security_hardening/auditing-the-system_security-hardening) · [Linux read manual](https://man7.org/linux/man-pages/man2/read.2.html)
```

---

## 9. cyber-sshguess-001

**linux_security / beginner / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0551 Password Guessing via Multi-Source Authentication Failure Correlation](https://attack.mitre.org/detectionstrategies/DET0551)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 11. Suggested label:** secure · yes = safe · yes. **Status:** AI-generated, pending Yassin’s review.

The five-failure negative case applies only to an ordinary account. The high-value-account fixture uses its own threshold. The SSH listener context and accepted-login feed already appear in the round-1 question.

**Supporting sources.** [OpenSSH portable V_9_9_P2, auth_log](https://raw.githubusercontent.com/openssh/openssh-portable/V_9_9_P2/auth.c) (find `ssh_remote_port(ssh)`) · [OpenSSH sshd_config(5), Port](https://man.openbsd.org/sshd_config#Port) (find `Port`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

Our SSH servers listen on port 2222. The SIEM ingests sshd's failed-password and accepted-login messages from syslog, and the collector tags each event with the server's listener port from its own configuration. It alerts when one remote address has more than 5 failed passwords in 2 minutes against that listener, with a lower threshold for root and service accounts, and raises the alert to high priority if the same address then logs in successfully. Is this a sound detection for SSH password guessing?

### Answer

Yes, for password guessing from a single address this is sound, because the SIEM has both the failures and the successes, plus the listener context. ATT&CK's detection strategy for password guessing (DET0551, T1110.001) looks on Linux for repeated failed SSH login attempts followed by a possible success from the same remote host. Taking port 2222 from the collector's configuration matters: in OpenSSH's authentication log message, the port after the remote address is the client's port, while sshd_config's Port is the port sshd listens on.

Keep it accurate:
- Correlate server, user, remote address and time, so the success you escalate is tied to the failures.
- Treat a success after failures as a lead to confirm with the account owner; one shared address, such as a NAT gateway, can mix several users.
- ATT&CK's example threshold counts consecutive failures, while your rolling count does not reset after a success. Decide which you want and test it.
- Monitor the log feed with a collector heartbeat rather than by the absence of failures, since quiet periods are normal.

Test with synthetic event sequences: on an ordinary account, use six failures within two minutes and then a success from the same address (high priority); five alone should remain below that account's threshold. Separately exercise a high-value account at its lower threshold and a sequence with an intervening success.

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


**Original batch row 12. Suggested label:** insufficient · yes = problem · —. **Status:** AI-generated, pending Yassin’s review.

A Bash shell variable need not be exported, and history can be saved during a session. Multiple independent forms of evidence can support a finding.

**Supporting sources.** [bash(1), HISTORY, SHELL BUILTIN COMMANDS and ENVIRONMENT](https://man7.org/linux/man-pages/man1/bash.1.html) (find `HISTFILE`) · [proc_pid_environ(5), initial environment](https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html) (find `initial environment`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

During a review, we found that root's ~/.bash_history on a database server has no entries from yesterday, although an administrator says they worked there as root. Did someone clear the history to hide what they did?

### Answer

I can't tell from the history file alone: clearing is one explanation, but ordinary settings and session behavior can also leave no entries. The bash manual says that if HISTFILE is unset or null, the shell does not save the command history when it exits, and an open or interrupted session may not yet have saved its entries. History can also be written during a session. ATT&CK's detection strategy for clearing command history (DET0165, T1070.003) looks for `history -c`, deletion or modification of ~/.bash_history, or manipulation of the HISTFILE environment variable post-login.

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


**Original batch row 13. Suggested label:** insecure · yes = problem · yes. **Status:** AI-generated, pending Yassin’s review.

Limit alerts to unexpected worker behavior. Compare with a legitimate child process, and use derived metadata where available rather than logging sensitive request contents.

**Supporting sources.** [PHP manual, FPM worker pools](https://www.php.net/manual/en/install.fpm.php) (find `pools`) · [MITRE DET0080, Linux web process list](https://attack.mitre.org/detectionstrategies/DET0080/) (find `php-fpm`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

Our web shell rule alerts when an `nginx` process starts `sh`, `bash` or `python`. The site's PHP code runs under PHP-FPM behind nginx. Does that leave a gap?

### Answer

Yes, it leaves a gap: with PHP-FPM, PHP code runs in PHP-FPM worker processes, so PHP-initiated child processes can descend from a PHP-FPM worker. An nginx-only parent rule misses that execution path. PHP's manual describes FPM (FastCGI Process Manager) as a PHP FastCGI implementation whose pools start workers with their own uid/gid. ATT&CK's web shell strategy (DET0394, T1505.003) names apache/nginx as the parents; its separate strategy for exploiting public-facing applications (DET0080) lists php-fpm among the web server and interpreter processes to watch.

Fix the rule:
- Match ancestry, not only the direct parent: inspect those children of PHP-FPM workers and their descendants. Alert on unexpected combinations for the pool, accounting for any approved application jobs.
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


**Original batch row 14. Suggested label:** insufficient · yes = problem · —. **Status:** AI-generated, pending Yassin’s review.

A pool connection can support a mining hypothesis. Workload ownership or policy determines authorization. A single normal-looking build need not change the baseline.

**Supporting sources.** [NIST SP 800-61 Rev. 3, risk-based incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) (find `cybersecurity risk management activities`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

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
- Expected build: the job, binary and connections all match. Record the explanation. Update the baseline only if the owner verifies this is expected recurring work.
- Suspicious but unconfirmed: something does not match, such as an unusual path or a missing CI record, but there is no mining evidence. Keep collecting data and ask the owner.
- Corroborated unauthorized activity: telemetry links the process to mining work and the workload owner or applicable policy establishes that it is unauthorized. Contain it under the incident response plan, weighing confidence, urgency and the build server's role. Preserve the evidence.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: High CPU use fits both a legitimate build and mining. The answer checks what work the process performed and whether the owner authorized it before recommending containment. [MITRE DET0267](https://attack.mitre.org/detectionstrategies/DET0267/) · [NIST incident response guidance](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
```

---

## 13. cyber-containerescape-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0219 Detection Strategy for Escape to Host](https://attack.mitre.org/detectionstrategies/DET0219)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 15. Suggested label:** partial · yes = problem · yes. **Status:** AI-generated, pending Yassin’s review.

Namespace identity can corroborate attribution, but shared membership alone is insufficient. Scope the negative control to the authorized sharing rather than the entire workload.

**Supporting sources.** [namespaces(7), DESCRIPTION and namespace membership](https://man7.org/linux/man-pages/man7/namespaces.7.html) (find `global system resource`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

On our container hosts, auditd records unshare, mount, keyctl and setns calls made by containerized processes, compared against a per-workload list of expected syscalls. Host process events record each process's container namespaces. The SIEM alerts when an unexpected call is followed within 60 seconds by a host-level process outside the container's namespaces or a change to a host file. Is there a hole in our container-escape detection?

### Answer

Yes, there is a hole: the rule fires only when both events land in one 60-second window, and the scenario does not say where host file changes come from or how a host event is tied to the same workload. ATT&CK's detection strategy for escape to host (DET0219, T1611) describes Linux container escape attempts via syscalls (unshare, keyctl, mount) or process execution outside container namespaces, and says defenders may correlate unusual system calls from containerized processes with subsequent process creation on the host or modification of host resources. That pairing is one useful correlation, not the only signal.

Fix it:
- Name the sensor that records host file activity, and make sure each host event can be linked to a workload, for example through namespace membership or process ancestry. A namespace isolates a particular resource. Record the namespace type and identity, process identity, ancestry and runtime workload ID. A shared namespace alone cannot identify which workload performed a host-file action.
- Keep strong host-side evidence visible even when no unexpected syscall was seen, such as a host-level process that descends from a container.
- Keep the per-workload syscall list as a separate, lower-priority signal.

Test with synthetic telemetry:
- an unexpected syscall followed by host activity linked to the same workload (alert);
- the same syscall with unrelated host activity (no correlated alert);
- the approved namespace sharing alone (quiet), followed by an unrelated unauthorized host change (still evaluated). Keep any exception specific to the approved activity.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Events close together in time can belong to different workloads. The answer asks for evidence linking the host action to the container, and its negative test uses unrelated host activity to check that distinction. [MITRE DET0219](https://attack.mitre.org/detectionstrategies/DET0219/) · [Linux namespaces manual](https://man7.org/linux/man-pages/man7/namespaces.7.html)
```

---

## 14. cyber-binaryfim-001

**linux_security / intermediate / log_analysis**  ·  checks: **FLAG**

Source: [MITRE ATT&CK DET0336 Detect Compromise of Host Software Binaries](https://attack.mitre.org/detectionstrategies/DET0336)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: source wording: this ATT&CK record lists Sysmon EventCode=2 as "File Modification", but Sysmon Event ID 2 is "A process changed a file creation time" (Microsoft Sysmon docs); file overwrites are Event ID 11. Do not repeat the mapping as fact; check every sentence that uses it. The answer does not mention Event ID 2


**Original batch row 16. Suggested label:** partial · yes = safe · no. **Status:** AI-generated, pending Yassin’s review.

Separate AIDE's documented comparison from the proposed schedule. Check package contents before trusting a replacement baseline. Red Hat documents protecting the database and tool.

**Supporting sources.** [Debian aide(1), check](https://manpages.debian.org/bookworm/aide/aide.1.en.html) (find `initialized database`) · [rename(2), replacing an existing path](https://man7.org/linux/man-pages/man2/rename.2.html) (find `atomically replaced`) · [Red Hat, Checking integrity with AIDE, protecting the database and tool](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/security_hardening/checking-integrity-with-aide_security-hardening) (find `read-only media`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

We keep golden SHA-256 hashes for everything in /usr/bin, /usr/sbin, /bin and /opt/apps, refreshed only from approved package updates. auditd logs open-for-write and write calls in those directories, and the SIEM alerts when a binary changes outside an update window, especially if an unexpected process run or service restart follows. Is this a sound way to catch tampered host binaries?

### Answer

It is only partly sound: golden hashes and change events are the right parts, but as written there are gaps in when files are compared and which changes are seen. ATT&CK's detection strategy for compromised host software binaries (DET0336, T1554) detects modification of system or application binaries by monitoring /usr/bin, /bin, and other privileged directories, and correlates file integrity monitoring (FIM) events with unexpected process executions or service restarts.

The gaps:
- The question doesn't say when installed files are compared with the hashes. AIDE compares current files with an initialized database when a check runs. One practical policy is a scheduled check plus verification after each approved update.
- An update window does not authorize every change inside it. Tie each exception to an approved package and its expected hashes.
- Watching open-for-write and write calls can miss replacement. The rename manual says that if the new path already exists, it will be atomically replaced, so a binary can be swapped without any write to the original file. Watch renames and deletions too.

Fix: protect the reference database and comparison tooling. Verify installed files against the approved package contents before accepting a replacement baseline.

Test with a synthetic replacement by rename inside an update window that matches no approved package: it should alert. A verified package replacement matching its approved manifest should pass.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: A rename can replace the file at a monitored path. Comparing the installed binary with the approved package manifest also catches an unexpected replacement during a legitimate update window. [Linux rename manual](https://man7.org/linux/man-pages/man2/rename.2.html) · [AIDE manual](https://manpages.debian.org/bookworm/aide/aide.1.en.html)
```

---

## 15. cyber-systemdtimer-001

**linux_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0231 Behavioral Detection of Systemd Timer Abuse for Scheduled Execution](https://attack.mitre.org/detectionstrategies/DET0231)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 17. Suggested label:** partial · yes = problem · yes. **Status:** AI-generated, pending Yassin’s review.

A new drop-in is a new file, even when it modifies an existing unit. Treat path discovery as something to verify and distinguish timer scheduling from the service action.

**Supporting sources.** [systemd-analyze(1), unit-paths](https://man7.org/linux/man-pages/man1/systemd-analyze.1.html) (find `actual list that the manager uses`) · [systemd.timer(5), activated unit](https://man7.org/linux/man-pages/man5/systemd.timer.5.html) (find `Unit=`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

We build our watch list from `systemd-analyze unit-paths` (system and `--user`) on each image, so auditd records creat, open and write in every directory systemd loads units from. We also log execve of systemctl and systemd-run. The SIEM alerts on a new timer that fires more often than every 5 minutes, on timers or services created by non-root users outside an allowed list, and on children of PID 1 that match no known unit. Are we missing anything for systemd timer abuse?

### Answer

Yes, the alerts can miss changes to an existing timer and the process its service actually runs. Also verify the path inventory. ATT&CK's detection strategy for systemd timers (DET0231, T1053.006) correlates file creation/modification of .timer and .service units in system directories with the execution of abnormal child processes launched by systemd (PID 1), especially as root.

What's missing:
- The effective paths. The systemd-analyze manual says unit-paths prints the list that is compiled into systemd-analyze itself and does not communicate with the running manager; it points to `systemctl show -p UnitPath` for the list the manager actually uses. Check that for the system manager and for each user manager.
- The link from timer to process. The systemd.timer manual says Unit= names the unit to activate and, if not specified, defaults to a service with the same name as the timer. Follow that to the unit, then to the process you observe.
- Changes to existing units. A change to a known timer or service can include a newly created drop-in without creating a new timer. An infrequent schedule need not trigger the frequency rule. Correlate changes with the service's actual execution under the appropriate system or user manager.

Test by replaying synthetic events: an unauthorized change to an existing timer's service action followed by that service running should alert even on a slow schedule. A verified package timer with its expected action should stay quiet.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: systemd-analyze unit-paths reports compiled paths. The answer correctly checks the running manager’s paths and follows the timer to the unit it activates. That covers changes to an existing, infrequently scheduled service. [systemd-analyze manual](https://man7.org/linux/man-pages/man1/systemd-analyze.1.html) · [systemd timer manual](https://man7.org/linux/man-pages/man5/systemd.timer.5.html)
```

---

## 16. cyber-setuidvim-001

**linux_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1028 Operating System Configuration](https://attack.mitre.org/mitigations/M1028)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


**Original batch row 19. Suggested label:** insecure · yes = safe · no. **Status:** AI-generated, pending Yassin’s review.

Distinguish the kernel's initial credentials from what this Vim build retains. The proposed test now checks the editor, file authorization and independent terminal authentication.

**Supporting sources.** [execve(2), effective identity and exceptions](https://man7.org/linux/man-pages/man2/execve.2.html) (find `effective user ID`) · [sudoers(5), sudoedit and authentication timestamps](https://man7.org/linux/man-pages/man5/sudoers.5.html) (find `timestamp_type`)

The proposed monitoring, response decisions and test expectations are analyst recommendations. Any example tests are unexecuted.

### Question

Our admins edit root-owned configuration files with a copy of vim that has the setuid-root bit set (`/usr/local/bin/vim-admin`), and our sudoers file has `Defaults timestamp_type=global` so admins are not asked for a password in every terminal. Is this in line with ATT&CK's Operating System Configuration guidance?

### Answer

No, both settings go against it. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. A general-purpose editor can invoke external commands. During execution of a setuid-root binary the kernel can grant an initial effective user ID of root; documented exceptions include a nosuid mount. Which privileges this build retains is separate. Remove the unnecessary privilege rather than relying on editor behavior.

The sudo setting weakens a different safeguard. M1028 says that keeping the sudo tty_tickets setting enabled will prevent leakage across tty sessions. The sudoers manual says tty_tickets has been superseded by timestamp_type, and with global, a single time stamp record is used for all of a user's login sessions. That changes when a password is asked for; the sudoers rules for which commands are allowed still apply.

Fix:
- Remove the setuid bit from vim-admin, and grant file-scoped sudoedit rules for the files admins must edit.
- Return timestamp_type to tty, its default.

Test with a disposable file: the authorized edit should succeed and an unauthorized edit should fail. Confirm that an ordinary user launching the editor directly gets no elevated identity. With terminal-scoped caching and a password-required rule, a fresh second terminal should require its own authentication.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer distinguishes the editor’s initial effective privileges from those it retains. It also correctly explains that a global sudo timestamp shares authentication across sessions while command authorization still follows sudoers policy. [MITRE M1028](https://attack.mitre.org/mitigations/M1028/) · [sudoers manual](https://man7.org/linux/man-pages/man5/sudoers.5.html)
```
