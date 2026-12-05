# Review sheet: batch5_attack_mitigations_fixes_r2.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 5, revision 2, 2026-12-02)

- These are **AI-generated revisions (Claude), pending your review**, of 9 rows of revision 1, made from the instructions you pasted on 2026-12-02. Your instruction for each row is copied below word for word.
- Earlier versions are preserved: originals in `batch5_attack_mitigations.jsonl`, revision 1 in `batch5_attack_mitigations_fixes.jsonl`. Ids are unchanged.
- Not in this sheet: the 6 revision-1 rows Codex recommends approving (AI feedback, noted in `batch5_attack_mitigations_fixes_review.md`; your decision and scores still needed), and the 5 original rows you approved (scores still needed in `batch5_attack_mitigations_review.md`).
- **ATT&CK quotes:** 44 of 44 word for word in the pinned v20.1 records, and 44 of 44 on the live MITRE pages.
- **Supplemental sources:** 30 of 30 Ctrl+F texts found on copies downloaded on 2026-11-29 and 2026-12-02, from 16 pages (updated 2026-12-02 after the dockerapi evidence correction). They are not part of the one-document quote check.
- **Tests in the answers are proposed.** Claude did not run any of them.
- **Labels:** no label changes in this revision. One wording deviation: row `cyber-cipin-001` opens "Yes, unversioned ..." instead of "Yes. Unversioned ...", because the project checker fails a first sentence that is only "Yes." (`bare_opening`).

## 1. cyber-dockerapi-001

