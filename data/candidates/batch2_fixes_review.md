# Review sheet: batch2_fixes.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## 1. cyber-railslink-001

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

### Claude's notes (a suggestion, not your decision)

- What changed since your `fix` note: nothing. Your note asked to change "andretain" to "and retain" in claim 4, but the stored quote already reads "and retain" (checked in the data and in the source). The typo was not in the data, so the draft is unchanged.
- Quotes: all 7 were found word for word in the source.
- Not backed by a quote (judge this yourself): the test with a `javascript:` value.
- Concern: none.
- Your 2-minute spot-check: open the source and confirm claims 2 and 4. Then read the changed part and decide.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified that OWASP requires URL validation alongside HTML escaping and confirms link_to does not enforce a URL-scheme allowlist. “And retain” is already correct. The proposed test appropriately checks that validation rejects javascript: URLs and accepts HTTPS URLs.
```

---

## 2. cyber-sri-001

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

Yes, for what it is designed to do, this is the recommended pattern. Subresource Integrity (the `integrity` attribute) makes sure that only the code you reviewed is executed: if the file on the vendor's server changes, the hash no longer matches and the browser blocks the script.

For SRI to work, the vendor host needs CORS enabled. `crossorigin="anonymous"` does not enable CORS on the vendor's server; it only makes the browser send a CORS request without credentials. The vendor's server must answer with a suitable `Access-Control-Allow-Origin` header, or the script will not load.

Limits to plan for:
- Monitor the vendor script for changes regularly. When the vendor updates the file, the hash stops matching, and you get code that is secure but not working.
- SRI guarantees you run the reviewed file, not that the file is harmless.
- Keeping hashes current is operational work. If marketing changes tags often, this can make SRI impractical, so agree on who updates hashes and when.

Test: in a test environment, change one Base64 character of the hash digest, keeping the `sha384-` prefix and valid syntax, and confirm the browser blocks the script because of a hash mismatch; restore the value and confirm analytics works again. Don't test by breaking the prefix: browsers ignore integrity entries with an algorithm they don't recognize, and with no usable entry they run the script unchecked.

### Claims to check against the source

1. **Claim:** SRI ensures only reviewed code runs
   **Source says:** "Subresource Integrity will ensure that only the code that has been reviewed is executed."

2. **Claim:** SRI needs CORS on the vendor host
   **Source says:** "It is important to know that in order for SRI to work, the vendor host needs CORS enabled."

3. **Claim:** Monitor vendor changes; secure but not working
   **Source says:** "Also it is good idea to monitor vendor JavaScript for changes in regular way. Because sometimes you can get secure but not working third-party code when the vendor decides to update it."

4. **Claim:** Operational cost can make SRI impractical
   **Source says:** "can make data layer and Subresource Integrity controls impractical."

### Claude's notes (a suggestion, not your decision)

- What changed since your `fix` note: the test now changes one Base64 character of the digest and keeps the `sha384-` prefix (your note). New paragraph: `crossorigin="anonymous"` does not enable CORS on the vendor server; the server must send `Access-Control-Allow-Origin` (your note). Added why not to break the prefix.
- Quotes: all 4 were found word for word in the source.
- Not backed by a quote (judge this yourself): the Access-Control-Allow-Origin sentence, the test details, and "browsers ignore integrity entries with an algorithm they don't recognize". These come from the W3C SRI and Fetch specs, not the OWASP page.
- Concern: none.
- Your 2-minute spot-check: open the source and confirm claims 1 and 2. Then read the changed part and decide.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified the OWASP claims and SRI processing rules. The revision correctly distinguishes browser CORS settings from server permission and tests a hash mismatch without invalidating the integrity metadata.
```

---

## 3. cyber-cmdarg-001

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
1. Avoid the OS command where you can: use a library or API that does the check without starting a shell, and still validate the input and which destinations are allowed.
2. If you must run `ping`, skip the shell. In PHP 7.4+, pass `proc_open()` an argument array with a fixed executable path, for example `['/usr/bin/ping', '-c', '1', '--', $host]`. Bypassing the shell stops command chaining but does not stop option injection, so keep validating: only the characters a host name or IP address needs, a maximum length, no leading `-`, and `--` to end option parsing where the command supports it.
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

6. **Claim:** Use mechanisms that separate data from the command
   **Source says:** "If available, use structured mechanisms that automatically enforce the separation between data and command."

7. **Claim:** Use a fixed executable path
   **Source says:** "use a fixed, fully qualified executable path"

8. **Claim:** Separating arguments does not replace validating them
   **Source says:** "Argument separation does not replace argument validation."

9. **Claim:** Validate options and permitted destinations
   **Source says:** "Validate each value against the called program's allowed options and operands, such as permitted paths or destinations."

10. **Claim:** Allowlist characters and maximum length
   **Source says:** "Where a list of good, allowed characters and the maximum length of the string are defined."

11. **Claim:** Use -- where supported
   **Source says:** "For commands that support it, use -- to end option parsing."

12. **Claim:** Lowest privileges
   **Source says:** "Applications should run using the lowest privileges that are required to accomplish the necessary tasks."

### Claude's notes (a suggestion, not your decision)

