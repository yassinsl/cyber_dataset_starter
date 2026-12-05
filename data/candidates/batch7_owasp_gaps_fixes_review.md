# Review sheet: batch7_owasp_gaps_fixes.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 7, revision 1, 2026-12-02)

- These are the 14 rows you marked `fix` (your words are recorded in `batch7_owasp_gaps_review.md` and in `batch7_review_message_2026-12-02.md`). Each revision is an **AI-generated draft (Claude), pending your review**. Same IDs as before.
- Your 6 approved rows (1, 2, 3, 10, 17, 20) are saved and are not repeated here (`batch7_approval_2026-12-02.md`).
- **Checker (`candidates.py check`):** 0 FAIL, 9 FLAG, all "same document as ... (same split group)". Quotes: all 74 found in the pinned OWASP text (66 word for word, 8 after normalization of links, backticks or quote marks). Answers 171 to 250 words.
- **Labels:** one verdict change you asked for (row 13: partial to insecure); one question-type change (row 19, now "yes = problem", still not enough info). Batch 7 now suggests secure 6, insecure 9, partial 2, not enough info 3.
- **Held-out:** no revision uses a held-out document; highest similarity to the 64 held-out questions 0.04.
- **Dataset check, projected (hypothetical):** 116 current + 14 revisions: 130 examples | FAIL 0 | WARN 0 | verdicts {'insecure': 57, 'partial': 19, 'explanation': 3, 'secure': 35, 'insufficient': 16}. The 6 approved batch 7 rows use their suggested labels, which you have not reviewed yet. On their own, the 14 revisions show two small-sample warnings (4 of 5 "Yes" openings are insecure; 1 not-enough-info of 14); neither appears over the whole dataset.
- **Tests in the answers are proposed.** Claude did not run any of them. Links you gave are listed per row; Claude did not check them word for word.

Fill each box as before (`approve` with scores, `fix` with a note, or `reject`). Keep each answer on one line.

## 1. cyber-screenfailopen-001

**ai_security / beginner / explanation**  ·  checks: **OK**

