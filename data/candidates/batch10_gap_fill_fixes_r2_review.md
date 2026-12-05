# Review sheet: batch10_gap_fill_fixes_r2.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 10, revision 2, 2026-12-03)

> **Status (2026-12-03): decided.** You approved rows 2, 4, 6, 7, 24 at revision 2 with your own scores and notes, and marked row 22 `fix` with exact replacement text; revision 3 of row 22 (`batch10_gap_fill_fixes_r3_review.md`) is approved by you (5/5/5). Copy of your message: `batch10_review_message_2026-12-03_part3.md`; record `batch10_approval_2026-12-03_part3.md`. **Batch 10: 30 of 30 approved; 200 current examples** (214 approved records, 14 superseded). The batch 9 and batch 10 label decisions stay pending for their separate review. The checks below describe revision 2 when it was sent (historical).

- These are rows 2, 4, 6, 7, 22 and 24, which you marked `fix` by adopting the revision 1 review ("Yes, adopt it"). Your words are in the revision 1 sheet's boxes (`batch10_gap_fill_fixes_review.md`); copies: `batch10_review_message_2026-12-03_part2.md` and `batch10_review_report_r1_2026-12-03.md`.
- Each revision is an **AI-generated draft (Claude), pending your review**, made as the smallest change that answers the note. Headings use the **original row numbers**. Same IDs, labels, sources and leakage keys. Revision 1 stays unchanged in `batch10_gap_fill_fixes.jsonl`, and each row below shows it for comparison.
- The other 24 batch 10 rows are saved: 8 first drafts (`batch10_approval_2026-12-03.md`) and 16 revision 1 rows (`batch10_approval_2026-12-03_part2.md`). The batch-wide label decision is separate and pending.

**Checks Claude ran (actual results, 2026-12-03):**

| Check | Result |
|---|---|
| `candidates.py check` on the 6 revision 2 rows | 0 FAIL, 2 FLAG, both "same document as ... (same split group)" (rows 22, 24) |
| Same checks on all 30 (8 first drafts + 16 revision 1 rows, all saved, + these 6) | 0 FAIL, 18 FLAG, all "same document" |
| Quotes against the pinned records | these 6: 24 of 24 found (20 word for word, 4 after normalization), including 2 new quotes (rows 22, 24). All 30: 98 of 98 (77 / 21) |
| Labels | unchanged from revision 1; follow the yes/no rules; each answer opens with the expected word. Row 24's new question now fits its "not enough info" label |
| Held-out questions (64) | no shared document or key; highest 5-gram 0.043, highest text ratio 0.35 |
| Answer length | 223 to 250 words (limit 250) |
| Dataset check, all 30 alone | 0 FAIL, 2 WARN, the same two small-sample balance notes as revision 1 |
| Project tests | 199 pass |

**Projection (hypothetical, not a result):** if these 6 are approved and all draft labels are later accepted, the dataset check over 200 examples gives 0 FAIL, 0 WARN, with the same counts as revision 1: insecure 87, partial 28, explanation 3, secure 52, not enough info 30; 156 definite yes/no answers, 86 of them "no" (55%).

**Not run:** every scenario test in the answers is proposed only.

## 2. cyber-credstuffing-001

