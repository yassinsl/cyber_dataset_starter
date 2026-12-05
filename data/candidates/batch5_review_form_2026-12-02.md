# Batch 5 review form (all 20 rows, 2026-12-02)

Fill in the box under each row, then tell me in chat that the form is ready. I will copy your answers, word for word,
into the matching review sheet and save only what you approve. Keep each answer on the same line.

For rows 1, 2, 5, 14 and 18, your approval decision and note are already recorded. Enter only your accuracy, evidence and clarity scores.

To approve another row, enter `approve`, three scores from 1 to 5, and a note of at least 20 characters describing what you checked. Approval requires at least 4 on each score.

To request a fix, enter `fix` and describe the specific change. You can leave the scores blank. An empty decision keeps the row pending.

- Every answer is an AI draft (Claude). Every test in the answers is proposed and was not run. Codex notes are AI feedback, not your review.
- Sources, supporting passages and license text for each row are in the review sheet named under it.

---

## 1. cyber-vulnscan-001

**Version:** original · **Suggested label:** secure · yes = safe · yes · **Source:** [MITRE ATT&CK M1016](https://attack.mitre.org/mitigations/M1016/) · **Sheet:** `batch5_attack_mitigations_review.md`

**Status:** You approved this on 2026-11-29 (decision and note recorded). Only your scores are missing.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/4 (accuracy / evidence / clarity).

### Question

Our vulnerability program: authenticated scans of every internet-facing server each week and after every change; a monthly discovery scan of the internal network that reports any new listening service; a DAST scan of each web app after every deployment; and findings become tickets ranked by CVSS severity, with critical findings on external systems due within 48 hours. Is this a sound scanning program?

### Answer

Yes, as described it covers what ATT&CK's Vulnerability Scanning mitigation (M1016) asks for, both outside and inside. For exposed systems it says to regularly scan externally facing systems for vulnerabilities and establish procedures to rapidly patch systems when critical vulnerabilities are discovered; your weekly and post-change scans and the 48-hour rule do that. Inside, it says to regularly scan the internal network for available services to identify new and potentially vulnerable services, which is your discovery scan. It also recommends regular scans post-deployment for web applications, and integrating scanners with ticketing systems to assign remediation tasks based on criticality.

Keep it working:
- Watch vendor advisories between scans: ATT&CK counts public disclosure as a trigger, not only your own scan results.
- Make sure the discovery scan covers every internal range, including new subnets and cloud networks.
- Close a ticket only after a rescan confirms the fix.

Test: on a lab server, start a harmless service on an unused port and confirm the next discovery scan reports it; then deploy a lab app with a form field that echoes input unencoded and confirm the post-deployment scan opens a ticket.

### Your review

```
DECISION: approve (already recorded; leave as is)
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: (already recorded; leave as is)
```

---

## 2. cyber-patchgap-001

**Version:** original · **Suggested label:** partial · yes = problem · yes · **Source:** [MITRE ATT&CK M1051](https://attack.mitre.org/mitigations/M1051/) · **Sheet:** `batch5_attack_mitigations_review.md`

**Status:** You approved this on 2026-11-29 (decision and note recorded). Only your scores are missing.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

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

### Your review

```
DECISION: approve (already recorded; leave as is)
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: (already recorded; leave as is)
```

---

## 3. cyber-virtualpatch-001

**Version:** revision 1 · **Suggested label:** secure · yes = safe · yes · **Source:** [MITRE ATT&CK M1050](https://attack.mitre.org/mitigations/M1050/) · **Sheet:** `batch5_attack_mitigations_fixes_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

### Question

A vulnerability in our internet-facing web application has no vendor patch yet. As a temporary control we added a web application firewall rule that blocks requests matching the published attack pattern. The app servers accept connections only from the WAF, so every route to the affected function passes through it. We ran the rule in alert-only mode for a day with no false positives, then switched it to blocking, and our assessment team retested and confirmed the published attack is blocked. The ticket says to remove the rule only after the vendor fix is deployed and a retest confirms it. Is this a properly verified temporary control until the fix is installed?

### Answer

Yes, as a temporary control this is set up and verified properly: you closed the routes around it and tested it. ATT&CK's Exploit Protection mitigation (M1050) says web application firewalls may be used to limit exposure of applications to prevent exploit traffic from reaching the application, and describes virtual patches that mitigate vulnerabilities until official patches are applied. OWASP's Virtual Patching Cheat Sheet states the limit: a virtual patch reduces exposure only for traffic the enforcement layer inspects and attack variants its rules recognize, and it does not remove the underlying vulnerability. Accepting connections only from the WAF covers the first part; the retest covers the second, for the published attack.

Keep it working:
- Watch this rule's alerts and the application's logs for unusual requests to the affected function, in case a variant gets through.
- Recheck the route restriction after any network change, such as a new load balancer or a direct test address.
- Remove the rule only after the vendor fix is deployed and a retest confirms it, as your ticket says.

Test: on a lab copy, confirm a direct connection to the app server that skips the WAF is refused, a harmless request matching the published pattern is blocked, and normal use of the page still works.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The verdict is limited to the temporary WAF control. The scenario verifies route coverage, blocking of the published pattern and retesting before rule removal.
```

---

## 4. cyber-ipssig-001

**Version:** revision 1 · **Suggested label:** partial · yes = safe · no · **Source:** [MITRE ATT&CK M1031](https://attack.mitre.org/mitigations/M1031/) · **Sheet:** `batch5_attack_mitigations_fixes_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer explains what signature updates can block and why unmatched command-and-control traffic can still pass.
```

---

## 5. cyber-netsegment-001

**Version:** original · **Suggested label:** secure · yes = problem · no · **Source:** [MITRE ATT&CK M1030](https://attack.mitre.org/mitigations/M1030/) · **Sheet:** `batch5_attack_mitigations_review.md`

**Status:** You approved this on 2026-11-29 (decision and note recorded). Only your scores are missing.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/4 (accuracy / evidence / clarity).

### Question

Our web, DNS and mail servers sit in a DMZ. The firewalls between the DMZ, the office network and the server network deny by default and allow only listed flows. RDP is blocked from the internet and between zones, SNMP runs only on a separate management network, and our intrusion detection system sits on its own network. We review the rules every quarter, and a yearly penetration test tries to cross the zones. Do you see a gap in this segmentation?

### Answer

No, I don't see a gap in the design you describe; each part matches ATT&CK's Network Segmentation mitigation (M1030). It says to host web servers, DNS servers, and email servers in a DMZ to limit their access to internal systems, to apply ACLs that enforce "deny by default" policies, and not to leave RDP accessible from the internet, with firewall rules to block RDP traffic between network security zones. It also advises segregating SNMP traffic on a separate management network, and operating intrusion detection, analysis, and response systems on a separate network from the production environment. Your quarterly review and yearly test match its advice to regularly review firewall rules and to verify that unauthorized access is blocked between network segments.

Keep it working:
- Give every allowed flow an owner and a reason, so the quarterly review can remove stale ones.
- Monitor network flows for anomalies between reviews, as ATT&CK also suggests; a year is a long time between tests.
- Treat cloud networks and Wi-Fi as zones too.

Test: from a lab host on the office network, try to reach a DMZ server's RDP port and an SNMP port on the management network, and confirm the firewall blocks and records both.

### Your review

```
DECISION: approve (already recorded; leave as is)
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: (already recorded; leave as is)
```

---

## 6. cyber-dockerapi-001

**Version:** revision 2 · **Suggested label:** secure · yes = safe · yes · **Source:** [MITRE ATT&CK M1035](https://attack.mitre.org/mitigations/M1035/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex's earlier score for this revision 2 answer was 5/4/5, when the review sheet's evidence note wrongly said Docker did not document host-root access; after that note was corrected, Codex gave 5/5/5. The answer is still revision 2.

### Question

On most of our Docker hosts, the Docker daemon listens only on its local Unix socket and exposes no TCP API listener; administrators reach those hosts over SSH. Our two build hosts, which the CI server drives, also expose the Docker API on TCP port 2376 with TLS: the daemon accepts only clients with a certificate signed by our CA, and the CI client verifies the daemon's server certificate against the same CA. No host listens on port 2375, and a firewall allows 2376 on the build hosts only from the CI server. Is this a safe way to allow remote access to the Docker API?

### Answer

Yes, each host uses one clear design, and both follow ATT&CK's advice for container APIs. ATT&CK's mitigation Limit Access to Resource Over Network (M1035) says to limit communications with the container service to local Unix sockets or remote access via SSH, to disable unauthenticated access to the Docker API on port 2375, and instead to communicate with the Docker API over TLS on port 2376. On ordinary hosts the Docker daemon exposes no TCP API listener, which is Docker's default: Docker runs through a non-networked UNIX socket. On the build hosts, Docker's guide describes your TLS setup: in the daemon mode it only allows connections from clients authenticated by a certificate signed by that CA, and in the client mode it only connects to servers with a certificate signed by that CA.

Keep it safe:
- Treat anyone who can use the socket or the API as having full control of the host, and keep that group small.
- Protect the CI server's client key like an admin credential.
- Recheck which addresses each daemon listens on after upgrades and configuration changes.

Test: from a lab machine that is not the CI server, confirm it cannot reach the Docker TCP API on a build host or on an ordinary host; a firewall drop and a refused connection both pass. Then confirm the CI connection fails without its client certificate, fails against a server certificate from another CA, and succeeds when both are correct.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The test checks Docker API reachability while allowing SSH administration. The corrected evidence supports the host-root warning for unrestricted access to a rootful daemon.
```

---

## 7. cyber-egress-001

**Version:** revision 2 · **Suggested label:** secure · yes = safe · yes · **Source:** [MITRE ATT&CK M1037](https://attack.mitre.org/mitigations/M1037/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex also gave 5/5/5 in its earlier review of this revision 2 answer.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The explanation matches the IPv4 rules for public TCP 443, bastion-only SSH, the three outbound destinations, loopback and connection tracking.
```

---

## 8. cyber-tlsinspect-001

**Version:** revision 2 · **Suggested label:** insecure · yes = safe · no · **Source:** [MITRE ATT&CK M1020](https://attack.mitre.org/mitigations/M1020/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex also gave 5/5/5 in its earlier review of this revision 2 answer.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer covers client trust, protection of the private signing key, upstream certificate validation and sensitive-site exclusions.
```

---

## 9. cyber-mfa-001

**Version:** revision 2 · **Suggested label:** secure · yes = problem · no · **Source:** [MITRE ATT&CK M1032](https://attack.mitre.org/mitigations/M1032/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex also gave 5/5/5 in its earlier review of this revision 2 answer.

### Question

Admins, VPN users and webmail users must sign in with a FIDO2 security key that requires user verification: the key works only after its PIN or the user's fingerprint, and the sign-in service rejects any sign-in where the key reports that user verification did not happen. SMS codes and push approvals are turned off. If the MFA service fails, sign-ins are refused rather than allowed. Registering a new key needs an existing key or an in-person check at the help desk, and accounts marked inactive cannot register keys. The SIEM alerts on new key registrations, refused registration attempts and repeated MFA failures. Is there a weakness in this MFA setup?

### Answer

No, I don't see a weakness in what you describe, and it is genuinely two factors: the key is something you have, and its PIN or fingerprint is the second factor. NIST SP 800-63B says multi-factor cryptographic authenticators keep their keys accessible only through the presentation and verification of an activation factor (a password or a biometric characteristic), and your sign-in service enforces that check. NIST also says WebAuthn, used by FIDO2 authenticators, provides phishing resistance through verifier name binding, choosing an authenticator secret based on the authenticated domain name of the verifier. ATT&CK's Multi-factor Authentication mitigation (M1032) recommends such hardware keys, replacing simple push or one-click MFA, MFA that will "fail closed" rather than grant access in case of serious errors, no new device enrollment for inactive accounts, and alerts on suspicious MFA activity.

Keep it strong:
- The key protects the sign-in, not the session afterwards; keep session lifetimes short.
- Make sure no older sign-in path still accepts a password alone.

Test: in a lab tenant, touch the key without entering its PIN or fingerprint and confirm the sign-in cannot complete. Make the MFA service unreachable and confirm a sign-in is refused. Then try to register a key for a test account marked inactive and confirm the registration is refused and raises an alert.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The scenario explicitly requires key possession and user verification, and the sign-in service enforces both.
```

---

## 10. cyber-lockout-001

**Version:** revision 2 · **Suggested label:** partial · yes = problem · yes · **Source:** [MITRE ATT&CK M1036](https://attack.mitre.org/mitigations/M1036/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex also gave 5/5/5 in its earlier review of this revision 2 answer.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer accounts for customer, workforce and service accounts. It correctly scopes the threshold of ten to Windows guidance.
```

---

## 11. cyber-localadmin-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Source:** [MITRE ATT&CK M1026](https://attack.mitre.org/mitigations/M1026/) · **Sheet:** `batch5_attack_mitigations_fixes_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The fix removes the inherited fleet-wide grant. The test checks the technician’s everyday account and the support account on assigned and unassigned workstations.
```

---

## 12. cyber-adlogon-001

**Version:** revision 3 · **Suggested label:** secure · yes = problem · no · **Source:** [MITRE ATT&CK M1015](https://attack.mitre.org/mitigations/M1015/) · **Sheet:** `batch5_attack_mitigations_fixes_r3_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Revision 2 had received 5/5/4, because its question could imply it covered every AD replication right; revision 3 received 5/5/5 after the question named the two rights required for password hash synchronization.

### Question

In our Active Directory, group policy denies interactive and RDP logon to all service accounts, and on domain controllers only domain admins may use RDP. Domain admins have separate admin accounts that are members of Protected Users, and legacy authentication is disabled. We reviewed the two domain-level permissions required for password hash synchronization. We listed the holders of Replicating Directory Changes and Replicating Directory Changes All separately and justified every grant. Only the domain controllers and our directory sync account hold either permission. Have we missed anything important in these settings?

### Answer

No, for the settings you list I don't see an important omission, because the review covered each replication right on its own. ATT&CK's Active Directory Configuration mitigation (M1015) says to restrict interactive logons (e.g., direct physical or RDP logons) for service accounts or privileged accounts that do not require such access, and to restrict RDP on domain controllers to administrative accounts only. It suggests Protected Users, which can help limit the caching of users' plaintext credentials, disabling legacy authentication, and managing the access control list for "Replicating Directory Changes" and other permissions associated with domain controller replication. Microsoft names the two rights password hash synchronization needs: the connector account must have Replicate Directory Changes and Replicate Directory Changes All AD permissions to obtain the password hashes. A search for accounts holding both would miss an account holding only one, so listing each separately was right.

Keep it that way:
- Protect the sync account and its server as carefully as a domain controller.
- Recheck these rights after installing backup or identity tools.
- Test applications before moving more accounts into Protected Users.

Test: export the domain root's permissions with a read-only report, list the holders of each right separately, and confirm every holder is one you justified; then, in a lab domain, confirm a test service account is refused an RDP logon to a domain controller.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The question names the two permissions needed for password hash synchronization. Reviewing holders of each separately includes accounts that hold only one.
```

---

## 13. cyber-kerberosaes-001

**Version:** revision 1 · **Suggested label:** secure · yes = safe · yes · **Source:** [MITRE ATT&CK M1041](https://attack.mitre.org/mitigations/M1041/) · **Sheet:** `batch5_attack_mitigations_fixes_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

### Question

We set all our Kerberos service accounts to AES-only encryption types and, after testing our applications, disabled RC4 for Kerberos across the domain. Our network devices use SNMPv3 at the authPriv level, with HMAC-SHA-256 authentication (usmHMAC192SHA256AuthProtocol) and AES-128 privacy (usmAesCfb128Protocol), and SNMPv1 and v2c are turned off. Is this a sound use of encryption for these two protocols?

### Answer

Yes, for these two protocols you have chosen the options ATT&CK's Encrypt Sensitive Information mitigation (M1041) recommends, and you named the SNMP algorithms, which is what decides their strength. For Kerberos it says to enable AES Kerberos encryption (or another stronger encryption algorithm), rather than RC4, where possible, which you did after testing. For SNMP it says to configure SNMPv3 to use the highest level of security (authPriv) available. RFC 3411 defines authPriv only as with authentication and with privacy; the algorithms fill that in. Yours are standard ones: RFC 7860 defines usmHMAC192SHA256AuthProtocol, which uses SHA-256, and RFC 3826 defines the CFB128-AES-128 privacy protocol.

Keep it that way:
- Service account passwords still need to be long and random; stronger ticket encryption does not make a weak password strong.
- Look for devices or applications that fall back to RC4 or to older SNMP settings after updates or replacements.

Test: in a lab domain, request a service ticket for a test service account and confirm it is AES-encrypted. Then send a lab device an authenticated, encrypted SNMPv3 query with the configured algorithms and confirm it answers, and send it an SNMPv2c query and confirm it gets no answer. The first query shows the device is reachable, so the second result means something.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer identifies the SNMP algorithms. A successful SNMPv3 query establishes reachability before the SNMPv2c check.
```

---

## 14. cyber-devicepass-001

**Version:** original · **Suggested label:** insecure · yes = safe · no · **Source:** [MITRE ATT&CK M1043](https://attack.mitre.org/mitigations/M1043/) · **Sheet:** `batch5_attack_mitigations_review.md`

**Status:** You approved this on 2026-11-29 (decision and note recorded). Only your scores are missing.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/4 (accuracy / evidence / clarity).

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

### Your review

```
DECISION: approve (already recorded; leave as is)
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: (already recorded; leave as is)
```

---

## 15. cyber-oobcomms-001

**Version:** revision 1 · **Suggested label:** secure · yes = problem · no · **Source:** [MITRE ATT&CK M1060](https://attack.mitre.org/mitigations/M1060/) · **Sheet:** `batch5_attack_mitigations_fixes_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

### Question

Our incident response plan says that during a suspected breach the response team moves to a separate end-to-end encrypted messaging group, on phones and accounts that do not depend on our corporate network or directory. Calls use a conference bridge hosted outside our network with its own accounts: each call gets a new PIN posted only in that group, and the host admits only people on the responder roster, checking anyone unexpected by calling a number from our records. During an incident, any password reset or payment change requested by email is confirmed the same way. Is there a gap in this plan?

### Answer

No, this matches both points ATT&CK's Out-of-Band Communications Channel mitigation (M1060) makes, and it also controls who joins the calls. ATT&CK describes out-of-band communication as using an alternative, separate communication path that is not dependent on the potentially compromised primary network infrastructure, and says to create plans for leveraging a secure out-of-band communications channel, rather than existing in-network chat applications, in case of a security incident. Hosting the bridge outside your network is not enough by itself; its own accounts, the per-call PIN, the roster check and the call-back give it an independent way to authenticate callers. ATT&CK also says to use secure out-of-band authentication methods to verify the authenticity of critical actions initiated via email, such as password resets, financial transactions, or access requests.

Keep it ready:
- Enroll every responder in the group and on the bridge before any incident, and keep the roster current.
- Keep an offline copy of the plan, the roster and the call-back numbers.
- Practice the switch in exercises.

Test: in a tabletop exercise, simulate an outage of corporate sign-in, have the team regroup on the separate channel and bridge, and confirm that a participant who is not on the roster cannot join the call.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The exercise checks whether responders can communicate during a corporate sign-in outage and whether the bridge refuses an unlisted caller.
```

---

## 16. cyber-logforward-001

**Version:** revision 2 · **Suggested label:** secure · yes = safe · yes · **Source:** [MITRE ATT&CK M1029](https://attack.mitre.org/mitigations/M1029/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex also gave 5/5/5 in its earlier review of this revision 2 answer.

### Question

Every server forwards its audit and system logs to our central SIEM within seconds over TLS, and our IDS sensors forward their alerts the same way. Server admins have no rights on the SIEM. Our backups go to a versioned S3 bucket with Object Lock in compliance mode, so no user can overwrite or delete a locked backup version before its retain-until date. Is this a sound way to keep logs and backups out of an intruder's reach?

### Answer

Yes, as described this follows ATT&CK's Remote Data Storage mitigation (M1029). ATT&CK says to automatically forward events to a log server or data repository to prevent conditions in which the adversary can locate and manipulate data on the local system, and, when possible, to minimize time delay on event reporting; forwarding within seconds does that. It also advises forwarding IDS/IPS logs to a remote security information system and enabling immutable storage settings for backups to prevent adversaries from modifying or deleting data, with AWS S3 Object Lock as its example. Keeping server admins off the SIEM means one stolen server account cannot erase both copies.

Keep it working:
- Alert when a server stops sending logs, since stopping the forwarder is the easiest way to hide.
- Remember that Object Lock protects versions. AWS says a simple DELETE cannot permanently delete an object in a versioned bucket; a delete that names the version ID is the permanent delete that retention must block.
- Restore a backup regularly; an untested backup may not be usable.

Test: on a lab server, stop the log forwarder and confirm the SIEM alerts within your target time. For recovery, delete a test backup with a simple request and restore it; that passes even without Object Lock, so it does not test retention. For retention, check that a disposable backup version shows compliance mode and a future retain-until date, then confirm a role otherwise allowed to delete versions is denied permanent deletion of that exact version.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The test checks recovery and retention separately. The retention check identifies the protected version and uses a role otherwise authorized to delete it.
```

---

## 17. cyber-cipin-001

**Version:** revision 2 · **Suggested label:** insecure · yes = problem · yes · **Source:** [MITRE ATT&CK M1013](https://attack.mitre.org/mitigations/M1013/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex also gave 5/5/5 in its earlier review of this revision 2 answer.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer explains how dependencies can change between builds. The test compares Python packages and action commits with their respective pins.
```

---

## 18. cyber-secdefaults-001

**Version:** original · **Suggested label:** not enough info · yes = problem · — · **Source:** [MITRE ATT&CK M1054](https://attack.mitre.org/mitigations/M1054/) · **Sheet:** `batch5_attack_mitigations_review.md`

**Status:** You approved this on 2026-11-29 (decision and note recorded). Only your scores are missing.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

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

### Your review

```
DECISION: approve (already recorded; leave as is)
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: (already recorded; leave as is)
```

---

## 19. cyber-threatintel-001

**Version:** revision 2 · **Suggested label:** not enough info · yes = safe · — · **Source:** [MITRE ATT&CK M1019](https://attack.mitre.org/mitigations/M1019/) · **Sheet:** `batch5_attack_mitigations_fixes_r2_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity). Codex also gave 5/5/5 in its earlier review of this revision 2 answer.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer limits its conclusion to the sampled matches and identifies the additional evidence needed to judge the program.
```

---

## 20. cyber-secureboot-001

**Version:** revision 1 · **Suggested label:** secure · yes = safe · yes · **Source:** [MITRE ATT&CK M1046](https://attack.mitre.org/mitigations/M1046/) · **Sheet:** `batch5_attack_mitigations_fixes_review.md`

**Status:** Your decision is needed.

**Codex recommendation (AI feedback, not your review):** approve, suggested scores 5/5/5 (accuracy / evidence / clarity).

### Question

All our Windows laptops and servers have UEFI Secure Boot turned on and accept only signed bootloaders and operating systems, and firmware settings are protected by a password that only IT holds. Each machine's TPM records boot measurements, which an attestation client sends to our attestation server at startup; the server's policy flags any change to the Secure Boot state, the boot manager or the firmware version and alerts us. We install the vendors' firmware updates. Is this a solid defense against boot-level malware?

### Answer

Yes, this covers the boot protections ATT&CK's Boot Integrity mitigation (M1046) describes, with three parts doing different jobs. Secure Boot enforces: ATT&CK says to configure it to allow only signed bootloaders and operating systems, and Microsoft says PCs with UEFI firmware and a TPM can be configured to load only trusted OS bootloaders. The TPM measurements record: Microsoft says the firmware logs the boot process, and Windows can send it to a trusted server, which matches ATT&CK's TPM-based attestation for boot integrity. The alert is your server's policy: depending on the implementation and configuration, the server can now determine whether the client is healthy, so your policy decides which changes alert. ATT&CK also says to protect BIOS/UEFI settings with a strong password and limit physical access to devices.

Keep it working:
- Add runtime integrity monitoring, which ATT&CK lists separately, because these checks cover startup only.
- Review the attestation policy after firmware updates, so expected new measurements are approved deliberately.

Test: on a lab Windows server, turn Secure Boot off using the firmware password and confirm the attestation server flags the changed Secure Boot state at the next startup. Then turn it back on, try to boot an unsigned test bootloader, and confirm it is refused.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer distinguishes boot enforcement, TPM measurements and attestation policy. The proposed test checks both alerting and boot refusal.
```

---
