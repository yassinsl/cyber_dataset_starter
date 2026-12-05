# Review sheet: batch5_attack_mitigations_fixes.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 5, fix round 1, 2026-11-29)

- These are **AI-generated revisions (Claude), pending your review**, of the 15 rows you marked **Fix** in your review table. Your decision and note for each row are copied below from `batch5_attack_mitigations_review.md`, where they are recorded in your words.
- The 5 rows you approved (cyber-vulnscan-001, cyber-patchgap-001, cyber-netsegment-001, cyber-devicepass-001, cyber-secdefaults-001) are not in this sheet and are unchanged. They are **not saved yet**: approval needs your ACCURACY / EVIDENCE / CLARITY scores, which the table did not include.
- The original drafts (`batch5_attack_mitigations.jsonl`) and their sheet are preserved. Ids are unchanged, because the originals were never approved.
- **ATT&CK quotes:** 70 of 70 word for word in the pinned v20.1 records, and 70 of 70 on the live MITRE pages (copies from 2026-11-29).
- **Supplemental sources** (the pages your notes cite, plus three RFCs for the SNMP row): 34 of 34 Ctrl+F texts found on copies downloaded on 2026-11-29, from 16 pages. They are **not** part of the one-document quote check. Your CISA link (row 15) is not quoted; no claim depends on it.
- **Tests in the answers are suggestions.** Claude did not run any of them.
- **One label changes:** `cyber-virtualpatch-001` now asks a narrower "yes = safe" question about a verified temporary control, so it answers "Yes" (verdict still secure).

### Balance projection (hypothetical, not a result)

Only if you approve the 5 rows (with scores) **and** these 15 revisions, and later accept their suggested labels, the check over 90 examples would give:

- Failures: 0. Warnings: 0.
- Verdicts: insecure 39, partial 15, secure 23, insufficient 10, explanation 3.
- All 76 yes/no questions: 39 are "yes = safe" and 37 are "yes = problem". Of those 76, 10 have the answer "can't tell". That leaves 66 with a definite answer: 37 are "yes = safe" and 29 are "yes = problem". Of the 66 definite answers, 35 are "no" and 31 are "yes" (53% "no").
- Answers that open with "No", by verdict: {'insecure': 12, 'secure': 7, 'partial': 1}; with "Yes": {'insecure': 12, 'partial': 7, 'secure': 12}.

A correct label must not be changed to improve these numbers.

## 1. cyber-virtualpatch-001

