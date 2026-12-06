# Label review for the 20 safe twins (draft 939454e2dfa9, 2026-12-06)

**Status: All 20 safe-twin labels approved by Yassin Lahssini and recorded in entry 8.** They were drafted by Claude (AI) and are now human-reviewed.

**Reviewer: Yassin Lahssini** · Draft author: Claude

- **What this is:** the verdict labels Claude suggests for the 20 approved safe twins, drafted in `data/verdict_labels_draft_2026-12-06_safe_twins.jsonl` (sha256 `939454e2dfa9f6f44e8d56fb175d9bffde7b1ec022cd3db10b7ad5510716d901`). You asked for this on 2026-12-06 ("Yes, draft labels").
- **Where each label came from:** the suggested label (`draft_label`) of the exact version you approved, found by matching the saved question and answer against every revision file. 11 revision 2, 5 revision 3, 1 revision 4, 2 revision 5, 1 revision 6. No label was changed while drafting this sheet.
- **Checks Claude ran before sending (actual results):** exactly one matching version per twin; every label follows the yes/no rules; every answer opens with the word that matches its expected answer (8 "No", 12 "Yes"); none of the 20 is already in the reviewed label set; each twin's original has a human-reviewed label with the same question type and the opposite expected answer. Problems: none.
- **Your earlier words (reference only):** the last column quotes verdict or label words from your twin reviews. They were not label approvals. For rows 3, 6 and 8 you also wrote, on revision 4, that "Their questions, verdicts and yes/no labels can stay."
- **Label files:** while this sheet was pending, the reviewed set (`data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl`, 214 rows) and the checker's default stayed unchanged. Since your approval, `data/verdict_labels_reviewed_2026-12-06_safe_twins.jsonl` (234 rows) is the **checker's current default**.

**How to read a label:** `verdict · question type · expected answer`. "yes = safe" means a "yes" answer says the setup is safe; "yes = problem" means a "yes" answer says there is a problem. "Original" is the reviewed label of the insecure example each twin pairs with: same question type, opposite answer. Row numbers are the ones in the safe-twin review sheets.

## The 20 labels (suggested by Claude, approved in entry 8)