**identity_security / intermediate / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0460 Credential Stuffing Detection via Reused Breached Credentials Across Services](https://attack.mitre.org/detectionstrategies/DET0460)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 2 (AI draft, Claude, 2026-12-03). **Approved by you at revision 2** (your scores and note in the box below); saved.
- Your request (word for word from the revision 1 box): Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Replace “each account here got one or two tries” with “most addresses were tried once, and no account triggered the configured lockout.” The aggregate counts allow some addresses to have received three or more attempts. Keep the checks on the 12 successes. A threshold limits repeated failures and cannot guarantee it stops all guessing. [MITRE DET0460](https://attack.mitre.org/detectionstrategies/DET0460/)
- What changed: "Each account here got one or two tries" is now "most addresses were tried once and no account triggered the 10-failure lockout", since the totals allow a few addresses three or more tries. The lockout now "limits repeated failures" rather than "stops guessing". The checks on the 12 successes are unchanged.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged from revision 1).

- Sources: no new claim; the change follows the question text and the row's pinned source.

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

No, a per-account lockout can't see this pattern. ATT&CK's analytic describes one source trying known breached username and password pairs across many different identities. Each account here got one or two tries, so a 10-failure limit never trips, while the pattern is obvious once you group by source. Your records fit credential stuffing or another distributed guessing attack; they don't show where the passwords came from, or that every success came from that range.

Investigate the 12 successes one by one:
- Compare each one's source address, device and timing with the suspicious range and the owner's usual sign-ins.
- For any linked to the attack, or that you can't explain, revoke the sessions promptly, require a password reset, tell the owner and check what the session did.

Then close the gap:
- Count distinct usernames and failures per source IP and per address range in a time window, as the strategy's tunable thresholds describe; grouping by range matters because botnets spread across addresses.
- Check new and changed passwords against a breached-credential list, and offer or require MFA.
- Keep the per-account lockout, since it still stops guessing against a single account.

Test: replay a synthetic burst of failures across many test accounts from one test range and confirm the new alert fires while the lockout stays silent.

</details>

### Question

Over 30 minutes our sign-in endpoint recorded about 6,000 failed sign-ins spread over 5,800 different email addresses, from around 40 IP addresses in one hosting provider's range. Most addresses were tried once. Twelve sign-ins succeeded. Our only control is a lockout after 10 failures on the same account, and it never triggered. Can we rely on that lockout to protect us here?

### Answer

No, a per-account lockout can't see this pattern. ATT&CK's analytic describes one source trying known breached username and password pairs across many different identities. Most addresses were tried once and no account triggered the 10-failure lockout, yet the pattern is obvious once you group by source. Your records fit credential stuffing or another distributed guessing attack; they don't show where the passwords came from, or that every success came from that range.

Investigate the 12 successes one by one:
- Compare each one's source address, device and timing with the suspicious range and the owner's usual sign-ins.
- For any linked to the attack, or that you can't explain, revoke the sessions promptly, require a password reset, tell the owner and check what the session did.

Then close the gap:
- Count distinct usernames and failures per source IP and per address range in a time window, as the strategy's tunable thresholds describe; grouping by range matters because botnets spread across addresses.
- Check new and changed passwords against a breached-credential list, and offer or require MFA.
- Keep the per-account lockout: it still limits repeated failures on a single account, though it can't stop every guess.

Test: replay a synthetic burst of failures across many test accounts from one test range and confirm the new alert fires while the lockout stays silent.

### Claims to check against the source

1. **Claim:** Same source, breached pairs, many identities
   **Source says:** "Same source IP performing multiple authentication attempts using known breached username/password combinations across different identities in Azure AD, Okta, or Duo"

2. **Claim:** Threshold on unique usernames
   **Source says:** "UsernameUniquenessThreshold: Minimum number of unique usernames in failed login attempts before triggering alert"

3. **Claim:** Group by IP or range for botnets
   **Source says:** "SourceIPScope: Whether to group by full IP or CIDR block for bursty behavior from botnets"

4. **Claim:** Breached-credential enrichment
   **Source says:** "BreachedCredentialSourceMatch: Optional enrichment using known leaked credentials database"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer accurately says most addresses were tried once. It explains why the lockout missed the pattern and investigates the 12 successful sign-ins individually.
```

---

## 4. cyber-forgedcookie-001

**web_security / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0171 Detection Strategy for Forged Web Cookies](https://attack.mitre.org/detectionstrategies/DET0171)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 2 (AI draft, Claude, 2026-12-03). **Approved by you at revision 2** (your scores and note in the box below); saved.
- Your request (word for word from the revision 1 box): Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Replace the advice to log a raw session ID with “log a salted hash of the session ID or a separate, non-authenticating audit ID, and correlate it with a server-side issuance record.” A correlation match alone cannot validate admin privileges asserted inside a cookie if its signing key leaked. Keep the 14/30-day comparison and the all-instance key-retirement test. [MITRE DET0171](https://attack.mitre.org/detectionstrategies/DET0171/) · [Express cookie-session](https://expressjs.com/en/resources/middleware/cookie-session/) · [OWASP session logging](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- What changed: Replaced logging a raw session ID with a server-side issuance record, matched by a salted hash of the ID or a separate audit ID that cannot sign anyone in. Adds that a match cannot vouch for admin rights claimed in the cookie if the secret leaked. The 14/30-day comparison and the all-instance key-retirement test are unchanged; the rotation paragraph is shortened.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged from revision 1).

- Changed claim: Do not log raw session IDs; log a salted hash of the session ID for correlation. Source: [OWASP Session Management Cheat Sheet (pinned, commit 7af0ef1b)](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Session_Management_Cheat_Sheet.md), pinned OWASP page, checked word for word ("Do not log raw session IDs", "log a salted-hash of the session ID"); not this row's source, so not one of its quoted facts.

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

I can't tell from this alone, but it deserves a quick check. ATT&CK's detection strategy for forged web cookies treats valid sessions without matching login activity as a sign of forging, because anyone who holds the signing secret can mint a session your server will accept. Here, though, a 30-day cookie can outlive 14 days of login records, so the admin may simply have signed in before your records begin.

What would settle it:
- Whether the secret could have leaked: who can read the environment, and whether it ever appeared in a repository, build output or error page.
- Where the session was used from, and whether the same cookie appears from several places at once, which the strategy also lists.
- An issue time inside the cookie proves little if the secret leaked, since a forger can set it too. Record a random session ID with each login event, carry it in the cookie, and keep login events as long as a session can live.

If the secret may have leaked, rotate it and retire the old one everywhere. Express's cookie-session signs with the first entry in its `keys` list but accepts the others for verification, so remove the compromised key from every instance's list. Only cookies signed with that key stop working.

Test: after rotating in staging, send a cookie signed with the old key to every instance and confirm each rejects it.

</details>

### Question

Our Express admin panel uses signed cookie sessions: the session data lives in the cookie, signed with a secret from our environment. This week the admin audit trail shows actions from an admin session that has no matching login event. We only keep login events for 14 days, and admin cookies stay valid for 30 days. Has someone forged an admin cookie?

### Answer

I can't tell from this alone, but it deserves a check. ATT&CK's detection strategy for forged web cookies treats valid sessions without matching login activity as a sign of forging, because anyone who holds the signing secret can mint a session your server will accept. But a 30-day cookie can outlive 14 days of login records, so the admin may have signed in before your records begin.

What would settle it:
- Whether the secret could have leaked: who can read the environment, and whether it ever appeared in a repository, build output or error page.
- Where the session was used from, and whether the same cookie appears from several places at once, which the strategy lists.
- An issue time inside the cookie proves little if the secret leaked, since a forger can set it too. Instead, keep a server-side record of each session issued, logged by a salted hash of its ID or an audit ID that can't sign anyone in, and kept as long as a session can live. If the secret leaked, a match can't vouch for admin rights the cookie claims.

If the secret may have leaked, rotate it. Express's cookie-session signs with the first entry in its `keys` list but still verifies with the others, so remove the compromised key from every instance's list; only cookies signed with it stop working.

Test: after rotating in staging, send a cookie signed with the old key to every instance and confirm each rejects it.

### Claims to check against the source

1. **Claim:** Valid sessions without matching login
   **Source says:** "Forged cookies in SaaS environments manifest as valid web sessions without matching login activity, MFA enforcement bypass, or cookies reused across multiple devices/IPs."

2. **Claim:** Replay and concurrent use
   **Source says:** "Defenders should look for cookie replay, concurrent sessions from multiple geographies, or session tokens generated by unrecognized apps."

3. **Claim:** Expected cookie issuers
   **Source says:** "AuthorizedCookieIssuers: Expected systems and services that may legitimately mint session cookies."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The retention gap supports an inconclusive verdict. The revision uses a safe correlation identifier, explains the limits of an issuance match, and checks retirement of the compromised key on every instance.
```

---

## 6. cyber-webmodule-001

**web_security / advanced / log_analysis**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0547 Detection Strategy for T1505 - Server Software Component](https://attack.mitre.org/detectionstrategies/DET0547)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 2 (AI draft, Claude, 2026-12-03). **Approved by you at revision 2** (your scores and note in the box below); saved.
- Your request (word for word from the revision 1 box): Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: The scenario says the external peer is unfamiliar. The answer calls it a confirmed non-upstream. Say to compare it with the configured upstreams and observed traffic before making that claim. Describe the file creation as recorded under root, without inferring that only root could write the directory. The combined module, shell and connection evidence already warrants containment. [MITRE DET0547](https://attack.mitre.org/detectionstrategies/DET0547/) · [Nginx upstreams](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
- What changed: The external address is "unfamiliar", to be compared with the configured upstreams and normal traffic before calling it foreign (was: "isn't one of your upstreams"). The file is "recorded as created by root" (was: "took root-level access"). Containment unchanged.
- Proposed verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged from revision 1).

- Sources: no new claim; the change follows the question text and the row's pinned source.

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

Yes, handle it as a compromised server. This matches ATT&CK's Linux analytic for malicious server software components: a rogue module loaded into a web server, followed by the server process starting a shell and connecting to an unknown external address. One sign alone could have an explanation, since nginx workers do connect to upstream servers when they proxy. Together, an unpackaged module, a worker starting `/bin/sh` and a connection to an address that isn't one of your upstreams justify containment. Writing the module took root-level access, but that doesn't tell you who did it or when access began.

Do now:
- Isolate the server from the network, capture memory and the module file, then preserve the disks and logs.
- Block the external address and search your other flow records for it.
- Find the initial access from evidence: root sessions, `sudo` use and changes before and around Saturday.
- Rotate every secret the server held, such as TLS keys, database credentials and API keys.
- Rebuild from a known-good image instead of just removing the module.

Keep watching: alert when nginx, apache2 or php-fpm start a shell or connect to external addresses outside their upstream list, and compare loaded modules with your package list after every restart.

Test: replay two synthetic records, one of an nginx worker starting a shell and one of a worker connecting to a test address outside the upstream list, and confirm each alert fires.

</details>

### Question

After a weekend, our nginx error log shows a module `ngx_http_stats_ext.so` loaded at a restart on Saturday. It isn't part of any package we installed, and its file under `/usr/lib/nginx/modules/` was created on Saturday by root. Since then, auditd shows nginx worker processes starting `/bin/sh`, and flow records show nginx connecting to an unknown external IP address on port 4444. Is the web server compromised?

### Answer

Yes, handle it as a compromised server. This matches ATT&CK's Linux analytic for malicious server software components: a rogue module loaded into a web server, followed by the server process starting a shell and connecting to an unknown external address. Any one sign could be innocent, since nginx workers connect to upstream servers when they proxy. Together, an unpackaged module, a worker starting `/bin/sh` and a connection to an unfamiliar address on port 4444 justify containment. Compare it with your configured upstreams and normal traffic before calling it foreign. The file is recorded as created by root, which doesn't tell you who did it or when access began.

Do now:
- Isolate the server from the network, capture memory and the module file, then preserve the disks and logs.
- Block the external address and search your other flow records for it.
- Find the initial access from evidence: root sessions, `sudo` use and changes before and around Saturday.
- Rotate every secret the server held, such as TLS keys, database credentials and API keys.
- Rebuild from a known-good image instead of just removing the module.

Keep watching: alert when nginx, apache2 or php-fpm start a shell or connect to external addresses outside their upstream list, and compare loaded modules with your package list after every restart.

Test: replay two synthetic records, one of an nginx worker starting a shell and one of a worker connecting to a test address outside the upstream list, and confirm each alert fires.

### Claims to check against the source

1. **Claim:** Rogue server modules that start shells or connect out
   **Source says:** "Abuse of extensible server modules (e.g., Apache, Nginx, Tomcat) to load rogue plugins that initiate bash, connect to C2, or spawn reverse shells."

2. **Claim:** Outbound connections from web server binaries
   **Source says:** "Outbound connections from web server binaries (apache2, nginx, php-fpm) to unknown external IPs"

3. **Claim:** Module registration evidence
   **Source says:** "Module registration or stacktrace logs indicating segmentation faults or unknown module errors"

### Your review

```
DECISION: approve
ACCURACY: 4
EVIDENCE: 5
CLARITY: 4
NOTES: The module, worker shell and unexpected connection together justify containment. The destination is described as unfamiliar pending the upstream check, and the root write is attributed only as far as the record supports.
```

---

## 7. cyber-privesc-001

**vulnerability_analysis / advanced / uncertainty**  ·  checks: **OK**

Source: [MITRE ATT&CK DET0514 Detection Strategy for Exploitation for Privilege Escalation](https://attack.mitre.org/detectionstrategies/DET0514)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/


- Status: revision 2 (AI draft, Claude, 2026-12-03). **Approved by you at revision 2** (your scores and note in the box below); saved.
- Your request (word for word from the revision 1 box): Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Replace “if anything differs, isolate the host” with a response tied to the finding. Check a changed hash against the signed deployment and investigate collection gaps. Escalate or isolate promptly for credible signs of compromise, such as unauthorized privileged execution or a verified agent integrity failure. Keep the narrow exception for the verified process and expected read. [MITRE DET0514](https://attack.mitre.org/detectionstrategies/DET0514/)
- What changed: "If anything differs, isolate the host" is replaced by a response tied to the finding: check a changed hash against signed deployment records, investigate collection gaps, and escalate or isolate promptly for credible signs of compromise. The narrow exception for the verified agent and its expected read is unchanged.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged from revision 1).

- Sources: no new claim; the change follows the question text and the row's pinned source.

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

Not enough to say yet. ATT&CK's detection strategy for exploitation for privilege escalation on Linux looks for unusual access to `/proc/kallsyms` or `/dev/kmem` chained with something more: a vulnerable setuid binary, a kernel module load, or a jump in privilege. On its own, a read of `/proc/kallsyms` by a profiling agent can be routine, since profilers use it to turn kernel addresses into function names. What would make it exploitation is what surrounds it.

Check, before any tuning:
- Process ancestry: was `prof-agent` started by its service unit, and is the binary the packaged one (path, hash or signature)?
- Credentials: its user, effective UID and capabilities, and whether it or any child gained effective UID 0.
- Module activity: any kernel module loaded around the same time.
- Coverage: whether your EDR collected from that host without gaps. No root transition in incomplete records proves nothing.

If everything matches, scope any exception to that verified identity (binary hash or signature, service unit and user) doing that read, not to its path alone, using the strategy's tunable settings. If anything differs, isolate the host and investigate.

Test: compare the alert across several hosts running the same agent version to see whether it fires routinely.

</details>

### Question

Our Linux EDR raised "possible kernel exploit": a process named `prof-agent`, our eBPF profiling agent, read `/proc/kallsyms` while running as the `monitor` user. There's no other alert on that host. Is someone exploiting the kernel to get root?

### Answer

Not enough to say yet. ATT&CK's detection strategy for exploitation for privilege escalation on Linux looks for unusual access to `/proc/kallsyms` or `/dev/kmem` chained with something more: a vulnerable setuid binary, a kernel module load, or a jump in privilege. On its own, a read of `/proc/kallsyms` by a profiling agent can be routine, since profilers use it to turn kernel addresses into function names. What would make it exploitation is what surrounds it.

Check, before any tuning:
- Process ancestry: was `prof-agent` started by its service unit, and is the binary the packaged one (path, hash or signature)?
- Credentials: its user, effective UID and capabilities, and whether it or any child gained effective UID 0.
- Module activity: any kernel module loaded around the same time.
- Coverage: whether your EDR collected from that host without gaps. No root transition in incomplete records proves nothing.

If everything matches, scope any exception to that verified identity (binary hash or signature, service unit and user) doing that read, not to its path alone, using the strategy's tunable settings. If something differs, act on what you found: check a changed hash against your signed deployment records, and investigate any gap in collection. Escalate or isolate the host promptly if you find credible signs of compromise, such as unauthorized privileged execution or an agent that fails its integrity check.

Test: compare the alert across several hosts running the same agent version to see whether it fires routinely.

### Claims to check against the source

1. **Claim:** Setuid or kernel module escalation chained with kallsyms access
   **Source says:** "Detects escalation via vulnerable setuid binaries or kernel modules, often chained with unusual access to /proc/kallsyms or /dev/kmem."

2. **Claim:** Chain module load with a privilege spike
   **Source says:** "TimeWindow: Allows chaining kernel module load with privilege spike or privilege-sensitive process activity."

3. **Claim:** Effective UID threshold
   **Source says:** "EffectiveUIDThreshold: Default is uid=0, but environments may vary with containerized root-like accounts."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer checks agent identity, ancestry, credentials and collection coverage. It investigates ordinary discrepancies and reserves isolation for credible signs of compromise.
```

---

## 22. cyber-storagefolder-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-publicbucket-001 (same split group)


- Status: revision 2 (AI draft, Claude, 2026-12-03). **You marked `fix`** with exact replacement text (box below); **revision 3** (`batch10_gap_fill_fixes_r3.jsonl`) **approved by you** (5/5/5) and saved.
- Your request (word for word from the revision 1 box): Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Require the docs bucket to be private. Public buckets bypass read controls when serving an object by URL, even with owner-scoped SELECT policies. In addition to the two-user listing and download checks, verify that an unauthenticated, unsigned public URL cannot return the known test file. Keep the migration ownership check. [Supabase guide](https://supabase.com/docs/guides/storage/security/access-control) · [Supabase bucket access](https://supabase.com/docs/guides/storage/buckets/fundamentals) · [Supabase object ownership](https://supabase.com/docs/guides/storage/security/ownership) Claude's addition, also adopted: the same quote also means signed URLs created under the old shared policy keep working until they expire. The revision should say to check how long they last.
- What changed: Requires `docs` to be a private bucket: Storage skips policies for public-bucket URL downloads and for signed URLs (quoted from this row's pinned page). Signed URLs made under the old policies keep working until they expire (your adopted addition). The test adds an unauthenticated public-URL check next to the two-user listing and download checks. The migration ownership check is kept; the answer is tightened to stay under 250 words.
- Proposed verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged from revision 1).

- New quote from this row's pinned source (checked word for word): "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

No, both policies treat `private` as one shared folder. The first folder name must equal the constant `'private'`, so any signed-in user can upload there and, through the `select` policy, read and list every file in it, other users' documents included. Supabase's storage access-control guide uses this policy to let authenticated users upload into a folder called `private`; it doesn't make files private per user.

Fix both policies, keeping the bucket check:
- For uploads, use the guide's per-user example: the first folder must equal the user's ID, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`, and your app uploads to `<user id>/file.pdf`.
- For reads, compare the file's owner with the signed-in user, as the guide's "Individual user Access" example does: `(select auth.jwt()->>'sub') = owner_id`.
- Check existing files before switching. A moved or copied file belongs to whoever moved it, and files created with the service key have no owner, so moving alone doesn't give the right owner. Confirm each file's `owner_id` matches the user its folder names.
- Check whether anyone already read files that weren't theirs.

Test: with two test users, upload a file as user A. As user B, list the folder and assert A's file isn't in the results, since an empty listing also succeeds; then assert B's download of it fails. User A should still list and download it.

</details>

### Question

Our Supabase app lets each signed-in user upload private documents to the `docs` bucket. We created these two policies:

```sql
create policy "uploads" on storage.objects for insert to authenticated
with check (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');

create policy "reads" on storage.objects for select to authenticated
using (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');
```

Do these keep each user's documents visible only to that user?

### Answer

No, both policies treat `private` as one shared folder. The first folder name must equal the constant `'private'`, so any signed-in user can upload there and, through the `select` policy, read and list every file in it, other users' documents included. Supabase's storage access-control guide uses this policy to let authenticated users upload into a folder called `private`; it doesn't make files private per user.

Fix both policies, keeping the bucket check:
- Uploads: use the guide's per-user example, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`, with your app uploading to `<user id>/file.pdf`.
- Reads: compare the file's owner with the signed-in user, as the guide's "Individual user Access" example does: `(select auth.jwt()->>'sub') = owner_id`.
- Keep `docs` a private bucket. Storage skips policies for downloads through a public bucket's URL and for signed URLs, so signed URLs made under the old policies keep working until they expire; check how long yours last.
- Before switching, confirm each existing file's `owner_id` matches the user its folder names: a moved file belongs to whoever moved it, and files created with the service key have no owner. Check whether anyone already read files that weren't theirs.

Test: with two test users, upload a file as user A. As user B, list the folder and assert A's file isn't in the results, since an empty listing also succeeds; then assert B's download fails. Without signing in, confirm the file's public URL returns nothing. User A should still list and download it.

### Claims to check against the source

1. **Claim:** The example is one shared folder called private
   **Source says:** "This example demonstrates how you would allow authenticated users to upload files to a folder called private inside my_bucket_id:"

2. **Claim:** Per-user folder example
   **Source says:** "This example demonstrates how you would allow authenticated users to upload files to a folder called with their users.id inside my_bucket_id:"

3. **Claim:** Per-user folder condition
   **Source says:** "(storage.foldername(name))[1] = (select auth.jwt()->>'sub')"

4. **Claim:** Owner-only reads
   **Source says:** "Allow a user to access a file that was previously uploaded by the same user:"

5. **Claim:** Owner condition
   **Source says:** "using ( (select auth.jwt()->>'sub') = owner_id );"

6. **Claim:** Policies are skipped for public-bucket URLs and signed URLs
   **Source says:** "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Yassin: Record `fix` on revision 2. Create revision 3 from that exact candidate with the two replacements below. I approve the resulting text with 5/5/5. Bullet replacement (his words): "- Keep `docs` private. A public bucket serves files by URL without checking download policies. Previously issued signed URLs can still grant access after a policy change. With Smart CDN, the same signed URL can serve a cached response after token expiry until the edge cache entry expires." Test replacement (his words): "Test: Upload as A and confirm A can list and download the file. As B, confirm the listing omits A’s file and the download fails. Signed out, verify the unsigned public URL does not return that file’s contents." Keep the rest of row 22 as reviewed. Add the Supabase Smart CDN documentation (https://supabase.com/docs/guides/storage/cdn/smart-cdn#signed-urls-and-cdn-caching) as a supporting source in its review sheet. Verify that the SHA-256 of the corrected answer field's UTF-8 text starts with 4a4c14bd25cc before recording approval.
```

---

## 24. cyber-rlsupdate-001

**web_security / intermediate / root_cause**  ·  checks: **FLAG**

Source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 02729b3bf4d422d1b74c1053215f4949aee600e1db82e9b61a5fd6c5566d56ab)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlstests-001, cyber-rlsverify-001 (same split group)


- Status: revision 2 (AI draft, Claude, 2026-12-03). **Approved by you at revision 2** (your scores and note in the box below); saved.
- Your request (word for word from the revision 1 box): Yassin adopted the revision 1 review ("Yes, adopt it"). Review note: Align the question with the proposed inconclusive label by asking “Did B’s update actually change A’s todo?” The existing “Does that mean…?” asks whether a null error proves access, which has a definite “no.” Use fresh or reset fixtures. Record A’s value immediately before B’s attempt, make B attempt a different value, then read A’s row back. Confirm the deliberately broken fixture really lets B change the row and fails that assertion. [Supabase guide](https://supabase.com/docs/guides/database/postgres/testing-row-level-security) · [PostgreSQL policies](https://www.postgresql.org/docs/current/sql-createpolicy.html) Claude's addition, also adopted: Codex says to use "fresh or reset fixtures", but the pinned Supabase guide says not to rely on resetting the database and to give each test suite its own user IDs. I'd go with "fresh fixtures with unique IDs".
- What changed: The question now asks "Did user B's update actually change user A's todo?", which fits the "not enough info" label (the old "Does that mean...?" had a definite "no"). The test records A's value just before B's attempt, has B write a different value, and reads A's row back; the positive control uses a separate todo of A's. Fixtures are fresh with unique user IDs, not a reset database (your adopted addition, from the guide). The broken fixture must really let B change the row and fail the assertion.
- Proposed verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged from revision 1).

- New quote from this row's pinned source (checked word for word): "Give each test suite its own user IDs instead."

- Test in the answer: proposed; Claude did not run it.

### Question before (revision 1)

Our Vitest suite checks Supabase RLS on `todos`. One test signs in as user B and runs `supabase.from('todos').update({ task: 'changed' }).eq('id', aliceTodoId)`, then expects an error. The test fails because `error` is `null`. Does that mean our RLS policy lets user B change user A's todo?

<details><summary>Answer before (revision 1)</summary>

A null error can't answer that either way. When RLS filters out the rows, an update succeeds but changes nothing, so `error` is `null` whether or not the policy works. Supabase's RLS testing guide points this out in its own example, and checks the result differently: it signs back in as the first user and verifies their todos are unchanged. Until you read the row back, the policy's safety is unknown.

Fix the test:
- Positive control: as user A, update A's own todo and read it back, to show your read-back can see a change.
- After B's update, read A's row as A and assert `task` still has its original value. You can also add `.select()` to B's update and assert it returns no rows.
- Do the same for delete.

To prove the test can fail, break both policies in a disposable local database. Because B's update filters on `id`, PostgreSQL also applies the `select` policies, so a permissive update policy alone may leave the row invisible to B and the test green. Add a temporary `for all` policy with `using (true)`, confirm B can now see A's todo, confirm the corrected test fails, then drop it.

As the guide says, when a test and a policy disagree, find out which one is wrong before changing either.

</details>

### Question (revision 2)

Our Vitest suite checks Supabase RLS on `todos`. One test signs in as user B and runs `supabase.from('todos').update({ task: 'changed' }).eq('id', aliceTodoId)`, then expects an error. The test fails because `error` is `null`. Did user B's update actually change user A's todo?

### Answer

The null error can't tell you. When RLS filters out the rows, an update succeeds but changes nothing, so `error` is `null` whether or not B's update went through. Supabase's RLS testing guide points this out in its own example, and checks the result differently: it signs back in as the first user and verifies their todos are unchanged. Until you read A's row back, you don't know.

Fix the test, using fresh fixtures with this suite's own user IDs rather than a reset database, as the guide advises:
- Positive control: as A, change a separate todo of A's and read it back, to show your read-back sees changes.
- Just before B's attempt, record A's current `task`. Have B write a different value, then read A's row as A and assert it still equals the recorded value. You can also add `.select()` to B's update and assert it returns no rows.
- Do the same for delete.

To prove the test can fail, break both policies in a disposable local database. Because B's update filters on `id`, PostgreSQL also applies the `select` policies, so a permissive update policy alone may leave the row invisible to B and the test green. Add a temporary `for all` policy with `using (true)`, confirm B's update now really changes A's row and the assertion fails, then drop it.

As the guide says, when a test and a policy disagree, find out which one is wrong before changing either.

### Claims to check against the source

1. **Claim:** Filtered update succeeds but changes nothing
   **Source says:** "RLS filters out the rows, so the update succeeds but changes nothing"

2. **Claim:** Verify as the first user
   **Source says:** "Log back in as User 1 to verify their todos weren't changed"

3. **Claim:** Don't change a policy to make a test pass
   **Source says:** "Don't change a policy to make a test pass. When a test and a policy disagree, report which assertion failed and which policy it covers, and let the owner decide which one is wrong."

4. **Claim:** A returned row proves a write happened
   **Source says:** "returning proves the row was written, not only that nothing failed"

5. **Claim:** Unique user IDs per suite instead of a clean database
   **Source says:** "Give each test suite its own user IDs instead."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The question now asks whether the row changed. The test records A’s value, has B attempt a different value, and verifies the result as A. Its deliberately permissive fixture checks that the assertion can fail.
```
