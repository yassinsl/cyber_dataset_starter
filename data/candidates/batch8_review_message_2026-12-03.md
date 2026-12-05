# Batch 8 review message on revision 1 (2026-12-03)

**From: Yassin Lahssini** · sent in chat: his words "fix that shit", followed by a pasted review · about `batch8_web_logs_crypto_fixes.jsonl` (revision 1, sha256 `beb34442d981b095de15c329b960535e3d1de4cb96ff2a8fffdd3ad7c8ce4111`).

- Recorded as `fix` (his words "fix that shit"; the pasted change as the note): rows 2, 7, 10, 11, 16.
- **Not recorded as decisions:** rows 4, 5, 8, 13, 15, 17, 19. The paste says "I recommend approving" them with scores 5/5/5; an approval must be his own decision, so their boxes stay empty until he confirms. The recommended scores and notes are kept here only.

Copied word for word below.

---

fix that shit 

I recommend approving 7 of the 12 revisions and requesting targeted fixes on 5. All 12 suggested labels still fit. The row numbers below are from the original Batch 8 sheet, so Claude can apply each decision to the right example.
Ready to approve
Scores are accuracy / evidence / clarity.
Row	Example	Scores	Review note
4	cachedeception	5/5/5	The answer now identifies the condition for cross-user disclosure: the CDN must reuse the same cached response across users. The proposed test uses fictitious data on an isolated route.
5	corsallow	5/5/5	The question now asks specifically about a browser outside the two allowed origins. The actual request checks the session, and the positive test uses a simple credentialed GET.
8	securitytxt	5/5/5	The missing Expires field and the absence of a documented security escalation path are both supported by the scenario.
13	spraying	5/5/5	The failure pattern supports suspected spraying. The answer correctly treats each successful sign-in as a separate attribution question and identifies the evidence to check.
15	tdeonly	5/5/5	The answer ties potential plaintext exposure to the application role’s read permission and uses fictitious IDs to test that distinction.
17	k8ssecret	5/5/5	Rotation is the immediate action. Testing that the old password fails and the application works with the replacement gives a meaningful success condition.
19	antiforgery	5/5/5	Both proposed requests are authenticated. Comparing a missing token with a valid token on a disposable account tests the actual antiforgery filter.


Fix before approval
Row	Example	Specific change to give Claude
2	tenantpool	Add the rollout step to the test itself. Seed an old pooled connection with tenant A, perform the reset or pool replacement, then borrow a connection through the normal request path and check that a context-free request gets no tenant data. The current test goes straight from seeding the old value to expecting denial. [PostgreSQL SET semantics](https://www.postgresql.org/docs/current/sql-set.html)
7	vendoriframe	Remove the advice to trust event.source plus message type as sender authentication. event.source identifies the frame’s browsing context, which can survive navigation to another document. For the scenario as written, keep the isolation verdict and say that even a correctly shaped widget message is rejected by the current origin check. That gives the test a clear expected result without introducing a new trust assumption. [HTML web messaging](https://html.spec.whatwg.org/multipage/web-messaging.html) · [WindowProxy and navigation](https://developer.mozilla.org/en-US/docs/Glossary/WindowProxy)
10	exploitchain	Replace “whether anything ran depends on the last two signals.” Use “A child process or outbound connection would strengthen the evidence. Application or database activity may also show an effect.” This makes the opening consistent with the revised conclusion that compromise remains unconfirmed when evidence is incomplete. [MITRE DET0080](https://attack.mitre.org/detectionstrategies/DET0080/)
11	dnstunnel	Change what the DNS containment check measures. A client can keep sending queries while the resolver successfully blocks them. Verify that the resolver logs the block and prevents forwarding to the suspect domain. A return to normal client query volume is a separate check after cleanup. [DNS Firewall block actions](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver-dns-firewall-rule-actions.html)
16	dekleak	Tie old-key retirement to every backup that still needs it. Restoring one migrated backup proves that copy works. An immutable backup still encrypted under the old DEK needs controlled recovery access until it expires or has a verified replacement. Scope “the old key opens none” to migrated copies, and verify recovery for each retained backup class before retiring its last required key. [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html#escrow-and-backup)

---

## Follow-up reply (2026-12-03)

Claude asked: "Do you approve rows 4, 5, 8, 13, 15, 17 and 19 with the pasted scores and notes?" Yassin Lahssini replied, word for word:

> Yes, approve all 7

Recorded as `DECISION: approve` for those seven rows (revision 1), with the scores and notes from the pasted review above, now his decision.