Source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 4 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Replace “a payment that was never screened” with **“a payment released before you received clearance.”** A timeout leaves the remote outcome unknown. An ordinary outage is enough to expose the defect. Keep `insecure`. [OWASP Payment Screening](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html)
- What changed: "a payment that was never screened" is now "a payment released before you received clearance" (your words). The answer now says a timeout leaves the outcome unknown and that an ordinary outage is enough; deliberate slowing is kept as a second case. Verdict unchanged (insecure).
- Claude's choice: The first sentence starts "No, because" so it is not a bare "No." opening, which the dataset check rejects.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.
- Links you gave (not checked word for word by Claude): [OWASP Payment Screening](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, a timeout here releases a payment that was never screened, so anyone who can slow the screening service can push payments through. The cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold the transaction while the assessment is unresolved. Its Don't list rules out your fallback directly: do not allow transactions to proceed when screening results are unavailable, ambiguous or timed out. It also notes that a service failure is not itself a confirmed sanctions match, so the answer is to hold the payment, not to treat the customer as a match.

Fix it:
- Hold or reject the payment when screening cannot be completed; release it only after a completed screen permits it, or after manual review under your compliance team's policy.
- Return a clear error to the agent that says screening failed, distinct from a match.
- Log failures like successful screens, and alert compliance when the failure rate rises, which the guide says may signal an attempt to force fail-open behavior.

Test: in staging, make the screening API time out and confirm no payment is sent, the agent receives the screening-failed error, and the failure is logged.

</details>

### Question

Our shopping agent pays suppliers on behalf of customers. Before each payment it calls a sanctions-screening API. To keep checkout fast, if that API times out after two seconds, the agent logs a warning, sends the payment anyway and retries the screening later in the background. Is that an acceptable way to handle screening outages?

### Answer

No, because a timeout here leads to a payment released before you received clearance. A timeout leaves the screening outcome unknown, so an ordinary outage is enough to expose the defect, and anyone who can slow the service can also trigger it on purpose. The cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold the transaction while the assessment is unresolved. Its Don't list rules out your fallback directly: do not allow transactions to proceed when screening results are unavailable, ambiguous or timed out. It also notes that a service failure is not itself a confirmed sanctions match, so the answer is to hold the payment, not to treat the customer as a match.

Fix it:
- Hold or reject the payment when screening cannot be completed; release it only after a completed screen permits it, or after manual review under your compliance team's policy.
- Return a clear error to the agent that says screening failed, distinct from a match.
- Log failures like successful screens, and alert compliance when the failure rate rises, which the guide says may signal an attempt to force fail-open behavior.

Test: in staging, make the screening API time out and confirm no payment is sent, the agent receives the screening-failed error, and the failure is logged.

### Claims to check against the source

1. **Claim:** Unavailable results are unresolved, not clearance
   **Source says:** "Treat an incomplete or unavailable screening result as unresolved, never as clearance."

2. **Claim:** Withhold execution while unresolved
   **Source says:** "Withhold transaction execution while the required assessment is unresolved"

3. **Claim:** Don't let timed-out screening proceed
   **Source says:** "Allow transactions to proceed when screening results are unavailable, ambiguous, or timed out."

4. **Claim:** A service failure is not a match
   **Source says:** "A service failure is not itself a confirmed sanctions match"

5. **Claim:** Alert on rising failure rates
   **Source says:** "Alert compliance teams when screening failure rates exceed a threshold, as this may indicate a denial-of-service attack designed to force fail-open behavior."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: A timeout leaves clearance unresolved. The payment is held even when an ordinary outage caused the timeout.
```

---

## 2. cyber-ecbcolumn-001

**cryptography / beginner / code_review**  ·  checks: **FLAG**

Source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-csprng-001 (same split group)


- Row 5 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): Specify that an AES-GCM nonce must be **unique for each encryption under the same key**. Before destroying the old key, account for backups that must remain restorable. Also distinguish access to the customer table from access to the key row or a full backup. Keep `insecure`. [OWASP Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [NIST GCM guidance](https://csrc.nist.gov/pubs/sp/800/38/d/final)
- What changed: The nonce rule now reads "unique for each encryption under the same key". The key paragraph now separates reading the customer table (ciphertext only) from reading the key row or a full backup (key and data). Destroying the old key now waits for backups that must stay restorable. Verdict unchanged (insecure).
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.
- Links you gave (not checked word for word by Claude): [OWASP Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html); [NIST GCM guidance](https://csrc.nist.gov/pubs/sp/800/38/d/final).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, two parts of this weaken the protection. First, the mode: the Cryptographic Storage cheat sheet says ECB should not be used outside of very specific circumstances. ECB turns identical blocks into identical ciphertext, so equal ID numbers produce equal stored values, and nothing detects tampering. The guide says authenticated modes should always be used where available, with GCM and CCM as a first preference. Second, the key: keeping it in the same database means anyone who can read the customer table through SQL injection or a stolen backup can likely read the key too. The guide says keys should be stored in a separate location from encrypted data, so that access to one does not give an attacker both.

Fix it:
- Switch to AES-GCM through your library's authenticated-encryption API, with a fresh nonce for each value stored next to its ciphertext.
- Move the key to a key vault or HSM, or at least wrap it with a key-encryption key kept on another system.
- Re-encrypt existing rows with the new scheme, then delete the old key.

Test: encrypt the same ID twice and confirm the stored values differ; change one byte of a stored value and confirm decryption fails; confirm a database-only account cannot obtain the key.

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

No, two parts of this weaken the protection. First, the mode: the Cryptographic Storage cheat sheet says ECB should not be used outside of very specific circumstances. ECB turns identical blocks into identical ciphertext, so equal ID numbers produce equal stored values, and nothing detects tampering. The guide says authenticated modes should always be used where available, with GCM and CCM as a first preference. Second, the key sits in the same database as the data. Someone who can read only the customer table gets ciphertext, but anyone who can also read the `settings` row, for example through SQL injection, or who obtains a full database backup, gets the key and the data together. The guide says keys should be stored in a separate location from encrypted data.

Fix it:
- Switch to AES-GCM through your library's authenticated-encryption API, with a nonce that is unique for each encryption under the same key, stored next to its ciphertext.
- Move the key to a key vault or HSM, or at least wrap it with a key-encryption key kept on another system.
- Re-encrypt existing rows. Before destroying the old key, account for backups that must remain restorable: keep that key protected until they expire, or re-encrypt them too.

Test: encrypt the same ID twice and confirm the stored values differ; change one byte of a stored value and confirm decryption fails; confirm neither the application's database account nor a restored backup yields a usable key.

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

6. **Claim:** A KEK encrypts the DEK
   **Source says:** "The Key Encryption Key (KEK) is used to encrypt the DEK."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 3. cyber-kmsenvelope-001

**cryptography / intermediate / explanation**  ·  checks: **FLAG**

Source: [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-keymgmt-001 (same split group)


- Row 6 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): Narrow the question to the KMS controls described. One workload identity tells us **who** can use the key; specify the operations it may perform. Use the key policy to establish who *can* use or administer it, and the usage log to establish who *did*. With that clarification, `secure` fits. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html)
- What changed: The question now ends "Looking only at these KMS controls" and states the operations (encrypt and decrypt only), who may administer the key, and that administrators cannot decrypt. The answer uses the key policy for who can use or administer the key and the audit log for who did. One quote added (access restricted to roles with a verified operational need). Verdict unchanged (secure).
- Claude's choice: The two named administrators who cannot decrypt are added scenario facts, so the policy covers administration as well as use.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.
- Links you gave (not checked word for word by Claude): [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

Our billing service encrypts card tokens through our cloud key-management service. The application never sees the master key: it calls the service's encrypt and decrypt operations, which run inside the provider's HSM-backed vault. Only the billing service's workload identity may use that key, every use is logged, and we documented a yearly rotation schedule from our risk assessment. Is there a key-management weakness in this setup?

<details><summary>Answer before (first draft)</summary>

No, from what you describe the key handling follows the Key Management cheat sheet. Its storage rules say that standard application code should never read or use raw cryptographic keys, and that keys and cryptographic operations should be done inside the sealed vault; your service only calls encrypt and decrypt. It asks you to enforce least privilege for all key and secret assets, which your single-workload access does, and its accountability section asks you to know who has access to or control of keys, which your usage log supports. It also asks for a documented rotation schedule based on the system's threat model and risk assessment, which you have.

Keep it that way:
- Review the key policy whenever a new service or person asks for access.
- Alert on decrypt calls from anything other than the billing workload, and review the usage log regularly.
- When you rotate, confirm how existing ciphertext stays decryptable, and disable old key versions once nothing needs them.

Test: from another workload's identity, call decrypt on a stored token and confirm it is denied and logged; then confirm the billing service still decrypts after a test rotation.

</details>

### Question (revision 1)

Our billing service encrypts card tokens through our cloud key-management service. The application never sees the key material: it calls the service's encrypt and decrypt operations, which run inside the provider's HSM-backed vault. The key policy allows only the billing service's workload identity to call encrypt and decrypt on this key, and only two named security administrators to rotate it, disable it or change the policy; the administrators cannot decrypt. Every operation on the key is written to an audit log, and we documented a yearly rotation schedule from our risk assessment. Looking only at these KMS controls, is there a gap in how this key is used and managed?

### Answer

No, within these KMS controls I don't see a gap. The Key Management cheat sheet's storage rules say application code should never read or use raw cryptographic keys, and that keys and cryptographic operations should be done inside the sealed vault; your service only calls encrypt and decrypt. It asks for least privilege for all key and secret assets: your key policy, which establishes who can use or administer the key, gives one workload two operations and gives administration to two named people who cannot decrypt. Its accountability section asks you to identify who has access to or control of keys; the policy says who can, and the audit log shows who did. It also asks for a documented rotation schedule based on the system's threat model and risk assessment, which you have.

Keep it that way:
- Review the key policy whenever a service or person asks for access, and keep use and administration separate.
- Alert on decrypt calls from anything other than the billing workload, and review the audit log regularly.
- When you rotate, confirm existing ciphertext stays decryptable before old key versions are disabled.

Test: from another workload's identity, call decrypt on a stored token and confirm it is denied and logged; as an administrator, try to decrypt and confirm that is denied too; then confirm the billing service still decrypts after a test rotation.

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

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 4. cyber-adcallback-001

**ai_security / advanced / explanation**  ·  checks: **OK**

Source: [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 7 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): Keep `partial`. Make duplicate prevention hold when two deliveries arrive simultaneously: reserve a stable event ID atomically before either delivery can produce a payout or training label. State the ID’s partner scope and retain the settlement record for as long as that business event could be credited again. A fresh signature timestamp does not make it a new conversion. [OWASP Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html)
- What changed: Duplicate prevention now reserves a partner-scoped stable event ID atomically before any payout or label, so simultaneous deliveries cannot both pass; the settlement record is kept as long as the event could be credited again; the answer says a fresh signature timestamp does not make a new conversion. Verdict unchanged (partial).
- Claude's choice: "for example with a unique constraint" is Claude's example of an atomic reservation; the guide does not name a mechanism.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.
- Links you gave (not checked word for word by Claude): [OWASP Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, only against forgery. That part is well done: the cheat sheet on AI-powered advertising systems says to cover the request body, not only the named fields, and to verify the HMAC before any field of the callback influences a control-flow decision; you sign the full body and verify first. Rejecting expired callbacks also follows the guide. Double counting is not covered. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`. A partner, or anyone holding its signing key, can resend the same event with a fresh timestamp and a valid new signature; your check sees a new pair, so the event is paid and learned twice. The guide's reminder that every outcome callback is money and a training label in one packet is why this costs you twice.

Fix it:
- Deduplicate on event ID alone, and keep those records for at least the whole acceptance window, including clock skew and any retry period agreed with the partner.
- Keep payment settlement separate from turning events into training labels, so a disputed event can be pulled from both.

Test: send a correctly signed callback, then the same event ID with a new timestamp and a new valid signature, and confirm the second is rejected and neither the payout nor the label is created twice.

</details>

### Question

Ad partners send us conversion callbacks. Each one pays the partner and also becomes a training label for our bidding model. We verify an HMAC-SHA256 signature over the exact request body bytes before reading any field, reject callbacks older than five minutes, and skip duplicates whose `(event_id, timestamp)` pair we have already seen. Are we protected against forged and double-counted callbacks?

### Answer

No, only against forgery. That part is well done: the cheat sheet on AI-powered advertising systems says to cover the request body, not only the named fields, and to verify the HMAC before any field of the callback influences a control-flow decision; you sign the full body, verify first and reject expired callbacks. Double counting is not covered. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`, and its threat table names events re-signed with fresh timestamps to over-credit. A fresh signature timestamp does not make it a new conversion, but your check treats it as one, and two deliveries of the same event arriving at once can both pass a check-then-insert. Each callback is money and a training label, so both are counted twice.

Fix it:
- Key duplicates on the partner plus that partner's stable event ID, and reserve that key atomically, for example with a unique constraint, before either delivery can produce a payout or a training label.
- Keep the settlement record for as long as that business event could be credited again; at minimum, the guide says, the signature-acceptance period with clock skew and any agreed retry period.
- Keep payment settlement separate from turning events into training labels.

Test: send two correctly signed deliveries of one event at the same moment, then the same event ID later with a new timestamp and a valid signature; confirm exactly one payout and one label.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 5. cyber-shellconvert-001

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [OS Command Injection Defense Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-cmdarg-001 (same split group)


- Row 8 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): Keep `insecure`: the shell still parses user input. Remove the claim that a client filename beginning with `-` directly becomes a `convert` option **in this snippet**. The code prefixes that filename with `uploads/`. Test the repair with a mocked process launcher and assert that it receives separate arguments and a server-generated path. [OWASP OS Command Injection Defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html)
- What changed: Removed the claim that a client file name starting with `-` becomes a `convert` option in this snippet (the `uploads/` prefix prevents that); argument injection is now a forward-looking note. The test now uses a mocked process launcher and asserts separate arguments and a server-generated path. Verdict unchanged (insecure).
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.
- Links you gave (not checked word for word by Claude): [OWASP OS Command Injection Defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, because removing two characters still leaves the shell parsing a string that contains user input. The OS Command Injection Defense cheat sheet lists many more characters that matter to a shell, including `|`, `$`, `>`, `<`, backticks and parentheses, so a name containing `$(...)` or `|` can still start other commands. The guide also notes that every OS command injection is also an argument injection: a name that starts with `-` can be read by `convert` as an option rather than a file name.

Fix it:
- Best: don't call a shell at all. The guide's primary defense is to avoid calling OS commands directly; use an image library in your language to make the thumbnail.
- If you must run `convert`, pass a list of arguments without `shell=True`, so no shell parses the input, and put `--` before file names where the tool supports it.
- Don't use the client's file name: store uploads under a server-generated ID, or validate names against an allowlist of letters and digits with a maximum length.

Test: in staging, upload files named `a$(id).jpg`, `a|ls.jpg` and `-help.jpg`, and confirm that no extra process runs and each is rejected or treated as a plain file name.

</details>

### Question

Our upload service makes thumbnails like this:

```python
name = request.form["filename"].replace(";", "").replace("&", "")
subprocess.run(f"convert uploads/{name} -resize 200x200 thumbs/{name}.png", shell=True)
```

We strip `;` and `&`, so nobody can chain commands. Can a user still make this run something we didn't intend?

### Answer

Yes, because removing two characters still leaves the shell parsing a string that contains user input. The OS Command Injection Defense cheat sheet lists many more characters that matter to a shell, including `|`, `$`, `>`, `<`, backticks and parentheses, so a name containing `$(...)` or `|` can still start other commands.

Fix it:
- Best: don't call a shell at all. The guide's primary defense is to avoid calling OS commands directly; use an image library in your language to make the thumbnail.
- If you must run `convert`, pass a list of separate arguments without `shell=True`, so no shell parses the input. The guide also notes that every command injection is also an argument injection; your `uploads/` prefix keeps a name from being read as an option in this code, but put `--` before file names where the tool supports it in case the code changes.
- Don't use the client's file name: store uploads under a server-generated ID, or validate names against an allowlist of letters and digits with a maximum length.

Test: replace the process launcher with a mock, upload a file named `a$(id).jpg`, and assert that the launcher received a list of separate arguments, with no shell, and a server-generated path instead of the client's name.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 6. cyber-ldapfilter-001

**secure_coding / advanced / code_review**  ·  checks: **FLAG**

Source: [LDAP Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-ldapbind-001 (same split group)


- Row 9 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Change the question to **“Can special characters in the search text alter the LDAP filter’s structure or introduce a wildcard?”** Ordinary search text is supposed to change which names match, so the current wording makes “no” ambiguous. The revised question supports `secure` and **no**. [RFC 4515](https://www.rfc-editor.org/rfc/rfc4515.html)
- What changed: The question now ends with your sentence: "Can special characters in the search text alter the LDAP filter's structure or introduce a wildcard?" The answer says the only wildcard is the code's own trailing `*` and that ordinary text still changes which names match. Verdict unchanged (secure, answer no). Your sentence is used word for word, except that its curly apostrophe is written as a straight one, like the rest of the file.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.
- Links you gave (not checked word for word by Claude): [RFC 4515](https://www.rfc-editor.org/rfc/rfc4515.html).
- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

Our intranet has a staff-directory search box. The code builds the LDAP filter like this:

```java
String filter = "(&(objectClass=person)(cn=" + LdapEncoder.filterEncode(query) + "*))";
```

`filterEncode` is our directory library's search-filter encoder, and the trailing `*` is ours, for prefix matching. The search runs as a service account that can only read names and phone numbers under the staff branch. Can someone change what this filter matches by typing special characters?

<details><summary>Answer before (first draft)</summary>

No, not as written. The LDAP Injection Prevention cheat sheet says you must escape any untrusted data added to an LDAP query, and that distinguished names and search filters require different escaping rules, so you should use a library encoder for the correct context. You do: the typed text goes into a filter and passes through the filter encoder. The context matters, because the guide lists characters such as `*`, `(` and `)` as allowed in distinguished names without escaping, but as characters that must be escaped in search filters; a DN encoder here would have left them active. With filter encoding, a typed `*` matches a literal asterisk and a typed `)(` cannot close your condition, while your own trailing `*` still gives prefix matching. The read-only service account limits what a future mistake could expose, as the guide's least-privilege advice intends.

Keep it that way:
- Encode at the point where the filter is built, and use the DN encoder only for values placed in a DN.
- Cap the query length and the number of results.

Test: search for `*` and for `*)(objectClass=*` and confirm each is treated as literal text and returns no extra entries; then search a normal name prefix and confirm results still appear.

</details>

### Question (revision 1)

Our intranet has a staff-directory search box. The code builds the LDAP filter like this:

```java
String filter = "(&(objectClass=person)(cn=" + LdapEncoder.filterEncode(query) + "*))";
```

`filterEncode` is our directory library's search-filter encoder, and the trailing `*` is ours, for prefix matching. The search runs as a service account that can only read names and phone numbers under the staff branch. Can special characters in the search text alter the LDAP filter's structure or introduce a wildcard?

### Answer

No, not as written. The LDAP Injection Prevention cheat sheet says you must escape any untrusted data added to an LDAP query, and that distinguished names and search filters require different escaping rules, so you should use a library encoder for the correct context. You do: the typed text goes into a filter and passes through the filter encoder. The context matters, because the guide lists characters such as `*`, `(` and `)` as allowed in distinguished names without escaping, but as characters that must be escaped in search filters; a DN encoder here would have left them active. With filter encoding, a typed `*` matches a literal asterisk instead of acting as a wildcard, and a typed `)(` cannot close your condition, so the only wildcard is your own trailing `*`. Ordinary search text still changes which names match, as it should. The read-only service account limits what a future mistake could expose, as the guide's least-privilege advice intends.

Keep it that way:
- Encode at the point where the filter is built, and use the DN encoder only for values placed in a DN.
- Cap the query length and the number of results.

Test: search for `*` and for `*)(objectClass=*` and confirm each is treated as literal text and returns no extra entries; then search a normal name prefix and confirm results still appear.

### Claims to check against the source

1. **Claim:** Escape untrusted data in LDAP queries
   **Source says:** "When building LDAP queries in application code, you MUST escape any untrusted data that is added to any LDAP query."

2. **Claim:** Filters and DNs escape differently
   **Source says:** "LDAP distinguished names and LDAP search filters require different escaping rules"

3. **Claim:** Use a library encoder for the context
   **Source says:** "Avoid custom escaping code and use a library encoder for the correct context."

4. **Claim:** Characters allowed unescaped in DNs
   **Source says:** "Some "special" characters that are allowed in Distinguished Names and do not need to be escaped include:"

5. **Claim:** Characters that must be escaped in filters
   **Source says:** "Some "special" characters that are allowed in search filters and must be escaped include:"

6. **Claim:** Least privilege for the binding account
   **Source says:** "To minimize the potential damage of a successful LDAP injection attack, you should minimize the privileges assigned to the LDAP binding account in your environment."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The question asks whether input can alter the filter structure. The answer distinguishes literal search text from the application’s prefix wildcard.
```

---

## 7. cyber-identitycookie-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 11 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): The answer correctly explains sliding expiration, but the question broadly asks whether anything is missing. Either add an enforced absolute session lifetime to the scenario or ask specifically about the cookie flags, idle timeout and stamp validation. Preserve the distinction between a password change and the next validation of an existing cookie. [OWASP .NET Security](https://cheatsheetseries.owasp.org/cheatsheets/DotNet_Security_Cheat_Sheet.html) · [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- What changed: The question is narrowed to the cookie flags, the idle timeout and stamp validation (your second option); the answer says an absolute lifetime is outside the question and keeps the difference between the password change and the next validation of an existing cookie. Verdict unchanged (secure).
- Claude's choice: You offered two options; Claude narrowed the question rather than adding an absolute lifetime, because the answer already explains sliding expiration and the narrower question keeps that explanation useful.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.
- Links you gave (not checked word for word by Claude): [OWASP .NET Security](https://cheatsheetseries.owasp.org/cheatsheets/DotNet_Security_Cheat_Sheet.html); [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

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

Password and email changes go through `UserManager` methods that update the security stamp, and security stamp validation is left on. Is something missing from how we protect the sign-in cookie?

<details><summary>Answer before (first draft)</summary>

No, nothing in what you show conflicts with the .NET Security cheat sheet. It asks you to set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`, to choose `SameSite` to fit your sign-in flow, and to set an appropriate `ExpireTimeSpan`. It also asks that security-sensitive changes update the user's security stamp and that stamp validation stays enabled, so old cookies are rejected; you have both.

Two limits to know, both stated in the guide:
- `HttpOnly` stops scripts from reading the cookie, but does not stop injected scripts from making authenticated requests, so XSS defenses still matter.
- With sliding expiration, activity renews the ticket, so 30 minutes is an idle limit, not an absolute session limit; and after a password change, existing cookies are rejected at the next stamp validation, so revocation is not necessarily immediate.

Keep it that way:
- If you add federated sign-in, test it before tightening `SameSite`.
- Call `UpdateSecurityStampAsync` for any sensitive change that does not already update the stamp.

Test: sign in on two browsers, change the password in one, and confirm the other is signed out within your validation interval; inspect the cookie and confirm `HttpOnly`, `Secure` and `SameSite=Lax`.

</details>

### Question (revision 1)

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

Test: sign in on two browsers, change the password in one, and confirm the other is signed out at its next stamp validation, within your validation interval; inspect the cookie and confirm `HttpOnly`, `Secure` and `SameSite=Lax`.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 8. cyber-settimeouthash-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [DOM based XSS Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-domxss-001 (same split group)


- Row 12 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): The proposed replacement recognizes `#tour`, while the marketing link in the question uses `#showTour()`. Say whether existing links will be migrated or supported as literal aliases in the fixed map. Test a supported link and an unknown value. If recommending CSP, specify an applicable `script-src` or `default-src` policy that disallows string evaluation. Keep `insecure`. [OWASP DOM XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html) · [CSP specification](https://www.w3.org/TR/CSP3/)
- What changed: Existing `#showTour()` links stay supported as a literal alias in the fixed map until they are migrated to `#tour`. The CSP advice now names a policy (`script-src 'self'` without `'unsafe-eval'`, with the `default-src` fallback). The test covers both supported links and an unknown value. Verdict unchanged (insecure).
- Claude's choice: Claude chose aliasing plus migration (both of your options) so no live marketing link breaks. The CSP behavior comes from the CSP specification, which Claude did not check word for word in this session.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.
- Links you gave (not checked word for word by Claude): [OWASP DOM XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html); [CSP specification](https://www.w3.org/TR/CSP3/).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, because `setTimeout` with a string runs that string as JavaScript, so anyone can send your users a link to `/welcome#` followed by their own code, and it runs in your page with the user's session. The DOM based XSS Prevention cheat sheet treats JavaScript code as the most dangerous context: the primary recommendation is to avoid including untrusted data in it, and it names `setTimeout`, `setInterval` and `Function` as methods that interpret strings as code and carry the same risk. Encoding won't save it either; the guide notes that JavaScript encoding does not mitigate DOM based XSS in such a context.

Fix it:
- Never pass a string to `setTimeout`; pass a function.
- Treat the hash as a step name only and look it up in a fixed map, ignoring anything else: `const steps = new Map([['tour', showTour], ['billing', showBillingHelp]]); const fn = steps.get(step); if (fn) setTimeout(fn, 300);`
- Add a Content Security Policy without `'unsafe-eval'`, so string evaluation is blocked if it slips back in.

Test: open `/welcome#tour` and confirm the tour still starts; then open the page with a hash containing a harmless call such as `console.log(document.domain)` and confirm nothing is logged.

</details>

### Question

Our onboarding page lets marketing links open a tour step, for example `https://app.example.com/welcome#showTour()`. The page runs this on load:

```javascript
const step = decodeURIComponent(location.hash.slice(1));
if (step) setTimeout(step, 300);
```

Could someone abuse this link format?

### Answer

Yes, because `setTimeout` with a string runs that string as JavaScript, so anyone can send your users a link to `/welcome#` followed by their own code, and it runs in your page with the user's session. The DOM based XSS Prevention cheat sheet treats JavaScript code as the most dangerous context: the primary recommendation is to avoid including untrusted data in it, and it names `setTimeout`, `setInterval` and `Function` as methods that interpret strings as code. Encoding won't help; the guide notes that JavaScript encoding does not mitigate DOM based XSS in such a context.

Fix it:
- Never pass a string to `setTimeout`; pass a function.
- Look the hash up in a fixed map and ignore anything else. Keep today's marketing links working by listing `showTour()` as a literal alias until they move to `#tour`: `const steps = new Map([['tour', showTour], ['showTour()', showTour]]); const fn = steps.get(step); if (fn) setTimeout(fn, 300);`
- Add a Content Security Policy such as `script-src 'self'` without `'unsafe-eval'`; when the effective `script-src`, or `default-src` if `script-src` is absent, lacks `'unsafe-eval'`, the browser refuses to run strings passed to `setTimeout`.

Test: open `/welcome#showTour()` and `/welcome#tour` and confirm the tour starts; open the page with an unknown value such as `#console.log(document.domain)` and confirm nothing is logged.

### Claims to check against the source

1. **Claim:** Avoid untrusted data in JavaScript code
   **Source says:** "the primary recommendation is to avoid including untrusted data in this context."

2. **Claim:** setTimeout and similar run strings as code
   **Source says:** "Other JavaScript methods that interpret strings as code, such as `setTimeout`, `setInterval`, and `Function`, have the same risk."

3. **Claim:** Encoding does not help
   **Source says:** "In the case above, JavaScript encoding does not mitigate against DOM based XSS."

4. **Claim:** JavaScript code context is especially dangerous
   **Source says:** "Putting dynamic data within JavaScript code is especially dangerous"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The fixed map preserves existing marketing links as literal aliases and ignores unknown values.
```

---

## 9. cyber-clobberwidget-001

**web_security / advanced / code_review**  ·  checks: **OK**

Source: [DOM Clobbering Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 13 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Align the verdict with the question. **`Insecure` fits the specific widget loader** because a post can influence its script source. To keep `partial`, ask about the overall protection provided by sanitizing posts. For the regression test, assert that the loader always selects the application-configured widget URL. [OWASP DOM Clobbering Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.html)
- What changed: Verdict changed from partial to insecure, as you said fits the question about this widget loader; the "real, but partial" sentence is removed. The regression test now asserts that the loader always selects the configured widget URL.
- Claude's choice: You offered two options; Claude kept the question and changed the verdict, because the question asks about this loader.
- Label: was `partial · yes = problem · yes`, now `insecure · yes = problem · yes`.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.
- Links you gave (not checked word for word by Claude): [OWASP DOM Clobbering Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, a member's post can still steer it, because your sanitizer blocks ordinary script injection but not this route. A post can keep harmless-looking tags with `id` and `name` attributes, and browsers expose such named elements as properties of `window`. The DOM Clobbering Prevention cheat sheet shows nearly your pattern: markup with colliding names supplies `window.config.url` and the page loads another script. It notes that DOMPurify by default removes clobbering collisions with built-in APIs and properties, and that protecting custom variables and properties needs the `SANITIZE_NAMED_PROPS` option. `widgetConfig` is a custom name, so the default leaves it open. Your protection is real, but partial.

Fix it:
- Sanitize posts with `DOMPurify.sanitize(html, {SANITIZE_NAMED_PROPS: true})`, which prefixes member-supplied ids and names.
- Keep configuration in a local constant, not on `window`; the guide says to avoid `document` and `window` for global variables.
- Allow only the script sources you list in a Content Security Policy.

Test: in staging, post `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>`, reload the page, and confirm the browser never requests `/test-marker.js`.

</details>

### Question

Our community pages let members post formatted text. We run every post through DOMPurify with its default settings before inserting it, so `<script>` tags and event handlers never survive. On the same pages, our own code loads a widget:

```javascript
const src = (window.widgetConfig && window.widgetConfig.url) || '/js/widget.js';
const s = document.createElement('script');
s.src = src;
document.body.appendChild(s);
```

Can a member's post still change which script this page loads?

### Answer

Yes, a member's post can still steer this loader, because your sanitizer blocks ordinary script injection but not this route. A post can keep harmless-looking tags with `id` and `name` attributes, and browsers expose such named elements as properties of `window`. The DOM Clobbering Prevention cheat sheet shows nearly your pattern: markup with colliding names supplies `window.config.url` and the page loads another script. It notes that DOMPurify by default removes clobbering collisions with built-in APIs and properties, and that protecting custom variables and properties needs the `SANITIZE_NAMED_PROPS` option. `widgetConfig` is a custom name, so the default leaves it open, and a post can choose the script this loader adds.

Fix it:
- Sanitize posts with `DOMPurify.sanitize(html, {SANITIZE_NAMED_PROPS: true})`, which prefixes member-supplied ids and names.
- Keep configuration in a local constant, not on `window`; the guide says to avoid `document` and `window` for global variables.
- Allow only the script sources you list in a Content Security Policy.

Test: add a regression test that renders a page with a post containing `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>` and asserts that the loader always selects your configured widget URL, `/js/widget.js`; in staging, also confirm the browser never requests `/test-marker.js`.

### Claims to check against the source

1. **Claim:** Named elements
   **Source says:** "Named HTML elements are those having an `id` or `name` attribute."

2. **Claim:** Injected markup can change variables
   **Source says:** "If attackers are able to inject (non-script) HTML markup in the DOM tree, it can change the value of a variable that the web application relies on due to named property accesses"

3. **Claim:** DOMPurify default covers built-ins
   **Source says:** "By default, DOMPurify removes all clobbering collisions with built-in APIs and properties"

4. **Claim:** Custom names need SANITIZE_NAMED_PROPS
   **Source says:** "To be protected against clobbering of custom variables and properties as well, you need to enable the `SANITIZE_NAMED_PROPS` config"

5. **Claim:** Don't keep globals on window
   **Source says:** "Avoid using objects like `document` and `window` for storing global variables, because they can be easily manipulated."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The insecure verdict fits the widget loader, and the proposed regression assertion checks which script URL it selects.
```

---

## 10. cyber-nextprefix-001

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Unvalidated Redirects and Forwards Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-redirect-001 (same split group)


- Row 14 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): Remove the hand-written slash-prefix check as a recommended fix. Prefer the draft’s server-side destination map or a framework local-redirect helper. If arbitrary same-origin URLs are required, parse against a fixed trusted origin, validate the parsed origin, and redirect using that validated result. Keep `insecure`. [OWASP Unvalidated Redirects](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html) · [URL parsing standard](https://url.spec.whatwg.org/)
- What changed: Removed the hand-written "starts with a single `/`" check. The fixes are now, in order: the server-side destination map, a framework local-redirect helper, or, only if arbitrary same-origin URLs are needed, parsing against a fixed trusted origin, checking the parsed origin and redirecting with the validated result. Verdict unchanged (insecure).
- Claude's choice: `new URL(next, base)` is Claude's example of a maintained parser; the URL standard you linked was not checked word for word.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.
- Links you gave (not checked word for word by Claude): [OWASP Unvalidated Redirects](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html); [URL parsing standard](https://url.spec.whatwg.org/).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, a prefix check on the raw string doesn't tell you which host the browser will visit. `https://app.example.com.evil.example/` starts with your prefix but belongs to another domain, and a URL that puts your host name before an `@` sign makes it user info, so the browser goes to whatever host follows the `@`. The Unvalidated Redirects and Forwards cheat sheet says it plainly: do not use raw prefix or suffix matching. A user who trusts your login page can be sent on to a look-alike site.

Fix it:
- Simplest: accept only local paths. Allow values that start with a single `/` (reject `//` and `/\`) and redirect to that path on your own origin, or use a framework helper that rejects non-local destinations.
- Better still, have the page send a short name or ID that the server maps to a full target URL.
- If you need other hosts, parse the URL, compare the scheme, canonical host and port against an explicit allowlist, reject userinfo, then redirect to the validated URL.

Test: log in with `next` set to `https://app.example.com.evil.example/`, to a URL with your host name before an `@` and `evil.example` after it, to `//evil.example` and to `/settings`, and confirm only `/settings` is followed.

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
- Best: have the page send a short name or ID that the server maps to a full target URL, as the guide suggests.
- Or use your framework's helper that rejects non-local destinations.
- If you truly need arbitrary same-origin URLs, parse the value with a maintained URL parser against a fixed trusted origin, for example `new URL(next, 'https://app.example.com')`, check that the parsed origin equals that origin exactly and that no userinfo is present, then redirect to the validated URL rather than the raw input.

Test: log in with `next` set to `https://app.example.com.evil.example/`, to a URL with your host name before an `@` and `evil.example` after it, to `//evil.example` and to an approved destination, and confirm only the approved destination is followed.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 11. cyber-symfonyremove-001

**secure_coding / intermediate / patch_validation**  ·  checks: **OK**

Source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Row 15 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Removing the shell call fixes the original command-injection finding. The stronger file-authorization claim needs another fact: **the stored filename is a server-generated, immutable identifier for that attachment**, and users cannot change the checked path before deletion. A path can be inside storage and still identify another customer’s file. Add those facts or narrow the verdict to the shell finding. [OWASP Symfony guidance](https://cheatsheetseries.owasp.org/cheatsheets/Symfony_Cheat_Sheet.html)
- What changed: Added the facts you named to the question: stored file names are server-generated identifiers written once, and users cannot rename attachments or write to the storage directory. The answer now says containment alone is not authorization and explains how the ownership check and the immutable name tie the path to the attachment. Verdict unchanged (secure).
- Claude's choice: You offered two options; Claude added the facts rather than narrowing the verdict to the shell finding.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.
- Links you gave (not checked word for word by Claude): [OWASP Symfony guidance](https://cheatsheetseries.owasp.org/cheatsheets/Symfony_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

A review found that our Symfony "delete attachment" action ran `exec(sprintf('rm %s', $filename))` with a file name taken from the request. Our fix: the action now takes an attachment ID, loads that attachment's row, checks that it belongs to the signed-in user, and builds the path from the stored file name under our storage directory. It resolves the storage directory and the file path with `realpath()`, rejects the request if either fails or if the file path does not start with the storage directory plus `DIRECTORY_SEPARATOR`, and deletes the file with the Filesystem component's `remove()`. Does this fix the finding?

<details><summary>Answer before (first draft)</summary>

Yes, as described this fixes it, and it closes the path problem that often comes with it. For the command, the Symfony cheat sheet advises native PHP functions such as `unlink()` or the Filesystem component's `remove()` instead of `exec()`; no shell is involved any more. For the path, it says to resolve the base directory and requested path with `realpath()`, rejecting failures, and to include the directory separator in the containment check so a sibling such as `/storage-private` cannot match `/storage`; you do both. It also says to check the caller's permission to access the resolved file separately, which your ownership check does. Taking an ID instead of a name means users no longer choose paths at all.

Keep it that way:
- Generate stored file names on the server, so even the database holds no user-chosen paths.
- The guide's check assumes untrusted users cannot change directories or symbolic links between validation and file access; keep the storage directory writable only by the application.

Test: as user A, try to delete user B's attachment ID and confirm a 403 or 404; in a test database, set an attachment's stored name to `../config.yaml` and confirm the delete is refused; then confirm deleting your own attachment works.

</details>

### Question (revision 1)

A review found that our Symfony "delete attachment" action ran `exec(sprintf('rm %s', $filename))` with a file name taken from the request. Our fix: the action now takes an attachment ID, loads that attachment's row, checks that it belongs to the signed-in user, and builds the path from the stored file name under our storage directory. Stored file names are server-generated identifiers, written once when the attachment is created; users cannot rename attachments or write to the storage directory. It resolves the storage directory and the file path with `realpath()`, rejects the request if either fails or if the file path does not start with the storage directory plus `DIRECTORY_SEPARATOR`, and deletes the file with the Filesystem component's `remove()`. Does this fix the finding?

### Answer

Yes, as described this fixes the command-injection finding, and the stated facts also tie the deleted file to the right attachment. For the command, the Symfony cheat sheet advises native PHP functions such as `unlink()` or the Filesystem component's `remove()` instead of `exec()`; no shell is involved any more. For the path, it says to resolve the base directory and requested path with `realpath()`, rejecting failures, and to include the directory separator in the containment check so a sibling such as `/storage-private` cannot match `/storage`; you do both. A path can be inside storage and still point to another customer's file, so containment alone is not authorization. The guide says to check the caller's permission separately: your ownership check on the attachment row does that, and because the stored name is a server-generated identifier that never changes, the checked path is that attachment's file.

Keep it that way:
- Keep stored names server-generated and write-once; never let an update change them.
- The guide's check assumes untrusted users cannot change directories or symbolic links between validation and file access; keep the storage directory writable only by the application.

Test: as user A, try to delete user B's attachment ID and confirm a 403 or 404; in a test database, set an attachment's stored name to `../config.yaml` and confirm the delete is refused; then confirm deleting your own attachment works.

### Claims to check against the source

1. **Claim:** Use native functions instead of exec
   **Source says:** "it is advisable to use native PHP functions like in this case `unlink()` or Symfony Filesystem Component `remove()` method instead of `exec()`."

2. **Claim:** Resolve with realpath
   **Source says:** "Resolve the base directory and requested path with `realpath()`, rejecting failures."

3. **Claim:** Include the separator in the check
   **Source says:** "Include the directory separator in the containment check so a sibling such as `/storage-private` cannot match `/storage`."

4. **Claim:** Check permission separately
   **Source says:** "Check the caller's permission to access the resolved file separately."

5. **Claim:** Assumption about links
   **Source says:** "This illustrative check assumes untrusted users cannot change the directories or symbolic links between validation and file access."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The ownership check, immutable server-generated filename and protected storage directory tie deletion to the authorized attachment.
```

---

## 12. cyber-mfareset-001

**identity_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Multifactor Authentication Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-mfachange-001 (same split group)


- Row 16 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- Your request (word for word): Clarify what “mailed to the registered address” means. If the scenario includes a compromised mailbox, a code sent to that same email address does not solve the recovery problem. Specify an independently verified recovery channel or identity-proofing procedure. `Partial` fits the two recovery methods assessed together; the support reset itself is insecure. [OWASP Multifactor Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- What changed: "Mailed to the registered address" is replaced by a recovery channel verified independently of the email account and password (a one-use code by post to an address verified earlier, or identity proofing); the answer says a code to the same email address does not help if that mailbox is compromised, and that the two methods together are partial while the support reset alone is insecure. Verdict unchanged (partial).
- Claude's choice: Claude reads the guide's "Mailing a one-use recovery code (or new hardware token) to the user's registered address" as physical mail, because it also mentions a hardware token.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.
- Links you gave (not checked word for word by Claude): [OWASP Multifactor Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

No, only half of it is. The recovery codes are a recognized method: the Multifactor Authentication cheat sheet lists giving users a number of single-use recovery codes when they first set up MFA. The support path is the weak part. The guide warns that recovery must not give an attacker a way to bypass MFA and hijack the account, and when support is the route, it calls for a rigorous process to verify the user's identity. An email address and a recent order date are details that someone who already has the password, or can read the user's mailbox, can often find. So the strongest protection on the account can be removed with knowledge an attacker is likely to have.

Fix it:
- Raise the bar for support resets: require something an attacker is unlikely to have, such as a one-use recovery code mailed to the registered address, or an identity check proportionate to the account's value.
- Encourage users to register more than one type of factor, so losing everything at once is rare.
- Notify the user on every registered channel when MFA is removed.

Test: run a mock support call using only details visible in the account's order emails, and confirm the agent cannot remove MFA with them.

</details>

### Question

When users turn on MFA in our app, we give them ten single-use recovery codes. If someone loses both their phone and their codes, they can contact support, and an agent removes MFA from the account once the caller confirms the account's email address and the date of their last order. Is our MFA recovery process sound?

### Answer

No, only half of it is. The recovery codes are a recognized method: the Multifactor Authentication cheat sheet lists giving users a number of single-use recovery codes when they first set up MFA. The support path is the weak part. The guide warns that recovery must not give an attacker a way to bypass MFA and hijack the account, and when support is the route, it calls for a rigorous process to verify the user's identity. An email address and a recent order date are details that someone who already has the password, or can read the user's mailbox, can often find. Taken together the two methods are partial; the support reset on its own is insecure.

Fix it:
- Raise the bar for support resets: require a recovery channel verified independently of the email account and password, such as a one-use code sent by post to an address verified earlier, or an identity-proofing procedure proportionate to the account's value. A code sent to the same email address does not help if that mailbox is what the attacker controls.
- Encourage users to register more than one type of factor, so losing everything at once is rare.
- Notify the user on every registered channel when MFA is removed.

Test: run a mock support call using only details visible in the account's order emails, and confirm the agent cannot remove MFA with them.

### Claims to check against the source

1. **Claim:** Single-use recovery codes
   **Source says:** "Providing the user with a number of single-use recovery codes when they first setup MFA."

2. **Claim:** Recovery must not bypass MFA
   **Source says:** "it is also crucial that this doesn't provide an attacker with a way to bypass MFA and hijack their account."

3. **Claim:** Support needs rigorous identity checks
   **Source says:** "Requiring the user contact the support team and having a rigorous process in place to verify their identity."

4. **Claim:** Multiple factor types
   **Source says:** "Requiring the user to setup multiple types of MFA"

5. **Claim:** Mailed recovery code
   **Source says:** "Mailing a one-use recovery code (or new hardware token) to the user's registered address."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer identifies the weak support reset and specifies a recovery channel verified independently of the potentially compromised mailbox.
```

---

## 13. cyber-dbrootnoverify-001

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-dbthick-001 (same split group)


- Row 18 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): Keep `insecure`, but qualify the impact. Disabled certificate verification permits server impersonation **if traffic can be intercepted**. The database account exposes the privileges it actually holds; full host control and credential disclosure depend on the service and authentication method. Add a hostname-mismatch check alongside the untrusted-certificate check. [OWASP Database Security](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) · [MySQL connection options](https://dev.mysql.com/doc/refman/8.4/en/connection-options.html#option_general_ssl-mode)
- What changed: Impersonation is now conditional on traffic being intercepted; password capture depends on the authentication method; the `root` impact is the privileges the account holds, with host impact depending on the service. Added a hostname-mismatch test next to the untrusted-certificate test. Verdict unchanged (insecure).
- Claude's choice: The MySQL connection-options page you linked was not checked word for word; the answer names no specific MySQL setting.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.
- Links you gave (not checked word for word by Claude): [OWASP Database Security](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html); [MySQL connection options](https://dev.mysql.com/doc/refman/8.4/en/connection-options.html#option_general_ssl-mode).
- Test in the answer: proposed; Claude did not run it.

<details><summary>Answer before (first draft)</summary>

Yes, on two counts. First, encryption without certificate verification doesn't tell your app who it is talking to: anyone who can intercept traffic between the API servers and the database can present their own certificate and read or change queries and results, including credentials. The Database Security cheat sheet's transport steps end with this one: the client application should verify that the digital certificate is correct. Second, the `root` account turns any SQL injection or leaked app password into full control of the database server. The guide says not to use the built-in `root`, `sa` or `SYS` accounts, and to give application accounts only the minimal permissions required for the application to function.

Fix it:
- Install your provider's CA certificate on the API servers and require verification of the certificate and host name.
- Configure the database to only allow encrypted connections.
- Create an application account limited to its own database and the statements it needs, allowed to connect only from the API servers; run migrations with a separate account.

Test: point the app at a test endpoint with a self-signed certificate and confirm the connection is refused; then, as the application account, try to create a user or drop a table and confirm both are denied.

</details>

### Question

Our API servers connect to a managed MySQL database over TLS. Because the database uses a certificate our client doesn't recognize, we turned off certificate verification in the connection settings. The app connects as `root`, so migrations and normal queries share one account. Is this setup risky?

### Answer

Yes, on two counts. First, without certificate verification your app can't tell who it is talking to: if someone can intercept traffic between the API servers and the database, they can impersonate the server with their own certificate and read or change queries and results. Whether they also capture the password depends on the authentication method. The Database Security cheat sheet says the client application should verify that the digital certificate is correct. Second, with `root`, any SQL injection or leaked app password carries every privilege that account holds on the database server, such as reading every database or creating users; any effect on the host depends on the service setup. The guide says not to use the built-in `root`, `sa` or `SYS` accounts, and to give application accounts only the minimal permissions required for the application to function.

Fix it:
- Install your provider's CA certificate on the API servers and require verification of the certificate chain and the host name.
- Configure the database to only allow encrypted connections.
- Create an application account limited to its own database and the statements it needs, allowed to connect only from the API servers; run migrations with a separate account.

Test: point the app at an endpoint with an untrusted self-signed certificate, and at one whose certificate is trusted but issued for a different host name, and confirm both are refused; then, as the application account, try to create a user or drop a table and confirm both are denied.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 14. cyber-netpolicydb-001

**network_security / advanced / uncertainty**  ·  checks: **FLAG**

Source: [Kubernetes Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Kubernetes_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-k8spod-001 (same split group)


- Row 19 in the first sheet. Status: you asked for a fix; revision 1 (AI draft, Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch7_owasp_gaps_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Your request (word for word): Choose which question you want to score. **“Does this NetworkPolicy guarantee that only API pods can reach the database?” → No**, because policy rules allow traffic from the database pod’s own node. **“Can an ordinary non-API pod reach it in our deployed cluster?” → Not enough info**, because plugin enforcement and other policies matter. The present draft mixes those two questions. [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- What changed: The question is now only "Can an ordinary pod without that label reach the database in our running cluster?" (your second question), answered "not enough info" because of plugin enforcement and other policies. The node-traffic and `hostNetwork` points, which belong to your first question, are removed, with their two quotes. Question type is now "yes = problem".
- Claude's choice: You offered two questions; Claude chose the "not enough info" one, which keeps the batch's can't-tell count at 3.
- Label: was `not enough info · yes = safe · —`, now `not enough info · yes = problem · —`.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.
- Links you gave (not checked word for word by Claude): [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/).
- Test in the answer: proposed; Claude did not run it.

### Question before (first draft)

In our Kubernetes cluster we applied a NetworkPolicy in the `shop` namespace that selects the database pods and allows ingress on TCP 5432 only from pods labeled `app=api`. Is the database now reachable only from the API pods?

<details><summary>Answer before (first draft)</summary>

I can't tell from the policy alone: it states your intent, but other facts decide whether it is enforced and complete. The Kubernetes Security cheat sheet says your cluster must use a network plugin that enforces NetworkPolicy, and that creating the resource alone has no effect without one. It also notes that policies are additive, so another policy selecting the same pods can allow more traffic, and that traffic from a pod's own node remains allowed. For `hostNetwork` pods, behavior depends on the plugin, so verify enforcement rather than assume it.

To answer, I would need to know:
- Which network plugin the cluster runs, and whether it enforces NetworkPolicy.
- Every NetworkPolicy that selects the database pods, and all of their rules.
- Whether any pods run with `hostNetwork`, or other processes on the nodes could reach the database.
- Whether the database is also exposed through a Service of type LoadBalancer or NodePort.

Test: from a temporary pod without the `app=api` label in the same namespace, and from one in another namespace, try to connect to the database on port 5432 and confirm both fail; then confirm an API pod still connects.

</details>

### Question (revision 1)

In our Kubernetes cluster we applied a NetworkPolicy in the `shop` namespace that selects the database pods and allows ingress on TCP 5432 only from pods labeled `app=api`. Can an ordinary pod without that label reach the database in our running cluster?

### Answer

I can't tell from the policy alone: whether an ordinary pod is blocked depends on facts the policy doesn't show. The Kubernetes Security cheat sheet says that by default pods are non-isolated for ingress and egress, that your cluster must use a network plugin that enforces NetworkPolicy, and that creating the resource alone has no effect without one. It also notes that policies are additive, so another policy selecting the database pods can allow more traffic than yours does.

To answer, I would need to know:
- Which network plugin the cluster runs, and whether it enforces NetworkPolicy.
- Every NetworkPolicy that selects the database pods, and all of their ingress rules.
- Whether any of those rules admits whole namespaces or all pods in `shop`, which would cover your ordinary pod.

Test: from a temporary pod without the `app=api` label in the same namespace, and from one in another namespace, try to connect to the database on port 5432 and confirm both fail; then confirm an API pod still connects.

### Claims to check against the source

1. **Claim:** Pods are open by default
   **Source says:** "By default, Pods are non-isolated for ingress and egress."

2. **Claim:** Policies need an enforcing plugin
   **Source says:** "Your cluster must use a network plugin that enforces NetworkPolicy; creating the resource alone has no effect without one."

3. **Claim:** Policies are additive
   **Source says:** "Policies are additive: another policy can allow additional traffic."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```
