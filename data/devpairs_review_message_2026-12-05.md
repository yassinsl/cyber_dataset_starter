# Dev pairs decision (2026-12-05)

**Reviewer: Yassin Lahssini** · in chat · decides `data/devpairs_draft_2026-12-05.jsonl` (sha256 `3d101e4b31a4457738c69871055d7f17d5fc6fc9cddcd1893cd59e987dd92a19`, revision r2, 32 rows, 16 pairs) and the dev-set scoring rule in `results/v0.2/diagnosis/devpairs_sheet.py`. Record: [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md).

His message, word for word:

> Claude, I approve all 16 matched pairs in the current revision for evaluation, including all 32 expected verdicts and the scoring rule. Record this message as my decision. A clear, consistent conclusion earns verdict credit, and first-word compliance is reported separately.
> Please make two wording corrections in the review-sheet generator and regenerate the sheet:
>
> 1. Replace “43 of 43 found word for word” with “All 43 quotations were verified against 17 pinned sources. Forty matched exactly, two matched after whitespace normalization, and one also required normalizing the superscript in NIST’s `2^32` limit.”
> 2. Replace “a gain cannot come from shared source text” with “The 20 new training examples will exclude all 17 dev-set sources. The existing training set already cites 12 of them.” Use the same wording wherever the experiment plan repeats that claim.
>
> Keep the reviewed questions, labels and scoring rule as approved. Verify that the regenerated sheet contains all 16 pairs exactly once and that each of the 32 model inputs contains only its question. Send me the updated sheet path, the approval-record location and a short summary of the checks.
> This approval covers the evaluation data and scoring rule only. Stop before running inference or training.
