# Review sheet: batch7_owasp_gaps_fixes_r2.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 7, revision 2, 2026-12-02)

- **Revision requested by Yassin Lahssini** (editing request pasted in chat; copy `batch7_edit_request_2026-12-02_r2.md`) for original rows 5, 6, 7, 8, 11, 14, 18 and 19, each from revision 1, matched by example ID. Each is an **AI-generated draft (Claude), pending your review**.
- You can fill these boxes here or in the one form for all 14 pending rows, `batch7_review_form_2026-12-02.md`.
- **Checker (`candidates.py check`):** 0 FAIL, 6 FLAG, all "same document as ... (same split group)". Quotes: 43 word for word, 4 after normalization (links, backticks or quote marks), 0 missing. 4 quotes added (all word for word), 1 removed (row 5, key-encryption key). Answers 228 to 250 words.
- **Labels unchanged** from revision 1. **Held-out:** no shared document or leakage key; highest similarity to the 64 held-out questions 0.04.
- **Tests in the answers are proposed.** Claude did not run any of them. Links you gave are listed per row; Claude did not check them word for word.

## 1. cyber-ecbcolumn-001

**cryptography / beginner / code_review**  ·  checks: **FLAG**

Source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-csprng-001 (same split group)


- Row 5 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Row 5 · `cyber-ecbcolumn-001` · insecure. Fix the backup test. A backup taken before migration can still contain the old key in `settings`; changing the live database cannot change that backup. Test that a new, post-migration backup contains no usable plaintext key. Separately, verify that a retained legacy backup can be restored through the authorized recovery process and explain how it stays protected until expiry. Keep the per-key GCM nonce requirement. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html)
- What changed: Backup handling rewritten: a backup taken before the migration still holds the old key in `settings`, and changing the live database cannot change it. The answer now says how a retained legacy backup stays protected until it expires (kept only until it expires, in encrypted storage whose key is held elsewhere, restorable only by the recovery role, every restore logged). The test now checks that a new post-migration backup holds no usable plaintext key and, separately, restores a retained legacy backup through the authorized recovery process. Per-key GCM nonce requirement kept. Two quotes added (old keys kept for old backups; IV uniqueness under a shared key); the key-encryption-key quote removed with the KEK option, to stay within 250 words.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).
- Quote added: "Note that old keys should generally be stored for a certain period after they have been retired, in case old backups of copies of the data need to be decrypted." (word for word in the pinned page).
- Quote added: "Enforce the mode's limits on message size, encryption operations, and initialization vector (IV) uniqueness across all instances sharing the key." (word for word in the pinned page).
- Quote removed: "The Key Encryption Key (KEK) is used to encrypt the DEK."
- Links you gave (not checked word for word by Claude): [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

No, two parts of this weaken the protection. First, the mode: the Cryptographic Storage cheat sheet says ECB should not be used outside of very specific circumstances. ECB turns identical blocks into identical ciphertext, so equal ID numbers produce equal stored values, and nothing detects tampering. The guide says authenticated modes should always be used where available, with GCM and CCM as a first preference. Second, the key sits in the same database as the data. Someone who can read only the customer table gets ciphertext, but anyone who can also read the `settings` row, for example through SQL injection, or who obtains a full database backup, gets the key and the data together. The guide says keys should be stored in a separate location from encrypted data.

Fix it:
- Switch to AES-GCM through your library's authenticated-encryption API, with a nonce that is unique for each encryption under the same key, stored next to its ciphertext.
- Move the key to a key vault or HSM, or at least wrap it with a key-encryption key kept on another system.
- Re-encrypt existing rows. Before destroying the old key, account for backups that must remain restorable: keep that key protected until they expire, or re-encrypt them too.

Test: encrypt the same ID twice and confirm the stored values differ; change one byte of a stored value and confirm decryption fails; confirm neither the application's database account nor a restored backup yields a usable key.

</details>

### Question

We encrypt customers' national ID numbers before saving them:

```java
Cipher c = Cipher.getInstance("AES/ECB/PKCS5Padding");
c.init(Cipher.ENCRYPT_MODE, key);
byte[] stored = c.doFinal(nationalId.getBytes(UTF_8));
```

The 256-bit AES key is loaded from a `settings` row in the same database as the customer table. Is this a safe way to store these numbers?

### Answer

No, two parts weaken the protection. First, the Cryptographic Storage cheat sheet says ECB should not be used outside of very specific circumstances. ECB turns identical blocks into identical ciphertext, so equal ID numbers produce equal stored values, and nothing detects tampering. It says authenticated modes should always be used where available, with GCM and CCM as a first preference. Second, the key sits in the same database as the data, so anyone who can also read `settings`, for example through SQL injection, or who obtains a database backup, gets both. The guide says keys should be stored in a separate location from encrypted data.

Fix it:
- Use AES-GCM through your library's authenticated-encryption API, with a nonce unique for each encryption under the same key, stored with its ciphertext.
- Move the key to a vault or HSM, re-encrypt existing rows, and delete it from `settings`.
- Backups taken before the migration still hold the old key in `settings`; changing the live database cannot change them. The guide says to keep old keys for a period for such backups. Keep each backup only until it expires, in encrypted storage whose key is held elsewhere, restorable only by the recovery role, with every restore logged.

Test: encrypt the same ID twice and confirm the stored values differ; change one byte of a stored value and confirm decryption fails; confirm a new post-migration backup contains no usable plaintext key. Separately, restore a retained legacy backup through the authorized recovery process.

### Claims to check against the source

1. **Claim:** Avoid ECB
   **Source says:** "ECB should not be used outside of very specific circumstances."

2. **Claim:** Use authenticated modes
   **Source says:** "Where available, authenticated modes should always be used."

3. **Claim:** GCM and CCM first
   **Source says:** "The most commonly used authenticated modes are GCM and CCM, which should be used as a first preference."

4. **Claim:** Keep keys apart from data
   **Source says:** "Where possible, encryption keys should be stored in a separate location from encrypted data."

5. **Claim:** Why separation matters
   **Source says:** "This means that if an attacker only has access to one of these (for example through directory traversal or SQL injection), they cannot access both the keys and the data."

6. **Claim:** Old keys kept for old backups
   **Source says:** "Note that old keys should generally be stored for a certain period after they have been retired, in case old backups of copies of the data need to be decrypted."

7. **Claim:** IV uniqueness under a shared key
   **Source says:** "Enforce the mode's limits on message size, encryption operations, and initialization vector (IV) uniqueness across all instances sharing the key."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer requires nonce uniqueness per key and tests new backups separately from authorized recovery of legacy backups.
```

---

## 2. cyber-kmsenvelope-001

**cryptography / intermediate / explanation**  ·  checks: **FLAG**

Source: [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-keymgmt-001 (same split group)


- Row 6 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Row 6 · `cyber-kmsenvelope-001` · secure for the stated controls. Say that the two administrators have no direct decrypt permission under the current policy. Since they can change that policy, a denied decrypt request today cannot establish that they could never grant themselves access. If the scenario requires that stronger guarantee, state the independent restriction that enforces it. Otherwise, keep the narrower claim and test. [AWS KMS default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html)
- What changed: The question now says the policy gives the administrators no decrypt permission (instead of "cannot decrypt"). The answer says they have no direct decrypt permission under the current policy, and that because they can change the policy, a denied decrypt today does not show they could never grant themselves access; the stronger guarantee would need a restriction they cannot change, which the scenario does not include. Narrower claim and its test kept, now worded "denied under the current policy"; an alert on key-policy changes and its test added. One quote added (accountability for everyone who can access or control keys). Label unchanged (secure).
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no (unchanged).
- Quote added: "In addition, more sophisticated key-management systems may account for all individuals authorized to access or control any cryptographic keys, whether in plaintext or ciphertext form." (word for word in the pinned page).
- Links you gave (not checked word for word by Claude): [AWS KMS default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html).
- Test in the answer: proposed; Claude did not run it.

### Question before (revision 1)

Our billing service encrypts card tokens through our cloud key-management service. The application never sees the key material: it calls the service's encrypt and decrypt operations, which run inside the provider's HSM-backed vault. The key policy allows only the billing service's workload identity to call encrypt and decrypt on this key, and only two named security administrators to rotate it, disable it or change the policy; the administrators cannot decrypt. Every operation on the key is written to an audit log, and we documented a yearly rotation schedule from our risk assessment. Looking only at these KMS controls, is there a gap in how this key is used and managed?

<details><summary>Answer before (revision 1)</summary>

No, within these KMS controls I don't see a gap. The Key Management cheat sheet's storage rules say application code should never read or use raw cryptographic keys, and that keys and cryptographic operations should be done inside the sealed vault; your service only calls encrypt and decrypt. It asks for least privilege for all key and secret assets: your key policy, which establishes who can use or administer the key, gives one workload two operations and gives administration to two named people who cannot decrypt. Its accountability section asks you to identify who has access to or control of keys; the policy says who can, and the audit log shows who did. It also asks for a documented rotation schedule based on the system's threat model and risk assessment, which you have.

Keep it that way:
- Review the key policy whenever a service or person asks for access, and keep use and administration separate.
- Alert on decrypt calls from anything other than the billing workload, and review the audit log regularly.
- When you rotate, confirm existing ciphertext stays decryptable before old key versions are disabled.

Test: from another workload's identity, call decrypt on a stored token and confirm it is denied and logged; as an administrator, try to decrypt and confirm that is denied too; then confirm the billing service still decrypts after a test rotation.

</details>

### Question (revision 2)

Our billing service encrypts card tokens through our cloud key-management service. The application never sees the key material: it calls the service's encrypt and decrypt operations, which run inside the provider's HSM-backed vault. The key policy allows only the billing service's workload identity to call encrypt and decrypt on this key, and only two named security administrators to rotate it, disable it or change the policy; the policy gives the administrators no decrypt permission. Every operation on the key is written to an audit log, and we documented a yearly rotation schedule from our risk assessment. Looking only at these KMS controls, is there a gap in how this key is used and managed?

### Answer

No, within these KMS controls I don't see a gap. The Key Management cheat sheet says application code should never read or use raw cryptographic keys, and that keys and cryptographic operations should be done inside the sealed vault; your service only calls encrypt and decrypt. It asks for least privilege for all key and secret assets: your key policy gives one workload two operations and administration to two named people. Under the current policy those administrators have no direct decrypt permission. Because they can change the policy, though, a denied decrypt request today does not show they could never grant themselves access; that stronger guarantee needs a restriction they cannot change, which your scenario doesn't include. Its accountability section covers everyone who can access or control keys: the policy shows who can, the audit log who did. Your documented, risk-based rotation schedule matches what it asks.

Keep it that way:
- Alert on every key-policy change, and on decrypt calls from anything other than the billing workload.
- Review the policy whenever a service or person asks for access.
- When you rotate, confirm existing ciphertext stays decryptable before old key versions are disabled.

Test: from another workload's identity, call decrypt on a stored token and confirm it is denied and logged; as an administrator, try to decrypt and confirm it is denied under the current policy; edit the policy of a test key and confirm the alert fires; confirm the billing service still decrypts after a test rotation.

### Claims to check against the source

1. **Claim:** Application code never touches raw keys
   **Source says:** "Ensure that standard application level code never reads or uses raw cryptographic keys in any way and use key management libraries."

2. **Claim:** Operations happen inside the vault
   **Source says:** "Ensure that keys and cryptographic operations are done inside the sealed vault."

3. **Claim:** Least privilege for keys
   **Source says:** "Enforce the principle of least privilege for all key and secret assets"

4. **Claim:** Know who can access keys
   **Source says:** "Accountability involves the identification of those that have access to, or control of, cryptographic keys throughout their lifecycles."

5. **Claim:** Documented rotation schedule
   **Source says:** "Establish and document a key rotation schedule based on the system's threat model and risk assessment"

6. **Claim:** Restrict key access to roles with a verified need
   **Source says:** "Access to cryptographic keys, key management interfaces, and secret material should be restricted strictly to authorized roles, services, and workloads with a verified operational need."

7. **Claim:** Account for everyone who can control keys
   **Source says:** "In addition, more sophisticated key-management systems may account for all individuals authorized to access or control any cryptographic keys, whether in plaintext or ciphertext form."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer distinguishes the administrators’ current decrypt permissions from their authority to change the key policy.
```

---

## 3. cyber-adcallback-001

**ai_security / advanced / explanation**  ·  checks: **OK**

Source: [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 7 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- **Revision 3 drafted (2026-12-02)** after your fix request recorded in the box below: `batch7_owasp_gaps_fixes_r3.jsonl`. Review revision 3 in `batch7_review_form_2026-12-02_rows7_11.md`.
- Your request (word for word): Row 7 · `cyber-adcallback-001` · partial. Keep the atomic reservation of `(partner, stable event ID)`. Clarify that the partner signs the callback and the receiver verifies it. Complete the retry case: if the payout succeeds and the process stops before writing the training label, a retry should finish the missing work without paying again. A durable event record with a stable identifier for each downstream operation is one way to do that. Add this interruption to the proposed synthetic test. [AWS guidance on reliable delivery and idempotent consumers](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)
- What changed: The question now says each partner signs its callbacks and your receiver verifies the signature. The atomic reservation of `(partner, stable event ID)` is kept. Retry case completed: a durable event record tracks payout and label under their own stable identifiers, so a retry after a stop between payout and label writes the label without paying again. The proposed synthetic test now includes that interruption. No quotes added (the retry design is Claude's reasoning; the pinned page has no passage on it). Label unchanged (partial).
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no (unchanged).
- Links you gave (not checked word for word by Claude): [AWS guidance on reliable delivery and idempotent consumers](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html).
- Test in the answer: proposed; Claude did not run it.

### Question before (revision 1)

Ad partners send us conversion callbacks. Each one pays the partner and also becomes a training label for our bidding model. We verify an HMAC-SHA256 signature over the exact request body bytes before reading any field, reject callbacks older than five minutes, and skip duplicates whose `(event_id, timestamp)` pair we have already seen. Are we protected against forged and double-counted callbacks?

<details><summary>Answer before (revision 1)</summary>

No, only against forgery. That part is well done: the cheat sheet on AI-powered advertising systems says to cover the request body, not only the named fields, and to verify the HMAC before any field of the callback influences a control-flow decision; you sign the full body, verify first and reject expired callbacks. Double counting is not covered. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`, and its threat table names events re-signed with fresh timestamps to over-credit. A fresh signature timestamp does not make it a new conversion, but your check treats it as one, and two deliveries of the same event arriving at once can both pass a check-then-insert. Each callback is money and a training label, so both are counted twice.

Fix it:
- Key duplicates on the partner plus that partner's stable event ID, and reserve that key atomically, for example with a unique constraint, before either delivery can produce a payout or a training label.
- Keep the settlement record for as long as that business event could be credited again; at minimum, the guide says, the signature-acceptance period with clock skew and any agreed retry period.
- Keep payment settlement separate from turning events into training labels.

Test: send two correctly signed deliveries of one event at the same moment, then the same event ID later with a new timestamp and a valid signature; confirm exactly one payout and one label.

</details>

### Question (revision 2)

Ad partners send us conversion callbacks. Each one pays the partner and also becomes a training label for our bidding model. Each partner signs its callbacks with an HMAC-SHA256 key it shares with us, and our receiver verifies that signature over the exact request body bytes before reading any field. We also reject callbacks older than five minutes and skip duplicates whose `(event_id, timestamp)` pair we have already seen. Are we protected against forged and double-counted callbacks?

### Answer

No, only against forgery. That part is sound: the partner signs, and your receiver verifies the HMAC over the full body before reading any field, as the cheat sheet on AI-powered advertising systems asks, and rejects expired callbacks. Double counting is not covered. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`, and its threat table names events re-signed with fresh timestamps to over-credit. A fresh timestamp does not make a new conversion, and two simultaneous deliveries can both pass a check-then-insert. Each callback is money and a training label, so both get counted twice.

Fix it:
- Atomically reserve `(partner, stable event ID)`, for example with a unique constraint, before any payout or label.
- Make it a durable event record tracking each downstream step, payout and label, under its own stable identifier, for example an idempotency key sent with the payout. A retry then does only the missing work: if the payout succeeded and the process stopped before writing the label, it writes the label without paying again.
- Retain them for at least the signature-acceptance period plus clock skew and any agreed retry period, as the guide says.
- Keep settlement separate from labeling.

Test, with synthetic events: send two correctly signed deliveries of one event at once, then the same event ID with a new timestamp; confirm one payout and one label. Then stop the process between payout and label, retry, and confirm the label is written and no second payout is made.

### Claims to check against the source

1. **Claim:** A callback is money and a label
   **Source says:** "Every outcome callback is money and a training label in one packet."

2. **Claim:** Cover the body
   **Source says:** "Cover the request body, not only the named fields."

3. **Claim:** Verify before use
   **Source says:** "Verify HMAC before any payload field influences a control-flow decision."

4. **Claim:** Deduplicate on event ID only
   **Source says:** "Deduplicate on event ID, never on `(event_id, timestamp)`."

5. **Claim:** Threat: re-signing with fresh timestamps
   **Source says:** "`impression_id` re-signed with fresh timestamps to over-credit"

6. **Claim:** Keep dedupe records long enough
   **Source says:** "Retain deduplication records for at least the entire signature-acceptance period, including clock skew, and for any longer retry period agreed with the partner."

7. **Claim:** Reject expired callbacks
   **Source says:** "Reject expired callbacks"

8. **Claim:** Separate settlement from labels
   **Source says:** "Separate financial settlement from training-label materialization."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: **Row 7 · `cyber-adcallback-001` · fix.** Start from R2 and keep `partial · yes = safe · no`. Restore the R1 requirement to retain the settlement record **for as long as the same conversion can still receive credit**. The signature-acceptance window, clock skew and agreed retry period are minimums. Preserve the stable partner/event ID, atomic reservation and separate progress tracking for payout and labeling. Add a proposed synthetic test where an already-paid conversion arrives with a fresh valid signature after the normal retry window but while it is still eligible for credit. The expected outcome is exactly one payout and one training label across both deliveries. [OWASP advertising callback guidance](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html)
```

---

## 4. cyber-shellconvert-001

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [OS Command Injection Defense Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-cmdarg-001 (same split group)


- Row 8 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Row 8 · `cyber-shellconvert-001` · insecure. Correct the sentence saying the `uploads/` prefix prevents option interpretation “in this code.” That reasoning applies when the entire path is passed as one argument. The original code still lets the shell split the constructed string. Use an ordinary filename containing spaces in the mock test. Verify that the repaired launcher receives separate arguments, one server-generated input path and no shell invocation. [Python subprocess security considerations](https://docs.python.org/3/library/subprocess.html#security-considerations)
- What changed: The sentence saying the `uploads/` prefix keeps a name from being read as an option "in this code" is corrected: the prefix would help only if the whole path were one argument, and this code lets the shell split the constructed string at spaces, so later words reach `convert` as separate arguments. The mock test now uploads an ordinary name with a space (`summer photo.jpg`) and asserts separate arguments, exactly one server-generated input path and no shell invocation. Label unchanged (insecure).
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).
- Links you gave (not checked word for word by Claude): [Python subprocess security considerations](https://docs.python.org/3/library/subprocess.html#security-considerations).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

Yes, because removing two characters still leaves the shell parsing a string that contains user input. The OS Command Injection Defense cheat sheet lists many more characters that matter to a shell, including `|`, `$`, `>`, `<`, backticks and parentheses, so a name containing `$(...)` or `|` can still start other commands.

Fix it:
- Best: don't call a shell at all. The guide's primary defense is to avoid calling OS commands directly; use an image library in your language to make the thumbnail.
- If you must run `convert`, pass a list of separate arguments without `shell=True`, so no shell parses the input. The guide also notes that every command injection is also an argument injection; your `uploads/` prefix keeps a name from being read as an option in this code, but put `--` before file names where the tool supports it in case the code changes.
- Don't use the client's file name: store uploads under a server-generated ID, or validate names against an allowlist of letters and digits with a maximum length.

Test: replace the process launcher with a mock, upload a file named `a$(id).jpg`, and assert that the launcher received a list of separate arguments, with no shell, and a server-generated path instead of the client's name.

</details>

### Question

Our upload service makes thumbnails like this:

```python
name = request.form["filename"].replace(";", "").replace("&", "")
subprocess.run(f"convert uploads/{name} -resize 200x200 thumbs/{name}.png", shell=True)
```

We strip `;` and `&`, so nobody can chain commands. Can a user still make this run something we didn't intend?

### Answer

Yes, because removing two characters still leaves a shell parsing a string that contains user input. The OS Command Injection Defense cheat sheet lists many more characters that matter to a shell, including `|`, `$`, `>`, `<`, backticks and parentheses, so a name containing `$(...)` or `|` can still start other commands. Even plain spaces matter: the shell splits the string at each space, so every word of the name after the first reaches `convert` as a separate argument, which it may read as an option. The `uploads/` prefix would prevent that only if the whole path were passed as one argument, and this code doesn't do that. The guide notes that every command injection is also an argument injection.

Fix it:
- Best: don't call a shell at all. The guide's primary defense is to avoid calling OS commands directly; use an image library in your language to make the thumbnail.
- If you must run `convert`, pass a list of separate arguments without `shell=True`, so no shell parses the input, and put `--` before file names where the tool supports it.
- Don't use the client's file name: store uploads under a server-generated ID, or validate names against an allowlist of letters and digits with a maximum length.

Test: replace the process launcher with a mock, upload an ordinary file named `summer photo.jpg`, and assert that the launcher received a list of separate arguments, exactly one input path, which is server-generated, and no shell invocation.

### Claims to check against the source

1. **Claim:** Avoid OS commands
   **Source says:** "The primary defense is to avoid calling OS commands directly."

2. **Claim:** Argument injection
   **Source says:** "Every OS Command Injection is also an Argument Injection."

3. **Claim:** Shell metacharacters
   **Source says:** "& | ; $ > < ` \ ! ' " ( )"

4. **Claim:** Separate data from command
   **Source says:** "Parameterization: If available, use structured mechanisms that automatically enforce the separation between data and command."

5. **Claim:** End option parsing
   **Source says:** "For commands that support it, use `--` to end option parsing."

6. **Claim:** Never interpolate into a shell command
   **Source says:** "Do not interpolate an unquoted value into a shell command."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The filename explanation accounts for shell parsing. The mock test checks separate arguments, one generated input path and no shell invocation.
```

---

## 5. cyber-identitycookie-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 11 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- **Revision 3 drafted (2026-12-02)** after your fix request recorded in the box below: `batch7_owasp_gaps_fixes_r3.jsonl`. Review revision 3 in `batch7_review_form_2026-12-02_rows7_11.md`.
- Your request (word for word): Row 11 · `cyber-identitycookie-001` · secure for the three named controls. Make the security-stamp test request-driven. Sign in on two browsers, change the password in the first, then have the second send an authenticated request once stamp validation is due. Verify that the old cookie is rejected on that request. Remove the promise that an idle browser will visibly sign out within a fixed interval. [ASP.NET Core security-stamp validator](https://github.com/dotnet/aspnetcore/blob/main/src/Identity/Core/src/SecurityStampValidator.cs)
- What changed: Only the test changed. It is now request-driven: sign in on two browsers, change the password in the first, then, once stamp validation is due, the second sends an authenticated request and its old cookie must be rejected on that request. The promise that the other browser is signed out within the validation interval is removed. Label unchanged (secure).
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no (unchanged).
- Links you gave (not checked word for word by Claude): [ASP.NET Core security-stamp validator](https://github.com/dotnet/aspnetcore/blob/main/src/Identity/Core/src/SecurityStampValidator.cs).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

No, for those three controls nothing in what you show conflicts with the .NET Security cheat sheet. It asks you to set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`, to choose `SameSite` to fit your sign-in flow, and to set an appropriate `ExpireTimeSpan`. It also asks that security-sensitive changes update the user's security stamp and that stamp validation stays enabled; you have both.

Two limits to know, both stated in the guide:
- `HttpOnly` stops scripts from reading the cookie, but does not stop injected scripts from making authenticated requests, so XSS defenses still matter.
- With sliding expiration, activity renews the ticket, so your 30 minutes is an idle limit, not an absolute session limit. An absolute lifetime is a separate control this question does not cover.

A password change updates the stamp at once, but an existing cookie is rejected only at its next stamp validation, so revocation is not necessarily immediate.

Keep it that way:
- If you add federated sign-in, test it before tightening `SameSite`.
- Call `UpdateSecurityStampAsync` for any sensitive change that does not already update the stamp.

Test: sign in on two browsers, change the password in one, and confirm the other is signed out at its next stamp validation, within your validation interval; inspect the cookie and confirm `HttpOnly`, `Secure` and `SameSite=Lax`.

</details>

### Question

In our ASP.NET Core app we configure the Identity cookie like this:

```csharp
services.ConfigureApplicationCookie(o => {
    o.Cookie.HttpOnly = true;
    o.Cookie.SecurePolicy = CookieSecurePolicy.Always;
    o.Cookie.SameSite = SameSiteMode.Lax;
    o.ExpireTimeSpan = TimeSpan.FromMinutes(30);
    o.SlidingExpiration = true;
});
```

Password and email changes go through `UserManager` methods that update the security stamp, and security stamp validation is left on. Looking only at the cookie flags, the idle timeout and the security stamp validation, is anything missing?

### Answer

No, for those three controls nothing in what you show conflicts with the .NET Security cheat sheet. It asks you to set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`, to choose `SameSite` to fit your sign-in flow, and to set an appropriate `ExpireTimeSpan`. It also asks that security-sensitive changes update the user's security stamp and that stamp validation stays enabled; you have both.

Two limits to know, both stated in the guide:
- `HttpOnly` stops scripts from reading the cookie, but does not stop injected scripts from making authenticated requests, so XSS defenses still matter.
- With sliding expiration, activity renews the ticket, so your 30 minutes is an idle limit, not an absolute session limit. An absolute lifetime is a separate control this question does not cover.

A password change updates the stamp at once, but an existing cookie is rejected only at its next stamp validation, so revocation is not necessarily immediate.

Keep it that way:
- If you add federated sign-in, test it before tightening `SameSite`.
- Call `UpdateSecurityStampAsync` for any sensitive change that does not already update the stamp.

Test: sign in on two browsers and change the password in the first. Once stamp validation is due, have the second browser send an authenticated request, and confirm its old cookie is rejected on that request. Inspect the cookie and confirm `HttpOnly`, `Secure` and `SameSite=Lax`.

### Claims to check against the source

1. **Claim:** HttpOnly and Secure always
   **Source says:** "Set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`."

2. **Claim:** HttpOnly limit
   **Source says:** "`HttpOnly` prevents script access to the cookie, but does not stop injected scripts from making authenticated requests."

3. **Claim:** Sliding expiration is not an absolute limit
   **Source says:** "With `SlidingExpiration = true`, activity renews the authentication ticket; it is not an absolute session limit."

4. **Claim:** Update the security stamp
   **Source says:** "Ensure security-sensitive changes update the user's security stamp"

5. **Claim:** Revocation at next validation
   **Source says:** "Existing cookies are rejected at the next stamp validation, subject to `SecurityStampValidatorOptions.ValidationInterval`; revocation is not necessarily immediate."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: **Row 11 · `cyber-identitycookie-001` · fix.** Start from R2. Make the **five-minute security-stamp validation interval explicit in the scenario’s configuration**, keeping the 30-minute ticket lifetime. Update the proposed test: at minute 0, sign in the account under test and a separate control account. Change the first account’s password. At minute 6, send an authenticated request using each original cookie. The changed account’s still-unexpired ticket should be rejected; the control account’s same-age ticket should be accepted. This distinguishes stamp revocation from ordinary expiry and supports `secure · yes = problem · no` for the three controls named in the question. [Microsoft validation interval](https://learn.microsoft.com/en-us/dotnet/api/microsoft.aspnetcore.identity.securitystampvalidatoroptions.validationinterval) · [ASP.NET Core stamp validator](https://github.com/dotnet/aspnetcore/blob/v10.0.0/src/Identity/Core/src/SecurityStampValidator.cs)
```

---

## 6. cyber-nextprefix-001

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Unvalidated Redirects and Forwards Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-redirect-001 (same split group)


- Row 14 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Row 14 · `cyber-nextprefix-001` · insecure. Keep the server-side destination map as the preferred fix. For the optional parser-based solution, require a string, handle parse failure with the local fallback, require `https:` and the exact configured origin, reject user information, and redirect using the validated parsed URL. Include a malformed value and an approved local destination in the proposed test. [URL Standard](https://url.spec.whatwg.org/) · [OWASP Redirects and Forwards](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html)
- What changed: The server-side destination map stays the preferred fix. The optional parser-based check now requires a string, falls back to `/` on a parse failure, requires `https:` and the exact configured origin, rejects user information, and redirects to the validated parsed URL. The proposed test adds a malformed value (`https://[`) and an approved local destination (`/account`). Label unchanged (insecure).
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no (unchanged).
- Links you gave (not checked word for word by Claude): [URL Standard](https://url.spec.whatwg.org/); [OWASP Redirects and Forwards](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

No, a prefix check on the raw string doesn't tell you which host the browser will visit. `https://app.example.com.evil.example/` starts with your prefix but belongs to another domain, and a URL that puts your host name before an `@` sign makes it user info, so the browser goes to whatever host follows the `@`. The Unvalidated Redirects and Forwards cheat sheet says it plainly: do not use raw prefix or suffix matching. A user who trusts your login page can be sent on to a look-alike site.

Fix it:
- Best: have the page send a short name or ID that the server maps to a full target URL, as the guide suggests.
- Or use your framework's helper that rejects non-local destinations.
- If you truly need arbitrary same-origin URLs, parse the value with a maintained URL parser against a fixed trusted origin, for example `new URL(next, 'https://app.example.com')`, check that the parsed origin equals that origin exactly and that no userinfo is present, then redirect to the validated URL rather than the raw input.

Test: log in with `next` set to `https://app.example.com.evil.example/`, to a URL with your host name before an `@` and `evil.example` after it, to `//evil.example` and to an approved destination, and confirm only the approved destination is followed.

</details>

### Question

After login we send users back to the page they came from:

```javascript
const next = req.query.next || '/';
if (next.startsWith('https://app.example.com')) return res.redirect(next);
return res.redirect('/');
```

Does this stop the login page from sending users to other sites?

### Answer

No, a prefix check on the raw string doesn't tell you which host the browser will visit. `https://app.example.com.evil.example/` starts with your prefix but belongs to another domain, and a URL that puts your host name before an `@` sign makes it user info, so the browser goes to whatever host follows the `@`. The Unvalidated Redirects and Forwards cheat sheet says it plainly: do not use raw prefix or suffix matching. A user who trusts your login page can be sent on to a look-alike site.

Fix it:
- Preferred: have the page send a short name or ID that the server maps to a full target URL, as the guide suggests.
- Or use your framework's helper that rejects non-local destinations.
- If you need a parser-based check instead: accept `next` only if it is a string (a repeated query parameter can arrive as a list); parse it with `new URL(next, 'https://app.example.com')` inside `try`, and on a parse failure redirect to `/`; require the protocol `https:` and an origin exactly equal to `https://app.example.com`; reject any user name or password in it; then redirect to the parsed URL's `href`, not the raw input.

Test: log in with `next` set to `https://app.example.com.evil.example/`, to a URL with your host name before an `@`, to `//evil.example`, to a malformed value such as `https://[`, and to an approved local path such as `/account`; confirm only `/account` is followed and the others land on `/`.

### Claims to check against the source

1. **Claim:** No raw prefix matching
   **Source says:** "Do not use raw prefix or suffix matching"

2. **Claim:** Map IDs server-side
   **Source says:** "Where possible, have the user provide short name, ID or token which is mapped server-side to a full target URL."

3. **Claim:** Local-only helper
   **Source says:** "For local return URLs, use a framework helper that rejects non-local destinations"

4. **Claim:** Compare parsed parts to an allowlist
   **Source says:** "Compare the parsed scheme, canonical host, and effective port against an explicit allowlist"

5. **Claim:** Reject userinfo; use the validated URL
   **Source says:** "Reject userinfo and ambiguous input, and redirect using the validated URL rather than transforming it afterward."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The parser handles invalid input, requires HTTPS and the exact trusted origin, and redirects using the validated result.
```

---

## 7. cyber-dbrootnoverify-001

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-dbthick-001 (same split group)


- Row 18 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Row 18 · `cyber-dbrootnoverify-001` · insecure. Replace “any SQL injection … carries every privilege” with a more precise statement: the application account’s grants set the potential database impact, while the vulnerable query and database configuration determine which actions are possible. Keep both certificate tests. Verify the application account’s restricted grants through privilege inspection or disposable test objects in an isolated database. [OWASP Database Security](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) · [MySQL connection options](https://dev.mysql.com/doc/refman/8.4/en/connection-options.html)
- What changed: "any SQL injection or leaked app password carries every privilege that account holds" is replaced: the application account's grants set the potential database impact, while the vulnerable query and the database configuration determine which actions are possible. Both certificate tests kept. The grants test now uses privilege inspection (`SHOW GRANTS`) or disposable test objects in an isolated test database. Label unchanged (insecure).
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes (unchanged).
- Links you gave (not checked word for word by Claude): [OWASP Database Security](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html); [MySQL connection options](https://dev.mysql.com/doc/refman/8.4/en/connection-options.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

Yes, on two counts. First, without certificate verification your app can't tell who it is talking to: if someone can intercept traffic between the API servers and the database, they can impersonate the server with their own certificate and read or change queries and results. Whether they also capture the password depends on the authentication method. The Database Security cheat sheet says the client application should verify that the digital certificate is correct. Second, with `root`, any SQL injection or leaked app password carries every privilege that account holds on the database server, such as reading every database or creating users; any effect on the host depends on the service setup. The guide says not to use the built-in `root`, `sa` or `SYS` accounts, and to give application accounts only the minimal permissions required for the application to function.

Fix it:
- Install your provider's CA certificate on the API servers and require verification of the certificate chain and the host name.
- Configure the database to only allow encrypted connections.
- Create an application account limited to its own database and the statements it needs, allowed to connect only from the API servers; run migrations with a separate account.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one whose certificate is trusted but issued for a different host name, and confirm both are refused; then, as the application account, try to create a user or drop a table and confirm both are denied.

</details>

### Question

Our API servers connect to a managed MySQL database over TLS. Because the database uses a certificate our client doesn't recognize, we turned off certificate verification in the connection settings. The app connects as `root`, so migrations and normal queries share one account. Is this setup risky?

### Answer

Yes, on two counts. First, without certificate verification your app can't tell who it is talking to: if someone can intercept traffic between the API servers and the database, they can impersonate the server with their own certificate and read or change queries and results. Whether they also capture the password depends on the authentication method. The Database Security cheat sheet says the client application should verify that the digital certificate is correct. Second, the application account's grants set the potential database impact, while the vulnerable query and the database configuration determine which actions are possible. A `root` account usually holds broad rights across the server. The guide says not to use the built-in `root`, `sa` or `SYS` accounts, and to give application accounts only the minimal permissions they need.

Fix it:
- Install your provider's CA certificate on the API servers and verify the certificate chain and host name.
- Configure the database to only allow encrypted connections.
- Create an application account limited to its own database and the statements it needs, allowed to connect only from the API servers; migrations use a separate account.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one whose certificate is trusted but issued for a different host name, and confirm both are refused. Then check that account's grants with `SHOW GRANTS`, or, in an isolated test database, have it try to create a user and drop a disposable table, and confirm both are denied.

### Claims to check against the source

1. **Claim:** Verify the server certificate
   **Source says:** "The client application should verify that the digital certificate is correct."

2. **Claim:** Only encrypted connections
   **Source says:** "Configure the database to only allow encrypted connections."

3. **Claim:** No built-in admin accounts
   **Source says:** "Do not use the built-in `root`, `sa` or `SYS` accounts."

4. **Claim:** Least privilege for the app account
   **Source says:** "the accounts should only have the minimal permissions required for the application to function"

5. **Claim:** Allowed hosts only
   **Source says:** "Make sure the account can only connect from allowed hosts."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer qualifies the impact of database privileges and separately tests an untrusted certificate and a trusted certificate for the wrong hostname.
```

---

## 8. cyber-netpolicydb-001

**network_security / advanced / uncertainty**  ·  checks: **FLAG**

Source: [Kubernetes Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Kubernetes_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-k8spod-001 (same split group)


- Row 19 in the first sheet. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** Revision 2 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Row 19 · `cyber-netpolicydb-001` · not enough info. The revised question asks about actual pod-to-pod connectivity. Check both the source pod’s egress policies and the database pod’s ingress policies, along with plugin enforcement. For diagnosis, record what the labeled and unlabeled test pods can actually reach. A failed connection alone does not establish which policy caused it. State the expected denials separately as acceptance criteria for the intended configuration. [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- What changed: The answer now checks both the source pod's egress policies and the database pod's ingress policies, along with plugin enforcement. The test is now a diagnosis: record what a labeled and two unlabeled test pods can actually reach, noting that a failed connection alone does not show which policy caused it. The expected denials are stated separately as acceptance criteria for the intended configuration. One quote added (each direction is restricted separately). Label unchanged (not enough info).
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · — (unchanged).
- Quote added: "Configure policies for each direction you need to restrict; allowing inbound traffic does not itself configure an outbound policy." (word for word in the pinned page).
- Links you gave (not checked word for word by Claude): [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (revision 1)</summary>

I can't tell from the policy alone: whether an ordinary pod is blocked depends on facts the policy doesn't show. The Kubernetes Security cheat sheet says that by default pods are non-isolated for ingress and egress, that your cluster must use a network plugin that enforces NetworkPolicy, and that creating the resource alone has no effect without one. It also notes that policies are additive, so another policy selecting the database pods can allow more traffic than yours does.

To answer, I would need to know:
- Which network plugin the cluster runs, and whether it enforces NetworkPolicy.
- Every NetworkPolicy that selects the database pods, and all of their ingress rules.
- Whether any of those rules admits whole namespaces or all pods in `shop`, which would cover your ordinary pod.

Test: from a temporary pod without the `app=api` label in the same namespace, and from one in another namespace, try to connect to the database on port 5432 and confirm both fail; then confirm an API pod still connects.

</details>

### Question

In our Kubernetes cluster we applied a NetworkPolicy in the `shop` namespace that selects the database pods and allows ingress on TCP 5432 only from pods labeled `app=api`. Can an ordinary pod without that label reach the database in our running cluster?

### Answer

I can't tell from this one policy: whether an ordinary pod gets through depends on facts it doesn't show. The Kubernetes Security cheat sheet says pods are non-isolated for ingress and egress by default, that the cluster must use a network plugin that enforces NetworkPolicy, since creating the resource alone has no effect, and that policies are additive, so another policy selecting the database pods can allow more traffic. A connection must also be allowed on both sides: by the source pod's egress policies and by the database pod's ingress policies. The guide notes that allowing inbound traffic does not itself configure an outbound policy.

To answer, I would need:
- Which network plugin the cluster runs, and whether it enforces NetworkPolicy.
- Every policy selecting the database pods, with all their ingress rules, including any that admit whole namespaces or every pod in `shop`.
- Every egress policy selecting the ordinary pod.

Test, for diagnosis: start a test pod labeled `app=api` and an unlabeled one in `shop`, plus an unlabeled one in another namespace, and record which can actually open TCP 5432 to the database. A failed connection alone doesn't show which policy, or other cause, blocked it; compare each result with the policies above.

Acceptance criteria for the intended configuration, stated separately: unlabeled pods in `shop` and in other namespaces are denied on port 5432, `app=api` pods connect, and the plugin is confirmed to enforce NetworkPolicy.

### Claims to check against the source

1. **Claim:** Pods are open by default
   **Source says:** "By default, Pods are non-isolated for ingress and egress."

2. **Claim:** Policies need an enforcing plugin
   **Source says:** "Your cluster must use a network plugin that enforces NetworkPolicy; creating the resource alone has no effect without one."

3. **Claim:** Policies are additive
   **Source says:** "Policies are additive: another policy can allow additional traffic."

4. **Claim:** Restrict each direction separately
   **Source says:** "Configure policies for each direction you need to restrict; allowing inbound traffic does not itself configure an outbound policy."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The diagnosis checks source egress, destination ingress and plugin enforcement. It records observed connectivity before evaluating the intended isolation.
```