- What changed since your `fix` note: removed "library functions can't be manipulated" (and its quote). Option 1 now says to use an API without a shell and still validate input and allowed destinations. Option 2 now uses `proc_open()` with an argument array and a fixed path, and says that bypassing the shell does not stop option injection (your note). Added 4 new source quotes (claims 6 to 9).
- Quotes: all 12 were found word for word in the source.
- Not backed by a quote (judge this yourself): "In PHP 7.4+, `proc_open()` takes an argument array" (from the PHP manual, not OWASP). The example path `/usr/bin/ping` differs between systems (macOS uses `/sbin/ping`).
- Concern: none.
- Your 2-minute spot-check: open the source and confirm claims 6 and 8. Then read the changed part and decide.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified the OWASP claims and PHP documentation. The revision correctly separates shell injection from option injection and retains input validation, destination restrictions, and least privilege. The executable path must match the deployment system.
```

---

## 4. cyber-csprng-001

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

Keep `secrets.token_urlsafe(32)`. Password reset tokens must be computationally infeasible for an attacker to guess or predict, so they need a cryptographically secure random generator (CSPRNG). In Python that is the `secrets` module; the ordinary `random` module is not safe for this. For the step of generating the token, the current code is fine.

Don't switch to `uuid1()`. A version 1 UUID combines a timestamp, a clock sequence and a node identifier, which is usually the machine's MAC address but can be a random fallback value. It is built to be unique, not unpredictable, so it is not random.

Version 4 UUIDs are random. Python's `uuid4()` uses cryptographically secure randomness (`os.urandom`), but UUID implementations in other languages differ, so check the implementation before relying on one for security tokens. Here `secrets` is still the clearer choice, because it is made for tokens.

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

### Claude's notes (a suggestion, not your decision)

- What changed since your `fix` note: "impossible to guess" is now "computationally infeasible to guess". UUID v1 is now described as timestamp + clock sequence + node identifier (usually the MAC address, possibly a random fallback). Added that Python's `uuid4()` uses `os.urandom` and that other languages must be checked (your note).
- Quotes: all 6 were found word for word in the source.
- Not backed by a quote (judge this yourself): the clock sequence and random-fallback detail (RFC 9562 and Python's own `uuid1` docstring), and "`uuid4()` uses `os.urandom`" (I read the CPython 3.14 source on this Mac to confirm it). The OWASP quote only says "timestamp and MAC address".
- Concern: none.
- Your 2-minute spot-check: open the source and confirm claims 2 and 5. Then read the changed part and decide.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified OWASP, Python documentation, and CPython's uuid4 implementation. The revised answer correctly distinguishes uniqueness from unpredictability, explains UUID1's components, and recommends secrets for reset-token generation while leaving token lifecycle checks separate.
```

---

## 5. cyber-ctoolchain-001

**vulnerability_analysis / advanced / uncertainty**  ·  checks: **OK**

Source: [C-Based Toolchain Hardening Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/C-Based_Toolchain_Hardening_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

A static analyzer reports a stack buffer overflow in our C config parser: a field from the config file is copied into `char name[64]` with `strcpy`. Our release build uses `-O2 -fstack-protector-strong -D_FORTIFY_SOURCE=2 -fPIE -pie -Wl,-z,relro -Wl,-z,now`. A colleague says these flags make the bug harmless, so the fix can wait. Do you agree?

### Answer

No. The flags are worth having, but they make the bug harder to exploit; they do not remove it.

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

### Claude's notes (a suggestion, not your decision)

- What changed since your `fix` note: now says that with `-O2` + `_FORTIFY_SOURCE=2` this direct `strcpy` into `name[64]` normally gets a bounds check and aborts: a crash (DoS), still a bug. The stack protector now "detects overflows that corrupt the canary". The fix rejects lengths `>= sizeof(name)`, and the test uses 63, 64 and 65 bytes (your note).
- Quotes: all 8 were found word for word in the source.
- Not backed by a quote (judge this yourself): the "normally aborts" behavior for this case (GCC/glibc `__strcpy_chk`; the OWASP page only gives the general rule in claim 2), and the 63/64/65 test.
- Concern: none.
- Your 2-minute spot-check: open the source and confirm claims 1 and 2. Then read the changed part and decide.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Verified OWASP and glibc documentation. The revision correctly explains that FORTIFY may turn the overflow into an abort without removing the bug, limits canary protection to detected corruption, and tests the correct buffer boundaries.
```

---

## 6. cyber-segment-001

**network_security / beginner / explanation**  ·  checks: **OK**

Source: [Network Segmentation Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Network_Segmentation_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

### Question

Service B (an analytics app) needs order totals from Service A. The quickest option is a firewall rule that lets Service B's application servers connect directly to Service A's PostgreSQL database in the backend zone. A colleague says that's fine because it's all internal network. Should we approve the rule?

### Answer

No. In a segmented architecture with frontend, middleware and backend zones, access from the middleware segment to the backend segment of another service is prohibited: a service must not reach a foreign database by bypassing that service's application server.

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

### Claude's notes (a suggestion, not your decision)

- What changed since your `fix` note: your replacement sentence is used word for word: "This rule gives a compromised Service B direct network access to Service A's database, bypassing A's application controls. Actual data access still depends on database authentication and permissions, or exploitable vulnerabilities." The API is now "authenticated, with narrowly scoped authorization".
- Quotes: all 6 were found word for word in the source.
- Not backed by a quote (judge this yourself): your replacement sentence (your own words; the source supports the direction) and "Service A can then decide what B is allowed to see".
- Concern: none.
- Your 2-minute spot-check: open the source and confirm claims 1 and 4. Then read the changed part and decide.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Checked the revision against the previously verified OWASP source. It correctly distinguishes database connectivity from permission to read data and recommends an authenticated API with narrowly scoped authorization.
```
