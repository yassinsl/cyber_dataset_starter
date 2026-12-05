# Review sheet: batch5_attack_mitigations.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 5, ATT&CK v20.1 mitigations, 2026-11-29)

- Every answer below is an **AI-generated draft (Claude), pending your review**. Nothing here is approved, and the labels are suggestions.
- **Source choice:** you chose ATT&CK for batch 5 (instead of NIST SP 800-61). Each example uses one pinned ATT&CK v20.1 mitigation record that no earlier example uses. Categories: network_security 5, vulnerability_analysis 4, identity_security 4, incident_response 3, cryptography 2, secure_coding 1, malware_defense 1.
- **Primary source check:** `candidates.py check` checked all 114 quotes under "Claims to check" against the pinned record text: 114 match word for word, and 0 match only after normalization (backticks or quote marks). All 114 were also checked on the live MITRE pages (copies downloaded on 2026-11-29): 114 of 114 found.
- **Supplemental sources** are listed separately and are **not** part of the one-document quote check. Only one example uses them (the iptables manual, man7.org). Their Ctrl+F texts: 2 of 2 found on the downloaded page.
- **Tests in the answers are suggestions.** Claude did not run any of them.
- **Planned mix (set before drafting, from the batch 4 label check):** about 11 genuinely secure scenarios and at least 1 "not enough info". Suggested verdicts in this batch: secure 11, insecure 4, partial 3, not enough info 2. If you judge a "secure" draft to be partial or insecure, mark it fix or change the label; the target never outranks a correct label.
- **First run of the check (kept in the scratchpad, not in the project):** 2 failures. `cyber-segment-001` was an ID already used by an approved example (renamed `cyber-netsegment-001`), and the firewall example used private 10.x addresses (changed to the documentation range 192.0.2.x). Nothing else changed. Second run: 0 failures, 0 flags.

### Balance projection (hypothetical, not a result)

Today, over the 70 examples with human-reviewed labels: 0 failures, 1 warning (verdict_balance: secure 12 of 70 (17%) is below the 25% minimum; not enough info 8 of 70 (11%) meets the 10% minimum).

Only if you approve all 20 examples below **and** later accept their suggested labels, the dataset check over the 90 examples would give:

- Failures: 0. Warnings: 0 (the secure-share warning would clear).
- Verdicts: insecure 39, partial 15, secure 23, insufficient 10, explanation 3.
- All 76 yes/no questions: 38 are "yes = safe" and 38 are "yes = problem". Of those 76, 10 have the answer "can't tell". That leaves 66 with a definite answer: 36 are "yes = safe" and 30 are "yes = problem". Of the 66 definite answers, 36 are "no" and 30 are "yes" (55% "no").
- Answers that open with "No", by verdict: {'insecure': 12, 'secure': 8, 'partial': 1}; with "Yes": {'insecure': 12, 'partial': 7, 'secure': 11}.

A correct label must not be changed to improve these numbers.

## 1. cyber-vulnscan-001

