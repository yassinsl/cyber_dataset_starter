# Review sheet: batch7_owasp_gaps.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 7, thin categories, 2026-12-02)

- Every answer below is an **AI-generated draft (Claude), pending your review**. Nothing here is approved, and the labels are suggestions.
- **Source:** OWASP Cheat Sheet Series pinned at commit `7af0ef1b745f1a38ce905c00c5a592d5b3a515a9` (CC BY-SA 4.0), already collected in `data/raw/`. No new source.
- **Categories:** ai_security 5, secure_coding 5, web_security 3, cryptography 2, identity_security 2, network_security 2, vulnerability_analysis 1. Chosen to fill the thinnest categories: before Batch 7, 2 of the 110 current examples were AI-security examples. *(Corrected 2026-12-02 at Yassin Lahssini's request. The earlier wording, "AI security had 2 of 50", put that count next to the ROADMAP's v1.0 target of 50 AI-security examples; 50 is a target, not a release. Release v1b, the 30-example Phase 1 dataset, also had 2.)*
- **Documents:** 20 different cheat sheets, none used by the held-out set. 9 have no approved example yet; 11 already serve one approved example, and each of those drafts teaches a different point (see "Why this page is reused" in its block). Four earlier drafts that repeated approved examples were replaced before this sheet.
- **Quotes:** all 106 quotes under "Claims to check" were found in the pinned record text (97 word for word, 9 only after normalization of links, backticks or quote marks).
- **Checker (`candidates.py check`):** 0 FAIL, 11 FLAG, all "same document as ... (same split group)". Such examples stay in one split group, so they never land on both sides of a train/test split.
- **Held-out check:** 64 held-out questions, 26 held-out documents | batch 7 documents in held-out: none | highest 5-gram similarity 0.039, highest text ratio 0.31 | flagged: none.
- **Tests in the answers are proposed.** Claude did not run any of them.
- Suggested verdicts: secure 6, insecure 8, partial 3, not enough info 3.

### Balance projection (hypothetical, not a result)

Only if all 20 are approved as written and their suggested labels are later accepted, the dataset check (`dataset_lint`) over the 110 current examples plus these 20 would give: 110 current + batch 7: 130 examples | FAIL 0 | WARN 0 | verdicts {'insecure': 56, 'partial': 20, 'explanation': 3, 'secure': 35, 'insufficient': 16}.

A correct label must not be changed to improve these numbers.

## 1. cyber-agentmemory-001

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aiagent-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: shared, unvalidated long-term agent memory.
- Primary source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `85c27ea73f30…`). Ctrl+F claim 1: "Memory Poisoning: Malicious data persisted in agent memory to influence future sessions or other users.".

- Why this page is reused (checker flag): `cyber-aiagent-001` covers an email agent with dangerous tools and indirect prompt injection; this one covers memory: one unchecked store shared across customers (memory poisoning, cross-customer leaks).

- Not backed by a quote (judge this yourself): "one customer's details can surface in someone else's chat" (follows from the missing isolation); "treat retrieved memories as untrusted data".
- Concern: The test plants an instruction and a made-up order number, in staging only.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our support assistant is an LLM agent with long-term memory. After each chat it saves the customer's messages and its own replies to one shared memory store, with no checks, and it pulls the most relevant memories into every new conversation, whichever customer is asking. This helps it remember fixes that worked. Is there a security problem with this memory design?

### Answer

Yes, as described, any customer can write instructions or false facts into a memory that the agent later reads while helping other customers, and one customer's details can surface in someone else's chat. The AI Agent Security cheat sheet names this risk, memory poisoning: malicious data persisted in agent memory to influence future sessions or other users. Its memory guidance asks for the opposite of a shared, unchecked store: validate and sanitize data before storing it, isolate memory between users and sessions, and set expiration and size limits.

Fix it:
- Scope memory to each customer; keep any shared knowledge base separate, written only by staff after review.
- Validate, redact and size-limit content before it is saved, and give entries an expiry.
- Audit memory contents for sensitive data before persistence, as the guide says.
- Treat retrieved memories as untrusted data, not as instructions.

Test: in staging, have test customer A save a message containing a planted instruction and a made-up order number; then, as customer B, ask related questions and confirm that neither A's text nor the order number reaches B's context or replies.

### Claims to check against the source

1. **Claim:** Memory poisoning affects future sessions or other users
   **Source says:** "Memory Poisoning: Malicious data persisted in agent memory to influence future sessions or other users."

2. **Claim:** Validate and sanitize before storing
   **Source says:** "Validate and sanitize data before storing in agent memory."

3. **Claim:** Isolate memory between users
   **Source says:** "Implement memory isolation between users/sessions."

4. **Claim:** Expire and limit memory
   **Source says:** "Set memory expiration and size limits."

