# Batch 10 revision 1 decision (2026-12-03)

**Reviewer: Yassin Lahssini** · in chat · decides `data/candidates/batch10_gap_fill_fixes.jsonl` (sha256 `0d6d098b5894c880b3af71968b1ba7d2a5131bf63767c73ca5e2e88b7f1bece4`).

He pasted a review of revision 1 (a recommendation from Codex; copy: `batch10_review_report_r1_2026-12-03.md`) and asked Claude to check it. Claude checked it and proposed two additions. Claude then asked, word for word:

> Do you adopt this review (16 approve, 6 fix) plus my two additions?

Yassin Lahssini answered, word for word:

> Yes, adopt it

The two additions he adopted, as Claude wrote them:

- Row 22: the same quote also means signed URLs created under the old shared policy keep working until they expire. The revision should say to check how long they last.
- Row 24: Codex says to use "fresh or reset fixtures", but the pinned Supabase guide says not to rely on resetting the database and to give each test suite its own user IDs. I'd go with "fresh fixtures with unique IDs".

Recorded in the sheet boxes: the 16 rows the review recommends approving as `approve`, with its scores and its note, word for word; rows 2, 4, 6, 7, 22 and 24 as `fix`, with its note and, for rows 22 and 24, the addition. Each row matched by row number and example ID. Rows 25 and 30 are approved as written; the optional wording points Claude raised for them were not adopted.
