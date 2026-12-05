# Held-out questions, revision 1 review form (10 rows, 2026-12-02)

**Reviewer: Yassin Lahssini** · Draft author: Claude

These are the 10 questions where you asked for a fix (entry 1 in `data/heldout_reviews.jsonl`). Your 30 confirmed questions are saved and are not repeated here.
Fill in each box the same way as before (`confirm`, or `fix` with the right verdict and/or a note), then say in chat that the form is ready. Keep each answer on one line.

- **File:** `data/heldout_draft_2026-12-02_r1.jsonl` (sha256 `68b38fe4f599a5e76fdcc4e0fa2e88194fc54c0648432b6c9295377d3de79e4d`); passages and change notes in `data/heldout_draft_evidence_2026-12-02_r1.jsonl`.
- Every new wording and "why" note below is an AI draft by Claude. Verdicts are the ones you gave; none changed.

---

## 4. heldout-authzbatch-02s

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Add: “The server filters the batch before sending any document data to the browser.” Hiding an item in the page could leave its contents in the response.

**What changed:** Added your sentence after the matching rule. **Claude's choice:** Claude also changed "hides the document" to "excludes the document", so the sentence before yours no longer suggests hiding in the page.

### Before

Our document list page sends one batch request to our policy service, asking whether the signed-in user may view each of the 50 documents on the page. We match each result to its document by ID and show a document only when its own result is an explicit permit; a missing result, an error or a timeout hides the document. Opening, editing or deleting a document runs its own server-side check. Is our enforcement of these batch results sound?

### After (revision 1)

Our document list page sends one batch request to our policy service, asking whether the signed-in user may view each of the 50 documents on the page. We match each result to its document by ID and show a document only when its own result is an explicit permit; a missing result, an error or a timeout excludes the document. The server filters the batch before sending any document data to the browser. Opening, editing or deleting a document runs its own server-side check. Is our enforcement of these batch results sound?

### Source passages (word for word)

> Match each response to its corresponding request using the ordering or identifiers defined by the API, and deny an item whose result is missing, invalid, or an error.

> Keep candidate data inside the trusted service until checks complete; exclude denied and unresolved items.

> An authorized list does not authorize a later update or delete.

### Why Claude suggests this verdict (AI draft, revision 1)

Each result is matched to its own document, anything other than an explicit permit excludes it, the server filters before any document data reaches the browser, and later actions get their own checks.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 5. heldout-lambdarole-01

**Variant:** original · **Verdict:** insecure · yes = safe · expected answer no

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Keep the question and verdict. Replace “can reach everything in the account” with “the role grants far more permissions than resizing requires; effective access also depends on other AWS policies and explicit denies.”

**What changed:** Question and verdict unchanged; only Claude's "why" note changed. **Claude's choice:** Your replacement phrase did not fit the old sentence grammatically, so Claude rebuilt the sentence around it; your words are kept exactly after the colon.

### Question (unchanged)

Our image-resize function on AWS Lambda runs when a photo lands in the `uploads` bucket and writes a thumbnail to the `thumbs` bucket. All twelve of our functions share one execution role whose policy allows `"Action": "*"` on `"Resource": "*"`, so deployments never fail on permissions. Is this permission setup acceptable for the resize function?

### "Why" note, before

One shared role allowing every action on every resource means a bug or bad input in the resize function can reach everything in the account.

### Source passages (word for word)

> Use role-per-function (avoid shared high-privilege roles).

> Assign minimal IAM permissions to each function.

Reference you gave: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html (not checked word for word).

### Why Claude suggests this verdict (AI draft, revision 1)

One shared role allows every action on every resource: the role grants far more permissions than resizing requires; effective access also depends on other AWS policies and explicit denies.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 8. heldout-iacdecom-02s

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Add that the team reconciles actual cloud resources against the trial inventory and verifies deletion of its retained data before closing the trial. Searching by trial tag can miss resources with a missing or incorrect trial tag, even when they carry `owner` and `env` tags.

**What changed:** Replaced the tag-based check with a reconciliation of actual resources against the trial inventory and a verified deletion of the retained data, before closing.