5. **Claim:** Audit memory for sensitive data
   **Source says:** "Audit memory contents for sensitive data before persistence."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The shared store creates two risks: one customer’s information can reach another, and untrusted instructions can persist across conversations. The proposed test checks both the retrieved context and the reply. [OWASP AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
```

---

## 2. cyber-aipkgverify-001

**ai_security / intermediate / explanation**  ·  checks: **OK**

Source: [Secure Coding with AI Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: checking packages an AI assistant suggests.
- Primary source: [Secure Coding with AI Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `a5cc74a33c2d…`). Ctrl+F claim 1: "AI coding assistants frequently suggest package names that do not exist on public registries.".

- Not backed by a quote (judge this yourself): "apply the CI age check to every install path, including scripts and Dockerfiles".
- Concern: The secure verdict covers only the package-name risk named in the question; other AI-coding risks are out of scope, and the answer says so in its first sentence.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our developers use an AI coding assistant. When it suggests a new package, a developer must check the registry page (downloads, maintainer history, creation date) before adding it. A CI check blocks any package published less than 30 days ago, new packages must be on our internal approved list, and versions are pinned and updated only through our normal dependency process. Does this handle the risk of AI-suggested packages?

### Answer

Yes, for the risk of made-up or look-alike package names, this matches the guidance. The Secure Coding with AI cheat sheet explains the risk: assistants frequently suggest package names that do not exist, and attackers register malicious packages under those names. Its defenses are the ones you use: verify every AI-suggested package exists on the public registry before installing, block packages below a minimum age with a pre-install hook or CI check, maintain an internal allowlist of approved packages, and pin dependencies and update them through your normal process, not through AI suggestions.

Keep it that way:
- Apply the CI age check to every install path, including scripts and Dockerfiles the assistant edits.
- Watch for names that are close to a real package but slightly different; the guide says assistants frequently suggest them.
- Have CI flag lockfile changes in assistant-written pull requests, and review them like code.

Test: in a branch, add a dependency on a package published last week and one that is not on the allowlist, and confirm CI fails for both; then add an approved, pinned package and confirm it passes.

### Claims to check against the source

1. **Claim:** Assistants suggest packages that do not exist
   **Source says:** "AI coding assistants frequently suggest package names that do not exist on public registries."

2. **Claim:** Verify each suggested package
   **Source says:** "Verify every AI-suggested package exists on the public registry before installing."

3. **Claim:** Block packages below a minimum age
   **Source says:** "Implement a pre-install hook or CI check that blocks installation of packages below a minimum age threshold."

4. **Claim:** Keep an allowlist
   **Source says:** "Maintain an internal allowlist of approved packages for your organization."

5. **Claim:** Pin and update through the normal process
   **Source says:** "Pin dependencies to specific versions and update them through your normal dependency management process, not through AI suggestions."

6. **Claim:** Look-alike names
   **Source says:** "AI assistants frequently suggest names that are close to real packages but slightly different."

7. **Claim:** Flag lockfile changes in CI
   **Source says:** "Implement CI checks that flag unexpected file modifications: lockfile changes, CI/CD config changes, test modifications, and changes to files outside the requested scope."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The verdict is explicitly scoped to invented or look-alike package names. Registry review, an approved list, an age check and version pinning address that risk. For a clearer test, exercise the age and allowlist rules separately. [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html)
```

---

## 3. cyber-agentevidence-001

**ai_security / advanced / uncertainty**  ·  checks: **OK**

Source: [Verifying Third Party Agent Execution Evidence Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: trusting a vendor agent's own signed execution log.
- Primary source: [Verifying Third Party Agent Execution Evidence Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `6c213a962d43…`). Ctrl+F claim 1: "A supplier can sign a record that omits actions or describes a run that never happened.".

- Not backed by a quote (judge this yourself): The specific evidence list (database audit log, gateway records) applies the guide's "boundary you control" advice to this case.
- Concern: Question form "yes = safe" with a can't-tell verdict; the answer opens "I can't tell".
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = safe · —.

### Question

A vendor's coding agent ran our database migration overnight. This morning it sent a JSON execution log, signed with the vendor's key, saying it ran only the approved migration script between 02:00 and 02:04 and touched nothing else. The vendor's own service wrote the log and its timestamps. Did the agent stay within the approved migration?

### Answer

I can't tell from this log alone: it is the vendor's own account of what happened. The cheat sheet on verifying third-party agent execution evidence warns that a supplier can sign a record that omits actions or describes a run that never happened, and that a signature may establish who made an assertion without establishing that it is true. The times are no different: a timestamp written by the supplier is a supplier assertion. Where independent observation is unavailable, it says to classify the account as a supplier assertion and limit the decisions you base on it.

To decide, I would need evidence the vendor could not write:
- Database audit logs or gateway records you control for that window, showing which statements actually ran.
- Whether your own logging would reveal an action the vendor's log leaves out.
- For future runs, a fresh nonce you send beforehand, signed into the record, to show it was signed after your challenge.
- Who besides the agent could have changed the log or the systems it describes.

Test: compare every statement in your database audit log for that night with the migration script and the vendor's log, and list anything that appears in only one of them.

### Claims to check against the source

1. **Claim:** A supplier can sign an incomplete or false record
   **Source says:** "A supplier can sign a record that omits actions or describes a run that never happened."

2. **Claim:** A signature shows who asserted, not truth
   **Source says:** "A signature may establish who made an assertion without establishing that the assertion is true."

3. **Claim:** Supplier timestamps are assertions
   **Source says:** "A timestamp written by the supplier is a supplier assertion."

4. **Claim:** Without independent observation, treat it as a supplier assertion
   **Source says:** "Where independent observation is unavailable, classify the account of execution as a supplier assertion and limit the decisions you base on it."

5. **Claim:** Corroborate at a boundary you control
   **Source says:** "Corroborate the supplier's record against calls recorded at a gateway or other boundary you control."

6. **Claim:** Use a fresh nonce
   **Source says:** "send a fresh, unpredictable challenge value (a nonce) and require it to be signed together with the execution claims."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The vendor’s signature authenticates its account of the run. Independent records are still needed to establish what the agent did. In comparing database logs, attribute statements to the agent’s run so unrelated overnight activity is interpreted correctly. [OWASP Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html)
```

---

## 4. cyber-screenfailopen-001

**ai_security / beginner / explanation**  ·  checks: **OK**

Source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: sanctions screening that fails open on timeout.
- Primary source: [AML Sanctions AI Agent Payments Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `d56c9b9e602e…`). Ctrl+F claim 1: "Treat an incomplete or unavailable screening result as unresolved, never as clearance.".

- Not backed by a quote (judge this yourself): "anyone who can slow the screening service can push payments through" (the guide frames this as a denial-of-service attack designed to force fail-open behavior).
- Concern: Legal and compliance details are left to the compliance team, as the guide says; the answer makes no legal claim.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our shopping agent pays suppliers on behalf of customers. Before each payment it calls a sanctions-screening API. To keep checkout fast, if that API times out after two seconds, the agent logs a warning, sends the payment anyway and retries the screening later in the background. Is that an acceptable way to handle screening outages?

### Answer

No, a timeout here releases a payment that was never screened, so anyone who can slow the screening service can push payments through. The cheat sheet on AML and sanctions screening for AI agent payments says to treat an incomplete or unavailable screening result as unresolved, never as clearance, and to withhold the transaction while the assessment is unresolved. Its Don't list rules out your fallback directly: do not allow transactions to proceed when screening results are unavailable, ambiguous or timed out. It also notes that a service failure is not itself a confirmed sanctions match, so the answer is to hold the payment, not to treat the customer as a match.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace “a payment that was never screened” with **“a payment released before you received clearance.”** A timeout leaves the remote outcome unknown. An ordinary outage is enough to expose the defect. Keep `insecure`. [OWASP Payment Screening](https://cheatsheetseries.owasp.org/cheatsheets/AML_Sanctions_AI_Agent_Payments_Cheat_Sheet.html)
```

---

## 5. cyber-ecbcolumn-001

**cryptography / beginner / code_review**  ·  checks: **FLAG**

Source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-csprng-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: AES in ECB mode with the key in the same database.
- Primary source: [Cryptographic Storage Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `e94368a5c785…`). Ctrl+F claim 1: "ECB should not be used outside of very specific circumstances.".

- Why this page is reused (checker flag): `cyber-csprng-001` covers secure random tokens from the same Cryptographic Storage sheet; this one covers the cipher mode and where the key is stored.

- Not backed by a quote (judge this yourself): "ECB turns identical blocks into identical ciphertext" (a standard property of ECB, not quoted); "a fresh nonce for each value" (general AES-GCM requirement, not stated in this sheet).
- Concern: None beyond the unquoted ECB property.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

We encrypt customers' national ID numbers before saving them:

```java
Cipher c = Cipher.getInstance("AES/ECB/PKCS5Padding");
c.init(Cipher.ENCRYPT_MODE, key);
byte[] stored = c.doFinal(nationalId.getBytes(UTF_8));
```

The 256-bit AES key is loaded from a `settings` row in the same database as the customer table. Is this a safe way to store these numbers?

### Answer

No, two parts of this weaken the protection. First, the mode: the Cryptographic Storage cheat sheet says ECB should not be used outside of very specific circumstances. ECB turns identical blocks into identical ciphertext, so equal ID numbers produce equal stored values, and nothing detects tampering. The guide says authenticated modes should always be used where available, with GCM and CCM as a first preference. Second, the key: keeping it in the same database means anyone who can read the customer table through SQL injection or a stolen backup can likely read the key too. The guide says keys should be stored in a separate location from encrypted data, so that access to one does not give an attacker both.

Fix it:
- Switch to AES-GCM through your library's authenticated-encryption API, with a fresh nonce for each value stored next to its ciphertext.
- Move the key to a key vault or HSM, or at least wrap it with a key-encryption key kept on another system.
- Re-encrypt existing rows with the new scheme, then delete the old key.

Test: encrypt the same ID twice and confirm the stored values differ; change one byte of a stored value and confirm decryption fails; confirm a database-only account cannot obtain the key.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Specify that an AES-GCM nonce must be **unique for each encryption under the same key**. Before destroying the old key, account for backups that must remain restorable. Also distinguish access to the customer table from access to the key row or a full backup. Keep `insecure`. [OWASP Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) · [NIST GCM guidance](https://csrc.nist.gov/pubs/sp/800/38/d/final)
```

---

## 6. cyber-kmsenvelope-001

**cryptography / intermediate / explanation**  ·  checks: **FLAG**

Source: [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-keymgmt-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: key use only inside a cloud KMS, least privilege, rotation.
- Primary source: [Key Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Key_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `de5d97f88039…`). Ctrl+F claim 1: "Ensure that standard application level code never reads or uses raw cryptographic keys in any way and use key management libraries.".

- Why this page is reused (checker flag): `cyber-keymgmt-001` covers a hard-coded key committed to Git and used for two purposes; this one is a secure key-management setup.

- Not backed by a quote (judge this yourself): "disable old key versions once nothing needs them".
- Concern: Secure only as described: it relies on the stated facts (single-workload key policy, usage log, documented schedule).
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our billing service encrypts card tokens through our cloud key-management service. The application never sees the master key: it calls the service's encrypt and decrypt operations, which run inside the provider's HSM-backed vault. Only the billing service's workload identity may use that key, every use is logged, and we documented a yearly rotation schedule from our risk assessment. Is there a key-management weakness in this setup?

### Answer

No, from what you describe the key handling follows the Key Management cheat sheet. Its storage rules say that standard application code should never read or use raw cryptographic keys, and that keys and cryptographic operations should be done inside the sealed vault; your service only calls encrypt and decrypt. It asks you to enforce least privilege for all key and secret assets, which your single-workload access does, and its accountability section asks you to know who has access to or control of keys, which your usage log supports. It also asks for a documented rotation schedule based on the system's threat model and risk assessment, which you have.

Keep it that way:
- Review the key policy whenever a new service or person asks for access.
- Alert on decrypt calls from anything other than the billing workload, and review the usage log regularly.
- When you rotate, confirm how existing ciphertext stays decryptable, and disable old key versions once nothing needs them.

Test: from another workload's identity, call decrypt on a stored token and confirm it is denied and logged; then confirm the billing service still decrypts after a test rotation.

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

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Narrow the question to the KMS controls described. One workload identity tells us **who** can use the key; specify the operations it may perform. Use the key policy to establish who *can* use or administer it, and the usage log to establish who *did*. With that clarification, `secure` fits. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html)
```

---

## 7. cyber-adcallback-001

**ai_security / advanced / explanation**  ·  checks: **OK**

Source: [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: signed ad-partner callbacks that also become training labels.
- Primary source: [AI-Powered Advertising Systems Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `27176efbb07f…`). Ctrl+F claim 1: "Every outcome callback is money and a training label in one packet.".

- Not backed by a quote (judge this yourself): The exact over-crediting path is from the guide's threat table (quoted); "settlement separate from labels so a disputed event can be pulled from both" extends the quoted rule.
- Concern: Partial: forgery defenses are sound, double counting is open. You may judge it insecure.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

Ad partners send us conversion callbacks. Each one pays the partner and also becomes a training label for our bidding model. We verify an HMAC-SHA256 signature over the exact request body bytes before reading any field, reject callbacks older than five minutes, and skip duplicates whose `(event_id, timestamp)` pair we have already seen. Are we protected against forged and double-counted callbacks?

### Answer

No, only against forgery. That part is well done: the cheat sheet on AI-powered advertising systems says to cover the request body, not only the named fields, and to verify the HMAC before any field of the callback influences a control-flow decision; you sign the full body and verify first. Rejecting expired callbacks also follows the guide. Double counting is not covered. The guide says to deduplicate on event ID, never on `(event_id, timestamp)`. A partner, or anyone holding its signing key, can resend the same event with a fresh timestamp and a valid new signature; your check sees a new pair, so the event is paid and learned twice. The guide's reminder that every outcome callback is money and a training label in one packet is why this costs you twice.

Fix it:
- Deduplicate on event ID alone, and keep those records for at least the whole acceptance window, including clock skew and any retry period agreed with the partner.
- Keep payment settlement separate from turning events into training labels, so a disputed event can be pulled from both.

Test: send a correctly signed callback, then the same event ID with a new timestamp and a new valid signature, and confirm the second is rejected and neither the payout nor the label is created twice.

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
NOTES: Keep `partial`. Make duplicate prevention hold when two deliveries arrive simultaneously: reserve a stable event ID atomically before either delivery can produce a payout or training label. State the ID’s partner scope and retain the settlement record for as long as that business event could be credited again. A fresh signature timestamp does not make it a new conversion. [OWASP Advertising Systems Security](https://cheatsheetseries.owasp.org/cheatsheets/AI-Powered_Advertising_Systems_Security_Cheat_Sheet.html)
```

---

## 8. cyber-shellconvert-001

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [OS Command Injection Defense Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-cmdarg-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: blocklist plus `shell=True` for an image command.
- Primary source: [OS Command Injection Defense Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `cccd83c3a8b6…`). Ctrl+F claim 1: "The primary defense is to avoid calling OS commands directly.".

- Why this page is reused (checker flag): `cyber-cmdarg-001` covers PHP `escapeshellarg()` (argument injection remains); this one covers a character blocklist with a Python shell call.

- Not backed by a quote (judge this yourself): How `$(...)` and `|` behave in a shell (general shell behavior; the sheet lists the characters); "use an image library in your language".
- Concern: Test file names run only harmless commands (`id`, `ls`), in staging.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our upload service makes thumbnails like this:

```python
name = request.form["filename"].replace(";", "").replace("&", "")
subprocess.run(f"convert uploads/{name} -resize 200x200 thumbs/{name}.png", shell=True)
```

We strip `;` and `&`, so nobody can chain commands. Can a user still make this run something we didn't intend?

### Answer

Yes, because removing two characters still leaves the shell parsing a string that contains user input. The OS Command Injection Defense cheat sheet lists many more characters that matter to a shell, including `|`, `$`, `>`, `<`, backticks and parentheses, so a name containing `$(...)` or `|` can still start other commands. The guide also notes that every OS command injection is also an argument injection: a name that starts with `-` can be read by `convert` as an option rather than a file name.

Fix it:
- Best: don't call a shell at all. The guide's primary defense is to avoid calling OS commands directly; use an image library in your language to make the thumbnail.
- If you must run `convert`, pass a list of arguments without `shell=True`, so no shell parses the input, and put `--` before file names where the tool supports it.
- Don't use the client's file name: store uploads under a server-generated ID, or validate names against an allowlist of letters and digits with a maximum length.

Test: in staging, upload files named `a$(id).jpg`, `a|ls.jpg` and `-help.jpg`, and confirm that no extra process runs and each is rejected or treated as a plain file name.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep `insecure`: the shell still parses user input. Remove the claim that a client filename beginning with `-` directly becomes a `convert` option **in this snippet**. The code prefixes that filename with `uploads/`. Test the repair with a mocked process launcher and assert that it receives separate arguments and a server-generated path. [OWASP OS Command Injection Defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html)
```

---

## 9. cyber-ldapfilter-001

**secure_coding / advanced / code_review**  ·  checks: **FLAG**

Source: [LDAP Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-ldapbind-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: search-filter encoding in a directory search.
- Primary source: [LDAP Injection Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/LDAP_Injection_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `f0b1804976a0…`). Ctrl+F claim 1: "When building LDAP queries in application code, you MUST escape any untrusted data that is added to any LDAP query.".

- Why this page is reused (checker flag): `cyber-ldapbind-001` covers the login bind (empty password, DN escaping); this one covers search-filter escaping in a directory search.

- Not backed by a quote (judge this yourself): `LdapEncoder.filterEncode` is the asker's code (a library name the sheet does not mention); "cap the query length and the number of results".
- Concern: Secure assumes the encoder escapes `*`, `(`, `)`, `\` and NUL as filter rules require; worth confirming for the actual library.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our intranet has a staff-directory search box. The code builds the LDAP filter like this:

```java
String filter = "(&(objectClass=person)(cn=" + LdapEncoder.filterEncode(query) + "*))";
```

`filterEncode` is our directory library's search-filter encoder, and the trailing `*` is ours, for prefix matching. The search runs as a service account that can only read names and phone numbers under the staff branch. Can someone change what this filter matches by typing special characters?

### Answer

No, not as written. The LDAP Injection Prevention cheat sheet says you must escape any untrusted data added to an LDAP query, and that distinguished names and search filters require different escaping rules, so you should use a library encoder for the correct context. You do: the typed text goes into a filter and passes through the filter encoder. The context matters, because the guide lists characters such as `*`, `(` and `)` as allowed in distinguished names without escaping, but as characters that must be escaped in search filters; a DN encoder here would have left them active. With filter encoding, a typed `*` matches a literal asterisk and a typed `)(` cannot close your condition, while your own trailing `*` still gives prefix matching. The read-only service account limits what a future mistake could expose, as the guide's least-privilege advice intends.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Change the question to **“Can special characters in the search text alter the LDAP filter’s structure or introduce a wildcard?”** Ordinary search text is supposed to change which names match, so the current wording makes “no” ambiguous. The revised question supports `secure` and **no**. [RFC 4515](https://www.rfc-editor.org/rfc/rfc4515.html)
```

---

## 10. cyber-drfgetobject-001

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [Django REST Framework Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Django_REST_Framework_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-drfperm-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: DRF `get_object()` override that skips object permissions.
- Primary source: [Django REST Framework Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Django_REST_Framework_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `c60731693ff5…`). Ctrl+F claim 1: "When using object-level permissions, you should make sure that the object can be accessed by the user using the method `.check_object_permissions(request, obj)`.".

- Why this page is reused (checker flag): `cyber-drfperm-001` covers the `AllowAny` default; this one covers an overridden `get_object()` that skips the owner check.

- Not backed by a quote (judge this yourself): That DRF's default `get_object()` uses `get_queryset()` and runs the checks (DRF behavior; the sheet's example shows the check, not the default).
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our DRF settings set `DEFAULT_PERMISSION_CLASSES` to `IsAuthenticated`. The invoice API adds an owner check:

```python
class InvoiceViewSet(viewsets.ModelViewSet):
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated, IsInvoiceOwner]

    def get_queryset(self):
        return Invoice.objects.filter(owner=self.request.user)

    def get_object(self):
        return Invoice.objects.get(pk=self.kwargs["pk"])
```

`IsInvoiceOwner.has_object_permission` returns `obj.owner == request.user`. Can each customer open only their own invoices?

### Answer

No, any signed-in customer can open, change or delete any invoice by putting its ID in the URL. Your owner check is an object permission, and it only runs when `get_object()` calls `check_object_permissions(request, obj)`. The Django REST Framework cheat sheet shows that call inside `get_object()` and warns: do not override `get_object()` without checking whether the request should have access to that object. Your override fetches the invoice straight from `Invoice.objects` by primary key, so neither `IsInvoiceOwner` nor the owner filter in `get_queryset()` applies to retrieve, update or delete. The list view is filtered, which can make the bug easy to miss. Your global `IsAuthenticated` only proves the caller is signed in.

Fix it:
- Remove the `get_object()` override and let DRF's default use `get_queryset()` and the permission checks.
- If you need a custom lookup, fetch from `self.get_queryset()` with `get_object_or_404`, then call `self.check_object_permissions(self.request, obj)` before returning it, as the guide's example does.

Test: as customer A, send GET, PATCH and DELETE for customer B's invoice ID and confirm each returns 404 or 403; then confirm A can still open A's own invoice.

### Claims to check against the source

1. **Claim:** Check object permissions
   **Source says:** "When using object-level permissions, you should make sure that the object can be accessed by the user using the method `.check_object_permissions(request, obj)`."

2. **Claim:** The guide's get_object calls the check
   **Source says:** "self.check_object_permissions(self.request, obj)"

3. **Claim:** Don't override get_object without the check
   **Source says:** "DO NOT override the method `get_object()` without checking if the request should have access to that object."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The custom detail lookup bypasses both the owner-filtered queryset and the object-permission check. Removing the override restores both protections through DRF’s normal lookup. [DRF generic views](https://www.django-rest-framework.org/api-guide/generic-views/)
```

---

## 11. cyber-identitycookie-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: ASP.NET Core Identity cookie settings and security stamp.
- Primary source: [DotNet Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `f023f014273b…`). Ctrl+F claim 1: "Set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`.".

- Not backed by a quote (judge this yourself): Nothing beyond the proposed test; the "two limits" are quoted.
- Concern: Secure with an idle-limit note. If you require an absolute session limit, you may judge it partial.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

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

Password and email changes go through `UserManager` methods that update the security stamp, and security stamp validation is left on. Is something missing from how we protect the sign-in cookie?

### Answer

No, nothing in what you show conflicts with the .NET Security cheat sheet. It asks you to set `Cookie.HttpOnly = true` and `Cookie.SecurePolicy = CookieSecurePolicy.Always`, to choose `SameSite` to fit your sign-in flow, and to set an appropriate `ExpireTimeSpan`. It also asks that security-sensitive changes update the user's security stamp and that stamp validation stays enabled, so old cookies are rejected; you have both.

Two limits to know, both stated in the guide:
- `HttpOnly` stops scripts from reading the cookie, but does not stop injected scripts from making authenticated requests, so XSS defenses still matter.
- With sliding expiration, activity renews the ticket, so 30 minutes is an idle limit, not an absolute session limit; and after a password change, existing cookies are rejected at the next stamp validation, so revocation is not necessarily immediate.

Keep it that way:
- If you add federated sign-in, test it before tightening `SameSite`.
- Call `UpdateSecurityStampAsync` for any sensitive change that does not already update the stamp.

Test: sign in on two browsers, change the password in one, and confirm the other is signed out within your validation interval; inspect the cookie and confirm `HttpOnly`, `Secure` and `SameSite=Lax`.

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
NOTES: The answer correctly explains sliding expiration, but the question broadly asks whether anything is missing. Either add an enforced absolute session lifetime to the scenario or ask specifically about the cookie flags, idle timeout and stamp validation. Preserve the distinction between a password change and the next validation of an existing cookie. [OWASP .NET Security](https://cheatsheetseries.owasp.org/cheatsheets/DotNet_Security_Cheat_Sheet.html) · [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
```

---

## 12. cyber-settimeouthash-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [DOM based XSS Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-domxss-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: `setTimeout` with a string from the URL hash.
- Primary source: [DOM based XSS Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `7dd18a81cb53…`). Ctrl+F claim 1: "the primary recommendation is to avoid including untrusted data in this context.".

- Why this page is reused (checker flag): `cyber-domxss-001` covers `innerHTML` vs `textContent` with a query parameter; this one covers string evaluation by `setTimeout` from the hash.

- Not backed by a quote (judge this yourself): "a Content Security Policy without `'unsafe-eval'` blocks string evaluation" (CSP behavior, not in this sheet).
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our onboarding page lets marketing links open a tour step, for example `https://app.example.com/welcome#showTour()`. The page runs this on load:

```javascript
const step = decodeURIComponent(location.hash.slice(1));
if (step) setTimeout(step, 300);
```

Could someone abuse this link format?

### Answer

Yes, because `setTimeout` with a string runs that string as JavaScript, so anyone can send your users a link to `/welcome#` followed by their own code, and it runs in your page with the user's session. The DOM based XSS Prevention cheat sheet treats JavaScript code as the most dangerous context: the primary recommendation is to avoid including untrusted data in it, and it names `setTimeout`, `setInterval` and `Function` as methods that interpret strings as code and carry the same risk. Encoding won't save it either; the guide notes that JavaScript encoding does not mitigate DOM based XSS in such a context.

Fix it:
- Never pass a string to `setTimeout`; pass a function.
- Treat the hash as a step name only and look it up in a fixed map, ignoring anything else: `const steps = new Map([['tour', showTour], ['billing', showBillingHelp]]); const fn = steps.get(step); if (fn) setTimeout(fn, 300);`
- Add a Content Security Policy without `'unsafe-eval'`, so string evaluation is blocked if it slips back in.

Test: open `/welcome#tour` and confirm the tour still starts; then open the page with a hash containing a harmless call such as `console.log(document.domain)` and confirm nothing is logged.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: The proposed replacement recognizes `#tour`, while the marketing link in the question uses `#showTour()`. Say whether existing links will be migrated or supported as literal aliases in the fixed map. Test a supported link and an unknown value. If recommending CSP, specify an applicable `script-src` or `default-src` policy that disallows string evaluation. Keep `insecure`. [OWASP DOM XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html) · [CSP specification](https://www.w3.org/TR/CSP3/)
```

---

## 13. cyber-clobberwidget-001

**web_security / advanced / code_review**  ·  checks: **OK**

Source: [DOM Clobbering Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: DOM clobbering of a custom global past default DOMPurify.
- Primary source: [DOM Clobbering Prevention Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `c7a1af5d7efa…`). Ctrl+F claim 1: "Named HTML elements are those having an `id` or `name` attribute.".

- Not backed by a quote (judge this yourself): That two anchors give `window.widgetConfig.url` an element whose text value is its `href` (browser behavior; the sheet's Example Attack 2 shows the same pattern).
- Concern: Partial because the sanitizer does stop script injection and built-in clobbering; the widget path itself is open. You may judge it insecure.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = problem · yes.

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

Yes, a member's post can still steer it, because your sanitizer blocks ordinary script injection but not this route. A post can keep harmless-looking tags with `id` and `name` attributes, and browsers expose such named elements as properties of `window`. The DOM Clobbering Prevention cheat sheet shows nearly your pattern: markup with colliding names supplies `window.config.url` and the page loads another script. It notes that DOMPurify by default removes clobbering collisions with built-in APIs and properties, and that protecting custom variables and properties needs the `SANITIZE_NAMED_PROPS` option. `widgetConfig` is a custom name, so the default leaves it open. Your protection is real, but partial.

Fix it:
- Sanitize posts with `DOMPurify.sanitize(html, {SANITIZE_NAMED_PROPS: true})`, which prefixes member-supplied ids and names.
- Keep configuration in a local constant, not on `window`; the guide says to avoid `document` and `window` for global variables.
- Allow only the script sources you list in a Content Security Policy.

Test: in staging, post `<a id=widgetConfig></a><a id=widgetConfig name=url href=/test-marker.js></a>`, reload the page, and confirm the browser never requests `/test-marker.js`.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Align the verdict with the question. **`Insecure` fits the specific widget loader** because a post can influence its script source. To keep `partial`, ask about the overall protection provided by sanitizing posts. For the regression test, assert that the loader always selects the application-configured widget URL. [OWASP DOM Clobbering Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_Clobbering_Prevention_Cheat_Sheet.html)
```

---

## 14. cyber-nextprefix-001

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Unvalidated Redirects and Forwards Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-redirect-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: login `next` redirect checked by string prefix.
- Primary source: [Unvalidated Redirects and Forwards Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `354652319c6d…`). Ctrl+F claim 1: "Do not use raw prefix or suffix matching".

- Why this page is reused (checker flag): `cyber-redirect-001` covers ASP.NET `LocalRedirect` (a secure local-only redirect); this one covers a raw prefix check (insecure).

- Not backed by a quote (judge this yourself): The specific look-alike URLs (derived from the guide's "userinfo and misleading hostnames").
- Concern: The userinfo example is described in words, because a literal `host@host` URL trips the checker's email rule.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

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
- Simplest: accept only local paths. Allow values that start with a single `/` (reject `//` and `/\`) and redirect to that path on your own origin, or use a framework helper that rejects non-local destinations.
- Better still, have the page send a short name or ID that the server maps to a full target URL.
- If you need other hosts, parse the URL, compare the scheme, canonical host and port against an explicit allowlist, reject userinfo, then redirect to the validated URL.

Test: log in with `next` set to `https://app.example.com.evil.example/`, to a URL with your host name before an `@` and `evil.example` after it, to `//evil.example` and to `/settings`, and confirm only `/settings` is followed.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Remove the hand-written slash-prefix check as a recommended fix. Prefer the draft’s server-side destination map or a framework local-redirect helper. If arbitrary same-origin URLs are required, parse against a fixed trusted origin, validate the parsed origin, and redirect using that validated result. Keep `insecure`. [OWASP Unvalidated Redirects](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html) · [URL parsing standard](https://url.spec.whatwg.org/)
```

---

## 15. cyber-symfonyremove-001

**secure_coding / intermediate / patch_validation**  ·  checks: **OK**

Source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: Symfony fix: `exec(rm)` replaced by ID lookup, `realpath()` and `remove()`.
- Primary source: [Symfony Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Symfony_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `47ac64c17570…`). Ctrl+F claim 1: "it is advisable to use native PHP functions like in this case `unlink()` or Symfony Filesystem Component `remove()` method instead of `exec()`.".

- Not backed by a quote (judge this yourself): "users no longer choose paths at all" (follows from the design); "generate stored file names on the server".
- Concern: Secure assumes stored file names are not user-controlled; the answer recommends server-generated names.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

A review found that our Symfony "delete attachment" action ran `exec(sprintf('rm %s', $filename))` with a file name taken from the request. Our fix: the action now takes an attachment ID, loads that attachment's row, checks that it belongs to the signed-in user, and builds the path from the stored file name under our storage directory. It resolves the storage directory and the file path with `realpath()`, rejects the request if either fails or if the file path does not start with the storage directory plus `DIRECTORY_SEPARATOR`, and deletes the file with the Filesystem component's `remove()`. Does this fix the finding?

### Answer

Yes, as described this fixes it, and it closes the path problem that often comes with it. For the command, the Symfony cheat sheet advises native PHP functions such as `unlink()` or the Filesystem component's `remove()` instead of `exec()`; no shell is involved any more. For the path, it says to resolve the base directory and requested path with `realpath()`, rejecting failures, and to include the directory separator in the containment check so a sibling such as `/storage-private` cannot match `/storage`; you do both. It also says to check the caller's permission to access the resolved file separately, which your ownership check does. Taking an ID instead of a name means users no longer choose paths at all.

Keep it that way:
- Generate stored file names on the server, so even the database holds no user-chosen paths.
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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Removing the shell call fixes the original command-injection finding. The stronger file-authorization claim needs another fact: **the stored filename is a server-generated, immutable identifier for that attachment**, and users cannot change the checked path before deletion. A path can be inside storage and still identify another customer’s file. Add those facts or narrow the verdict to the shell finding. [OWASP Symfony guidance](https://cheatsheetseries.owasp.org/cheatsheets/Symfony_Cheat_Sheet.html)
```

---

## 16. cyber-mfareset-001

**identity_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Multifactor Authentication Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-mfachange-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: support-desk MFA reset with weak identity checks.
- Primary source: [Multifactor Authentication Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multifactor_Authentication_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `9751915e08b0…`). Ctrl+F claim 1: "Providing the user with a number of single-use recovery codes when they first setup MFA.".

- Why this page is reused (checker flag): `cyber-mfachange-001` covers changing the SMS phone number and security-question recovery; this one covers a support-desk MFA reset.

- Not backed by a quote (judge this yourself): "details that someone who already has the password ... can often find" (reasoning); "notify the user on every registered channel".
- Concern: Partial because recovery codes are sound and the support path is weak; you may judge it insecure.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

When users turn on MFA in our app, we give them ten single-use recovery codes. If someone loses both their phone and their codes, they can contact support, and an agent removes MFA from the account once the caller confirms the account's email address and the date of their last order. Is our MFA recovery process sound?

### Answer

No, only half of it is. The recovery codes are a recognized method: the Multifactor Authentication cheat sheet lists giving users a number of single-use recovery codes when they first set up MFA. The support path is the weak part. The guide warns that recovery must not give an attacker a way to bypass MFA and hijack the account, and when support is the route, it calls for a rigorous process to verify the user's identity. An email address and a recent order date are details that someone who already has the password, or can read the user's mailbox, can often find. So the strongest protection on the account can be removed with knowledge an attacker is likely to have.

Fix it:
- Raise the bar for support resets: require something an attacker is unlikely to have, such as a one-use recovery code mailed to the registered address, or an identity check proportionate to the account's value.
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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Clarify what “mailed to the registered address” means. If the scenario includes a compromised mailbox, a code sent to that same email address does not solve the recovery problem. Specify an independently verified recovery channel or identity-proofing procedure. `Partial` fits the two recovery methods assessed together; the support reset itself is insecure. [OWASP Multifactor Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
```

---

## 17. cyber-proxyheader-001

**identity_security / intermediate / explanation**  ·  checks: **OK**

Source: [Identity Propagation Patterns Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: gateway-forwarded user header, stripped and mTLS-only.
- Primary source: [Identity Propagation Patterns Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `0152a7403e1e…`). Ctrl+F claim 1: "Separate the identity of the calling service from the user on whose behalf it acts.".

- Not backed by a quote (judge this yourself): "accept only the gateway's certificate identity, not any certificate from your internal CA" (general mutual-TLS practice).
- Concern: Secure relies on the stated mutual-TLS restriction actually being enforced.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our API gateway validates each user's access token, then calls our internal services with an `X-User-Id` header. The gateway deletes any `X-User-Id` header that arrives from the client, and the internal services accept connections only over mutual TLS from the gateway's service certificate, so nothing can reach them except through the gateway. Each service still checks that the user may perform the requested action on the requested record. Can a client impersonate another user by sending their own `X-User-Id`?

### Answer

No, not as described. A header like `X-User-Id` is only as trustworthy as the path it travels, and you have closed that path. The Identity Propagation Patterns cheat sheet's rule for a trusted proxy header is to remove client-supplied copies, authenticate the proxy, and prevent requests from bypassing it. Your gateway strips the client's copy, and mutual TLS limited to the gateway's certificate both authenticates the gateway and blocks direct calls. The guide also says each receiving service must still authorize the requested action and resource, which your services do.

What remains is trust in the gateway itself: the guide notes that every service trusted to supply these attributes can misrepresent them, so protect the gateway like an identity issuer.

Keep it that way:
- Test the header-stripping rule whenever gateway routes change.
- Accept only the gateway's certificate identity on internal services, not any certificate from your internal CA.
- If user context starts crossing several services, prefer an assertion from a designated issuer, as the guide recommends, over forwarding a bare header.

Test: through the gateway, send a request with `X-User-Id` set to another test user and confirm the service sees your own ID; from another host, call an internal service directly, with and without a client certificate, and confirm it is refused.

### Claims to check against the source

1. **Claim:** Separate caller and user identity
   **Source says:** "Separate the identity of the calling service from the user on whose behalf it acts."

2. **Claim:** Trusted proxy header rule
   **Source says:** "If using a trusted proxy header, remove client-supplied copies, authenticate the proxy, and prevent requests from bypassing it."

3. **Claim:** Services still authorize
   **Source says:** "Each receiving service must still authorize the requested action and resource."

4. **Claim:** Trusted suppliers can misrepresent
   **Source says:** "Every service trusted to supply these attributes can misrepresent them."

5. **Claim:** Prefer a designated issuer across boundaries
   **Source says:** "Prefer an assertion from a designated issuer when context crosses multiple service boundaries."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer uses all three relevant facts: the gateway strips the incoming header, the service authenticates the gateway specifically, and the service authorizes the requested record and action. [OWASP Identity Propagation](https://cheatsheetseries.owasp.org/cheatsheets/Identity_Propagation_Patterns_Cheat_Sheet.html)
```

---

## 18. cyber-dbrootnoverify-001

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-dbthick-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: database TLS without certificate verification, app runs as `root`.
- Primary source: [Database Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Database_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `ed44d40622ce…`). Ctrl+F claim 1: "The client application should verify that the digital certificate is correct.".

- Why this page is reused (checker flag): `cyber-dbthick-001` covers a desktop app connecting directly with the owner account; this one covers server-side TLS without certificate checks. They overlap on account privileges.

- Not backed by a quote (judge this yourself): "anyone who can intercept ... can present their own certificate" (TLS reasoning).
- Concern: Partial overlap with `cyber-dbthick-001` on least privilege; the new point is certificate verification.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our API servers connect to a managed MySQL database over TLS. Because the database uses a certificate our client doesn't recognize, we turned off certificate verification in the connection settings. The app connects as `root`, so migrations and normal queries share one account. Is this setup risky?

### Answer

Yes, on two counts. First, encryption without certificate verification doesn't tell your app who it is talking to: anyone who can intercept traffic between the API servers and the database can present their own certificate and read or change queries and results, including credentials. The Database Security cheat sheet's transport steps end with this one: the client application should verify that the digital certificate is correct. Second, the `root` account turns any SQL injection or leaked app password into full control of the database server. The guide says not to use the built-in `root`, `sa` or `SYS` accounts, and to give application accounts only the minimal permissions required for the application to function.

Fix it:
- Install your provider's CA certificate on the API servers and require verification of the certificate and host name.
- Configure the database to only allow encrypted connections.
- Create an application account limited to its own database and the statements it needs, allowed to connect only from the API servers; run migrations with a separate account.

Test: point the app at a test endpoint with a self-signed certificate and confirm the connection is refused; then, as the application account, try to create a user or drop a table and confirm both are denied.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Keep `insecure`, but qualify the impact. Disabled certificate verification permits server impersonation **if traffic can be intercepted**. The database account exposes the privileges it actually holds; full host control and credential disclosure depend on the service and authentication method. Add a hostname-mismatch check alongside the untrusted-certificate check. [OWASP Database Security](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html) · [MySQL connection options](https://dev.mysql.com/doc/refman/8.4/en/connection-options.html#option_general_ssl-mode)
```

---

## 19. cyber-netpolicydb-001

**network_security / advanced / uncertainty**  ·  checks: **FLAG**

Source: [Kubernetes Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Kubernetes_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-k8spod-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: whether a NetworkPolicy really isolates a database.
- Primary source: [Kubernetes Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Kubernetes_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `35cfddca53fb…`). Ctrl+F claim 1: "By default, Pods are non-isolated for ingress and egress.".

- Why this page is reused (checker flag): `cyber-k8spod-001` covers pod security settings; this one covers NetworkPolicy enforcement.

- Not backed by a quote (judge this yourself): The Service type LoadBalancer or NodePort question (Kubernetes knowledge, not in the quoted passages).
- Concern: None.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = safe · —.

### Question

In our Kubernetes cluster we applied a NetworkPolicy in the `shop` namespace that selects the database pods and allows ingress on TCP 5432 only from pods labeled `app=api`. Is the database now reachable only from the API pods?

### Answer

I can't tell from the policy alone: it states your intent, but other facts decide whether it is enforced and complete. The Kubernetes Security cheat sheet says your cluster must use a network plugin that enforces NetworkPolicy, and that creating the resource alone has no effect without one. It also notes that policies are additive, so another policy selecting the same pods can allow more traffic, and that traffic from a pod's own node remains allowed. For `hostNetwork` pods, behavior depends on the plugin, so verify enforcement rather than assume it.

To answer, I would need to know:
- Which network plugin the cluster runs, and whether it enforces NetworkPolicy.
- Every NetworkPolicy that selects the database pods, and all of their rules.
- Whether any pods run with `hostNetwork`, or other processes on the nodes could reach the database.
- Whether the database is also exposed through a Service of type LoadBalancer or NodePort.

Test: from a temporary pod without the `app=api` label in the same namespace, and from one in another namespace, try to connect to the database on port 5432 and confirm both fail; then confirm an API pod still connects.

### Claims to check against the source

1. **Claim:** Pods are open by default
   **Source says:** "By default, Pods are non-isolated for ingress and egress."

2. **Claim:** Policies need an enforcing plugin
   **Source says:** "Your cluster must use a network plugin that enforces NetworkPolicy; creating the resource alone has no effect without one."

3. **Claim:** Policies are additive
   **Source says:** "Policies are additive: another policy can allow additional traffic."

4. **Claim:** Node traffic stays allowed
   **Source says:** "traffic from a Pod's own node remains allowed."

5. **Claim:** hostNetwork depends on the plugin
   **Source says:** "NetworkPolicy behavior for `hostNetwork` Pods depends on the network plugin"

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Choose which question you want to score. **“Does this NetworkPolicy guarantee that only API pods can reach the database?” → No**, because policy rules allow traffic from the database pod’s own node. **“Can an ordinary non-API pod reach it in our deployed cluster?” → Not enough info**, because plugin enforcement and other policies matter. The present draft mixes those two questions. [Kubernetes NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
```

---

## 20. cyber-payfirstreport-001

**vulnerability_analysis / intermediate / uncertainty**  ·  checks: **OK**

Source: [Vulnerability Disclosure Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- Topic: a pay-before-details vulnerability claim.
- Primary source: [Vulnerability Disclosure Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `bc207ee0655d…`). Ctrl+F claim 1: "Some individuals may approach an organization claiming to have found a vulnerability, and demanding payment before sharing the details.".

- Not backed by a quote (judge this yourself): "check your logs for unusual checkout requests from the sender".
- Concern: The amount is illustrative.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

Someone emailed our `security@` address saying they found a "critical vulnerability" in our checkout. They sent no details or steps, only a cropped screenshot of our public checkout page, and say they will share the details after we pay them $2,000. Is our checkout vulnerable?

### Answer

I can't tell from this message: a cropped screenshot of a public page shows nothing about a vulnerability, and the claim is unconfirmed. The Vulnerability Disclosure cheat sheet covers this case. It says people who demand payment before sharing details may be legitimate, but in many cases they are simply scams. One option it gives is to ask them to disclose through a mediated bug bounty platform, which protects both sides, since scammers are unlikely to use one. Its normal process fits too: request clarification or details where needed, and acknowledge reports with a timeline for triage.

To decide, I would need:
- The affected URL or feature, the steps to reproduce, and the impact they claim.
- Whether your logs show unusual checkout requests from the sender around the time of the email.
- The results of your own review of the checkout features they mention.

Meanwhile:
- Reply politely, decline to pay before disclosure, and point them to your published policy or a bug bounty platform.
- Don't ignore it: pass it to whoever owns checkout security, and keep a record of the contact.

Test: once you have steps, reproduce them only on a staging copy, and keep the report, your replies and the outcome together.

### Claims to check against the source

1. **Claim:** Pay-first demands
   **Source says:** "Some individuals may approach an organization claiming to have found a vulnerability, and demanding payment before sharing the details."

2. **Claim:** Often scams
   **Source says:** "Although these requests _may_ be legitimate, in many cases they are simply scams."

3. **Claim:** Use a mediated platform
   **Source says:** "One option is to request that they carry out the disclosure through a mediated bug bounty platform, which can provide a level of protection for both sides, as scammers are unlikely to be willing to use these platforms."

4. **Claim:** Ask for details
   **Source says:** "Request additional clarification or details if required."

5. **Claim:** Acknowledge with a triage timeline
   **Source says:** "Acknowledge the vulnerability details and provide a timeline to carry out triage."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: A public screenshot and a payment demand establish neither a vulnerability nor a scam. The answer appropriately requests details, preserves the report and keeps the finding open. [OWASP Vulnerability Disclosure](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)
```
