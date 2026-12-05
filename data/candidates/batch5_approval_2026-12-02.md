# Batch 5 approval record (2026-12-02)

- **Reviewer:** Yassin Lahssini (human review). He approved all 20 selected batch 5 examples and adopted the scores and notes below as his review decisions.
- **Attribution (as he asked):** the source and consistency checks behind these scores and notes were performed by **Codex** (AI). Yassin adopted them as his own decisions.
  `data/reviews.jsonl` has no field for this, so this record keeps it; the review rows carry his name, scores and notes.
- **Saved with the normal workflow:** decisions written into the empty review boxes of the sheet holding each selected version, then
  `python scripts/candidates.py apply --candidates <file> --reviewer "Yassin Lahssini"` once per sheet. Recorded by Claude, copying his decisions; Claude made no decision.
- **Before saving:** none of the 20 ids was in `briefs.jsonl`, `reviews.jsonl` or `rejected.jsonl` (84 rows each in briefs and reviews).
- **Result:** 20 newly saved, 0 already present, 0 discrepancies. `briefs.jsonl` and `reviews.jsonl` now have 104 rows each (sha256 `8e3adf5dbebe…`, `a05d1395396a…`).
  A retry of all four saves added nothing (every id skipped as already applied).
- **Not decided here:** the batch 5 dataset labels stay pending (a separate decision). The scenario tests in the answers stay proposed; none was run.

| Row | Example ID | Version saved | Candidate file | Scores (acc/evid/clar) | Note |
|---|---|---|---|---|---|
| 1 | cyber-vulnscan-001 | original | `batch5_attack_mitigations.jsonl` | 5/5/4 | his note of 2026-11-29 (kept) |
| 2 | cyber-patchgap-001 | original | `batch5_attack_mitigations.jsonl` | 5/5/5 | his note of 2026-11-29 (kept) |
| 3 | cyber-virtualpatch-001 | revision 1 | `batch5_attack_mitigations_fixes.jsonl` | 5/5/5 | new note (below) |
| 4 | cyber-ipssig-001 | revision 1 | `batch5_attack_mitigations_fixes.jsonl` | 5/5/5 | new note |
| 5 | cyber-netsegment-001 | original | `batch5_attack_mitigations.jsonl` | 5/5/4 | his note of 2026-11-29 (kept) |
| 6 | cyber-dockerapi-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 7 | cyber-egress-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 8 | cyber-tlsinspect-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 9 | cyber-mfa-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 10 | cyber-lockout-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 11 | cyber-localadmin-001 | revision 1 | `batch5_attack_mitigations_fixes.jsonl` | 5/5/5 | new note |
| 12 | cyber-adlogon-001 | revision 3 | `batch5_attack_mitigations_fixes_r3.jsonl` | 5/5/5 | new note |
| 13 | cyber-kerberosaes-001 | revision 1 | `batch5_attack_mitigations_fixes.jsonl` | 5/5/5 | new note |
| 14 | cyber-devicepass-001 | original | `batch5_attack_mitigations.jsonl` | 5/5/4 | his note of 2026-11-29 (kept) |
| 15 | cyber-oobcomms-001 | revision 1 | `batch5_attack_mitigations_fixes.jsonl` | 5/5/5 | new note |
| 16 | cyber-logforward-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 17 | cyber-cipin-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 18 | cyber-secdefaults-001 | original | `batch5_attack_mitigations.jsonl` | 5/5/5 | his note of 2026-11-29 (kept) |
| 19 | cyber-threatintel-001 | revision 2 | `batch5_attack_mitigations_fixes_r2.jsonl` | 5/5/5 | new note |
| 20 | cyber-secureboot-001 | revision 1 | `batch5_attack_mitigations_fixes.jsonl` | 5/5/5 | new note |

Every saved row was checked against its selected version: question and answer identical, source fingerprint, status approved, scores, note,
reviewer "Yassin Lahssini", and the license block (MITRE ATT&CK pinned copyright line and license, from `candidates.py license_for`).

