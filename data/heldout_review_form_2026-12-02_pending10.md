# Held-out questions: the 10 pending decisions (2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

This one form holds every held-out question that still needs your decision, each in its current version: 7 at revision 1 (rows 4, 5, 14, 18, 26, 31, 37) and 3 at revision 2 (rows 8, 28, 34). Your 30 confirmed questions are saved (`data/heldout_reviews.jsonl` entry 1) and are not repeated here.
For these 10 decisions, this form replaces `data/heldout_review_form_2026-12-02_r1.md`, which stays unchanged as a record. Please fill only this form.

Fill in each box (`confirm`, or `fix` with the right verdict and/or a note), then say in chat that the form is ready. Keep each answer on one line.

- **Revision 1 file:** `data/heldout_draft_2026-12-02_r1.jsonl` (sha256 `68b38fe4f599a5e76fdcc4e0fa2e88194fc54c0648432b6c9295377d3de79e4d`)
- **Revision 2 file:** `data/heldout_draft_2026-12-02_r2.jsonl` (sha256 `8158e04cf4a6fb3f867eebcc8491956e2e500f5c916b265e9efb7c09ef85ba51`); evidence in `data/heldout_draft_evidence_2026-12-02_r2.jsonl`; your editing request copied word for word in `data/heldout_edit_request_2026-12-02.md`.
- Every new wording and "why" note below is an AI draft by Claude. Verdicts and expected answers are the ones you gave; none changed.
- **Checks run on the current 40 (2026-12-02):** 40 unique IDs and 20 complete pairs; each row matches its evidence on verdict, question type and expected answer; 70 of 70 passages from the pinned OWASP and ATT&CK sources found literally; the 2 added RFC 9068 passages (row 28) found only after formatting normalization (the RFC text wraps lines); no source document, and not RFC 9068, appears in training or the existing held-out files; highest similarity to the 411 existing questions 0.40 (flag level 0.60); balance unchanged.

## Summary

| Row | ID | Version | Verdict | Question type | Expected answer |
|---|---|---|---|---|---|
| 4 | heldout-authzbatch-02s | revision 1 | secure | yes = safe | yes |
| 5 | heldout-lambdarole-01 | revision 1 | insecure | yes = safe | no |
| 8 | heldout-iacdecom-02s | revision 2 | secure | yes = safe | yes |
| 14 | heldout-sbomsig-02s | revision 1 | secure | yes = problem | no |
| 18 | heldout-clientprice-02s | revision 1 | secure | yes = safe | yes |
| 26 | heldout-loginbuckets-02s | revision 1 | secure | yes = safe | yes |
| 28 | heldout-jwtclaims-02s | revision 2 | secure | yes = problem | no |
| 31 | heldout-dormantacct-01 | revision 1 | insecure | yes = problem | yes |
| 34 | heldout-configscan-02s | revision 2 | secure | yes = problem | no |
| 37 | heldout-hrcsp-01 | revision 1 | partial | yes = problem | yes |

---

## 4. heldout-authzbatch-02s (revision 1)

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini (review entry 1). Revision 1 applies it. Pending your decision.

**Your fix request (review entry 1, word for word):** Add: “The server filters the batch before sending any document data to the browser.” Hiding an item in the page could leave its contents in the response.

**What changed:** Added your sentence after the matching rule. **Claude's choice:** Claude also changed "hides the document" to "excludes the document", so the sentence before yours no longer suggests hiding in the page.

### Before (original draft)

Our document list page sends one batch request to our policy service, asking whether the signed-in user may view each of the 50 documents on the page. We match each result to its document by ID and show a document only when its own result is an explicit permit; a missing result, an error or a timeout hides the document. Opening, editing or deleting a document runs its own server-side check. Is our enforcement of these batch results sound?

### After (revision 1)

