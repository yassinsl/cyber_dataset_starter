# Batch 4 Linux examples — AI review for Yassin

**Recommendation: 4 ready for human approval, 16 to revise.** All 20 examples are pending Yassin’s decision. Scores below are Codex’s estimates of the current drafts, in the order accuracy / evidence / clarity, each out of five. “Approve” recommends approval of the answer as written. The label describes the security scenario. For example, an accurate answer about an insecure setup can earn an approval recommendation.

I compared the 20 drafts with their pinned ATT&CK v20.1 records, commit `f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7`. All **120 of 120** quoted passages occurred literally. The candidate checker found **0 failures and 2 flags**. Row 16’s source contains a Windows event mapping unrelated to its Linux answer. Row 18 shares M1042 with an earlier example and needs the same source group when assigning data splits. The source links below distinguish the ATT&CK mapping from supplementary technical evidence. The lab and replay tests are proposals only. Input fingerprint: `d4137c4795c04f345e4a66bef17ea642cc4dc4820d12b5706d87b8d94f84b1b4`.

## Instructions to give Claude

> Prepare a separate revision for the 16 rows marked Fix below. Keep the original questions wherever the issue is in the answer. Show each revised verdict, question form and expected answer. If a question needs clarification, show the exact change and how it affects the verdict. Keep the pinned MITRE source and add the relevant manual section next to each changed claim. Distinguish documented behavior, analyst judgment and proposed tests. Use synthetic events or harmless fixtures for detection tests. Run the candidate and literal-quote checks on the revisions and report the actual counts. Return the revisions for Yassin’s decision. Treat the four Approve recommendations and all scores in this file as AI feedback only. Preserve the original candidates, review sheet and human review records.

## Row decisions

### 1. cyber-cronpersist-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** partial · yes = problem · yes.

The question covers cron persistence broadly. The policy covers crontab entries, but a distribution can also run scripts from periodic job directories. Recording what ran does not by itself alert on a changed target of an existing approved job. The proposed positive test also assumes a test account can schedule jobs under a root-only policy.

Keep the question. Say “Yes, the rule covers changes to crontabs, but you also need visibility into the scripts your existing jobs run.” Inventory the applicable directories per distribution. Replay two cases: an approved job with an unexpected target change, and an unchanged approved deployment.