## His message, word for word

> I approve the 20 examples selected in `data/candidates/batch5_review_form_2026-12-02.md`. I adopt the scores and notes below as my review decisions. Codex performed the source and consistency checks. Please preserve that attribution.
>
> Work in `/Users/mac/vibeguard/cyber_dataset_starter`. Use the **original batch row numbers** below and match by example ID when applying decisions to the revision sheets. Scores are in **accuracy / evidence / clarity** order.
>
> **Five existing approvals — add scores only.** Preserve my recorded decisions and notes.
>
> | Row | Example | Scores |
> |---|---|---|
> | 1 | `vulnscan` | 5/5/4 |
> | 2 | `patchgap` | 5/5/5 |
> | 5 | `netsegment` | 5/5/4 |
> | 14 | `devicepass` | 5/5/4 |
> | 18 | `secdefaults` | 5/5/5 |
>
> **Fifteen approvals — each receives 5/5/5.** Use the selected version and note shown below.
>
> | Row | Example | Version | Approval note |
> |---|---|---|---|
> | 3 | `virtualpatch` | Revision 1 | The verdict is limited to the temporary WAF control. The scenario verifies route coverage, blocking of the published pattern and retesting before rule removal. |
> | 4 | `ipssig` | Revision 1 | The answer explains what signature updates can block and why unmatched command-and-control traffic can still pass. |
> | 6 | `dockerapi` | Revision 2 | The test checks Docker API reachability while allowing SSH administration. The corrected evidence supports the host-root warning for unrestricted access to a rootful daemon. |
> | 7 | `egress` | Revision 2 | The explanation matches the IPv4 rules for public TCP 443, bastion-only SSH, the three outbound destinations, loopback and connection tracking. |
> | 8 | `tlsinspect` | Revision 2 | The answer covers client trust, protection of the private signing key, upstream certificate validation and sensitive-site exclusions. |
> | 9 | `mfa` | Revision 2 | The scenario explicitly requires key possession and user verification, and the sign-in service enforces both. |
> | 10 | `lockout` | Revision 2 | The answer accounts for customer, workforce and service accounts. It correctly scopes the threshold of ten to Windows guidance. |
> | 11 | `localadmin` | Revision 1 | The fix removes the inherited fleet-wide grant. The test checks the technician’s everyday account and the support account on assigned and unassigned workstations. |
> | 12 | `adlogon` | Revision 3 | The question names the two permissions needed for password hash synchronization. Reviewing holders of each separately includes accounts that hold only one. |
> | 13 | `kerberosaes` | Revision 1 | The answer identifies the SNMP algorithms. A successful SNMPv3 query establishes reachability before the SNMPv2c check. |
> | 15 | `oobcomms` | Revision 1 | The exercise checks whether responders can communicate during a corporate sign-in outage and whether the bridge refuses an unlisted caller. |
> | 16 | `logforward` | Revision 2 | The test checks recovery and retention separately. The retention check identifies the protected version and uses a role otherwise authorized to delete it. |
> | 17 | `cipin` | Revision 2 | The answer explains how dependencies can change between builds. The test compares Python packages and action commits with their respective pins. |
> | 19 | `threatintel` | Revision 2 | The answer limits its conclusion to the sampled matches and identifies the additional evidence needed to judge the program. |
> | 20 | `secureboot` | Revision 1 | The answer distinguishes boot enforcement, TPM measurements and attestation policy. The proposed test checks both alerting and boot refusal. |
>
> Use the project’s normal save workflow. First check which IDs are already saved so a retry cannot create duplicates. After saving, verify that all 20 selected versions appear exactly once, with the approved question and answer, scores, note, reviewer attribution and license. Report how many were newly saved, how many were already present, and any discrepancy.
>
> This approval covers the examples. Keep the separate dataset-label decision pending and keep the scenario tests marked as proposed.
