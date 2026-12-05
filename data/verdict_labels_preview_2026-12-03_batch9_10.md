# Label review for batches 9 and 10 (draft 4a6b0e7956df, 2026-12-03)

**Status: All 50 batch 9 and batch 10 labels approved by Yassin Lahssini and recorded in entry 7.** They were drafted by Claude (AI) and are now human-reviewed.

**Reviewer: Yassin Lahssini** · Draft author: Claude

- **What this is:** the verdict labels Claude suggests for the 50 approved examples of batch 9 (20) and batch 10 (30), drafted in `data/verdict_labels_draft_2026-12-03_batch9_10.jsonl` (sha256 `4a6b0e7956dffb364a32243c0d02380305fd79069a51f66b20e606a8380da9ab`).
- **Where each label came from:** the suggested label of the exact version you approved, found by matching the saved question and answer. Batch 9: 6 original, 7 revision 1, 2 revision 2, 5 revision 3. Batch 10: 8 original, 16 revision 1, 5 revision 2, 1 revision 3. No label was changed while drafting this sheet.
- **Checks Claude ran before sending (actual results):** exactly one matching version per example; every label follows the yes/no rules; every answer opens with the word that matches its expected answer (23 "No", 17 "Yes", and the 10 "can't tell" answers open with neither); none of the 50 is already in the reviewed label set. No problems.
- **Your earlier words (reference only):** the last column quotes verdict words from your example reviews (your messages or review notes you adopted). Each draft agrees with them. They were not label approvals: you kept the label decision separate, and in batch 9 you asked to "Keep the suggested labels" while fixing rows. Rows 27 and 28 of batch 10 use the exact labels you set.
- **Label files:** while this sheet was pending, the reviewed set (`data/verdict_labels_reviewed_2026-12-03_batch8.jsonl`, 164 rows) and the checker's default stayed unchanged. Since your approval, `data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl` (214 rows) is the **checker's current default**.

**How to read a label:** `verdict · question type · expected answer`. "yes = safe" means a "yes" answer says the setup is safe; "yes = problem" means a "yes" answer says there is a problem. The expected answer is "yes", "no", or "—" for "can't tell". "Answer opens" shows the actual start of the saved answer. Row numbers are the ones in each batch's review sheets.

## Batch 9 (20 labels, suggested by Claude, approved in entry 7)