| Row | Example | Version approved | Question asked | Answer opens | Label (verdict · question type · expected answer) | Original (reviewed label) | Your earlier words (reference only) |
|---:|---|---|---|---|---|---|---|
| 1 | `cyber-nextprefix-002-safe` | revision 3 | Does this stop the login page from sending users to other sites? | Yes, because `new URL(raw, 'https://app.example.com')` reads `next` the way a … | **secure · yes = safe · yes** | `cyber-nextprefix-001`: insecure · yes = safe · no | — |
| 2 | `cyber-anonread-002-safe` | revision 2 | Is there a problem? | No, the second policy keeps guests out. Supabase's guide on restricting anonymous … | **secure · yes = problem · no** | `cyber-anonread-001`: insecure · yes = problem · yes | — |
| 3 | `cyber-cipin-002-safe` | revision 5 | Can either action reference or a listed Python dependency silently move to a newer version while these pins stay in place? | No, both action references name full-length commit SHAs and every Python package is … | **secure · yes = problem · no** | `cyber-cipin-001`: insecure · yes = problem · yes | "the label should be `secure · yes = problem · no`" (fix request, r3) |
| 4 | `cyber-clobberwidget-002-safe` | revision 2 | Can a member's post still change which script this page loads? | No, the loader no longer reads anything a post can define. Clobbering works through … | **secure · yes = problem · no** | `cyber-clobberwidget-001`: insecure · yes = problem · yes | — |
| 5 | `cyber-cors-002-safe` | revision 3 | Does this middleware create a security problem? If so, what should change? | No, cross-origin access with credentials goes only to your own app. Both … | **secure · yes = problem · no** | `cyber-cors-001-r2`: insecure · yes = problem · yes | — |
| 6 | `cyber-dockerenv-002-safe` | revision 6 | Is this an acceptable way to handle these secrets? | Yes, these are appropriate ways to supply the two secrets. BuildKit makes the npm … | **secure · yes = safe · yes** | `cyber-dockerenv-001`: insecure · yes = safe · no | "The label `secure · yes = safe · yes` fits the question." (approval note) |
| 7 | `cyber-settimeouthash-002-safe` | revision 2 | Could someone abuse this link format? | No, the fragment can only pick one of the functions you listed. `setTimeout` now … | **secure · yes = problem · no** | `cyber-settimeouthash-001`: insecure · yes = problem · yes | — |
| 8 | `cyber-storagefolder-002-safe` | revision 5 | Do these keep each user's documents visible only to that user? | Yes, for ordinary Storage API requests made with the user's session, the private … | **secure · yes = safe · yes** | `cyber-storagefolder-001`: insecure · yes = safe · no | "The private bucket and owner-based read policy support the verdict for ordinary signed-in requests." (approval note) |
| 9 | `cyber-tenantcache-002-safe` | revision 2 | Is this cache safe across tenants? | Yes, tenant A's report 1 and tenant B's report 1 now live under different keys, … | **secure · yes = safe · yes** | `cyber-tenantcache-001`: insecure · yes = safe · no | — |
| 10 | `cyber-tlsinspect-002-safe` | revision 3 | Is this a sound way to run TLS inspection? | Yes, the proxy re-encrypts with certificates from your internal CA, which every … | **secure · yes = safe · yes** | `cyber-tlsinspect-001`: insecure · yes = safe · no | — |
| 11 | `cyber-setuidvim-002-safe` | revision 3 | Is this in line with ATT&CK's Operating System Configuration guidance? | Yes, on both points the guidance covers. ATT&CK's Operating System Configuration … | **secure · yes = safe · yes** | `cyber-setuidvim-001`: insecure · yes = safe · no | — |
| 12 | `cyber-screenfailopen-002-safe` | revision 2 | Is that an acceptable way to handle screening outages? | Yes, a timeout now leaves the payment held instead of releasing it. The OWASP cheat … | **secure · yes = safe · yes** | `cyber-screenfailopen-001`: insecure · yes = safe · no | — |
| 13 | `cyber-tenantbypass-002-safe` | revision 2 | Does RLS protect our tenants from each other here? | Yes, on this request path the tenant policies are actually applied. RLS is enabled … | **secure · yes = safe · yes** | `cyber-tenantbypass-001`: insecure · yes = safe · no | — |
| 14 | `cyber-agentconfirm-002-safe` | revision 2 | Is that a safe approval control? | Yes, the model can ask for a deletion but has no way to approve one. Approval comes … | **secure · yes = safe · yes** | `cyber-agentconfirm-001`: insecure · yes = safe · no | — |
| 15 | `cyber-dbrootnoverify-002-safe` | revision 2 | Is this setup risky? | No, both earlier gaps are closed. The Database Security cheat sheet says the client … | **secure · yes = problem · no** | `cyber-dbrootnoverify-001`: insecure · yes = problem · yes | — |
| 16 | `cyber-segment-002-safe` | revision 2 | Should we reject the rule? | No, the rule can be accepted, though not because the network is internal. It lets … | **secure · yes = problem · no** | `cyber-segment-001-r2`: insecure · yes = problem · yes | — |
| 17 | `cyber-publicbucket-002-safe` | revision 2 | Are the invoices private? | Yes, on the download path you describe. A file in a private bucket has no public … | **secure · yes = safe · yes** | `cyber-publicbucket-001`: insecure · yes = safe · no | "The verdict is scoped to downloads using the user’s session." (approval note) |
| 18 | `cyber-twigraw-002-safe` | revision 2 | Is that safe? | Yes, with `nl2br` in place of `raw`, each comment is escaped before it is shown. … | **secure · yes = safe · yes** | `cyber-twigraw-001`: insecure · yes = safe · no | — |
| 19 | `cyber-k8ssecret-002-safe` | revision 4 | Is this a safe way to store the password? | Yes, the sealed value committed to Git is ciphertext, so that committed value does … | **secure · yes = safe · yes** | `cyber-k8ssecret-001`: insecure · yes = safe · no | — |
| 20 | `cyber-agentmemory-002-safe` | revision 3 | Can content one customer stores reach another customer's conversation? | No, memories are saved to and read from one customer's own store, and the … | **secure · yes = problem · no** | `cyber-agentmemory-001`: insecure · yes = problem · yes | — |