**vulnerability_analysis / advanced / patch_validation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1050 Exploit Protection](https://attack.mitre.org/mitigations/M1050)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **AI feedback (Codex, pasted by Yassin on 2026-12-02; not a human review):** recommends approve, with Codex's scores 5/5/5 (accuracy/evidence/clarity). Codex's reason: The question limits the verdict to a temporary WAF control. It establishes route coverage, successful blocking of the published pattern and a retest before retiring the rule. [OWASP Virtual Patching](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html) **Your decision and your own scores are still needed in the box below.**
- Your decision on the original: **fix**. Your note: “Is anything missing?” is too broad for a confident “no.” Verify that all routes to the affected function pass through the WAF, that the rule is effective, and that the vendor fix is deployed and verified before retiring it. A secure label fits a narrower question about a verified temporary control. [OWASP Virtual Patching](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html)
- What changed: Question narrowed to a verified temporary control (all routes through the WAF, alert-only trial, retest, removal only after the fix is deployed and retested); question type changes from "yes = problem" to "yes = safe", so the answer now opens with "Yes". DEP/ASLR dropped from the scenario. OWASP limits added; test now checks the bypass route.
- Label (Claude suggestion): secure · yes = safe · yes (was secure · yes = problem · no).
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1050 Exploit Protection](https://attack.mitre.org/mitigations/M1050/), pinned v20.1 record 50bdb387698b…; quotes on the live page: 3 of 3.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | A virtual patch only covers inspected traffic and recognized variants | [OWASP Virtual Patching Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html), Definition: Virtual Patching | "A virtual patch reduces exposure only for traffic the enforcement layer inspects and attack variants its rules recognize." | yes |
| documented | It does not remove the vulnerability | [OWASP Virtual Patching Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html), Definition: Virtual Patching | "It does not remove the underlying vulnerability." | yes |
| documented | Start in log-only mode to check for false positives (the scenario's alert-only day) | [OWASP Virtual Patching Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html), Testing Steps | "configuration to ensure that you do not block any normal user traffic (false positives)." | yes |
| documented | Request a retest (the scenario's assessment-team retest) | [OWASP Virtual Patching Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html), Testing Steps | "If the vulnerability was identified by a specific tool or assessment team - request a retest." | yes |
| analyst judgment | "Accepting connections only from the WAF covers the first part; the retest covers the second, for the published attack." | — | — | — |
| proposed test (not run) | Direct connection that skips the WAF is refused; harmless matching request blocked; normal use works. | — | — | — |

- Concern: "secure" is scoped to the temporary control as verified: the application stays vulnerable until the vendor fix is installed, and the answer says so.
- Test in the answer: a suggestion; Claude did not run it.


### Question

A vulnerability in our internet-facing web application has no vendor patch yet. As a temporary control we added a web application firewall rule that blocks requests matching the published attack pattern. The app servers accept connections only from the WAF, so every route to the affected function passes through it. We ran the rule in alert-only mode for a day with no false positives, then switched it to blocking, and our assessment team retested and confirmed the published attack is blocked. The ticket says to remove the rule only after the vendor fix is deployed and a retest confirms it. Is this a properly verified temporary control until the fix is installed?

### Answer

Yes, as a temporary control this is set up and verified properly: you closed the routes around it and tested it. ATT&CK's Exploit Protection mitigation (M1050) says web application firewalls may be used to limit exposure of applications to prevent exploit traffic from reaching the application, and describes virtual patches that mitigate vulnerabilities until official patches are applied. OWASP's Virtual Patching Cheat Sheet states the limit: a virtual patch reduces exposure only for traffic the enforcement layer inspects and attack variants its rules recognize, and it does not remove the underlying vulnerability. Accepting connections only from the WAF covers the first part; the retest covers the second, for the published attack.

Keep it working:
- Watch this rule's alerts and the application's logs for unusual requests to the affected function, in case a variant gets through.
- Recheck the route restriction after any network change, such as a new load balancer or a direct test address.
- Remove the rule only after the vendor fix is deployed and a retest confirms it, as your ticket says.

Test: on a lab copy, confirm a direct connection to the app server that skips the WAF is refused, a harmless request matching the published pattern is blocked, and normal use of the page still works.

### Claims to check against the source

1. **Claim:** M1050 is Exploit Protection
   **Source says:** "Exploit Protection"

2. **Claim:** A WAF can keep exploit traffic from reaching the application
   **Source says:** "Web Application Firewalls may be used to limit exposure of applications to prevent exploit traffic from reaching the application."

3. **Claim:** Virtual patches until official patches are applied
   **Source says:** "Use tools to implement virtual patches that mitigate vulnerabilities in applications or operating systems until official patches are applied."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The verdict is limited to the temporary WAF control. The scenario verifies route coverage, blocking of the published pattern and retesting before rule removal.
```

---

## 2. cyber-ipssig-001

**network_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1031 Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **AI feedback (Codex, pasted by Yassin on 2026-12-02; not a human review):** recommends approve, with Codex's scores 5/5/5 (accuracy/evidence/clarity). Codex's reason: The answer explains which traffic a signature can block and why additional signatures still leave a coverage gap. [MITRE Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031/) **Your decision and your own scores are still needed in the box below.**
- Your decision on the original: **fix**. Your note: Change “will miss new or changed malware” to “can miss traffic outside its signatures.” A new variant can still match an existing signature. Present custom signatures as another signature-based measure. [MITRE M1031](https://attack.mitre.org/mitigations/M1031/)
- What changed: Opening claim narrowed to traffic outside the signatures; a new variant can still match. Custom signatures moved out of the "layers that do not depend on a signature match" list.
- Label (Claude suggestion): partial · yes = safe · no.
- Question: unchanged.
- Primary source: [MITRE ATT&CK M1031 Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031/), pinned v20.1 record 13846b8e4aab…; quotes on the live page: 5 of 5.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| analyst judgment | "Can miss traffic outside its signatures" replaces "will miss new or changed malware" (Yassin's wording). | — | — | — |
| analyst judgment | "A new variant may still match an existing signature, but nothing guarantees it will." | — | — | — |
| analyst judgment | Custom signatures are presented as another signature-based measure, not as a separate layer. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

Our boundary IPS gets vendor signature updates every day and blocks any traffic that matches. Is that enough to stop malware on our network from reaching its command-and-control servers?

### Answer

No, it blocks command-and-control traffic that matches its signatures, but on its own it can miss traffic outside its signatures. ATT&CK's Network Intrusion Prevention mitigation (M1031) says to use intrusion detection signatures to block traffic at network boundaries, and that systems using signatures for specific adversary malware can mitigate activity at the network level. It also states the limit: signatures are often for unique indicators within protocols and will likely be different across various malware families and versions, and adversaries will likely change tool C2 signatures over time or construct protocols in such a way as to avoid detection by common defensive tools. A new variant may still match an existing signature, but nothing guarantees it will.

Add layers that do not depend on a signature match:
- Limit outbound traffic, so each system can reach only the destinations it needs.
- Send DNS through your own resolvers and look for lookups of new or unusual domains.
- Keep endpoint monitoring for unusual processes that open network connections.

Writing your own signatures from confirmed incidents adds coverage, but it is still signature matching, with the same limit.

Test: in a lab, send harmless traffic that matches a known signature and confirm the IPS blocks it; then connect over an allowed port to an unlisted lab server that matches no signature, and check whether any other control alerts.

### Claims to check against the source

1. **Claim:** M1031 is Network Intrusion Prevention
   **Source says:** "Network Intrusion Prevention"

2. **Claim:** Use signatures to block traffic at network boundaries
   **Source says:** "Use intrusion detection signatures to block traffic at network boundaries."

3. **Claim:** Signature-based systems mitigate activity for specific malware
   **Source says:** "Network intrusion detection and prevention systems that use network signatures to identify traffic for specific adversary malware can be used to mitigate activity at the network level."

4. **Claim:** Signatures differ across malware families and versions
   **Source says:** "Signatures are often for unique indicators within protocols and may be based on the specific protocol used by a particular adversary or tool, and will likely be different across various malware families and versions."

5. **Claim:** Adversaries change C2 signatures over time
   **Source says:** "Adversaries will likely change tool C2 signatures over time or construct protocols in such a way as to avoid detection by common defensive tools."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer explains what signature updates can block and why unmatched command-and-control traffic can still pass.
```

---

## 3. cyber-dockerapi-001

**network_security / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1035 Limit Access to Resource Over Network](https://attack.mitre.org/mitigations/M1035)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: The daemon cannot listen only on a Unix socket and also accept direct TLS connections on port 2376. Choose one design. If CI uses mutual TLS, state which hosts expose the additional listener and that the client verifies the server certificate. [Docker daemon access](https://docs.docker.com/engine/security/protect-access/)
- What changed: Scenario fixed: ordinary hosts listen only on the Unix socket; the two named build hosts also listen on 2376 with mutual TLS, and the CI client verifies the server certificate. Docker's tlsverify behavior added for both sides; the test now also checks server-certificate verification.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1035 Limit Access to Resource Over Network](https://attack.mitre.org/mitigations/M1035/), pinned v20.1 record 66558e32ec1a…; quotes on the live page: 5 of 5.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | By default Docker uses a non-networked Unix socket | [Protect the Docker daemon socket (Docker docs)](https://docs.docker.com/engine/security/protect-access/), Protect the Docker daemon socket (introduction) | "By default, Docker runs through a non-networked UNIX socket." | yes |
| documented | With tlsverify the daemon accepts only clients with a certificate signed by the CA | [Protect the Docker daemon socket (Docker docs)](https://docs.docker.com/engine/security/protect-access/), Use TLS (HTTPS) to protect the Docker daemon socket | "In the daemon mode, it only allows connections from clients authenticated by a certificate signed by that CA." | yes |
| documented | With tlsverify the client connects only to servers with a certificate signed by the CA | [Protect the Docker daemon socket (Docker docs)](https://docs.docker.com/engine/security/protect-access/), Use TLS (HTTPS) to protect the Docker daemon socket | "In the client mode, it only connects to servers with a certificate signed by that CA." | yes |
| analyst judgment | "Anyone who can use the socket or the API has full control of the host" (not stated on this page). | — | — | — |
| proposed test (not run) | Both ports refuse a non-CI lab machine; ordinary host has no TCP listener; CI fails without its client certificate and against a wrong-CA server certificate, and succeeds when both are correct. | — | — | — |

- Concern: "secure" is scoped to API access as described; it does not judge what the CI jobs themselves run.
- Test in the answer: a suggestion; Claude did not run it.


### Question

On most of our Docker hosts, the daemon listens only on its local Unix socket, and admins reach it over SSH. Our two build hosts, which the CI server drives, also listen on TCP port 2376 with TLS: the daemon accepts only clients with a certificate signed by our CA, and the CI client verifies the daemon's server certificate against the same CA. No host listens on port 2375, and a firewall allows 2376 on the build hosts only from the CI server. Is this a safe way to allow remote access to the Docker API?

### Answer

Yes, as you describe it, each host uses one clear design, and both follow ATT&CK's advice for container APIs. ATT&CK's mitigation Limit Access to Resource Over Network (M1035) says to limit communications with the container service to local Unix sockets or remote access via SSH, to disable unauthenticated access to the Docker API on port 2375, and instead to communicate with the Docker API over TLS on port 2376. Docker's guide describes your TLS setup: with tlsverify, in the daemon mode it only allows connections from clients authenticated by a certificate signed by that CA, and in the client mode it only connects to servers with a certificate signed by that CA. Your firewall rule limits 2376 to the one system with a business need.

Keep it safe:
- Treat anyone who can use the socket or the API as having full control of the host, and keep that group small.
- Protect the CI server's client key like an admin credential, and replace it when people or systems change.
- Recheck which addresses each daemon listens on after upgrades and configuration changes.

Test: from a lab machine that is not the CI server, confirm both ports refuse it on a build host and an ordinary host has no TCP listener. Then confirm the CI connection fails without its client certificate, fails against a server certificate from another CA, and succeeds when both are correct.

### Claims to check against the source

1. **Claim:** M1035 is Limit Access to Resource Over Network
   **Source says:** "Limit Access to Resource Over Network"

2. **Claim:** Local Unix sockets or SSH for the container service
   **Source says:** "Limit communications with the container service to local Unix sockets or remote access via SSH."

3. **Claim:** Disable unauthenticated access on port 2375
   **Source says:** "Require secure port access to communicate with the APIs over TLS by disabling unauthenticated access to the Docker API on port 2375."

4. **Claim:** Use TLS on port 2376
   **Source says:** "Instead, communicate with the Docker API over TLS on port 2376."

5. **Claim:** Only systems with a legitimate business requirement
   **Source says:** "Restrict access to network resources, such as file shares, remote systems, and services, to only those users, accounts, or systems with a legitimate business requirement."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 4. cyber-egress-001

**network_security / intermediate / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK M1037 Filter Network Traffic](https://attack.mitre.org/mitigations/M1037)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: Limit the destination claim to new outbound connections and explain the separate allowance for established and related traffic. Also correct two operational claims: logging a drop needs an alerting rule to notify the SOC, and IPv6 needs its own policy, including necessary ICMPv6 traffic. [iptables connection states](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html) · [IETF ICMPv6 filtering guidance](https://www.rfc-editor.org/rfc/rfc4890)
- What changed: Destination claim limited to new connections; the ESTABLISHED,RELATED allowance explained separately. Logging now needs a SIEM alert rule. IPv6 now needs its own ip6tables policy including necessary ICMPv6. ATT&CK's "post-exploit" sentence dropped from the answer and from the claims to stay under 250 words.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: unchanged.
- Primary source: [MITRE ATT&CK M1037 Filter Network Traffic](https://attack.mitre.org/mitigations/M1037/), pinned v20.1 record ada49194f7df…; quotes on the live page: 4 of 4.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | -P sets the policy of a built-in chain | [iptables(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables.8.html), COMMANDS: -P, --policy | "Set the policy for the built-in (non-user-defined) chain to the given target." | yes |
| documented | iptables is for IPv4; ip6tables for IPv6 | [iptables(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables.8.html), DESCRIPTION | "Iptables and ip6tables are used to set up, maintain, and inspect the tables of IPv4 and IPv6 packet filter rules in the Linux kernel." | yes |
| documented | NEW: a packet that starts a new connection | [iptables-extensions(8), conntrack --ctstate (man7.org)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), conntrack, --ctstate: NEW | "The packet has started a new connection or otherwise associated with a connection which has not seen packets in both directions." | yes |
| documented | ESTABLISHED: a packet of a connection that has seen packets both ways | [iptables-extensions(8), conntrack --ctstate (man7.org)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), conntrack, --ctstate: ESTABLISHED | "The packet is associated with a connection which has seen packets in both directions." | yes |
| documented | RELATED: associated with an existing connection, such as an ICMP error | [iptables-extensions(8), conntrack --ctstate (man7.org)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), conntrack, --ctstate: RELATED | "The packet is starting a new connection, but is associated with an existing connection, such as an FTP data transfer or an ICMP error." | yes |
| documented | ICMPv6 is essential to IPv6 | [RFC 4890, Recommendations for Filtering ICMPv6 Messages in Firewalls](https://www.rfc-editor.org/rfc/rfc4890), Abstract | "ICMPv6 is essential to the functioning of IPv6" | yes |
| analyst judgment | A log entry needs a SIEM alert rule before the SOC is notified. | — | — | — |
| proposed test (not run) | Site, updates and log shipping work; a new connection to an unlisted address fails and the SOC alert arrives. | — | — | — |

- Concern: "secure" is scoped to this host's packet filter with IPv6 off, as the question states. RFC 4890 mainly addresses firewalls that forward traffic; the answer cites only its statement that ICMPv6 is essential.
- Test in the answer: a suggestion; Claude did not run it.


### Question

This is the firewall policy on our public web server. IPv6 is turned off on this host. 192.0.2.53 is our DNS resolver, 192.0.2.20 our package mirror, 192.0.2.30 our log collector and 192.0.2.10 our bastion host. Does it limit traffic properly?

```
iptables -P INPUT DROP
iptables -P OUTPUT DROP
iptables -A INPUT -i lo -j ACCEPT
iptables -A OUTPUT -o lo -j ACCEPT
iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
iptables -A OUTPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
iptables -A INPUT -p tcp --dport 443 -j ACCEPT
iptables -A INPUT -p tcp --dport 22 -s 192.0.2.10 -j ACCEPT
iptables -A OUTPUT -p udp --dport 53 -d 192.0.2.53 -j ACCEPT
iptables -A OUTPUT -p tcp --dport 53 -d 192.0.2.53 -j ACCEPT
iptables -A OUTPUT -p tcp --dport 443 -d 192.0.2.20 -j ACCEPT
iptables -A OUTPUT -p tcp --dport 6514 -d 192.0.2.30 -j ACCEPT
```

### Answer

Yes, this limits traffic the way ATT&CK recommends for a public-facing server. Both default policies are DROP, so the only new connections the server can start go to your resolver, package mirror and log collector, and the only new connections it accepts are HTTPS and SSH from the bastion. The two ESTABLISHED,RELATED lines are a separate allowance: they pass packets that belong to connections already allowed, such as replies to visitors, or are related to them, such as an ICMP error. ATT&CK's mitigation Filter Network Traffic (M1037) says to restrict outbound network traffic from public-facing servers to prevent unauthorized connections from initiating communications with attacker-controlled infrastructure, and to limit SSH (port 22) and RDP (port 3389) traffic to specific IP ranges.

Keep it working:
- Save the rules so they load at boot, and check after a reboot that both policies are still DROP.
- Log dropped outbound packets and add a SIEM alert rule for them; a log entry alone notifies no one in the SOC.
- These rules cover IPv4 only. If you turn IPv6 on, give it its own ip6tables policy first and allow the ICMPv6 messages it needs, since RFC 4890 says ICMPv6 is essential to the functioning of IPv6.

Test: on a lab copy, confirm the site, package updates and log shipping still work; then try a new connection from the server to an unlisted outside address and confirm it fails and the SOC alert arrives.

### Claims to check against the source

1. **Claim:** M1037 is Filter Network Traffic
   **Source says:** "Filter Network Traffic"

2. **Claim:** Restrict outbound traffic from public-facing servers
   **Source says:** "Restrict outbound network traffic from public-facing servers to prevent unauthorized connections from initiating communications with attacker-controlled infrastructure."

3. **Claim:** Limit SSH and RDP to specific IP ranges
   **Source says:** "Limit SSH (port 22) and RDP (port 3389) traffic to specific IP ranges."

4. **Claim:** Restrict outbound web traffic to approved destinations
   **Source says:** "Restrict and monitor outbound web traffic (HTTP/HTTPS) from critical servers to only approved destinations."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 5. cyber-tlsinspect-001

**network_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: Add a test that the proxy rejects an invalid upstream certificate. The managed laptop trusting the proxy checks only one side of the connection. For unmanaged clients, specify the expected policy outcome, which could be refusal rather than a clickable warning. [MITRE M1020](https://attack.mitre.org/mitigations/M1020/)
- What changed: Added upstream certificate validation by the proxy and a test for it; the unmanaged-device outcome is now a stated policy (for example refusal). The SIEM point was removed to stay under 250 words.
- Label (Claude suggestion): insecure · yes = safe · no.
- Question: unchanged.
- Primary source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020/), pinned v20.1 record 6bda522d5094…; quotes on the live page: 4 of 4.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| analyst judgment | "After re-encryption the laptop sees only the proxy's certificate, so the proxy must do that check." | — | — | — |
| analyst judgment | Unmanaged devices: the expected outcome is a policy decision (for example, refusal rather than a clickable warning). | — | — | — |
| proposed test (not run) | Managed laptop: normal site, no warning; banking site not decrypted; lab site with an expired certificate refused by the proxy; unmanaged laptop gets the policy outcome. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

Our new proxy decrypts all outbound HTTPS, including banking and health sites, and re-encrypts it with a self-signed certificate that we have not installed on staff laptops yet, so for now staff are told to click through the browser's certificate warning. Is this a sound way to run TLS inspection?

### Answer

No, two parts of this weaken security instead of improving it. ATT&CK's SSL/TLS Inspection mitigation (M1020) says to use trusted internal or third-party certificates for traffic re-encryption after inspection. A certificate the laptops do not trust makes every site show a warning, and telling staff to click through teaches them to ignore the very warning that would reveal a real interception. ATT&CK also says to avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations.

Fix it before going further:
- Create an internal certificate authority for the proxy and deploy it to managed devices, so normal sites stop showing warnings.
- Make the proxy validate each site's certificate and refuse invalid ones. After re-encryption the laptop sees only the proxy's certificate, so the proxy must do that check.
- Decide the outcome for unmanaged devices, for example that the proxy refuses them instead of showing a warning they can click through.
- Exclude banking, health and other sensitive categories from decryption, and protect the proxy's private key.

Test: on a managed lab laptop, confirm a normal site loads through the proxy without a warning and a test banking site is not decrypted. Then open a lab site with an expired certificate and confirm the proxy refuses it, and confirm an unmanaged laptop gets the outcome your policy sets.

### Claims to check against the source

1. **Claim:** M1020 is SSL/TLS Inspection
   **Source says:** "SSL/TLS Inspection"

2. **Claim:** Traffic is re-encrypted after inspection
   **Source says:** "After inspection, the traffic is re-encrypted and forwarded to its destination."

3. **Claim:** Use trusted certificates for re-encryption
   **Source says:** "Use trusted internal or third-party certificates for traffic re-encryption after inspection."

4. **Claim:** Avoid decrypting financial or healthcare traffic
   **Source says:** "Avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 6. cyber-mfa-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1032 Multi-factor Authentication](https://attack.mitre.org/mitigations/M1032)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: Describe FIDO2’s guarantee narrowly: the authentication is bound to the legitimate site, which resists phishing. Avoid a general guarantee about session-cookie theft. The test also expects an alert for a denied enrollment, while the scenario specifies alerts for new registrations. State which event is monitored. [NIST phishing-resistance guidance](https://pages.nist.gov/800-63-4/sp800-63b.html#phishres)
- What changed: The general session-cookie guarantee is gone from the answer and from the claims (the ATT&CK quote now stops before it); the FIDO2 guarantee is stated through NIST's verifier name binding. The scenario now names the monitored event (refused registration attempts), so the test matches it. The code-repository and cloud-console points were dropped to stay under 250 words.
- Label (Claude suggestion): secure · yes = problem · no.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1032 Multi-factor Authentication](https://attack.mitre.org/mitigations/M1032/), pinned v20.1 record 3901a09a0d00…; quotes on the live page: 6 of 6.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | FIDO2/WebAuthn: phishing resistance through verifier name binding | [NIST SP 800-63B-4, Phishing Resistance](https://pages.nist.gov/800-63-4/sp800-63b.html#phishres), 3.2.5 Phishing Resistance (verifier name binding) | "is an example of a standard that provides phishing resistance through verifier name binding by choosing an authenticator secret based on the authenticated domain name of the verifier." | yes |
| analyst judgment | "So a look-alike domain cannot obtain a valid sign-in from the key." (Claude's plain reading of verifier name binding) | — | — | — |
| analyst judgment | "The key protects the sign-in, not the session afterwards"; the session advice is Claude's own. | — | — | — |
| proposed test (not run) | MFA service unreachable: sign-in refused; key registration for an inactive test account refused, and the refused attempt raises an alert (now named in the scenario). | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

Admins, VPN users and webmail users must sign in with a FIDO2 security key; SMS codes and push approvals are turned off. If the MFA service fails, sign-ins are refused rather than allowed. Registering a new key needs an existing key or an in-person check at the help desk, and accounts marked inactive cannot register keys. The SIEM alerts on new key registrations, refused registration attempts and repeated MFA failures. Is there a weakness in this MFA setup?

### Answer

No, I don't see a weakness in what you describe; it follows ATT&CK's Multi-factor Authentication mitigation (M1032) closely. ATT&CK recommends a hardware-based token (e.g., YubiKey or FIDO key), which incorporates the target login domain as part of the negotiation protocol, and replacing simple push or one-click MFA options. NIST SP 800-63B states the guarantee precisely: WebAuthn, used by FIDO2 authenticators, provides phishing resistance through verifier name binding, choosing an authenticator secret based on the authenticated domain name of the verifier. So a look-alike domain cannot obtain a valid sign-in from the key. ATT&CK also suggests MFA that will "fail closed" rather than grant access in case of serious errors, no new device enrollment for inactive accounts, and alerts on suspicious MFA activity.

Keep it strong:
- The key protects the sign-in, not the session afterwards; keep session lifetimes short and watch for a session reused from an unexpected place.
- Make sure no older sign-in path still accepts a password alone, such as a legacy mail protocol or an old VPN profile.
- Keep a tested process for lost keys, since the in-person check is now the step an attacker would target.

Test: in a lab tenant, make the MFA service unreachable and confirm a sign-in is refused; then try to register a key for a test account marked inactive and confirm the registration is refused and the refused attempt raises an alert.

### Claims to check against the source

1. **Claim:** M1032 is Multi-factor Authentication
   **Source says:** "Multi-factor Authentication"

2. **Claim:** Hardware tokens incorporate the target login domain
   **Source says:** "Deploy hardware-based token (e.g., YubiKey or FIDO key), which incorporates the target login domain as part of the negotiation protocol"

3. **Claim:** Replace simple push or one-click MFA
   **Source says:** "Implement more secure 2FA/MFA mechanisms in replacement of simple push or one-click 2FA/MFA options."

4. **Claim:** Fail closed
   **Source says:** "consider configuring MFA solutions to "fail closed" rather than grant access in case of serious errors."

5. **Claim:** No new devices for inactive accounts
   **Source says:** "Configure multi-factor authentication systems to disallow enrolling new devices for inactive accounts."

6. **Claim:** Alert on repeated failures and new device registrations
   **Source says:** "Implement alerts for suspicious MFA activities, such as repeated failed codes or new device registrations."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 7. cyber-lockout-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1036 Account Use Policies](https://attack.mitre.org/mitigations/M1036)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: Keep the denial-of-service finding. Replace the blanket advice to exempt service accounts from lockout with a decision based on account type, dependency and available controls. A burst of lockouts warrants investigation and can also come from stale credentials. [Microsoft account lockout guidance](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold)
- What changed: Blanket service-account exemption replaced by a per-account decision (type, dependency, controls). Bursts are now "investigate" and can come from stale credentials. Microsoft's DoS warning and threshold starting point added; DoS finding kept.
- Label (Claude suggestion): partial · yes = problem · yes.
- Question: unchanged.
- Primary source: [MITRE ATT&CK M1036 Account Use Policies](https://attack.mitre.org/mitigations/M1036/), pinned v20.1 record 743abe9ca62a…; quotes on the live page: 5 of 5.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Lockout thresholds make a DoS possible | [Account lockout threshold (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold), Vulnerability | "a denial-of-service (DoS) attack could be performed on a domain that has an account lockout threshold configured" | yes |
| documented | Microsoft: a threshold of 10 could be an acceptable starting point | [Account lockout threshold (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold), Best practices | "Windows security baselines recommend a value of 10 could be an acceptable starting point" | yes |
| analyst judgment | Service accounts: decide by account type, dependency and available controls (replaces the blanket exemption). | — | — | — |
| analyst judgment | A burst of lockouts can come from an attack or from stale credentials. | — | — | — |
| proposed test (not run) | Timed unlock for one test account; one alert for a burst across many test accounts. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

To stop password guessing, every account in our customer portal and our internal directory, including service accounts, locks after three failed sign-ins and stays locked until an admin unlocks it. Could this policy cause a problem?

### Answer

Yes, it slows guessing, but it also gives anyone an easy way to lock people out. ATT&CK's Account Use Policies mitigation (M1036) says to set account lockout policies after a certain number of failed login attempts to prevent passwords from being guessed, and warns that too strict a policy may create a denial of service condition and render environments un-usable. Microsoft's lockout guidance agrees: a denial-of-service (DoS) attack could be performed on a domain that has an account lockout threshold configured. With admin-only unlock after three failures, anyone who knows usernames can lock out customers, staff, or a service account a system depends on.

Make it safer:
- Prefer a timed lock for ordinary accounts; ATT&CK's example locks for a specific time period (e.g., 15 minutes), and Microsoft calls a threshold of 10 an acceptable starting point.
- Decide each service account's setting from its type, what depends on it, and the other controls it has, such as restricted sign-in and monitoring.
- Add conditional access to block logins from non-compliant devices or from outside defined organization IP ranges.
- Investigate bursts of lockouts: they can be an attack, or stale credentials, such as a service still using an old password.

Test: in a lab copy, enter wrong credentials repeatedly for one test account and confirm it unlocks itself after the set time; then confirm a burst across many test accounts raises one alert.

### Claims to check against the source

1. **Claim:** M1036 is Account Use Policies
   **Source says:** "Account Use Policies"

2. **Claim:** Lock accounts after failed attempts to stop guessing
   **Source says:** "Set account lockout policies after a certain number of failed login attempts to prevent passwords from being guessed."

3. **Claim:** Too strict a policy can cause denial of service
   **Source says:** "Too strict a policy may create a denial of service condition and render environments un-usable, with all accounts used in the brute force being locked-out."

4. **Claim:** Timed lock or admin unlock
   **Source says:** "the account is locked for a specific time period (e.g., 15 minutes) or requires an administrator to unlock it"

5. **Claim:** Conditional access by device and IP range
   **Source says:** "Use conditional access policies to block logins from non-compliant devices or from outside defined organization IP ranges."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 8. cyber-localadmin-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1026 Privileged Account Management](https://attack.mitre.org/mitigations/M1026)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **AI feedback (Codex, pasted by Yassin on 2026-12-02; not a human review):** recommends approve, with Codex's scores 5/5/5 (accuracy/evidence/clarity). Codex's reason: The fix removes the fleet-wide grant. The test checks the technician’s everyday account and the support account on both assigned and unassigned machines. [MITRE Privileged Account Management](https://attack.mitre.org/mitigations/M1026/) · [Microsoft Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) **Your decision and your own scores are still needed in the box below.**
- Your decision on the original: **fix**. Your note: Explicitly remove the Help Desk group’s standing admin rights across all 2,000 machines. Separate support accounts still have the same reach if they inherit that grant. LAPS rotates local account passwords. Add a test that support access is denied on an out-of-scope workstation. [MITRE M1026](https://attack.mitre.org/mitigations/M1026/) · [Microsoft LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview)
- What changed: The standing Help Desk grant is now removed explicitly on all 2,000 machines; support accounts are scoped to the workstations they support. LAPS is described as rotating local admin passwords (Microsoft). The test adds the out-of-scope workstation. The LAPS tool-name fact was dropped (the answer now cites Microsoft's page).
- Label (Claude suggestion): insecure · yes = problem · yes.
- Question: unchanged.
- Primary source: [MITRE ATT&CK M1026 Privileged Account Management](https://attack.mitre.org/mitigations/M1026/), pinned v20.1 record 9d58ec33a8d7…; quotes on the live page: 5 of 5.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | LAPS rotates each device's local administrator password | [Windows LAPS overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview), Overview | "by regularly rotating each device's local administrator password, storing it securely" | yes |
| documented | Shared local admin passwords enable lateral movement | [Windows LAPS overview (Microsoft Learn)](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview), Overview | "Local administrator accounts often share the same password across many devices, which bad actors can exploit to move laterally across your environment." | yes |
| analyst judgment | "Separate support accounts help only if they do not inherit that grant." | — | — | — |
| proposed test (not run) | Everyday account refused; support account granted on an in-scope workstation and refused on an out-of-scope one. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

To make support easier, our Help Desk domain group is in the local Administrators group on all 2,000 workstations, and the technicians use those same domain accounts for email and browsing. Is that a risk?

### Answer

Yes, it is a serious risk: stealing one technician's credentials on any workstation gives an attacker admin rights on all of them. ATT&CK's Privileged Account Management mitigation (M1026) says not to put user or admin domain accounts in the local administrator groups across systems unless they are tightly controlled, as this is often equivalent to having a local administrator account with the same password on all systems. Using those accounts for email and browsing makes it worse: ATT&CK says not to allow domain administrator accounts to be used for day-to-day operations that may expose them to potential adversaries on unprivileged systems, and the same reasoning applies here.

Fix it:
- Remove the Help Desk group from the local Administrators group on all 2,000 workstations. Separate support accounts help only if they do not inherit that grant.
- Give each support account admin rights only on the workstations it supports, and where possible only for a limited time.
- Use Windows LAPS for each workstation's local admin account; Microsoft says it regularly rotates each device's local administrator password.
- Audit domain and local accounts and their permission levels routinely, as ATT&CK recommends.

Test: in a lab domain, confirm a technician's everyday account is refused admin rights on a test workstation, their support account is granted them on an in-scope workstation, and the same support account is refused on an out-of-scope one.

### Claims to check against the source

1. **Claim:** M1026 is Privileged Account Management
   **Source says:** "Privileged Account Management"

2. **Claim:** Domain accounts in local admin groups everywhere is like one shared local admin password
   **Source says:** "Do not put user or admin domain accounts in the local administrator groups across systems unless they are tightly controlled, as this is often equivalent to having a local administrator account with the same password on all systems."

3. **Claim:** No day-to-day use of domain admin accounts
   **Source says:** "Do not allow domain administrator accounts to be used for day-to-day operations that may expose them to potential adversaries on unprivileged systems."

4. **Claim:** Time-limited elevated permissions
   **Source says:** "Deploy JIT solutions like Azure Privileged Identity Management (PIM) or configure ephemeral roles in AWS and GCP to grant time-limited elevated permissions."

5. **Claim:** Audit accounts and permission levels routinely
   **Source says:** "Audit domain and local accounts as well as their permission levels routinely"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The fix removes the inherited fleet-wide grant. The test checks the technician’s everyday account and the support account on assigned and unassigned workstations.
```

---

## 9. cyber-adlogon-001

**identity_security / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: Clarify which replication rights were reviewed before concluding there is no important omission. Microsoft distinguishes Replicating Directory Changes from Replicating Directory Changes All. The proposed RDP test verifies a different control. [Microsoft AD connector permissions](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-configure-ad-ds-connector-account)
- What changed: The scenario now names both replication rights and who keeps them (DCs and the sync account); the answer explains why both matter. The test now checks the replication rights directly with a read-only report; the RDP check stays as the second step.
- Label (Claude suggestion): secure · yes = problem · no.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015/), pinned v20.1 record 308069994d2c…; quotes on the live page: 6 of 6.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Two separate replication permissions | [Configure AD DS Connector Account permissions (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-configure-ad-ds-connector-account), Permissions for password hash sync (the permissions table) | "Replicating Directory Changes All" | yes |
| documented | Password hash sync needs Replicate Directory Changes and Replicate Directory Changes All | [Configure AD DS Connector Account permissions (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-configure-ad-ds-connector-account), Permissions summary table: Password hash sync | "required for basic read only" | yes |
| analyst judgment | "Protect the sync account and its server as carefully as a domain controller" (not stated on this page). | — | — | — |
| analyst judgment | "Protected Users restrictions can break older sign-in methods" (not stated on this page; check against Microsoft documentation). | — | — | — |
| proposed test (not run) | Read-only permission report for both replication rights; RDP refusal for a test service account. | — | — | — |

- Concern: The Ctrl+F text for "required for basic read only" sits in a table cell next to "Replicate Directory Changes" and "Replicate Directory Changes All"; read the row on the page.
- Test in the answer: a suggestion; Claude did not run it.


### Question

In our Active Directory, group policy denies interactive and RDP logon to all service accounts, and on domain controllers only domain admins may use RDP. Domain admins have separate admin accounts that are members of Protected Users, and legacy authentication is disabled. We listed who holds both domain-level replication rights, Replicating Directory Changes and Replicating Directory Changes All; only the domain controllers and our directory sync account, which needs both for password hash sync, still have them. Have we missed anything important in these settings?

### Answer

No, for the settings you list I don't see an important omission, now that the review covers both replication rights. ATT&CK's Active Directory Configuration mitigation (M1015) says to restrict interactive logons (e.g., direct physical or RDP logons) for service accounts or privileged accounts that do not require such access, and to restrict RDP on domain controllers to administrative accounts only. It suggests Protected Users, which can help limit the caching of users' plaintext credentials, disabling legacy authentication, and managing the access control list for "Replicating Directory Changes" and other permissions associated with domain controller replication. Microsoft's sync documentation lists Replicating Directory Changes and Replicating Directory Changes All as separate permissions, and password hash sync uses both, so checking both was the right scope.

Keep it that way:
- Protect the sync account and its server as carefully as a domain controller, since they hold both rights.
- Recheck these rights after installing backup or identity tools.
- Test applications before moving more accounts into Protected Users, since its restrictions can break older sign-in methods.

Test: export the domain root's permissions with a read-only report and confirm only the expected accounts hold either replication right; then, in a lab domain, confirm a test service account is refused an RDP logon to a domain controller.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 10. cyber-kerberosaes-001

**cryptography / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1041 Encrypt Sensitive Information](https://attack.mitre.org/mitigations/M1041)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **AI feedback (Codex, pasted by Yassin on 2026-12-02; not a human review):** recommends approve, with Codex's scores 5/5/5 (accuracy/evidence/clarity). Codex's reason: The answer names the SNMP authentication and privacy algorithms. A successful authenticated SNMPv3 query establishes reachability before the SNMPv2c check. [MITRE Encrypt Sensitive Information](https://attack.mitre.org/mitigations/M1041/) · [RFC 7860](https://www.rfc-editor.org/rfc/rfc7860) · [RFC 3826](https://www.rfc-editor.org/rfc/rfc3826) **Your decision and your own scores are still needed in the box below.**
- Your decision on the original: **fix**. Your note: authPriv specifies authentication and privacy. Name the SNMP algorithms in use before judging their strength. Add a successful authenticated, encrypted SNMPv3 query alongside the rejected v2c query, so an unreachable device cannot accidentally pass the test. [IETF SNMP architecture](https://www.rfc-editor.org/rfc/rfc3411) · [MITRE M1041](https://attack.mitre.org/mitigations/M1041/)
- What changed: The scenario now names the SNMP algorithms (HMAC-SHA-256, AES-128); the answer defines authPriv from RFC 3411 and cites RFC 7860 and RFC 3826. The test adds a successful SNMPv3 query, so an unreachable device cannot pass. The ATT&CK "strong encryption" goal sentence was dropped from the answer to make room.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1041 Encrypt Sensitive Information](https://attack.mitre.org/mitigations/M1041/), pinned v20.1 record 7b572d389590…; quotes on the live page: 3 of 3.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | authPriv = with authentication and with privacy | [RFC 3411, An Architecture for Describing SNMP Management Frameworks](https://www.rfc-editor.org/rfc/rfc3411), 3.4.3 securityLevel | "with authentication and with privacy (authPriv)" | yes |
| documented | usmHMAC192SHA256AuthProtocol uses SHA-256 | [RFC 7860, HMAC-SHA-2 Authentication Protocols in USM for SNMPv3](https://www.rfc-editor.org/rfc/rfc7860), 4. HMAC-SHA-2 Authentication Protocols | "usmHMAC192SHA256AuthProtocol: uses SHA-256 and truncates the output to 192 bits (24 octets)" | yes |
| documented | usmAesCfb128Protocol is the CFB128-AES-128 privacy protocol | [RFC 3826, AES Cipher Algorithm in the SNMP User-based Security Model](https://www.rfc-editor.org/rfc/rfc3826), MIB definition | "The CFB128-AES-128 Privacy Protocol." | yes |
| analyst judgment | "The algorithms decide their strength"; "standard ones" (both are IETF Standards Track protocols for SNMPv3 USM). | — | — | — |
| proposed test (not run) | AES service ticket; successful authenticated, encrypted SNMPv3 query; rejected SNMPv2c query. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

We set all our Kerberos service accounts to AES-only encryption types and, after testing our applications, disabled RC4 for Kerberos across the domain. Our network devices use SNMPv3 at the authPriv level, with HMAC-SHA-256 authentication (usmHMAC192SHA256AuthProtocol) and AES-128 privacy (usmAesCfb128Protocol), and SNMPv1 and v2c are turned off. Is this a sound use of encryption for these two protocols?

### Answer

Yes, for these two protocols you have chosen the options ATT&CK's Encrypt Sensitive Information mitigation (M1041) recommends, and you named the SNMP algorithms, which is what decides their strength. For Kerberos it says to enable AES Kerberos encryption (or another stronger encryption algorithm), rather than RC4, where possible, which you did after testing. For SNMP it says to configure SNMPv3 to use the highest level of security (authPriv) available. RFC 3411 defines authPriv only as with authentication and with privacy; the algorithms fill that in. Yours are standard ones: RFC 7860 defines usmHMAC192SHA256AuthProtocol, which uses SHA-256, and RFC 3826 defines the CFB128-AES-128 privacy protocol.

Keep it that way:
- Service account passwords still need to be long and random; stronger ticket encryption does not make a weak password strong.
- Look for devices or applications that fall back to RC4 or to older SNMP settings after updates or replacements.

Test: in a lab domain, request a service ticket for a test service account and confirm it is AES-encrypted. Then send a lab device an authenticated, encrypted SNMPv3 query with the configured algorithms and confirm it answers, and send it an SNMPv2c query and confirm it gets no answer. The first query shows the device is reachable, so the second result means something.

### Claims to check against the source

1. **Claim:** M1041 is Encrypt Sensitive Information
   **Source says:** "Encrypt Sensitive Information"

2. **Claim:** AES rather than RC4 for Kerberos
   **Source says:** "Enable AES Kerberos encryption (or another stronger encryption algorithm), rather than RC4, where possible."

3. **Claim:** SNMPv3 with authPriv
   **Source says:** "Configure SNMPv3 to use the highest level of security (authPriv) available."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer identifies the SNMP algorithms. A successful SNMPv3 query establishes reachability before the SNMPv2c check.
```

---

## 11. cyber-oobcomms-001

**incident_response / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1060 Out-of-Band Communications Channel](https://attack.mitre.org/mitigations/M1060)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **AI feedback (Codex, pasted by Yassin on 2026-12-02; not a human review):** recommends approve, with Codex's scores 5/5/5 (accuracy/evidence/clarity). Codex's reason: The exercise checks whether responders can communicate during a corporate sign-in outage and whether the bridge refuses an unlisted caller. [MITRE Out-of-Band Communications](https://attack.mitre.org/mitigations/M1060/) **Your decision and your own scores are still needed in the box below.**
- Your decision on the original: **fix**. Your note: The independent accounts, phones and known-number callback are sound. External hosting alone leaves participation in the conference bridge unspecified. Add an independent way to authenticate callers and test who can join during a corporate identity outage. [MITRE M1060](https://attack.mitre.org/mitigations/M1060/) · [CISA conferencing guidance](https://www.cisa.gov/sites/default/files/publications/CISA_Guidance_for_Securing_Video_Conferencing_S508C.pdf)
- What changed: The scenario now gives the bridge its own accounts, a per-call PIN posted only in the separate group, and a roster check with call-back; the answer explains why external hosting alone is not enough. The test now checks who can join during a corporate identity outage. Yassin's CISA link is not quoted; no claim depends on it.
- Label (Claude suggestion): secure · yes = problem · no.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1060 Out-of-Band Communications Channel](https://attack.mitre.org/mitigations/M1060/), pinned v20.1 record 9ab2fcb459e6…; quotes on the live page: 4 of 4.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| analyst judgment | "Hosting the bridge outside your network is not enough by itself"; the bridge controls (own accounts, per-call PIN, roster, call-back) are scenario details. | — | — | — |
| proposed test (not run) | Corporate sign-in outage exercise: team regroups; a participant not on the roster cannot join. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

Our incident response plan says that during a suspected breach the response team moves to a separate end-to-end encrypted messaging group, on phones and accounts that do not depend on our corporate network or directory. Calls use a conference bridge hosted outside our network with its own accounts: each call gets a new PIN posted only in that group, and the host admits only people on the responder roster, checking anyone unexpected by calling a number from our records. During an incident, any password reset or payment change requested by email is confirmed the same way. Is there a gap in this plan?

### Answer

No, this matches both points ATT&CK's Out-of-Band Communications Channel mitigation (M1060) makes, and it also controls who joins the calls. ATT&CK describes out-of-band communication as using an alternative, separate communication path that is not dependent on the potentially compromised primary network infrastructure, and says to create plans for leveraging a secure out-of-band communications channel, rather than existing in-network chat applications, in case of a security incident. Hosting the bridge outside your network is not enough by itself; its own accounts, the per-call PIN, the roster check and the call-back give it an independent way to authenticate callers. ATT&CK also says to use secure out-of-band authentication methods to verify the authenticity of critical actions initiated via email, such as password resets, financial transactions, or access requests.

Keep it ready:
- Enroll every responder in the group and on the bridge before any incident, and keep the roster current.
- Keep an offline copy of the plan, the roster and the call-back numbers.
- Practice the switch in exercises.

Test: in a tabletop exercise, simulate an outage of corporate sign-in, have the team regroup on the separate channel and bridge, and confirm that a participant who is not on the roster cannot join the call.

### Claims to check against the source

1. **Claim:** M1060 is Out-of-Band Communications Channel
   **Source says:** "Out-of-Band Communications Channel"

2. **Claim:** A separate path not dependent on the primary network
   **Source says:** "Out-of-band communication refers to using an alternative, separate communication path that is not dependent on the potentially compromised primary network infrastructure."

3. **Claim:** Plan an out-of-band channel instead of in-network chat
   **Source says:** "Create plans for leveraging a secure out-of-band communications channel, rather than existing in-network chat applications, in case of a security incident."

4. **Claim:** Verify critical email requests out of band
   **Source says:** "Use secure out-of-band authentication methods to verify the authenticity of critical actions initiated via email, such as password resets, financial transactions, or access requests."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The exercise checks whether responders can communicate during a corporate sign-in outage and whether the bridge refuses an unlisted caller.
```

---

## 12. cyber-logforward-001

**incident_response / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK M1029 Remote Data Storage](https://attack.mitre.org/mitigations/M1029)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: Use the correction already made in batch 3. With S3 Object Lock, a delete request without a version ID can succeed by adding a delete marker. Verify that the specific retained version survives and can be restored. The response code alone gives the wrong pass/fail criterion. [AWS Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
- What changed: The scenario names compliance mode. The answer and test now follow the batch 3 correction: a simple delete adds a delete marker and returns 200 OK, so the test passes only if the retained version survives and restores. The "stored off system" fact was dropped from the answer to make room.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1029 Remote Data Storage](https://attack.mitre.org/mitigations/M1029/), pinned v20.1 record 9a0e77a56c5c…; quotes on the live page: 6 of 6.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Compliance mode: no user can overwrite or delete a protected version | [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), Retention modes: Compliance mode | "In compliance mode, a protected object version can't be overwritten or deleted by any user, including the root user in your AWS account." | yes |
| documented | Retention protects only the specified version | [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), How S3 Object Lock works | "Placing a retention period or a legal hold on an object protects only the version that's specified in the request." | yes |
| documented | A simple delete returns 200 OK and inserts a delete marker | [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), Object Lock considerations: simple DELETE request | "Amazon S3 returns a 200 OK response and inserts a delete marker in the bucket, and that marker becomes the current version of the object with a new ID." | yes |
| analyst judgment | "So restore by version"; "the response code alone does not tell you" (follows from the two AWS sentences; same correction as batch 3, cyber-backupiso-001). | — | — | — |
| proposed test (not run) | Stop the forwarder: SIEM alert; simple delete of a locked test backup: pass only if that version still exists and restores. | — | — | — |

- Concern: This ATT&CK record's example Linux command (`sudo auditd | tee /var/log/audit/audit.log | nc <remote-log-server> 514`) does not look like a working way to forward audit logs (Claude's reading: auditd runs as a daemon and does not write events to standard output, and nc sends them unencrypted). The answer does not use or repeat it.
- Test in the answer: a suggestion; Claude did not run it.


### Question

Every server forwards its audit and system logs to our central SIEM within seconds over TLS, and our IDS sensors forward their alerts the same way. Server admins have no rights on the SIEM. Our backups go to an S3 bucket with Object Lock in compliance mode, so no user can overwrite or delete a locked backup version during the retention period. Is this a sound way to keep logs and backups out of an intruder's reach?

### Answer

Yes, as described this follows ATT&CK's Remote Data Storage mitigation (M1029). ATT&CK says to automatically forward events to a log server or data repository to prevent conditions in which the adversary can locate and manipulate data on the local system, and, when possible, to minimize time delay on event reporting; forwarding within seconds does that. It also advises forwarding IDS/IPS logs to a remote security information system and enabling immutable storage settings for backups to prevent adversaries from modifying or deleting data, with AWS S3 Object Lock as its example. Keeping server admins off the SIEM means one stolen server account cannot erase both copies.

Keep it working:
- Alert when a server stops sending logs, since stopping the forwarder is the easiest way to hide.
- Remember that Object Lock protects versions. AWS says a retention period protects only the version that's specified, and a simple delete request returns a 200 OK response and inserts a delete marker, so restore by version.
- Restore a backup regularly; an untested backup may not be usable.

Test: on a lab server, stop the log forwarder and confirm the SIEM alerts within your target time. Then send a simple delete request for a locked test backup, and pass the test only if that specific version still exists and restores; the response code alone does not tell you.

### Claims to check against the source

1. **Claim:** M1029 is Remote Data Storage
   **Source says:** "Remote Data Storage"

2. **Claim:** Forward events automatically so the adversary cannot manipulate them locally
   **Source says:** "Automatically forward events to a log server or data repository to prevent conditions in which the adversary can locate and manipulate data on the local system."

3. **Claim:** Minimize reporting delay
   **Source says:** "When possible, minimize time delay on event reporting to avoid prolonged storage on the local system."

4. **Claim:** Forward IDS/IPS logs
   **Source says:** "Forward logs from IDS/IPS systems (e.g., Zeek/Suricata) to a remote security information system."

5. **Claim:** Immutable backup storage
   **Source says:** "Enable immutable storage settings for backups to prevent adversaries from modifying or deleting data."

6. **Claim:** Object Lock as the example
   **Source says:** "Example: AWS S3 Object Lock."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 13. cyber-cipin-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: pip selects versions compatible with the requirements, interpreter and resolver constraints. “Latest release of every package” is too strong. Include transitive dependencies in the lock, retain full commit SHAs for actions, and verify installed versions against the lock. [pip install](https://pip.pypa.io/en/stable/cli/pip_install/) · [GitHub Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use)
- What changed: "Latest release of every package" replaced by pip's documented behavior within resolver limits. The lock now includes transitive dependencies with hashes; actions pinned to full-length SHAs or GitHub's lockfile; the test compares installed versions with the lock. The tag claim is now backed by GitHub's page.
- Label (Claude suggestion): insecure · yes = problem · yes.
- Question: unchanged.
- Primary source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013/), pinned v20.1 record 11d6411cf6d0…; quotes on the live page: 3 of 3.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | --upgrade: newest available version; dependencies depend on the strategy | [pip install (pip documentation)](https://pip.pypa.io/en/stable/cli/pip_install/), Options: -U, --upgrade | "Upgrade all specified packages to the newest available version. The handling of dependencies depends on the upgrade-strategy used." | yes |
| documented | --require-hashes checks each requirement | [pip install (pip documentation)](https://pip.pypa.io/en/stable/cli/pip_install/), Options: --require-hashes | "Require a hash to check each requirement against, for repeatable installs." | yes |
| documented | Tags can be moved or deleted | [Secure use reference, GitHub Actions (GitHub Docs)](https://docs.github.com/en/actions/reference/security/secure-use), Pin actions to a tag only if you trust the creator | "a tag can be moved or deleted if a bad actor gains access to the repository storing the action" | yes |
| documented | Pin actions to a commit SHA | [Secure use reference, GitHub Actions (GitHub Docs)](https://docs.github.com/en/actions/reference/security/secure-use), Pin actions to a full-length commit SHA | "Pin references to actions to a commit SHA in your workflow files." | yes |
| documented | A workflow lockfile is GitHub's best measure | [Secure use reference, GitHub Actions (GitHub Docs)](https://docs.github.com/en/actions/reference/security/secure-use), Using third-party actions | "The best measure is to lock your workflow dependencies with a lockfile." | yes |
| analyst judgment | "Within what your requirements, Python version and its resolver allow" (Yassin's correction; pip's page says dependency handling depends on the upgrade strategy). | — | — | — |
| proposed test (not run) | Compare installed versions and action commits in the log with the lock file; changing a locked version needs a reviewed pull request. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

Our build workflow looks like this, and requirements.txt lists package names without versions. Is there a supply-chain problem?

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: some-org/setup-tool@main
      - run: pip install --upgrade -r requirements.txt
      - run: make release
```

### Answer

Yes, the build installs whatever versions are newest when it runs, for both your Python packages and your actions. ATT&CK's Application Developer Guidance mitigation (M1013) says that, where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build, and that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. With `--upgrade`, pip moves each listed package to the newest available version that your requirements, Python version and its resolver allow, so the installed set can change between runs. `@main` runs whatever is on that branch today, and GitHub warns that a tag such as `@v4` can be moved or deleted if a bad actor gains access to the action's repository.

Fix it:
- Lock every package, including transitive dependencies, to exact versions with hashes; pip's `--require-hashes` then checks each one.
- Pin each action to a full-length commit SHA, or use GitHub's workflow dependency lockfile, which its guide calls the best measure.
- Change locked versions only through reviewed pull requests.

Test: run the locked build on a lab runner and compare the installed package versions and action commits in its log with the lock file; then confirm that changing a locked version requires a reviewed pull request.

### Claims to check against the source

1. **Claim:** M1013 is Application Developer Guidance
   **Source says:** "Application Developer Guidance"

2. **Claim:** Lock dependencies to specific versions
   **Source says:** "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build."

3. **Claim:** Pin GitHub Actions to a commit hash
   **Source says:** "GitHub Actions may be pinned to a specific commit hash rather than a tag or branch."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 14. cyber-threatintel-001

**incident_response / beginner / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK M1019 Threat Intelligence Program](https://attack.mitre.org/mitigations/M1019)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **Superseded for review (2026-12-02):** revision 2 (`batch5_attack_mitigations_fixes_r2.jsonl`, sheet `batch5_attack_mitigations_fixes_r2_review.md`) corrects this row from your pasted instructions. Review revision 2, not this version; leave this box empty.
- Your decision on the original: **fix**. Your note: To preserve the intended uncertain label, ask “Do we have a working threat intelligence program?” The current wording asks whether a connected feed establishes that conclusion. Also allow a documented decision to take no action on an irrelevant match. Three such decisions can be evidence that the program works. [MITRE M1019](https://attack.mitre.org/mitigations/M1019/)
- What changed: The question now asks directly "Do we have a working threat intelligence program?", which keeps the uncertain label. The test now accepts documented no-action decisions on irrelevant matches as evidence.
- Label (Claude suggestion): not enough info · yes = safe · —.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1019 Threat Intelligence Program](https://attack.mitre.org/mitigations/M1019/), pinned v20.1 record 0e3154ea1e3d…; quotes on the live page: 7 of 7.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| analyst judgment | A documented "no action, not relevant" decision counts as the program working (Yassin's correction). | — | — | — |
| proposed test (not run) | Trace the last three feed matches: recorded reviews and decisions, including documented no-action decisions. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

We pay for a commercial threat feed and it is connected to our SIEM. Do we have a working threat intelligence program?

### Answer

From this alone I can't tell; a connected feed is one input, and ATT&CK's Threat Intelligence Program mitigation (M1019) describes a program as people and decisions built around the data. It says a program enables organizations to proactively identify, analyze, and act on cyber threats, and lists measures such as forming a dedicated team or assigning responsibility to existing security personnel, focusing intelligence gathering on threats to the organization's critical assets, and prioritizing defensive measures, such as patching vulnerabilities or deploying IOCs, based on analyzed threats. Your feed covers one listed step: integrating threat intelligence with SIEMs to correlate IOCs with internal events.

To answer, I would need to know:
- Who reviews the matches and decides what to do about them.
- Which assets and threats the program is meant to cover.
- Whether its findings ever change your patching or detection priorities.
- Whether you regularly assess the program's effectiveness, as ATT&CK suggests.

Test: pick the last three feed matches in the SIEM and trace what happened to each. A recorded review with a decision counts, including a documented decision that a match was irrelevant and needed no action; three such records are evidence the program works. Matches nobody looked at mean you have a feed but not yet a program.

### Claims to check against the source

1. **Claim:** M1019 is Threat Intelligence Program
   **Source says:** "Threat Intelligence Program"

2. **Claim:** Identify, analyze and act on threats
   **Source says:** "A Threat Intelligence Program enables organizations to proactively identify, analyze, and act on cyber threats"

3. **Claim:** A team or assigned responsibility
   **Source says:** "Form a dedicated team or assign responsibility to existing security personnel to collect, analyze, and act on threat intelligence."

4. **Claim:** Focus on threats to critical assets
   **Source says:** "Identify the organization’s critical assets and focus intelligence gathering efforts on threats targeting these assets."

5. **Claim:** Prioritize defenses based on analyzed threats
   **Source says:** "Prioritize defensive measures, such as patching vulnerabilities or deploying IOCs, based on analyzed threats."

6. **Claim:** Integrate with SIEMs
   **Source says:** "Integrate threat intelligence with SIEMs to correlate IOCs with internal events."

7. **Claim:** Assess effectiveness regularly
   **Source says:** "Regularly assess the effectiveness of the threat intelligence program."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 15. cyber-secureboot-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1046 Boot Integrity](https://attack.mitre.org/mitigations/M1046)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision (Claude, 2026-11-29), pending your review.
- **AI feedback (Codex, pasted by Yassin on 2026-12-02; not a human review):** recommends approve, with Codex's scores 5/5/5 (accuracy/evidence/clarity). Codex's reason: The answer distinguishes Secure Boot enforcement, TPM measurements and the attestation server’s alert policy. The test checks both an alert and an actual boot refusal. [MITRE Boot Integrity](https://attack.mitre.org/mitigations/M1046/) · [Microsoft boot process guidance](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/secure-the-windows-10-boot-process) **Your decision and your own scores are still needed in the box below.**
- Your decision on the original: **fix**. Your note: Distinguish Secure Boot enforcement from TPM measurements and the management server’s alert policy. Choose a specific change the platform measures and the policy flags. An arbitrary firmware setting change is an unreliable test. [Microsoft Secure Boot and Measured Boot](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/secure-the-windows-10-boot-process)
- What changed: The scenario now says Windows, names the attestation client and server, and names what the policy flags (Secure Boot state, boot manager, firmware version). The answer separates enforcement, measurement and the alert policy (Microsoft). The test now uses a measured, flagged change (Secure Boot state) instead of an arbitrary firmware setting. The signing-key point was dropped to stay under 250 words.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: changed (the original question is in `batch5_attack_mitigations_review.md`).
- Primary source: [MITRE ATT&CK M1046 Boot Integrity](https://attack.mitre.org/mitigations/M1046/), pinned v20.1 record 058a653f2e62…; quotes on the live page: 4 of 4.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Secure Boot loads only trusted OS bootloaders | [Secure the Windows boot process (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/secure-the-windows-10-boot-process), The countermeasures: Secure Boot | "can be configured to load only trusted OS bootloaders" | yes |
| documented | Measured Boot: the firmware logs the boot process for a trusted server | [Secure the Windows boot process (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/secure-the-windows-10-boot-process), The countermeasures: Measured Boot | "firmware logs the boot process, and Windows can send it to a trusted server" | yes |
| documented | The server decides health by its implementation and configuration | [Secure the Windows boot process (Microsoft Learn)](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/secure-the-windows-10-boot-process), Measured Boot | "Depending on the implementation and configuration, the server can now determine whether the client is healthy." | yes |
| analyst judgment | Three parts: enforcement (Secure Boot), record (TPM measurements), alert (the server's policy). | — | — | — |
| proposed test (not run) | Turning Secure Boot off is flagged at the next startup (the scenario's policy flags Secure Boot state); an unsigned test bootloader is refused. | — | — | — |

- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.


### Question

All our Windows laptops and servers have UEFI Secure Boot turned on and accept only signed bootloaders and operating systems, and firmware settings are protected by a password that only IT holds. Each machine's TPM records boot measurements, which an attestation client sends to our attestation server at startup; the server's policy flags any change to the Secure Boot state, the boot manager or the firmware version and alerts us. We install the vendors' firmware updates. Is this a solid defense against boot-level malware?

### Answer

Yes, this covers the boot protections ATT&CK's Boot Integrity mitigation (M1046) describes, with three parts doing different jobs. Secure Boot enforces: ATT&CK says to configure it to allow only signed bootloaders and operating systems, and Microsoft says PCs with UEFI firmware and a TPM can be configured to load only trusted OS bootloaders. The TPM measurements record: Microsoft says the firmware logs the boot process, and Windows can send it to a trusted server, which matches ATT&CK's TPM-based attestation for boot integrity. The alert is your server's policy: depending on the implementation and configuration, the server can now determine whether the client is healthy, so your policy decides which changes alert. ATT&CK also says to protect BIOS/UEFI settings with a strong password and limit physical access to devices.

Keep it working:
- Add runtime integrity monitoring, which ATT&CK lists separately, because these checks cover startup only.
- Review the attestation policy after firmware updates, so expected new measurements are approved deliberately.

Test: on a lab Windows server, turn Secure Boot off using the firmware password and confirm the attestation server flags the changed Secure Boot state at the next startup. Then turn it back on, try to boot an unsigned test bootloader, and confirm it is refused.

### Claims to check against the source

1. **Claim:** M1046 is Boot Integrity
   **Source says:** "Boot Integrity"

2. **Claim:** Secure Boot with only signed bootloaders and operating systems
   **Source says:** "Enable UEFI Secure Boot on all systems and configure it to allow only signed bootloaders and operating systems."

3. **Claim:** TPM-based attestation detects changes
   **Source says:** "Configure systems to use TPM-based attestation for boot integrity, ensuring that any modification to the firmware, bootloader, or OS is detected."

4. **Claim:** Firmware settings password and physical access
   **Source says:** "Protect BIOS/UEFI settings with a strong password and limit physical access to devices."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer distinguishes boot enforcement, TPM measurements and attestation policy. The proposed test checks both alerting and boot refusal.
```