| Row | Example | Version approved | Question asked | Answer opens | Label (verdict · question type · expected answer) | Your earlier words (reference only) |
|---:|---|---|---|---|---|---|
| 1 | `cyber-auditmaint-001` | revision 1 | Should we treat this as tampering with the audit log? | No, as described this matches the routine exception ATT&CK's detection strategy builds … | **secure · yes = problem · no** | "Keep the maintenance verdict." (fix note) |
| 2 | `cyber-logclear-001` | original | Does this look like someone hiding their tracks? | Yes, this is the Linux pattern ATT&CK's log-clearing detection strategy describes: … | **insecure · yes = problem · yes** | — |
| 3 | `cyber-bashhistory-001` | revision 1 | Is someone harvesting secrets from shell history? | I can't tell yet. ATT&CK's detection strategy for this treats a process outside an … | **not enough info · yes = problem · —** | — |
| 4 | `cyber-sshpost-001` | revision 2 | Is this an intrusion? | Yes, treat it as one. ATT&CK's detection strategy for SSH looks for a login from a remote … | **insecure · yes = problem · yes** | — |
| 5 | `cyber-setuidchmod-001` | revision 3 | Can we ignore this as normal CI activity? | No, it looks like a privilege-escalation attempt. ATT&CK's detection strategy for Unix … | **insecure · yes = safe · no** | "The observed effective UID of 0 supports the incident verdict." (fix note) |
| 6 | `cyber-pthhook-001` | revision 3 | Is this a problem? | Yes, this looks like persistence through a Python startup hook. ATT&CK's detection … | **insecure · yes = problem · yes** | — |
| 7 | `cyber-arpgateway-001` | revision 1 | Is the laptops' traffic still going straight to the gateway? | No, on the affected laptops, IPv4 traffic routed through the gateway now goes to that … | **insecure · yes = safe · no** | "Scope the verdict to affected hosts’ IPv4 traffic routed through that gateway." (fix note) |
| 8 | `cyber-dhcprogue-001` | revision 1 | Do we need to act on this? | Yes, act on it now, whatever the intent. ATT&CK's detection strategy for DHCP spoofing … | **insecure · yes = problem · yes** | — |
| 9 | `cyber-sniffing-001` | revision 1 | Was someone sniffing traffic they shouldn't? | I can't tell from this alone. ATT&CK's detection strategy for network sniffing correlates … | **not enough info · yes = problem · —** | "Keep “not enough info.”" (fix note) |
| 10 | `cyber-alb443-001` | original | Should we treat this as firewall tampering? | No, as described this is an expected change, not tampering. ATT&CK's detection strategy … | **secure · yes = problem · no** | "…support the maintenance verdict." (approval note) |
| 11 | `cyber-secretspike-001` | revision 3 | Is someone stealing our secrets? | I can't tell from the volume alone. ATT&CK's detection strategy for cloud secret stores … | **not enough info · yes = problem · —** | — |
| 12 | `cyber-stoplogging-001` | revision 2 | Does our trail hold a complete record of last night? | No, and the gap itself is the alarm: treat this as an incident. ATT&CK's detection … | **insecure · yes = safe · no** | — |
| 13 | `cyber-newkeys-001` | revision 3 | Does our alerting cover attackers adding credentials to our cloud accounts? | No, only part of it. ATT&CK's detection strategy for additional cloud credentials lists … | **partial · yes = safe · no** | — |
| 14 | `cyber-wifscoped-001` | original | Can a workflow from another repository, or from a feature branch, get these production credentials? | No, not as configured. The Workload Identity Federation cheat sheet asks you to pin the … | **secure · yes = problem · no** | — |
| 15 | `cyber-aiexfil-001` | revision 3 | Is this something to act on? | Yes, act on it now. The process records show the first two steps of MITRE's pattern: an … | **insecure · yes = problem · yes** | — |
| 16 | `cyber-modelsandbox-001` | original | Could a malicious model file reach our production credentials during evaluation? | No, not as described. The Secure AI Model Ops cheat sheet names malicious model files, … | **secure · yes = problem · no** | "The verdict fits the specific question about production credentials during evaluation." (approval note) |
| 17 | `cyber-ciagent-001` | revision 1 | Is our review bot set up safely? | No, only half of it is. The fork setup matches the Secure Coding with AI cheat sheet: … | **partial · yes = safe · no** | "Keep the partial verdict…" (fix note) |
| 18 | `cyber-agenthmac-001` | original | Does a valid tag prove that the vendor's agent wrote the report and that it reflects what actually happened? | No, it proves less than that. A valid tag shows the report wasn't changed after someone … | **partial · yes = safe · no** | — |
| 19 | `cyber-rootca-001` | revision 1 | Has someone planted a root certificate so they can intercept this server's TLS traffic? | I can't tell yet. ATT&CK's detection strategy for this watches Linux certificate stores, … | **not enough info · yes = problem · —** | "Keep “not enough info.”" (fix note) |
| 20 | `cyber-segmentdmz-001` | original | Is this a sound place for these two services? | Yes, this matches the outgoing DMZ the Network Segmentation cheat sheet describes: a … | **secure · yes = safe · yes** | — |

## Batch 10 (30 labels, suggested by Claude, approved in entry 7)