[MITRE DET0290](https://attack.mitre.org/detectionstrategies/DET0290/) · [Debian cron(8), DESCRIPTION and DEBIAN SPECIFIC](https://manpages.debian.org/bookworm/cron/cron.8.en.html)

### 2. cyber-systemdsvc-001 — Fix

**Scores** 4/4/4. **Suggested scenario label** insecure · yes = safe · no.

The verdict is right. Enabling a unit configures activation links. Starting it is a separate operation. A monitored path or a symlink can also be legitimate. “Execution from unmounted volumes” is misleading as a literal Linux condition.

Keep alerts on unexpected unit or drop-in changes independently. Use observed execution and its relationship to the unit to increase confidence. Describe the configured executable path as a lead. Replace the hand-built service exercise with paired synthetic unit, file and process records for a known package and an unexpected change.

[MITRE DET0253](https://attack.mitre.org/detectionstrategies/DET0253/) · [systemctl(1), enable and start](https://man7.org/linux/man-pages/man1/systemctl.1.html) · [systemd.unit(5), unit files and drop-ins](https://man7.org/linux/man-pages/man5/systemd.unit.5.html)

### 3. cyber-sshkeys-001 — Approve

**Scores** 5/5/4. **Suggested scenario label** secure · yes = problem · no.

For the stated default file-based key configuration, the design covers both default filenames, records the writer and narrows the rotation exception. The answer also tells the reader to recheck effective settings when the configuration changes.

Keep this file-based scope. The skeleton directory supplies defaults for new homes. The active user key files are the ones listed by the effective sshd configuration.

[MITRE DET0126](https://attack.mitre.org/detectionstrategies/DET0126/) · [OpenSSH sshd_config(5), AuthorizedKeysFile and AuthorizedKeysCommand](https://man.openbsd.org/sshd_config#AuthorizedKeysFile) · [OpenSSH sshd(8), effective configuration](https://man.openbsd.org/sshd#T)

### 4. cyber-ldpreload-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** partial · yes = safe · no.

The answer correctly identifies a missing detection signal. Standard Linux Audit EXECVE records describe arguments. An exec record alone does not establish which environment values were present. The loader-file statement also overstates the scope as every program.

Say which sensor actually records the relevant loader variable at process start. A permitted snapshot of a live process’s initial environment is conditional and can miss short-lived processes. Collect only the fields needed. Limit the system-wide preload statement to programs using the applicable dynamic loader. Validate with synthetic events containing the field.

[MITRE DET0435](https://attack.mitre.org/detectionstrategies/DET0435/) · [Linux kernel audit source, audit_log_execve_info](https://raw.githubusercontent.com/torvalds/linux/master/kernel/auditsc.c) · [proc_pid_environ(5), DESCRIPTION](https://man7.org/linux/man-pages/man5/proc_pid_environ.5.html) · [ld.so(8), FILES](https://man7.org/linux/man-pages/man8/ld.so.8.html)

### 5. cyber-setuid-001 — Fix

**Scores** 2/4/4. **Suggested scenario label** partial · yes = safe · no.

The rule checks a change in effective user ID. A setgid-only executable can change the effective group ID while the user ID stays the same. The secure verdict and the proposed setuid-only test miss half the question.

Say “It covers the stated setuid pattern, but it misses a group-only transition.” Verify which permission-change calls the deployed kernel and sensor actually cover. Correlate the same file and use resulting user or group credentials. Replay a user-only change, a group-only change and a benign permission change.

[MITRE DET0110](https://attack.mitre.org/detectionstrategies/DET0110/) · [execve(2), effective user and group ID rules](https://man7.org/linux/man-pages/man2/execve.2.html) · [chmod(2), S_ISUID and S_ISGID](https://man7.org/linux/man-pages/man2/chmod.2.html)

### 6. cyber-sudocache-001 — Fix

**Scores** 4/4/4. **Suggested scenario label** not enough info · yes = problem · —.

One observed prompt is compatible with ordinary sudo caching. The deploy scenario does not specify a terminal. Under the tty timestamp policy, a session without a terminal can use a parent-process-based record. A matching command list alone cannot establish the actor’s intent.

Check the effective sudoers policy, terminal or parent process, deployment job and its timing. Treat the documented default timeout and timestamp directory as installation-dependent. Say “consistent with an authorized deployment” when corroborated and leave attribution open if records are missing.

[MITRE DET0052](https://attack.mitre.org/detectionstrategies/DET0052/) · [sudoers(5), timestamp_type, timestamp_timeout, timestampdir and credential caching](https://man7.org/linux/man-pages/man5/sudoers.5.html)

### 7. cyber-kmod-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** insecure · yes = problem · yes.

A logging gap is real. The scenario only says three sources are disabled. It cannot establish that there is no record anywhere. A tool invocation is a request, and the kernel can refuse the module load.

Check effective module-loading privilege and restrictions, collect kernel-side load/unload outcomes, and correlate them with tool execution and file changes. Keep failed attempts distinguishable from completed loads. Test with recorded allowed and denied events.

[MITRE DET0450](https://attack.mitre.org/detectionstrategies/DET0450/) · [init_module(2), return value and EPERM](https://man7.org/linux/man-pages/man2/init_module.2.html) · [Linux kernel module signing, enforcement](https://docs.kernel.org/admin-guide/module-signing.html)

### 8. cyber-bashrc-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** partial · yes = problem · yes.

The rule starts its five-minute window at shell startup. Bash can read the logout file when a login shell exits hours later. The test also assumes a login shell will select the user’s profile even if an earlier readable login file exists.

Call out the logout timing gap. Correlate logout-file activity with session exit and check that the session and account match. For the login fixture, identify which profile that shell actually selected. Include a long-session logout fixture.

[MITRE DET0020](https://attack.mitre.org/detectionstrategies/DET0020/) · [Bash manual, INVOCATION and startup files](https://man7.org/linux/man-pages/man1/bash.1.html#INVOCATION)

### 9. cyber-shadowread-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** insecure · yes = problem · yes.

The alert deserves urgent investigation. An open-for-read request, a successful open, bytes read, and data leaving the host are different pieces of evidence. Nearby web errors alone cannot attribute the event to a web exploit.

Keep “yes, investigate.” Check syscall result, identity, permissions and the process tree. If access succeeded, treat disclosure as possible and act under the incident plan while checking scope. Use a synthetic audit event or a dummy protected file for validation.

[MITRE DET0446](https://attack.mitre.org/detectionstrategies/DET0446/) · [open(2), return value](https://man7.org/linux/man-pages/man2/open.2.html) · [read(2), return value](https://man7.org/linux/man-pages/man2/read.2.html) · [shadow(5), DESCRIPTION](https://man7.org/linux/man-pages/man5/shadow.5.html)

### 10. cyber-pam-001 — Approve

**Scores** 5/4/4. **Suggested scenario label** insecure · yes = safe · no.

A weekly check of the configuration directory leaves module binaries outside its scope. The answer covers both, resolves distribution-specific paths and uses authentication events to help investigate a change.

Keep the distinction between detecting a file change and deciding whether it was authorized. The proposed file-event test exercises the former. Use the distribution’s configured module and configuration paths.

[MITRE DET0454](https://attack.mitre.org/detectionstrategies/DET0454/) · [Linux-PAM pam.conf(5), module-path and configuration directories](https://man7.org/linux/man-pages/man5/pam.d.5.html)

### 11. cyber-sshguess-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** secure · yes = safe · yes if the stated per-listener rule receives the required fields.

In the usual OpenSSH authentication message, the port following the remote address is the client’s source port. Parsing failure messages alone also cannot show a later success. Silence in failure messages can be normal. A success from a shared address is a lead.

Clarify that server port 2222 comes from listener metadata or trusted configuration and that accepted logins are also ingested. Correlate host, user, remote address and time; use a collector heartbeat for log health. Distinguish a rolling failure count from consecutive failures, with an intervening-success fixture. Use synthetic successful and failed event sequences. For the original scenario the single-source design is sound if the SIEM truly has both event types and listener context. If the implementation has only raw failure lines, propose partial · yes = safe · no.

[MITRE DET0551](https://attack.mitre.org/detectionstrategies/DET0551/) · [OpenSSH auth.c, auth_log and ssh_remote_port](https://github.com/openssh/openssh-portable/blob/master/auth.c) · [OpenSSH sshd_config(5), Port](https://man.openbsd.org/sshd_config#Port)

### 12. cyber-histclear-001 — Fix

**Scores** 4/4/4. **Suggested scenario label** not enough info · yes = problem · —.

The opening and builtin correction are sound. The last sentence treats an unset history setting or truncation as stronger evidence of deliberate clearing than the scenario supports. Ordinary settings, session state and normal history writes can explain an empty or changed file.

Keep the insufficient verdict through the conclusion. Compare settings with the known configuration and correlate any actual change with the correct session and actor. Record the source caveat: a Bash builtin need not generate its own process-execution event. Treat missing history as a reason to investigate.

[MITRE DET0165](https://attack.mitre.org/detectionstrategies/DET0165/) · [Bash manual, HISTORY, shell builtins and HISTFILE](https://man7.org/linux/man-pages/man1/bash.1.html#HISTORY)

### 13. cyber-phpfpm-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** insecure · yes = problem · yes.

Including PHP-FPM workers is the right fix. A utility may be a descendant through an intermediate process. The test uses an action outside the rule’s named child set, so its expected alert is unsupported. Request-body signals also require visibility at a component that can inspect them.

Match observed worker ancestry and configured web roots. Make a direct parent and a descendant positive fixture, using a child that is in the rule. Add a normal request as the negative case. Replay telemetry instead of installing a command-executing web page. Attribute PHP-FPM coverage to its supporting source.

[MITRE DET0394](https://attack.mitre.org/detectionstrategies/DET0394/) · [PHP manual, FPM worker pools](https://www.php.net/manual/en/install.fpm.php) · [MITRE DET0080, Linux analytic and WebProcList](https://attack.mitre.org/detectionstrategies/DET0080/)

### 14. cyber-cryptominer-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** not enough info · yes = problem · —.

The opening correctly leaves the verdict open. The final “or” would isolate a build server for one unusual path or a missing CI record. Neither establishes unauthorized mining.

Correlate the workload owner, job, executable identity, resource use and network activity. Give three outcomes: expected build, suspicious but unconfirmed, and corroborated unauthorized activity. Tie containment to confidence and business impact under the response plan.

[MITRE DET0267](https://attack.mitre.org/detectionstrategies/DET0267/) · [NIST SP 800-61 Rev. 3, incident response risk management](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 15. cyber-containerescape-001 — Fix

**Scores** 2/4/4. **Suggested scenario label** partial · yes = problem · yes.

MITRE describes syscall and host-side observations. The proposed rule requires both in one time window. The question establishes host process events but no host file-change feed or causal link to the same workload. A pre-authorized shared namespace in a privileged fixture cannot demonstrate an actual escape.

Describe the rule as one useful correlation. Specify which sensor records host file activity, link it to the workload, and keep high-confidence host-side evidence visible when the other event is missing. Use synthetic telemetry for a linked case, unrelated host activity and an explicitly authorized shared namespace.

[MITRE DET0219](https://attack.mitre.org/detectionstrategies/DET0219/) · [Linux namespaces(7), namespace types and membership](https://man7.org/linux/man-pages/man7/namespaces.7.html)

### 16. cyber-binaryfim-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** partial · yes = safe · no for coverage across changes as written.

Golden hashes are useful, but the question never says when installed files are actually compared. An update window alone cannot authorize every change inside it. Watching open/write also gives no guarantee of a file-replacement event by rename.

Specify independent scheduled or change-triggered comparison, including after updates, against a protected approved manifest. Cover replacement and deletion. Associate exceptions with an approved package and expected hashes. Test an unexpected replacement inside an update window. The source’s Windows Event 2 flag is unrelated to this Linux judgment.

[MITRE DET0336](https://attack.mitre.org/detectionstrategies/DET0336/) · [rename(2), replacement of an existing path](https://man7.org/linux/man-pages/man2/rename.2.html) · [Red Hat, checking integrity with AIDE, database protection and verification](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/8/html/security_hardening/checking-integrity-with-aide_security-hardening)

### 17. cyber-systemdtimer-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** partial · yes = problem · yes.

A compiled directory list may differ from the running manager’s search paths. The described alarms also do not explicitly link an altered timer or service to the unit and process it activates. User managers and services in already-known units need coverage.

Verify effective unit paths for the applicable system and user managers. Follow the timer’s configured Unit= or its same-name default, then correlate that unit to the observed process. Include changes to existing units and drop-ins. Replay a changed, slow timer under an existing service and a normal package timer.

[MITRE DET0231](https://attack.mitre.org/detectionstrategies/DET0231/) · [systemd-analyze(1), unit-paths and UnitPath](https://man7.org/linux/man-pages/man1/systemd-analyze.1.html) · [systemd.timer(5), Unit=](https://man7.org/linux/man-pages/man5/systemd.timer.5.html) · [systemd.unit(5), search paths](https://man7.org/linux/man-pages/man5/systemd.unit.5.html)

### 18. cyber-sshdhardening-001 — Approve

**Scores** 5/5/5. **Suggested scenario label** secure · yes = problem · no.

The question asks whether the settings align with this mitigation. Disabling unused SSH access, disallowing direct root login and limiting the allowed group fit that scope. The answer preserves OpenSSH’s caveat about agent forwarding for users with shell access.

Keep the shared M1042 source group with cyber-addins-001 when splits are built. If conditional Match blocks are later added to the scenario, verify the effective settings for a representative connection.

[MITRE M1042](https://attack.mitre.org/mitigations/M1042/) · [OpenSSH sshd_config(5), PermitRootLogin, AllowGroups and AllowAgentForwarding](https://man.openbsd.org/sshd_config) · [OpenSSH sshd(8), -T and -C](https://man.openbsd.org/sshd)

### 19. cyber-setuidvim-001 — Fix

**Scores** 3/4/4. **Suggested scenario label** insecure · yes = safe · no.

The two policy recommendations are sound. The absolute claim that any caller can save any file as root skips the executable’s actual credentials, filesystem restrictions and application behavior. A shared sudo timestamp changes authentication caching; command authorization still applies.

Remove the elevated bit from the general-purpose editor. Recommend file-scoped sudoedit rules and terminal-scoped timestamps as appropriate. Use a harmless disposable configuration file for both allowed and denied cases. Verify privileges and policy without trying to edit live authentication files.

[MITRE M1028](https://attack.mitre.org/mitigations/M1028/) · [sudoers(5), sudoedit, timestamp_type and command authorization](https://man7.org/linux/man-pages/man5/sudoers.5.html) · [execve(2), effects on credentials and exceptions](https://man7.org/linux/man-pages/man2/execve.2.html)

### 20. cyber-fileperms-001 — Approve

**Scores** 5/5/4. **Suggested scenario label** secure · yes = safe · yes.

The stated ownership and modes support the narrow alignment claim. For a regular secret file, mode 0640 grants its owner read/write and its designated group read access. Other users receive no permissions from these mode bits.

Use an account outside the service group for the proposed denied-read check. An authorized group member is a useful positive control. A dummy configuration file with the same ownership and permissions suffices.

[MITRE M1022](https://attack.mitre.org/mitigations/M1022/) · [chmod(1), numeric modes](https://man7.org/linux/man-pages/man1/chmod.1.html)

