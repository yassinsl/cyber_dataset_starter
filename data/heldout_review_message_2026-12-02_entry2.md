# Held-out review message, entry 2 (2026-12-02)

**Reviewer: Yassin Lahssini** · sent in chat as pasted text, his whole message · decides the 10 rows of `data/heldout_review_form_2026-12-02_pending10.md` · recorded as entry 2 of `data/heldout_reviews.jsonl`.

Copied word for word below.

---

Claude, I accept all ten recommendations as my decisions. Please record `confirm` for each row in `data/heldout_review_form_2026-12-02_pending10.md`, using the versions and verdicts below. You can use the notes as written.

| Row | Example | Version | Verdict | Expected answer | Note |
|---:|---|---|---|---|---|
| 4 | authzbatch | R1 | secure | yes | The server filters each document before sending data to the browser. Later actions have their own authorization checks. |
| 5 | lambdarole | R1 | insecure | no | The shared wildcard role exceeds the function’s needs. The explanation accounts for other AWS policies when describing effective access. |
| 8 | iacdecom | R2 | secure | yes | The team checks live inventory, backups and recovery bins before closing the trial and verifies that no recoverable copy remains under its retention policy. |
| 14 | sbomsig | R1 | secure | no | The deployed image digest maps to its environment, so advisory tickets identify the affected deployments. |
| 18 | clientprice | R1 | secure | yes | The server calculates the charge, enforces product-specific quantity limits and validates single-use coupons. |
| 26 | loginbuckets | R1 | secure | yes | The two independent limits cover repeated failures against one username across IPs and failures from one IP across usernames. |
| 28 | jwtclaims | R2 | secure | no | The API accepts both RFC 9068 access-token types. A token with a missing or different `typ` fails even if the same provider signed it. |
| 31 | dormantacct | R1 | insecure | yes | The departed contractor’s account can remain active indefinitely unless someone files a removal ticket. |
| 34 | configscan | R2 | secure | no | All 40 servers passed the scan. The log covers every subsequent baseline change, including automated changes, and shows none. |
| 37 | hrcsp | R1 | partial | yes | The CSP restricts external script sources, permits inline scripts and sets no framing restriction. |

Record these ten decisions once under **Yassin Lahssini**. My confirmation applies to the verdicts and notes above. Keep the existing draft-author and source attribution.

Then finalize the held-out batch using the project’s normal workflow. Verify that it contains **40 confirmed questions in 20 complete pairs**: 30 previously confirmed originals, seven revision 1 questions and three revision 2 questions. Check that every ID appears once, the selected versions match the table, and the questions remain reserved for evaluation.

Please report the saved review entry, the final batch count, the total held-out count after merging, and the files changed.