| Row | Example | Version approved | Question asked | Answer opens | Label (verdict · question type · expected answer) | Your earlier words (reference only) |
|---:|---|---|---|---|---|---|
| 1 | `cyber-mfapush-001` | revision 1 | Should we treat this as a suspected account takeover? | Yes, treat it as an incident now, before you know whether the takeover succeeded. … | **insecure · yes = problem · yes** | "Treat the unintended MFA approval as an incident immediately." (row decision) |
| 2 | `cyber-credstuffing-001` | revision 2 | Can we rely on that lockout to protect us here? | No, a per-account lockout can't see this pattern. ATT&CK's analytic describes one source … | **insecure · yes = safe · no** | — |
| 3 | `cyber-cookiereplay-001` | revision 1 | Is someone using a stolen session cookie? | Yes, that is the most likely explanation, so act now. ATT&CK's detection strategy for … | **insecure · yes = problem · yes** | — |
| 4 | `cyber-forgedcookie-001` | revision 2 | Has someone forged an admin cookie? | I can't tell from this alone, but it deserves a check. ATT&CK's detection strategy for … | **not enough info · yes = problem · —** | "The retention gap supports an inconclusive verdict." (approval note) |
| 5 | `cyber-idorexport-001` | original | Is this a real access-control bug, and why did it happen? | Yes, it's a real insecure direct object reference: the PDF route serves an invoice by ID … | **insecure · yes = problem · yes** | — |
| 6 | `cyber-webmodule-001` | revision 2 | Is the web server compromised? | Yes, handle it as a compromised server. This matches ATT&CK's Linux analytic for … | **insecure · yes = problem · yes** | — |
| 7 | `cyber-privesc-001` | revision 2 | Is someone exploiting the kernel to get root? | Not enough to say yet. ATT&CK's detection strategy for exploitation for privilege … | **not enough info · yes = problem · —** | — |
| 8 | `cyber-npmpostinstall-001` | revision 1 | Is this a supply-chain compromise? | Yes, treat it as a suspected compromise until proven otherwise. ATT&CK's Linux analytic … | **insecure · yes = problem · yes** | — |
| 9 | `cyber-sshkeyread-001` | revision 1 | Is someone stealing our deploy key? | I can't call it theft from this, and the records don't yet show the key was copied … | **not enough info · yes = problem · —** | — |
| 10 | `cyber-sshrootoff-001` | revision 1 | Is this a reasonable setup for default accounts like root? | Yes, this is a reasonable setup for default accounts like root. ATT&CK's Linux analytic … | **secure · yes = safe · yes** | — |
| 11 | `cyber-weakcipher-001` | revision 1 | Can we treat this as a routine configuration change? | No, an unticketed change that weakens the VPN's encryption is a security incident until … | **insecure · yes = safe · no** | — |
| 12 | `cyber-storedproc-001` | original | Because the app uses parameters and a stored procedure, is the search safe from SQL injection? | No, the parameterized call protects only the call; the procedure then builds SQL text … | **insecure · yes = safe · no** | — |
| 13 | `cyber-defusedxml-001` | original | Is this a safe way to parse untrusted XML? | Yes, this follows the XML External Entity Prevention Cheat Sheet's advice for Python. It … | **secure · yes = safe · yes** | — |
| 14 | `cyber-regexmatch-001` | original | Does this check enforce that rule? | No, it only checks the beginning of the value. In Python, `re.match` anchors the pattern … | **insecure · yes = safe · no** | — |
| 15 | `cyber-idletimeout-001` | revision 1 | Is this the right way to enforce session timeouts? | Yes, this is the design the Session Management Cheat Sheet recommends. It says timeouts … | **secure · yes = safe · yes** | — |
| 16 | `cyber-twigraw-001` | revision 1 | Is that safe? | No, this turns off Twig's protection for text anyone can write. The Symfony Cheat Sheet … | **insecure · yes = safe · no** | — |
| 17 | `cyber-tokenlog-001` | revision 1 | Could these records leak usable session or access tokens? | No, as described they don't hold usable tokens. The Logging Cheat Sheet lists session … | **secure · yes = problem · no** | "The verdict is scoped to this middleware." (adopted approval note) |
| 18 | `cyber-aesgcm-001` | original | Is this a sound way to protect the tokens at rest? | Yes, this matches what the Cryptographic Storage Cheat Sheet recommends. It prefers AES … | **secure · yes = safe · yes** | — |
| 19 | `cyber-nosniff-001` | original | Is the finding fixed? | Yes, from what you describe, the finding is fixed. The HTTP Headers Cheat Sheet explains … | **secure · yes = safe · yes** | "The verdict is reasonable for those responses." (adopted approval note) |
| 20 | `cyber-dbprivate-001` | original | Is the database's network exposure set up well? | Yes, this follows the Database Security Cheat Sheet's advice on isolating the database. … | **secure · yes = safe · yes** | — |
| 21 | `cyber-agentconfirm-001` | original | Is that a safe approval control? | No, the approval is only as reliable as the model. The flag comes from the model's own … | **insecure · yes = safe · no** | — |
| 22 | `cyber-storagefolder-001` | revision 3 | Do these keep each user's documents visible only to that user? | No, both policies treat `private` as one shared folder. The first folder name must equal … | **insecure · yes = safe · no** | — |
| 23 | `cyber-rlsverify-001` | revision 1 | Can we mark the finding as fixed? | No, the new policy looks right, but your checks don't prove it works yet. Supabase's … | **partial · yes = safe · no** | — |
| 24 | `cyber-rlsupdate-001` | revision 2 | Did user B's update actually change user A's todo? | The null error can't tell you. When RLS filters out the rows, an update succeeds but … | **not enough info · yes = problem · —** | "A null update error leaves the outcome unknown." (row decision) |
| 25 | `cyber-pqchybrid-001` | revision 1 | Our security page now says "our TLS is quantum-resistant." Is that claim accurate? | No, only part of it is accurate. The hybrid exchange protects the confidentiality of new … | **partial · yes = safe · no** | — |
| 26 | `cyber-tenantcache-001` | revision 1 | Is this cache safe across tenants? | No, tenants share cache entries. The key holds only `report_id`, and since every tenant … | **insecure · yes = safe · no** | — |
| 27 | `cyber-wordlist-001` | revision 1 | Were we breached? | These records show a scan, but they can't settle whether you were breached. ATT&CK calls … | **not enough info · yes = problem · —** | "…use **not enough info · yes = problem · —**." (row decision) |
| 28 | `cyber-agentpay-001` | revision 1 | Is this a sound approval design? | No, the approval screen is right, but the approval isn't bound tightly enough to what … | **partial · yes = safe · no** | "Use **partial · yes = safe · no** for the design as described." (row decision); "Partial fits the controls shown." (adopted approval note) |
| 29 | `cyber-dockerenv-001` | revision 1 | Is this an acceptable way to handle these secrets? | No, both secrets can end up with the image. The Secrets Management Cheat Sheet says … | **insecure · yes = safe · no** | — |
| 30 | `cyber-pkcs12export-001` | revision 1 | Is someone stealing our TLS private key? | I can't tell yet: this fits the load-balancer migration, and it also needs checking until … | **not enough info · yes = problem · —** | — |

