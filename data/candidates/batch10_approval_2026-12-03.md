# Batch 10 approval record (2026-12-03)

**Reviewer: Yassin Lahssini** · Draft author: Claude

Yassin Lahssini approved 8 batch 10 examples as written ("Record these eight approvals as written. I accept the scores and review notes for these exact versions.") and requested fixes for the other 22 (copy of his message: `batch10_review_message_2026-12-03.md`; the review report he adopted, a recommendation from Codex: `batch10_review_report_2026-12-03.md`). Before anything was written: the candidate file's sha256 started with `714353e641b4` and the report's with `fe2cc104cc3a`, as he stated; each row matched by row number and example ID.

| Row | Example ID | Accuracy / Evidence / Clarity | Review note he adopted (word for word) |
|---:|---|---|---|
| 5 | `cyber-idorexport-001` | 5 / 5 / 4 | A second customer actually received the PDF. The common invoice loader is a concrete way to enforce ownership for both the detail and export routes. The cross-customer test checks the reported failure. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html) |
| 12 | `cyber-storedproc-001` | 5 / 5 / 5 | The stored procedure concatenates untrusted text after the application binds its parameter. The static SQL rewrite keeps the search value as data, and the dynamic alternative separates values from selectable identifiers. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) · [Microsoft sp_executesql](https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-executesql-transact-sql) |
| 13 | `cyber-defusedxml-001` | 5 / 5 / 5 | The named parser supports DTD rejection and defaults to rejecting entities and external references. The body limit and the normal-invoice test make the answer appropriately scoped to parsing. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html) · [defusedxml options](https://github.com/tiran/defusedxml#defusedxml-python-xml-bomb-protection) |
| 14 | `cyber-regexmatch-001` | 5 / 5 / 5 | Python’s fullmatch enforces both the alphabet and the length across the complete username. The proposed cases cover a trailing newline, punctuation and the length boundary. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [Python re](https://docs.python.org/3/library/re.html#re.fullmatch) |
| 18 | `cyber-aesgcm-001` | 5 / 5 / 5 | Tink’s authenticated encryption binds the ciphertext to the expected row ID supplied during decryption. The row-swap and rotation checks cover two different failure modes. The answer appropriately limits its conclusion to storage. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [Google Tink AEAD](https://developers.google.com/tink/aead) |
| 19 | `cyber-nosniff-001` | 4 / 5 / 4 | The sampled CDN responses carry the required header and matching content types. The verdict is reasonable for those responses. A representative GET during the rescan would strengthen the original HEAD checks, especially for download and error routes. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) · [HTTP HEAD semantics](https://www.rfc-editor.org/rfc/rfc9110#section-9.3.2) |
| 20 | `cyber-dbprivate-001` | 5 / 5 / 5 | The private listener, firewall and PostgreSQL rule restrict different layers. The hostssl rule requires TLS for the named database, user and source. Checking certificate validation and testing a second internal host fit the network-exposure question. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) · [PostgreSQL host authentication](https://www.postgresql.org/docs/current/auth-pg-hba-conf.html) |
| 21 | `cyber-agentconfirm-001` | 5 / 5 / 5 | The executor currently trusts a flag supplied by the model. The replacement ties approval to the authorized actor and exact customer operation and requires single-use verification at execution. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) |

## How it was saved

- `python scripts/candidates.py apply --candidates data/candidates/batch10_gap_fill.jsonl --reviewer "Yassin Lahssini"`: 8 added; the 22 `fix` rows stayed pending.
- Run a second time: 0 added.

## Verified after saving (actual results)

- Each of the 8 has exactly one brief and one review. Question, answer and leakage keys equal the first draft he reviewed; the draft attribution (`Claude (draft for human review)`) is kept; reviewer, scores and note equal his message and the adopted note.
- Counts: 192 approved records (14 superseded), **178 current examples**. Batch 10: 8 of 30 approved; the 22 others are at revision 1, pending his review.
- 199 project tests pass.
- Example approvals only. The batch-wide label decision is separate and pending.