## Counts before approval (dataset check run by Claude on 2026-12-06; actual results)

The check is `lint` from `scripts/dataset_lint.py`, run in memory on the saved examples. No release was built.

| | 20 safe twins (drafts only) | 200 current, before (reviewed labels only) | all 220 current (reviewed + 20 drafts) |
|---|---:|---:|---:|
| Failures / warnings | 0 / 3 | 0 / 0 | 0 / 0 |
| Verdicts | secure 20 | insecure 87, secure 52, not enough info 30, partial 28, explanation 3 | insecure 87, secure 72, not enough info 30, partial 28, explanation 3 |
| Question types | yes = safe 12, yes = problem 8 | yes = problem 95, yes = safe 91, open 13, choice 1 | yes = safe 103, yes = problem 103, open 13, choice 1 |
| Expected answer | yes 12, no 8 | no 86, yes 70, can't tell / n/a 44 | no 94, yes 82, can't tell / n/a 44 |
| Secure share (minimum 25%) | 20 of 20 (100%) | 52 of 200 (26%) | 72 of 220 (33%) |
| Not enough info (minimum 10%) | 0 of 20 (0%) | 30 of 200 (15%) | 30 of 220 (14%) |

- The 44 `n/a` entries in the 200 and 220 columns comprise 30 inconclusive yes/no questions, 13 open questions and 1 choice question. The 20 safe twins add none: each has a definite "yes" or "no".

- 20 safe twins (drafts only): opening_shortcut: 12 of 12 answers that open with "Yes" are secure; opening_shortcut: 8 of 8 answers that open with "No" are secure; verdict_balance: secure 20 of 20 (100%) meets the 25% minimum; not enough info 0 of 20 (0%) is below the 10% minimum (README target for code review: 40% vulnerable / 40% secure / 20% insufficient)
  All 20 yes/no questions: 12 are "yes = safe" and 8 are "yes = problem". Of those 20, 0 have the answer "can't tell". That leaves 20 with a definite answer: 12 are "yes = safe" and 8 are "yes = problem". Of the 20 definite answers, 8 are "no" and 12 are "yes" (40% "no").
- 200 current, before (reviewed labels only): no failures or warnings
  All 186 yes/no questions: 91 are "yes = safe" and 95 are "yes = problem". Of those 186, 30 have the answer "can't tell". That leaves 156 with a definite answer: 87 are "yes = safe" and 69 are "yes = problem". Of the 156 definite answers, 86 are "no" and 70 are "yes" (55% "no").
- all 220 current (reviewed + 20 drafts): no failures or warnings
  All 206 yes/no questions: 103 are "yes = safe" and 103 are "yes = problem". Of those 206, 30 have the answer "can't tell". That leaves 176 with a definite answer: 99 are "yes = safe" and 77 are "yes = problem". Of the 176 definite answers, 94 are "no" and 82 are "yes" (53% "no").

- The 3 warnings on the 20 alone are expected: every twin is the safe version of an insecure example, so the group is all `secure` by design. Over all 220 current examples there is no warning.

## Points flagged for a second look (Claude's notes before approval, not a review)

- **All 20 are `secure`, and each flips its original:** same question type, opposite expected answer. 12 are "yes = safe · yes" and 8 are "yes = problem · no".
- **"Secure" within the question's limits:** several answers state a scope.
  - Row 8: ordinary requests made with the user's session; signed URLs are the stated exception.
  - Row 17: "on the download path you describe".
  - Row 19: the committed ciphertext; decrypting it requires the matching private key or its backup.
  - Row 11: "on both points the guidance covers".
  - Row 16: "the rule can be accepted, though not because the network is internal".