**network_security / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1035 Limit Access to Resource Over Network](https://attack.mitre.org/mitigations/M1035)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score for it was 5/4/5 (accuracy / evidence / clarity) while this sheet's evidence note wrongly said Docker did not document host-root access. After the evidence correction below, Codex's latest score is 5/5/5. The answer is unchanged (still revision 2). **Your decision and your own scores are still needed in the box below.**
- **Evidence correction (2026-12-02):** the earlier note said Docker's documentation does not support the host-access warning. It does, for the setup Docker describes: the claims table now cites Docker's certificate warning and rootless mode. The answer is unchanged.
- Your instruction (pasted 2026-12-02): Replace “an ordinary host has no TCP listener” with “the Docker daemon exposes no TCP API listener on an ordinary host.” Administrators still reach the host over SSH. Have the test verify that an unauthorized machine cannot reach the Docker TCP API. Either a firewall drop or a refusal satisfies that check. [Docker daemon access](https://docs.docker.com/engine/security/protect-access/)
- What changed: "An ordinary host has no TCP listener" is now "the Docker daemon exposes no TCP API listener on an ordinary host" (question and answer); administrators still reach those hosts over SSH. The test now checks that an unauthorized machine cannot reach the Docker TCP API on either kind of host, and accepts a firewall drop or a refusal. The firewall-scope sentence was dropped to make room.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: changed from revision 1.
- Primary source: [MITRE ATT&CK M1035 Limit Access to Resource Over Network](https://attack.mitre.org/mitigations/M1035/), pinned v20.1 record 66558e32ec1a…; quotes on the live page: 4 of 4.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Docker's default is a non-networked Unix socket (no TCP API listener) | [Protect the Docker daemon socket (Docker docs)](https://docs.docker.com/engine/security/protect-access/), Protect the Docker daemon socket (introduction) | "By default, Docker runs through a non-networked UNIX socket." | yes |
| documented | Daemon with tlsverify accepts only clients with a CA-signed certificate | [Protect the Docker daemon socket (Docker docs)](https://docs.docker.com/engine/security/protect-access/), Use TLS (HTTPS) to protect the Docker daemon socket | "In the daemon mode, it only allows connections from clients authenticated by a certificate signed by that CA." | yes |
| documented | Client with tlsverify connects only to servers with a CA-signed certificate | [Protect the Docker daemon socket (Docker docs)](https://docs.docker.com/engine/security/protect-access/), Use TLS (HTTPS) to protect the Docker daemon socket | "In the client mode, it only connects to servers with a certificate signed by that CA." | yes |
| documented | For a standard rootful Docker daemon with unrestricted API access, anyone holding the authorized client keys can obtain root access to the host. | [Protect the Docker daemon socket (Docker docs)](https://docs.docker.com/engine/security/protect-access/), Use TLS (HTTPS) to protect the Docker daemon socket: warning | "giving them root access to the machine hosting the daemon" | yes |
| documented | Docker's rootless mode runs the daemon as a non-root user. | [Rootless mode (Docker docs)](https://docs.docker.com/engine/security/rootless/), Rootless mode (page title) | "as a non-root user" | yes |
| proposed test (not run) | A non-CI lab machine cannot reach the Docker TCP API on a build host or an ordinary host (drop or refusal both pass); CI fails without its client certificate and against a wrong-CA server certificate, and succeeds when both are correct. | — | — | — |

- Concern: "secure" is scoped to API access as described; it does not judge what the CI jobs themselves run.
- Test in the answer: proposed; Claude did not run it.


### Question

On most of our Docker hosts, the Docker daemon listens only on its local Unix socket and exposes no TCP API listener; administrators reach those hosts over SSH. Our two build hosts, which the CI server drives, also expose the Docker API on TCP port 2376 with TLS: the daemon accepts only clients with a certificate signed by our CA, and the CI client verifies the daemon's server certificate against the same CA. No host listens on port 2375, and a firewall allows 2376 on the build hosts only from the CI server. Is this a safe way to allow remote access to the Docker API?

### Answer

Yes, each host uses one clear design, and both follow ATT&CK's advice for container APIs. ATT&CK's mitigation Limit Access to Resource Over Network (M1035) says to limit communications with the container service to local Unix sockets or remote access via SSH, to disable unauthenticated access to the Docker API on port 2375, and instead to communicate with the Docker API over TLS on port 2376. On ordinary hosts the Docker daemon exposes no TCP API listener, which is Docker's default: Docker runs through a non-networked UNIX socket. On the build hosts, Docker's guide describes your TLS setup: in the daemon mode it only allows connections from clients authenticated by a certificate signed by that CA, and in the client mode it only connects to servers with a certificate signed by that CA.

Keep it safe:
- Treat anyone who can use the socket or the API as having full control of the host, and keep that group small.
- Protect the CI server's client key like an admin credential.
- Recheck which addresses each daemon listens on after upgrades and configuration changes.

Test: from a lab machine that is not the CI server, confirm it cannot reach the Docker TCP API on a build host or on an ordinary host; a firewall drop and a refused connection both pass. Then confirm the CI connection fails without its client certificate, fails against a server certificate from another CA, and succeeds when both are correct.

### Claims to check against the source

1. **Claim:** M1035 is Limit Access to Resource Over Network
   **Source says:** "Limit Access to Resource Over Network"

2. **Claim:** Local Unix sockets or SSH for the container service
   **Source says:** "Limit communications with the container service to local Unix sockets or remote access via SSH."

3. **Claim:** Disable unauthenticated access on port 2375
   **Source says:** "Require secure port access to communicate with the APIs over TLS by disabling unauthenticated access to the Docker API on port 2375."

4. **Claim:** Use TLS on port 2376
   **Source says:** "Instead, communicate with the Docker API over TLS on port 2376."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The test checks Docker API reachability while allowing SSH administration. The corrected evidence supports the host-root warning for unrestricted access to a rootful daemon.
```

---

## 2. cyber-egress-001

**network_security / intermediate / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK M1037 Filter Network Traffic](https://attack.mitre.org/mitigations/M1037)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score: 5/5/5 (accuracy / evidence / clarity); still 5/5/5 in Codex's latest review. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): Correct the firewall explanation. Any IPv4 source can reach TCP 443. Only the bastion can reach TCP 22. Identify the three permitted destinations for new outbound traffic on external interfaces. Explain the separate loopback and established/related allowances. Describe 443 as a permitted TCP port because the rule does not inspect the application protocol. [iptables extensions and connection states](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html)
- What changed: The firewall explanation is corrected: any IPv4 source may reach TCP 443, only the bastion may reach TCP 22; the three permitted destinations for new outbound traffic are named with their ports; loopback and ESTABLISHED,RELATED are explained as separate allowances; 443 is described as a permitted TCP port, since the rule does not inspect the protocol. The "post-exploit" ATT&CK sentence is not used; the "approved web destinations" ATT&CK fact was dropped because the answer no longer cites it.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: unchanged from revision 1.
- Primary source: [MITRE ATT&CK M1037 Filter Network Traffic](https://attack.mitre.org/mitigations/M1037/), pinned v20.1 record ada49194f7df…; quotes on the live page: 3 of 3.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | NEW: a packet that starts a new connection | [iptables-extensions(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), conntrack, --ctstate: NEW | "The packet has started a new connection or otherwise associated with a connection which has not seen packets in both directions." | yes |
| documented | ESTABLISHED: a packet of a connection that has seen packets both ways | [iptables-extensions(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), conntrack, --ctstate: ESTABLISHED | "The packet is associated with a connection which has seen packets in both directions." | yes |
| documented | RELATED: associated with an existing connection, such as an ICMP error | [iptables-extensions(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), conntrack, --ctstate: RELATED | "The packet is starting a new connection, but is associated with an existing connection, such as an FTP data transfer or an ICMP error." | yes |
| documented | --dport matches a destination port (no protocol inspection) | [iptables-extensions(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables-extensions.8.html), tcp: --destination-port, --dport | "Destination port or port range specification." | yes |
| documented | -i names the interface a packet arrived on (the loopback INPUT line) | [iptables(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables.8.html), PARAMETERS: -i, --in-interface | "Name of an interface via which a packet was received" | yes |
| documented | -o names the interface a packet leaves by (the loopback OUTPUT line) | [iptables(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables.8.html), PARAMETERS: -o, --out-interface | "Name of an interface via which a packet is going to be sent" | yes |
| documented | -P sets the policy of a built-in chain | [iptables(8) (Linux man-pages, man7.org)](https://man7.org/linux/man-pages/man8/iptables.8.html), COMMANDS: -P, --policy | "Set the policy for the built-in (non-user-defined) chain to the given target." | yes |
| documented | ICMPv6 is essential to IPv6 | [RFC 4890, Recommendations for Filtering ICMPv6 Messages in Firewalls](https://www.rfc-editor.org/rfc/rfc4890), Abstract | "ICMPv6 is essential to the functioning of IPv6" | yes |
| analyst judgment | Any IPv4 source may reach TCP 443 because that rule has no -s (source) match; only 192.0.2.10 may reach TCP 22. | — | — | — |
| analyst judgment | "lo" is the loopback interface; a log entry needs a SIEM alert rule before the SOC is notified. | — | — | — |
| proposed test (not run) | Site, updates and log shipping work; a new connection to an unlisted address fails and the SOC alert arrives. | — | — | — |

- Concern: "secure" is scoped to this host's IPv4 packet filter with IPv6 off, as the question states.
- Test in the answer: proposed; Claude did not run it.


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

Yes, this limits traffic the way ATT&CK recommends for a public-facing server. Both default policies are DROP. For new inbound connections, any IPv4 source may reach TCP port 443, and only the bastion may reach TCP port 22. New outbound connections through the network interfaces may go only to the resolver (port 53, UDP and TCP), the package mirror (TCP 443) and the log collector (TCP 6514). The rules match ports, not application protocols, so 443 is a permitted TCP port, not proof that the traffic is HTTPS. Two allowances are separate: the loopback lines let the server talk to itself, and the ESTABLISHED,RELATED lines pass packets of connections already allowed, such as replies, or related to them, such as an ICMP error. ATT&CK's Filter Network Traffic mitigation (M1037) says to restrict outbound network traffic from public-facing servers and to limit SSH (port 22) and RDP (port 3389) traffic to specific IP ranges.

Keep it working:
- Save the rules so they load at boot, and check after a reboot that both policies are still DROP.
- Log dropped outbound packets and add a SIEM alert rule for them.
- These rules cover IPv4 only. Before turning IPv6 on, give it its own ip6tables policy, including the ICMPv6 that RFC 4890 calls essential to the functioning of IPv6.

Test: on a lab copy, confirm the site, updates and log shipping work; then confirm a new connection to an unlisted outside address fails and the SOC alert arrives.

### Claims to check against the source

1. **Claim:** M1037 is Filter Network Traffic
   **Source says:** "Filter Network Traffic"

2. **Claim:** Restrict outbound traffic from public-facing servers
   **Source says:** "Restrict outbound network traffic from public-facing servers to prevent unauthorized connections from initiating communications with attacker-controlled infrastructure."

3. **Claim:** Limit SSH and RDP to specific IP ranges
   **Source says:** "Limit SSH (port 22) and RDP (port 3389) traffic to specific IP ranges."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The explanation matches the IPv4 rules for public TCP 443, bastion-only SSH, the three outbound destinations, loopback and connection tracking.
```

---

## 3. cyber-tlsinspect-001

**network_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score: 5/5/5 (accuracy / evidence / clarity); still 5/5/5 in Codex's latest review. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): Replace “every site shows a warning” with “inspected connections fail certificate validation on clients that do not trust the inspection CA.” Some clients block the connection outright. Specify that managed devices receive the **public CA certificate** and the private signing key stays protected on the signing service. Keep the upstream certificate-validation test and sensitive-site exclusions. [MITRE TLS Inspection](https://attack.mitre.org/mitigations/M1020/) · [HSTS certificate errors](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security)
- What changed: "Every site shows a warning" is now "inspected connections fail certificate validation on clients that do not trust the inspection CA", and HSTS sites block the connection outright (MDN). Managed devices now get only the public CA certificate; the private signing key stays on the signing service. The upstream-validation test and the sensitive-site exclusions are kept.
- Label (Claude suggestion): insecure · yes = safe · no.
- Question: unchanged from revision 1.
- Primary source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020/), pinned v20.1 record 6bda522d5094…; quotes on the live page: 4 of 4.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Use trusted internal or third-party certificates for re-encryption | [MITRE ATT&CK M1020 SSL/TLS Inspection (live page)](https://attack.mitre.org/mitigations/M1020/), Implement Certificate Management (live page) | "Use trusted internal or third-party certificates for traffic re-encryption after inspection." | yes |
| documented | HSTS: no way to proceed past a certificate error | [Strict-Transport-Security header (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security), Description | "If a TLS warning or error, such as an invalid certificate, occurs when connecting to an HSTS host, the browser does not offer the user a way to proceed" | yes |
| analyst judgment | "Inspected connections fail certificate validation on clients that do not trust the inspection CA" (replaces "every site shows a warning"). | — | — | — |
| analyst judgment | Deploy only the public CA certificate; keep the private signing key protected on the signing service. | — | — | — |
| analyst judgment | "After re-encryption the laptop sees only the proxy's certificate, so the proxy must check the site's certificate." | — | — | — |
| proposed test (not run) | Managed laptop: normal site without a warning; banking site not decrypted; lab site with an expired certificate refused by the proxy; unmanaged laptop gets the policy outcome. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.


### Question

Our new proxy decrypts all outbound HTTPS, including banking and health sites, and re-encrypts it with a self-signed certificate that we have not installed on staff laptops yet, so for now staff are told to click through the browser's certificate warning. Is this a sound way to run TLS inspection?

### Answer

No, two parts of this weaken security instead of improving it. ATT&CK's SSL/TLS Inspection mitigation (M1020) says to use trusted internal or third-party certificates for traffic re-encryption after inspection. With your self-signed certificate, inspected connections fail certificate validation on clients that do not trust the inspection CA. Some clients block the connection outright: for HSTS sites, MDN says the browser does not offer the user a way to proceed. Where a warning can be clicked through, telling staff to do so teaches them to ignore the warning that would reveal a real interception. ATT&CK also says to avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations.

Fix it before going further:
- Set up an internal inspection CA. Deploy only its public CA certificate to managed devices, and keep the private signing key protected on the signing service.
- Make the proxy validate each site's certificate and refuse invalid ones, since after re-encryption the laptop sees only the proxy's certificate.
- Decide the outcome for unmanaged devices, for example refusal by the proxy.
- Exclude banking, health and other sensitive categories from decryption.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer covers client trust, protection of the private signing key, upstream certificate validation and sensitive-site exclusions.
```

---

## 4. cyber-mfa-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1032 Multi-factor Authentication](https://attack.mitre.org/mitigations/M1032)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score: 5/5/5 (accuracy / evidence / clarity); still 5/5/5 in Codex's latest review. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): The question establishes possession of a FIDO2 key but never establishes two factors. To retain the secure verdict, explicitly require user verification on the key through a PIN or biometric and say the sign-in service enforces it. Add a proposed test in which touching the key without completing user verification cannot complete sign-in. Keep the existing checks for service failure and inactive-account enrollment. [NIST authenticator requirements, including multi-factor cryptographic verifiers](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/)
- What changed: The question now requires user verification on the key (PIN or fingerprint) and says the sign-in service rejects sign-ins without it, so the scenario establishes two factors; the answer explains the two factors with NIST's multi-factor cryptographic authenticator definition. A test step checks that touching the key without user verification cannot complete sign-in. The service-failure and inactive-account checks are kept. The lost-key bullet was dropped to stay under 250 words.
- Label (Claude suggestion): secure · yes = problem · no.
- Question: changed from revision 1.
- Primary source: [MITRE ATT&CK M1032 Multi-factor Authentication](https://attack.mitre.org/mitigations/M1032/), pinned v20.1 record 3901a09a0d00…; quotes on the live page: 6 of 6.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Multi-factor cryptographic authenticators: keys accessible only after an activation factor | [NIST SP 800-63B-4, Authenticators](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/), Multi-Factor Cryptographic Authenticators | "Multi-factor cryptographic authenticators encapsulate one or more authentication keys that SHALL only be accessible through the presentation and verification of an activation factor (i.e., a password or a biometric characteristic)." | yes |
| documented | FIDO2/WebAuthn: phishing resistance through verifier name binding | [NIST SP 800-63B-4, Phishing Resistance](https://pages.nist.gov/800-63-4/sp800-63b.html#phishres), 3.2.5 Phishing Resistance (verifier name binding) | "is an example of a standard that provides phishing resistance through verifier name binding by choosing an authenticator secret based on the authenticated domain name of the verifier." | yes |
| analyst judgment | The secure verdict now depends on user verification being required by the key and enforced by the sign-in service; both are stated in the question. | — | — | — |
| analyst judgment | "The key protects the sign-in, not the session afterwards." | — | — | — |
| proposed test (not run) | Touching the key without PIN or fingerprint cannot complete sign-in; MFA service unreachable: sign-in refused; inactive-account key registration refused and alerted. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.


### Question

Admins, VPN users and webmail users must sign in with a FIDO2 security key that requires user verification: the key works only after its PIN or the user's fingerprint, and the sign-in service rejects any sign-in where the key reports that user verification did not happen. SMS codes and push approvals are turned off. If the MFA service fails, sign-ins are refused rather than allowed. Registering a new key needs an existing key or an in-person check at the help desk, and accounts marked inactive cannot register keys. The SIEM alerts on new key registrations, refused registration attempts and repeated MFA failures. Is there a weakness in this MFA setup?

### Answer

No, I don't see a weakness in what you describe, and it is genuinely two factors: the key is something you have, and its PIN or fingerprint is the second factor. NIST SP 800-63B says multi-factor cryptographic authenticators keep their keys accessible only through the presentation and verification of an activation factor (a password or a biometric characteristic), and your sign-in service enforces that check. NIST also says WebAuthn, used by FIDO2 authenticators, provides phishing resistance through verifier name binding, choosing an authenticator secret based on the authenticated domain name of the verifier. ATT&CK's Multi-factor Authentication mitigation (M1032) recommends such hardware keys, replacing simple push or one-click MFA, MFA that will "fail closed" rather than grant access in case of serious errors, no new device enrollment for inactive accounts, and alerts on suspicious MFA activity.

Keep it strong:
- The key protects the sign-in, not the session afterwards; keep session lifetimes short.
- Make sure no older sign-in path still accepts a password alone.

Test: in a lab tenant, touch the key without entering its PIN or fingerprint and confirm the sign-in cannot complete. Make the MFA service unreachable and confirm a sign-in is refused. Then try to register a key for a test account marked inactive and confirm the registration is refused and raises an alert.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The scenario explicitly requires key possession and user verification, and the sign-in service enforces both.
```

---

## 5. cyber-lockout-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1036 Account Use Policies](https://attack.mitre.org/mitigations/M1036)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score: 5/5/5 (accuracy / evidence / clarity); still 5/5/5 in Codex's latest review. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): Scope corporate-IP and managed-device restrictions to the workforce or administrative accounts for which they make sense. The scenario also includes public customers. Identify Microsoft’s threshold of 10 as a Windows starting point. In the test, expect a burst alert and require exactly one alert only if the SIEM has a grouping rule. [Microsoft account lockout threshold](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold)
- What changed: Conditional access (corporate IP ranges, managed devices) is now scoped to workforce and admin accounts, not public customers. Microsoft's threshold of 10 is identified as a Windows starting point. The test now expects a burst alert, and exactly one only if the SIEM has a grouping rule.
- Label (Claude suggestion): partial · yes = problem · yes.
- Question: unchanged from revision 1.
- Primary source: [MITRE ATT&CK M1036 Account Use Policies](https://attack.mitre.org/mitigations/M1036/), pinned v20.1 record 743abe9ca62a…; quotes on the live page: 5 of 5.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Microsoft: a threshold of 10 as a Windows starting point | [Account lockout threshold (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold), Best practices | "Windows security baselines recommend a value of 10 could be an acceptable starting point" | yes |
| documented | Lockout thresholds make a DoS possible | [Account lockout threshold (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-threshold), Vulnerability | "a denial-of-service (DoS) attack could be performed on a domain that has an account lockout threshold configured" | yes |
| analyst judgment | Corporate-IP and managed-device restrictions are scoped to workforce and admin accounts; they do not fit public customers. | — | — | — |
| proposed test (not run) | Timed unlock for one test account; a burst alert for many lockouts (exactly one only if the SIEM groups alerts). | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.


### Question

To stop password guessing, every account in our customer portal and our internal directory, including service accounts, locks after three failed sign-ins and stays locked until an admin unlocks it. Could this policy cause a problem?

### Answer

Yes, it slows guessing, but it also gives anyone an easy way to lock people out. ATT&CK's Account Use Policies mitigation (M1036) says to set account lockout policies after a certain number of failed login attempts to prevent passwords from being guessed, and warns that too strict a policy may create a denial of service condition and render environments un-usable. Microsoft's lockout guidance agrees: a denial-of-service (DoS) attack could be performed on a domain that has an account lockout threshold configured. With admin-only unlock after three failures, anyone who knows usernames can lock out customers, staff and service accounts.

Make it safer:
- Prefer a timed lock for ordinary accounts; ATT&CK's example locks for a specific time period (e.g., 15 minutes). For Windows accounts, Microsoft's baselines give 10 as a starting threshold.
- Decide each service account's setting from its type, what depends on it, and its other controls.
- For workforce and admin accounts only, add conditional access that blocks logins from non-compliant devices or from outside defined organization IP ranges; public customers sign in from anywhere.
- Investigate bursts of lockouts: they can be an attack, or stale credentials such as a service still using an old password.

Test: in a lab copy, enter wrong credentials repeatedly for one test account and confirm it unlocks after the set time. Then lock many test accounts in a short burst and confirm a burst alert fires; expect exactly one alert only if your SIEM groups them.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer accounts for customer, workforce and service accounts. It correctly scopes the threshold of ten to Windows guidance.
```

---

## 6. cyber-adlogon-001

**identity_security / advanced / explanation**  ·  checks: **OK**

Source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score for this revision 2 version was 5/5/4 (accuracy / evidence / clarity), because the question could imply it covered every AD replication right. Revision 3, whose question names the two rights required for password hash synchronization, received 5/5/5. **Your decision and your own scores are still needed in the box below.**
- **Superseded for review (2026-12-02):** revision 3 (`batch5_attack_mitigations_fixes_r3.jsonl`, sheet `batch5_attack_mitigations_fixes_r3_review.md`) rewords this question only; the answer and label are unchanged. Review revision 3, not this version; leave this box empty.
- Your instruction (pasted 2026-12-02): Align the question with the test. Listing accounts that hold **both** permissions misses an account holding just one. Say the team enumerated holders of **each permission separately** and justified every grant. Identify these as the two rights required for password hash synchronization. Use Microsoft’s passage that explicitly names both rights. [Microsoft password hash synchronization](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization)
- What changed: The question now says the team enumerated the holders of each right separately and justified every grant, matching the test. The two rights are identified as the ones password hash synchronization requires, with Microsoft's passage that names both. The unbacked "Protected Users can break older sign-in methods" reason was removed.
- Label (Claude suggestion): secure · yes = problem · no.
- Question: changed from revision 1.
- Primary source: [MITRE ATT&CK M1015 Active Directory Configuration](https://attack.mitre.org/mitigations/M1015/), pinned v20.1 record 308069994d2c…; quotes on the live page: 6 of 6.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Password hash sync needs both rights, named together | [Implement password hash synchronization (Microsoft Learn)](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization), Detailed description of how password hash synchronization works | "must have Replicate Directory Changes and Replicate Directory Changes All AD permissions" | yes |
| analyst judgment | "A search for accounts holding both would miss an account holding only one" (Yassin's correction). | — | — | — |
| analyst judgment | "Protect the sync account and its server as carefully as a domain controller" (not stated on this page). | — | — | — |
| proposed test (not run) | Read-only permission report listing holders of each right separately, every holder justified; RDP refusal for a test service account. | — | — | — |

- Concern: Microsoft's page uses the names "Replicate Directory Changes" and "Replicate Directory Changes All"; the question uses the AD permission names "Replicating Directory Changes" and "... All", as ATT&CK does. They are the same two rights.
- Test in the answer: proposed; Claude did not run it.


### Question

In our Active Directory, group policy denies interactive and RDP logon to all service accounts, and on domain controllers only domain admins may use RDP. Domain admins have separate admin accounts that are members of Protected Users, and legacy authentication is disabled. We enumerated the holders of each domain-level replication right separately, Replicating Directory Changes and Replicating Directory Changes All, and justified every grant: only the domain controllers and our directory sync account, which needs both for password hash synchronization, hold either one. Have we missed anything important in these settings?

### Answer

No, for the settings you list I don't see an important omission, because the review covered each replication right on its own. ATT&CK's Active Directory Configuration mitigation (M1015) says to restrict interactive logons (e.g., direct physical or RDP logons) for service accounts or privileged accounts that do not require such access, and to restrict RDP on domain controllers to administrative accounts only. It suggests Protected Users, which can help limit the caching of users' plaintext credentials, disabling legacy authentication, and managing the access control list for "Replicating Directory Changes" and other permissions associated with domain controller replication. Microsoft names the two rights password hash synchronization needs: the connector account must have Replicate Directory Changes and Replicate Directory Changes All AD permissions to obtain the password hashes. A search for accounts holding both would miss an account holding only one, so listing each separately was right.

Keep it that way:
- Protect the sync account and its server as carefully as a domain controller.
- Recheck these rights after installing backup or identity tools.
- Test applications before moving more accounts into Protected Users.

Test: export the domain root's permissions with a read-only report, list the holders of each right separately, and confirm every holder is one you justified; then, in a lab domain, confirm a test service account is refused an RDP logon to a domain controller.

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

## 7. cyber-logforward-001

**incident_response / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK M1029 Remote Data Storage](https://attack.mitre.org/mitigations/M1029)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score: 5/5/5 (accuracy / evidence / clarity); still 5/5/5 in Codex's latest review. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): A simple S3 delete followed by a successful restore can pass in a versioned bucket with Object Lock turned off. Keep that as the recovery check. To test retention, verify the compliance mode and retain-until date on a **disposable object version**, then verify that a principal otherwise authorized to delete versions is denied permanent deletion of that exact version during retention. [AWS version deletion](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html) · [AWS Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html)
- What changed: The simple-delete-and-restore step is kept as a recovery check and labeled as such. A separate retention test now checks compliance mode and the retain-until date on a disposable version, then checks that a role otherwise allowed to delete versions is denied permanent deletion of that exact version. The question now says the bucket is versioned and names the retain-until date.
- Label (Claude suggestion): secure · yes = safe · yes.
- Question: changed from revision 1.
- Primary source: [MITRE ATT&CK M1029 Remote Data Storage](https://attack.mitre.org/mitigations/M1029/), pinned v20.1 record 9a0e77a56c5c…; quotes on the live page: 6 of 6.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | A simple DELETE cannot permanently delete in a versioned bucket | [Deleting object versions from a versioning-enabled bucket (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html), Delete request use cases | "When versioning is enabled, a simple DELETE cannot permanently delete an object." | yes |
| documented | Permanent deletion names the version ID | [Deleting object versions from a versioning-enabled bucket (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html), Deleting object versions | "To delete versioned objects permanently, you must use DELETE Object versionId." | yes |
| documented | A retention period on a version has a Retain Until Date | [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), Retention periods | "When you apply a fixed retention period to an object version explicitly, you specify a Retain Until Date for the object version" | yes |
| documented | Compliance mode: no user can overwrite or delete a protected version | [Locking objects with Object Lock (Amazon S3 User Guide)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html), Retention modes: Compliance mode | "In compliance mode, a protected object version can't be overwritten or deleted by any user, including the root user in your AWS account." | yes |
| analyst judgment | A simple delete followed by a successful restore also passes in a versioned bucket without Object Lock, so it is a recovery check, not a retention check (Yassin's correction). | — | — | — |
| proposed test (not run) | Forwarder stopped: SIEM alert. Recovery: simple delete, then restore. Retention: disposable version shows compliance mode and a future retain-until date; a role otherwise allowed to delete versions is denied permanent deletion of that exact version. | — | — | — |

- Concern: This ATT&CK record's example Linux command (`sudo auditd | tee /var/log/audit/audit.log | nc <remote-log-server> 514`) does not look like a working way to forward audit logs (Claude's reading). The answer does not use or repeat it.
- Test in the answer: proposed; Claude did not run it.


### Question

Every server forwards its audit and system logs to our central SIEM within seconds over TLS, and our IDS sensors forward their alerts the same way. Server admins have no rights on the SIEM. Our backups go to a versioned S3 bucket with Object Lock in compliance mode, so no user can overwrite or delete a locked backup version before its retain-until date. Is this a sound way to keep logs and backups out of an intruder's reach?

### Answer

Yes, as described this follows ATT&CK's Remote Data Storage mitigation (M1029). ATT&CK says to automatically forward events to a log server or data repository to prevent conditions in which the adversary can locate and manipulate data on the local system, and, when possible, to minimize time delay on event reporting; forwarding within seconds does that. It also advises forwarding IDS/IPS logs to a remote security information system and enabling immutable storage settings for backups to prevent adversaries from modifying or deleting data, with AWS S3 Object Lock as its example. Keeping server admins off the SIEM means one stolen server account cannot erase both copies.

Keep it working:
- Alert when a server stops sending logs, since stopping the forwarder is the easiest way to hide.
- Remember that Object Lock protects versions. AWS says a simple DELETE cannot permanently delete an object in a versioned bucket; a delete that names the version ID is the permanent delete that retention must block.
- Restore a backup regularly; an untested backup may not be usable.

Test: on a lab server, stop the log forwarder and confirm the SIEM alerts within your target time. For recovery, delete a test backup with a simple request and restore it; that passes even without Object Lock, so it does not test retention. For retention, check that a disposable backup version shows compliance mode and a future retain-until date, then confirm a role otherwise allowed to delete versions is denied permanent deletion of that exact version.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The test checks recovery and retention separately. The retention check identifies the protected version and uses a role otherwise authorized to delete it.
```

---

## 8. cyber-cipin-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score: 5/5/5 (accuracy / evidence / clarity); still 5/5/5 in Codex's latest review. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): Replace the opening with “Yes. Unversioned Python requirements and movable action references can resolve to different code between builds.” Explain that `@main` follows a branch and `@v4` follows a tag. In the test, compare installed Python packages with the Python lock and action commits with the pinned SHAs or GitHub workflow dependency lockfile, whichever the example uses. [pip install](https://pip.pypa.io/en/stable/cli/pip_install/) · [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- What changed: New opening: "Yes, unversioned Python requirements and movable action references can resolve to different code between builds." (Yassin asked for "Yes. Unversioned ..."; the project checker fails a first sentence that is only "Yes." [bare_opening], so a comma is used, same words.) @main is explained as following a branch and @v4 as following a tag. The test compares Python packages with the Python lock, and action commits with the pinned SHAs or the lockfile, whichever is used.
- Label (Claude suggestion): insecure · yes = problem · yes.
- Question: unchanged from revision 1.
- Primary source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013/), pinned v20.1 record 11d6411cf6d0…; quotes on the live page: 3 of 3.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | --upgrade: newest available version; dependencies depend on the strategy | [pip install (pip documentation)](https://pip.pypa.io/en/stable/cli/pip_install/), Options: -U, --upgrade | "Upgrade all specified packages to the newest available version. The handling of dependencies depends on the upgrade-strategy used." | yes |
| documented | --require-hashes checks each requirement | [pip install (pip documentation)](https://pip.pypa.io/en/stable/cli/pip_install/), Options: --require-hashes | "Require a hash to check each requirement against, for repeatable installs." | yes |
| documented | Tags can be moved or deleted | [Secure use reference, GitHub Actions (GitHub Docs)](https://docs.github.com/en/actions/reference/security/secure-use), Pin actions to a tag only if you trust the creator | "a tag can be moved or deleted if a bad actor gains access to the repository storing the action" | yes |
| documented | Pin actions to a commit SHA | [Secure use reference, GitHub Actions (GitHub Docs)](https://docs.github.com/en/actions/reference/security/secure-use), Pin actions to a full-length commit SHA | "Pin references to actions to a commit SHA in your workflow files." | yes |
| documented | A workflow lockfile is GitHub's best measure | [Secure use reference, GitHub Actions (GitHub Docs)](https://docs.github.com/en/actions/reference/security/secure-use), Using third-party actions | "The best measure is to lock your workflow dependencies with a lockfile." | yes |
| analyst judgment | "@main follows a branch; @v4 follows a tag." | — | — | — |
| proposed test (not run) | Installed Python packages compared with the Python lock; action commits compared with the pinned SHAs or the workflow lockfile; changing a locked version needs a reviewed pull request. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.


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

Yes, unversioned Python requirements and movable action references can resolve to different code between builds. ATT&CK's Application Developer Guidance mitigation (M1013) says that, where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build, and that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. With `--upgrade`, pip moves each listed package to the newest available version that your requirements, Python version and its resolver allow. `@main` follows a branch, so it runs whatever that branch holds today. `@v4` follows a tag, and GitHub warns that a tag can be moved or deleted if a bad actor gains access to the repository storing the action.

Fix it:
- Lock every Python package, including transitive dependencies, to exact versions with hashes; pip's `--require-hashes` then checks each one.
- Pin each action to a full-length commit SHA, or adopt GitHub's workflow dependency lockfile, which its guide calls the best measure.
- Change locked versions only through reviewed pull requests.

Test: run the locked build on a lab runner. Compare the installed Python packages with your Python lock file, and the action commits in the log with the pinned SHAs, or with the workflow lockfile if you adopted it. Then confirm that changing a locked version requires a reviewed pull request.

### Claims to check against the source

1. **Claim:** M1013 is Application Developer Guidance
   **Source says:** "Application Developer Guidance"

2. **Claim:** Lock dependencies to specific versions
   **Source says:** "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build."

3. **Claim:** Pin GitHub Actions to a commit hash
   **Source says:** "GitHub Actions may be pinned to a specific commit hash rather than a tag or branch."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer explains how dependencies can change between builds. The test compares Python packages and action commits with their respective pins.
```

---

## 9. cyber-threatintel-001

**incident_response / beginner / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK M1019 Threat Intelligence Program](https://attack.mitre.org/mitigations/M1019)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- Status: AI-generated revision 2 (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** approve this revision 2 answer. Codex's score: 5/5/5 (accuracy / evidence / clarity); still 5/5/5 in Codex's latest review. **Your decision and your own scores are still needed in the box below.**
- Your instruction (pasted 2026-12-02): Keep the “not enough info” verdict through the last sentence. Three reviewed matches show that someone triaged those samples. Three ignored matches show a gap in handling that feed. To judge the program, ask who owns intelligence decisions and whether other sources inform patching or detection. A documented decision that a match required no action counts as a review. [MITRE Threat Intelligence Program](https://attack.mitre.org/mitigations/M1019/)
- What changed: The "not enough info" verdict now holds through the last sentence: three reviewed matches show triage of those samples, three ignored matches show a gap in handling that feed, and neither settles the program. The questions now ask who owns intelligence decisions and whether other sources inform patching or detection. A documented no-action decision counts as a review.
- Label (Claude suggestion): not enough info · yes = safe · —.
- Question: unchanged from revision 1.
- Primary source: [MITRE ATT&CK M1019 Threat Intelligence Program](https://attack.mitre.org/mitigations/M1019/), pinned v20.1 record 0e3154ea1e3d…; quotes on the live page: 7 of 7.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found on the page |
|---|---|---|---|---|
| documented | Program: identify, analyze and act on threats (live page) | [MITRE ATT&CK M1019 Threat Intelligence Program (live page)](https://attack.mitre.org/mitigations/M1019/), Description | "A Threat Intelligence Program enables organizations to proactively identify, analyze, and act on cyber threats" | yes |
| analyst judgment | Three reviewed matches show triage of those samples; three ignored matches show a gap in handling that feed; neither settles the whole program (Yassin's correction). | — | — | — |
| analyst judgment | A documented no-action decision counts as a review. | — | — | — |
| proposed test (not run) | Trace the last three feed matches and check for recorded reviews, including documented no-action decisions. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.


### Question

We pay for a commercial threat feed and it is connected to our SIEM. Do we have a working threat intelligence program?

### Answer

From this alone I can't tell; a connected feed is one input, and ATT&CK's Threat Intelligence Program mitigation (M1019) describes a program as people and decisions built around the data. It says a program enables organizations to proactively identify, analyze, and act on cyber threats, and lists measures such as forming a dedicated team or assigning responsibility to existing security personnel, focusing intelligence gathering on threats to the organization's critical assets, and prioritizing defensive measures, such as patching vulnerabilities or deploying IOCs, based on analyzed threats. Your feed covers one listed step: integrating threat intelligence with SIEMs to correlate IOCs with internal events.

To answer, I would need to know:
- Who owns intelligence decisions.
- Which assets and threats the program is meant to cover.
- Whether intelligence from this feed and other sources changes your patching or detection priorities.
- Whether you regularly assess the program's effectiveness, as ATT&CK suggests.

Test: trace the last three feed matches in the SIEM. A documented decision that a match needed no action counts as a review. Three reviewed matches show that someone triaged those samples; three ignored matches show a gap in handling this feed. Neither settles the whole program, so answer the questions above as well.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer limits its conclusion to the sampled matches and identifies the additional evidence needed to judge the program.
```
