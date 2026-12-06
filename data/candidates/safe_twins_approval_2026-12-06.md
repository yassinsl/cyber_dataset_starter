# Safe twins approval record (2026-12-06)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved 11 safe twins as written at revision 2 (`safe_twins_2026-12-05_r2.jsonl`, sha256 `5b8cc263cc40fd2d2928749bf96d44de52f19fd246b84e15e088f4ef9008f326`, checked against the SHA-256 in his message before anything was written). He marked the other 9 `fix`. His message is copied word for word in `safe_twins_review_message_2026-12-06.md`. Each row was matched by row number and example ID. His words went into the revision 2 review sheet only.

| Row | Example ID | Version | Accuracy / Evidence / Clarity | His note (word for word) |
|---:|---|---|---|---|
| 2 | `cyber-anonread-002-safe` | revision 2 | 5 / 5 / 5 | The restrictive guest check and the permissive owner policy together limit reads to each permanent customer’s own orders. |
| 4 | `cyber-clobberwidget-002-safe` | revision 2 | 5 / 5 / 4 | The loader takes its URL from a local constant. The regression test checks which script the browser actually requests. |
| 7 | `cyber-settimeouthash-002-safe` | revision 2 | 5 / 5 / 5 | Only listed functions can reach the timer, and malformed percent encoding is handled as an unknown tour step. |
| 9 | `cyber-tenantcache-002-safe` | revision 2 | 5 / 5 / 5 | Membership is checked before the cache read. The test uses the same report ID in two tenants and checks both request orders. |
| 12 | `cyber-screenfailopen-002-safe` | revision 2 | 5 / 5 / 5 | A timeout leaves the payment pending. The proposed test checks that money moves only after a completed screen clears it. |
| 13 | `cyber-tenantbypass-002-safe` | revision 2 | 5 / 5 / 5 | RLS is enabled, the request role is subject to it, and the proposed database test checks both tenants’ fixtures independently of the API header check. |
| 14 | `cyber-agentconfirm-002-safe` | revision 2 | 5 / 5 / 4 | The server binds the rep’s approval to one customer and consumes it atomically. The proposed replay checks that the approval works only once. |
| 15 | `cyber-dbrootnoverify-002-safe` | revision 2 | 5 / 5 / 5 | The answer covers certificate and hostname verification, the application account’s limited privileges, and the separate migration account. |
| 16 | `cyber-segment-002-safe` | revision 2 | 5 / 5 / 5 | Service A authorizes B only for order totals. The proposed test also checks refusal of another API operation and isolation of the database port. |
| 17 | `cyber-publicbucket-002-safe` | revision 2 | 5 / 5 / 5 | The verdict is scoped to downloads using the user’s session. Signed links and service-key access are addressed separately. |
| 18 | `cyber-twigraw-002-safe` | revision 2 | 5 / 5 / 5 | Twig’s pinned documentation supports the key claim that nl2br escapes input before inserting line breaks. The proposed test checks the rendered HTML. |

Marked `fix` (pending, nothing saved): rows 1, 3, 5, 6, 8, 10, 11, 19, 20. Revision 3 of those rows is in `safe_twins_2026-12-05_r3.jsonl`.

## How it was saved

- His decisions, scores and notes were written into the empty boxes of `safe_twins_2026-12-05_r2_review.md` with the project's `fill_box`. Each value came from the tables in his saved message, and each row's ID was checked against its sheet heading. The 9 `fix` rows got `DECISION: fix`, with his requested change as NOTES and no scores.
- `.venv/bin/python scripts/candidates.py apply --candidates data/candidates/safe_twins_2026-12-05_r2.jsonl --reviewer "Yassin Lahssini"`: 11 added; 9 still pending (fix); 0 rejected.
- Run a second time: 0 added (all 11 reported "already applied").

## Verified after saving (actual results)

- `data/briefs.jsonl` and `data/reviews.jsonl` went from 214 to 225 lines. The 214 earlier lines are byte for byte unchanged.
- Each of the 11 has exactly one brief and one review. The saved question and answer equal revision 2 exactly. Reviewer `Yassin Lahssini`, date 2026-12-06, status `approved`, and the scores and note equal his table. The leakage keys and verified facts (one per quote) match the r2 row. Each review carries its license attribution and license text.
- Row 18 (`cyber-twigraw-002-safe`): its brief cites 3 pinned sources (Symfony Cheat Sheet and the two Twig pages). Its review keeps both Twig references as additional sources, each with license `BSD-3-Clause`, the Twig copyright line and the BSD license text. Its evidence is titled by source: Symfony Cheat Sheet, Twig `nl2br`, Twig `raw`.
- **Build check (scratch only, not `data/build`):** `curate.py from-briefs` plus `curate.py review` over all 225 records give 211 current approved rows, including the 11 twins.
- **Bug found and fixed.** The first build attempt stopped on row 18 with `$.licensing: unexpected field`. The cause was Claude's own change to `candidates.py` earlier today: it saves second-source licenses as `licensing.additional_sources`, but `schema.json` allows only four licensing fields. The saved review was left as it is, since reviews are never edited in place. Instead, `curate.py` now folds the extra sources into the four allowed fields when it builds a row (`merged_licensing`). In the built row 18 these are:
  - license `CC-BY-SA-4.0 AND BSD-3-Clause`
  - all three attributions
  - both BSD texts

  Single-source rows are unchanged. A regression test was added; 204 tests pass.
- No release, label file or training data was changed. `candidates.py rebuild` was not run (it writes the build files a release is made from). No inference or training.
