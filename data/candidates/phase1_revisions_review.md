# Review sheet: phase1_revisions.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-cors-001-r2

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [CORS Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/CORS_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-cors-001: compare with the approved version shown below

- Revision of: cyber-cors-001. What changed: Question reworded so that "yes" means there is a problem (data rule 2: balance yes/no polarity). Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

Our Node.js API serves `/api/account` to a single-page app at `https://app.example.com`. Users log in with a session cookie. To make CORS work, a developer added this middleware:

```javascript
app.use((req, res, next) => {
  res.setHeader('Access-Control-Allow-Origin', req.headers.origin);
  res.setHeader('Access-Control-Allow-Credentials', 'true');
  next();
});
```

Does this middleware create a security problem? If so, what should change?

### Answer

Yes, it creates a serious problem: the middleware reflects whatever `Origin` the request carries and also sends `Access-Control-Allow-Credentials: true`. That combination lets any website read authenticated responses: if the user's session cookie is sent with the cross-site request (which depends on the request's credentials mode and the cookie's `SameSite` attribute), another site can read `/api/account`.

Fix:
- Compare `Origin` against a fixed allowlist of full origins (scheme, host and port) and echo it back only on an exact match, for example a set containing `https://app.example.com`.
- Don't use prefix, suffix or loose regex matching: a suffix check for `example.com` also allows `attackerexample.com`.
- Don't allow `null`, and only allow HTTPS origins.
- Send `Vary: Origin`, because the header now depends on the request; without it a cache can serve one origin's CORS headers to another.

Remember that CORS is not access control and does not prevent CSRF: authenticate and authorize every request on the server as if CORS didn't exist.

Test: send `Origin: https://attacker.example.net` and `Origin: null` and confirm no `Access-Control-Allow-Origin` comes back; send `Origin: https://app.example.com` and confirm it is echoed with `Vary: Origin`.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** Our Node.js API serves `/api/account` to a single-page app at `https://app.example.com`. Users log in with a session cookie. To make CORS work, a developer added this middleware:

```javascript
app.use((req, res, next) => {
  res.setHeader('Access-Control-Allow-Origin', req.headers.origin);
  res.setHeader('Access-Control-Allow-Credentials', 'true');
  next();
});
```

Is this safe? If not, what should change?

**Answer:** No. The middleware reflects whatever `Origin` the request carries and also sends `Access-Control-Allow-Credentials: true`. That combination lets any website read authenticated responses: if the user's session cookie is sent with the cross-site request (which depends on the request's credentials mode and the cookie's `SameSite` attribute), another site can read `/api/account`.

Fix:
- Compare `Origin` against a fixed allowlist of full origins (scheme, host and port) and echo it back only on an exact match, for example a set containing `https://app.example.com`.
- Don't use prefix, suffix or loose regex matching: a suffix check for `example.com` also allows `attackerexample.com`.
- Don't allow `null`, and only allow HTTPS origins.
- Send `Vary: Origin`, because the header now depends on the request; without it a cache can serve one origin's CORS headers to another.

Remember that CORS is not access control and does not prevent CSRF: authenticate and authorize every request on the server as if CORS didn't exist.

Test: send `Origin: https://attacker.example.net` and `Origin: null` and confirm no `Access-Control-Allow-Origin` comes back; send `Origin: https://app.example.com` and confirm it is echoed with `Vary: Origin`.

### Claims to check against the source

1. **Claim:** Reflecting Origin together with Allow-Credentials lets any site read authenticated responses
   **Source says:** "Don't reflect the Origin header without checking it. Combined with Access-Control-Allow-Credentials: true, this lets any website read authenticated responses."

2. **Claim:** Whether cookies are sent depends on credentials mode and SameSite
   **Source says:** "It doesn't decide whether cookies are sent: that depends on the request's credentials mode and the cookie's SameSite attribute"

3. **Claim:** Use an exact-match allowlist of full origins
   **Source says:** "Compare the Origin request header against a fixed allowlist of full origins (scheme, host and port), and only echo it back in Access-Control-Allow-Origin if it matches exactly."

4. **Claim:** Suffix/prefix checks are unsafe
   **Source says:** "A suffix check for example.com also allows attackerexample.com, and a prefix check allows example.com.attacker.net."

5. **Claim:** Don't allow null; only HTTPS origins
   **Source says:** "Don't allow null."

6. **Claim:** Only HTTPS origins
   **Source says:** "Only allow HTTPS origins."

7. **Claim:** Vary: Origin prevents cache mix-ups
   **Source says:** "Without it, a cache can serve a response with one origin's CORS headers to a different origin"

8. **Claim:** CORS is not access control and not CSRF protection
   **Source says:** "Authenticate and authorize every request on the server as if CORS didn't exist."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Use the note above if it matches your check.
```

---

## 2. cyber-ctoolchain-001-r2

**vulnerability_analysis / advanced / uncertainty**  ·  checks: **FLAG**

Source: [C-Based Toolchain Hardening Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-ctoolchain-001: compare with the approved version shown below

- Revision of: cyber-ctoolchain-001. What changed: Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

A static analyzer reports a stack buffer overflow in our C config parser: a field from the config file is copied into `char name[64]` with `strcpy`. Our release build uses `-O2 -fstack-protector-strong -D_FORTIFY_SOURCE=2 -fPIE -pie -Wl,-z,relro -Wl,-z,now`. A colleague says these flags make the bug harmless, so the fix can wait. Do you agree?

### Answer

I don't agree: the flags are worth having, but they make the bug harder to exploit; they do not remove it, so the fix should not wait.

- `_FORTIFY_SOURCE=2` checks buffer bounds in C library string and memory functions when the compiler can see the buffer size. Here `strcpy` writes straight into `char name[64]`, so with `-O2` on a supported GCC/glibc build the call normally gets a bounds check, and an over-long field aborts the program. That turns the overflow into a crash: still a bug, and a denial of service if someone can control the config. If the copy goes through a pointer whose target size the compiler can't determine, FORTIFY cannot check it.
- `-fstack-protector-strong` adds a canary that is checked when the function returns. It detects overflows that corrupt the canary, not every overwrite of other local variables.
- PIE enables full ASLR but does not prevent address leaks. Full RELRO makes the relocation tables and the GOT read-only.

A secure toolchain is not a silver bullet: it complements secure coding, static and dynamic analysis, and negative tests.

So fix the code: reject any field whose length is `>= sizeof(name)`, which leaves room for the terminating NUL, instead of copying it.

Verify the fix:
- test fields of 63, 64 and 65 bytes: 63 is stored intact, 64 and 65 are rejected; run these tests in a build with `-fsanitize=address,undefined`;
- use `checksec` to confirm the release binary really has the mitigations listed.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** A static analyzer reports a stack buffer overflow in our C config parser: a field from the config file is copied into `char name[64]` with `strcpy`. Our release build uses `-O2 -fstack-protector-strong -D_FORTIFY_SOURCE=2 -fPIE -pie -Wl,-z,relro -Wl,-z,now`. A colleague says these flags make the bug harmless, so the fix can wait. Do you agree?

**Answer:** No. The flags are worth having, but they make the bug harder to exploit; they do not remove it.

- `_FORTIFY_SOURCE=2` checks buffer bounds in C library string and memory functions when the compiler can see the buffer size. Here `strcpy` writes straight into `char name[64]`, so with `-O2` on a supported GCC/glibc build the call normally gets a bounds check, and an over-long field aborts the program. That turns the overflow into a crash: still a bug, and a denial of service if someone can control the config. If the copy goes through a pointer whose target size the compiler can't determine, FORTIFY cannot check it.
- `-fstack-protector-strong` adds a canary that is checked when the function returns. It detects overflows that corrupt the canary, not every overwrite of other local variables.
- PIE enables full ASLR but does not prevent address leaks. Full RELRO makes the relocation tables and the GOT read-only.

A secure toolchain is not a silver bullet: it complements secure coding, static and dynamic analysis, and negative tests.

So fix the code: reject any field whose length is `>= sizeof(name)`, which leaves room for the terminating NUL, instead of copying it.

Verify the fix:
- test fields of 63, 64 and 65 bytes: 63 is stored intact, 64 and 65 are rejected; run these tests in a build with `-fsanitize=address,undefined`;
- use `checksec` to confirm the release binary really has the mitigations listed.

### Claims to check against the source

1. **Claim:** Stack protector scope
   **Source says:** "-fstack-protector-strong: Inserts stack canaries into functions with vulnerable buffers and checks them when the function returns; detects linear overflows that reach the return address, but not heap overflows, overwrites of other local variables, or arbitrary writes."

2. **Claim:** FORTIFY limits
   **Source says:** "Hardens standard C library memory and string functions by validating buffer bounds at compile time and runtime; requires optimization (-O1 or higher) and cannot check buffers whose size the compiler cannot determine."

3. **Claim:** PIE does not prevent leaks
   **Source says:** "Produces Position Independent Executables to enable full Address Space Layout Randomization (ASLR); applies only to executable binaries and does not prevent address leaks (information disclosure)."

4. **Claim:** Full RELRO
   **Source says:** "Enables full Relocation Read-Only (RELRO) by resolving symbols at load time and marking relocation tables and the Global Offset Table read-only"

5. **Claim:** Not a silver bullet
   **Source says:** "A secure toolchain is not a silver bullet."

6. **Claim:** Complements other processes
   **Source says:** "It will complement existing processes such as static analysis, dynamic analysis, secure coding, negative test suites, and the like."

7. **Claim:** Sanitizer test build flags
   **Source says:** "-O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=all"

8. **Claim:** checksec to confirm mitigations
   **Source says:** "Use a tool such as checksec to confirm which mitigations a Linux binary has"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: The overflow still needs a code fix. Clarify that PIE lets the OS randomize the executable when ASLR is enabled, and full RELRO protects the designated region after relocation. A corrected draft is already waiting for separate review.
```

---

## 3. cyber-idor-001-r2

**identity_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Insecure Direct Object Reference Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-idor-001: compare with the approved version shown below

- Revision of: cyber-idor-001. What changed: Question reworded so that "yes" means there is a problem (data rule 2: balance yes/no polarity). Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

Review this Flask endpoint. Users are logged in, and each invoice belongs to one customer.

```python
@app.get('/invoices/<int:invoice_id>')
@login_required
def get_invoice(invoice_id):
    invoice = Invoice.query.get_or_404(invoice_id)
    return jsonify(invoice.to_dict())
```

The team says it is fine because users must log in, and next month the IDs will become UUIDs anyway. Is the endpoint still vulnerable?

### Answer

Yes, the endpoint is vulnerable: this is an Insecure Direct Object Reference (IDOR). The `invoice_id` comes from the URL and goes straight into the lookup, and nothing verifies that the invoice belongs to the logged-in user. `@login_required` proves who the user is, not that they may see this object. Any logged-in user who changes the number can read another customer's invoice.

Switching to UUIDs does not fix it. Complex identifiers are only a defense-in-depth measure: if someone obtains the URL of an invoice that isn't theirs, the application must still block access.

Fix: look the invoice up only within the data the user may access, for example:

```python
invoice = Invoice.query.filter_by(id=invoice_id, owner_id=current_user.id).first_or_404()
```

This also returns the same 404 for "not yours" and "does not exist", which avoids revealing which invoices exist. Check permission on every access, and apply the same rule to every operation that takes an invoice ID (update, delete, export), not only reads.

Test: create user A and user B, each with an invoice. Log in as A and request B's invoice ID; expect 404. Repeat for every invoice operation, with both predictable and random IDs.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** Review this Flask endpoint. Users are logged in, and each invoice belongs to one customer.

```python
@app.get('/invoices/<int:invoice_id>')
@login_required
def get_invoice(invoice_id):
    invoice = Invoice.query.get_or_404(invoice_id)
    return jsonify(invoice.to_dict())
```

The team says it is fine because users must log in, and next month the IDs will become UUIDs anyway. Is the endpoint secure?

**Answer:** No. This is an Insecure Direct Object Reference (IDOR). The `invoice_id` comes from the URL and goes straight into the lookup, and nothing verifies that the invoice belongs to the logged-in user. `@login_required` proves who the user is, not that they may see this object. Any logged-in user who changes the number can read another customer's invoice.

Switching to UUIDs does not fix it. Complex identifiers are only a defense-in-depth measure: if someone obtains the URL of an invoice that isn't theirs, the application must still block access.

Fix: look the invoice up only within the data the user may access, for example:

```python
invoice = Invoice.query.filter_by(id=invoice_id, owner_id=current_user.id).first_or_404()
```

This also returns the same 404 for "not yours" and "does not exist", which avoids revealing which invoices exist. Check permission on every access, and apply the same rule to every operation that takes an invoice ID (update, delete, export), not only reads.

Test: create user A and user B, each with an invoice. Log in as A and request B's invoice ID; expect 404. Repeat for every invoice operation, with both predictable and random IDs.

### Claims to check against the source

1. **Claim:** IDOR is caused by a missing access check on the referenced object
   **Source says:** "It occurs due to missing access control checks, which fail to verify whether a user should be allowed to access specific data."

2. **Claim:** A direct lookup by ID with no ownership check lets users read others' objects
   **Source says:** "Nothing verifies that the returned document belongs to the currently authenticated user, so any user who can guess or obtain a valid identifier can read another user's document."

3. **Claim:** Complex identifiers do not replace access control
   **Source says:** "However, even with complex identifiers, access control checks are essential. If attackers obtain URLs for unauthorized objects, the application should still block their access attempts."

4. **Claim:** Scope lookups to data the user can access
   **Source says:** "When looking up objects based on primary keys, use datasets that users have access to."

5. **Claim:** Same public response (404) when existence is sensitive
   **Source says:** "If the resource's existence is sensitive, use the scoped lookup and map both cases to the same public response"

6. **Claim:** Check on every access
   **Source says:** "Verify the user's permission every time an access attempt is made."

7. **Claim:** Test all operations, not only reads
   **Source says:** "This verification should be performed for all operations involving object references, including read, create, update, delete, export, and administrative actions."

8. **Claim:** Two-user test method
   **Source says:** "Authenticate as User A and attempt to access User B's objects by modifying object references in requests."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The invoice lookup must check ownership. A logged-in user with another customer’s invoice ID still needs to be denied access.
```

---

## 4. cyber-inputval-001-r2

**secure_coding / beginner / explanation**  ·  checks: **FLAG**

Source: [Input Validation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Input_Validation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-inputval-001: compare with the approved version shown below

- Revision of: cyber-inputval-001. What changed: Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1). Also fixes an inconsistency: the proposal strips characters, so the example now says stripping changes the name, not that blocking rejects it.

### Question

To stop XSS and SQL injection in our comment form, a teammate wants to strip the characters `<`, `>`, `'` and `"` from every input on the server before saving it. Is this a good fix? What should we do instead?

### Answer

That is not a good fix. Stripping "dangerous" characters is a denylist approach, and it fails in both directions. It damages legitimate input (stripping the apostrophe turns O'Brien into OBrien) without making a database query safe, and removing characters can change the meaning of the data while still not providing query parameterization or output encoding.

Use the control that matches each risk:
- SQL injection: use parameterized queries.
- XSS: apply context-aware output encoding when the comment is displayed. If comments may contain HTML, use a maintained HTML sanitization library; input validation and regular expressions cannot replace it.

Input validation is still useful, but as an allowlist of what each field accepts. For a free-form comment, that can permit broad Unicode text while limiting its length; it does not need to restrict users to letters and digits. Validate on the server even if the browser checks the same fields, because client-side validation can be bypassed.

Test: submit a comment containing an apostrophe and a short HTML snippet such as `<b>hi</b>`. Confirm it is stored unchanged, the query still works, and the page shows the text literally (or sanitized, if HTML is allowed).

### Previous approved version (stays in the dataset until you approve this one)

**Question:** To stop XSS and SQL injection in our comment form, a teammate wants to strip the characters `<`, `>`, `'` and `"` from every input on the server before saving it. Is this a good fix? What should we do instead?

**Answer:** No. Stripping "dangerous" characters is a denylist approach, and it fails in both directions. It breaks legitimate input (blocking apostrophes rejects names like O'Brien) without making a database query safe, and removing characters can change the meaning of the data while still not providing query parameterization or output encoding.

Use the control that matches each risk:
- SQL injection: use parameterized queries.
- XSS: apply context-aware output encoding when the comment is displayed. If comments may contain HTML, use a maintained HTML sanitization library; input validation and regular expressions cannot replace it.

Input validation is still useful, but as an allowlist of what each field accepts. For a free-form comment, that can permit broad Unicode text while limiting its length; it does not need to restrict users to letters and digits. Validate on the server even if the browser checks the same fields, because client-side validation can be bypassed.

Test: submit a comment containing an apostrophe and a short HTML snippet such as `<b>hi</b>`. Confirm it is stored unchanged, the query still works, and the page shows the text literally (or sanitized, if HTML is allowed).

### Claims to check against the source

1. **Claim:** Blocking apostrophes breaks names and does not make queries safe
   **Source says:** "Blocking apostrophes, for example, rejects legitimate names without making a database query safe."

2. **Claim:** Removing characters changes meaning and is not parameterization/encoding
   **Source says:** "Removing suspicious characters can change meaning and still does not provide query parameterization or output encoding."

3. **Claim:** Parameterized queries for SQL; context-aware output encoding for XSS
   **Source says:** "Use parameterized queries for SQL and context-aware output encoding to prevent cross-site scripting (XSS)."

4. **Claim:** User HTML needs a sanitization library
   **Source says:** "When accepting user-authored HTML, use a maintained HTML sanitization library. Input validation and regular expressions cannot replace that control."

5. **Claim:** Allowlist for free-form comments can permit broad Unicode with a length limit
   **Source says:** "For free-form comments, an allowlist can permit broad Unicode text while limiting its length; it need not restrict users to letters and digits."

6. **Claim:** Validate on the server; client checks are bypassable
   **Source says:** "Validate on the server even when the browser checks the same fields."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 4
CLARITY: 5
NOTES: The first quote covers blocking an apostrophe. The second covers stripping it. The saved O'Brien example correctly shows how stripping damages a valid name.
```

---

## 5. cyber-modelfile-001-r2

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Secure AI Model Ops Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-modelfile-001: compare with the approved version shown below

- Revision of: cyber-modelfile-001. What changed: Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

For our fine-tuning project, a teammate found a checkpoint `model.pkl` posted on a public forum. They want to load it with `pickle.load()` on our shared training server, which also holds our cloud credentials. Any concerns?

### Answer

Yes, there are serious concerns. A model file can carry code: a `.pt` or `.pkl` file embedded with malware can execute during deserialization. Loading an unknown file from a forum on a server that holds cloud credentials puts both the server and the credentials at risk.

Before using any third-party or pre-trained model:
- Verify its integrity and provenance, and validate it before production for integrity and safe behavior. A file from an anonymous forum post fails the provenance check from the start.
- Keep your own models in an access-controlled registry and sign your model binaries, so tampering can be detected.
- Keep secrets out of code and notebooks. Use a secret manager, and inject credentials only into the jobs that need them.
- Don't run untrusted artifacts on shared training infrastructure. Weak isolation there can lead to credential reuse and cross-tenant data exposure.

The safest choice is to use a model from a source you can verify instead. If the team still wants to look at this checkpoint, do it in an isolated environment with no credentials and no access to internal systems.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** For our fine-tuning project, a teammate found a checkpoint `model.pkl` posted on a public forum. They want to load it with `pickle.load()` on our shared training server, which also holds our cloud credentials. Any concerns?

**Answer:** Yes. A model file can carry code: a `.pt` or `.pkl` file embedded with malware can execute during deserialization. Loading an unknown file from a forum on a server that holds cloud credentials puts both the server and the credentials at risk.

Before using any third-party or pre-trained model:
- Verify its integrity and provenance, and validate it before production for integrity and safe behavior. A file from an anonymous forum post fails the provenance check from the start.
- Keep your own models in an access-controlled registry and sign your model binaries, so tampering can be detected.
- Keep secrets out of code and notebooks. Use a secret manager, and inject credentials only into the jobs that need them.
- Don't run untrusted artifacts on shared training infrastructure. Weak isolation there can lead to credential reuse and cross-tenant data exposure.

The safest choice is to use a model from a source you can verify instead. If the team still wants to look at this checkpoint, do it in an isolated environment with no credentials and no access to internal systems.

### Claims to check against the source

1. **Claim:** Malicious model files execute on deserialization
   **Source says:** "Malicious Model Files: A .pt or .pkl file embedded with malware is uploaded to a pipeline and executed during deserialization."

2. **Claim:** Unvalidated third-party models are a risk
   **Source says:** "Use of external pre-trained models without verifying integrity, provenance, or trustworthiness."

3. **Claim:** Validate before production
   **Source says:** "Validate third-party or pre-trained models before production to ensure integrity and safe behavior."

4. **Claim:** Access-controlled registries
   **Source says:** "Store models in access-controlled registries."

5. **Claim:** Sign model binaries
   **Source says:** "Sign model binaries with digital signatures."

6. **Claim:** No hardcoded secrets in notebooks
   **Source says:** "Never hardcode secrets in source code or notebooks."

7. **Claim:** Use secret managers
   **Source says:** "Use secret managers (e.g., AWS Secrets Manager, HashiCorp Vault)."

8. **Claim:** Weak isolation risks
   **Source says:** "Shared training or inference infrastructure allows cross-tenant data exposure, credential reuse"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Loading an untrusted pickle can execute code. The source supports checking where the file came from before loading it.
```

---

## 6. cyber-segment-001-r2

**network_security / beginner / explanation**  ·  checks: **FLAG**

Source: [Network Segmentation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Network_Segmentation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-segment-001: compare with the approved version shown below

- Revision of: cyber-segment-001. What changed: Question reworded so that "yes" means there is a problem (data rule 2: balance yes/no polarity). Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

Service B (an analytics app) needs order totals from Service A. The quickest option is a firewall rule that lets Service B's application servers connect directly to Service A's PostgreSQL database in the backend zone. A colleague says that's fine because it's all internal network. Should we reject the rule?

### Answer

Yes, you should reject the rule, because it would let Service B reach Service A's database without going through Service A's application. In a segmented architecture with frontend, middleware and backend zones, access from the middleware segment to the backend segment of another service is prohibited: a service must not reach a foreign database by bypassing that service's application server.

"Internal" does not mean trusted. Segmentation is a core part of defense in depth: it slows an attacker who has compromised one server in the organization, so that a compromise in one place does not lead straight to the database. This rule gives a compromised Service B direct network access to Service A's database, bypassing A's application controls. Actual data access still depends on database authentication and permissions, or exploitable vulnerabilities.

Instead:
- Have Service A provide the order totals through its own application, for example an authenticated API with narrowly scoped authorization, and let Service B call that API. Service A can then decide what B is allowed to see.
- Record the decision in the written network security policy, so administrators, auditors and developers can see which access is allowed.

Test: after the change, confirm from Service B's servers that Service A's database port is unreachable and that the API returns only the data B is meant to get.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** Service B (an analytics app) needs order totals from Service A. The quickest option is a firewall rule that lets Service B's application servers connect directly to Service A's PostgreSQL database in the backend zone. A colleague says that's fine because it's all internal network. Should we approve the rule?

**Answer:** No. In a segmented architecture with frontend, middleware and backend zones, access from the middleware segment to the backend segment of another service is prohibited: a service must not reach a foreign database by bypassing that service's application server.

"Internal" does not mean trusted. Segmentation is a core part of defense in depth: it slows an attacker who has compromised one server in the organization, so that a compromise in one place does not lead straight to the database. This rule gives a compromised Service B direct network access to Service A's database, bypassing A's application controls. Actual data access still depends on database authentication and permissions, or exploitable vulnerabilities.

Instead:
- Have Service A provide the order totals through its own application, for example an authenticated API with narrowly scoped authorization, and let Service B call that API. Service A can then decide what B is allowed to see.
- Record the decision in the written network security policy, so administrators, auditors and developers can see which access is allowed.

Test: after the change, confirm from Service B's servers that Service A's database port is unreachable and that the API returns only the data B is meant to get.

### Claims to check against the source

1. **Claim:** Cross-service middleware-to-backend access is prohibited
   **Source says:** "Access from the MIDDLEWARE segment to the BACKEND segment of another service is prohibited (access to a foreign database bypassing the application server is prohibited)."

2. **Claim:** Three security zones
   **Source says:** "By default, developed information systems should consist of at least three components (security zones):"

3. **Claim:** Segmentation is core defense in depth
   **Source says:** "Network segmentation is the core of multi-layer defense in depth for modern services."

4. **Claim:** Slows an attacker after compromise of another server
   **Source says:** "compromise of another server in the perimeter of the organization;"

5. **Claim:** Example: compromise does not give direct database access
   **Source says:** "executing arbitrary commands on a public web server (NginX, Apache, Internet Information Service) prevents an attacker from gaining direct access to the database;"

6. **Claim:** Written network security policy
   **Source says:** "The organization must define a "paper" policy that describes firewall rules and basic allowed network access."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The proposed rule bypasses Service A’s application controls. Its API can give Service B only the order totals it needs.
```

---

## 7. cyber-webcache-001-r2

**web_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Web Cache Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Cache_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-webcache-001: compare with the approved version shown below

- Revision of: cyber-webcache-001. What changed: Question reworded so that "yes" means there is a problem (data rule 2: balance yes/no polarity). Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1). The cookie sentence now matches the source wording; five more claims now carry quotes (the approved version had two), and approved quote 2 was not word for word in the source (it joined text across a code block), so it is replaced by the exact sentence.

### Question

An API endpoint returns a logged-in user's account statement. The developer set the response header `Cache-Control: no-cache` and assumes that, together with the session cookie, this stops a shared CDN from storing the sensitive response. Can a shared CDN still store this response, and which directive should be used?

### Answer

Yes, a shared cache can still store it. `no-cache` permits storage; it only requires successful revalidation before a stored response is reused, so it does not mean "do not store." A shared cache or CDN may still store the response. The session cookie does not change that: cookies do not automatically prevent caching, and a `Set-Cookie` header alone does not prevent caching either. For a response containing sensitive data, use `Cache-Control: no-store`, which instructs any compliant cache not to store it at all. If the route previously allowed caching, also purge existing stored entries, because switching to `no-store` does not delete entries a cache already holds. For non-sensitive content that may live only in a private cache and must be revalidated, `Cache-Control: private, no-cache` is appropriate. Do not mark a response influenced by `Authorization` or session cookies as `public`, or give it an `s-maxage`, unless shared caching was deliberately designed and reviewed.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** An API endpoint returns a logged-in user's account statement. The developer set the response header `Cache-Control: no-cache` and assumes that, together with the session cookie, this stops a shared CDN from storing the sensitive response. Is that assumption correct, and which directive should be used?

**Answer:** No. `no-cache` permits storage; it only requires successful revalidation before a stored response is reused, so it does not mean "do not store." A shared cache or CDN may still store the response. A `Set-Cookie` header alone also does not make a response private, because cookies do not prevent caching. For a response containing sensitive data, use `Cache-Control: no-store`, which instructs any compliant cache not to store it at all. If the route previously allowed caching, also purge existing stored entries, because switching to `no-store` does not delete entries a cache already holds. For non-sensitive content that may live only in a private cache and must be revalidated, `Cache-Control: private, no-cache` is appropriate. Do not mark a response influenced by `Authorization` or session cookies as `public`, or give it an `s-maxage`, unless shared caching was deliberately designed and reviewed.

### Claims to check against the source

1. **Claim:** no-cache allows a compliant cache to store the response and only forces revalidation before reuse
   **Source says:** "no-cache permits storage but requires successful validation before reuse. It does not mean "do not store.""

2. **Claim:** Sensitive responses require Cache-Control: no-store
   **Source says:** "Use `Cache-Control: no-store` when a response must not be stored by any compliant cache."

3. **Claim:** A Set-Cookie header alone does not prevent caching
   **Source says:** "A `Set-Cookie` header alone does not prevent caching."

4. **Claim:** Do not assume cookies prevent caching
   **Source says:** "Assume that authentication, cookies, TLS, or `Set-Cookie` automatically prevents caching."

5. **Claim:** Private revalidated responses use private, no-cache
   **Source says:** "Cache-Control: private, no-cache"

6. **Claim:** Purge stored entries when switching to no-store
   **Source says:** "Purge previously stored entries when changing a route to `no-store`; the directive does not delete old entries."

7. **Claim:** Do not mark cookie-influenced responses public or give them s-maxage
   **Source says:** "Do not mark a response influenced by `Authorization` or session cookies as `public`, or give it an `s-maxage`, unless sharing the response has been deliberately designed and reviewed."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: no-cache allows storage and requires revalidation. no-store tells compliant caches to avoid storing the account statement.
```

---

## 8. cyber-threatmodel-001-r2

**secure_coding / beginner / explanation**  ·  checks: **FLAG**

Source: [Threat Modeling Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Threat_Modeling_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-threatmodel-001: compare with the approved version shown below

- Revision of: cyber-threatmodel-001. What changed: Evidence-only fix: the question and answer are unchanged. Approved quote 2 does not appear word for word in the saved source, so it is replaced by the exact source sentences that support the same claim.

### Question

What is threat modeling meant to achieve in the software development lifecycle, and what four questions does the OWASP threat modeling guidance say the process should answer?

### Answer

Threat modeling is a structured, proactive practice for identifying potential security issues during the design phase, so that security is "built-in" to a system rather than "bolted-on" later. Citing the Threat Modeling Manifesto, the OWASP guidance says the process should answer four questions: (1) What are we working on? (2) What can go wrong? (3) What are we going to do about it? (4) Did we do a good enough job? These four questions form the foundation of the method's major phases. Threat modeling works best when integrated into the team's normal SDLC as a standard, necessary step rather than an add-on. It is a design-time analysis that helps find risks early, when they are cheaper to address; it is not by itself a guarantee that a system is secure.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** What is threat modeling meant to achieve in the software development lifecycle, and what four questions does the OWASP threat modeling guidance say the process should answer?

**Answer:** Threat modeling is a structured, proactive practice for identifying potential security issues during the design phase, so that security is "built-in" to a system rather than "bolted-on" later. Citing the Threat Modeling Manifesto, the OWASP guidance says the process should answer four questions: (1) What are we working on? (2) What can go wrong? (3) What are we going to do about it? (4) Did we do a good enough job? These four questions form the foundation of the method's major phases. Threat modeling works best when integrated into the team's normal SDLC as a standard, necessary step rather than an add-on. It is a design-time analysis that helps find risks early, when they are cheaper to address; it is not by itself a guarantee that a system is secure.

### Claims to check against the source

1. **Claim:** OWASP threat modeling guidance, citing the Threat Modeling Manifesto, lists four questions the process should answer
   **Source says:** "the threat modeling process should answer the following four questions: 1. What are we working on? 2. What can go wrong? 3. What are we going to do about it? 4. Did we do a good enough job?"

2. **Claim:** Threat modeling belongs early, in the design phase, so security is built in
   **Source says:** "This allows security to be "built-into" a system rather than "bolted-on"."

3. **Claim:** Threat modeling is ideally done early, such as in the design phase
   **Source says:** "Threat modeling is ideally performed early in the SDLC, such as during the design phase."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The four questions match OWASP, and the source explains why teams should start threat modeling during design.
```

---

## 9. cyber-xxssheader-001-r2

**web_security / beginner / explanation**  ·  checks: **FLAG**

Source: [HTTP Headers Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/HTTP_Headers_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-xxssheader-001: compare with the approved version shown below

- Revision of: cyber-xxssheader-001. What changed: Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

A security scanner says our site is missing `X-XSS-Protection: 1; mode=block` and recommends adding it to every response. We already send `X-Content-Type-Options: nosniff`. Should we add the header?

### Answer

Don't add it: OWASP recommends not setting `X-XSS-Protection`, or explicitly turning it off with `X-XSS-Protection: 0`.

The header controlled a filter in some browsers that stopped pages from loading when it detected reflected XSS. It can protect users of older browsers that don't support CSP, but in some cases the header can create XSS vulnerabilities in otherwise safe websites. The recommended control instead is a Content Security Policy that disables inline JavaScript.

Keep `X-Content-Type-Options: nosniff`. It tells browsers to follow the MIME types advertised in `Content-Type` instead of guessing them, and you should set `Content-Type` correctly across the site.

So treat this scanner finding as outdated advice. Either leave the header out or send `0`, and add or tighten your CSP.

Test: inspect the response headers of a few pages and confirm that `X-XSS-Protection` is absent or `0`, `nosniff` is present, and a CSP without inline scripts is in place.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** A security scanner says our site is missing `X-XSS-Protection: 1; mode=block` and recommends adding it to every response. We already send `X-Content-Type-Options: nosniff`. Should we add the header?

**Answer:** No. OWASP recommends not setting `X-XSS-Protection`, or explicitly turning it off with `X-XSS-Protection: 0`.

The header controlled a filter in some browsers that stopped pages from loading when it detected reflected XSS. It can protect users of older browsers that don't support CSP, but in some cases the header can create XSS vulnerabilities in otherwise safe websites. The recommended control instead is a Content Security Policy that disables inline JavaScript.

Keep `X-Content-Type-Options: nosniff`. It tells browsers to follow the MIME types advertised in `Content-Type` instead of guessing them, and you should set `Content-Type` correctly across the site.

So treat this scanner finding as outdated advice. Either leave the header out or send `0`, and add or tighten your CSP.

Test: inspect the response headers of a few pages and confirm that `X-XSS-Protection` is absent or `0`, `nosniff` is present, and a CSP without inline scripts is in place.

### Claims to check against the source

1. **Claim:** What the header did
   **Source says:** "stops pages from loading when they detect reflected cross-site scripting (XSS) attacks."

2. **Claim:** It can create XSS in safe sites
   **Source says:** "Even though this header can protect users of older web browsers that don't yet support CSP, in some cases, this header can create XSS vulnerabilities in otherwise safe websites"

3. **Claim:** Use CSP without inline JavaScript
   **Source says:** "Use a Content Security Policy (CSP) that disables the use of inline JavaScript."

4. **Claim:** Don't set it, or turn it off
   **Source says:** "Do not set this header or explicitly turn it off."

5. **Claim:** Explicit off value
   **Source says:** "X-XSS-Protection: 0"

6. **Claim:** nosniff: follow Content-Type, do not guess
   **Source says:** "indicate to the browsers that the MIME types advertised in the Content-Type headers should be followed and not guessed."

7. **Claim:** Set Content-Type correctly
   **Source says:** "Set the Content-Type header correctly throughout the site."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The old XSS filter can introduce problems. OWASP supports leaving it off and using a suitable Content Security Policy.
```

---

## 10. cyber-xxe-001-r2

**secure_coding / intermediate / patch_validation**  ·  checks: **FLAG**

Source: [XML External Entity Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-xxe-001: compare with the approved version shown below

- Revision of: cyber-xxe-001. What changed: Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1). (test split: the question is unchanged so v0.1 results stay comparable.)

### Question

A Java service parses XML files uploaded by customers:

```java
DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
DocumentBuilder builder = dbf.newDocumentBuilder();
Document doc = builder.parse(uploadedStream);
```

To fix an XXE finding, a teammate proposes adding `dbf.setExpandEntityReferences(false);`. Is that patch enough?

### Answer

That patch is not enough. XXE happens when an XML processor resolves an external entity from untrusted input, which can expose local files, cause server-side request forgery (SSRF) or exhaust resources. Customer uploads are untrusted input. `setExpandEntityReferences(false)` only controls how entity references are represented in the document tree; OWASP says not to use it as a substitute for blocking external resources.

For `DocumentBuilderFactory`, the recommended approach is to reject DOCTYPE declarations before building the tree, and to leave XInclude disabled. This example requires Java 9 or later. `newDefaultInstance()` selects the built-in JAXP implementation instead of a provider discovered through `newInstance()`; XInclude is disabled by default.

```java
DocumentBuilderFactory dbf = DocumentBuilderFactory.newDefaultInstance();
dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
dbf.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
```

If setting a required feature fails, stop: do not catch the exception and continue parsing with partial hardening. Keep passing a stream, not an untrusted filename or URL.

Test: parse a harmless document that contains a DOCTYPE declaration and confirm the parser rejects it; parse a normal document without a DOCTYPE and confirm it still works. The Semgrep rule `documentbuilderfactory-disallow-doctype-decl-missing` can catch a regression in code review.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** A Java service parses XML files uploaded by customers:

```java
DocumentBuilderFactory dbf = DocumentBuilderFactory.newInstance();
DocumentBuilder builder = dbf.newDocumentBuilder();
Document doc = builder.parse(uploadedStream);
```

To fix an XXE finding, a teammate proposes adding `dbf.setExpandEntityReferences(false);`. Is that patch enough?

**Answer:** No. XXE happens when an XML processor resolves an external entity from untrusted input, which can expose local files, cause server-side request forgery (SSRF) or exhaust resources. Customer uploads are untrusted input. `setExpandEntityReferences(false)` only controls how entity references are represented in the document tree; OWASP says not to use it as a substitute for blocking external resources.

For `DocumentBuilderFactory`, the recommended approach is to reject DOCTYPE declarations before building the tree, and to leave XInclude disabled. This example requires Java 9 or later. `newDefaultInstance()` selects the built-in JAXP implementation instead of a provider discovered through `newInstance()`; XInclude is disabled by default.

```java
DocumentBuilderFactory dbf = DocumentBuilderFactory.newDefaultInstance();
dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
dbf.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
```

If setting a required feature fails, stop: do not catch the exception and continue parsing with partial hardening. Keep passing a stream, not an untrusted filename or URL.

Test: parse a harmless document that contains a DOCTYPE declaration and confirm the parser rejects it; parse a normal document without a DOCTYPE and confirm it still works. The Semgrep rule `documentbuilderfactory-disallow-doctype-decl-missing` can catch a regression in code review.

### Claims to check against the source

1. **Claim:** What XXE is and what it can cause
   **Source says:** "XML External Entity (XXE) injection occurs when an XML processor resolves an external entity from untrusted input. This can expose local files, cause server-side request forgery (SSRF), or exhaust resources."

2. **Claim:** setExpandEntityReferences(false) is not a fix
   **Source says:** "controls the representation of entity references in the tree. Do not use it as a substitute for blocking external resources."

3. **Claim:** For DOM: reject DOCTYPE and keep XInclude disabled
   **Source says:** "For Document Object Model (DOM) parsing, reject DOCTYPE declarations and leave XInclude disabled."

4. **Claim:** The disallow-doctype-decl feature line
   **Source says:** "dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);"

5. **Claim:** Stop if a setting fails; do not continue
   **Source says:** "Stop processing if any required security setting fails; do not catch the exception and continue parsing."

6. **Claim:** Pass streams, not untrusted filenames/URLs
   **Source says:** "Pass streams rather than untrusted filenames or URLs"

7. **Claim:** Semgrep rule name
   **Source says:** "The official registry rule is documentbuilderfactory-disallow-doctype-decl-missing."

8. **Claim:** The examples need Java 9 or later
   **Source says:** "The examples below use the built-in Java API for XML Processing (JAXP) implementations on Java 9 or later."

9. **Claim:** newDefaultInstance() picks the built-in implementation
   **Source says:** "selects the built-in implementation instead of a provider selected through the JAXP lookup mechanism"

10. **Claim:** newInstance() can pick a third-party provider
   **Source says:** "newInstance() can select a third-party provider whose settings differ."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Turning off entity expansion alone is insufficient. The example rejects DOCTYPE and stops parsing if the required protection cannot be enabled.
```

---

## 11. cyber-sqlorder-001-r2

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [SQL Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-sqlorder-001: compare with the approved version shown below

- Revision of: cyber-sqlorder-001. What changed: Question reworded so that "yes" means there is a problem (data rule 2: balance yes/no polarity). Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

Is this function vulnerable to SQL injection? `sort` comes from the query string (`?sort=asc`).

```python
def list_products(cur, category, sort):
    sql = f"SELECT id, name, price FROM products WHERE category = %s ORDER BY price {sort}"
    cur.execute(sql, (category,))
    return cur.fetchall()
```

### Answer

Yes, part of it is vulnerable: `category` is passed as a bound parameter, which is the right defense for data values, but `sort` is pasted into the SQL text before the query is sent, so whatever the user puts there becomes part of the query's syntax. That part is injectable.

Parameter markers can only stand for data values, not for SQL keywords such as `ASC` and `DESC`, so the fix is not another `%s`. Map the user's choice to a fixed literal and reject everything else:

```python
SORT = {"asc": "ASC", "desc": "DESC"}
direction = SORT.get(sort)
if direction is None:
    raise ValueError("unsupported sort value")
sql = f"SELECT id, name, price FROM products WHERE category = %s ORDER BY price {direction}"
```

Don't try to escape `sort` by hand; manual escaping is error-prone. As hardening, the account this code uses should only have read access to the tables it needs.

Test: call with `asc` and `desc` and check the order; call with any other value, such as one containing a quote or a space, and confirm it is rejected before any query runs.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** Is this function safe from SQL injection? `sort` comes from the query string (`?sort=asc`).

```python
def list_products(cur, category, sort):
    sql = f"SELECT id, name, price FROM products WHERE category = %s ORDER BY price {sort}"
    cur.execute(sql, (category,))
    return cur.fetchall()
```

**Answer:** Only partly. `category` is passed as a bound parameter, which is the right defense for data values. But `sort` is pasted into the SQL text before the query is sent, so whatever the user puts there becomes part of the query's syntax. That part is injectable.

Parameter markers can only stand for data values, not for SQL keywords such as `ASC` and `DESC`, so the fix is not another `%s`. Map the user's choice to a fixed literal and reject everything else:

```python
SORT = {"asc": "ASC", "desc": "DESC"}
direction = SORT.get(sort)
if direction is None:
    raise ValueError("unsupported sort value")
sql = f"SELECT id, name, price FROM products WHERE category = %s ORDER BY price {direction}"
```

Don't try to escape `sort` by hand; manual escaping is error-prone. As hardening, the account this code uses should only have read access to the tables it needs.

Test: call with `asc` and `desc` and check the order; call with any other value, such as one containing a quote or a space, and confirm it is rejected before any query runs.

### Claims to check against the source

1. **Claim:** What SQL injection is
   **Source says:** "A SQL injection attack occurs when untrusted data (usually strings) becomes part of a query's SQL syntax, modifying the logic of the SQL request."

2. **Claim:** Concatenation defeats parameterization
   **Source says:** "Concatenating untrusted values into the query before preparing it defeats this protection."

3. **Claim:** Markers are data values, not keywords
   **Source says:** "Parameter markers represent data values, not table names, column names, or SQL keywords such as ASC and DESC"

4. **Claim:** Map sort direction to a literal
   **Source says:** "Map a requested sort direction the same way, to the literal ASC or DESC, rather than appending the supplied text."

5. **Claim:** No manual escaping
   **Source says:** "Do not manually escape untrusted values to construct SQL queries. Use parameterized queries instead."

6. **Claim:** Read-only accounts for read-only needs
   **Source says:** "Make sure that accounts that only need read access are only granted read access to the tables they need access to."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The category is already a bound value. The sort direction needs a fixed choice between ASC and DESC.
```

---

## 12. cyber-railslink-001-r2

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Ruby on Rails Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Ruby_on_Rails_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-railslink-001: compare with the approved version shown below

- Revision of: cyber-railslink-001. What changed: Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).

### Question

Our Rails profile page shows:

```erb
<%= link_to "Personal Website", @user.website %>
```

Users can set `website` themselves. The team says this can't be XSS because Rails escapes output by default. Is that right?

### Answer

The team is only partly right. Rails does escape string data shown in views, and that protects the link text and the HTML attribute. But a user-controlled link destination needs URL validation in addition to HTML escaping. If `@user.website` contains a `javascript:` URL, clicking the generated link can execute script, and `link_to` does not enforce a URL-scheme allowlist.

Fix:
- Validate the website URL so only `https` or `http` are allowed, before you save or render it, and keep the normal HTML attribute escaping.
- A restrictive Content Security Policy can additionally block `javascript:` navigation, but it does not replace URL validation.
- While reviewing, also look for `raw`, `html_safe` or `<%==`: any field shown that way is a potential XSS target. The Brakeman scanner helps find these problems in Rails apps.

Test: in a test account, try to save a website value that starts with `javascript:` and confirm validation rejects it; save `https://example.com` and confirm the link works.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** Our Rails profile page shows:

```erb
<%= link_to "Personal Website", @user.website %>
```

Users can set `website` themselves. The team says this can't be XSS because Rails escapes output by default. Is that right?

**Answer:** Not quite. Rails does escape string data shown in views, and that protects the link text and the HTML attribute. But a user-controlled link destination needs URL validation in addition to HTML escaping. If `@user.website` contains a `javascript:` URL, clicking the generated link can execute script, and `link_to` does not enforce a URL-scheme allowlist.

Fix:
- Validate the website URL so only `https` or `http` are allowed, before you save or render it, and keep the normal HTML attribute escaping.
- A restrictive Content Security Policy can additionally block `javascript:` navigation, but it does not replace URL validation.
- While reviewing, also look for `raw`, `html_safe` or `<%==`: any field shown that way is a potential XSS target. The Brakeman scanner helps find these problems in Rails apps.

Test: in a test account, try to save a website value that starts with `javascript:` and confirm validation rejects it; save `https://example.com` and confirm the link works.

### Claims to check against the source

1. **Claim:** Rails escapes string data in views by default
   **Source says:** "When string data is shown in views, it is escaped prior to being sent back to the browser."

2. **Claim:** Link destinations need URL validation too
   **Source says:** "User-controlled link destinations require URL validation in addition to HTML escaping"

3. **Claim:** javascript: URL in the link can execute script
   **Source says:** "If @user.website contains a javascript: URL, clicking the generated link can execute script"

4. **Claim:** link_to has no scheme allowlist; allow only https/http
   **Source says:** "does not enforce a URL-scheme allowlist. Validate personal website URLs to allow only https or http before rendering them, and retain HTML attribute escaping."

5. **Claim:** CSP helps but does not replace validation
   **Source says:** "A restrictive Content Security Policy can additionally block javascript: navigation, but it does not replace URL validation."

6. **Claim:** raw / html_safe are XSS targets
   **Source says:** "Unfortunately, any field that uses raw, html_safe or similar like this will be a potential XSS target."

7. **Claim:** Brakeman helps
   **Source says:** "Brakeman scanner helps in finding XSS problems in Rails apps."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Rails escapes the HTML attribute. The application also needs to validate the destination URL’s scheme.
```

---

## 13. cyber-logging-001-r2

**incident_response / intermediate / log_analysis**  ·  checks: **FLAG**

Source: [Logging Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Logging_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-logging-001: compare with the approved version shown below

- Revision of: cyber-logging-001. What changed: Project rule: never recommend logging authentication passwords. The password sentence now states the rule and its source-backed reason instead of a claim ("not even hashed or encrypted") the source does not make. Test split; question unchanged.

### Question

During an incident review we found this line in our login handler:

```python
logger.info(f"login attempt user={username} pass={pw} cookie={request.cookies.get('session')}")
```

`username` comes straight from the login form. What is wrong with this line from a security point of view, and how should the login event be logged instead?

### Answer

Two problems.

1. It records secrets. Remove the password from the event and never log it in any form; logs that contain passwords become a stepping stone for deeper attacks. Don't log the raw session ID either; if you need to correlate events of one session, log a hashed value of it instead. Anyone who can read these logs could reuse what they contain.

2. It writes untrusted input into an unstructured text line. A username containing carriage return or line feed characters can create an extra log entry that looks like it came from a different user, which can mislead an investigation. Use a structured format such as JSON, written by a real JSON serializer or structured logging encoder that escapes the values; don't build the JSON line with string interpolation. Also limit the size of user input in log messages.

A better event records "when, where, who and what": the timestamp, the event type and result (login success or failure), the username as an escaped field, the user's IP address, and, only if needed for correlation, a hashed session reference.

Because these values were already logged, treat the existing log files as containing passwords and session IDs.

Test: log in with a username that contains a newline and confirm it appears as one escaped entry; search the new logs for the test password and for the raw session ID and confirm both are absent.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** During an incident review we found this line in our login handler:

```python
logger.info(f"login attempt user={username} pass={pw} cookie={request.cookies.get('session')}")
```

`username` comes straight from the login form. What is wrong with this line from a security point of view, and how should the login event be logged instead?

**Answer:** Two problems.

1. It records secrets. Leave the password out of the event completely, not even hashed or encrypted. Don't log the raw session ID either; if you need to correlate events of one session, log a hashed value of it instead. Anyone who can read these logs could reuse what they contain.

2. It writes untrusted input into an unstructured text line. A username containing carriage return or line feed characters can create an extra log entry that looks like it came from a different user, which can mislead an investigation. Use a structured format such as JSON, written by a real JSON serializer or structured logging encoder that escapes the values; don't build the JSON line with string interpolation. Also limit the size of user input in log messages.

A better event records "when, where, who and what": the timestamp, the event type and result (login success or failure), the username as an escaped field, the user's IP address, and, only if needed for correlation, a hashed session reference.

Because these values were already logged, treat the existing log files as containing passwords and session IDs.

Test: log in with a username that contains a newline and confirm it appears as one escaped entry; search the new logs for the test password and for the raw session ID and confirm both are absent.

### Claims to check against the source

1. **Claim:** Passwords and session IDs should not be logged directly
   **Source says:** "The following should usually not be recorded directly in the logs, but instead should be removed, masked, sanitized, hashed, or encrypted:"

2. **Claim:** Session IDs: use a hashed value if tracking is needed
   **Source says:** "Session identification values (consider replacing with a hashed value if needed to track session specific events)"

3. **Claim:** Passwords are on the exclude list
   **Source says:** "Authentication passwords"

4. **Claim:** CRLF in untrusted data can forge log entries
   **Source says:** "an attacker can cause an additional log entry that looks like it came from a completely different user, if they can inject CRLF characters in the untrusted data"

5. **Claim:** Prefer structured formats such as JSON
   **Source says:** "Instead, use structured log formats, such as JSON."

6. **Claim:** Limit user input size in log messages
   **Source says:** "Limit the size of the user input value used to create the log message."

7. **Claim:** Log when, where, who and what
   **Source says:** "The application logs must record "when, where, who and what" for each event."

8. **Claim:** Logs that contain passwords are a stepping stone for attackers
   **Source says:** "Logs contain technical secrets such as passwords. Attackers use it as a stepping stone for deeper attacks."

9. **Claim:** Use a structured encoder that escapes values
   **Source says:** "Parameterized logging alone does not prevent CR/LF log injection; use a structured encoder that escapes values correctly."

10. **Claim:** Encode data for the log format
   **Source says:** "Encode data correctly for the output (logged) format"

11. **Claim:** Never log authentication passwords in any form (project policy, Yassin 2026-11-20; OWASP lists removing among its options and says logs with passwords help attackers)
   **Source says:** "Logs contain technical secrets such as passwords. Attackers use it as a stepping stone for deeper attacks."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Our project requires leaving passwords out entirely. OWASP lists passwords as sensitive and allows a hashed session ID when correlation is needed.
```

---

## 14. cyber-hsts-001-r2

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [HTTP Strict Transport Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: revision of cyber-hsts-001: compare with the approved version shown below

- Revision of: cyber-hsts-001. What changed: Removes two claims that are not in the saved OWASP source (first-visit protection; removal takes months and may never reach outdated browsers) and replaces them with the source's own advice to read the removal details first.

### Question

Our site redirects `http://` to `https://` and now sends `Strict-Transport-Security: max-age=63072000` from `www.example.com`. A colleague wants to add `includeSubDomains; preload` today. What does HSTS protect against, what does `includeSubDomains` add, and why should we be careful with `preload`?

### Answer

HSTS tells a supporting browser to use only HTTPS for a host. The browser learns the policy only from a header received over a valid HTTPS connection; after that, it stops sending any communication to that host over HTTP. That protects a user who types or bookmarks an `http://` address and would otherwise be exposed to a man-in-the-middle, and it stops the user from clicking through an invalid-certificate warning.

Your header (two years, 63072000 seconds) covers only the issuing host. `includeSubDomains` sent from `www.example.com` extends it to hosts below it, such as `a.www.example.com`, but not to `example.com` or `api.example.com`. To cover the whole domain, serve the policy from `example.com` over HTTPS. That is more secure, because cookies can be manipulated from subdomains, but it blocks any subdomain page that only works over HTTP, so first confirm every present and future subdomain uses HTTPS. Roll out with a short `max-age`, such as 86400.

`preload` is optional. It signals consent to put the domain on the browser preload list (you still have to submit it). It can have permanent consequences, blocking the site and all subdomains if you ever need HTTP again, so read the preload-removal details before sending it and don't treat it as easily reversible.

Also set the `Secure` flag on cookies; it prevents some, but not all, of the same attacks.

### Previous approved version (stays in the dataset until you approve this one)

**Question:** Our site redirects `http://` to `https://` and now sends `Strict-Transport-Security: max-age=63072000` from `www.example.com`. A colleague wants to add `includeSubDomains; preload` today. What does HSTS protect against, what does `includeSubDomains` add, and why should we be careful with `preload`?

**Answer:** HSTS tells a supporting browser to use only HTTPS for a host. The browser learns the policy only from a header received over a valid HTTPS connection; after that, it stops sending any communication to that host over HTTP. That protects a user who types or bookmarks an `http://` address and would otherwise be exposed to a man-in-the-middle, and it stops the user from clicking through an invalid-certificate warning.

Your header (two years, 63072000 seconds) covers only the issuing host. `includeSubDomains` sent from `www.example.com` extends it to hosts below it, such as `a.www.example.com`, but not to `example.com` or `api.example.com`. To cover the whole domain, serve the policy from `example.com` over HTTPS. That is more secure, because cookies can be manipulated from subdomains, but it blocks any subdomain page that only works over HTTP, so first confirm every present and future subdomain uses HTTPS. Roll out with a short `max-age`, such as 86400.

`preload` is optional. It signals consent to put the domain on the browser preload list (you still have to submit it), which also protects the first visit. It can have permanent consequences, blocking the site and all subdomains if you ever need HTTP again. Removal is possible but can take months and may never reach outdated browsers, so don't treat it as reversible.

Also set the `Secure` flag on cookies; it prevents some, but not all, of the same attacks.

### Claims to check against the source

1. **Claim:** After receiving the header the browser uses only HTTPS for the domain
   **Source says:** "Once a supported browser receives this header that browser will prevent any communications from being sent over HTTP to the specified domain and will instead send all communications over HTTPS."

2. **Claim:** HSTS blocks clicking through invalid-certificate warnings
   **Source says:** "HSTS does not allow a user to override the invalid certificate message"

3. **Claim:** Without includeSubDomains the policy covers only the host
   **Source says:** "Without includeSubDomains, this policy does not extend to its subdomains"

4. **Claim:** Omitting includeSubDomains permits cookie attacks from subdomains
   **Source says:** "Cookies can be manipulated from sub-domains, so omitting the includeSubDomains option permits a broad range of cookie-related attacks"

5. **Claim:** includeSubDomains blocks HTTP-only subdomain pages
   **Source says:** "This is a more secure option but will block access to certain pages that can only be served over HTTP"

6. **Claim:** Short max-age during rollout
   **Source says:** "In this example we set a very short max-age in case of mistakes during initial rollout"

7. **Claim:** preload can have permanent consequences
   **Source says:** "Sending the preload directive from your site can have PERMANENT CONSEQUENCES and prevent users from accessing your site and any of its subdomains if you find you need to switch back to HTTP."

8. **Claim:** preload is consent; the owner must still submit the domain
   **Source says:** "The preload flag indicates the site owner's consent to have their domain preloaded. The site owner still needs to then go and submit the domain to the list."

9. **Claim:** Secure cookie flag helps partially
   **Source says:** "Ensuring the secure flag is set on all cookies will also prevent, some, but not all, of the same attacks."

10. **Claim:** Read the preload removal details before sending preload
   **Source says:** "Please read the details at [preload removal](https://hstspreload.org/#removal) before sending the header with `preload`."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: A policy sent by www.example.com can cover hosts below www. Covering sibling hosts requires a policy at the parent domain. Preloading also requires submission.
```