**vulnerability_analysis / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1016 Vulnerability Scanning](https://attack.mitre.org/mitigations/M1016)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1016 Vulnerability Scanning](https://attack.mitre.org/mitigations/M1016/), pinned v20.1 record, fingerprint c751a5ca730a…. Ctrl+F claim 2 on the live page: "Regularly scan externally facing systems for vulnerabilities and establish procedures to rapidly patch systems when critical vulnerabilities are discovered through scanning and through public disclosure.". Quotes found on the live page: 5 of 5.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The 48-hour target and authenticated scanning are scenario details, not ATT&CK requirements. The three "keep it working" points and the test are Claude's own (proposed, not run).
- Concern: "secure" is scoped to the scanning program as described; it does not judge whether fixes actually land on time.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

Our vulnerability program: authenticated scans of every internet-facing server each week and after every change; a monthly discovery scan of the internal network that reports any new listening service; a DAST scan of each web app after every deployment; and findings become tickets ranked by CVSS severity, with critical findings on external systems due within 48 hours. Is this a sound scanning program?

### Answer

Yes, as described it covers what ATT&CK's Vulnerability Scanning mitigation (M1016) asks for, both outside and inside. For exposed systems it says to regularly scan externally facing systems for vulnerabilities and establish procedures to rapidly patch systems when critical vulnerabilities are discovered; your weekly and post-change scans and the 48-hour rule do that. Inside, it says to regularly scan the internal network for available services to identify new and potentially vulnerable services, which is your discovery scan. It also recommends regular scans post-deployment for web applications, and integrating scanners with ticketing systems to assign remediation tasks based on criticality.

Keep it working:
- Watch vendor advisories between scans: ATT&CK counts public disclosure as a trigger, not only your own scan results.
- Make sure the discovery scan covers every internal range, including new subnets and cloud networks.
- Close a ticket only after a rescan confirms the fix.

Test: on a lab server, start a harmless service on an unused port and confirm the next discovery scan reports it; then deploy a lab app with a form field that echoes input unencoded and confirm the post-deployment scan opens a ticket.

### Claims to check against the source

1. **Claim:** M1016 is Vulnerability Scanning
   **Source says:** "Vulnerability Scanning"

2. **Claim:** Scan externally facing systems and patch rapidly when critical vulnerabilities are found by scanning or public disclosure
   **Source says:** "Regularly scan externally facing systems for vulnerabilities and establish procedures to rapidly patch systems when critical vulnerabilities are discovered through scanning and through public disclosure."

3. **Claim:** Scan the internal network for new services
   **Source says:** "Regularly scan the internal network for available services to identify new and potentially vulnerable services."

4. **Claim:** Regular scans post-deployment
   **Source says:** "Perform regular scans post-deployment to identify newly introduced vulnerabilities."

5. **Claim:** Ticketing by criticality
   **Source says:** "Integrate vulnerability scanning tools with ticketing systems to assign remediation tasks based on criticality."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The question asks about the scanning program. External scans, internal discovery, post-deployment checks and remediation tickets support the scoped “yes.” The 48-hour deadline is the organization’s target. [MITRE M1016](https://attack.mitre.org/mitigations/M1016/)
```

---

## 2. cyber-patchgap-001

**vulnerability_analysis / intermediate / patch_validation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1051 Update Software](https://attack.mitre.org/mitigations/M1051)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1051 Update Software](https://attack.mitre.org/mitigations/M1051/), pinned v20.1 record, fingerprint c61004be0fe8…. Ctrl+F claim 2 on the live page: "Update software regularly by employing patch management for externally exposed applications.". Quotes found on the live page: 5 of 5.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Both of the systems you update by hand face the internet" restates the scenario. The owner/due-date advice and the drill are Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = problem · yes.


### Question

Our central patch tool installs operating system updates on every server each month and produces a compliance report. The web framework behind our public customer portal, and the firmware on our edge firewall, are updated by hand when someone has time, and we have no faster process for critical fixes. Does our patching leave a gap?

### Answer

Yes, it leaves two gaps: the internet-facing application and the edge firewall sit outside the tracked process, and there is no fast path for critical fixes. Your OS patching matches part of ATT&CK's Update Software mitigation (M1051), which recommends a centralized patch management system to automate and track patch deployment across all environments, with regular compliance reports. But ATT&CK also says to update software regularly by employing patch management for externally exposed applications, and to ensure the network firewall is up to date with security patches. Both of the systems you update by hand face the internet.

Close the gaps:
- Put the portal's framework and its dependencies into the tracked process, with an owner and a due date for each security release.
- Do the same for the firewall firmware, using the vendor's advisories.
- Add an emergency path. ATT&CK's example is applying an emergency update to all affected Exchange servers within 24 hours.
- Include the portal and the firewall in the compliance report, so a missed update shows up.

Test: compare the report with the versions actually running on the portal and the firewall; then run a drill in which a critical fix must reach a lab copy of the portal within your emergency target.

### Claims to check against the source

1. **Claim:** M1051 is Update Software
   **Source says:** "Update Software"

2. **Claim:** Patch management for externally exposed applications
   **Source says:** "Update software regularly by employing patch management for externally exposed applications."

3. **Claim:** Keep the network firewall patched
   **Source says:** "Ensure the network firewall is up to date with security patches."

4. **Claim:** Centralized patch management with compliance reports
   **Source says:** "Implement a centralized patch management system, such as SCCM or ManageEngine, to automate and track patch deployment across all environments. Generate regular compliance reports to ensure all systems are updated."

5. **Claim:** Emergency deployment within 24 hours
   **Source says:** "Use the emergency patch deployment feature of the organization's patch management tool to apply updates to all affected Exchange servers within 24 hours."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The monthly OS process works for part of the estate. The public application framework and firewall firmware lack tracked updates, and critical fixes lack an emergency path. Partial fits. [MITRE M1051](https://attack.mitre.org/mitigations/M1051/)
```

---

## 3. cyber-virtualpatch-001

**vulnerability_analysis / advanced / patch_validation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1050 Exploit Protection](https://attack.mitre.org/mitigations/M1050)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1050 Exploit Protection](https://attack.mitre.org/mitigations/M1050/), pinned v20.1 record, fingerprint 50bdb387698b…. Ctrl+F claim 2 on the live page: "Web Application Firewalls may be used to limit exposure of applications to prevent exploit traffic from reaching the application.". Quotes found on the live page: 5 of 5.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "A rule matches the patterns it knows" and the advice to watch for variants and check the advisory for workarounds are Claude's own. The test is Claude's own (proposed, not run).
- Concern: "secure" is scoped to an interim plan: the application stays vulnerable until the vendor fix is installed. ATT&CK's DEP/ASLR wording is Windows-oriented; the scenario does not name the host OS.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

A vulnerability in our internet-facing web application has no vendor patch yet. Until it ships, we have put a web application firewall rule in front of the app that blocks requests matching the published attack pattern, set the rule to block rather than only alert, confirmed that DEP and ASLR are enforced on the host, and opened a ticket to install the vendor fix the day it is released and then retire the rule. Is anything missing from this interim plan?

### Answer

No, as an interim plan it covers what ATT&CK's Exploit Protection mitigation (M1050) describes, as long as you treat the rule as temporary. ATT&CK says web application firewalls may be used to limit exposure of applications to prevent exploit traffic from reaching the application, and describes virtual patches that mitigate vulnerabilities in applications or operating systems until official patches are applied. It also recommends enforcing DEP for all programs and enabling ASLR, which you have confirmed. Your ticket to install the real fix and then retire the rule keeps the stopgap from becoming permanent.

Keep it working:
- A rule matches the patterns it knows, so watch the application's logs for unusual requests to the affected function in case a variant gets through.
- ATT&CK notes that many of these protections depend on the architecture and target application binary for compatibility; confirm the host settings apply to this application's processes.
- Check the vendor's advisory for other workarounds, such as turning off the affected feature.

Test: on a lab copy, send a harmless request that matches the published pattern and confirm the WAF blocks it; then confirm normal use of the same page still works.

### Claims to check against the source

1. **Claim:** M1050 is Exploit Protection
   **Source says:** "Exploit Protection"

2. **Claim:** A WAF can keep exploit traffic from reaching the application
   **Source says:** "Web Application Firewalls may be used to limit exposure of applications to prevent exploit traffic from reaching the application."

3. **Claim:** Virtual patches until official patches are applied
   **Source says:** "Use tools to implement virtual patches that mitigate vulnerabilities in applications or operating systems until official patches are applied."

4. **Claim:** Enforce DEP and enable ASLR
   **Source says:** "Enforce DEP for all programs and enable ASLR to randomize memory addresses used by system and application processes."

5. **Claim:** Protections depend on architecture and binary
   **Source says:** "Many of these protections depend on the architecture and target application binary for compatibility"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: “Is anything missing?” is too broad for a confident “no.” Verify that all routes to the affected function pass through the WAF, that the rule is effective, and that the vendor fix is deployed and verified before retiring it. A secure label fits a narrower question about a verified temporary control. [OWASP Virtual Patching](https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html)
```

---

## 4. cyber-ipssig-001

**network_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1031 Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1031 Network Intrusion Prevention](https://attack.mitre.org/mitigations/M1031/), pinned v20.1 record, fingerprint 13846b8e4aab…. Ctrl+F claim 2 on the live page: "Use intrusion detection signatures to block traffic at network boundaries.". Quotes found on the live page: 5 of 5.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The four added layers (egress limits, DNS through own resolvers, endpoint monitoring, own signatures) are Claude's own; ATT&CK covers egress filtering in a different mitigation (M1037), not in this record. The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.


### Question

Our boundary IPS gets vendor signature updates every day and blocks any traffic that matches. Is that enough to stop malware on our network from reaching its command-and-control servers?

### Answer

No, it blocks command-and-control traffic it has signatures for, but on its own it will miss new or changed malware. ATT&CK's Network Intrusion Prevention mitigation (M1031) says to use intrusion detection signatures to block traffic at network boundaries, and that systems using signatures for specific adversary malware can mitigate activity at the network level. It also states the limit: signatures are often for unique indicators within protocols and will likely be different across various malware families and versions, and adversaries will likely change tool C2 signatures over time or construct protocols in such a way as to avoid detection by common defensive tools.

Add layers that do not depend on knowing the malware:
- Limit outbound traffic, so each system can reach only the destinations it needs.
- Send DNS through your own resolvers and look for lookups of new or unusual domains.
- Keep endpoint monitoring for unusual processes that open network connections.
- Turn confirmed incidents into your own signatures.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Change “will miss new or changed malware” to “can miss traffic outside its signatures.” A new variant can still match an existing signature. Present custom signatures as another signature-based measure. [MITRE M1031](https://attack.mitre.org/mitigations/M1031/)
```

---

## 5. cyber-netsegment-001

**network_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1030 Network Segmentation](https://attack.mitre.org/mitigations/M1030)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1030 Network Segmentation](https://attack.mitre.org/mitigations/M1030/), pinned v20.1 record, fingerprint 2491b1de5490…. Ctrl+F claim 2 on the live page: "Host web servers, DNS servers, and email servers in a DMZ to limit their access to internal systems.". Quotes found on the live page: 9 of 9.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The owner-and-reason advice and "treat cloud networks and Wi-Fi as zones" are Claude's own (ATT&CK mentions cloud segmentation and separate Wi-Fi networks elsewhere in the record). The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

Our web, DNS and mail servers sit in a DMZ. The firewalls between the DMZ, the office network and the server network deny by default and allow only listed flows. RDP is blocked from the internet and between zones, SNMP runs only on a separate management network, and our intrusion detection system sits on its own network. We review the rules every quarter, and a yearly penetration test tries to cross the zones. Do you see a gap in this segmentation?

### Answer

No, I don't see a gap in the design you describe; each part matches ATT&CK's Network Segmentation mitigation (M1030). It says to host web servers, DNS servers, and email servers in a DMZ to limit their access to internal systems, to apply ACLs that enforce "deny by default" policies, and not to leave RDP accessible from the internet, with firewall rules to block RDP traffic between network security zones. It also advises segregating SNMP traffic on a separate management network, and operating intrusion detection, analysis, and response systems on a separate network from the production environment. Your quarterly review and yearly test match its advice to regularly review firewall rules and to verify that unauthorized access is blocked between network segments.

Keep it working:
- Give every allowed flow an owner and a reason, so the quarterly review can remove stale ones.
- Monitor network flows for anomalies between reviews, as ATT&CK also suggests; a year is a long time between tests.
- Treat cloud networks and Wi-Fi as zones too.

Test: from a lab host on the office network, try to reach a DMZ server's RDP port and an SNMP port on the management network, and confirm the firewall blocks and records both.

### Claims to check against the source

1. **Claim:** M1030 is Network Segmentation
   **Source says:** "Network Segmentation"

2. **Claim:** Web, DNS and email servers in a DMZ
   **Source says:** "Host web servers, DNS servers, and email servers in a DMZ to limit their access to internal systems."

3. **Claim:** ACLs that deny by default
   **Source says:** "Apply Access Control Lists (ACLs) to network devices to enforce "deny by default" policies."

4. **Claim:** RDP not reachable from the internet; blocked between zones
   **Source says:** "Do not leave RDP accessible from the internet. Enable firewall rules to block RDP traffic between network security zones within a network."

5. **Claim:** SNMP on a separate management network
   **Source says:** "Segregate SNMP traffic on a separate management network."

6. **Claim:** IDS on a separate network
   **Source says:** "Operate intrusion detection, analysis, and response systems on a separate network from the production environment"

7. **Claim:** Review rules regularly
   **Source says:** "Regularly review firewall rules, ACLs, and segmentation policies."

8. **Claim:** Test that segments block unauthorized access
   **Source says:** "Perform periodic penetration tests to verify that unauthorized access is blocked between network segments."

9. **Claim:** Monitor flows for anomalies
   **Source says:** "Monitor network flows for anomalies to ensure segmentation is effective."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The described zone design, default-deny rules, restricted management access and testing support the scoped verdict. Quarterly and yearly are the organization’s chosen intervals. [MITRE M1030](https://attack.mitre.org/mitigations/M1030/)
```

---

## 6. cyber-dockerapi-001

**network_security / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1035 Limit Access to Resource Over Network](https://attack.mitre.org/mitigations/M1035)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1035 Limit Access to Resource Over Network](https://attack.mitre.org/mitigations/M1035/), pinned v20.1 record, fingerprint 66558e32ec1a…. Ctrl+F claim 2 on the live page: "Limit communications with the container service to local Unix sockets or remote access via SSH.". Quotes found on the live page: 5 of 5.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Anyone who can use the socket or the API has full control of the host" is Claude's statement (widely documented by Docker, but not in this record). The key-handling advice and the test are Claude's own (proposed, not run).
- Concern: ATT&CK names TLS on 2376 but not client-certificate verification; the scenario states the daemon verifies client certificates, and the test checks it.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

On our Docker hosts, the daemon listens only on its local Unix socket. Admins reach it over SSH, and the one CI server that needs remote access uses the API over TLS on port 2376 with client certificates that the daemon verifies. Port 2375 is closed on every host, and a firewall allows 2376 only from the CI server. Is this a safe way to allow remote access to the Docker API?

### Answer

Yes, as you describe it, this follows ATT&CK's advice for container APIs. ATT&CK's mitigation Limit Access to Resource Over Network (M1035) says to limit communications with the container service to local Unix sockets or remote access via SSH, to disable unauthenticated access to the Docker API on port 2375, and instead to communicate with the Docker API over TLS on port 2376. Your firewall rule applies the mitigation's broader aim: restrict access to network resources to only those users, accounts, or systems with a legitimate business requirement, here one CI server.

Keep it safe:
- Treat anyone who can use the socket or the API as having full control of the host, and keep that group small.
- Protect the CI server's client key like an admin credential, and replace it when people or systems change.
- Recheck which addresses the daemon listens on after upgrades and configuration changes.

Test: from a lab machine that is not the CI server, confirm connections to ports 2375 and 2376 both fail; then confirm the CI server's connection fails without its client certificate and succeeds with it.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: The daemon cannot listen only on a Unix socket and also accept direct TLS connections on port 2376. Choose one design. If CI uses mutual TLS, state which hosts expose the additional listener and that the client verifies the server certificate. [Docker daemon access](https://docs.docker.com/engine/security/protect-access/)
```

---

## 7. cyber-egress-001

**network_security / intermediate / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK M1037 Filter Network Traffic](https://attack.mitre.org/mitigations/M1037)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1037 Filter Network Traffic](https://attack.mitre.org/mitigations/M1037/), pinned v20.1 record, fingerprint ada49194f7df…. Ctrl+F claim 2 on the live page: "Restrict outbound network traffic from public-facing servers to prevent unauthorized connections from initiating communications with attacker-controlled infrastructure.". Quotes found on the live page: 5 of 5.

### Supplemental sources (not part of the quote check)

| Article | Section | Supports | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| [iptables(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables.8.html) | COMMANDS: -P, --policy | -P sets the policy (DROP here) of a built-in chain such as INPUT or OUTPUT | "Set the policy for the built-in (non-user-defined) chain to the given target." | yes |
| [iptables(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables.8.html) | DESCRIPTION | iptables handles IPv4; ip6tables handles IPv6 | "Iptables and ip6tables are used to set up, maintain, and inspect the tables of IPv4 and IPv6 packet filter rules in the Linux kernel." | yes |

- Not backed by a quote (judge this yourself): The reading of each rule (what the conntrack, loopback and port lines allow) is Claude's reading of iptables, supported for -P and IPv4/IPv6 by the man page. Saving rules at boot and logging drops are Claude's own advice. The test is Claude's own (proposed, not run).
- Concern: "secure" is scoped to this host's packet filter with IPv6 off, as the question states. Port 6514 for the log collector is a scenario detail.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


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

Yes, this limits traffic the way ATT&CK recommends for a public-facing server. Both default policies are DROP, so the server answers visitors and SSH from the bastion, and can start connections only to your resolver, package mirror and log collector. ATT&CK's mitigation Filter Network Traffic (M1037) says to restrict outbound network traffic from public-facing servers to prevent unauthorized connections from initiating communications with attacker-controlled infrastructure. It adds that while this may not prevent the initial exploitation, it limits the attacker's ability to verify and control the compromised server post-exploit. Your SSH rule matches its ingress example: limit SSH (port 22) and RDP (port 3389) traffic to specific IP ranges.

Keep it working:
- Save the rules so they load at boot, and check after a reboot that both policies are still DROP.
- These rules cover IPv4 only. If you ever turn IPv6 on, add the same rules with ip6tables first.
- Log dropped outbound packets, so a blocked connection attempt becomes an alert.

Test: on a lab copy, confirm the site, package updates and log shipping still work; then try to connect from the server to an unlisted outside address and confirm it fails.

### Claims to check against the source

1. **Claim:** M1037 is Filter Network Traffic
   **Source says:** "Filter Network Traffic"

2. **Claim:** Restrict outbound traffic from public-facing servers
   **Source says:** "Restrict outbound network traffic from public-facing servers to prevent unauthorized connections from initiating communications with attacker-controlled infrastructure."

3. **Claim:** Limits post-exploit control even if exploitation is not prevented
   **Source says:** "While this may not prevent the initial exploitation, it limits the attacker's ability to verify and control the compromised server post-exploit, reducing the overall impact of the attack."

4. **Claim:** Limit SSH and RDP to specific IP ranges
   **Source says:** "Limit SSH (port 22) and RDP (port 3389) traffic to specific IP ranges."

5. **Claim:** Restrict outbound web traffic to approved destinations
   **Source says:** "Restrict and monitor outbound web traffic (HTTP/HTTPS) from critical servers to only approved destinations."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Limit the destination claim to new outbound connections and explain the separate allowance for established and related traffic. Also correct two operational claims: logging a drop needs an alerting rule to notify the SOC, and IPv6 needs its own policy, including necessary ICMPv6 traffic. [iptables connection states](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html) · [IETF ICMPv6 filtering guidance](https://www.rfc-editor.org/rfc/rfc4890)
```

---

## 8. cyber-tlsinspect-001

**network_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020/), pinned v20.1 record, fingerprint 6bda522d5094…. Ctrl+F claim 2 on the live page: "After inspection, the traffic is re-encrypted and forwarded to its destination.". Quotes found on the live page: 5 of 5.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Teaches them to ignore the very warning that would reveal a real interception" and "the proxy's private key can impersonate any site to your staff" are Claude's reasoning. The test is Claude's own (proposed, not run).
- Concern: ATT&CK gives the reason for excluding financial and healthcare sites as regulatory compliance; the answer keeps that reason and does not call it a security flaw.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

Our new proxy decrypts all outbound HTTPS, including banking and health sites, and re-encrypts it with a self-signed certificate that we have not installed on staff laptops yet, so for now staff are told to click through the browser's certificate warning. Is this a sound way to run TLS inspection?

### Answer

No, two parts of this weaken security instead of improving it. ATT&CK's SSL/TLS Inspection mitigation (M1020) says to use trusted internal or third-party certificates for traffic re-encryption after inspection. A certificate the laptops do not trust makes every site show a warning, and telling staff to click through teaches them to ignore the very warning that would reveal a real interception. ATT&CK also says to avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations.

Fix it before going further:
- Create an internal certificate authority for the proxy and deploy it to managed devices, so normal sites stop showing warnings.
- Tell staff to report certificate warnings, never to click through them.
- Exclude banking, health and other sensitive categories from decryption.
- Combine inspection with your SIEM, as ATT&CK recommends, and protect the proxy's private key, since it can now impersonate any site to your staff.

Test: on a managed lab laptop, confirm a normal site loads through the proxy without a warning and a test banking site is not decrypted; then confirm an unmanaged laptop still shows a warning.

### Claims to check against the source

1. **Claim:** M1020 is SSL/TLS Inspection
   **Source says:** "SSL/TLS Inspection"

2. **Claim:** Traffic is re-encrypted after inspection
   **Source says:** "After inspection, the traffic is re-encrypted and forwarded to its destination."

3. **Claim:** Use trusted certificates for re-encryption
   **Source says:** "Use trusted internal or third-party certificates for traffic re-encryption after inspection."

4. **Claim:** Avoid decrypting financial or healthcare traffic
   **Source says:** "Avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations."

5. **Claim:** Combine inspection with SIEM and NDR
   **Source says:** "Combine SSL/TLS inspection with SIEM and NDR tools to analyze decrypted traffic and generate alerts for suspicious activity."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Add a test that the proxy rejects an invalid upstream certificate. The managed laptop trusting the proxy checks only one side of the connection. For unmanaged clients, specify the expected policy outcome, which could be refusal rather than a clickable warning. [MITRE M1020](https://attack.mitre.org/mitigations/M1020/)
```

---

## 9. cyber-mfa-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1032 Multi-factor Authentication](https://attack.mitre.org/mitigations/M1032)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1032 Multi-factor Authentication](https://attack.mitre.org/mitigations/M1032/), pinned v20.1 record, fingerprint 3901a09a0d00…. Ctrl+F claim 2 on the live page: "Deploy hardware-based token (e.g., YubiKey or FIDO key), which incorporates the target login domain as part of the negotiation protocol, will prevent session cookie theft through proxy methods.". Quotes found on the live page: 8 of 8.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The advice about legacy sign-in paths and the lost-key process is Claude's own. The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

Admins, VPN users and webmail users must sign in with a FIDO2 security key; SMS codes and push approvals are turned off. If the MFA service fails, sign-ins are refused rather than allowed. Registering a new key needs an existing key or an in-person check at the help desk, accounts marked inactive cannot register keys, and the SIEM alerts on new key registrations and repeated MFA failures. Is there a weakness in this MFA setup?

### Answer

No, I don't see a weakness in what you describe; it follows ATT&CK's Multi-factor Authentication mitigation (M1032) closely. ATT&CK says a hardware-based token (e.g., YubiKey or FIDO key), which incorporates the target login domain as part of the negotiation protocol, will prevent session cookie theft through proxy methods, and it recommends replacing simple push or one-click MFA options. It suggests configuring MFA solutions to "fail closed" rather than grant access in case of serious errors, configuring MFA systems to disallow enrolling new devices for inactive accounts, and alerting on suspicious MFA activity such as repeated failed codes or new device registrations. You do all of these.

Keep it strong:
- Make sure no older sign-in path still accepts a password alone, such as a legacy mail protocol or an old VPN profile.
- Keep a tested process for lost keys, since the in-person check is now the step an attacker would target.
- Extend the keys to cloud consoles and code repositories, which ATT&CK also lists.

Test: in a lab tenant, make the MFA service unreachable and confirm a sign-in is refused; then try to register a key for a test account marked inactive and confirm it is blocked and alerted.

### Claims to check against the source

1. **Claim:** M1032 is Multi-factor Authentication
   **Source says:** "Multi-factor Authentication"

2. **Claim:** Hardware tokens bound to the login domain prevent cookie theft through proxies
   **Source says:** "Deploy hardware-based token (e.g., YubiKey or FIDO key), which incorporates the target login domain as part of the negotiation protocol, will prevent session cookie theft through proxy methods."

3. **Claim:** Replace simple push or one-click MFA
   **Source says:** "Implement more secure 2FA/MFA mechanisms in replacement of simple push or one-click 2FA/MFA options."

4. **Claim:** Fail closed
   **Source says:** "consider configuring MFA solutions to "fail closed" rather than grant access in case of serious errors."

5. **Claim:** No new devices for inactive accounts
   **Source says:** "Configure multi-factor authentication systems to disallow enrolling new devices for inactive accounts."

6. **Claim:** Alert on repeated failures and new device registrations
   **Source says:** "Implement alerts for suspicious MFA activities, such as repeated failed codes or new device registrations."

7. **Claim:** MFA for code repositories
   **Source says:** "Use multi-factor authentication for logons to code repositories."

8. **Claim:** MFA for cloud services
   **Source says:** "Use multi-factor authentication on cloud services whenever possible."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Describe FIDO2’s guarantee narrowly: the authentication is bound to the legitimate site, which resists phishing. Avoid a general guarantee about session-cookie theft. The test also expects an alert for a denied enrollment, while the scenario specifies alerts for new registrations. State which event is monitored. [NIST phishing-resistance guidance](https://pages.nist.gov/800-63-4/sp800-63b.html#phishres)
```

---

## 10. cyber-lockout-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1036 Account Use Policies](https://attack.mitre.org/mitigations/M1036)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1036 Account Use Policies](https://attack.mitre.org/mitigations/M1036/), pinned v20.1 record, fingerprint 743abe9ca62a…. Ctrl+F claim 2 on the live page: "Set account lockout policies after a certain number of failed login attempts to prevent passwords from being guessed.". Quotes found on the live page: 6 of 6.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The service-account advice and the "many lockouts at once" alert are Claude's own. The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = problem · yes.


### Question

To stop password guessing, every account in our customer portal and our internal directory, including service accounts, locks after three failed sign-ins and stays locked until an admin unlocks it. Could this policy cause a problem?

### Answer

Yes, it slows guessing, but it also gives anyone an easy way to lock people out. ATT&CK's Account Use Policies mitigation (M1036) says to set account lockout policies after a certain number of failed login attempts to prevent passwords from being guessed, and warns that too strict a policy may create a denial of service condition and render environments un-usable, with all accounts used in the brute force being locked-out. With admin-only unlock, anyone who knows or guesses usernames can lock out customers, staff, or a service account that keeps a system running.

Make it safer:
- ATT&CK's example lockout lasts for a specific time period (e.g., 15 minutes) or requires an administrator; prefer the timed unlock for ordinary accounts.
- Do not let service accounts sign in interactively, and alert on their failures instead of locking them.
- Add the other controls ATT&CK lists: conditional access to block logins from non-compliant devices or outside defined IP ranges, and blocking risky requests from anonymizing services.
- Alert when many accounts lock in a short time; that pattern points to an attack.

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

6. **Claim:** Block risky requests from anonymizing services
   **Source says:** "Consider blocking risky authentication requests, such as those originating from anonymizing services/proxies."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the denial-of-service finding. Replace the blanket advice to exempt service accounts from lockout with a decision based on account type, dependency and available controls. A burst of lockouts warrants investigation and can also come from stale credentials. [Microsoft account lockout guidance](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold)
```

---

## 11. cyber-localadmin-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1026 Privileged Account Management](https://attack.mitre.org/mitigations/M1026)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1026 Privileged Account Management](https://attack.mitre.org/mitigations/M1026/), pinned v20.1 record, fingerprint 9d58ec33a8d7…. Ctrl+F claim 2 on the live page: "Do not put user or admin domain accounts in the local administrator groups across systems unless they are tightly controlled, as this is often equivalent to having a local administrator account with the same password on all systems.". Quotes found on the live page: 6 of 6.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Stealing one technician's credentials on any workstation gives an attacker admin rights on all of them" is Claude's reading of the "equivalent to the same password on all systems" quote. Extending the day-to-day rule from domain admins to workstation admins is Claude's reasoning. The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


### Question

To make support easier, our Help Desk domain group is in the local Administrators group on all 2,000 workstations, and the technicians use those same domain accounts for email and browsing. Is that a risk?

### Answer

Yes, it is a serious risk: stealing one technician's credentials on any workstation gives an attacker admin rights on all of them. ATT&CK's Privileged Account Management mitigation (M1026) says not to put user or admin domain accounts in the local administrator groups across systems unless they are tightly controlled, as this is often equivalent to having a local administrator account with the same password on all systems. Using those accounts for email and browsing makes it worse. ATT&CK says not to allow domain administrator accounts to be used for day-to-day operations that may expose them to potential adversaries on unprivileged systems, and the same reasoning applies to an account that is admin on every workstation.

Fix it:
- Give technicians separate support accounts with admin rights, never used for email or browsing.
- Give each workstation its own random local admin password, managed by a tool such as Microsoft LAPS, which ATT&CK lists.
- Where possible, grant admin rights just in time and for a limited period.
- Audit domain and local accounts and their permission levels routinely, as ATT&CK recommends.

Test: in a lab domain, confirm a technician's everyday account is refused admin rights on a test workstation, and that their separate support account is granted them.

### Claims to check against the source

1. **Claim:** M1026 is Privileged Account Management
   **Source says:** "Privileged Account Management"

2. **Claim:** Domain accounts in local admin groups everywhere is like one shared local admin password
   **Source says:** "Do not put user or admin domain accounts in the local administrator groups across systems unless they are tightly controlled, as this is often equivalent to having a local administrator account with the same password on all systems."

3. **Claim:** No day-to-day use of domain admin accounts
   **Source says:** "Do not allow domain administrator accounts to be used for day-to-day operations that may expose them to potential adversaries on unprivileged systems."

4. **Claim:** Microsoft LAPS for local admin passwords
   **Source says:** "Microsoft LAPS (Local Admin Password Solution)"

5. **Claim:** Time-limited elevated permissions
   **Source says:** "Deploy JIT solutions like Azure Privileged Identity Management (PIM) or configure ephemeral roles in AWS and GCP to grant time-limited elevated permissions."

6. **Claim:** Audit accounts and permission levels routinely
   **Source says:** "Audit domain and local accounts as well as their permission levels routinely"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Explicitly remove the Help Desk group’s standing admin rights across all 2,000 machines. Separate support accounts still have the same reach if they inherit that grant. LAPS rotates local account passwords. Add a test that support access is denied on an out-of-scope workstation. [MITRE M1026](https://attack.mitre.org/mitigations/M1026/) · [Microsoft LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview)
```

---

## 12. cyber-adlogon-001

**identity_security / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015/), pinned v20.1 record, fingerprint 308069994d2c…. Ctrl+F claim 2 on the live page: "Configure group policies to restrict interactive logons (e.g., direct physical or RDP logons) for service accounts or privileged accounts that do not require such access.". Quotes found on the live page: 6 of 6.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Directory sync or backup tools may request replication permissions" and "Protected Users restrictions can break older sign-in methods" are Claude's statements, not in this record (check against Microsoft documentation). The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

In our Active Directory, group policy denies interactive and RDP logon to all service accounts, and on domain controllers only domain admins may use RDP. Domain admins have separate admin accounts that are members of Protected Users, legacy authentication is disabled, and we have checked who holds the Replicating Directory Changes permissions and removed everyone who does not need them. Have we missed anything important in these settings?

### Answer

No, for the settings you list I don't see an important omission; each matches ATT&CK's Active Directory Configuration mitigation (M1015). It says to configure group policies to restrict interactive logons (e.g., direct physical or RDP logons) for service accounts or privileged accounts that do not require such access, and on sensitive servers such as domain controllers to restrict RDP access to administrative accounts only. It suggests adding users to the "Protected Users" group, which can help limit the caching of users' plaintext credentials, disabling legacy authentication, which does not support MFA, and managing the access control list for "Replicating Directory Changes" and other permissions associated with domain controller replication.

Keep it that way:
- Recheck the replication permissions after installing directory sync or backup tools, which may request them.
- Test applications before moving more accounts into Protected Users, since its restrictions can break older sign-in methods.
- Apply the same policy to every new service account as it is created.

Test: in a lab domain, try an RDP logon to a domain controller with a test service account and with a normal test user, and confirm both are denied; then confirm a test domain admin account can connect.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Clarify which replication rights were reviewed before concluding there is no important omission. Microsoft distinguishes Replicating Directory Changes from Replicating Directory Changes All. The proposed RDP test verifies a different control. [Microsoft AD connector permissions](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-configure-ad-ds-connector-account)
```

---

## 13. cyber-kerberosaes-001

**cryptography / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1041 Encrypt Sensitive Information](https://attack.mitre.org/mitigations/M1041)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1041 Encrypt Sensitive Information](https://attack.mitre.org/mitigations/M1041/), pinned v20.1 record, fingerprint 7b572d389590…. Ctrl+F claim 2 on the live page: "Enable AES Kerberos encryption (or another stronger encryption algorithm), rather than RC4, where possible.". Quotes found on the live page: 4 of 4.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Stronger ticket encryption does not make a weak password strong" is Claude's statement (ATT&CK's Password Policies mitigation M1027 covers service account password length, but that is a different record). The fallback advice and the test are Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

We set all our Kerberos service accounts to AES-only encryption types and, after testing our applications, disabled RC4 for Kerberos across the domain. Our SNMP-managed network devices use SNMPv3 with authPriv, and SNMPv1 and v2c are turned off. Is this a sound use of encryption for these two protocols?

### Answer

Yes, for these two protocols you have chosen the options ATT&CK's Encrypt Sensitive Information mitigation (M1041) recommends. For Kerberos it says to enable AES Kerberos encryption (or another stronger encryption algorithm), rather than RC4, where possible, which you did after testing your applications. For SNMP it says to configure SNMPv3 to use the highest level of security (authPriv) available, and you have turned off the older versions. The mitigation's goal is to protect sensitive information at rest, in transit, and during processing by using strong encryption algorithms.

Keep it that way:
- Service account passwords still need to be long and random. Stronger ticket encryption does not make a weak password strong.
- Look for devices or old applications that fall back to RC4 or to older SNMP versions after updates or replacements.
- Repeat the check whenever you add service accounts or network devices.

Test: in a lab domain, request a service ticket for a test service account and confirm it is AES-encrypted; then send a lab device an SNMPv2c query and confirm it gets no answer.

### Claims to check against the source

1. **Claim:** M1041 is Encrypt Sensitive Information
   **Source says:** "Encrypt Sensitive Information"

2. **Claim:** AES rather than RC4 for Kerberos
   **Source says:** "Enable AES Kerberos encryption (or another stronger encryption algorithm), rather than RC4, where possible."

3. **Claim:** SNMPv3 with authPriv
   **Source says:** "Configure SNMPv3 to use the highest level of security (authPriv) available."

4. **Claim:** Strong encryption at rest, in transit and during processing
   **Source says:** "Protect sensitive information at rest, in transit, and during processing by using strong encryption algorithms."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: authPriv specifies authentication and privacy. Name the SNMP algorithms in use before judging their strength. Add a successful authenticated, encrypted SNMPv3 query alongside the rejected v2c query, so an unreachable device cannot accidentally pass the test. [IETF SNMP architecture](https://www.rfc-editor.org/rfc/rfc3411) · [MITRE M1041](https://attack.mitre.org/mitigations/M1041/)
```

---

## 14. cyber-devicepass-001

**cryptography / beginner / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1043 Credential Access Protection](https://attack.mitre.org/mitigations/M1043)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1043 Credential Access Protection](https://attack.mitre.org/mitigations/M1043/), pinned v20.1 record, fingerprint 55cdd706e008…. Ctrl+F claim 2 on the live page: "Some embedded network devices are capable of storing passwords for local accounts in either plain-text or encrypted formats.". Quotes found on the live page: 4 of 4.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Every backup and every copy pasted into a ticket has them" and the advice to change passwords, restrict the configuration server and use central authentication are Claude's own. The test is Claude's own (proposed, not run).
- Concern: Some vendors' "encrypted" password formats are weak (reversible). The answer says "the strongest password storage the vendor offers" and does not name a format; check the vendor guide.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.


### Question

Our switches store their local admin passwords in plain text in the configuration file. Only network admins can view the configuration, and nightly backups of it go to our configuration server. Is that acceptable?

### Answer

No, plain-text passwords in a configuration spread further than the device: every backup, every copy pasted into a ticket and everyone who can read those copies has them. ATT&CK's Credential Access Protection mitigation (M1043) notes that some embedded network devices are capable of storing passwords for local accounts in either plain-text or encrypted formats, and says to ensure that, where available, local passwords are always encrypted, per vendor recommendations. The mitigation exists to prevent adversaries from obtaining credentials, such as passwords, hashes, tokens, or keys, and your nightly backups are one more place to obtain them.

Fix it:
- Turn on the strongest password storage the vendor offers for local accounts, following its hardening guide.
- Change the local passwords afterwards, since the old ones are already in past backups.
- Restrict and audit access to the configuration server and its backups.
- Where the switches support it, use central authentication for daily admin work and keep local accounts for emergencies.

Test: after the change, view the running configuration and a fresh backup of a lab switch, and confirm no password appears in readable form.

### Claims to check against the source

1. **Claim:** M1043 is Credential Access Protection
   **Source says:** "Credential Access Protection"

2. **Claim:** Devices may store local passwords in plain text or encrypted
   **Source says:** "Some embedded network devices are capable of storing passwords for local accounts in either plain-text or encrypted formats."

3. **Claim:** Always encrypt local passwords where available
   **Source says:** "Ensure that, where available, local passwords are always encrypted, per vendor recommendations."

4. **Claim:** Goal: prevent adversaries from obtaining credentials
   **Source says:** "Credential Access Protection focuses on implementing measures to prevent adversaries from obtaining credentials, such as passwords, hashes, tokens, or keys, that could be used for unauthorized access."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The answer addresses both the plaintext device configuration and its historical backups. Rotating the exposed credentials matters because changing the current storage format cannot protect old copies. [MITRE M1043](https://attack.mitre.org/mitigations/M1043/)
```

---

## 15. cyber-oobcomms-001

**incident_response / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1060 Out-of-Band Communications Channel](https://attack.mitre.org/mitigations/M1060)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1060 Out-of-Band Communications Channel](https://attack.mitre.org/mitigations/M1060/), pinned v20.1 record, fingerprint 9ab2fcb459e6…. Ctrl+F claim 2 on the live page: "Out-of-band communication refers to using an alternative, separate communication path that is not dependent on the potentially compromised primary network infrastructure.". Quotes found on the live page: 5 of 5.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): The three "keep it ready" points are Claude's own. The exercise is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.


### Question

Our incident response plan says that during a suspected breach the response team moves to a separate end-to-end encrypted messaging group, on phones and accounts that do not depend on our corporate network or directory, and holds calls on a conference bridge hosted outside our network. During an incident, any password reset or payment change requested by email is confirmed by phone, using a number from our own records rather than one in the email. Is there a gap in this plan?

### Answer

No, this matches both points ATT&CK's Out-of-Band Communications Channel mitigation (M1060) makes. ATT&CK describes out-of-band communication as using an alternative, separate communication path that is not dependent on the potentially compromised primary network infrastructure, and says to create plans for leveraging a secure out-of-band communications channel, rather than existing in-network chat applications, in case of a security incident. It also says to use secure out-of-band authentication methods to verify the authenticity of critical actions initiated via email, such as password resets, financial transactions, or access requests, which your call-back rule does.

Keep it ready:
- Set up the group and the bridge before any incident, with every responder already enrolled, and keep the member list current.
- Keep an offline copy of the plan and the contact numbers, since your file server may be unavailable.
- Practice the switch in exercises, so people know when to move.

Test: in a tabletop exercise, announce that corporate chat and email are compromised, and time how long it takes the team to regroup on the separate channel.

### Claims to check against the source

1. **Claim:** M1060 is Out-of-Band Communications Channel
   **Source says:** "Out-of-Band Communications Channel"

2. **Claim:** A separate path not dependent on the primary network
   **Source says:** "Out-of-band communication refers to using an alternative, separate communication path that is not dependent on the potentially compromised primary network infrastructure."

3. **Claim:** Plan an out-of-band channel instead of in-network chat
   **Source says:** "Create plans for leveraging a secure out-of-band communications channel, rather than existing in-network chat applications, in case of a security incident."

4. **Claim:** Verify critical email requests out of band
   **Source says:** "Use secure out-of-band authentication methods to verify the authenticity of critical actions initiated via email, such as password resets, financial transactions, or access requests."

5. **Claim:** Policies for out-of-band channels during incidents
   **Source says:** "Develop and enforce security policies that include the use of out-of-band communication channels for critical communications during a security incident."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: The independent accounts, phones and known-number callback are sound. External hosting alone leaves participation in the conference bridge unspecified. Add an independent way to authenticate callers and test who can join during a corporate identity outage. [MITRE M1060](https://attack.mitre.org/mitigations/M1060/) · [CISA conferencing guidance](https://www.cisa.gov/sites/default/files/publications/CISA_Guidance_for_Securing_Video_Conferencing_S508C.pdf)
```

---

## 16. cyber-logforward-001

**incident_response / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK M1029 Remote Data Storage](https://attack.mitre.org/mitigations/M1029)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1029 Remote Data Storage](https://attack.mitre.org/mitigations/M1029/), pinned v20.1 record, fingerprint 9a0e77a56c5c…. Ctrl+F claim 2 on the live page: "Automatically forward events to a log server or data repository to prevent conditions in which the adversary can locate and manipulate data on the local system.". Quotes found on the live page: 7 of 7.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "One stolen server account cannot erase both copies" is Claude's reasoning. The three "keep it working" points and the test are Claude's own (proposed, not run).
- Concern: This ATT&CK record's example Linux command (`sudo auditd | tee /var/log/audit/audit.log | nc <remote-log-server> 514`) does not look like a working way to forward audit logs (Claude's reading: auditd runs as a daemon and does not write events to standard output, and nc sends them unencrypted). The answer does not use or repeat it.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

Every server forwards its audit and system logs to our central SIEM within seconds over TLS, and our IDS sensors forward their alerts the same way. Server admins have no rights on the SIEM. Our backups go to cloud storage with object lock, so nobody can change or delete them during the retention period. Is this a sound way to keep logs and backups out of an intruder's reach?

### Answer

Yes, as described this follows ATT&CK's Remote Data Storage mitigation (M1029). ATT&CK says to automatically forward events to a log server or data repository to prevent conditions in which the adversary can locate and manipulate data on the local system, and, when possible, to minimize time delay on event reporting to avoid prolonged storage on the local system; forwarding within seconds does that. It also advises forwarding IDS/IPS logs to a remote security information system, enabling immutable storage settings for backups to prevent adversaries from modifying or deleting data, with AWS S3 Object Lock as its example, and storing backups off system. Keeping server admins off the SIEM means one stolen server account cannot erase both copies.

Keep it working:
- Alert when a server stops sending logs, since stopping the forwarder is the easiest way to hide.
- Protect the accounts that manage the SIEM and the retention settings as carefully as the data itself.
- Restore a backup regularly; an untested backup may not be usable.

Test: on a lab server, stop the log forwarder and confirm the SIEM alerts within your target time; then try to delete a locked test backup and confirm the storage refuses.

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

7. **Claim:** Backups stored off system
   **Source says:** "Ensure backups are stored off system and is protected from common methods adversaries may use to gain access and manipulate backups."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Use the correction already made in batch 3. With S3 Object Lock, a delete request without a version ID can succeed by adding a delete marker. Verify that the specific retained version survives and can be restored. The response code alone gives the wrong pass/fail criterion. [AWS Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
```

---

## 17. cyber-cipin-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013/), pinned v20.1 record, fingerprint 11d6411cf6d0…. Ctrl+F claim 2 on the live page: "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build.". Quotes found on the live page: 4 of 4.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "A tag can be moved by its owner to different code", the pip reading of `--upgrade` with unversioned names, and "ideally with hashes" are Claude's statements (not in this record). The test is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.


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

Yes, the build trusts whatever is newest at the moment it runs, for both your Python packages and your actions. ATT&CK's Application Developer Guidance mitigation (M1013) says that, where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build, and that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. Here, `pip install --upgrade` with unversioned names pulls the latest release of every package, `@main` runs whatever is on that branch today, and `@v4` is a tag, which its owner can move to different code. A malicious or broken release would go straight into `make release`.

Fix it:
- Pin every package to an exact version, ideally with hashes, and update them through reviewed changes.
- Pin each action to a full commit hash, with the version in a comment for readability.
- Be cautious when selecting third-party libraries and actions, as ATT&CK advises, and remove those you do not need.

Test: run the pinned build twice on a lab runner and confirm the logs show identical package versions and action commits; then confirm that changing a pinned version requires a reviewed pull request.

### Claims to check against the source

1. **Claim:** M1013 is Application Developer Guidance
   **Source says:** "Application Developer Guidance"

2. **Claim:** Lock dependencies to specific versions
   **Source says:** "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build."

3. **Claim:** Pin GitHub Actions to a commit hash
   **Source says:** "GitHub Actions may be pinned to a specific commit hash rather than a tag or branch."

4. **Claim:** Be cautious with third-party libraries
   **Source says:** "Application developers should be cautious when selecting third-party libraries to integrate into their application."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: pip selects versions compatible with the requirements, interpreter and resolver constraints. “Latest release of every package” is too strong. Include transitive dependencies in the lock, retain full commit SHAs for actions, and verify installed versions against the lock. [pip install](https://pip.pypa.io/en/stable/cli/pip_install/) · [GitHub Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use)
```

---

## 18. cyber-secdefaults-001

**vulnerability_analysis / beginner / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK M1054 Software Configuration](https://attack.mitre.org/mitigations/M1054)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1054 Software Configuration](https://attack.mitre.org/mitigations/M1054/), pinned v20.1 record, fingerprint 9946f0bf0c45…. Ctrl+F claim 2 on the live page: "Review the software documentation to identify recommended security configurations.". Quotes found on the live page: 7 of 7.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "A default can suit the vendor's typical customer and still be wrong for you" is Claude's statement. The staging check is a proposed step (not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.


### Question

We are installing a new database product. The vendor says it is 'secure by default', so we plan to deploy it to production with its default settings. Will we need to change any settings?

### Answer

I can't say yet, because "secure by default" is the vendor's claim and nobody has compared the defaults with your own requirements. ATT&CK's Software Configuration mitigation (M1054) starts with exactly that check: review the software documentation to identify recommended security configurations, and compare default settings against organizational policies and compliance requirements. A default can suit the vendor's typical customer and still be wrong for you.

What I would need to know, following what ATT&CK says to check:
- Who can sign in and with which rights, since ATT&CK says to enforce least privilege principles for all roles and accounts interacting with the software.
- Whether authentication failures and configuration changes are recorded and sent to your SIEM.
- Which features are on that you do not use, such as debugging interfaces or deprecated APIs, so they can be turned off.
- How the product will be patched.

Test: install it in a staging environment first, as ATT&CK recommends, check it against your configuration checklist or a security benchmark, and decide from the results which defaults can stay.

### Claims to check against the source

1. **Claim:** M1054 is Software Configuration
   **Source says:** "Software Configuration"

2. **Claim:** Review documentation for recommended security configurations
   **Source says:** "Review the software documentation to identify recommended security configurations."

3. **Claim:** Compare defaults against policies
   **Source says:** "Compare default settings against organizational policies and compliance requirements."

4. **Claim:** Least privilege for all roles and accounts
   **Source says:** "Enforce least privilege principles for all roles and accounts interacting with the software."

5. **Claim:** Log authentication failures and configuration changes
   **Source says:** "Configure detailed logging for key application events such as authentication failures, configuration changes, or unusual activity."

6. **Claim:** Turn off unused features
   **Source says:** "Turn off unused functionality or components that could introduce vulnerabilities, such as debugging interfaces or deprecated APIs."

7. **Claim:** Staging before production
   **Source says:** "Perform configuration changes in a staging environment before applying them in production."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The vendor’s claim supplies too little evidence to decide which settings this organization must change. The staging comparison with actual access, logging and patching requirements supports not enough info. [MITRE M1054](https://attack.mitre.org/mitigations/M1054/)
```

---

## 19. cyber-threatintel-001

**incident_response / beginner / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK M1019 Threat Intelligence Program](https://attack.mitre.org/mitigations/M1019)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1019 Threat Intelligence Program](https://attack.mitre.org/mitigations/M1019/), pinned v20.1 record, fingerprint 0e3154ea1e3d…. Ctrl+F claim 2 on the live page: "A Threat Intelligence Program enables organizations to proactively identify, analyze, and act on cyber threats". Quotes found on the live page: 7 of 7.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "A program is people and decisions built around the data" is Claude's summary of the measures listed. The trace-three-matches check is Claude's own (proposed, not run).
- Concern: none.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = safe · —.


### Question

We pay for a commercial threat feed and it is connected to our SIEM. Does that mean we have a working threat intelligence program?

### Answer

From this alone I can't tell; a connected feed is one input, and ATT&CK's Threat Intelligence Program mitigation (M1019) describes a program as people and decisions built around the data. It says a program enables organizations to proactively identify, analyze, and act on cyber threats, and lists measures such as forming a dedicated team or assigning responsibility to existing security personnel, focusing intelligence gathering on threats to the organization's critical assets, and prioritizing defensive measures, such as patching vulnerabilities or deploying IOCs, based on analyzed threats. Your feed covers one listed step: integrating threat intelligence with SIEMs to correlate IOCs with internal events.

To answer, I would need to know:
- Who reviews the matches and decides what to do about them.
- Which assets and threats the program is meant to cover.
- Whether its findings ever change your patching or detection priorities.
- Whether you regularly assess the program's effectiveness, as ATT&CK suggests.

Test: pick the last three feed matches in the SIEM and trace what happened to each. If nobody looked at them or nothing changed, you have a feed but not yet a program.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: To preserve the intended uncertain label, ask “Do we have a working threat intelligence program?” The current wording asks whether a connected feed establishes that conclusion. Also allow a documented decision to take no action on an irrelevant match. Three such decisions can be evidence that the program works. [MITRE M1019](https://attack.mitre.org/mitigations/M1019/)
```

---

## 20. cyber-secureboot-001

**malware_defense / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1046 Boot Integrity](https://attack.mitre.org/mitigations/M1046)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated draft (Claude, 2026-11-29), pending your review.
- Primary source: [MITRE ATT&CK M1046 Boot Integrity](https://attack.mitre.org/mitigations/M1046/), pinned v20.1 record, fingerprint 058a653f2e62…. Ctrl+F claim 2 on the live page: "Enable UEFI Secure Boot on all systems and configure it to allow only signed bootloaders and operating systems.". Quotes found on the live page: 6 of 6.

- Supplemental sources: none; every claim in the answer that comes from a source is from the ATT&CK record.

- Not backed by a quote (judge this yourself): "Secure Boot checks software only while the system starts" and the advice on key lists and remote management are Claude's statements. The test is Claude's own (proposed, not run).
- Concern: "secure" is scoped to the boot chain; it does not judge malware defenses after boot, which the answer points to separately.
- Test in the answer: a suggestion; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.


### Question

All our laptops and servers have UEFI Secure Boot turned on and accept only signed bootloaders and operating systems. Firmware settings are protected by a password that only IT holds, every machine uses TPM-based attestation that reports to our management server and alerts us if the firmware, bootloader or OS changes, and we install the vendors' firmware updates. Is this a solid defense against boot-level malware?

### Answer

Yes, this covers the boot protections ATT&CK's Boot Integrity mitigation (M1046) describes. It says to enable UEFI Secure Boot on all systems and configure it to allow only signed bootloaders and operating systems, to configure systems to use TPM-based attestation for boot integrity, ensuring that any modification to the firmware, bootloader, or OS is detected, and to protect BIOS/UEFI settings with a strong password and limit physical access to devices. Its example is an attacker with physical access who attempts to disable Secure Boot; the password prevents that change.

Keep it working:
- Add runtime integrity monitoring, which ATT&CK lists separately, because Secure Boot checks software only while the system starts.
- Keep the firmware's lists of trusted and revoked signing keys current when vendors publish updates.
- Restrict who can change Secure Boot keys or turn Secure Boot off through remote management tools.

Test: on a lab machine, try to boot an unsigned test bootloader and confirm it is refused; then change a firmware setting on a lab server and confirm the attestation alert arrives.

### Claims to check against the source

1. **Claim:** M1046 is Boot Integrity
   **Source says:** "Boot Integrity"

2. **Claim:** Secure Boot with only signed bootloaders and operating systems
   **Source says:** "Enable UEFI Secure Boot on all systems and configure it to allow only signed bootloaders and operating systems."

3. **Claim:** TPM-based attestation detects changes
   **Source says:** "Configure systems to use TPM-based attestation for boot integrity, ensuring that any modification to the firmware, bootloader, or OS is detected."

4. **Claim:** Firmware settings password and physical access
   **Source says:** "Protect BIOS/UEFI settings with a strong password and limit physical access to devices."

5. **Claim:** Password stops an attempt to disable Secure Boot
   **Source says:** "An attacker with physical access attempts to disable Secure Boot or modify the boot sequence. The password prevents unauthorized changes."

6. **Claim:** Runtime integrity monitoring after boot
   **Source says:** "Deploy solutions to verify the integrity of critical files and processes after boot."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Distinguish Secure Boot enforcement from TPM measurements and the management server’s alert policy. Choose a specific change the platform measures and the policy flags. An arbitrary firmware setting change is an unreliable test. [Microsoft Secure Boot and Measured Boot](https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/secure-the-windows-10-boot-process)
```