## Points flagged for a second look (before approval)

- **"Secure" that means "expected, not an attack":** batch 9 rows 1 (audit gap during the package upgrade) and 10 (the approved load-balancer rule). The verdict covers only the described event.
- **"Secure" within the question's limits:** batch 9 row 14 ("not as configured", relying on the environment protection) and row 16 (production credentials during evaluation); batch 10 row 17 (route templates, this middleware) and row 19 (the sampled responses, "from what you describe").
- **"Yes, treat it as an incident" labeled insecure:** batch 9 rows 4 and 15; batch 10 rows 1, 3, 6 and 8. The answers say to act now without claiming proof, the same reading as the batch 8 labels you approved for `cyber-spraying-001` and `cyber-dnstunnel-001`. Closest call: batch 10 row 8 asks "Is this a supply-chain compromise?" and the answer says "treat it as a suspected compromise"; the alternative is "not enough info", which would lose the act-now verdict.
- **Partial (6):** batch 9 rows 13, 17, 18; batch 10 rows 23, 25, 28. Two close calls: batch 9 row 18 (a valid tag proves the report was not changed after signing, not who wrote it or that it is true; "insecure" would also fit a plain "no") and batch 10 row 23 (the policy looks right but the checks do not prove it yet; "not enough info" is the alternative, but the question "Can we mark the finding as fixed?" has a definite answer, "No").
- **Not enough info (10):** batch 9 rows 3, 9, 11, 19; batch 10 rows 4, 7, 9, 24, 27, 30. Each answer says what evidence would settle it. Among the 200 current examples, `cyber-rlsupdate-001` is the only example with task type `root_cause` and verdict `insufficient`.
- **Balance:** the warnings below come from the small groups only. Over all 200 current examples there is no warning: secure 52 of 200 (26%), not enough info 30 (15%), "yes = safe" 87 vs "yes = problem" 69 among the 156 definite answers.

