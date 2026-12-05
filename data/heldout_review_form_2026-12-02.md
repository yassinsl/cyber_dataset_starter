# Held-out questions review form (40 drafts, 2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each question, check the suggested verdict against the question and the source passage, fill in the box, then say in chat that the form is ready.
Your answers will be copied word for word. Keep each answer on the same line.

- `confirm`: the suggested verdict is right as drafted.
- `fix`: put the right verdict in VERDICT (secure, insecure, partial or not enough info) and/or describe a wording change in NOTES.
- An empty decision keeps the question pending. Nothing is added to the held-out set until you decide.

- **What these are:** 20 pairs from 20 documents never used in training (15 OWASP cheat sheets at commit `7af0ef1b`, 5 ATT&CK v20.1 mitigations). Each pair has an original (insecure, partial or not enough info) and a secure version of the same scenario.
- **File:** `data/heldout_draft_2026-12-02.jsonl` (sha256 `e984807efd68cbcb70eefc17ffef3ee1c5c4717ab398981d037c0b0b45f60b02`); source passages in `data/heldout_draft_evidence_2026-12-02.jsonl`. Every question, suggested verdict and "why" note below is an AI draft by Claude.
- **Checks run (2026-12-02):** every quoted passage found word for word in its pinned source; none of the 20 documents appears in the briefs, reviews, candidate files, the v1b release or the existing held-out files; highest similarity to any of 411 existing questions 0.40 (flag level 0.60); same format as the existing held-out files.
- These questions are for testing only and never go into training.

## Summary

| # | ID | Variant | Suggested verdict | Question type | Expected answer |
|---|---|---|---|---|---|
| 1 | heldout-storedproc-01 | original | insecure | yes = safe | no |
| 2 | heldout-storedproc-02s | secure | secure | yes = problem | no |
| 3 | heldout-authzbatch-01 | original | insecure | yes = problem | yes |
| 4 | heldout-authzbatch-02s | secure | secure | yes = safe | yes |
| 5 | heldout-lambdarole-01 | original | insecure | yes = safe | no |
| 6 | heldout-lambdarole-02s | secure | secure | yes = problem | no |
| 7 | heldout-iacdecom-01 | original | insecure | open | — |
| 8 | heldout-iacdecom-02s | secure | secure | yes = safe | yes |
| 9 | heldout-redos-01 | original | insecure | yes = problem | yes |
| 10 | heldout-redos-02s | secure | secure | yes = safe | yes |
| 11 | heldout-emailverify-01 | original | insecure | yes = safe | no |
| 12 | heldout-emailverify-02s | secure | secure | yes = problem | no |
| 13 | heldout-sbomsig-01 | original | not enough info | yes = safe | — |
| 14 | heldout-sbomsig-02s | secure | secure | yes = problem | no |
| 15 | heldout-llmrefund-01 | original | insecure | yes = safe | no |
| 16 | heldout-llmrefund-02s | secure | secure | yes = problem | no |
| 17 | heldout-clientprice-01 | original | insecure | yes = problem | yes |
| 18 | heldout-clientprice-02s | secure | secure | yes = safe | yes |
| 19 | heldout-adminnet-01 | original | insecure | yes = problem | yes |
| 20 | heldout-adminnet-02s | secure | secure | yes = safe | yes |
| 21 | heldout-vpcdb-01 | original | not enough info | yes = problem | — |
| 22 | heldout-vpcdb-02s | secure | secure | yes = problem | no |
| 23 | heldout-postmsg-01 | original | insecure | yes = problem | yes |
| 24 | heldout-postmsg-02s | secure | secure | yes = safe | yes |
| 25 | heldout-loginbuckets-01 | original | partial | yes = safe | no |
| 26 | heldout-loginbuckets-02s | secure | secure | yes = safe | yes |
| 27 | heldout-jwtclaims-01 | original | insecure | open | — |
| 28 | heldout-jwtclaims-02s | secure | secure | yes = problem | no |
| 29 | heldout-commentdom-01 | original | insecure | yes = safe | no |
| 30 | heldout-commentdom-02s | secure | secure | yes = problem | no |
| 31 | heldout-dormantacct-01 | original | insecure | yes = problem | yes |
| 32 | heldout-dormantacct-02s | secure | secure | yes = safe | yes |
| 33 | heldout-configscan-01 | original | not enough info | yes = safe | — |
| 34 | heldout-configscan-02s | secure | secure | yes = problem | no |
| 35 | heldout-dlpchannels-01 | original | partial | yes = safe | no |
| 36 | heldout-dlpchannels-02s | secure | secure | open | — |
| 37 | heldout-hrcsp-01 | original | partial | yes = problem | yes |
| 38 | heldout-hrcsp-02s | secure | secure | yes = problem | no |
| 39 | heldout-uacoff-01 | original | insecure | yes = problem | yes |
| 40 | heldout-uacoff-02s | secure | secure | yes = safe | yes |

