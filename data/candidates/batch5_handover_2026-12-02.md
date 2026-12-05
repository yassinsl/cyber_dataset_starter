# Batch 5 handover (2026-12-02, updated after revision 3 and the Codex score correction, then approved)

**Update (2026-12-02): all 20 rows below were approved by Yassin and saved** (20 newly saved, 0 already present, 0 discrepancies). See `data/candidates/batch5_approval_2026-12-02.md` for his message, the scores and the Codex attribution. The "Remaining action" column is now done; the batch 5 dataset labels are still pending (separate decision).

One row per example (original batch row numbers), each at the version to review. Nothing in batch 5 is saved to `data/briefs.jsonl` or `data/reviews.jsonl` yet.
Every answer is an AI draft (Claude). Every test in the answers is **proposed and was not run**.
**Codex recommendations** are AI feedback, attributed to Codex in the sheets, outside the review boxes; they are not your review.
Scores are accuracy / evidence / clarity. Codex recommended approving all 20 current versions.

Files:
- **original:** `batch5_attack_mitigations.jsonl`; sheet `batch5_attack_mitigations_review.md` (holds your 20 decisions and notes from 2026-11-29)
- **revision 1:** `batch5_attack_mitigations_fixes.jsonl`; sheet `batch5_attack_mitigations_fixes_review.md`
- **revision 2:** `batch5_attack_mitigations_fixes_r2.jsonl`; sheet `batch5_attack_mitigations_fixes_r2_review.md`
- **revision 3:** `batch5_attack_mitigations_fixes_r3.jsonl`; sheet `batch5_attack_mitigations_fixes_r3_review.md` (adlogon only)
- **one form for all 20:** `batch5_review_form_2026-12-02.md`

