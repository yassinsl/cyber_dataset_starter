# Review sheet: batch2.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-ldapbind-001

**identity_security / intermediate / root_cause**  ·  checks: **OK**

Source: [LDAP Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Our Java login checks a password by binding to LDAP as the user:

```java
env.put(Context.SECURITY_AUTHENTICATION, "simple");
env.put(Context.SECURITY_PRINCIPAL, "uid=" + username + ",ou=users,dc=example,dc=com");
env.put(Context.SECURITY_CREDENTIALS, password);
new InitialDirContext(env);   // no exception = login OK
```

In testing, someone logged in as an existing user by leaving the password field empty. Why did that work, and how do we fix it?

### Answer

A bind with a non-empty name and an empty password can be an unauthenticated bind: the directory grants anonymous authorization, and the call succeeds. A successful bind in that case does not prove who the user is, but this code treats "no exception" as a valid login.

Fix:
- Reject empty passwords before binding.
- Don't build the DN by concatenating `username`. Distinguished names and search filters need different escaping rules; use a library encoder for the DN context, such as OWASP ESAPI's `encodeForDN`, instead of custom escaping code.
- Require authenticated access to protected directory data, and give any service binding account only the privileges it needs, to limit damage if another flaw is found.

Test: try to log in with an existing username and an empty password and confirm it is rejected before any LDAP call; log in with the correct password and confirm it still works; try a username containing DN special characters such as a comma and confirm it is escaped or rejected.

### Claims to check against the source

1. **Claim:** Empty password with a name can be an unauthenticated (anonymous) bind
   **Source says:** "A nonempty name with an empty password can perform an unauthenticated bind that establishes anonymous authorization; a successful result in that case does not prove the user's identity."

2. **Claim:** Reject empty passwords before binding
   **Source says:** "When using name/password authentication, reject empty passwords before binding."

3. **Claim:** DNs and filters need different escaping
   **Source says:** "LDAP distinguished names and LDAP search filters require different escaping rules"

4. **Claim:** Use a library encoder, not custom escaping
   **Source says:** "Avoid custom escaping code and use a library encoder for the correct context."

5. **Claim:** ESAPI encodeForDN for DN values
   **Source says:** "provides encodeForLDAP(String) for search-filter values and encodeForDN(String) for distinguished-name values."

6. **Claim:** Authenticated access and least-privileged binding account
   **Source says:** "Require authenticated access to protected directory data and use a least-privileged binding account."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 6 were found word for word in the source.
- Not backed by a quote (judge this yourself): the test step with a comma in the username.
- Concern: whether an empty-password bind succeeds depends on the directory server's settings. The answer correctly says it "can be" an unauthenticated bind, not that it always is.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 1 and 2. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: I found claims 1 and 2 on the LDAP page, they match the answer.
```

---

## 2. cyber-railslink-001

**web_security / intermediate / code_review**  ·  checks: **OK**

Source: [Ruby on Rails Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Ruby_on_Rails_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Our Rails profile page shows:

```erb
<%= link_to "Personal Website", @user.website %>
```

Users can set `website` themselves. The team says this can't be XSS because Rails escapes output by default. Is that right?

### Answer

Not quite. Rails does escape string data shown in views, and that protects the link text and the HTML attribute. But a user-controlled link destination needs URL validation in addition to HTML escaping. If `@user.website` contains a `javascript:` URL, clicking the generated link can execute script, and `link_to` does not enforce a URL-scheme allowlist.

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

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 7 were found word for word in the source.
- Not backed by a quote (judge this yourself): the test with a `javascript:` value.
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 3 and 4. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace "andretain" with "and retain" in Claim 4.
```

---

## 3. cyber-drfperm-001

**identity_security / intermediate / uncertainty**  ·  checks: **OK**

Source: [Django REST Framework Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Django_REST_Framework_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Is this Django REST Framework view protected so that only logged-in users can read orders?

```python
class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
```

### Answer

I can't tell from this code alone. The view sets no `permission_classes`, so it uses the project default in the `REST_FRAMEWORK` settings. DRF's built-in default is `AllowAny`: unless the project changed `DEFAULT_PERMISSION_CLASSES`, everybody, including anonymous users, can access every view.

To answer, I need:
1. `REST_FRAMEWORK` in `settings.py`: is `DEFAULT_PERMISSION_CLASSES` set to something like `IsAuthenticated`? If not, change the default.
2. The ownership rule: if each order belongs to one customer, being logged in is not enough. The view must make sure each object can be accessed by the requesting user, for example with `check_object_permissions(request, obj)`. As written, the queryset is all orders.
3. `OrderSerializer`: its `Meta.fields` should be an explicit allowlist; `exclude` or `"__all__"` can expose newly added fields.

Also note that DRF has no throttling by default.

Test: call the endpoint without logging in and expect 401 or 403; log in as user A and request user B's order and expect 403 or 404.

### Claims to check against the source

1. **Claim:** Default AllowAny means everybody can access every view
   **Source says:** "Since the default is 'rest_framework.permissions.AllowAny', that means unless the default permission class is changed, everybody can access every view by default."

2. **Claim:** Change the default permission class
   **Source says:** "To stop this problem, change the default value ('rest_framework.permissions.AllowAny') of DEFAULT_PERMISSION_CLASSES."

3. **Claim:** Object-level permissions with check_object_permissions
   **Source says:** "When using object-level permissions, you should make sure that the object can be accessed by the user using the method .check_object_permissions(request, obj)."

4. **Claim:** Allowlist serializer fields
   **Source says:** "explicitly allowlist the fields in ModelSerializer.Meta.fields; avoid Meta.exclude and fields = "__all__", which can expose newly added model fields."

5. **Claim:** No throttling by default
   **Source says:** "By default, there is no throttling in place since the default class is empty."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 5 were found word for word in the source.
- Not backed by a quote (judge this yourself): the expected 401/403 responses in the test (standard DRF behavior).
- Concern: none. This is a "not enough information" example, which the dataset needs.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 1 and 3. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Clarify that AllowAny applies to views inheriting the default; individual views can override it. Require IsAuthenticated globally or on this view. For customer-specific orders, filter get_queryset() to orders the requesting user may access, protecting both list and detail endpoints. check_object_permissions() only enforces configured permission classes; it does not create an ownership rule, and generic detail views already call it. Add a test confirming user A's order list excludes user B's orders.
```

---

## 4. cyber-xxssheader-001

**web_security / beginner / explanation**  ·  checks: **OK**

Source: [HTTP Headers Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/HTTP_Headers_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

A security scanner says our site is missing `X-XSS-Protection: 1; mode=block` and recommends adding it to every response. We already send `X-Content-Type-Options: nosniff`. Should we add the header?

### Answer

No. OWASP recommends not setting `X-XSS-Protection`, or explicitly turning it off with `X-XSS-Protection: 0`.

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

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 7 were found word for word in the source.
- Not backed by a quote (judge this yourself): "treat this scanner finding as outdated advice" (a conclusion from claims 2 and 4).
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 2 and 4. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Checked OWASP's X-XSS-Protection and X-Content-Type-Options sections. Both claims match the source: omit X-XSS-Protection or set it to 0, keep nosniff, and use CSP to restrict script execution.
```

---

## 5. cyber-sri-001

**web_security / intermediate / code_review**  ·  checks: **OK**

Source: [Third Party Javascript Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

We load a vendor analytics script like this:

```html
<script src="https://analytics.vendor.example/v1.1/script.js"
        integrity="sha384-<hash of the version we reviewed>"
        crossorigin="anonymous"></script>
```

Is this a safe way to include third-party JavaScript?

### Answer

Yes, for what it is designed to do, this is the recommended pattern. Subresource Integrity (the `integrity` attribute) makes sure that only the code you reviewed is executed: if the file on the vendor's server changes, the hash no longer matches and the browser does not run it. For SRI to work, the vendor host needs CORS enabled, which is why `crossorigin` is set.

Limits to plan for:
- Monitor the vendor script for changes regularly. When the vendor updates the file, the hash stops matching, and you get code that is secure but not working.
- The protection is only as good as your review of that version: SRI guarantees you run the reviewed file, not that the file is harmless.
- Keeping hashes current is operational work. If marketing changes tags often, this can make SRI impractical, so agree on who updates hashes and when.

Test: in a test environment, change one character of the `integrity` value and confirm the browser refuses to run the script; restore it and confirm analytics works again.

### Claims to check against the source

1. **Claim:** SRI ensures only reviewed code runs
   **Source says:** "Subresource Integrity will ensure that only the code that has been reviewed is executed."

2. **Claim:** SRI needs CORS on the vendor host
   **Source says:** "It is important to know that in order for SRI to work, the vendor host needs CORS enabled."

3. **Claim:** Monitor vendor changes; secure but not working
   **Source says:** "Also it is good idea to monitor vendor JavaScript for changes in regular way. Because sometimes you can get secure but not working third-party code when the vendor decides to update it."

4. **Claim:** Operational cost can make SRI impractical
   **Source says:** "can make data layer and Subresource Integrity controls impractical."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 4 were found word for word in the source.
- Not backed by a quote (judge this yourself): "that is why `crossorigin` is set" (correct per the SRI spec, but the cheat sheet only says CORS is needed) and "SRI guarantees you run the reviewed file, not that the file is harmless" (a conclusion).
- Concern: none. This is a "secure, with limits" example.
- Suggested: **approve (5 / 4 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 1 and 3. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: change one Base64 character in the hash digest, keeping the sha384- prefix and valid syntax intact. Confirm the browser blocks the script due to a hash mismatch. Also clarify that crossorigin="anonymous" does not enable CORS on the vendor server; the server must send an appropriate Access-Control-Allow-Origin header.
```

---

## 6. cyber-dbthick-001

**network_security / intermediate / root_cause**  ·  checks: **OK**

Source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Our Windows desktop app, installed on customers' PCs, connects directly to our PostgreSQL server over the internet. The connection string, which uses the database owner account, is stored in the app's config file. What are the risks, and what should the architecture be?

### Answer

This design gives every customer direct access to the database. The desktop app runs on an untrusted system: anyone who has it can read the config file and connect with the same account, so checks done inside the app can simply be skipped. The rule is that a thick client should never connect directly to the backend database; it should go through an API that enforces access control and restrictions.

Other problems: the database accepts connections from the whole internet instead of as few hosts as possible, and the account owns the database, which can lead to privilege escalation.

Target design:
- Put an API between the app and the database. Authenticate each customer to the API and authorize every request there.
- Isolate the database and allow its port only from the API servers, using firewall rules.
- Give the API its own account with only the permissions it needs. Don't use the owner account or a built-in admin account such as `root` or `sa`.
- Configure the database to allow only encrypted connections.
- The current password has been shipped to customers, so treat it as compromised and change it.

Test: from a host outside the allowed list, confirm the database port is unreachable, and confirm the API refuses requests for another customer's data.

### Claims to check against the source

1. **Claim:** Thick clients must go through an API
   **Source says:** "When an application is running on an untrusted system (such as a thick-client), it should always connect to the backend through an API that can enforce appropriate access control and restrictions."

2. **Claim:** Never connect directly from a thick client
   **Source says:** "Direct connections should never be made from a thick client to the backend database."

3. **Claim:** Isolate the database, few hosts
   **Source says:** "The application's backend database should be isolated from other servers and only connect with as few hosts as possible."

4. **Claim:** Firewall the port to specific hosts
   **Source says:** "Restricting access to the network port to specific hosts with firewall rules."

5. **Claim:** Owner account can lead to privilege escalation
   **Source says:** "The account should not be the owner of the database as this can lead to privilege escalation vulnerabilities."

6. **Claim:** No built-in admin accounts
   **Source says:** "Do not use the built-in root, sa or SYS accounts."

7. **Claim:** Encrypted connections only
   **Source says:** "Configure the database to only allow encrypted connections."

8. **Claim:** Change passwords when compromised
   **Source says:** "Changing the passwords when staff leave, or there is reason to believe that they may have been compromised."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 8 were found word for word in the source.
- Not backed by a quote (judge this yourself): nothing important.
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 1 and 2. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified that OWASP requires thick clients on untrusted systems to access the backend through an API, never directly through the database. The proposed test checks database network restrictions and rejection of unauthorized access to another customer's data.
```

---

## 7. cyber-wif-001

**identity_security / advanced / code_review**  ·  checks: **OK**

Source: [Workload Identity Federation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Workload_Identity_Federation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

We replaced the long-lived AWS access key in GitHub Actions with OIDC federation. The IAM role's trust policy accepts tokens from GitHub's issuer with subject `repo:our-org/*`, and the role has AdministratorAccess so deployments "never fail". The old access key is still saved as a repository secret, as a fallback. Are we secure now?

### Answer

OIDC federation is the right direction because it removes the reusable cloud key from the pipeline, but this setup leaves three gaps.

1. The trust policy is too broad. `repo:our-org/*` lets any repository and any job context in the organization obtain credentials. Allow only the required repository and branches, environments or workflows, and avoid wildcards. Validating the token's issuer does not by itself authorize production access.
2. The permissions are too broad. A tightly scoped trust policy does not make up for an administrative deployment role. Grant only the operations and resources the deployment needs, with separate identities for production and non-production.
3. The static key is still there. After you verify the migration, revoke the old key and remove the pipeline copies, or they can bypass the federation restrictions.

Also remember that federation does not make a compromised job trustworthy. Keep untrusted pull request code out of jobs that can obtain production access, and allow OIDC token requests only in the jobs that need cloud access.

Test: try to assume the role from another repository and from a non-deployment branch, and confirm both are refused. Confirm the deployment job cannot touch resources outside its permissions.

### Claims to check against the source

1. **Claim:** Federation removes the reusable cloud key
   **Source says:** "It removes the need to keep a reusable cloud key in the pipeline"

2. **Claim:** Issuer validation alone is not authorization
   **Source says:** "Validating a token against the configured trusted issuer does not by itself authorize production access."

3. **Claim:** Trust scope does not compensate for an admin role
   **Source says:** "A tightly scoped trust policy does not compensate for an administrative deployment role."

4. **Claim:** Restrict branches/environments; avoid wildcards
   **Source says:** "Allow only the required branches, environments, or workflows. Avoid wildcards that admit every repository or every job context."

5. **Claim:** Separate prod and non-prod identities
   **Source says:** "Use separate identities and trust rules for production and non-production."

6. **Claim:** Revoke replaced static keys
   **Source says:** "After verifying migration, revoke the replaced static keys and remove pipeline copies so they cannot bypass the federation restrictions."

7. **Claim:** Compromised jobs stay dangerous
   **Source says:** "Federation does not make a compromised job trustworthy."

8. **Claim:** Keep untrusted PR code away
   **Source says:** "Keep untrusted pull request code out of jobs that can obtain production access"

9. **Claim:** Token requests only where needed
   **Source says:** "Enable OIDC token requests only for jobs that need cloud access."

10. **Claim:** Verify unauthorized contexts are refused
   **Source says:** "verify that unauthorized repositories, branches, and job contexts cannot obtain production credentials."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 10 were found word for word in the source.
- Not backed by a quote (judge this yourself): the reading of `repo:our-org/*` (a wildcard over every repository and job context in the org, based on GitHub's `sub` format).
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 3 and 6. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Checked the linked OWASP revision and confirmed both claims. Restricted trust does not compensate for administrator permissions, and replaced static keys must be revoked and removed after migration. The answer correctly addresses trust scope, least privilege, and compromised-job risks.
```

---

## 8. cyber-mfachange-001

**identity_security / intermediate / code_review**  ·  checks: **OK**

Source: [Multifactor Authentication Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Review two flows in our app:
1. A logged-in user can open Settings and change the phone number used for SMS login codes. The change takes effect immediately.
2. If users lose their phone, the login page offers "Answer your security question to turn off MFA".

### Answer

Both flows let an attacker get around MFA.

1. Changing the phone number. Someone with a hijacked session can replace the user's factor and lock the real user out. Treat a factor change as high-risk:
   - require reauthentication with an existing enrolled factor first;
   - don't rely only on the active session;
   - apply risk-based checks such as a new device or an unusual location;
   - notify the user out of band (email or push) whenever a factor changes.
2. Recovery with a security question. Security questions are no longer recognized as an acceptable authentication factor (NIST SP 800-63). Account recovery is just another way to authenticate, so it must be no weaker than normal login. Replace it with something stronger, such as single-use recovery codes issued at MFA setup, a second enrolled MFA method, or a support process that rigorously verifies identity. Which one fits depends on your users; there is no single best method.

Also: when the password is right but the second factor fails, notify the user, and encourage a password change if they don't recognize the attempt.

Test: with a valid session but without the current factor, try to change the phone number and confirm it is refused; confirm the security-question option is gone; confirm each recovery code works only once.

### Claims to check against the source

1. **Claim:** Reset/bypass processes can be exploited
   **Source says:** "Processes implemented to allow users to bypass or reset MFA may be exploitable by attackers."

2. **Claim:** Reauthenticate with an existing factor
   **Source says:** "Require reauthentication with an existing enrolled factor before allowing changes."

3. **Claim:** Don't rely on the active session
   **Source says:** "Do not rely solely on the active session, as it may be hijacked."

4. **Claim:** Factor replacement is high risk
   **Source says:** "Treat factor replacement as a high-risk action and apply risk-based checks (e.g., new device, unusual location)."

5. **Claim:** Out-of-band notification
   **Source says:** "Notify the user through out-of-band channels (such as email or push notification) whenever an MFA factor is changed."

6. **Claim:** Security questions not acceptable
   **Source says:** "Security questions are no longer recognized as an acceptable authentication factor"

7. **Claim:** Recovery no weaker than login
   **Source says:** "Account recovery is just an alternate way to authenticate so it should be no weaker than regular authentication."

8. **Claim:** Single-use recovery codes
   **Source says:** "Providing the user with a number of single-use recovery codes when they first setup MFA."

9. **Claim:** No single best way
   **Source says:** "There is no definitive "best way" to do this"

10. **Claim:** Notify on failed second factor
   **Source says:** "Notify the user of the failed login attempt, and encourage them to change their password if they don't recognize it."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 10 were found word for word in the source.
- Not backed by a quote (judge this yourself): nothing important.
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 2 and 7. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified both claims in OWASP: factor changes require reauthentication with an existing enrolled factor, and recovery must not be weaker than normal authentication. Also checked the guidance on security questions, single-use recovery codes, and user notifications.
```

---

## 9. cyber-k8spod-001

**linux_security / advanced / code_review**  ·  checks: **OK**

Source: [Kubernetes Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Kubernetes_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Review the security settings of this pod. It is a batch job that renders PDF reports and uploads them to an object store.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: report-worker
spec:
  containers:
    - name: worker
      image: registry.example.com/report-worker:stable
      securityContext:
        privileged: true
      volumeMounts:
        - name: host-root
          mountPath: /host
  volumes:
    - name: host-root
      hostPath:
        path: /
```

### Answer

This pod has far more privilege than a report job needs. Each container should only have the minimum privileges and capabilities required for its function.

- `privileged: true` and a `hostPath` volume that mounts the node's root filesystem are both settings that even the minimal Baseline Pod Security Standard prohibits, because they allow known privilege escalations.
- Nothing requires the container to run as non-root, to drop Linux capabilities or to block privilege escalation.

Fix: remove `privileged` and the `hostPath` volume, then aim for the Restricted profile:
- pod `securityContext`: `runAsNonRoot: true`;
- container `securityContext`: `allowPrivilegeEscalation: false`, `capabilities: {drop: ["ALL"]}`, `seccompProfile: {type: RuntimeDefault}`, and `readOnlyRootFilesystem: true` (Pod Security Standards do not enforce this last one, so check it yourself).

Enforce it at the namespace with the label `pod-security.kubernetes.io/enforce: restricted`. Use the `audit` and `warn` modes first to see which existing pods would be blocked.

Test: apply the original manifest to the enforcing namespace and confirm it is rejected; deploy the fixed pod and confirm reports are still produced.

### Claims to check against the source

1. **Claim:** Least privilege for containers
   **Source says:** "Each container should only have the minimum privileges and capabilities that allows it to perform its intended function."

2. **Claim:** Baseline prevents known privilege escalations
   **Source says:** "Baseline: Minimally restrictive policy designed for common containerized workloads while preventing known privilege escalations."

3. **Claim:** Baseline prohibits privileged containers and hostPath
   **Source says:** "prohibiting privileged containers (securityContext.privileged), hostPath volumes"

4. **Claim:** Restricted requires runAsNonRoot
   **Source says:** "Restricted: In addition to Baseline restrictions, it requires non-root execution (runAsNonRoot: true)."

5. **Claim:** Restricted: no privilege escalation, seccomp, drop ALL
   **Source says:** "it also requires disabling privilege escalation (allowPrivilegeEscalation: false), a RuntimeDefault or Localhost seccomp profile, and dropping ALL capabilities; only NET_BIND_SERVICE may be added back."

6. **Claim:** readOnlyRootFilesystem
   **Source says:** "Set readOnlyRootFilesystem: true in each container's securityContext to prevent writes to its root filesystem."

7. **Claim:** PSS does not enforce readOnlyRootFilesystem
   **Source says:** "Pod Security Standards do not enforce this setting"

8. **Claim:** Namespace enforce label
   **Source says:** "pod-security.kubernetes.io/enforce: restricted"

9. **Claim:** audit/warn before enforce
   **Source says:** "audit and warn modes can be utilized to determine if a particular Pod Security Standard would normally prevent the deployment of a pod when set to enforce mode."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 9 were found word for word in the source.
- Not backed by a quote (judge this yourself): the YAML spelling of the fixed settings (standard Kubernetes field names).
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 3 and 5. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified the Baseline and Restricted requirements in OWASP. Privileged containers and hostPath volumes are prohibited, and the proposed Restricted settings are correct. Confirmed that readOnlyRootFilesystem is additional hardening rather than a Pod Security Standards requirement.
```

---

## 10. cyber-cmdarg-001

**secure_coding / intermediate / patch_validation**  ·  checks: **OK**

Source: [OS Command Injection Defense Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

To fix command injection on our network-check page, we changed

```php
system("ping -c 1 " . $_GET['host']);
```

to

```php
system("ping -c 1 " . escapeshellarg($_GET['host']));
```

Is the fix complete?

### Answer

It fixes the most dangerous part, but it is not complete. `escapeshellarg()` wraps the value in single quotes, so shell characters such as `&` or `;` can no longer chain a second command. But an attacker can still pass a single argument to the command: a value that starts with `-` is read by `ping` as an option, not as a host name. This is argument injection, and depending on the command its impact can range from information disclosure to remote code execution.

Better options, in order:
1. Avoid the OS command. If a library function can do the check, use it; library functions can't be manipulated into doing other tasks.
2. If you must call `ping`, validate the argument with an allowlist: only the characters a host name or IP address needs, a maximum length, and no leading `-`. Where the command supports it, use `--` to end option parsing.
3. Run the feature with the lowest privileges it needs.

Test: call the page with a normal host name, with a value containing `&` or `;`, and with a value starting with `-`. Only the first should run `ping`; the others should be rejected by validation.

### Claims to check against the source

1. **Claim:** escapeshellarg wraps input in single quotes
   **Source says:** "The escapeshellarg() surrounds the user input in single quotes"

2. **Claim:** A single argument can still be passed
   **Source says:** "Even though escapeshellarg() prevents OS Command Injection, an attacker can still pass a single argument to the command."

3. **Claim:** Command injection is also argument injection
   **Source says:** "Every OS Command Injection is also an Argument Injection."

4. **Claim:** Impact range
   **Source says:** "Depending upon the system command used, the impact of an Argument injection attack can range from Information Disclosure to critical Remote Code Execution."

5. **Claim:** Avoid OS commands
   **Source says:** "The primary defense is to avoid calling OS commands directly."

6. **Claim:** Library functions cannot be repurposed
   **Source says:** "Built-in library functions are a very good alternative to OS Commands, as they cannot be manipulated to perform tasks other than those it is intended to do."

7. **Claim:** Allowlist characters and maximum length
   **Source says:** "Where a list of good, allowed characters and the maximum length of the string are defined."

8. **Claim:** Use -- where supported
   **Source says:** "For commands that support it, use -- to end option parsing."

9. **Claim:** Lowest privileges
   **Source says:** "Applications should run using the lowest privileges that are required to accomplish the necessary tasks."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 9 were found word for word in the source.
- Not backed by a quote (judge this yourself): "a value that starts with `-` is read by `ping` as an option" (the cheat sheet shows the same thing with `curl --help`).
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 2 and 5. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace the claim that library functions cannot be manipulated with advice to use an API that avoids shell execution while still validating inputs and permitted destinations. If ping is necessary, use proc_open() with an argument array and a fixed executable path. Keep hostname/IP validation, reject leading hyphens, and use -- where supported. Bypassing the shell does not prevent option injection.
```

---

## 11. cyber-sqlorder-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [SQL Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Is this function safe from SQL injection? `sort` comes from the query string (`?sort=asc`).

```python
def list_products(cur, category, sort):
    sql = f"SELECT id, name, price FROM products WHERE category = %s ORDER BY price {sort}"
    cur.execute(sql, (category,))
    return cur.fetchall()
```

### Answer

Only partly. `category` is passed as a bound parameter, which is the right defense for data values. But `sort` is pasted into the SQL text before the query is sent, so whatever the user puts there becomes part of the query's syntax. That part is injectable.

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

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 6 were found word for word in the source.
- Not backed by a quote (judge this yourself): the Python fix code.
- Concern: none. This is a "partly safe" example.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 3 and 4. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified that parameters bind data values, not SQL keywords. The original sort interpolation is injectable; mapping asc/desc to fixed ASC/DESC literals and rejecting other inputs fixes it while keeping category bound.
```

---

## 12. cyber-csprng-001

**cryptography / beginner / code_review**  ·  checks: **OK**

Source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Code review question. Our password reset token is created like this:

```python
import secrets
token = secrets.token_urlsafe(32)
```

A teammate wants to switch to `str(uuid.uuid1())` because UUIDs are "guaranteed unique". Which should we keep?

### Answer

Keep `secrets.token_urlsafe(32)`. Password reset tokens must be impossible for an attacker to guess or predict, so they need a cryptographically secure random generator (CSPRNG). In Python that is the `secrets` module; the ordinary `random` module is not safe for this. For the step of generating the token, the current code is fine.

Don't switch to `uuid1()`. Version 1 UUIDs are made from a high-precision timestamp and the MAC address of the machine that generated them, so they are not random. Version 4 UUIDs are random, but whether a CSPRNG is used depends on the implementation, so don't rely on them for security tokens unless you know they are generated securely in your language.

This review covers only randomness. Whether the token expires, can be used only once and is stored safely are separate checks that I can't judge from this snippet.

Test: add a code-review rule or linter check that flags `random` and `uuid1` in security-sensitive code such as token, key and session-ID generation.

### Claims to check against the source

1. **Claim:** Reset tokens need secure randomness
   **Source says:** "Random numbers (or strings) are needed for various security critical functionality, such as generating encryption keys, IVs, session IDs, CSRF tokens or password reset tokens."

2. **Claim:** Must not be guessable
   **Source says:** "As such, it is important that these are generated securely, and that it is not possible for an attacker to guess and predict them."

3. **Claim:** PRNGs must not be used for security
   **Source says:** "However, they must not be used for anything security critical, as it is often possible for attackers to guess or predict the output."

4. **Claim:** Python: random() unsafe, secrets safe
   **Source says:** "| Python | random() | secrets() |"

5. **Claim:** UUID v1 is not random
   **Source says:** "version 1 UUIDs are comprised of a high precision timestamp and the MAC address of the system that generated them, so are not random"

6. **Claim:** UUID v4 depends on implementation
   **Source says:** "Type 4 UUIDs are randomly generated, although whether this is done using a CSPRNG will depend on the implementation."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 6 were found word for word in the source.
- Not backed by a quote (judge this yourself): "`token_urlsafe(32)`" details and the linter advice.
- Concern: none. This is a "secure as written" example.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 3 and 5. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep the recommendation to use secrets.token_urlsafe(32). Replace "impossible to guess" with "computationally infeasible to guess." Explain that UUID v1 combines a timestamp, clock sequence, and node identifier, usually a MAC address but potentially a random fallback. Clarify that Python's uuid4() uses cryptographically secure randomness, while UUID implementations in other languages must be checked.
```

---

## 13. cyber-ctoolchain-001

**vulnerability_analysis / advanced / uncertainty**  ·  checks: **OK**

Source: [C-Based Toolchain Hardening Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

A static analyzer reports a stack buffer overflow in our C config parser: a field from the config file is copied into `char name[64]` with `strcpy`. Our release build uses `-O2 -fstack-protector-strong -D_FORTIFY_SOURCE=2 -fPIE -pie -Wl,-z,relro -Wl,-z,now`. A colleague says these flags make the bug harmless, so the fix can wait. Do you agree?

### Answer

No. The flags are worth having, but they detect or reduce some exploitation; they do not remove the bug, and from the flags alone I can't tell how much they help in this case.

- `-fstack-protector-strong` adds a canary that is checked when the function returns. It detects linear overflows that reach the return address, but not overwrites of other local variables.
- `_FORTIFY_SOURCE=2` checks buffer bounds in C library string and memory functions, but it cannot check buffers whose size the compiler cannot determine. Whether it covers this `strcpy` depends on the code.
- PIE enables full ASLR but does not prevent address leaks. Full RELRO makes the relocation tables and the GOT read-only.

A secure toolchain is not a silver bullet: it complements secure coding, static and dynamic analysis, and negative tests.

So fix the code: check the field's length against the buffer size before copying, and reject over-long values.

Verify the fix:
- add a negative test with an over-long field and run it in a test build with `-fsanitize=address,undefined`;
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

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 8 were found word for word in the source.
- Not backed by a quote (judge this yourself): the fix ("check the length and reject over-long values").
- Concern: accuracy nuance. Here `name` is a fixed-size local array, so the compiler knows its size, and `_FORTIFY_SOURCE=2` will most likely turn this overflow into a program abort. That is still a crash (denial of service) and still a bug, so the conclusion holds, but the answer only says "depends on the code". Consider `fix` and ask me to add that sentence.
- Suggested: **fix, or approve (4 / 5 / 4)**
- Your 2-minute spot-check: open the source and confirm claims 1 and 2. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Clarify that with -O2 and _FORTIFY_SOURCE=2 on a supported GCC/glibc build, a direct strcpy into visible char name[64] will normally receive a bounds check and abort on oversized input. This can still cause denial of service and does not fix the bug. Explain that stack protection detects canary corruption, not every local-variable overwrite. Make the fix explicitly reject field lengths >= sizeof(name), leaving room for the terminating NUL, and test 63-, 64-, and 65-byte fields.
```

---

## 14. cyber-vpatch-001

**incident_response / intermediate / explanation**  ·  checks: **OK**

Source: [Virtual Patching Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Virtual_Patching_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

A pentest found SQL injection in the `reqID` parameter of a third-party web app that we can't modify, and the vendor fix is three weeks away. Our team added a WAF rule that blocks the exact test string from the pentest report and closed the ticket. Is that an adequate response?

### Answer

It is a reasonable first step, but not an adequate response, and closing the ticket is premature.

A virtual patch is an enforcement layer that blocks attempts against a known vulnerability without changing the vulnerable code. It buys time until the real fix, which fits your case: third-party code you can't modify. But:

1. Blocking the exact string from the report is an exploit-specific virtual patch. It may give some immediate protection, but its long-term value is low, because variations are not covered.
2. For a single known location like this, prefer a positive (allowlist) rule: describe what valid input looks like, for example exactly one `reqID` parameter that contains only integers, and deny everything else.
3. A virtual patch does not remove the vulnerability. Keep the vendor fix tracked in your normal patch process, record the rule ID in the ticket, and re-assess later when the rule can be removed.

Rollout: run the rule in log-only mode first to catch false positives, then switch to blocking, and ask the pentest team for a retest. If the retest gets around the rule, go back to the analysis phase.

### Claims to check against the source

1. **Claim:** Definition of a virtual patch
   **Source says:** "A security policy enforcement layer that detects and blocks matching exploitation attempts against a known vulnerability without changing the vulnerable code."

2. **Claim:** It does not remove the vulnerability
   **Source says:** "It does not remove the underlying vulnerability."

3. **Claim:** Third-party software is a reason for virtual patching
   **Source says:** "Third-party Software - Code can not be modified by the user."

4. **Claim:** Avoid exploit-specific patches
   **Source says:** "You want to resist the urge to take the easy road and quickly create an exploit-specific virtual patch."

5. **Claim:** Low long-term value
   **Source says:** "While it may provide some immediate protection, its long term value is significantly decreased."

6. **Claim:** Positive model describes valid input
   **Source says:** "The model specifies the characteristics of valid input (character set, length, etc"

7. **Claim:** Positive model for a specific location
   **Source says:** "a positive security model can be selectively employed when a vulnerability alert identifies a specific location with a problem."

8. **Claim:** Example allowlist checks
   **Source says:** "Verify reqID's payload only contains integers"

9. **Claim:** Log-only first
   **Source says:** "Implement virtual patches initially in a "Log Only" configuration to ensure that you do not block any normal user traffic (false positives)."

10. **Claim:** Retest; back to analysis on evasion
   **Source says:** "If retesting fails due to evasions, then you must go back to the Analysis phase to identify how to better fix the issue."

11. **Claim:** Log rule IDs
   **Source says:** "Make sure to properly log the virtual patch rule ID values."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 11 were found word for word in the source.
- Not backed by a quote (judge this yourself): "variations are not covered" (the source says evasions are more likely with block lists).
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 4 and 6. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified OWASP's guidance against exploit-specific virtual patches and in favor of allowlisting valid input. Confirmed the recommendations for log-only testing, retesting, tracking rule IDs, and keeping the underlying vulnerability open until the permanent fix is verified.
```

---

## 15. cyber-modelfile-001

**ai_security / intermediate / explanation**  ·  checks: **OK**

Source: [Secure AI Model Ops Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_AI_Model_Ops_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

For our fine-tuning project, a teammate found a checkpoint `model.pkl` posted on a public forum. They want to load it with `pickle.load()` on our shared training server, which also holds our cloud credentials. Any concerns?

### Answer

Yes. A model file can carry code: a `.pt` or `.pkl` file embedded with malware can execute during deserialization. Loading an unknown file from a forum on a server that holds cloud credentials puts both the server and the credentials at risk.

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

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 8 were found word for word in the source.
- Not backed by a quote (judge this yourself): the advice to evaluate the file only in an isolated environment.
- Concern: possible addition: weights-only formats (for example safetensors) avoid running code on load. The cheat sheet does not mention them, so I left them out. Optional.
- Suggested: **approve (5 / 5 / 4)**
- Your 2-minute spot-check: open the source and confirm claims 1 and 3. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Checked both OWASP claims and Python's pickle warning. The answer correctly identifies the code-execution risk and recommends verifying provenance and isolating untrusted models from credentials and shared infrastructure.
```

---

## 16. cyber-pqc-001

**cryptography / advanced / explanation**  ·  checks: **OK**

Source: [Post Quantum Cryptography Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Our CTO read about quantum computers and proposes two things: (1) replace AES-128 in our database encryption with a post-quantum algorithm right away, and (2) enable hybrid post-quantum TLS so that "our certificates are quantum-safe". What should we actually prioritize?

### Answer

Both ideas aim at the wrong target.

AES is not the main risk. A sufficiently powerful quantum computer threatens public-key cryptography (RSA, Diffie-Hellman and elliptic curves), which is used for key exchange, public-key encryption and signatures. AES-128 remains permitted; if you change it anyway, prefer AES-256 for extra margin, with a secure mode. Do check how the database's encryption keys are protected, though: if they are wrapped with RSA or elliptic-curve keys, that part needs migration.

Hybrid TLS protects the key exchange, not the certificates. A classical + PQC hybrid exchange (such as X25519MLKEM768) helps protect session confidentiality, but it does not make classical certificate signatures quantum-resistant. Signatures need a separate migration, coordinated between signers and verifiers.

What to do first:
1. Build a cryptographic inventory with one entry per use of cryptography, including dependencies managed by providers.
2. Prioritize long-lived confidentiality: exposed connections and stored data whose keys depend on RSA or elliptic curves. Updating encryption later cannot protect copies an adversary has already collected.
3. Pilot hybrid key exchange through supported libraries instead of building your own combination.

### Claims to check against the source

1. **Claim:** What quantum computers threaten
   **Source says:** "A sufficiently powerful quantum computer could break RSA, Diffie-Hellman, and elliptic curve cryptography, affecting public-key encryption, key exchange, and digital signatures."

2. **Claim:** AES-128 remains permitted
   **Source says:** "AES-128 remains permitted"

3. **Claim:** Prefer AES-256 for margin
   **Source says:** "Prefer AES-256 for additional quantum security margin"

4. **Claim:** Check public-key protection of data keys
   **Source says:** "Check the public-key protection of encryption keys"

5. **Claim:** Hybrid TLS does not fix certificate signatures
   **Source says:** "a hybrid TLS key exchange does not make classical certificate signatures quantum-resistant."

6. **Claim:** Hybrid exchange example
   **Source says:** "Pilot a supported classical + PQC hybrid exchange, such as X25519MLKEM768"

7. **Claim:** Separate signature migration
   **Source says:** "Plan a separate migration using a supported signature format and verifier"

8. **Claim:** Cryptographic inventory
   **Source says:** "Create a cryptographic inventory with one entry per use of cryptography."

9. **Claim:** Include provider-managed dependencies
   **Source says:** "Include dependencies managed by your platform or service provider, not just direct calls in application code."

10. **Claim:** Harvest-now risk
   **Source says:** "Updating encryption later cannot protect copies an adversary has already collected."

11. **Claim:** Don't build your own hybrid
   **Source says:** "Use the protocol's implementation rather than constructing your own combination."

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 11 were found word for word in the source.
- Not backed by a quote (judge this yourself): nothing important.
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 2 and 5. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified both claims in OWASP. The answer correctly separates key exchange from certificate authentication and prioritizes cryptographic inventory, long-lived confidentiality, and supported migration paths.
```

---

## 17. cyber-segment-001

**network_security / beginner / explanation**  ·  checks: **OK**

Source: [Network Segmentation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Network_Segmentation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Service B (an analytics app) needs order totals from Service A. The quickest option is a firewall rule that lets Service B's application servers connect directly to Service A's PostgreSQL database in the backend zone. A colleague says that's fine because it's all internal network. Should we approve the rule?

### Answer

No. In a segmented architecture with frontend, middleware and backend zones, access from the middleware segment to the backend segment of another service is prohibited: a service must not reach a foreign database by bypassing that service's application server.

"Internal" does not mean trusted. Segmentation is a core part of defense in depth: it slows an attacker who has compromised one server in the organization, so that a compromise in one place does not lead straight to the database. With this rule, a compromise of Service B would give direct access to Service A's data, and Service A would lose control over who reads its data and how.

Instead:
- Have Service A provide the order totals through its own application, for example an API, and let Service B call that API. Service A can then decide what B is allowed to see.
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

### Claude's pre-check (a suggestion, not your decision)

- Quotes: all 6 were found word for word in the source.
- Not backed by a quote (judge this yourself): "Service A can then decide what B is allowed to see" (a conclusion from claim 1).
- Concern: none.
- Suggested: **approve (5 / 5 / 5)**
- Your 2-minute spot-check: open the source and confirm claims 1 and 4. If they match and nothing above bothers you, type your decision below.

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace the claim that compromising Service B automatically gives access to Service A's data with: “This rule gives a compromised Service B direct network access to Service A's database, bypassing A's application controls. Actual data access still depends on database authentication and permissions, or exploitable vulnerabilities.” Keep the recommendation to use an authenticated API with narrowly scoped authorization.
```