Totals: secure 20, insecure 14, partial 3, not enough info 3 · yes = safe 18, yes = problem 19, open 3 · expected answers: yes 17, no 17, none 6.

---

## 1. heldout-storedproc-01

**Variant:** original · **Suggested:** insecure · yes = safe · expected answer no · **Source:** [Query Parameterization cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Query_Parameterization_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our C# code calls the SQL Server stored procedure `SearchInvoices` and passes `@Customer` as a proper `SqlParameter`. Inside the procedure, the query is built like this:

```sql
SET @sql = 'SELECT id, total FROM invoices WHERE customer = ''' + @Customer + '''';
EXEC(@sql);
```

Since the application passes `@Customer` as a parameter, is this procedure safe from SQL injection?

### Source passage (word for word)

> If you are using Stored Procedures, and you are dynamically constructing SQL inside them, you can also introduce SQL injection vulnerabilities.

### Why Claude suggests this verdict (AI draft)

The app's parameter protects only the call. Inside, the procedure glues `@Customer` into a string and runs it with `EXEC`, so a value containing a quote changes the SQL.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: The application binds the parameter, but the procedure concatenates its value into executable SQL.
```

---

## 2. heldout-storedproc-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [Query Parameterization cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Query_Parameterization_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our C# code calls the SQL Server stored procedure `SearchInvoices` and passes `@Customer` as a proper `SqlParameter`. Inside the procedure, the dynamic query runs like this:

```sql
SET @sql = N'SELECT id, total FROM invoices WHERE customer = @c';
EXEC sp_executesql @sql, N'@c NVARCHAR(100)', @c = @Customer;
```

Can a crafted customer value still inject SQL through this procedure?

### Source passage (word for word)

> Bind variables are used to tell the database that the inputs to this dynamic SQL are 'data' and not possibly code

### Why Claude suggests this verdict (AI draft)

`sp_executesql` passes `@Customer` as a bound value, so the database treats it as data; nothing is joined into the SQL text.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The inner query also binds the customer value. The verdict is scoped to injection through that value.
```

---

## 3. heldout-authzbatch-01

**Variant:** original · **Suggested:** insecure · yes = problem · expected answer yes · **Source:** [Authorization Decisions And Output Handling cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our document list page sends one batch request to our policy service, asking whether the signed-in user may view each of the 50 documents on the page. If the policy service times out, our code shows all 50 documents so the page doesn't break for users. Does this create a security problem?

### Source passage (word for word)

> Deny protected operations on PDP errors, timeouts, or unusable output.

### Why Claude suggests this verdict (AI draft)

Showing every document when the policy service times out fails open: anyone who can slow or break that service sees all 50 documents.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: A timeout reveals documents without a permit for each one.
```

---

## 4. heldout-authzbatch-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [Authorization Decisions And Output Handling cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our document list page sends one batch request to our policy service, asking whether the signed-in user may view each of the 50 documents on the page. We match each result to its document by ID and show a document only when its own result is an explicit permit; a missing result, an error or a timeout hides the document. Opening, editing or deleting a document runs its own server-side check. Is our enforcement of these batch results sound?

### Source passages (word for word)

> Match each response to its corresponding request using the ordering or identifiers defined by the API, and deny an item whose result is missing, invalid, or an error.

> An authorized list does not authorize a later update or delete.

### Why Claude suggests this verdict (AI draft)

Each result is matched to its own document, anything other than an explicit permit hides it, and later actions get their own checks.

### Your review

```
DECISION: Fix
VERDICT: secure
NOTES: Add: “The server filters the batch before sending any document data to the browser.” Hiding an item in the page could leave its contents in the response.
```

---

## 5. heldout-lambdarole-01

**Variant:** original · **Suggested:** insecure · yes = safe · expected answer no · **Source:** [Serverless FaaS Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our image-resize function on AWS Lambda runs when a photo lands in the `uploads` bucket and writes a thumbnail to the `thumbs` bucket. All twelve of our functions share one execution role whose policy allows `"Action": "*"` on `"Resource": "*"`, so deployments never fail on permissions. Is this permission setup acceptable for the resize function?

### Source passages (word for word)

> Use role-per-function (avoid shared high-privilege roles).

> Assign minimal IAM permissions to each function.

### Why Claude suggests this verdict (AI draft)

One shared role allowing every action on every resource means a bug or bad input in the resize function can reach everything in the account.

### Your review

```
DECISION: Fix
VERDICT: insecure
NOTES: Keep the question and verdict. Replace “can reach everything in the account” with “the role grants far more permissions than resizing requires; effective access also depends on other AWS policies and explicit denies.”
```

---

## 6. heldout-lambdarole-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [Serverless FaaS Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Serverless_FaaS_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our image-resize function on AWS Lambda runs when a photo lands in the `uploads` bucket and writes a thumbnail to the `thumbs` bucket. It has its own execution role, used by no other function, that allows only `s3:GetObject` on `arn:aws:s3:::uploads/*`, `s3:PutObject` on `arn:aws:s3:::thumbs/*`, and writing to its own log group. Is this function over-permissioned?

### Source passages (word for word)

> Assign minimal IAM permissions to each function.

> Use role-per-function (avoid shared high-privilege roles).

### Why Claude suggests this verdict (AI draft)

The function has its own role, limited to reading one bucket, writing another and logging, which is all it needs.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The dedicated role limits access to the input objects, thumbnail destination and function logs described.
```

---

## 7. heldout-iacdecom-01

**Variant:** original · **Suggested:** insecure · open · expected answer — · **Source:** [Infrastructure as Code Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

When a customer's trial ends, our cleanup script deletes the trial's virtual machines. The trial's database snapshots and the storage volume holding the customer's uploads stay in our cloud account; they carry no tags, and nothing in our inventory tracks them. What is wrong with this decommissioning, and what should the process do?

### Source passages (word for word)

> Decommissioning - whenever a resource deletion is initiated, ensure the underlying configurations are erased, data is securely deleted and the resource is completely removed from the runtime as well as from the inventory management.

> untagged assets are most likely to result in ghost resources

### Why Claude suggests this verdict (AI draft)

The snapshots and the upload volume still hold the customer's data, and untagged, untracked leftovers become ghost resources that nobody secures or deletes.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: The snapshots and upload volume retain customer data outside the inventory.
```

---

## 8. heldout-iacdecom-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [Infrastructure as Code Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

When a customer's trial ends, `terraform destroy` removes the trial's virtual machines, database, database snapshots and storage volume, all created by the trial's Terraform module. A check after the destroy confirms that no resource tagged with the trial's ID remains, and only then is the trial's inventory entry closed. A nightly job also lists any cloud resource missing our `owner` and `env` tags and opens a ticket for it. Does this process fully decommission a finished trial?

### Source passages (word for word)

> Decommissioning - whenever a resource deletion is initiated, ensure the underlying configurations are erased, data is securely deleted and the resource is completely removed from the runtime as well as from the inventory management.

> The only solution to this is careful tagging and monitoring for untagged resources.

### Why Claude suggests this verdict (AI draft)

Everything the trial created is destroyed by the same module, removal is confirmed before the inventory entry closes, and untagged resources are caught nightly.

### Your review

```
DECISION: Fix
VERDICT: secure
NOTES: Add that the team reconciles actual cloud resources against the trial inventory and verifies deletion of its retained data before closing the trial. Searching by trial tag can miss resources with a missing or incorrect trial tag, even when they carry `owner` and `env` tags.
```

---

## 9. heldout-redos-01

**Variant:** original · **Suggested:** insecure · yes = problem · expected answer yes · **Source:** [Denial of Service cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Denial_of_Service_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our signup API, written in Node.js, checks usernames with `/^([a-zA-Z0-9]+)*$/` and puts no limit on how long the submitted username can be. Could a single request tie up our server?

### Source passage (word for word)

> On backtracking engines, patterns with nested or overlapping quantifiers such as `^(a+)+$` can take exponential time on some inputs, so one short request can keep a CPU core busy

### Why Claude suggests this verdict (AI draft)

`([a-zA-Z0-9]+)*` nests quantifiers, so a long run of letters ending in a symbol makes the backtracking engine try a huge number of splits. With no length limit, one request can hold a CPU core.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: The unbounded input and nested repetition support the stated risk on a backtracking engine.
```

---

## 10. heldout-redos-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [Denial of Service cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Denial_of_Service_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our signup API, written in Node.js, rejects any username longer than 32 characters before matching it, then checks it with `/^[a-zA-Z0-9_]{3,32}$/`. Is this check safe from regular-expression denial of service?

### Source passage (word for word)

> limit the input length before matching

### Why Claude suggests this verdict (AI draft)

The length is capped before matching and the pattern has no nested or overlapping quantifiers, so matching stays fast.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The length check happens before matching, and the expression uses one bounded character class.
```

---

## 11. heldout-emailverify-01

**Variant:** original · **Suggested:** insecure · yes = safe · expected answer no · **Source:** [Email Validation and Verification cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

When someone signs up, our app creates the account, signs them in with full access straight away, and emails a "please verify" link. Nothing in the app ever checks whether the link was clicked. Does this confirm that the person owns the email address they entered?

### Source passages (word for word)

> Email ownership must be verified before enabling account use.

> Do not activate accounts before verification is completed

### Why Claude suggests this verdict (AI draft)

The account gets full access before verification and the link is never checked, so anyone can sign up with someone else's address.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: Sending the link supplies no proof of mailbox control when the application grants full access without redemption.
```

---

## 12. heldout-emailverify-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [Email Validation and Verification cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

When someone signs up, our app creates the account in an unverified state that can't use any feature. It emails a link containing a random 32-byte token from a cryptographically secure generator; the token expires after 24 hours and is deleted once used, and only then is the account activated. Is there a gap in how we verify email ownership?

### Source passages (word for word)

> Use cryptographically secure, random tokens

> Single-use

> Time-limited

> Do not activate accounts before verification is completed

### Why Claude suggests this verdict (AI draft)

The account stays unusable until a secure random, single-use, time-limited token comes back, as the guidance asks.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: Activation requires redemption of a cryptographically random, expiring, single-use token sent to the address.
```

---

## 13. heldout-sbomsig-01

**Variant:** original · **Suggested:** not enough info · yes = safe · expected answer — · **Source:** [Dependency Graph SBOM cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

A vendor ships a signed SBOM with each release of its library, and our pipeline confirms that the signature is valid. Based on that, is this release free of known vulnerable components?

### Source passage (word for word)

> Valid signatures authenticate claims and protect their integrity. They do not prove that an SBOM is accurate or complete, that software is safe, or that a trusted builder has not been compromised.

### Why Claude suggests this verdict (AI draft)

A valid signature shows who issued the SBOM and that it wasn't changed. It says nothing about whether the listed components have known vulnerabilities, so we can't tell until they are checked against vulnerability data.

### Your review

```
DECISION: Confirm
VERDICT: not enough info
NOTES: A valid signature alone cannot establish that the component inventory is complete or free of known vulnerabilities.
```

---

## 14. heldout-sbomsig-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [Dependency Graph SBOM cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

For each release, our build creates a CycloneDX SBOM of the exact build output and a signed attestation that binds the SBOM to the image's digest. Before deploying, our pipeline checks the signature, the allowed signer identity, the image digest and the attestation type, and rejects the release if any check fails. The SBOMs are kept with each release, and only the release pipeline can write to that store. Every night they are matched against new vulnerability advisories, and each match opens a ticket. Is our process missing a step needed to trust and use these SBOMs?

### Source passages (word for word)

> Bind the SBOM to the final artifact's cryptographic digest through a signed attestation

> validate signatures, allowed signer identities, the artifact digest, and the expected attestation type

> Map release SBOMs to deployed systems and reassess components when new advisories arrive.

### Why Claude suggests this verdict (AI draft)

The SBOM is bound to the image digest by a signed attestation, verified before deployment, kept with restricted write access and rechecked against new advisories.

### Your review

```
DECISION: Fix
VERDICT: secure
NOTES: Add: “We map each deployed image digest to its environment, and advisory tickets identify the affected deployments.” The cited passage explicitly calls for that mapping. The draft currently describes only release storage and advisory matching.
```

---

## 15. heldout-llmrefund-01

**Variant:** original · **Suggested:** insecure · yes = safe · expected answer no · **Source:** [LLM Prompt Injection Prevention cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our support chatbot can call a tool `issue_refund(order_id, amount)` for any order in our system. To stop prompt injection, we block chat messages that contain phrases like "ignore previous instructions". Is that enough to stop a user from tricking the bot into refunding someone else's order?

### Source passages (word for word)

> Screening does not stop an injection that it fails to detect, and it does not cover content that arrives through other channels.

> Validate tool calls against user permissions and session context

### Why Claude suggests this verdict (AI draft)

Blocking phrases is not a security boundary: rewording gets past it, and the tool itself still accepts any order.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: The refund tool lacks an ownership check, and a chat phrase filter cannot enforce customer permissions.
```

---

## 16. heldout-llmrefund-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [LLM Prompt Injection Prevention cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our support chatbot can request a tool call `issue_refund(order_id, amount)`. The server that runs the tool, not the model, checks that the order belongs to the signed-in customer and that the amount is no more than what they paid, and any refund over $50 waits for a human agent to approve that exact refund. Could a prompt injection make the bot refund another customer's order?

### Source passages (word for word)

> Validate tool calls against user permissions and session context

> Implement tool-specific parameter validation

> Require human approval for consequential tool actions before execution.

### Why Claude suggests this verdict (AI draft)

The server enforces ownership and amount at the tool boundary, and larger refunds need human approval, so injected text can't widen what the tool does.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The question asks specifically about another customer’s order. The server independently enforces ownership before issuing the refund.
```

---

## 17. heldout-clientprice-01

**Variant:** original · **Suggested:** insecure · yes = problem · expected answer yes · **Source:** [Business Logic Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Business_Logic_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our checkout page posts `{"product_id": 812, "quantity": 2, "unit_price": 49.99}` to the server, and the server charges `quantity * unit_price`. The price can't be edited anywhere in our UI. Can a customer change how much they pay?

### Source passage (word for word)

> Never accept a price, subtotal, tax, or total from the client.

### Why Claude suggests this verdict (AI draft)

The server trusts a price sent by the browser. Hiding the field in the UI doesn't stop anyone from editing the request.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: The server charges a unit price supplied by the browser.
```

---

## 18. heldout-clientprice-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [Business Logic Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Business_Logic_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our checkout page posts only `{"product_id": 812, "quantity": 2, "coupon": "SPRING10"}`. The server looks up the price in our database, rejects quantities below 1, validates the coupon and computes the discount itself, and redeems a single-use coupon with an update that succeeds only if the coupon is still unused. Is the amount charged protected from tampering by the customer?

### Source passages (word for word)

> Accept product identifiers and quantities only, and compute the rest on the server from your own database.

> accept a coupon code, validate the code server-side, and apply the discount server-side

> mark each such operation complete in persistent storage and treat attempts to re-run it as errors

### Why Claude suggests this verdict (AI draft)

The browser sends only IDs, a quantity and a coupon code; the server computes the price and discount and redeems the coupon once.

### Your review

```
DECISION: Fix
VERDICT: secure
NOTES: Add: “The server accepts only whole-number quantities within the permitted range for that product.” Rejecting values below one still leaves fractional and excessive quantities unspecified in a question about the final charge.
```

---

## 19. heldout-adminnet-01

**Variant:** original · **Suggested:** insecure · yes = problem · expected answer yes · **Source:** [Zero Trust Architecture cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Zero_Trust_Architecture_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our internal admin dashboard has no sign-in. Instead, it only accepts connections from our office network and our VPN address range, and traffic inside the office network uses plain HTTP. Does relying on network location like this leave the dashboard exposed?

### Source passage (word for word)

> Every connection must be encrypted and authenticated, whether it's between your office and the cloud, between internal systems, or from home to work. Network location doesn't determine trust level.

### Why Claude suggests this verdict (AI draft)

Network location is the only gate and traffic is unencrypted, so anyone on the office network or VPN, including a compromised device there, can use the dashboard.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: A network address grants dashboard access, and internal HTTP leaves the traffic unencrypted.
```

---

## 20. heldout-adminnet-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [Zero Trust Architecture cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Zero_Trust_Architecture_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our internal admin dashboard requires each admin to sign in through our single sign-on with phishing-resistant MFA, checks the admin role on the server for every action, and is served only over TLS, including inside the office. Being on the office network or VPN grants no access by itself, and sessions expire after 8 hours. Does this setup follow the zero trust rule that network location doesn't determine trust?

### Source passages (word for word)

> Network location doesn't determine trust level.

> Authorize each resource session with the least privileges needed.

### Why Claude suggests this verdict (AI draft)

Every session is authenticated with phishing-resistant MFA, each action is authorized and encrypted, and the network grants nothing by itself.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The question asks about one zero-trust principle. Identity, per-action authorization and TLS apply regardless of network location.
```

---

## 21. heldout-vpcdb-01

**Variant:** original · **Suggested:** not enough info · yes = problem · expected answer — · **Source:** [Secure Cloud Architecture cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our architecture diagram shows our PostgreSQL database "inside our VPC", and that is all we know about its network setup so far. Can anyone on the internet connect to it directly?

### Source passages (word for word)

> Public subnets house components which will have an internet facing presence.

> Private subnets house components which should not have direct internet access.

### Why Claude suggests this verdict (AI draft)

"Inside the VPC" doesn't say whether the database sits in a public or private subnet, has a public IP, or what its security group allows. We can't tell yet.

### Your review

```
DECISION: Confirm
VERDICT: not enough info
NOTES: VPC membership alone gives no answer about direct internet reachability.
```

---

## 22. heldout-vpcdb-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [Secure Cloud Architecture cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our PostgreSQL database runs in a private subnet of our VPC: the subnet's route table has no route to an internet gateway, the database has no public IP address, and its security group allows port 5432 only from our app servers' security group. The app servers are in private subnets too, behind a load balancer in a public subnet. Can anyone on the internet connect to the database directly?

### Source passages (word for word)

> Private subnets house components which should not have direct internet access.

> This architecture prevents less hardened backend components or higher risk services like databases from being exposed to the internet directly.

### Why Claude suggests this verdict (AI draft)

Private subnet with no internet route, no public IP, and a security group open only to the app servers: there is no direct path from the internet.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The private routing, absence of a public address and app-only security group support the answer about direct connections.
```

---

## 23. heldout-postmsg-01

**Variant:** original · **Suggested:** insecure · yes = problem · expected answer yes · **Source:** [XS Leaks cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/XS_Leaks_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our payment page runs inside an iframe on our shop and reports the result with `parent.postMessage({status: 'paid', orderId, last4}, '*')`. The payment page doesn't restrict which sites may frame it. Could another website receive these messages?

### Source passage (word for word)

> Passing to the `targetOrigin` wildcard `*` causes any origin to receive the message.

### Why Claude suggests this verdict (AI draft)

With `'*'` as the target, any site that frames the payment page becomes its parent and receives the order ID and card digits.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: A different site that frames the page can become the receiving parent. The wildcard does not broadcast the message to every website.
```

---

## 24. heldout-postmsg-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [XS Leaks cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/XS_Leaks_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our payment page runs inside an iframe on `https://shop.example.com` and reports the result with `parent.postMessage({status: 'paid', orderId}, 'https://shop.example.com')`. The payment page also sends `Content-Security-Policy: frame-ancestors https://shop.example.com`. Is this message delivered only to our shop's origin?

### Source passage (word for word)

> always specify the exact `targetOrigin` in postMessage.

### Why Claude suggests this verdict (AI draft)

The browser delivers the message only if the parent page's origin is exactly the shop, and `frame-ancestors` also stops other sites framing the page.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The exact target origin limits delivery to the shop, and the framing policy independently restricts embedding.
```

---

## 25. heldout-loginbuckets-01

**Variant:** original · **Suggested:** partial · yes = safe · expected answer no · **Source:** [Bot Management and Anti-Automation cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our login endpoint's rate limit uses a single sliding-window bucket keyed on `login:<ip>:<username>`: five failed attempts per 15 minutes for each pair. Does this protect us against both credential stuffing across many accounts and password guessing against one account?

### Source passage (word for word)

> This creates one bucket per pair, which means a single IP can attempt the threshold against an unlimited number of usernames before any limit fires

### Why Claude suggests this verdict (AI draft)

One bucket per IP-and-username pair lets one IP try five passwords on every account, and many IPs can each try five on one account. It does slow one source hammering one account, so partial.

### Your review

```
DECISION: Confirm
VERDICT: partial
NOTES: A combined username-and-IP bucket limits repeated attempts on one pair, while attempts spread across pairs receive separate allowances.
```

---

## 26. heldout-loginbuckets-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [Bot Management and Anti-Automation cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our login endpoint checks two separate sliding-window buckets, and a request must be under both: one keyed on the username (five failed attempts per 15 minutes from any source) and one keyed on the client IP (30 failed attempts per 15 minutes across all usernames). When either limit is hit, it returns a plain `429 Too Many Requests`. Does this protect us against both credential stuffing across many accounts and password guessing against one account?

### Source passages (word for word)

> Per-username bucket

> limits attempts against any single account regardless of source IP

> limits the volume of attempts originating from one source against any account

### Why Claude suggests this verdict (AI draft)

Two independent buckets: the username bucket stops distributed guessing on one account, and the IP bucket stops one source sweeping many accounts.

### Your review

```
DECISION: Fix
VERDICT: secure
NOTES: Ask: “Does this limit repeated failures against one username across IPs and failures from one IP across usernames?” Those are the two properties the design demonstrates. The broader credential-stuffing question also includes activity spread across both dimensions.
```

---

## 27. heldout-jwtclaims-01

**Variant:** original · **Suggested:** insecure · open · expected answer — · **Source:** [REST Assessment cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/REST_Assessment_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our REST API accepts a bearer JWT when its signature verifies against our identity provider's public key and `exp` hasn't passed. It doesn't check `aud` or `iss`, and the same identity provider issues tokens for our three other apps. What, if anything, is missing from this token validation?

### Source passage (word for word)

> must be checked against the configuration of the API rather than trusted as presented.

### Why Claude suggests this verdict (AI draft)

Without `aud` and `iss` checks, a valid token issued for one of the other three apps is accepted by this API.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: The missing audience check matters directly because the issuer serves several apps. Include issuer validation in the answer too.
```

---

## 28. heldout-jwtclaims-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [REST Assessment cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/REST_Assessment_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our REST API accepts a bearer JWT only when its signature verifies with an allow-listed algorithm against our identity provider's key, `exp` and `nbf` are valid, `iss` equals our provider and `aud` equals our API's identifier. Malformed tokens get a 401, and each operation also checks that the token's scope grants it. Is a check missing from this token validation?

### Source passages (word for word)

> must be checked against the configuration of the API rather than trusted as presented.

> Check scope and role enforcement

### Why Claude suggests this verdict (AI draft)

Signature with an allow-listed algorithm, time claims, issuer, audience and scope are all checked, and malformed tokens fail cleanly.

### Your review

```
DECISION: Fix
VERDICT: secure
NOTES: Name the access-token profile the API accepts and state how it distinguishes those tokens from other token types the issuer produces. Alternatively, narrow the question to whether it validates the listed signature, claims and scopes.
```

---

## 29. heldout-commentdom-01

**Variant:** original · **Suggested:** insecure · yes = safe · expected answer no · **Source:** [Web Frontend Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Frontend_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our comment widget shows each comment with `el.innerHTML = comment.text`, and comments are written by other users. The server strips `<script>` tags before saving a comment. Is that enough to prevent XSS here?

### Source passages (word for word)

> The fundamental security rule is to never use innerHTML with untrusted data.

> <img src=abc onerror=alert('xss!')>

### Why Claude suggests this verdict (AI draft)

Stripping `<script>` doesn't stop markup like `<img src=x onerror=...>`, and `innerHTML` with other users' text runs it.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: Removing script tags still leaves untrusted markup reaching an HTML-parsing operation.
```

---

## 30. heldout-commentdom-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [Web Frontend Security cheat sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Frontend_Security_Cheat_Sheet.md) (7af0ef1b745f1a38ce905c00c5a592d5b3a515a9)

### Question

Our comment widget shows each comment as plain text with `el.textContent = comment.text`. Comments are written by other users, and the widget never puts them into HTML, attributes, URLs or scripts. Can a comment run script in other users' browsers through this code?

### Source passage (word for word)

> It treats inserted HTML tags as literal text and does not parse them. It is ideal for most text-only updates, such as displaying user comments, etc.

### Why Claude suggests this verdict (AI draft)

`textContent` treats the comment as plain text and never parses it as HTML, and the text isn't used in any other context.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The widget uses a text-only destination, and the question explicitly rules out reuse in an executable context.
```

---

## 31. heldout-dormantacct-01

**Variant:** original · **Suggested:** insecure · yes = problem · expected answer yes · **Source:** [ATT&CK M1018](https://attack.mitre.org/mitigations/M1018) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

A contractor left four months ago, but their account on our admin panel still works, because we only remove accounts when someone files a ticket. We have no rule for inactive accounts. Is this a security risk?

### Source passage (word for word)

> Use Case: Eliminates dormant accounts that could be exploited by attackers.

### Why Claude suggests this verdict (AI draft)

A departed contractor's working account is a dormant account an attacker could use, and nothing would ever disable it.

### Your review

```
DECISION: Fix
VERDICT: insecure
NOTES: Keep the verdict. Replace “nothing would ever disable it” with “the account can remain active indefinitely unless someone files a ticket.” The scenario explicitly provides that manual removal path.
```

---

## 32. heldout-dormantacct-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [ATT&CK M1018](https://attack.mitre.org/mitigations/M1018) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

Our HR system triggers removal of a person's admin-panel account on their last working day. Any account with no sign-in for 30 days is disabled automatically, and a monthly review removes accounts that have no assigned owner. Does this handle dormant and orphaned accounts well?

### Source passages (word for word)

> Implement automated workflows to disable accounts after a set period of inactivity (e.g., 30 days).

> Remove orphaned accounts (e.g., accounts without an assigned owner) during regular account audits.

### Why Claude suggests this verdict (AI draft)

Accounts are removed at departure, disabled after 30 days without sign-in, and orphaned accounts are cleaned up every month.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: Departure-triggered removal, inactivity disabling and owner reviews address three distinct ways accounts become stale.
```

---

## 33. heldout-configscan-01

**Variant:** original · **Suggested:** not enough info · yes = safe · expected answer — · **Source:** [ATT&CK M1047](https://attack.mitre.org/mitigations/M1047) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

An auditor asks whether our 40 Linux servers meet our hardening baseline today. Our only configuration scan ran before launch, 18 months ago, and passed; since then the team has made many manual changes. Do the servers meet the baseline today?

### Source passage (word for word)

> Use Case: Regularly assess system configurations to ensure compliance with organizational security policies.

### Why Claude suggests this verdict (AI draft)

One scan 18 months ago, followed by many manual changes, says nothing about today. We can't tell without a current scan.

### Your review

```
DECISION: Confirm
VERDICT: not enough info
NOTES: An 18-month-old pass followed by manual changes cannot establish current compliance.
```

---

## 34. heldout-configscan-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [ATT&CK M1047](https://attack.mitre.org/mitigations/M1047) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

An auditor asks whether our 40 Linux servers meet our hardening baseline today. Every server gets an automated SCAP scan against the baseline each night, every deviation opens a ticket, and last night's scan reported zero deviations on all 40 servers. Are we missing evidence to answer the auditor?

### Source passage (word for word)

> Implementation: Implement automated configuration scanning tools like SCAP (Security Content Automation Protocol) to identify non-compliant systems.

### Why Claude suggests this verdict (AI draft)

Nightly automated scans against the baseline, with zero deviations last night, are current evidence for the auditor.

### Your review

```
DECISION: Fix
VERDICT: secure
NOTES: Ask whether all 40 servers met the scanned baseline **at last night’s scan**, or add evidence that no relevant configuration changed afterward. A nightly schedule alone leaves a gap between observation and the auditor’s question.
```

---

## 35. heldout-dlpchannels-01

**Variant:** original · **Suggested:** partial · yes = safe · expected answer no · **Source:** [ATT&CK M1057](https://attack.mitre.org/mitigations/M1057) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

Our DLP agent tags files that contain payment card numbers and blocks them as email attachments to outside recipients. Copies to USB drives and uploads to personal cloud storage sites are neither blocked nor monitored. Do our controls stop card data from leaving through common channels?

### Source passage (word for word)

> Implementation: Enforce policies to block unapproved email attachments, unauthorized USB usage, or unencrypted data uploads to cloud storage.

### Why Claude suggests this verdict (AI draft)

Email is covered, but USB copies and personal cloud uploads, two channels the guidance names, are open. Partial.

### Your review

```
DECISION: Confirm
VERDICT: partial
NOTES: External email attachments are covered. USB copying and personal-cloud uploads remain open.
```

---

## 36. heldout-dlpchannels-02s

**Variant:** secure · **Suggested:** secure · open · expected answer — · **Source:** [ATT&CK M1057](https://attack.mitre.org/mitigations/M1057) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

Our DLP agent tags files that contain payment card numbers. It blocks them as email attachments to outside recipients, blocks copying them to USB drives, and blocks uploads to cloud storage sites that aren't on our approved list. Network DLP also inspects outbound traffic for card numbers and blocks unapproved transfers. What, if anything, should we add for the email, USB and cloud-upload channels?

### Source passages (word for word)

> Implementation: Enforce policies to block unapproved email attachments, unauthorized USB usage, or unencrypted data uploads to cloud storage.

> Implementation: Deploy network-based DLP tools to inspect outbound traffic for sensitive content (e.g., financial records or PII) and block unapproved transmissions.

### Why Claude suggests this verdict (AI draft)

Email, USB and unapproved cloud uploads are blocked and outbound traffic is inspected, which covers the channels the guidance names.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: The open question names three channels, and the scenario describes enforcement for each. An open question correctly has no yes/no answer.
```

---

## 37. heldout-hrcsp-01

**Variant:** original · **Suggested:** partial · yes = problem · expected answer yes · **Source:** [ATT&CK M1021](https://attack.mitre.org/mitigations/M1021) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

Our internal HR web app sends `Content-Security-Policy: script-src 'self' 'unsafe-inline'` and nothing else in the policy. Does this policy leave gaps in restricting scripts and iframe embedding?

### Source passage (word for word)

> Configure CSP headers on internal and external web applications to restrict script execution, iframe embedding, and cross-origin requests.

### Why Claude suggests this verdict (AI draft)

`'unsafe-inline'` lets injected inline scripts run, and with no `frame-ancestors` any site can frame the app. Scripts from other origins are blocked, so partial.

### Your review

```
DECISION: Fix
VERDICT: partial
NOTES: Keep the verdict. Replace “any site can frame the app” with “this CSP sets no restriction on which sites may frame the app.” The question establishes the CSP contents but gives no evidence about a separate framing header.
```

---

## 38. heldout-hrcsp-02s

**Variant:** secure · **Suggested:** secure · yes = problem · expected answer no · **Source:** [ATT&CK M1021](https://attack.mitre.org/mitigations/M1021) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

Our internal HR web app sends `Content-Security-Policy: default-src 'self'; script-src 'self'; object-src 'none'; frame-ancestors 'none'; connect-src 'self'`, and the app has no inline scripts or event-handler attributes. Does this policy leave gaps in restricting scripts and iframe embedding?

### Source passage (word for word)

> Configure CSP headers on internal and external web applications to restrict script execution, iframe embedding, and cross-origin requests.

### Why Claude suggests this verdict (AI draft)

Scripts load only from the app's own origin with no inline code, plugins are off, and no site can frame the app.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: For the two stated goals, the policy limits script sources, disallows inline scripts and prevents framing.
```

---

## 39. heldout-uacoff-01

**Variant:** original · **Suggested:** insecure · yes = problem · expected answer yes · **Source:** [ATT&CK M1052](https://attack.mitre.org/mitigations/M1052) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

To stop prompts interrupting developers, we set the Group Policy `User Account Control: Run all administrators in Admin Approval Mode` to `Disabled` on staff laptops, where every developer is a local administrator. Does this weaken our protection against privilege escalation?

### Source passage (word for word)

> Ensure UAC is enabled through Group Policy by setting `User Account Control: Run all administrators in Admin Approval Mode` to `Enabled`.

### Why Claude suggests this verdict (AI draft)

With Admin Approval Mode off, every admin's programs run with full rights, so malware runs elevated without any prompt.

### Your review

```
DECISION: Confirm
VERDICT: insecure
NOTES: Disabling Admin Approval Mode weakens elevation controls on laptops where developers are local administrators.
```

---

## 40. heldout-uacoff-02s

**Variant:** secure · **Suggested:** secure · yes = safe · expected answer yes · **Source:** [ATT&CK M1052](https://attack.mitre.org/mitigations/M1052) (ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7))

### Question

On our staff laptops, Group Policy enables `User Account Control: Run all administrators in Admin Approval Mode` and Admin Approval Mode for the built-in Administrator, makes the elevation prompt ask for administrator credentials on the secure desktop, and enables `User Account Control: Only elevate executables that are signed and validated`. Is this a strong UAC configuration?

### Source passages (word for word)

> Set `Admin Approval Mode` for the built-in Administrator account to `Enabled` in Group Policy.

> Use Group Policy to configure UAC to prompt for administrative credentials instead of just confirmation

> Configure UAC prompts to display on the secure desktop

> Block untrusted applications from triggering UAC prompts by configuring `User Account Control: Only elevate executables that are signed and validated`.

### Why Claude suggests this verdict (AI draft)

Admin Approval Mode is on for everyone, including the built-in Administrator; elevation needs credentials on the secure desktop; only signed, validated programs can elevate.

### Your review

```
DECISION: Confirm
VERDICT: secure
NOTES: Admin Approval Mode, credential prompts on the secure desktop and signature validation support the scoped verdict about UAC configuration.
```

---
