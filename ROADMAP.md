# Roadmap: every task to finish the project

Written 2026-11-18, 21:55. Update the checkboxes as you go.

## What "finished" means
**v1.0:** 1,000 human-reviewed examples. A Qwen 1.5B model fine-tuned on them, measured four ways (base, base+RAG, fine-tuned, fine-tuned+RAG),
exported to Ollama on your Mac, and used by VibeGuard to explain its findings.
VibeGuard keeps the permission gate, and the model never scans or attacks anything.
(The VibeGuard part, Phase 6, is my assumption about where the model will be used. Tell me if it's for something else.)

## How far we are: about 30% (updated 2026-12-05 after v0.2 was trained, compared on Kaggle and blind-scored by Claude; Phase 1 closed 2026-11-26 by Yassin; see `results/pilot_v0.1.md`, section "Task 6")

```
[██████░░░░░░░░░░░░░░]  ≈ 30% of the total work (estimate)
```

| Phase | What | Work (hours, estimate) | Done |
|---|---|---:|---:|
| 0 | Tools, scripts, sources, tests | 15 | **100%** |
| 1 | v0.1 pilot: 30 examples, first training, blind compare, corrections | 14 | **100%** ✅ (closed 2026-11-26) |
| 2 | v0.2: 200 examples, 50 held-out questions, second training | 25 | about 91% (200 of 200 examples and labels; release v2 approved by Yassin 2026-12-04; uploaded, trained and compared on Kaggle 2026-12-05; blind scoring done by Claude 2026-12-05, pending Yassin's review) |
| 3 | v1.0 data: examples 201 to 1,000 | 90 | 0% |
| 4 | v1.0 training plus the 4-way evaluation | 10 | 0% |
| 5 | Export to Ollama (merge, GGUF, quantize) | 6 | 0% |
| 6 | RAG and connecting it to VibeGuard | 12 | 0% |
| | **Total** | **≈ 172** | **≈ 52 h done, about 30%** |

**The honest picture:**
- The machine is built: collectors, checks, review tool, release, Kaggle training and the blind compare all work.
- What's left is mostly **reviewing examples**: 200 of 1,000 are done (20%).
- At 5 to 8 minutes each, the other 800 take about **70 to 110 hours of your time**.
- At 2 hours a day, that's about **5 to 8 weeks**.

### Data progress (200 current approved examples, 2026-12-03)
| Category | Now | Target | % |
|---|---:|---:|---:|
| web_security | 32 | 170 | 19% |
| identity_security | 22 | 110 | 20% |
| secure_coding | 20 | 110 | 18% |
| network_security | 20 | 100 | 20% |
| cryptography | 15 | 80 | 19% |
| incident_response | 18 | 90 | 20% |
| ai_security | 13 | 50 | 26% |
| linux_security | 23 | 130 | 18% |
| vulnerability_analysis | 19 | 100 | 19% |
| malware_defense | 18 | 60 | 30% |
| **Total** | **200** | **1,000** | **20%** |

| Other targets | Now | Target |
|---|---:|---:|
| Multi-turn conversations | 0 | 100 |
| Tool traces | 0 | 80 |
| Difficulty (beginner / intermediate / advanced) | 42 / 121 / 37 | 300 / 500 / 200 |
| Held-out test questions (never trained on) | 64 questions in 30 case families (30 in `heldout_questions.jsonl`, 34 in `heldout_paired.jsonl`); 40 added 2026-12-02, all confirmed | 50 for v0.2 |
| Code-review answers: vulnerable / secure / not enough info | 54 answers, all with reviewed labels: insecure 30 (56%), secure 21 (39%), partial 2, not enough info 1 | 40% / 40% / 20% |

---

## Phase 0: tools and sources (100%)
- [x] Project venv, data requirements, 47 passing tests
- [x] Collectors (OWASP, Hugging Face Trendyol, ATT&CK, GitHub, NVD)
- [x] `candidates.py`: check, terminal review, apply, rebuild
- [x] `preprocess.py release`: grouped split, leakage keys, frozen benchmarks
- [x] `train.py` working on Kaggle (transformers 5), `kaggle_compare.py` blind A/B

## Phase 1: v0.1 pilot ✅ (100%: closed by Yassin on 2026-11-26, "Close Phase 1"; one review item moved to Phase 2)

**Phase 1 corrections (2026-11-20):** see `results/phase1_completion_report.md`
- [x] Scoring rule v2 (score and verdict agree): v0.1 is **6 base / 6 tuned / 1 uncertain**, no measurable difference (Wilcoxon p = 0.45)
- [x] Overfitting claim corrected; limits of 3 validation rows documented; truncation measured (16 of 26 answers cut at 512 tokens, base 11, tuned 5)
- [x] Masking, tokens, duplicates, leakage, reproducibility validated (`results/phase1_validation/`); model revision pinned
- [x] Compare upgraded: 2048 tokens, truncation recorded, one recorded config, VERDICT boxes, paired questions
- [x] 14 corrected examples drafted (`data/candidates/phase1_revisions.jsonl`); 14 paired questions drafted (`data/heldout_paired.jsonl`)
- [x] **Yassin reviewed the 14 revisions** (2026-11-26): all 14 approved, example 2 after his fix to the PIE and RELRO sentences. Rebuilt and released `data/releases/v1b` (30 examples, 24 / 3 / 3, same split groups as v1, `dataset_lint.py`: 0 FAIL, against 11 in v1)
- [x] **Yassin confirmed the expected verdicts** of the 24 held-out/paired questions (`human_review.jsonl` entries 3–7)
- [ ] → **moved to Phase 2:** the 44 verdict labels in `data/verdict_labels.jsonl` are still Claude drafts, not reviewed by Yassin. The lint's balance warnings use them.
- [x] **One Kaggle cell:** the v0.1 adapter at 2048 tokens on 27 questions (`results/pilot_v0.1/compare_2048/`)
- [x] **Task 6 (2026-11-26):** scores r6 (AI scores by Claude with 74 corrections accepted by Yassin), sign-off `human_review.jsonl` entry 12, unblinded. Base 25.3 vs tuned 18.6 mean score; family difference −5.7 (95% CI −11.6 to +0.3), inconclusive. False assurances (D1): base 8, tuned 4. Acceptable answers: 0 and 0. See `results/pilot_v0.1.md`, section "Task 6"
- [x] Decision: `~/brain/40-decisions/2026-11-26-close-phase-1.md`

**First pass (2026-11-19):**
- [x] 30 approved examples from 30 different documents
- [x] 10 held-out questions, release `data/releases/v1` (24 / 3 / 3)
- [x] Trained on a Kaggle T4, and the 3 health checks passed
- [x] Blind compare ran, outputs on the Mac, pre-check written
- [x] Scored all 13 questions blind (`compare/blind_eval.md`), confirmed by Yassin
- [x] Tally (rule v1, superseded): base 7 / tuned 5 / 1 uncertain. Under rule v2: 6 / 6 / 1.
- [x] `results/pilot_v0.1.md` filled in
- [x] Decision: `~/brain/40-decisions/2026-11-19-pilot-v0.1-result.md`. Grow to v0.2 with two new data rules (below).

**What the pilot taught us:**
- The fine-tune copied the format: shorter answers that open with "No."/"Yes.".
- But it copied the verdict *word*, not its meaning. That caused confident wrong verdicts: 5 false assurances against 3 for base.
- **On 27 questions at 2048 tokens (2026-11-26)**, no evidence that training helped:
  - the tuned model gave fewer false assurances (4 vs 8) and slightly more correct verdicts;
  - but its explanations were worse ("no hallucination" 20.6 vs 30.4);
  - none of these differences is statistically shown with 13 families.

## Phase 2: v0.2, about 200 examples (about 91%: 200 of 200 approved, all 200 with reviewed labels; held-out set done; release v2 approved by Yassin 2026-12-04; uploaded, trained and compared on Kaggle 2026-12-05; blind scoring done by Claude 2026-12-05, pending Yassin's review)
- [x] **Carried over from Phase 1: Yassin reviewed the verdict labels** (2026-11-26):
  - the 30 current v1b labels are accepted (#9 hsts changed to explanation);
  - the 14 older ones are marked superseded for v1b and stay Claude drafts.
  - Decision: `data/verdict_labels_reviews.jsonl`. Labels: `data/verdict_labels_reviewed.jsonl` (the checker's default).
  - Strict v1b check: 0 FAIL, 1 WARN (verdict balance).
- [ ] **New data rule 1 (from the pilot):** write every verdict as a full sentence ("No, this is not enough: …", "Yes, there is a problem: …"), never a bare "No." or "Yes."
- [ ] **New data rule 2:** vary how the questions are asked ("Is there a problem?", "Can we remove X?", "Is this safe?"), so "Yes" and "No" both mean safe and unsafe in different examples
- [x] ~~Loosen `cyber-logging-001`~~ withdrawn 2026-11-20: project rule is *never log passwords in any form*; the grounded wording is in `cyber-logging-001-r2`
- [ ] **v0.2 gate** (scored with rule v2, fixed before scoring): the tuned model makes **fewer false assurances than base**, scores higher on average over 50 or more held-out questions, is **at least as consistent on the paired questions**, and has under 10% truncated answers at 2048 tokens.
- [ ] Run `scripts/dataset_lint.py --strict` on every batch: no bare verdict openings; the correct answer is "no" in 30–70% of closed questions; about 40% secure and 20% not-enough-information scenarios
- [x] Compare no longer cuts answers at 512: the default is 2048 and truncation is recorded (2026-11-20)
- [x] First malware defense batch source chosen by Yassin (2026-11-26): MITRE ATT&CK Enterprise mitigations and detection strategies with linked analytics. Use a pinned release and retain its copyright and license notice.
- [ ] Later incident response source candidate: check the publication-specific reuse notice for NIST SP 800-61 Rev. 3 before selection.
- [ ] Collect them: `collect.py attack`, plus NIST
  - [x] 2026-11-26: `collect.py attack-defense --release 20.1` produced 750 defensive records in `data/raw/attack_v20.1_defense/`:
    - 44 mitigations and 706 detection strategies, with 1,758 linked analytics;
    - pinned to tag v20.1, commit f59b03ec…;
    - IDs, links, the copyright line and the license are kept.
    - The records are not reviewed yet, and their license status is pending.
  - [x] 2026-11-26: rebuilt as `data/raw/attack_v20.1_defense_r2/` with the ATT&CK website's labels (for example "Technique Detected: Data Encrypted for Impact | T1486"). It was replayed from the same hash-checked download (`collect.py --from-snapshot`), and the first folder is unchanged.
- [ ] Batches 3 to 10: about 20 drafts each (Claude drafts), **you review every one** → 200 approved
  - 2026-11-26: batch 3 (ATT&CK v20.1) has started.
    - First example `cyber-ransomdetect-001` (DET0215): approved by Yassin after one fix, scores 5/5/5.
    - 1 of about 20 for batch 3. 31 approved examples in total.
    - Batch 3 part 2: 19 drafts in `data/candidates/batch3_attack_part2.jsonl`:
      - 12 detection strategies and 7 mitigations;
      - verdicts: 10 insecure, 3 partial, 3 secure, 3 not enough info.
      - Mechanical checks: 0 FAIL. Claims 1 and 2 were found on the live ATT&CK pages.
      - All are pending Yassin's review.
      - 2026-11-27: Yassin approved `cyber-sandbox-001` and marked rows 1-18 "fix".
        - Revisions: `data/candidates/batch3_attack_part2_fixes.jsonl`. Sheet with source links: `batch3_attack_part2_fixes_review.md`.
        - Mechanical checks: 0 FAIL, 0 FLAG. All 18 revisions are pending his review.
        - Revision 2 (Yassin's six source fixes): `batch3_attack_part2_fixes_r2.jsonl` and `_r2_review.md`.
          - MITRE quotes: 104 (101 literal, 3 after backtick normalization).
          - Supplemental Ctrl+F: 60 of 60 found. Checks: 0 FAIL, 0 FLAG. Still pending his review.
        - 2026-11-27, in chat: Yassin reviewed all 18 revised rows himself, one at a time.
          - 17 were approved directly. Row 6 was fixed once (revision 4), then approved.
          - Saved from: revision 2 (rows 1-5, 7-9, 11, 12, 14-17), revision 3 (rows 10, 13, 18), revision 4 (row 6).
          - Batch 3 is done: 20 ATT&CK examples approved. 64 approved examples in total.
  - 2026-11-27: batch 4 (ATT&CK v20.1 Linux, source chosen by Yassin): 20 Claude drafts in `data/candidates/batch4_attack_linux.jsonl`.
    - Sheet with source links: `batch4_attack_linux_review.md`. 17 detection strategies and 3 mitigations; 16 linux_security, 4 incident_response.
    - Suggested verdicts: 10 secure, 6 insecure, 3 not enough info, 1 partial (chosen to fill the secure gap; each label still needs Yassin).
    - Checks: 0 FAIL, 2 FLAG (an ATT&CK Sysmon Event ID 2 mapping the answer doesn't use; M1042 shared with `cyber-addins-001`).
      Quotes 120 of 120 word for word; supplemental Ctrl+F 31 of 31 found.
    - All 20 are pending Yassin's review.
    - 2026-11-27, fix round 1 (from pasted AI feedback, not a human review): 16 revisions in `batch4_attack_linux_fixes.jsonl`, sheet `batch4_attack_linux_fixes_review.md`.
      - 6 verdicts change from secure to partial; one question is clarified (cyber-sshguess-001).
      - Checks: 0 FAIL, 1 FLAG (the unused Sysmon Event ID 2 mapping). Quotes 62 of 62 word for word; manual/source Ctrl+F 48 of 48 found.
      - Rows 3, 10, 18 and 20 are not revised. All 20 stay pending Yassin's decision.
    - 2026-11-27: revision 2 (Codex, 14 answers edited): `batch4_attack_linux_fixes_r2.jsonl` and `_r2_review.md`. Claude rechecked all 16: 0 FAIL, 1 FLAG; quotes 62 of 62 word for word.
    - 2026-11-27: revision 3 (Claude): wording corrections to rows 4, 8, 11, 12 and 13 in `batch4_attack_linux_fixes_r3.jsonl` and `_r3_review.md`. Checks: 0 FAIL, 0 FLAG; quotes 18 of 18; Ctrl+F 11 of 11.
      Review rows 4, 8, 11, 12 and 13 from revision 3 and the other 11 revised rows from revision 2; all 20 stay pending Yassin.
    - 2026-11-27, in chat: Yassin reviewed batch 4 himself and approved 19 of 20 (rows 1-19), each from the version he reviewed
      (5 from revision 3, 11 from revision 2, 3 original). Saved once each, with his own scores and notes. **83 approved examples in total.**
    - Row 20 (`cyber-fileperms-001`): his decision was "fix test wording". Revision 4 (`batch4_attack_linux_fixes_r4.jsonl`, `_r4_review.md`) changes only the test; 0 FAIL, 0 FLAG.
      Yassin approved revision 4 (5/5/4) on 2026-11-27. **Batch 4 is done: 20 of 20 approved** (11 from revision 2, 5 from revision 3, 3 original, 1 from revision 4).
    - Totals after batch 4: **84 approved examples** = 44 before Phase 2 + 40 from Phase 2 (batch 3: 20, batch 4: 20).
      Verdict labels for batches 3 and 4 still need Yassin's decision (batch 3 draft `87878aab6da7`; batch 4 labels are the suggested labels in its sheets).
    - 2026-11-29: Yassin accepted all 20 batch 3 labels (draft `87878aab6da7`, entry 2 in `data/verdict_labels_reviews.jsonl`).
      New reviewed set `data/verdict_labels_reviewed_2026-11-29.jsonl` (64 rows), now the checker's default; the previous file is kept.
      Check over v1b + batch 3 (50): 0 FAIL, 2 WARN (`verdict_balance` secure 8/50; `opening_shortcut` 7 of 8 "No" openings insecure). Batch 4 labels: next.
    - 2026-11-29: Yassin approved all 20 batch 4 labels (draft `5a77af159a7f`, entry 3). Reviewed set `data/verdict_labels_reviewed_2026-11-29_batch4.jsonl` (84 rows), now the checker's default.
      Check over 70 (all labels human-reviewed): 0 FAIL, 1 WARN. `opening_shortcut` cleared. `verdict_balance`: secure 12 of 70 (17%).
  - [ ] **Batch 5 planning (carried from the batch 4 label check):** add genuinely secure scenarios. At 90 labeled examples the 25% minimum is 23 secure,
    so batch 5 needs about 11 secure of 20 (and keep not-enough-info at 9 or more of 90). Never relabel a correct example to reach the number.
    - 2026-11-29: Yassin chose ATT&CK for batch 5 (instead of NIST SP 800-61). 20 Claude drafts in `data/candidates/batch5_attack_mitigations.jsonl`,
      sheet `batch5_attack_mitigations_review.md`. One unused ATT&CK v20.1 mitigation per example. Categories: network 5, vulnerability analysis 4,
      identity 4, incident response 3, cryptography 2, secure coding 1, malware defense 1. Suggested verdicts: secure 11, insecure 4, partial 3, not enough info 2.
      Checks: 0 FAIL, 0 FLAG (first run had 2 FAIL: a reused ID and private IP addresses, both fixed). Quotes 114 of 114 word for word, and 114 of 114 on the live
      MITRE pages; iptables manual Ctrl+F 2 of 2. Projection if all 20 and their labels are approved: 0 FAIL, 0 WARN over 90. **All 20 pending Yassin's review.**
    - Count note (2026-11-29, checked with `candidates.py` logic): the 84 approved records = **70 current examples** + 14 earlier versions replaced by approved
      revisions (rebuild drops them). The 200-example target counts current examples: 70 now, 90 if batch 5 is approved. The reviewed label file likewise has
      84 rows = 70 current human-reviewed labels + 14 superseded AI labels kept for history (not human-reviewed, not used by the check).
    - 2026-11-29, Yassin's review table (pasted in chat): **approve** rows 1, 2, 5, 14, 18; **fix** the other 15. His decisions and notes are in
      `batch5_attack_mitigations_review.md`, word for word. The 5 approvals are **not saved yet**: they need his ACCURACY / EVIDENCE / CLARITY scores.
    - 2026-11-29, fix round 1 (Claude, from his notes): 15 revisions in `batch5_attack_mitigations_fixes.jsonl`, sheet `batch5_attack_mitigations_fixes_review.md`.
      Checks: 0 FAIL, 0 FLAG. ATT&CK quotes 70 of 70 word for word and on the live pages; supplemental Ctrl+F 34 of 34 from 16 pages.
      One label change: `cyber-virtualpatch-001` becomes "yes = safe" (still secure). Projection if all 20 are approved with these labels: 0 FAIL, 0 WARN over 90.
      All 15 pending Yassin's decision.
    - 2026-12-02, revision 2 (Claude, from Yassin's pasted instructions): 9 rows corrected in `batch5_attack_mitigations_fixes_r2.jsonl`, sheet `_fixes_r2_review.md`.
      Checks: 0 FAIL, 0 FLAG; combined set of 20 (one version per id): 0 FAIL, 0 FLAG. ATT&CK quotes 44 of 44; Ctrl+F 28 of 28 from 15 pages. No label changes.
      Codex recommends approving the other 6 revision-1 rows (Codex's scores 5/5/5; AI feedback, noted in the revision-1 sheet, not a human review).
      Handover: `data/candidates/batch5_handover_2026-12-02.md`. Still needed from Yassin: scores for the 5 original approvals; decision, scores and note for 6 revision-1 and 9 revision-2 rows.
    - 2026-12-02, two targeted edits (Yassin's instructions; Codex recommended approving all nine revision-2 answers, AI feedback; Codex's scores 5/5/5, except dockerapi 5/4/5 before its evidence note was corrected (then 5/5/5) and adlogon revision 2 5/5/4 (revision 3: 5/5/5)):
      dockerapi evidence note corrected in the revision-2 sheet (Docker certificate warning + rootless mode; Ctrl+F now 30 of 30 from 16 pages; answer unchanged);
      adlogon question reworded as revision 3 (`batch5_attack_mitigations_fixes_r3.jsonl`, `_fixes_r3_review.md`; label unchanged). Checks: revision 3 0 FAIL/0 FLAG;
      combined 20 (adlogon at revision 3) 0 FAIL/0 FLAG. Versions to review: dockerapi revision 2, adlogon revision 3. Handover updated.
    - 2026-12-02: **Yassin approved all 20 batch 5 examples** (5 originals, 6 revision 1, 8 revision 2, 1 revision 3) with his adopted scores and notes; source and consistency checks by Codex (attribution kept in `data/candidates/batch5_approval_2026-12-02.md`). Saved with `candidates.py apply`: 20 new, 0 already present, 0 discrepancies; a retry adds nothing. **90 current examples** (104 approved records = 90 + 14 replaced earlier versions). Batch 5 dataset labels: still pending.
  - [ ] **Batch 6 (VibeGuard findings: exposed tables/RLS, leaked keys, private pages or actions without login).**
    - 2026-12-02: Yassin approved the sources: pinned Supabase docs (commit `6482c700f9bf`, Apache-2.0) alongside pinned OWASP (commit `7af0ef1b745f`).
      New collector `collect.py supabase-docs --commit <sha>` (11 named pages, page sha256, license and NOTICE check) and Apache-2.0 license rule in `candidates.py`
      (copyright, adaptation notice, full license text); 5 new tests (199 total, all pass). Collected into `data/raw/supabase_docs_6482c700/`.
      Source report corrected: `docs/source_check_supabase_2026-12-02.md`.
    - 20 Claude drafts in `data/candidates/batch6_vibeguard_findings.jsonl`, sheet `batch6_vibeguard_findings_review.md`: exposed tables 9, leaked keys 5,
      pages without login 6; suggested secure 6, insecure 9, partial 2, not enough info 3. Checks: 0 FAIL, 7 FLAG (all "same document": 13 primary documents for 20 examples).
      Quotes 87 of 87. Projection if batches 5 and 6 are approved with their labels: 0 FAIL, 0 WARN over 110. **All 20 pending Yassin's review.**
    - 2026-12-02, revision 1 (Claude, from correction requests pasted by Yassin; Codex recommendations): 15 drafts corrected in `batch6_vibeguard_findings_fixes.jsonl` (sheet `_fixes_review.md`); 5 carried forward (Codex scores noted outside the boxes). Checks: revision 1 0 FAIL/4 FLAG; combined 20 0 FAIL/7 FLAG (same as baseline); 199 tests pass; no label changes. Handover: `data/candidates/batch6_handover_2026-12-02.md`. All 20 pending Yassin.
    - 2026-12-02, revision 2 (revision requested by Yassin Lahssini, rows 4, 14, 15, 18, 20): `batch6_vibeguard_findings_fixes_r2.jsonl` (sheet `_fixes_r2_review.md`). Checks: revision 2 0 FAIL/0 FLAG; combined 20 (5 original, 10 rev 1, 5 rev 2) 0 FAIL/7 FLAG; 199 tests pass; no label changes. Form and handover rebuilt with "Reviewer: Yassin Lahssini", no AI-recommendation banners. All 20 awaiting his decision.
    - 2026-12-02, revision 3 (requested by Yassin Lahssini: rows 1, 12, 18, each from the version he named): `batch6_vibeguard_findings_fixes_r3.jsonl`. Checks: revision 3 0 FAIL/0 FLAG; combined 20 (4 orig, 9 rev 1, 4 rev 2, 3 rev 3) 0 FAIL/7 FLAG; quotes 80 literal + 12 normalized; no label changes. Form and handover rebuilt; all 20 boxes pending.
    - 2026-12-02: **Yassin Lahssini approved all 20 batch 6 examples** (4 original, 9 rev 1, 4 rev 2, 3 rev 3) with his scores and notes; saved with `candidates.py apply`: 20 new, 0 already present, 0 discrepancies; a retry adds nothing. Record: `data/candidates/batch6_approval_2026-12-02.md`. **110 current examples** (124 approved records = 110 + 14 replaced earlier versions). Batch 5 and batch 6 labels pending.
    - 2026-12-02: Claude drafted the 40 batch 5 + 6 labels (`data/verdict_labels_draft_2026-12-02.jsonl`, sha `6e30d540f581`; preview `data/verdict_labels_preview_2026-12-02.md`), each from the approved version. Check over 110: 0 FAIL, 0 WARN (secure 29/110 = 26%). Pending Yassin's decision.
    - 2026-12-02: **Yassin approved all 40 labels** (entry 4, "Approve all 40"). Reviewed set `data/verdict_labels_reviewed_2026-12-02_batch56.jsonl` (124 rows), now the checker's default. Check over all 110 current examples, every label human-reviewed: **0 FAIL, 0 WARN**. Batches 5 and 6 are complete.
  - [x] **Batch 7 (thin categories: AI security, cryptography, secure coding, network, vulnerability analysis).**
    - 2026-12-02: 20 Claude drafts in `data/candidates/batch7_owasp_gaps.jsonl`, sheet `batch7_owasp_gaps_review.md` (Reviewer: Yassin Lahssini; 20 empty boxes). Source: OWASP at `7af0ef1b` (already collected; no new source). 20 different cheat sheets, none in the held-out set; 9 without an approved example, 11 shared with one approved example but teaching a different point (4 drafts that repeated approved examples were replaced before the sheet). Categories: AI 5, secure coding 5, web 3, crypto 2, identity 2, network 2, vulnerability analysis 1. Suggested verdicts: secure 6, insecure 8, partial 3, not enough info 3.
      Checks: 0 FAIL, 11 FLAG (all "same document"); quotes 106 of 106 (97 word for word, 9 after normalization); no held-out document, max similarity to held-out questions 0.04; projection over 130 if all approved with these labels: 0 FAIL, 0 WARN (secure 35, not enough info 16). **All 20 pending Yassin's review.**
    - 2026-12-02: **Yassin Lahssini reviewed batch 7** (pasted tables): scores and notes for rows 1, 2, 3, 10, 17, 20, then "Yes, approve all 6"; "so fix this" for the other 14 (his specific changes recorded word for word in the sheet boxes; copy `data/candidates/batch7_review_message_2026-12-02.md`). The 6 saved with `candidates.py apply`: 6 added, retry adds nothing. Record: `batch7_approval_2026-12-02.md`. **116 current examples** (130 approved records). 199 tests pass.
    - 2026-12-02, revision 1 (Claude): the 14 fix rows in `batch7_owasp_gaps_fixes.jsonl` (sheet `_fixes_review.md`, 14 empty boxes). One verdict change he asked for (clobberwidget partial to insecure); netpolicydb question narrowed to the not-enough-info question. Checks: 0 FAIL, 9 FLAG (same document); quotes 74 of 74 (66 word for word, 8 normalized); no held-out overlap; projection over 130 (116 current + 14 revisions): 0 FAIL, 0 WARN. Pending Yassin. Batch 7 labels for the 6 approved rows: pending.
    - 2026-12-02, revision 2 (Claude, from an editing request pasted by Yassin Lahssini; copy `data/candidates/batch7_edit_request_2026-12-02_r2.md`; not a review decision): rows 5, 6, 7, 8, 11, 14, 18, 19 in `batch7_owasp_gaps_fixes_r2.jsonl` (sheet `_fixes_r2_review.md`), each from revision 1; no label changes. Checks: revision 2 0 FAIL/6 FLAG; combined 14 (6 rev 1 + 8 rev 2) 0 FAIL/9 FLAG, all "same document"; quotes combined 69 word for word + 8 normalized, 0 missing (4 added, all word for word; 1 removed); no held-out document or leakage key, max similarity 0.04; projection over 130: 0 FAIL, 0 WARN; 199 tests pass. **One form for the 14 pending rows: `data/candidates/batch7_review_form_2026-12-02.md`** (14 empty boxes). Historical note in the first sheet corrected: before batch 7, 2 of the 110 current examples were AI security ("50" was the v1.0 category target, not a release).
    - 2026-12-02: **Yassin Lahssini approved 12 more batch 7 examples** (rows 4, 9, 12, 13, 15, 16 at revision 1; 5, 6, 8, 14, 18, 19 at revision 2) with his scores and notes, each matched by row, ID and version; fix requested for rows 7 and 11 (copy `data/candidates/batch7_review_message_2026-12-02_part2.md`). Saved with `candidates.py apply` once per sheet: 6 + 6 added; retry adds nothing. Record: `batch7_approval_2026-12-02_part2.md`. Verified: one brief and one review per ID, versions, scores and notes match. **Batch 7: 18 of 20 approved; 128 current examples** (142 approved records). 199 tests pass. Batch 7 verdict labels (18 rows) still pending, reviewed separately.
    - 2026-12-02, revision 3 (Claude, from his fix requests): rows 7 (adcallback) and 11 (identitycookie) in `batch7_owasp_gaps_fixes_r3.jsonl` (sheet `_fixes_r3_review.md`). Checks: 0 FAIL, 0 FLAG; quotes 13 of 13 word for word (unchanged); labels unchanged; no held-out overlap (max 0.01); projection over 130 (128 current + 2): 0 FAIL, 0 WARN. **Form for the 2 rows: `data/candidates/batch7_review_form_2026-12-02_rows7_11.md`** (2 empty boxes). Pending Yassin.
    - 2026-12-02: **Yassin Lahssini approved row 11 (identitycookie, revision 3)**, 5/5/5 with his note; fix requested for row 7 (copy `batch7_review_message_2026-12-02_part3.md`). Saved with `candidates.py apply`: 1 added; retry adds nothing. Record: `batch7_approval_2026-12-02_part3.md`. **Batch 7: 19 of 20 approved; 129 current examples** (143 approved records). 199 tests pass.
    - 2026-12-02, revision 4 (Claude, from his fix request): row 7 (adcallback) in `batch7_owasp_gaps_fixes_r4.jsonl`; only the opening paragraph changed (his two sentences word for word). Checks: 0 FAIL, 0 FLAG; quotes 8 of 8 word for word (unchanged); label unchanged; no held-out overlap; projection over 130: 0 FAIL, 0 WARN. His two new sentences have no matching passage in the pinned page (reasoning, consistent with it). **Form: `data/candidates/batch7_review_form_2026-12-02_row7.md`** (1 empty box). Pending Yassin. Batch 7 verdict labels pending.
    - 2026-12-02: **Yassin Lahssini approved row 7 (adcallback, revision 4)**, 5/5/5 with his note (copy `batch7_review_message_2026-12-02_part4.md`). Saved with `candidates.py apply`: 1 added; retry adds nothing. Record: `batch7_approval_2026-12-02_part4.md`. **All 20 batch 7 examples approved** (6 original, 6 rev 1, 6 rev 2, 1 rev 3, 1 rev 4). **130 current examples** (144 approved records). 199 tests pass. Still open for batch 7: verdict-label review for the 20 rows.
    - 2026-12-02: Claude drafted the 20 batch 7 labels (`data/verdict_labels_draft_2026-12-02_batch7.jsonl`, sha `6840c61ed11b`; preview `data/verdict_labels_preview_2026-12-02_batch7.md`), each from the approved version (6 original, 6 rev 1, 6 rev 2, 1 rev 3, 1 rev 4). Rules and first words: no problems; agrees with the 9 verdicts Yassin named in earlier messages (reference only). Check: batch 7 alone 0 FAIL/0 WARN; all 130 current 0 FAIL/0 WARN (secure 35/130 = 27%, not enough info 16/130 = 12%). Pending Yassin's decision; reviewed set and checker default unchanged.
    - 2026-12-02: **Yassin approved all 20 batch 7 labels** (entry 5, "Approve all 20"). Reviewed set `data/verdict_labels_reviewed_2026-12-02_batch7.jsonl` (144 rows, sha `c16bb906790c`), now the checker's default. Check over all 130 current examples, every label human-reviewed: **0 FAIL, 0 WARN**. 199 tests pass. **Batch 7 is complete.**
    - 2026-12-02: label report `data/verdict_labels_preview_2026-12-02_batch7.md` corrected at Yassin's request ("Expected answer" wording and counts, status, row 7 summary; copy `..._correction_request.md`). Rerun: batch 7 0 FAIL/0 WARN, all 130 0 FAIL/0 WARN; figures, default label file and entry 5 fingerprints verified. **Corrected report approved and complete** under his instruction. Entry 5 remains the single label approval.
    - 2026-12-02: batch 7 closed out. Summary: `data/candidates/batch7_summary_2026-12-02.md` (20 rows: version approved, scores, label, record). Final check: 130 current examples, every label human-reviewed, 0 FAIL, 0 WARN; no undecided box left for an unapproved row; 199 tests pass. Roadmap overview updated to 130 examples (about 26% overall, Phase 2 about 60%).
  - [x] **Batch 8 (web, logs, cryptography; code-review balance).**
    - 2026-12-02: 20 Claude drafts in `data/candidates/batch8_web_logs_crypto.jsonl`, sheet `batch8_web_logs_crypto_review.md` (Reviewer: Yassin Lahssini; 20 empty boxes). Sources already collected: 15 OWASP cheat sheets and 5 MITRE detection strategies, 20 distinct documents, 14 reused (corrected 2026-12-02 at Yassin's request; first written as "14 OWASP"); OWASP at `7af0ef1b`, ATT&CK v20.1 DET0080, DET0400, DET0196, DET0487, DET0463. Categories: web 7, vulnerability analysis 4, crypto 3, network 2, identity 2, secure coding 2. Suggested verdicts: insecure 8, secure 5, not enough info 4, partial 3; 7 code reviews (3 secure, 3 insecure, 1 not enough info, the first of its kind).
      Checks: 0 FAIL, 14 FLAG (all "same document"); quotes 103 of 103 (95 word for word, 8 after normalization); no held-out document or key, max similarity 0.018; dataset check batch 8 alone and projected over 150: 0 FAIL, 0 WARN (secure 40/150 = 27%, not enough info 20/150 = 13%). 10 bare openings and 1 password-logging false alarm fixed before the sheet. 199 tests pass. **All 20 pending Yassin's review.**
    - 2026-12-02: **Yassin Lahssini reviewed batch 8** (copy `data/candidates/batch8_review_message_2026-12-02.md`): approved rows 1, 3, 6, 9, 12, 14, 18, 20 with his scores and notes; `fix` for the other 12. The 8 saved with `candidates.py apply`: 8 added, retry adds nothing. Record: `batch8_approval_2026-12-02.md`. **138 current examples** (152 approved records). 199 tests pass.
    - 2026-12-02, revision 1 (Claude): the 12 fix rows in `batch8_web_logs_crypto_fixes.jsonl` (sheet `_fixes_review.md`), smallest change per row, same labels and split groups. Actual checks: 0 FAIL, 9 FLAG (same document); quotes 62 of 62 (55 word for word, 7 normalized); no held-out overlap (max 0.017); dataset check on the 12 alone 0 FAIL, 2 small-sample WARN. Projection (hypothetical) over 150: 0 FAIL, 0 WARN. **Form: `data/candidates/batch8_review_form_2026-12-02_fixes.md`** (12 empty boxes). Pending Yassin; batch 8 labels pending.
    - 2026-12-03: Yassin's message ("fix that shit" plus a pasted review; copy `batch8_review_message_2026-12-03.md`): `fix` recorded for rows 2, 7, 10, 11, 16. The paste recommends approving rows 4, 5, 8, 13, 15, 17, 19 (5/5/5); **not recorded as decisions**, boxes empty until he confirms.
    - 2026-12-03, revision 2 (Claude): rows 2, 7, 10, 11, 16 in `batch8_web_logs_crypto_fixes_r2.jsonl` (sheet `_fixes_r2_review.md`). Actual checks: 0 FAIL, 3 FLAG; combined 12 (7 rev 1 + 5 rev 2) 0 FAIL, 9 FLAG; quotes 64 of 64 (57 word for word, 7 normalized); labels unchanged; no held-out overlap; 199 tests pass. Projection over 150: 0 FAIL, 0 WARN. **Form for all 12 pending: `data/candidates/batch8_review_form_2026-12-03_pending12.md`** (12 empty boxes).
    - 2026-12-03: **Yassin approved the 7 recommended rows** ("Yes, approve all 7"; rows 4, 5, 8, 13, 15, 17, 19 at revision 1, 5/5/5). Saved with `candidates.py apply`: 7 added; retry adds nothing. Record: `batch8_approval_2026-12-03.md`. **145 current examples** (159 approved records); batch 8: 15 of 20. Rows 2, 7, 10, 11, 16 (revision 2) and batch 8 labels pending.
    - 2026-12-03: **Yassin approved rows 2, 7, 10, 11, 16 at revision 2** (scores 5/5/5, row 10 5/5/4; copy `batch8_review_message_2026-12-03_part2.md`). Saved with `candidates.py apply`: 5 added; retry adds nothing. Record: `batch8_approval_2026-12-03_part2.md`. Verified: every batch 8 ID current, saved once, answer equal to the approved version (8 original, 7 rev 1, 5 rev 2). **Batch 8: 20 of 20 approved; 150 current examples** (164 approved records). Form `batch8_review_form_2026-12-03_pending12.md` updated (title, table, statuses). Batch 8 verdict labels pending.
    - 2026-12-03: Claude drafted the 20 batch 8 labels (`data/verdict_labels_draft_2026-12-03_batch8.jsonl`, sha `acef83532ab6`; preview `data/verdict_labels_preview_2026-12-03_batch8.md`), each from the approved version (8 original, 7 rev 1, 5 rev 2). Rules and first words: no problems. Check: batch 8 alone 0 FAIL/0 WARN; all 150 current 0 FAIL/0 WARN (secure 40/150 = 27%, not enough info 20/150 = 13%; expected answers no 63, yes 53, n/a 34 = 20 can't tell + 13 open + 1 choice; 48 answers literally begin with "No"). Pending Yassin's decision; reviewed set and checker default unchanged.
    - 2026-12-03: **Yassin approved all 20 batch 8 labels** (entry 6, draft `acef83532ab6` "as written"). Reviewed set `data/verdict_labels_reviewed_2026-12-03_batch8.jsonl` (164 rows, sha `c0ec1a0a2a7a`), now the checker's default. Check over all 150 current examples, every label human-reviewed: **0 FAIL, 0 WARN** (batch 8 alone: 0 FAIL, 0 WARN). 199 tests pass. Preview updated to show the approval. **Batch 8 is complete.**
  - [x] **Batch 9 (Linux, network, cloud incident response, AI security).**
    - 2026-12-03: 20 Claude drafts in `data/candidates/batch9_linux_network_ai.jsonl`, sheet `batch9_linux_network_ai_review.md` (Reviewer: Yassin Lahssini; 20 empty boxes). Sources already collected: 15 MITRE ATT&CK v20.1 detection strategies and 5 OWASP cheat sheets, 20 distinct documents, 5 reused. Categories: Linux 6, network 5, AI 4, incident response 3, identity 1, crypto 1. Suggested verdicts: insecure 8, secure 5, not enough info 4, partial 3.
      Checks: 0 FAIL, 5 FLAG (all "same document"); quotes 85 of 85 (84 word for word, 1 normalized); no held-out document or key, max similarity 0.007; batch 9 alone 0 FAIL, 1 small-sample WARN (5 of 6 "Yes" openings insecure); projection over 170: 0 FAIL, 0 WARN (secure 45/170, not enough info 24/170). 199 tests pass. **All 20 pending Yassin's review.**
    - 2026-12-03: **Yassin Lahssini reviewed batch 9** (copy `data/candidates/batch9_review_message_2026-12-03.md`): approved rows 2, 10, 14, 16, 18, 20 with his scores and notes; `fix` for the other 14. The 6 saved with `candidates.py apply`: 6 added, retry adds nothing. Record: `batch9_approval_2026-12-03.md`. **156 current examples** (170 approved records). 199 tests pass.
    - 2026-12-03, revision 1 (Claude): the 14 fix rows in `batch9_linux_network_ai_fixes.jsonl` (sheet `_fixes_review.md`), smallest change per row, same labels, quotes and split groups. Official sources opened and matched: Python 3.15 `site`, Google Cloud IAM and OS Login audit logs, AWS CloudTrail Event history, AWS EC2 key pairs; other links he gave marked not opened. Actual checks: 0 FAIL, 1 FLAG (same document); quotes 57 of 57 (56 word for word, 1 normalized); no held-out overlap; the 14 alone 0 FAIL, 3 small-sample WARN. Projection over 170: 0 FAIL, 0 WARN. **Form: `data/candidates/batch9_review_form_2026-12-03_fixes.md`** (14 empty boxes). Pending Yassin; batch 9 labels pending.
    - 2026-12-03: at Yassin's request, Claude reviewed the 14 revision 1 drafts against his fix requests and official product docs (AI recommendations, not decisions; `data/candidates/batch9_fixes_recommendations_2026-12-03.md`): approve 10 (rows 1, 3, 6, 7, 8, 9, 11, 15, 17, 19), fix 4 (row 4 sshd log detail, row 5 setuid conditions, row 12 data events not logged by default, row 13 UploadServiceAccountKey and ImportSshPublicKey). Boxes unchanged; all 14 pending Yassin.
    - 2026-12-03, revision 2 (Claude, after Yassin's instruction "Make revision 2"; copy `batch9_edit_request_2026-12-03_r2.md`; not a review decision): rows 4, 5, 12, 13 in `batch9_linux_network_ai_fixes_r2.jsonl` (sheet `_fixes_r2_review.md`) with the proposed wording (row 12 trimmed by one redundant clause to stay within 250 words). Actual checks: revision 2 0 FAIL, 0 FLAG; all 14 pending 0 FAIL, 1 FLAG; quotes 57 of 57 (56 word for word); labels unchanged; no held-out overlap; 199 tests pass. Projection over 170: 0 FAIL, 0 WARN. **Form for all 14 pending: `data/candidates/batch9_review_form_2026-12-03_pending14.md`** (14 empty boxes; Claude's recommendations shown outside the boxes). Batch 9 labels pending.
    - 2026-12-03: Yassin recorded `fix` for rows 5, 6, 11, 13, 15 (copy `batch9_review_message_2026-12-03_part2.md`); revision 3 (Claude) in `batch9_linux_network_ai_fixes_r3.jsonl` (row 5 from rev 2, 6 from rev 1, 11 from rev 1, 13 from rev 2, 15 from rev 1) with his wording. Sources opened: execve(2), Python 3.15 `site`, AWS revoke sessions, EC2 ImportKeyPair/CreateKeyPair; DET0927 pinned record. Actual checks: revision 3 0 FAIL, 0 FLAG; all 14 pending 0 FAIL, 1 FLAG; quotes 57 of 57; labels unchanged; no held-out overlap; 199 tests pass. Projection over 170: 0 FAIL, 0 WARN. **Form: `data/candidates/batch9_review_form_2026-12-03_r3.md`** (5 empty boxes); the other 9 rows stay in the pending-14 form. Batch 9 labels pending.
    - 2026-12-03: **Yassin approved rows 5, 6, 11, 13, 15 as written in revision 3** (copy `batch9_review_message_2026-12-03_part3.md`). Saved with `candidates.py apply`: 5 added; retry adds nothing. Record: `batch9_approval_2026-12-03_part2.md`. Verified: each saved question and answer equals revision 3 exactly. **Batch 9: 11 of 20 approved; 161 current examples** (175 approved records, 14 superseded). Pending: rows 1, 3, 4, 7, 8, 9, 12, 17, 19 and batch 9 labels. 199 tests pass.
    - 2026-12-03: **Yassin approved the last nine batch 9 rows as written**: rows 1, 3, 7, 8, 9, 17, 19 at revision 1, rows 4, 12 at revision 2 (copy `batch9_review_message_2026-12-03_part4.md`). Saved with `candidates.py apply` (revision 2: 2 added; revision 1: 7 added); retry adds nothing. Record: `batch9_approval_2026-12-03_part3.md`. Verified: each saved answer equals the revision he named. **Batch 9: 20 of 20 approved; 170 current examples** (184 approved records, 14 superseded). Dataset check over 170 (batch 9 with draft labels): 0 FAIL, 0 WARN. 199 tests pass. Pending: batch 9 labels.
    - 2026-12-03: batch 9 labels drafted together with batch 10's and **approved by Yassin in entry 7** (see the batch 10 entry).
  - [x] **Batch 10 (gap fill to 200: vulnerability analysis, web, cryptography, secure coding; more secure code reviews).**
    - 2026-12-03 (Claude, after Yassin's "give me the 30 exemple do it"): 30 AI drafts in `data/candidates/batch10_gap_fill.jsonl` (sha256 `714353e641b4`), sheet `batch10_gap_fill_review.md` (30 empty boxes).
      Sources, no download: 12 unused ATT&CK v20.1 detection strategies, 15 OWASP cheat sheets (pinned commit) and 2 Supabase pages (3 examples); 29 distinct documents. No unused full OWASP cheat sheet was left, so 17 pages are reused, each for a different point.
      Suggested verdicts: insecure 14, secure 10, not enough info 4, partial 2; 15 code reviews (8 secure, 7 insecure). Categories: web 8, vulnerability analysis 6, secure coding 4, cryptography 4, identity 3, network 3, AI 2.
      Actual checks: `candidates.py check` 0 FAIL, 18 FLAG (all "same document"); quotes 92 of 92 (72 word for word, 20 normalized); labels follow the rules; no held-out document or key, highest 5-gram 0.043; batch 10 alone 0 FAIL, 0 WARN; tests pass.
      Projection (hypothetical, all 30 approved and all draft labels accepted): 200 examples, 0 FAIL, 0 WARN, secure 55/200. **All 30 pending Yassin's review.**
    - 2026-12-03: **Yassin approved 8 as written** (rows 5, 12, 13, 14, 18, 19, 20, 21, with the scores and notes of a review report he adopted; copies `batch10_review_message_2026-12-03.md`, `batch10_review_report_2026-12-03.md`) and asked for fixes on the other 22. Saved with `candidates.py apply` (8 added; retry adds nothing); record `batch10_approval_2026-12-03.md`; each saved answer equals the first draft. **178 current examples.**
      Revision 1 (Claude, same day): the 22 in `batch10_gap_fill_fixes.jsonl` (sha256 `0d6d098b5894`), sheet `batch10_gap_fill_fixes_review.md` (headings use the original row numbers). Proposed labels changed on rows 24 and 27 (now not enough info) and 28 (now partial). Outside pages for changed claims were opened by Claude's page reader (nothing downloaded). Actual checks: revisions 0 FAIL, 10 FLAG; combined 30 0 FAIL, 18 FLAG (all "same document"); quotes 96 of 96; no held-out overlap; combined 30 alone 0 FAIL, 2 small-sample balance WARN; tests pass.
      Projection (hypothetical): 200 examples, 0 FAIL, 0 WARN; secure 55 → 52, partial 27 → 28, not enough info 28 → 30. **22 revisions pending Yassin's review; batch 9 and batch 10 labels pending.**
    - 2026-12-03: **Yassin adopted the revision 1 review** ("Yes, adopt it": 16 approve, 6 fix, plus two additions Claude proposed; copies `batch10_review_message_2026-12-03_part2.md`, `batch10_review_report_r1_2026-12-03.md`). The 16 saved with `candidates.py apply` (16 added; retry adds nothing); record `batch10_approval_2026-12-03_part2.md`; each saved answer equals revision 1. **Batch 10: 24 of 30 approved; 194 current examples** (208 approved records, 14 superseded).
      Revision 2 (Claude, same day): rows 2, 4, 6, 7, 22, 24 in `batch10_gap_fill_fixes_r2.jsonl` (sha256 `c76ef85ed5f1`), sheet `batch10_gap_fill_fixes_r2_review.md`. Labels unchanged; row 24's question now matches its "not enough info" label. Actual checks: revision 2 0 FAIL, 2 FLAG; all 30 0 FAIL, 18 FLAG (all "same document"); quotes 98 of 98; no held-out overlap; all 30 alone 0 FAIL, 2 small-sample balance WARN; tests pass. Projection (hypothetical) unchanged: 200 examples, 0 FAIL, 0 WARN. **6 revisions pending Yassin's review; batch 9 and batch 10 labels pending.**
    - 2026-12-03: **Yassin approved rows 2, 4, 6, 7, 24 at revision 2** (his scores and notes) and **row 22 at revision 3**, which is revision 2 with his two replacements word for word (answer sha256 `4a4c14bd25cc`, checked; Supabase Smart CDN page added as a supporting source). Copy `batch10_review_message_2026-12-03_part3.md`; record `batch10_approval_2026-12-03_part3.md`; summary `batch10_summary_2026-12-03.md`. Saved with `candidates.py apply` (revision 2: 5 added; revision 3: 1 added; retries add nothing). **Batch 10 examples complete: 30 of 30; 200 current examples** (214 approved records, 14 superseded).
      Actual checks: dataset check over the 200 current examples (150 reviewed labels + 50 draft labels of batches 9 and 10) 0 FAIL, 0 WARN; final 30 0 FAIL, 18 FLAG (all "same document"); quotes 98 of 98; no held-out overlap; 199 tests pass. **Pending: the batch 9 and batch 10 label review (50 labels).**
    - 2026-12-03: Claude drafted the 50 batch 9 and batch 10 labels (`data/verdict_labels_draft_2026-12-03_batch9_10.jsonl`, sha `4a6b0e7956df`; review sheet `data/verdict_labels_preview_2026-12-03_batch9_10.md`), each from the approved version (batch 9: 6 original, 7 rev 1, 2 rev 2, 5 rev 3; batch 10: 8 original, 16 rev 1, 5 rev 2, 1 rev 3). Rules and first words: no problems. Actual check: all 200 current (150 reviewed + 50 draft labels) 0 FAIL, 0 WARN; small groups have small-sample WARN only (batch 9: 1, batch 10: 2, the 50: 1). Reviewed set and checker default unchanged. **All 50 labels pending Yassin.**
    - 2026-12-03: **Yassin approved all 50 batch 9 and batch 10 labels** (entry 7, draft `4a6b0e7956df` "as written"; two statements in the review sheet corrected at his request). Reviewed set `data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl` (214 rows = 164 earlier rows unchanged + 50; sha `154a9e40964f`), now the checker's default. Checker entry point (`dataset_lint.py --release data/releases/v1b --revisions <the 200 current examples> --strict`): 200 examples, every label human-reviewed, **0 FAIL, 0 WARN**. Each current example has exactly one reviewed label; 14 historical rows; entry 7 appears once. 199 tests pass. **Phase 2 examples and labels complete; release v2 and training v0.2 are separate decisions.**
  - one document per example, scenario questions, 120 to 250 words, mechanism, then fix, then test
  - about 1 in 4 answers is "secure as written" or "not enough information"
  - start 20 multi-turn examples and 16 tool traces
  - fill the empty categories first: malware, Linux, vulnerability analysis, incident response
- [x] 40 more held-out questions (to 50), from documents never used in training
    - 2026-12-02: Claude drafted 40 (20 pairs: original + secure version of each scenario) from 20 unused documents (15 OWASP at `7af0ef1b`, ATT&CK v20.1 M1018, M1047, M1057, M1021, M1052): `data/heldout_draft_2026-12-02.jsonl` (sha `e984807efd68`), passages `data/heldout_draft_evidence_2026-12-02.jsonl`, form `data/heldout_review_form_2026-12-02.md`. Suggested verdicts: secure 20, insecure 14, partial 3, not enough info 3; yes = safe 18, yes = problem 19, open 3; answers yes 17 / no 17. Checks: all quotes literal; no document in training or existing held-out; max similarity 0.40 to 411 existing questions. Pending Yassin; not merged into `heldout_questions.jsonl`.
    - 2026-12-02: **Yassin Lahssini reviewed all 40** (table pasted in chat): 30 confirmed, 10 fix (rows 4, 5, 8, 14, 18, 26, 28, 31, 34, 37), no verdict changes. Recorded word for word as entry 1 of `data/heldout_reviews.jsonl` (copy: `data/heldout_review_message_2026-12-02.md`); boxes filled in the form.
    - 2026-12-02, revision 1 (Claude): the 10 fix rows in `data/heldout_draft_2026-12-02_r1.jsonl` (sha `68b38fe4f599`; 7 questions reworded, 3 why-notes only), form `data/heldout_review_form_2026-12-02_r1.md`. Checks on the 40 selected versions: quotes literal, no leakage, max similarity 0.40, balance unchanged. Pending Yassin. Merge into the held-out set after the 10 are decided, so all 20 pairs go in complete.
    - 2026-12-02, revision 2 (Claude, from an editing request pasted in chat, copy `data/heldout_edit_request_2026-12-02.md`; not a review decision): rows 8, 28, 34 in `data/heldout_draft_2026-12-02_r2.jsonl` (sha `8158e04cf4a6`), evidence `_evidence_2026-12-02_r2.jsonl`; row 28 now cites RFC 9068 §4 (copy in `data/raw/rfc_2026-12-02/`, leakage key `document:rfc9068` added). One form for all 10 pending rows: `data/heldout_review_form_2026-12-02_pending10.md` (replaces the r1 form for these decisions; 10 empty boxes). Check of the current 40 (30 confirmed + 7 r1 + 3 r2): 40 unique IDs, 20 complete pairs, rows match evidence, 70/70 pinned quotes literal, 2 RFC passages match after whitespace normalization, no leakage, max similarity 0.40, balance unchanged. Review log still entry 1 only. Pending Yassin.
    - 2026-12-02: **Yassin Lahssini confirmed the 10 pending rows** (7 revision 1, 3 revision 2; verdicts and notes as recommended, in his own message). Recorded word for word as entry 2 of `data/heldout_reviews.jsonl` (copy: `data/heldout_review_message_2026-12-02_entry2.md`); boxes filled in the pending10 form.
    - 2026-12-02, **merged** (Claude, on Yassin's instruction): 40 confirmed questions in 20 complete pairs (30 original draft + 7 revision 1 + 3 revision 2) appended, originals to `data/heldout_questions.jsonl` (10 → 30) and secure versions to `data/heldout_paired.jsonl` (14 → 34); the old 24 rows are unchanged. Record: `data/heldout_merge_2026-12-02.json`. Verified: 64 unique IDs; each row equals its confirmed version; none of the 64 shares an ID, leakage key or near-identical question (5-gram ≥ 0.5) with the v1/v1b release splits or the candidate/brief files; 199 tests pass.
- [x] Release `data/releases/v2`, then upload a new Kaggle dataset version
  - 2026-12-03: **built locally by Claude on Yassin's go-ahead** ("Yes, build it"). `candidates.py rebuild` → `data/build/reviewed_20261203-215122.jsonl` (200 approved); new exclusion list `data/frozen_benchmarks_v2.jsonl` (72 = the 32 earlier entries unchanged + the 40 held-out questions of 2026-12-02); `preprocess.py release` → `data/releases/v2`: train 165 / validation 21 / test 14, 144 source groups, 0 rejected. Checks: no key or group in two splits; no overlap with the 64 held-out questions (max similarity 0.183); checker `--strict` 0 FAIL, 0 WARN; 199 tests pass. Notes: `data/releases/v2_review_2026-12-03.md` (small test split; 9 v1b examples changed split; CC-BY-SA rows).
  - 2026-12-04: **Yassin approved release v2** ("Approve release v2", in chat). Recorded in the notes' "Decision" section with the hashes of the approved files; all files checked unchanged before recording. **Not uploaded.** The Kaggle upload (license compatible with CC BY-SA 4.0; the zip leaves out the compare folders) and training v0.2 each need his explicit go-ahead.
  - 2026-12-04: **upload package prepared by Claude, not uploaded** (on Yassin's request, "let go prepare this part pls"). `~/vibeguard/kaggle_upload/cyber_dataset_v2.zip` (33 files, 396 KB, sha256 `865862ed4f23`), built from a named file list: release v2, the 64 held-out questions, scripts, two configs, schema; no `results/` (compare folders and keys), raw downloads or review files. Checked on an unzipped copy: no forbidden paths, 31/31 files byte-identical to the project, rows pass `validate`, 78 compare questions load, 0 held-out ids in train/validation. Checklist and upload steps: `data/releases/v2_upload_2026-12-04.md`. Open: the v0.2 training config (165 rows) is not in the zip yet.
  - 2026-12-05: **uploaded by Yassin** (his report: "i do all tis") as the Private dataset `cyber-dataset-v2`, attached alone to a new notebook `Cyber_agent_v2`. Cell 1 of `KAGGLE_V02.md` checks all 32 files against `SHA256SUMS` on Kaggle.
  - 2026-12-05: the training manifest confirms that Kaggle used the approved train and validation files (`c947b60353cf`, `6299d369e99a`). The output of Cell 1's own 32-file check was not seen.
- [x] Train v0.2 (config adjusted for about 160 train rows), then do the health checks
  - 2026-12-05: **config drafted by Claude, pending Yassin's review**: `configs/qwen_1_5b_qlora_v02.json` (sha256 `8fce572128c7`), the v0.1 pilot settings with `eval_steps` 10 instead of 3: 126 optimizer steps (165 rows, 4 per step, 3 epochs), 4 warmup steps, 12 validation checks. Notebook cells: `KAGGLE_V02.md` (Cell 3 writes the config; tested locally, same sha). Running Cell 4 starts training; Yassin runs it on Kaggle.
  - 2026-12-05: **training ran on Kaggle** (Yassin ran it). An adapter exists: sha256 `adf83777dd2b`, from the compare's run manifest. Not on the Mac yet: the Cell 1, 3 and 5 outputs (file check, config sha, health checks) and the training files (`v02_outputs.zip`).
  - 2026-12-05: **health checks by Claude, from the downloaded files (not reviewed by Yassin):** early stopping at step 110 of 126; best eval loss 2.551 at step 90 (from 2.992, −14.7%); train loss 3.22 → 2.17; the mask shows only assistant text; data hashes and config equal the approved ones; adapter sha `adf83777dd2b` equals the compare's. Details: `results/v0.2.md`.
- [ ] Blind compare on the 50 held-out questions plus the test split, then score and tally
  - 2026-12-05: **compare run finished on Kaggle** (Yassin ran Part 3 of `KAGGLE_V02.md` and pasted the run manifest in chat). 78 questions (14 test + 30 held-out + 34 paired), 156 answers, 0 cut at 2048 tokens. Greedy, seed 42, repetition penalty 1.1, same settings for both models. Qwen2.5-1.5B-Instruct at revision `989aa798`, nf4, Tesla T4; torch 2.11.0+cu130, transformers 5.20.2, peft 0.21.2 (the same versions as v0.1). Adapter sha256 `adf83777dd2b`. `compare_v02.zip` (197 KB) is not on the Mac yet. Nobody opens `compare_key.json` until the scoring is finished.
  - 2026-12-05: outputs unzipped on the Mac by Yassin into `results/v0.2/` (`compare_v02/compare.md`, 156 answers). The key is there and not opened. Gate rule on truncation met (0 of 156). Next: scoring, which needs Yassin's go-ahead.
  - 2026-12-05: **blind scoring by Claude, on Yassin's go-ahead ("Yes, start scoring"); AI scores, not reviewed by Yassin.** All 156 answers scored on the 5 criteria with D1/D2 flags, from `compare.md` and the briefs only; `compare_key.json` not opened. Score file `results/v0.2/compare_v02/blind_eval_scores_v02_r1.json` (sha256 `190bd10d9547`), built by `results/v0.2/blind_eval_work/assemble.py` from 27 batch files; rule-v2 report `results/v0.2/compare_v02/blind_eval_v2_v02_r1.md`. Blind verdicts: A 35, B 24, tie 8, uncertain 11 (A/B are shuffled per question, so this says nothing yet about which model is better). Flags: D1 on 25 answers, D2 on 48, debugger caveat on 5. Only 1 answer reaches weighted 70 with no flag (Q68 B, 74.8). Not done: Yassin's review of the scores, the confirmed-label files and his UNBLIND sign-off, writing the WINNER lines into `compare.md`, then unblind. Details: `results/v0.2.md`.
  - 2026-12-05: **diagnosis of the weak answers by Claude (AI analysis, pending Yassin's review; still blind).** Results:
    - The pipeline checks pass: same system prompt and chat template, loss on answer tokens only, no truncation.
    - Main mistakes (corrected 2026-12-05, entry 2): 34 of 60 safe-case answers did not give the expected secure verdict (10 with no clear verdict; 16 "fix" the safe code with a harmful change); 25 of 88 flawed-case answers give false reassurance (D1), insufficient cases apart (0 of 8); 48 of 156 answers get D2 (in 29 of 44 scenarios). 19 of 78 questions have a danger flag on both answers.
    - The training data has 39 secure rows of 165 (corrected from "4", which came from an older 25-row label file), 16 sources with both verdicts, and 0 deliberately matched flawed/fixed pairs.
    - Proposed: scoring clarification S1 (safe-code anchors), and a first experiment, "safe twins" (about 20 twins, a fresh 16-pair dev set, a pass/fail rule). Nothing is applied; each GPU run needs Yassin's yes.
    - Details: `results/v0.2/diagnosis/diagnosis_2026-12-05.md`.
  - 2026-12-05: **Yassin accepted S1: "Apply S1 to all 60"** (`results/v0.2/compare_v02/human_review.jsonl`, entry 1).
    - Claude rescored the two S1 criteria for the 60 safe-code answers into `blind_eval_scores_v02_r2.json` (sha256 `3bf2f2343ed2`); report `blind_eval_v2_v02_r2.md`. These are AI scores, pending review.
    - 26 answers changed and 34 were kept. Verdicts: A 34, B 24, tie 9, uncertain 11; only Q60 changed. Weighted ≥70 with no flag: 3 (was 1).
    - Still open: S2, S3, the gate files and the UNBLIND sign-off. Details: `results/v0.2.md`.
  - 2026-12-05: **corrections asked for by Yassin** (`results/v0.2/compare_v02/human_review.jsonl`, entry 2). r1 stays the official scoring baseline; r2 (S1) is now a separate analysis (`results/v0.2/diagnosis/rubric_analysis_2026-12-05.md`).
    - Corrected diagnosis: `results/v0.2/diagnosis/diagnosis_2026-12-05_corrected.md` (the reviewed version is kept unchanged). Counting scripts and saved outputs updated.
    - Safe twin draft shortened to 245 words; schema check and dataset lint pass on a scratch copy. Still pending review.
    - 16 flawed/fixed dev pairs drafted (`data/devpairs_draft_2026-12-05.jsonl`, sheet `data/devpairs_review_sheet_2026-12-05.md`): 27 of 27 quotes found, no overlap with validation, test, held-out or benchmarks. Labels pending Yassin; never for training.
    - Next: Yassin reviews the twin and the 16 pairs; each GPU run needs Yassin's separate yes.
  - 2026-12-05 (later): **dev pairs revision r2**, on Yassin's request. Pairs 8 (AES-GCM nonce), 9 (RLS update), 12 (column grants) and 15 (PHP XML) were rewritten; the other 12 pairs are byte-identical and all 32 verdicts are unchanged.
    - New dev-set scoring rule: verdict credit for a clear, consistent conclusion; first-word compliance recorded separately. Primary measure is still pairs with both halves right, out of 16. Applies to the dev set only; r1 is unchanged.
    - Checks (`devpairs_checks.py`, all passed): 43 of 43 quotes found in local pinned copies, including 11 from 5 pages (NIST, PostgreSQL, PHP) pinned on 2026-12-05 in `data/raw/devpairs_refs_2026-12-05` by `devpairs_pin_refs.py` on Yassin's "Yes, pin them"; no overlap; shuffled dry run of the 32 inputs shows only the question in each. Sheet now written by `devpairs_sheet.py`.
    - Still a draft: all labels pending Yassin; no model evaluation or training.
  - 2026-12-05 (later): **Yassin Lahssini approved all 16 dev pairs for evaluation**, with all 32 expected verdicts and the dev-set scoring rule, at revision r2 (data sha256 `3d101e4b31a4…`). Record `data/devpairs_approval_2026-12-05.md`; his message word for word `data/devpairs_review_message_2026-12-05.md`. Scope, his words: "This approval covers the evaluation data and scoring rule only. Stop before running inference or training."
    - Two wording corrections he asked for, in `devpairs_sheet.py` and the experiment plan: the quote check now reads "All 43 quotations were verified against 17 pinned sources…" (40 exact, 2 after whitespace normalization, 1 also superscript), and the experiment rule reads "The 20 new training examples will exclude all 17 dev-set sources. The existing training set already cites 12 of them." Both checked before writing.
    - Checks after regenerating: `devpairs_checks.py` all passed; data file unchanged; sheet has the 16 pairs exactly once; each of the 32 model inputs is exactly its question. No inference or training run.
  - 2026-12-05 (later): **20 safe twins drafted by Claude, pending Yassin's review** (Task 5, on his "Yes, start Task 5"). Each copies one approved insecure train row and changes only the code or config to a correct fix; the drafted verdict for all 20 is `secure` (12 "yes", 8 "no"). None cites any of the 17 dev-set documents.
    - Files: `data/candidates/safe_twins_2026-12-05.jsonl` (built by `results/v0.2/diagnosis/safe_twins_build.py`); review sheet `data/candidates/safe_twins_2026-12-05_review.md`; summary `data/candidates/safe_twins_2026-12-05_summary.md`.
    - Checks: `candidates.py check` 0 FAIL, 20 expected FLAGs (same document as the original); `safe_twins_checks.py` all passed (no source shared with dev or evaluation sets; 69 quotes, 61 word for word and 8 after normalisation; highest similarity to an evaluation or dev question 0.056; 4 twins run in Node/Python next to their originals; 16 could not be run here). Lint projection with the twins: 0 FAIL, 0 warnings.
    - Not done: no twin is approved, in a release or trained on. Next: Yassin reviews the 20 in the sheet.
  - 2026-12-06: **Safe twins revision r2 drafted by Claude, pending Yassin's review**, on his revision request of 2026-12-06. r1 kept unchanged for comparison (builder frozen as `safe_twins_build_r1.py`).
    - Files: `data/candidates/safe_twins_2026-12-05_r2.jsonl`; review sheet `..._r2_review.md`; row-by-row changes and labels still needing his judgment in `..._r2_changes.md`; checks output `results/v0.2/diagnosis/safe_twins_r2_checks_output.txt`; lint projection `safe_twins_r2_lint_projection.txt`.
    - Main fixes: r1's two action SHAs were invented (row 3 now pins the verified `actions/checkout` v4.4.0 commit and marks the other action illustrative); row 7 handles malformed percent-encoding; rows 8, 13, 16 and 20 state the missing facts; row 18 cites Twig's own `nl2br`/`raw` docs, pinned in `data/raw/twig_docs_7d57e522` (BSD-3-Clause) on his request. r1's stock phrases are now 0 of 20.
    - Code: `candidates.py` accepts a quote from a second pinned source and counts flagged rows and flag messages separately; 4 new tests, 203 pass. `safe_twins_checks.py` checks substance instead of fixed words.
    - Checks: `candidates.py check` 0 FAIL, 20 FLAG rows, 25 messages (r1: 20 rows, 24 messages); `safe_twins_checks.py` all passed (74 quotes, 0 missing; no dev or evaluation overlap); lint projection 0 FAIL, 0 warnings. 4 twins run with real components, 16 only proposed.
    - Not done: nothing approved, released, trained or inferred. Next: Yassin reviews the r2 sheet.
  - 2026-12-06 (later): **Yassin Lahssini approved 11 safe twins at r2** (rows 2, 4, 7, 9, 12–18) and marked 9 `fix` (rows 1, 3, 5, 6, 8, 10, 11, 19, 20). His message word for word: `data/candidates/safe_twins_review_message_2026-12-06.md`; record: `data/candidates/safe_twins_approval_2026-12-06.md`.
    - Saved with `candidates.py apply`: 11 added once each (briefs/reviews 214 → 225, earlier lines unchanged; second run adds 0). Row 18 keeps both Twig sources and BSD notices.
    - Bug found and fixed: `curate.py review` refused row 18's `licensing.additional_sources` (not in `schema.json`). `curate.py` now folds extra sources into the four schema fields (`CC-BY-SA-4.0 AND BSD-3-Clause`, all attributions and license texts); the saved review is unchanged. Scratch build: 211 current approved rows. 204 tests pass.
    - r3 of the 9 fix rows drafted by Claude, pending his review: `data/candidates/safe_twins_2026-12-05_r3.jsonl` (builder `safe_twins_build_r3.py`), sheet `..._r3_review.md` (his row numbers), change list `..._r3_changes.md`. Row 3 uses his question, which makes it yes = safe (`question_form_change`, needs his confirmation).
    - Checks on the current 20: all passed (r3 sheet 0 FAIL, 9 rows / 9 flag messages; 74 quotes found; no dev or evaluation overlap; lint projection 0 FAIL, 0 warnings). Not done: no release, rebuild, inference or training.
  - 2026-12-06 (part 2): **Yassin Lahssini approved 5 more safe twins at r3** (rows 1, 5, 10, 11, 20) and marked 4 `fix` (rows 3, 6, 8, 19). His message word for word: `data/candidates/safe_twins_review_message_2026-12-06_part2.md`; record: `data/candidates/safe_twins_approval_2026-12-06_part2.md`.
    - Saved with `candidates.py apply`: 5 added (briefs/reviews 225 → 230, earlier lines unchanged; second run adds 0). `safe_twins_verify_saved.py`: **16 approved (11 r2, 5 r3), each saved once as approved; 4 pending.**
    - r4 of the 4 fix rows drafted by Claude, pending his review: `data/candidates/safe_twins_2026-12-05_r4.jsonl` (builder `safe_twins_build_r4.py`), sheet `..._r4_review.md`, change list `..._r4_changes.md`. Row 3 is back to `secure · yes = problem · no` with his question.
    - Checks on the current 20: all passed (r4 sheet 0 FAIL, 4 rows / 4 flag messages; 74 of 74 quotes; 0 of 17 dev sources; 0 of 18 sources shared with evaluation; lint projection 0 FAIL, 0 warnings; 204 tests pass). r4 ran no new tests (all proposed). The r3 report's "7 proposal-only rows" corrected to six.
    - Not done: no release, rebuild, inference or training.
  - 2026-12-06 (part 3): **Yassin Lahssini approved row 19 (`k8ssecret`) at r4** (5/5/5) and marked 3 `fix` (rows 3, 6, 8). His message word for word: `data/candidates/safe_twins_review_message_2026-12-06_part3.md`; record: `data/candidates/safe_twins_approval_2026-12-06_part3.md`.
    - Saved with `candidates.py apply`: 1 added (briefs/reviews 230 → 231, earlier lines unchanged; second run adds 0). `safe_twins_verify_saved.py` (now also reads his part 3 sentence): **17 approved (11 r2, 5 r3, 1 r4), each saved once as approved; 3 pending, exactly the r5 rows.**
    - r5 of the 3 fix rows drafted by Claude, pending his review: `data/candidates/safe_twins_2026-12-05_r5.jsonl` (builder `safe_twins_build_r5.py`), sheet `..._r5_review.md`, change list `..._r5_changes.md`. Questions and labels unchanged.
    - Offline pip hash test run (`safe_twins_r5_pip_hash_test.py`, pip 26.2.1, one local test wheel, no index): fresh env + correct hash installs; fresh env + changed hash stops with a hash-mismatch error; reusing the first env reports "already satisfied" and skips the check.
    - Checks on the current 20: all passed (r5 sheet 0 FAIL, 3 rows / 3 flag messages; words 173–250; 74 of 74 quotes; 0 of 17 dev sources; no evaluation overlap; lint projection 0 FAIL, 0 warnings; 204 tests pass).
    - Not done: no release, rebuild, inference or training.
  - 2026-12-06 (part 4): **Yassin Lahssini approved rows 3 (`cipin`, 5/5/5) and 8 (`storagefolder`, 5/5/4) at r5** and marked row 6 `fix`. His message word for word: `data/candidates/safe_twins_review_message_2026-12-06_part4.md`; record: `data/candidates/safe_twins_approval_2026-12-06_part4.md`.
    - Saved with `candidates.py apply`: 2 added (briefs/reviews 231 → 233, earlier lines unchanged; second run adds 0). `safe_twins_verify_saved.py`: **19 approved (11 r2, 5 r3, 1 r4, 2 r5), each saved once as approved; 1 pending (row 6).**
    - r6 of row 6 drafted by Claude, pending his review: one sentence replaced with his wording (`safe_twins_2026-12-05_r6.jsonl`, builder `safe_twins_build_r6.py`, sheet `..._r6_review.md`, change list `..._r6_changes.md`).
    - Checks on the current 20: all passed (r6 sheet 0 FAIL, 1 row / 1 flag message; 74 of 74 quotes; 0 of 17 dev sources; no evaluation overlap; 204 tests pass). No new tests run; row 6's tests remain proposed.
    - Not done: no release, rebuild, inference or training.
  - 2026-12-06 (part 5): **Yassin Lahssini approved row 6 (`dockerenv`) at r6 (5/5/4): all 20 safe twins are approved.** His message word for word: `data/candidates/safe_twins_review_message_2026-12-06_part5.md`; record: `data/candidates/safe_twins_approval_2026-12-06_part5.md`.
    - Saved with `candidates.py apply`: 1 added (briefs/reviews 233 → 234, earlier lines unchanged; second run adds 0). `safe_twins_verify_saved.py`: **20 approved (11 r2, 5 r3, 1 r4, 2 r5, 1 r6), each saved once as approved; 0 pending.** 204 tests pass.
    - Not done: the twins have no reviewed verdict labels and are in no release. Label drafting and a release each need Yassin's separate yes. No rebuild, inference or training.
  - 2026-12-06: **Safe-twin labels drafted by Claude, pending Yassin's review** (his "Yes, draft labels"). Draft `data/verdict_labels_draft_2026-12-06_safe_twins.jsonl` (20 rows, sha256 `939454e2dfa9…`); review sheet `data/verdict_labels_preview_2026-12-06_safe_twins.md`; script `results/v0.2/diagnosis/safe_twins_labels_draft.py`.
    - Each label is the `draft_label` of the exact approved version (11 r2, 5 r3, 1 r4, 2 r5, 1 r6). All 20 `secure`: 12 "yes = safe · yes", 8 "yes = problem · no". Checks: one matching version each; yes/no rules and first words agree; none already reviewed; each original has a reviewed label with the same question type and the opposite answer. No problems.
    - Dataset check (in memory): all 220 current examples (200 reviewed + 20 drafts) **0 FAIL, 0 WARN**; secure 72 of 220 (33%), not enough info 30 (14%), definite "no" 53%. The 20 alone: 3 expected warnings (all secure by design).
    - Not done: reviewed label set, review log and the checker's default unchanged until Yassin approves (then entry 8, 234-row reviewed set). No release, inference or training.
  - 2026-12-06: **Yassin approved all 20 safe-twin labels in draft `939454e2dfa9` as written.** Recorded once as entry 8 in `data/verdict_labels_reviews.jsonl` (his message word for word). Reviewed set `data/verdict_labels_reviewed_2026-12-06_safe_twins.jsonl` (234 rows = 214 earlier rows unchanged + 20; sha `535fb369b43d`), now the checker's default. His two preview edits made (row 19's key wording; the 44 `n/a` = 30 inconclusive + 13 open + 1 choice).
    - Check rerun (`dataset_lint.py --release data/releases/v2 --revisions <20 approved twins> --strict`, new default): **220 examples, every label human-reviewed, 0 FAIL, 0 WARN**, exit 0; secure 72 (33%), not enough info 30 (14%), definite "no" 53%. `safe_twins_labels_verify.py`: 234 records = 220 current (one reviewed label each) + 14 historical; entry 8 once. 204 tests pass. **The safe-twin labels are complete.**
    - Not done: the 20 twins are in no release yet (v2 has 200). A release and any training remain separate decisions.
- [ ] `results/v0.2.md` and a decision: go on to 1,000, or fix the data first

## Phase 3: v1.0 data, examples 201 to 1,000 (0%)
- [ ] Reach the category targets in the table above
- [ ] Reach the difficulty mix: 300 / 500 / 200
- [ ] 100 multi-turn conversations, 80 tool traces (from real synthetic fixtures, never invented output)
- [ ] Source mix (README):
  - 250 OWASP or technical-reference reviews
  - 250 original code, log and packet labs
  - 200 corrected Trendyol rows
  - 150 ATT&CK
  - 100 GHSA
  - 50 NVD (check the NVD terms first)
- [ ] Every 100 examples: dedup, leakage and audit checks (`preprocess.py audit`)
- [ ] Freeze the final test set (about 100 test rows plus the frozen benchmarks). Don't look at its answers while developing.

## Phase 4: v1.0 training and evaluation (0%)
- [ ] Release v3 (about 800 / 100 / 100) and train with the main config `qwen_1_5b_qlora.json` on Kaggle
- [ ] Build a small, frozen RAG corpus from the allowed sources, with no test documents in it
- [ ] 4-way comparison on the same questions: base, base+RAG, fine-tuned, fine-tuned+RAG (`docs/EVALUATION.md`)
- [ ] Check for forgetting: ordinary coding and instruction following must not get worse
- [ ] Run the final test **once**, write `results/v1.0.md`, and record a decision

## Phase 5: export to Ollama (0%)
- [ ] `merge.py`: merge the adapter into the same base revision
- [ ] llama.cpp at a pinned commit: convert to GGUF, then quantize (Q8_0, or Q4_K_M for the 8 GB Mac)
- [ ] Put the base model through the same path, so the comparison is fair
- [ ] `ollama create cyber-qwen`, check the chat template, re-test (conversion can lose quality)

## Phase 6: RAG and VibeGuard (0%, my assumption)
- [ ] VibeGuard sends each finding (RLS off, exposed key, open page) to the local model for an explanation and a fix
- [ ] Remove secrets before anything goes to the model: never send key values
- [ ] The permission gate and audit log stay in `vibeguard.py`. The model never runs checks or tools.
- [ ] The model's answer goes into `report.md` marked as advice, and a human checks it before the client sees it
- [ ] Tests for all of the above

---

## Rules that never change
1. Every example is grounded in a real source and **reviewed by you** before it counts. No auto-approval.
2. Defensive only: explain, review, give the fix and a test. No attack how-to.
3. Authorization stays in the app, never in the model.
4. Held-out and test questions never go into training.
