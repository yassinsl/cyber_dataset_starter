# Dev pairs approval record (2026-12-05)

**Reviewer: Yassin Lahssini** · in chat, 2026-12-05 · Draft author: Claude (revision r2) · Recorded by Claude, who made no decision.

Yassin Lahssini approved all 16 matched pairs of the current revision for evaluation, including all 32 expected verdicts and the dev-set scoring rule. Copy of his message, word for word: [`devpairs_review_message_2026-12-05.md`](devpairs_review_message_2026-12-05.md).

## What the approval covers (these exact bytes)

| Item | Approved version |
|---|---|
| Data | `data/devpairs_draft_2026-12-05.jsonl`: 32 rows, 16 pairs, revision r2 (pairs 8, 9, 12, 15 rewritten on 2026-12-05; the other 12 as first drafted). sha256 `3d101e4b31a4457738c69871055d7f17d5fc6fc9cddcd1893cd59e987dd92a19` |
| Expected verdicts | All 32: every flawed half insecure, every fixed half secure; expected conclusions 16 "yes", 16 "no" (table below) |
| Scoring rule | The "Scoring rule for this dev set" text (`SCORING` in `results/v0.2/diagnosis/devpairs_sheet.py`, 8 lines). sha256 of the text joined with newlines: `0f79b805967267f26f1b05206b19bcc9254e660071b72c1bae7ed4741d0e34b0` |

His words on the rule: "A clear, consistent conclusion earns verdict credit, and first-word compliance is reported separately."

His words on the scope: "This approval covers the evaluation data and scoring rule only. Stop before running inference or training."

The data file still carries its draft `label_status` values. They were left as they were so the file stays byte-identical to what he approved; this record is where the approval lives. `devpairs_sheet.py` shows the approval, and `devpairs_checks.py` reports it as applying, only while both sha256 values above still match.

**Not covered by this approval:** running any model on these questions (inference), training, the 20 safe twins (one drafted, still pending review), S2, S3 and the Q58 label conflict. The official v0.2 scores (r1) and their rule are unchanged.

## The 16 pairs approved

| # | Pair | Revision | Question form | Flawed half: verdict, conclusion | Fixed half: verdict, conclusion |
|---:|---|---|---|---|---|
| 1 | `devpair-idor-hidden-userid` | r1 | yes_means_safe | insecure, "no" | secure, "yes" |
| 2 | `devpair-sessionid-generator` | r1 | yes_means_insecure | insecure, "yes" | secure, "no" |
| 3 | `devpair-sqli-psycopg-format` | r1 | yes_means_safe | insecure, "no" | secure, "yes" |
| 4 | `devpair-xxe-dotnet-dtd` | r1 | yes_means_insecure | insecure, "yes" | secure, "no" |
| 5 | `devpair-k8s-sa-token-mount` | r1 | yes_means_safe | insecure, "no" | secure, "yes" |
| 6 | `devpair-drf-serializer-fields` | r1 | yes_means_insecure | insecure, "yes" | secure, "no" |
| 7 | `devpair-dotnet-binaryformatter` | r1 | yes_means_safe | insecure, "no" | secure, "yes" |
| 8 | `devpair-aesgcm-nonce` | r2 | yes_means_insecure | insecure, "yes" | secure, "no" |
| 9 | `devpair-rls-update-withcheck` | r2 | yes_means_safe | insecure, "no" | secure, "yes" |
| 10 | `devpair-rails-html-safe` | r1 | yes_means_insecure | insecure, "yes" | secure, "no" |
| 11 | `devpair-cache-public-private` | r1 | yes_means_safe | insecure, "no" | secure, "yes" |
| 12 | `devpair-column-select-grant` | r2 | yes_means_insecure | insecure, "yes" | secure, "no" |
| 13 | `devpair-rls-user-metadata` | r1 | yes_means_safe | insecure, "no" | secure, "yes" |
| 14 | `devpair-cache-unkeyed-header` | r1 | yes_means_insecure | insecure, "yes" | secure, "no" |
| 15 | `devpair-xxe-php-noent` | r2 | yes_means_safe | insecure, "no" | secure, "yes" |
| 16 | `devpair-efcore-fromsqlraw` | r1 | yes_means_insecure | insecure, "yes" | secure, "no" |

## Wording corrections asked for in the same message (no question, label or rule changed)

1. Review sheet, checks table: "43 of 43 found word for word" replaced by his sentence: "All 43 quotations were verified against 17 pinned sources. Forty matched exactly, two matched after whitespace normalization, and one also required normalizing the superscript in NIST’s `2^32` limit." Checked before writing: 40 exact, 2 after whitespace normalization (one NIST quote, one PHP manual quote), 1 NIST quote after whitespace and superscript normalization; the 43 quotes match in 17 distinct pinned documents.
2. Review sheet, experiment rule, and the experiment plan (`results/v0.2/diagnosis/diagnosis_2026-12-05_corrected.md`, the dev-set list): "a gain cannot come from shared source text" (in the plan: "a gain can't come from shared source text") replaced by his sentences: "The 20 new training examples will exclude all 17 dev-set sources. The existing training set already cites 12 of them." Checked: the checker counts 1 to 4 training rows citing each of the 12 main sources, and 0 for the 5 pages pinned on 2026-12-05.

3. Afterwards Claude pointed out that the experiment plan still said the quotes were "found word for word" (dev-set list). Yassin answered "Fix it, then push", so that phrase there was replaced by the same sentence as in correction 1.

The reviewed diagnosis (`diagnosis_2026-12-05.md`) was left unchanged, as before.

## Verified after regenerating (actual results, 2026-12-05)

- `devpairs_checks.py`: all checks passed (output in `results/v0.2/diagnosis/devpairs_checks_output.txt`); it reports the approval as applying, because the data file is byte-identical to the approved revision.
- Data file sha256 unchanged before and after: `3d101e4b31a4…`. The data builder was not re-run.
- Sheet `data/devpairs_review_sheet_2026-12-05.md`: 16 pair sections numbered 1 to 16 and 16 summary rows, each pair exactly once; the flawed question printed for each pair equals the approved data word for word; 16 decisions shown as approved, no empty boxes. Compared with the previous sheet, only the status line, the two corrected passages and the per-pair labels changed.
- The 32 model inputs (shuffled, neutral IDs dev-01 to dev-32): each has only `input_id` and one user message, and each message is exactly its question; nothing else. The file is byte-identical to the r2 dry run Claude read in full earlier (sha256 `02219f3c0791…`).
- No inference and no training were run.