- **Closest calls (where "partial" could be argued):**
  - Row 3: the hosted runner image is not pinned, but the question asks only about the action references and listed Python dependencies, and the answer is a definite "No".
  - Row 6: a dependency install script could read the mounted npm token if npm runs it with read permission. You approved the answer with that caveat and wrote that the label fits the question.
  - Row 8: an owner can share a signed link. You approved the answer as supporting the verdict for ordinary signed-in requests.
- **Row 5** asks two things ("Does this middleware create a security problem? If so, what should change?"). The label covers the yes/no part; the second part has no separate label, as with other two-part questions.

## How the decision was asked (before approval)

- To accept them: say so in your own words, for example "I approve all 20 safe-twin labels in draft 939454e2dfa9 as written."
- To change some: name the row and the new label (verdict · question type · expected answer). Claude will draft only those changes, recheck, and send them back before anything is recorded.
- After your approval Claude will:
  - record it once as entry 8 in `data/verdict_labels_reviews.jsonl`;
  - build `data/verdict_labels_reviewed_2026-12-06_safe_twins.jsonl` (the 214 earlier rows unchanged + these 20 = 234 rows) and make it the checker's default;
  - rerun the check on all 220 current examples with every label human-reviewed, and report the actual failures and warnings.
- Adding the twins to a release (v2 has 200 rows) and any training stay separate decisions.

## Decision (2026-12-06)

Yassin Lahssini wrote, word for word:

> I approve all 20 labels in draft `939454e2dfa9` as written. Please make two edits to the preview report. In row 19’s summary, specify that decryption requires the matching private key or its backup. In the counts table, explain that the 44 `n/a` entries comprise 30 inconclusive yes/no questions, 13 open questions, and 1 choice question.
>
> Record my label decision once, add the 20 labels to the reviewed set, update the checker’s default, and rerun it. Report the actual results and confirm that the 234 label records cover 220 current examples plus 14 historical records.

- **Recorded:** once, as entry 8 of `data/verdict_labels_reviews.jsonl`, for draft sha256 `939454e2dfa9f6f44e8d56fb175d9bffde7b1ec022cd3db10b7ad5510716d901`.
- **New reviewed set:** `data/verdict_labels_reviewed_2026-12-06_safe_twins.jsonl` (234 rows = the 214 earlier rows, byte for byte, + these 20; sha256 `535fb369b43d…`). It is now the default of `scripts/dataset_lint.py`. Each new row says: "Claude draft 2026-12-06; accepted by Yassin Lahssini 2026-12-06 (verdict_labels_reviews.jsonl entry 8)".
- **Attribution:** the work log entry "17:54 — cyber_dataset_starter — Codex" says Codex reviewed this draft and recommended accepting it, along with these two edits. You sent the decision as your own, and entry 8 records it that way.
- **Your two edits are made above:**
  - Row 19's line under "Points flagged" now says that decrypting requires the matching private key or its backup.
  - A note below the counts table now explains the 44 `n/a` entries.

**Check rerun with the new default (2026-12-06, actual results):**

| Check | Result |
|---|---|
| Checker entry point: `dataset_lint.py --release data/releases/v2 --revisions <the 20 approved twins> --strict` (no `--labels`, so the new default) | 220 examples, every label human-reviewed: **0 FAIL, 0 WARN**, exit code 0 |
| Verdicts over 220 | insecure 87, secure 72 (33%), not enough info 30 (14%), partial 28, explanation 3 |
| Yes/no questions | 206: "yes = safe" 103, "yes = problem" 103; 176 definite answers: "no" 94, "yes" 82 (53% "no"); 30 inconclusive. Plus 13 open and 1 choice question (44 stored `n/a`) |
| Examples checked | exactly the 220 current examples: release v2 (200, equal to the saved text) + the 20 approved twins at their approved versions. No release was built. |
| Label file | 234 rows, 234 different IDs: each of the 220 current examples has exactly one human-reviewed label, plus 14 historical rows (the superseded v1 examples). The first 214 rows are unchanged. |
| Entry 8 | the only entry for this draft; draft and result fingerprints match their files; 20 accepted IDs; entries 1–7 unchanged |
| Project tests | 204 pass |

This completes the safe-twin label review. Adding the twins to a release and any training remain separate decisions.