| # | Example ID | Version to review | Status | Codex recommendation (latest; AI) | Source | Remaining action |
|---|---|---|---|---|---|---|
| 1 | cyber-vulnscan-001 | original | You approved (decision and note recorded); not saved | approve, 5/5/4 | [M1016](https://attack.mitre.org/mitigations/M1016/) | Your three scores |
| 2 | cyber-patchgap-001 | original | You approved; not saved | approve, 5/5/5 | [M1051](https://attack.mitre.org/mitigations/M1051/) | Your three scores |
| 3 | cyber-virtualpatch-001 | revision 1 | Your decision needed | approve, 5/5/5 | [M1050](https://attack.mitre.org/mitigations/M1050/) | Your decision, scores and note |
| 4 | cyber-ipssig-001 | revision 1 | Your decision needed | approve, 5/5/5 | [M1031](https://attack.mitre.org/mitigations/M1031/) | Your decision, scores and note |
| 5 | cyber-netsegment-001 | original | You approved; not saved | approve, 5/5/4 | [M1030](https://attack.mitre.org/mitigations/M1030/) | Your three scores |
| 6 | cyber-dockerapi-001 | revision 2 | Your decision needed; evidence note corrected in the sheet (answer unchanged) | approve, 5/5/5 (earlier 5/4/5, before the evidence note was corrected) | [M1035](https://attack.mitre.org/mitigations/M1035/) | Your decision, scores and note |
| 7 | cyber-egress-001 | revision 2 | Your decision needed | approve, 5/5/5 (also 5/5/5 earlier) | [M1037](https://attack.mitre.org/mitigations/M1037/) | Your decision, scores and note |
| 8 | cyber-tlsinspect-001 | revision 2 | Your decision needed | approve, 5/5/5 (also 5/5/5 earlier) | [M1020](https://attack.mitre.org/mitigations/M1020/) | Your decision, scores and note |
| 9 | cyber-mfa-001 | revision 2 | Your decision needed | approve, 5/5/5 (also 5/5/5 earlier) | [M1032](https://attack.mitre.org/mitigations/M1032/) | Your decision, scores and note |
| 10 | cyber-lockout-001 | revision 2 | Your decision needed | approve, 5/5/5 (also 5/5/5 earlier) | [M1036](https://attack.mitre.org/mitigations/M1036/) | Your decision, scores and note |
| 11 | cyber-localadmin-001 | revision 1 | Your decision needed | approve, 5/5/5 | [M1026](https://attack.mitre.org/mitigations/M1026/) | Your decision, scores and note |
| 12 | cyber-adlogon-001 | **revision 3** | Your decision needed; question reworded (your text); answer and label unchanged | approve, 5/5/5 for revision 3 (revision 2 had 5/5/4) | [M1015](https://attack.mitre.org/mitigations/M1015/) | Your decision, scores and note |
| 13 | cyber-kerberosaes-001 | revision 1 | Your decision needed | approve, 5/5/5 | [M1041](https://attack.mitre.org/mitigations/M1041/) | Your decision, scores and note |
| 14 | cyber-devicepass-001 | original | You approved; not saved | approve, 5/5/4 | [M1043](https://attack.mitre.org/mitigations/M1043/) | Your three scores |
| 15 | cyber-oobcomms-001 | revision 1 | Your decision needed | approve, 5/5/5 | [M1060](https://attack.mitre.org/mitigations/M1060/) | Your decision, scores and note |
| 16 | cyber-logforward-001 | revision 2 | Your decision needed | approve, 5/5/5 (also 5/5/5 earlier) | [M1029](https://attack.mitre.org/mitigations/M1029/) | Your decision, scores and note |
| 17 | cyber-cipin-001 | revision 2 | Your decision needed | approve, 5/5/5 (also 5/5/5 earlier) | [M1013](https://attack.mitre.org/mitigations/M1013/) | Your decision, scores and note |
| 18 | cyber-secdefaults-001 | original | You approved; not saved | approve, 5/5/5 | [M1054](https://attack.mitre.org/mitigations/M1054/) | Your three scores |
| 19 | cyber-threatintel-001 | revision 2 | Your decision needed | approve, 5/5/5 (also 5/5/5 earlier) | [M1019](https://attack.mitre.org/mitigations/M1019/) | Your decision, scores and note |
| 20 | cyber-secureboot-001 | revision 1 | Your decision needed | approve, 5/5/5 | [M1046](https://attack.mitre.org/mitigations/M1046/) | Your decision, scores and note |

Why two Codex scores changed: dockerapi's evidence note was corrected with [Docker daemon access](https://docs.docker.com/engine/security/protect-access/) and
[Docker rootless mode](https://docs.docker.com/engine/security/rootless/); adlogon's question now names the two rights required by
[Microsoft password hash synchronization](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/how-to-connect-password-hash-synchronization).

How saving works (`scripts/candidates.py`): `approve` needs three scores from 1 to 5, each at least 4, and a note of at least 20 characters; `fix` or an empty decision keeps a row pending, and scores may be left blank.

All sources: MITRE ATT&CK v20.1, pinned release (attack-stix-data commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7), license LicenseRef-MITRE-ATTACK,
with the copyright line and license text in every sheet block.

## Actual checker results (2026-12-02, `candidates.py check`)
- Revision 2 (9 rows): 0 FAIL, 0 FLAG.
- Revision 3 (1 row, adlogon): 0 FAIL, 0 FLAG. Only the question changed; the sheet shows the exact saved question.
- Combined set of 20 (one version per id, as in the table, adlogon at revision 3): 0 FAIL, 0 FLAG. Each id appears exactly once.
- ATT&CK quotes: revision 2, 44 of 44; revision 3, 6 of 6; all word for word and on the live MITRE pages.
- Supplemental Ctrl+F texts: revision 2 sheet, 30 of 30 from 16 pages (was 28 of 28 from 15, before the dockerapi evidence correction added Docker's certificate warning and rootless-mode page);
  revision 3 sheet, 1 of 1 (Microsoft, password hash synchronization).
- Labels: all 20 follow the yes/no rules, and every answer opens with the word its label expects. No label changed in revisions 2 or 3.
  The only label change in batch 5 is `cyber-virtualpatch-001` in revision 1: "yes = problem · no" became "yes = safe · yes", because the question was narrowed; the verdict stays secure.
- Wording deviation: `cyber-cipin-001` opens "Yes, unversioned ..." instead of "Yes. Unversioned ...", because the checker fails a first sentence that is only "Yes." (`bare_opening`).

## Projected balance (hypothetical, not a result)
Only if all 20 are approved as listed and their suggested labels are later accepted, the dataset check over 90 examples would give
0 failures and 0 warnings: secure 23, insecure 39, partial 15, not enough info 10, explanation 3; 66 definite yes/no answers, 35 "no" and 31 "yes" (53% "no").