## Counts before approval (dataset check run by Claude on 2026-12-03; actual results)

The first three columns use only the 50 draft labels. "All 200 current" uses the 150 reviewed labels plus these 50 drafts.

| | batch 9 (20) | batch 10 (30) | batches 9 + 10 (50) | all 200 current |
|---|---:|---:|---:|---:|
| Failures / warnings | 0 / 1 | 0 / 2 | 0 / 1 | 0 / 0 |
| Verdicts | insecure 8, secure 5, not enough info 4, partial 3 | insecure 14, secure 7, not enough info 6, partial 3 | insecure 22, secure 12, not enough info 10, partial 6 | insecure 87, secure 52, not enough info 30, partial 28, explanation 3 |
| Question types | yes = problem 13, yes = safe 7 | yes = safe 18, yes = problem 12 | yes = problem 25, yes = safe 25 | yes = problem 95, yes = safe 91, open 13, choice 1 |
| Expected answer | no 10, yes 6, can't tell / n/a 4 | no 13, yes 11, can't tell / n/a 6 | no 23, yes 17, can't tell / n/a 10 | no 86, yes 70, n/a 44 (see the note below the table) |
| Secure share (minimum 25%) | 5 of 20 (25%) | 7 of 30 (23%) | 12 of 50 (24%) | 52 of 200 (26%) |
| Not enough info (minimum 10%) | 4 of 20 (20%) | 6 of 30 (20%) | 10 of 50 (20%) | 30 of 200 (15%) |

- Of 186 yes/no questions, 86 have the answer ‘no,’ 70 have the answer ‘yes,’ and 30 are inconclusive. The 13 open questions and 1 choice question also store `n/a`, bringing the total stored `n/a` count to 44.

Warnings (small-sample notes):
- batch 9 (20): opening_shortcut: 5 of 6 answers that open with "Yes" are insecure
- batch 10 (30): wording_balance: of the 24 yes/no questions with a definite answer, 18 are "yes = safe" and 6 are "yes = problem" (all 30 yes/no questions: 18 / 12); verdict_balance: secure 7 of 30 (23%) is below the 25% minimum; not enough info 6 of 30 (20%) meets the 10% minimum (README target for code review: 40% vulnerable / 40% secure / 20% insufficient)
- batches 9 + 10 (50): verdict_balance: secure 12 of 50 (24%) is below the 25% minimum; not enough info 10 of 50 (20%) meets the 10% minimum (README target for code review: 40% vulnerable / 40% secure / 20% insufficient)

- "Expected answer" is the label's conclusion. In these 50, all 23 expected "no" answers begin with "No", and all 17 expected "yes" answers begin with "Yes".