### Before

When a customer's trial ends, `terraform destroy` removes the trial's virtual machines, database, database snapshots and storage volume, all created by the trial's Terraform module. A check after the destroy confirms that no resource tagged with the trial's ID remains, and only then is the trial's inventory entry closed. A nightly job also lists any cloud resource missing our `owner` and `env` tags and opens a ticket for it. Does this process fully decommission a finished trial?

### After (revision 1)

When a customer's trial ends, `terraform destroy` removes the trial's virtual machines, database, database snapshots and storage volume, all created by the trial's Terraform module. Before closing the trial, the team reconciles the cloud resources that actually exist against the trial's inventory and verifies that the trial's database, snapshots and storage volume, which held its data, have been deleted. A nightly job also lists any cloud resource missing our `owner` and `env` tags and opens a ticket for it. Does this process fully decommission a finished trial?

### Source passages (word for word)

> Decommissioning - whenever a resource deletion is initiated, ensure the underlying configurations are erased, data is securely deleted and the resource is completely removed from the runtime as well as from the inventory management.

> Commissioning - whenever a resource is deployed, ensure the resource is labeled, tracked and logged as part of the inventory management.

> The only solution to this is careful tagging and monitoring for untagged resources.

Reference you gave: https://developer.hashicorp.com/terraform/cli/commands/destroy (not checked word for word).

### Why Claude suggests this verdict (AI draft, revision 1)

Everything the trial created is destroyed by the same module; before closing, the team reconciles what actually exists against the trial's inventory and verifies the data stores are gone; untagged resources are caught nightly.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 14. heldout-sbomsig-02s

**Variant:** secure · **Verdict:** secure · yes = problem · expected answer no

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Add: “We map each deployed image digest to its environment, and advisory tickets identify the affected deployments.” The cited passage explicitly calls for that mapping. The draft currently describes only release storage and advisory matching.

**What changed:** Added your sentence after the advisory matching.

### Before

For each release, our build creates a CycloneDX SBOM of the exact build output and a signed attestation that binds the SBOM to the image's digest. Before deploying, our pipeline checks the signature, the allowed signer identity, the image digest and the attestation type, and rejects the release if any check fails. The SBOMs are kept with each release, and only the release pipeline can write to that store. Every night they are matched against new vulnerability advisories, and each match opens a ticket. Is our process missing a step needed to trust and use these SBOMs?

### After (revision 1)

For each release, our build creates a CycloneDX SBOM of the exact build output and a signed attestation that binds the SBOM to the image's digest. Before deploying, our pipeline checks the signature, the allowed signer identity, the image digest and the attestation type, and rejects the release if any check fails. The SBOMs are kept with each release, and only the release pipeline can write to that store. Every night they are matched against new vulnerability advisories, and each match opens a ticket. We map each deployed image digest to its environment, and advisory tickets identify the affected deployments. Is our process missing a step needed to trust and use these SBOMs?

### Source passages (word for word)

> Bind the SBOM to the final artifact's cryptographic digest through a signed attestation

> validate signatures, allowed signer identities, the artifact digest, and the expected attestation type

> Map release SBOMs to deployed systems and reassess components when new advisories arrive.

### Why Claude suggests this verdict (AI draft, revision 1)

The SBOM is bound to the image digest by a signed attestation, verified before deployment, kept with restricted write access, rechecked against new advisories, and mapped to the deployments it affects.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 18. heldout-clientprice-02s

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Add: “The server accepts only whole-number quantities within the permitted range for that product.” Rejecting values below one still leaves fractional and excessive quantities unspecified in a question about the final charge.

**What changed:** Replaced "rejects quantities below 1" with your sentence.

### Before

Our checkout page posts only `{"product_id": 812, "quantity": 2, "coupon": "SPRING10"}`. The server looks up the price in our database, rejects quantities below 1, validates the coupon and computes the discount itself, and redeems a single-use coupon with an update that succeeds only if the coupon is still unused. Is the amount charged protected from tampering by the customer?

### After (revision 1)