Our document list page sends one batch request to our policy service, asking whether the signed-in user may view each of the 50 documents on the page. We match each result to its document by ID and show a document only when its own result is an explicit permit; a missing result, an error or a timeout excludes the document. The server filters the batch before sending any document data to the browser. Opening, editing or deleting a document runs its own server-side check. Is our enforcement of these batch results sound?

### Source passages (word for word, pinned source)

> Match each response to its corresponding request using the ordering or identifiers defined by the API, and deny an item whose result is missing, invalid, or an error.

> Keep candidate data inside the trusted service until checks complete; exclude denied and unresolved items.

> An authorized list does not authorize a later update or delete.

### Why Claude suggests this verdict (AI draft, revision 1)

Each result is matched to its own document, anything other than an explicit permit excludes it, the server filters before any document data reaches the browser, and later actions get their own checks.

### Your review

```
DECISION: confirm
VERDICT: secure
NOTES: The server filters each document before sending data to the browser. Later actions have their own authorization checks.
```

---

## 5. heldout-lambdarole-01 (revision 1)

**Variant:** original · **Verdict:** insecure · yes = safe · expected answer no

**Status:** Fix requested by Yassin Lahssini (review entry 1). Revision 1 applies it. Pending your decision.

**Your fix request (review entry 1, word for word):** Keep the question and verdict. Replace “can reach everything in the account” with “the role grants far more permissions than resizing requires; effective access also depends on other AWS policies and explicit denies.”

**What changed:** Question and verdict unchanged; only Claude's "why" note changed. **Claude's choice:** Your replacement phrase did not fit the old sentence grammatically, so Claude rebuilt the sentence around it; your words are kept exactly after the colon.

### Question (unchanged)

Our image-resize function on AWS Lambda runs when a photo lands in the `uploads` bucket and writes a thumbnail to the `thumbs` bucket. All twelve of our functions share one execution role whose policy allows `"Action": "*"` on `"Resource": "*"`, so deployments never fail on permissions. Is this permission setup acceptable for the resize function?

### "Why" note, before

One shared role allowing every action on every resource means a bug or bad input in the resize function can reach everything in the account.

### Source passages (word for word, pinned source)

> Use role-per-function (avoid shared high-privilege roles).

> Assign minimal IAM permissions to each function.

### References you gave

- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html: reference given by the reviewer; Claude did not check its text word for word

### Why Claude suggests this verdict (AI draft, revision 1)

One shared role allows every action on every resource: the role grants far more permissions than resizing requires; effective access also depends on other AWS policies and explicit denies.

### Your review

```
DECISION: confirm
VERDICT: insecure
NOTES: The shared wildcard role exceeds the function’s needs. The explanation accounts for other AWS policies when describing effective access.
```

---

## 8. heldout-iacdecom-02s (revision 2)

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini (review entry 1); revision 1 drafted; your editing request in chat (2026-12-02) asked for more changes. Revision 2 applies them. Pending your decision.

**Your fix request (review entry 1, word for word):** Add that the team reconciles actual cloud resources against the trial inventory and verifies deletion of its retained data before closing the trial. Searching by trial tag can miss resources with a missing or incorrect trial tag, even when they carry `owner` and `env` tags.

**Your editing request (chat, 2026-12-02, word for word):**

> **Row 8 · `heldout-iacdecom-02s` · secure · expected answer yes**
>
> Keep the reconciliation between actual cloud resources and the trial inventory. Add this sentence to the question: “Before closing the trial, the team also checks backup inventories and recovery bins and verifies that no recoverable copy of the trial’s data remains under its retention policy.” Update the explanation to cover both resource removal and verification of retained data. AWS documents that deleted snapshots can remain recoverable, so a successful deletion alone cannot support the word “fully.” [OWASP Infrastructure as Code](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html) · [AWS snapshot recovery](https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin.html)