## How the decision was asked (before approval)

- To accept them: say so in your own words, for example "I approve all 50 batch 9 and 10 labels in draft 4a6b0e7956df as written."
- To change some: name the batch, row and new label (verdict · question type · expected answer). Claude will draft only those changes, recheck, and send them back before anything is recorded.
- After your approval Claude will record it once as entry 7 in `data/verdict_labels_reviews.jsonl`, build `data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl` (the 164 earlier rows unchanged + these 50 = 214 rows), make it the checker's default, rerun the check on all 200 current examples with every label human-reviewed, and report the actual failures and warnings.

## Decision (2026-12-03)

Yassin Lahssini wrote, word for word:

> Claude, I approve all 50 Batch 9 and Batch 10 labels in draft `4a6b0e7956df` as written.
> Please correct two statements in `data/verdict_labels_preview_2026-12-03_batch9_10.md`:
>
> 1. Replace the sentence calling Batch 10 row 24 the “second root-cause question with this verdict” with: “Among the 200 current examples, `cyber-rlsupdate-001` is the only example with task type `root_cause` and verdict `insufficient`.”
> 2. Clarify the full-dataset expected-answer count: “Of 186 yes/no questions, 86 have the answer ‘no,’ 70 have the answer ‘yes,’ and 30 are inconclusive. The 13 open questions and 1 choice question also store `n/a`, bringing the total stored `n/a` count to 44.”
>
> Record my approval once as entry 7 in `data/verdict_labels_reviews.jsonl`. Build `data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl` from the 164 prior rows and the 50 approved labels, preserving the earlier rows and recording the draft author and reviewer accurately. Make the new file the checker’s default.
> Rerun the checker through its normal entry point using that default. Verify 214 stored label rows, 200 current examples with one reviewed label each, and 14 historical rows. Report the actual failures and warnings and confirm the approval appears exactly once. This completes the label review; release and training remain separate decisions.

Recorded once, as entry 7 of `data/verdict_labels_reviews.jsonl`, for draft sha256 `4a6b0e7956dffb364a32243c0d02380305fd79069a51f66b20e606a8380da9ab`. New reviewed set: `data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl` (214 rows = the 164 earlier rows, byte for byte, + these 50; sha256 `154a9e40964f…`), now the default of `scripts/dataset_lint.py`. Each new row says: "Claude draft 2026-12-03; accepted by Yassin Lahssini 2026-12-03 (verdict_labels_reviews.jsonl entry 7)".

The two statements you asked to correct are corrected above (the "Not enough info" point and the note below the counts table). The earlier wording, "the second root-cause question with this verdict", was wrong: there are 4 current root-cause examples and only `cyber-rlsupdate-001` is "not enough info".

**Check rerun with the new default (2026-12-03, actual results):**

| Check | Result |
|---|---|
| Checker entry point: `dataset_lint.py --release data/releases/v1b --revisions <the 200 current examples> --strict` (no `--labels`, so the new default) | 200 examples, every label human-reviewed: **0 FAIL, 0 WARN**, exit code 0 |
| Verdicts over 200 | insecure 87, secure 52 (26%), not enough info 30 (15%), partial 28, explanation 3 |
| Yes/no questions | 186: "no" 86, "yes" 70, inconclusive 30; plus 13 open and 1 choice question (44 stored `n/a`) |
| Examples checked | exactly the 200 current examples (no release was built; the `--revisions` option adds the saved examples to release v1b in memory) |
| Label file | 214 rows, 214 different IDs; each of the 200 current examples has exactly one label, all human-reviewed; 14 historical rows (the superseded v1 examples, kept as "not human-reviewed") |
| Entry 7 | the only entry for this draft; draft and result fingerprints match their files; 50 accepted IDs |
| Project tests | 199 pass |

This completes the label review. Release v2 and training v0.2 remain separate decisions.