Our checkout page posts only `{"product_id": 812, "quantity": 2, "coupon": "SPRING10"}`. The server looks up the price in our database, validates the coupon and computes the discount itself, and redeems a single-use coupon with an update that succeeds only if the coupon is still unused. The server accepts only whole-number quantities within the permitted range for that product. Is the amount charged protected from tampering by the customer?

### Source passages (word for word)

> Accept product identifiers and quantities only, and compute the rest on the server from your own database.

> accept a coupon code, validate the code server-side, and apply the discount server-side

> mark each such operation complete in persistent storage and treat attempts to re-run it as errors

### Why Claude suggests this verdict (AI draft, revision 1)

The browser sends only IDs, a quantity and a coupon code; the server computes the price and discount, accepts only whole-number quantities within the product's range, and redeems the coupon once.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 26. heldout-loginbuckets-02s

**Variant:** secure · **Verdict:** secure · yes = safe · expected answer yes

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Ask: “Does this limit repeated failures against one username across IPs and failures from one IP across usernames?” Those are the two properties the design demonstrates. The broader credential-stuffing question also includes activity spread across both dimensions.

**What changed:** Replaced the closing question with yours. The original question of this pair (row 25) keeps the broader question.

### Before

Our login endpoint checks two separate sliding-window buckets, and a request must be under both: one keyed on the username (five failed attempts per 15 minutes from any source) and one keyed on the client IP (30 failed attempts per 15 minutes across all usernames). When either limit is hit, it returns a plain `429 Too Many Requests`. Does this protect us against both credential stuffing across many accounts and password guessing against one account?

### After (revision 1)

Our login endpoint checks two separate sliding-window buckets, and a request must be under both: one keyed on the username (five failed attempts per 15 minutes from any source) and one keyed on the client IP (30 failed attempts per 15 minutes across all usernames). When either limit is hit, it returns a plain `429 Too Many Requests`. Does this limit repeated failures against one username across IPs and failures from one IP across usernames?

### Source passages (word for word)

> limits attempts against any single account regardless of source IP

> limits the volume of attempts originating from one source against any account

### Why Claude suggests this verdict (AI draft, revision 1)

The username bucket limits repeated failures against one username from any IP, and the separate IP bucket limits failures from one IP across all usernames: the two properties the question asks about.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 28. heldout-jwtclaims-02s

**Variant:** secure · **Verdict:** secure · yes = problem · expected answer no

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Name the access-token profile the API accepts and state how it distinguishes those tokens from other token types the issuer produces. Alternatively, narrow the question to whether it validates the listed signature, claims and scopes.

**What changed:** Named the accepted token profile and how it is told apart from the provider's other token types (your first option). **Claude's choice:** You offered two options; Claude used the first because it keeps a real test (a missing check could still exist) instead of a question that repeats the scenario. The `at+jwt` type value comes from RFC 9068 (JWT Profile for OAuth 2.0 Access Tokens); Claude did not check that RFC's text in this session.

### Before

Our REST API accepts a bearer JWT only when its signature verifies with an allow-listed algorithm against our identity provider's key, `exp` and `nbf` are valid, `iss` equals our provider and `aud` equals our API's identifier. Malformed tokens get a 401, and each operation also checks that the token's scope grants it. Is a check missing from this token validation?

### After (revision 1)

Our REST API accepts only access tokens in the JWT access-token profile: the token header's `typ` must be `at+jwt`, so ID tokens and other token types that our identity provider also issues are rejected. It accepts such a token only when its signature verifies with an allow-listed algorithm against the provider's key, `exp` and `nbf` are valid, `iss` equals our provider and `aud` equals our API's identifier. Malformed tokens get a 401, and each operation also checks that the token's scope grants it. Is a check missing from this token validation?

### Source passages (word for word)

> must be checked against the configuration of the API rather than trusted as presented.

> Check scope and role enforcement

Reference you gave: https://www.rfc-editor.org/rfc/rfc8725.html#section-3.12 (not checked word for word).

### Why Claude suggests this verdict (AI draft, revision 1)