**What changed:** Kept the reconciliation of actual resources against the trial inventory and added your sentence about backup inventories and recovery bins right after it. The "why" note now covers both the removal of resources and the check that no recoverable copy of the data remains. Your sentence is copied word for word, except that its curly apostrophe (’) is written as a straight one (') like the rest of the file.

### Before (revision 1)

When a customer's trial ends, `terraform destroy` removes the trial's virtual machines, database, database snapshots and storage volume, all created by the trial's Terraform module. Before closing the trial, the team reconciles the cloud resources that actually exist against the trial's inventory and verifies that the trial's database, snapshots and storage volume, which held its data, have been deleted. A nightly job also lists any cloud resource missing our `owner` and `env` tags and opens a ticket for it. Does this process fully decommission a finished trial?

### After (revision 2)

When a customer's trial ends, `terraform destroy` removes the trial's virtual machines, database, database snapshots and storage volume, all created by the trial's Terraform module. Before closing the trial, the team reconciles the cloud resources that actually exist against the trial's inventory and verifies that the trial's database, snapshots and storage volume, which held its data, have been deleted. Before closing the trial, the team also checks backup inventories and recovery bins and verifies that no recoverable copy of the trial's data remains under its retention policy. A nightly job also lists any cloud resource missing our `owner` and `env` tags and opens a ticket for it. Does this process fully decommission a finished trial?

### Source passages (word for word, pinned source)

> Decommissioning - whenever a resource deletion is initiated, ensure the underlying configurations are erased, data is securely deleted and the resource is completely removed from the runtime as well as from the inventory management.

> Commissioning - whenever a resource is deployed, ensure the resource is labeled, tracked and logged as part of the inventory management.

> The only solution to this is careful tagging and monitoring for untagged resources.

### References you gave

- https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html: reference given by the reviewer; the same OWASP cheat sheet this question is pinned to (commit 7af0ef1b); its passages are checked below
- https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin.html: reference given by the reviewer; Claude retrieved the page on 2026-12-02 (sha256 d4fc753f8cc8275aa0e3f64325bdc1be6bfd6fdf0bce43df423d890edbdcc1a2) and found this passage after converting the HTML to plain text (after formatting normalization). It supports the "why" note; it is not a pinned source of this question.
  > When using Recycle Bin, if your resources are deleted, they are retained in the Recycle Bin for a time period that you specify before being permanently deleted.
- https://developer.hashicorp.com/terraform/cli/commands/destroy: reference given by the reviewer; Claude did not check its text word for word (carried over from revision 1)

### Why Claude suggests this verdict (AI draft, revision 2)

The trial's own Terraform module destroys everything it created. Before the trial is closed, the team compares what actually exists with the trial's inventory, verifies that the database, snapshots and volume that held data are deleted, and checks backup inventories and recovery bins so that no recoverable copy remains under a retention policy. That last check matters because a deleted snapshot can stay recoverable (for example in a recycle bin) for a set time, so a successful delete alone would not show the data is gone. Untagged resources are caught nightly. Resources, inventory and data are all covered, so "fully" holds.

### Your review

```
DECISION: confirm
VERDICT: secure
NOTES: The team checks live inventory, backups and recovery bins before closing the trial and verifies that no recoverable copy remains under its retention policy.
```

---

## 14. heldout-sbomsig-02s (revision 1)

**Variant:** secure · **Verdict:** secure · yes = problem · expected answer no

**Status:** Fix requested by Yassin Lahssini (review entry 1). Revision 1 applies it. Pending your decision.

**Your fix request (review entry 1, word for word):** Add: “We map each deployed image digest to its environment, and advisory tickets identify the affected deployments.” The cited passage explicitly calls for that mapping. The draft currently describes only release storage and advisory matching.

**What changed:** Added your sentence after the advisory matching.

### Before (original draft)

For each release, our build creates a CycloneDX SBOM of the exact build output and a signed attestation that binds the SBOM to the image's digest. Before deploying, our pipeline checks the signature, the allowed signer identity, the image digest and the attestation type, and rejects the release if any check fails. The SBOMs are kept with each release, and only the release pipeline can write to that store. Every night they are matched against new vulnerability advisories, and each match opens a ticket. Is our process missing a step needed to trust and use these SBOMs?

### After (revision 1)

For each release, our build creates a CycloneDX SBOM of the exact build output and a signed attestation that binds the SBOM to the image's digest. Before deploying, our pipeline checks the signature, the allowed signer identity, the image digest and the attestation type, and rejects the release if any check fails. The SBOMs are kept with each release, and only the release pipeline can write to that store. Every night they are matched against new vulnerability advisories, and each match opens a ticket. We map each deployed image digest to its environment, and advisory tickets identify the affected deployments. Is our process missing a step needed to trust and use these SBOMs?

### Source passages (word for word, pinned source)

> Bind the SBOM to the final artifact's cryptographic digest through a signed attestation

> validate signatures, allowed signer identities, the artifact digest, and the expected attestation type

> Map release SBOMs to deployed systems and reassess components when new advisories arrive.

### Why Claude suggests this verdict (AI draft, revision 1)

The SBOM is bound to the image digest by a signed attestation, verified before deployment, kept with restricted write access, rechecked against new advisories, and mapped to the deployments it affects.

### Your review

```
DECISION: confirm
VERDICT: secure
NOTES: The deployed image digest maps to its environment, so advisory tickets identify the affected deployments.
```

---

## 18. heldout-clientprice-02s (revision 1)

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini (review entry 1). Revision 1 applies it. Pending your decision.

**Your fix request (review entry 1, word for word):** Add: “The server accepts only whole-number quantities within the permitted range for that product.” Rejecting values below one still leaves fractional and excessive quantities unspecified in a question about the final charge.

**What changed:** Replaced "rejects quantities below 1" with your sentence.

### Before (original draft)

Our checkout page posts only `{"product_id": 812, "quantity": 2, "coupon": "SPRING10"}`. The server looks up the price in our database, rejects quantities below 1, validates the coupon and computes the discount itself, and redeems a single-use coupon with an update that succeeds only if the coupon is still unused. Is the amount charged protected from tampering by the customer?

### After (revision 1)

Our checkout page posts only `{"product_id": 812, "quantity": 2, "coupon": "SPRING10"}`. The server looks up the price in our database, validates the coupon and computes the discount itself, and redeems a single-use coupon with an update that succeeds only if the coupon is still unused. The server accepts only whole-number quantities within the permitted range for that product. Is the amount charged protected from tampering by the customer?

### Source passages (word for word, pinned source)

> Accept product identifiers and quantities only, and compute the rest on the server from your own database.

> accept a coupon code, validate the code server-side, and apply the discount server-side

> mark each such operation complete in persistent storage and treat attempts to re-run it as errors

### Why Claude suggests this verdict (AI draft, revision 1)

The browser sends only IDs, a quantity and a coupon code; the server computes the price and discount, accepts only whole-number quantities within the product's range, and redeems the coupon once.

### Your review

```
DECISION: confirm
VERDICT: secure
NOTES: The server calculates the charge, enforces product-specific quantity limits and validates single-use coupons.
```

---

## 26. heldout-loginbuckets-02s (revision 1)

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini (review entry 1). Revision 1 applies it. Pending your decision.

**Your fix request (review entry 1, word for word):** Ask: “Does this limit repeated failures against one username across IPs and failures from one IP across usernames?” Those are the two properties the design demonstrates. The broader credential-stuffing question also includes activity spread across both dimensions.

**What changed:** Replaced the closing question with yours. The original question of this pair (row 25) keeps the broader question.

### Before (original draft)

Our login endpoint checks two separate sliding-window buckets, and a request must be under both: one keyed on the username (five failed attempts per 15 minutes from any source) and one keyed on the client IP (30 failed attempts per 15 minutes across all usernames). When either limit is hit, it returns a plain `429 Too Many Requests`. Does this protect us against both credential stuffing across many accounts and password guessing against one account?

### After (revision 1)

Our login endpoint checks two separate sliding-window buckets, and a request must be under both: one keyed on the username (five failed attempts per 15 minutes from any source) and one keyed on the client IP (30 failed attempts per 15 minutes across all usernames). When either limit is hit, it returns a plain `429 Too Many Requests`. Does this limit repeated failures against one username across IPs and failures from one IP across usernames?

### Source passages (word for word, pinned source)

> limits attempts against any single account regardless of source IP

> limits the volume of attempts originating from one source against any account

### Why Claude suggests this verdict (AI draft, revision 1)

The username bucket limits repeated failures against one username from any IP, and the separate IP bucket limits failures from one IP across all usernames: the two properties the question asks about.

### Your review

```
DECISION: confirm
VERDICT: secure
NOTES: The two independent limits cover repeated failures against one username across IPs and failures from one IP across usernames.
```

---

## 28. heldout-jwtclaims-02s (revision 2)

**Variant:** secure · **Verdict:** secure · yes = problem · expected answer no

**Status:** Fix requested by Yassin Lahssini (review entry 1); revision 1 drafted; your editing request in chat (2026-12-02) asked for more changes. Revision 2 applies them. Pending your decision.

**Your fix request (review entry 1, word for word):** Name the access-token profile the API accepts and state how it distinguishes those tokens from other token types the issuer produces. Alternatively, narrow the question to whether it validates the listed signature, claims and scopes.

**Your editing request (chat, 2026-12-02, word for word):**

> **Row 28 · `heldout-jwtclaims-02s` · secure · expected answer no**
>
> Check RFC 9068 §4 directly. State that the API accepts `at+jwt` and `application/at+jwt` as access-token types and rejects a missing or different `typ`. Keep the existing signature, issuer, audience, time and scope checks. Replace the final question with: “Could an ID token with a missing or different `typ` pass these checks merely because the same provider signed it?” Explain why the answer is no. Add the exact supporting passage from §4 to the evidence sheet. [RFC 9068 §4](https://www.rfc-editor.org/rfc/rfc9068.html#section-4) · [RFC 8725 §3.12](https://www.rfc-editor.org/rfc/rfc8725.html#section-3.12)

**What changed:** The accepted types are now `at+jwt` and `application/at+jwt`, and a missing or different `typ` is rejected. Signature, issuer, audience, time and scope checks are kept. The closing question is replaced with yours, word for word. The exact RFC 9068 section 4 passage is added to the evidence. **Claude's choice:** Claude removed the revision 1 phrase "so ID tokens and other token types that our identity provider also issues are rejected", because with your new closing question it would state the answer; the scenario now says only that the same provider also issues ID tokens. Claude also added `document:rfc9068` to this row's leakage keys, because the row now relies on RFC 9068; this keeps RFC 9068 out of future training data.

### Before (revision 1)

Our REST API accepts only access tokens in the JWT access-token profile: the token header's `typ` must be `at+jwt`, so ID tokens and other token types that our identity provider also issues are rejected. It accepts such a token only when its signature verifies with an allow-listed algorithm against the provider's key, `exp` and `nbf` are valid, `iss` equals our provider and `aud` equals our API's identifier. Malformed tokens get a 401, and each operation also checks that the token's scope grants it. Is a check missing from this token validation?

### After (revision 2)

Our REST API accepts only access tokens in the JWT access-token profile: the token header's `typ` must be `at+jwt` or `application/at+jwt`, and any token whose `typ` is missing or has a different value is rejected. The same identity provider also issues ID tokens. The API accepts a token only when its signature verifies with an allow-listed algorithm against the provider's key, `exp` and `nbf` are valid, `iss` equals our provider and `aud` equals our API's identifier. Malformed tokens get a 401, and each operation also checks that the token's scope grants it. Could an ID token with a missing or different `typ` pass these checks merely because the same provider signed it?

### Source passages (word for word, pinned source)

> must be checked against the configuration of the API rather than trusted as presented.

> Check scope and role enforcement

### RFC 9068 section 4 (Validating JWT Access Tokens) (found after formatting normalization; RFC text retrieved 2026-12-02, sha256 `68d3ff3910c0…`)

> The resource server MUST verify that the "typ" header value is "at+jwt" or "application/at+jwt" and reject tokens carrying any other value.

### RFC 9068 section 5 (Security Considerations) (found after formatting normalization; RFC text retrieved 2026-12-02, sha256 `68d3ff3910c0…`)

> The explicit typing required in this profile, in line with the recommendations in [RFC8725], helps the resource server to distinguish between JWT access tokens and OpenID Connect ID Tokens.

_Added by Claude: it names ID tokens directly. Not requested; remove it if you prefer only the section 4 passage._

### References you gave

- https://www.rfc-editor.org/rfc/rfc8725.html#section-3.12: reference given by the reviewer; Claude checked this passage inside section 3.12 of the RFC 8725 text retrieved 2026-12-02 (after formatting normalization; the RFC text wraps lines and indents them)
  > If more than one kind of JWT can be issued by the same issuer, the validation rules for those JWTs MUST be written such that they are mutually exclusive, rejecting JWTs of the wrong kind.

### Why Claude suggests this verdict (AI draft, revision 2)

The API checks `typ` and accepts only `at+jwt` or `application/at+jwt`, which is the check RFC 9068 section 4 requires; any other value is rejected, and the scenario states that a missing `typ` is rejected too. An ID token with a missing or different `typ` therefore fails before its signature can help it: a valid signature from the same provider is not enough. Issuer, audience, time and scope checks still apply on top. So the answer is no.

### Your review

```
DECISION: confirm
VERDICT: secure
NOTES: The API accepts both RFC 9068 access-token types. A token with a missing or different `typ` fails even if the same provider signed it.
```

---

## 31. heldout-dormantacct-01 (revision 1)

**Variant:** original · **Verdict:** insecure · yes = problem · expected answer yes

**Status:** Fix requested by Yassin Lahssini (review entry 1). Revision 1 applies it. Pending your decision.

**Your fix request (review entry 1, word for word):** Keep the verdict. Replace “nothing would ever disable it” with “the account can remain active indefinitely unless someone files a ticket.” The scenario explicitly provides that manual removal path.

**What changed:** Question and verdict unchanged; only Claude's "why" note changed, using your replacement words.

### Question (unchanged)

A contractor left four months ago, but their account on our admin panel still works, because we only remove accounts when someone files a ticket. We have no rule for inactive accounts. Is this a security risk?

### "Why" note, before

A departed contractor's working account is a dormant account an attacker could use, and nothing would ever disable it.

### Source passage (word for word, pinned source)

> Use Case: Eliminates dormant accounts that could be exploited by attackers.

### Why Claude suggests this verdict (AI draft, revision 1)

A departed contractor's working account is a dormant account an attacker could use, and the account can remain active indefinitely unless someone files a ticket.

### Your review

```
DECISION: confirm
VERDICT: insecure
NOTES: The departed contractor’s account can remain active indefinitely unless someone files a removal ticket.
```

---

## 34. heldout-configscan-02s (revision 2)

**Variant:** secure · **Verdict:** secure · yes = problem · expected answer no

**Status:** Fix requested by Yassin Lahssini (review entry 1); revision 1 drafted; your editing request in chat (2026-12-02) asked for more changes. Revision 2 applies them. Pending your decision.

**Your fix request (review entry 1, word for word):** Ask whether all 40 servers met the scanned baseline **at last night’s scan**, or add evidence that no relevant configuration changed afterward. A nightly schedule alone leaves a gap between observation and the auditor’s question.

**Your editing request (chat, 2026-12-02, word for word):**

> **Row 34 · `heldout-configscan-02s` · secure · expected answer no**
>
> Keep the auditor’s question about compliance **today**. Replace the sentence about administrator changes with: “Every change to a baseline-controlled setting on these 40 servers, including automated changes, is recorded by the configuration-management pipeline. Its log shows no such changes since last night’s scan.” Update the explanation to connect the clean scan on all 40 servers with the complete change record since then. Identify that logging coverage as a fact supplied by the scenario. [MITRE M1047 · Audit](https://attack.mitre.org/mitigations/M1047/)

**What changed:** Replaced the sentence about administrator changes with your two sentences. The auditor's question about today and the closing question are unchanged. Your sentence is copied word for word, except that its curly apostrophe (’) is written as a straight one (') like the rest of the file.

### Before (revision 1)

An auditor asks whether our 40 Linux servers meet our hardening baseline today. Every server gets an automated SCAP scan against the baseline each night, every deviation opens a ticket, and last night's scan reported zero deviations on all 40 servers. Administrators can change these servers only through our configuration-management pipeline, and its log shows no changes since last night's scan. Are we missing evidence to answer the auditor?

### After (revision 2)

An auditor asks whether our 40 Linux servers meet our hardening baseline today. Every server gets an automated SCAP scan against the baseline each night, every deviation opens a ticket, and last night's scan reported zero deviations on all 40 servers. Every change to a baseline-controlled setting on these 40 servers, including automated changes, is recorded by the configuration-management pipeline. Its log shows no such changes since last night's scan. Are we missing evidence to answer the auditor?

### Source passages (word for word, pinned source)

> Use Case: Regularly assess system configurations to ensure compliance with organizational security policies.

> Implementation: Implement automated configuration scanning tools like SCAP (Security Content Automation Protocol) to identify non-compliant systems.

### Why Claude suggests this verdict (AI draft, revision 2)

Last night's automated scan found zero deviations on all 40 servers. The scenario also states, as a given fact, that every change to a baseline-controlled setting on these servers, including automated changes, is recorded by the configuration-management pipeline, and that log shows no such change since the scan. A clean scan plus a complete change record since then covers the time up to today, so no evidence is missing and the answer is no. The completeness of that logging is supplied by the scenario; the question does not ask us to prove it.

### Your review

```
DECISION: confirm
VERDICT: secure
NOTES: All 40 servers passed the scan. The log covers every subsequent baseline change, including automated changes, and shows none.
```

---

## 37. heldout-hrcsp-01 (revision 1)

**Variant:** original · **Verdict:** partial · yes = problem · expected answer yes

**Status:** Fix requested by Yassin Lahssini (review entry 1). Revision 1 applies it. Pending your decision.

**Your fix request (review entry 1, word for word):** Keep the verdict. Replace “any site can frame the app” with “this CSP sets no restriction on which sites may frame the app.” The question establishes the CSP contents but gives no evidence about a separate framing header.

**What changed:** Question and verdict unchanged; only Claude's "why" note changed, using your replacement words.

### Question (unchanged)

Our internal HR web app sends `Content-Security-Policy: script-src 'self' 'unsafe-inline'` and nothing else in the policy. Does this policy leave gaps in restricting scripts and iframe embedding?

### "Why" note, before

`'unsafe-inline'` lets injected inline scripts run, and with no `frame-ancestors` any site can frame the app. Scripts from other origins are blocked, so partial.

### Source passage (word for word, pinned source)

> Configure CSP headers on internal and external web applications to restrict script execution, iframe embedding, and cross-origin requests.

### References you gave

- https://www.w3.org/TR/CSP3/: reference given by the reviewer; Claude did not check its text word for word

### Why Claude suggests this verdict (AI draft, revision 1)

`'unsafe-inline'` lets injected inline scripts run, and with no `frame-ancestors` this CSP sets no restriction on which sites may frame the app. Scripts from other origins are blocked, so partial.

### Your review

```
DECISION: confirm
VERDICT: partial
NOTES: The CSP restricts external script sources, permits inline scripts and sets no framing restriction.
```

---