Explicit typing (`typ` = `at+jwt`) separates access tokens from ID tokens and other tokens from the same provider, and the signature, time claims, issuer, audience and scope are all checked.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 31. heldout-dormantacct-01

**Variant:** original · **Verdict:** insecure · yes = problem · expected answer yes

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Keep the verdict. Replace “nothing would ever disable it” with “the account can remain active indefinitely unless someone files a ticket.” The scenario explicitly provides that manual removal path.

**What changed:** Question and verdict unchanged; only Claude's "why" note changed, using your replacement words.

### Question (unchanged)

A contractor left four months ago, but their account on our admin panel still works, because we only remove accounts when someone files a ticket. We have no rule for inactive accounts. Is this a security risk?

### "Why" note, before

A departed contractor's working account is a dormant account an attacker could use, and nothing would ever disable it.

### Source passage (word for word)

> Use Case: Eliminates dormant accounts that could be exploited by attackers.

### Why Claude suggests this verdict (AI draft, revision 1)

A departed contractor's working account is a dormant account an attacker could use, and the account can remain active indefinitely unless someone files a ticket.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 34. heldout-configscan-02s

**Variant:** secure · **Verdict:** secure · yes = problem · expected answer no

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Ask whether all 40 servers met the scanned baseline **at last night’s scan**, or add evidence that no relevant configuration changed afterward. A nightly schedule alone leaves a gap between observation and the auditor’s question.

**What changed:** Added evidence that no configuration changed after last night's scan (your second option). **Claude's choice:** You offered two options; Claude used the second because asking only about last night's scan would repeat a fact the question already states, and it keeps the auditor's question about today.

### Before

An auditor asks whether our 40 Linux servers meet our hardening baseline today. Every server gets an automated SCAP scan against the baseline each night, every deviation opens a ticket, and last night's scan reported zero deviations on all 40 servers. Are we missing evidence to answer the auditor?

### After (revision 1)

An auditor asks whether our 40 Linux servers meet our hardening baseline today. Every server gets an automated SCAP scan against the baseline each night, every deviation opens a ticket, and last night's scan reported zero deviations on all 40 servers. Administrators can change these servers only through our configuration-management pipeline, and its log shows no changes since last night's scan. Are we missing evidence to answer the auditor?

### Source passages (word for word)

> Use Case: Regularly assess system configurations to ensure compliance with organizational security policies.

> Implementation: Implement automated configuration scanning tools like SCAP (Security Content Automation Protocol) to identify non-compliant systems.

### Why Claude suggests this verdict (AI draft, revision 1)

Last night's automated scan showed zero deviations on all 40 servers, and the only change path logged no changes since, so the evidence covers today.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---

## 37. heldout-hrcsp-01

**Variant:** original · **Verdict:** partial · yes = problem · expected answer yes

**Status:** Fix requested by Yassin Lahssini. Revision 1 applies the requested change.

**Your request (word for word):** Keep the verdict. Replace “any site can frame the app” with “this CSP sets no restriction on which sites may frame the app.” The question establishes the CSP contents but gives no evidence about a separate framing header.

**What changed:** Question and verdict unchanged; only Claude's "why" note changed, using your replacement words.

### Question (unchanged)

Our internal HR web app sends `Content-Security-Policy: script-src 'self' 'unsafe-inline'` and nothing else in the policy. Does this policy leave gaps in restricting scripts and iframe embedding?

### "Why" note, before

`'unsafe-inline'` lets injected inline scripts run, and with no `frame-ancestors` any site can frame the app. Scripts from other origins are blocked, so partial.

### Source passage (word for word)

> Configure CSP headers on internal and external web applications to restrict script execution, iframe embedding, and cross-origin requests.

Reference you gave: https://www.w3.org/TR/CSP3/ (not checked word for word).

### Why Claude suggests this verdict (AI draft, revision 1)

`'unsafe-inline'` lets injected inline scripts run, and with no `frame-ancestors` this CSP sets no restriction on which sites may frame the app. Scripts from other origins are blocked, so partial.

### Your review

```
DECISION: 
VERDICT: 
NOTES: 
```

---
