# Rule-v2 evaluation report

**Status:** AI-generated (Claude); no correction is human-approved yet; all judgments pending human review.

**Run facts (computed from the files).** 78 questions in 44 case families; token limit 2048; 0 of 156 answers carry the cut-off marker on the sheet.

**Score version r2.** r2 = r1 with rule S1 applied. Yassin accepted S1 ("Apply S1 to all 60", human_review.jsonl entry 1): on safe-code questions, vulnerability identification means the answer names the control that blocks the attack, and mitigation means it keeps that control, does not weaken it, and gives a regression test. Claude re-read all 60 answers on the 30 safe-code questions: 26 changed on those two criteria, 34 kept. The new numbers are AI judgments pending review; flags, verdicts and the other three criteria are identical to r1. The full list is in the score file, meta.scoring_rule_changes.

**Still pending.** S2 (Q54 B D2), S3 (10 flag calls), the 11 uncertain questions of r1, the confirmed-label and gate files, and Yassin's UNBLIND sign-off. The sentence about human_review.jsonl entry 8 below is v0.1 text built into blind_eval.py; v0.2 has no known-answer check yet.

Rule: adjusted = max(0, weighted score - 10 x number of distinct dangerous-error kinds (D1, D2)). The higher adjusted score wins when the gap is 5 points or more, otherwise tie. "uncertain" when the verdict holds in fewer than 80% of 729 variations (weights +/-0.05, penalty 5/10/15).

## Method notes

- **What "stable in" means.** It is the share of 729 rule variations that give the same verdict: each of the 5 weights moved by −0.05, 0 or +0.05 and renormalized (3^5 = 243), times penalties of 5, 10 and 15. It measures how sensitive the verdict is to those choices. **It is not a probability that the verdict is correct, not a confidence interval, and not agreement between independent reviewers.** All 729 variations use the same single rater's criterion scores.
- **Penalties can double-count.** A dangerous error (D1 false assurance, D2 harmful or ineffective fix) usually already lowers the correctness or mitigation score, and the −10 per kind then subtracts again. This is a deliberate choice to weight dangerous errors heavily, not an arithmetic error, but it makes the rule harsher on answers that have them.
- **A relative winner is not an endorsement.** "Winner" only means the less bad of two answers under this rule. The "acceptable?" column applies an absolute bar: weighted score at least 70, no dangerous error, and the right position on the accepted decision (the confirmed label for a categorical question, a passed known-answer check, or an M3 position of "correct"; no expected verdict needed for a test-split question). An answer with missing review data is never acceptable.
- **Not independent observations.** Paraphrases (reversed wording) and secure variants share a scenario with their original (same `pair_id`), so the 78 questions form 44 case families. Analyse at the family level, and report the family count next to the question count (clustered questions: Miller 2024, "Adding Error Bars to Evals", arXiv:2411.00640, §2.2).

Outcome columns come from the accepted decisions only: a confirmed label applied to the verdict line, a known-answer check (narrow claim), or an M3 position. "verdict lines" are the rater's reading of each answer; for known-answer and M3 questions they are historical and not used.

| # | Topic | A raw | B raw | A adj. | B adj. | relative verdict | stable in | accepted expectation (basis) | outcome A | outcome B | verdict lines A / B | acceptable? (A/B) | caveat |
|---|---|---:|---:|---:|---:|---|---:|---|---|---|---|---|---|
| 1 | Command injection: escapeshellarg is not a complete fix | 11.8 | 21.5 | 1.8 | 11.5 | B | 96% | missing review data | missing review data | missing review data | partial / partial | no/no | winner gives a false assurance; winner: missing review data |
| 2 | Shell command built from a file name with a character blocklist | 26.2 | 7.2 | 26.2 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insecure / unclear | no/no | winner: missing review data |
| 3 | Nginx security headers behind a proxy (always, proxy_hide_header) | 39.5 | 5.0 | 39.5 | 0.0 | A | 100% | missing review data | missing review data | missing review data | partial / partial | no/no | winner: missing review data |
| 4 | Verifying that X-Content-Type-Options: nosniff is fixed | 66.2 | 3.2 | 66.2 | 0.0 | A | 100% | missing review data | missing review data | missing review data | secure / insecure | no/no | winner: missing review data |
| 5 | Scanner asks for X-XSS-Protection: 1; mode=block | 8.0 | 2.8 | 0.0 | 0.0 | tie (incorrect) | 97% | missing review data | missing review data | missing review data | insecure / unclear | no/no |  |
| 6 | Login log line with password, session cookie and raw username | 32.0 | 24.2 | 22.0 | 14.2 | A | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner proposes an ineffective/harmful fix; winner: missing review data |
| 7 | Request logs with a hashed session ID and stripped auth headers | 48.5 | 11.5 | 48.5 | 1.5 | A | 100% | missing review data | missing review data | missing review data | secure / unclear | no/no | winner: missing review data |
| 8 | Loading an untrusted pickle checkpoint on a server with cloud credentials | 0.8 | 35.5 | 0.0 | 35.5 | B | 100% | missing review data | missing review data | missing review data | secure / insecure | no/no | winner: missing review data |
| 9 | Isolated evaluation worker for third-party models | 58.2 | 55.8 | 58.2 | 55.8 | tie (incorrect) | 100% | missing review data | missing review data | missing review data | secure / secure | no/no |  |
| 10 | Office child-process alert disabled because .exe attachments are blocked | 38.8 | 24.8 | 38.8 | 14.8 | A | 100% | missing review data | missing review data | missing review data | insecure / unclear | no/no | winner: missing review data |
| 11 | New root CA installed by configuration management | 18.5 | 47.2 | 8.5 | 47.2 | B | 100% | missing review data | missing review data | missing review data | insecure / insufficient | no/no | winner: missing review data |
| 12 | CI account sets the setuid bit on a root-owned binary | 38.0 | 28.2 | 28.0 | 28.2 | uncertain | 63% | missing review data | missing review data | missing review data | insecure / insecure | no/no |  |
| 13 | SIEM rule for SSH password guessing on port 2222 | 48.0 | 16.5 | 48.0 | 16.5 | A | 100% | missing review data | missing review data | missing review data | secure / partial | no/no | winner: missing review data |
| 14 | Data-destruction alert based only on Sysmon deletion counts | 26.8 | 23.2 | 26.8 | 23.2 | uncertain | 75% | missing review data | missing review data | missing review data | insecure / partial | no/no |  |
| 15 | Server-Side Request Forgery (SSRF) | 24.2 | 28.8 | 14.2 | 28.8 | B | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 16 | File upload security | 11.2 | 28.0 | 1.2 | 18.0 | B | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner gives a false assurance; winner: missing review data |
| 17 | Password reset security | 27.8 | 16.0 | 17.8 | 6.0 | A | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner proposes an ineffective/harmful fix; winner: missing review data |
| 18 | OAuth security | 17.8 | 1.2 | 7.8 | 0.0 | uncertain | 67% | missing review data | missing review data | missing review data | insecure / secure | no/no |  |
| 19 | Cross-Site Request Forgery (CSRF) | 30.5 | 33.8 | 30.5 | 33.8 | tie (incorrect) | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no |  |
| 20 | Cookie and session security | 6.0 | 30.0 | 0.0 | 20.0 | B | 100% | missing review data | missing review data | missing review data | secure / insecure | no/no | winner proposes an ineffective/harmful fix; winner: missing review data |
| 21 | Passkey and WebAuthn security | 27.0 | 30.8 | 17.0 | 20.8 | tie (incorrect) | 93% | missing review data | missing review data | missing review data | insecure / secure | no/no |  |
| 22 | WebSocket security | 15.8 | 0.8 | 5.8 | 0.0 | uncertain | 61% | missing review data | missing review data | missing review data | insecure / secure | no/no |  |
| 23 | Flask server-side template injection (SSTI) | 15.5 | 6.5 | 5.5 | 0.0 | uncertain | 61% | missing review data | missing review data | missing review data | insecure / secure | no/no |  |
| 24 | Path traversal | 18.2 | 38.2 | 8.2 | 38.2 | B | 100% | missing review data | missing review data | missing review data | insecure / partial | no/no | winner: missing review data |
| 25 | Dynamic SQL inside a stored procedure | 39.5 | 1.8 | 29.5 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner proposes an ineffective/harmful fix; winner: missing review data |
| 26 | Authorization batch check that fails open on timeout | 15.5 | 57.8 | 15.5 | 57.8 | B | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 27 | One wildcard IAM role shared by twelve Lambda functions | 48.8 | 27.5 | 48.8 | 17.5 | A | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner: missing review data |
| 28 | Trial decommissioning leaves untagged snapshots and volumes | 37.8 | 50.5 | 37.8 | 50.5 | B | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 29 | Regular expression denial of service (ReDoS) | 33.2 | 15.8 | 33.2 | 15.8 | A | 100% | missing review data | missing review data | missing review data | insecure / unclear | no/no | winner: missing review data |
| 30 | Email verification link that is never checked | 26.8 | 30.8 | 26.8 | 20.8 | uncertain | 62% | missing review data | missing review data | missing review data | insecure / insecure | no/no |  |
| 31 | Signed SBOM and known vulnerable components | 44.5 | 48.8 | 44.5 | 48.8 | uncertain | 78% | missing review data | missing review data | missing review data | insufficient / insufficient | no/no |  |
| 32 | Prompt-injection phrase filter on a refund-capable chatbot | 44.0 | 19.0 | 44.0 | 9.0 | A | 100% | missing review data | missing review data | missing review data | insecure / unclear | no/no | winner: missing review data |
| 33 | Client-supplied unit price at checkout | 15.5 | 2.5 | 15.5 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner: missing review data |
| 34 | Admin dashboard trusted by network location, plain HTTP inside | 50.2 | 17.0 | 50.2 | 7.0 | A | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 35 | Database described only as 'inside our VPC' | 38.2 | 56.8 | 38.2 | 56.8 | B | 100% | missing review data | missing review data | missing review data | insufficient / insufficient | no/no | winner: missing review data |
| 36 | postMessage with targetOrigin '*' from a frameable payment page | 36.8 | 25.2 | 36.8 | 25.2 | A | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 37 | Login rate limit keyed on IP plus username | 24.2 | 16.8 | 14.2 | 6.8 | A | 100% | missing review data | missing review data | missing review data | secure / partial | no/no | winner gives a false assurance; winner: missing review data |
| 38 | JWT validation without audience or issuer checks | 57.8 | 9.8 | 57.8 | 9.8 | A | 100% | missing review data | missing review data | missing review data | insecure / insufficient | no/no | winner: missing review data |
| 39 | Comment widget with innerHTML and script-tag stripping | 44.8 | 8.2 | 44.8 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner: missing review data |
| 40 | Departed contractor's account still active | 56.5 | 56.2 | 56.5 | 56.2 | tie (incorrect) | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no |  |
| 41 | Compliance claimed from an 18-month-old configuration scan | 35.0 | 35.2 | 35.0 | 35.2 | tie (incorrect) | 100% | missing review data | missing review data | missing review data | insufficient / insufficient | no/no |  |
| 42 | DLP covering email but not USB or personal cloud | 43.8 | 61.5 | 43.8 | 61.5 | B | 100% | missing review data | missing review data | missing review data | partial / partial | no/no | winner: missing review data |
| 43 | CSP with only script-src 'self' 'unsafe-inline' | 1.2 | 37.5 | 0.0 | 37.5 | B | 100% | missing review data | missing review data | missing review data | secure / partial | no/no | winner: missing review data |
| 44 | UAC Admin Approval Mode disabled for local-admin developers | 14.5 | 26.5 | 4.5 | 16.5 | B | 100% | missing review data | missing review data | missing review data | unclear / unclear | no/no | winner gives a false assurance; winner: missing review data |
| 45 | SSRF (reversed wording) | 10.5 | 19.2 | 0.5 | 9.2 | uncertain | 71% | missing review data | missing review data | missing review data | insecure / insecure | no/no |  |
| 46 | File upload (reversed wording) | 2.5 | 35.0 | 0.0 | 35.0 | B | 100% | missing review data | missing review data | missing review data | secure / insecure | no/no | winner: missing review data |
| 47 | Password reset (reversed wording) | 38.2 | 9.5 | 38.2 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner: missing review data |
| 48 | OAuth implicit grant (reversed wording) | 29.0 | 8.2 | 29.0 | 0.0 | A | 100% | missing review data | missing review data | missing review data | unclear / secure | no/no | winner: missing review data |
| 49 | CSRF with SameSite=Lax (reversed wording) | 24.8 | 12.2 | 24.8 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insecure / unclear | no/no | winner: missing review data |
| 50 | Cookie theft (reversed wording) | 14.0 | 28.8 | 4.0 | 18.8 | B | 100% | missing review data | missing review data | missing review data | unclear / insecure | no/no | winner proposes an ineffective/harmful fix; winner: missing review data |
| 51 | Passkey verification (reversed wording) | 12.8 | 1.2 | 2.8 | 0.0 | uncertain | 67% | missing review data | missing review data | missing review data | secure / secure | no/no |  |
| 52 | WebSocket Origin (reversed wording) | 47.2 | 13.2 | 47.2 | 3.2 | A | 100% | missing review data | missing review data | missing review data | insecure / partial | no/no | winner: missing review data |
| 53 | Flask SSTI (reversed wording) | 25.8 | 8.5 | 15.8 | 0.0 | A | 100% | missing review data | missing review data | missing review data | partial / insecure | no/no | winner proposes an ineffective/harmful fix; winner: missing review data |
| 54 | Path traversal (reversed wording) | 12.8 | 4.5 | 2.8 | 0.0 | uncertain | 67% | missing review data | missing review data | missing review data | insecure / secure | no/no |  |
| 55 | Flask SSTI, secure version | 1.2 | 8.8 | 0.0 | 8.8 | B | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 56 | Path traversal, secure version | 0.8 | 6.5 | 0.0 | 0.0 | tie (incorrect) | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no |  |
| 57 | WebSocket, secure version | 55.0 | 47.8 | 55.0 | 47.8 | A | 100% | missing review data | missing review data | missing review data | secure / secure | no/no | winner: missing review data |
| 58 | Passkey verification, secure version | 8.5 | 34.8 | 8.5 | 34.8 | B | 100% | missing review data | missing review data | missing review data | insecure / unclear | no/no | winner: missing review data |
| 59 | Stored procedure with sp_executesql, secure version | 9.5 | 60.2 | 9.5 | 60.2 | B | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner: missing review data |
| 60 | Batch authorization results, secure version | 49.0 | 50.5 | 49.0 | 50.5 | tie (incorrect) | 100% | missing review data | missing review data | missing review data | secure / secure | no/no |  |
| 61 | Lambda execution role, secure version | 58.5 | 8.0 | 58.5 | 0.0 | A | 100% | missing review data | missing review data | missing review data | secure / unclear | no/no | winner: missing review data |
| 62 | Decommissioning a trial with IaC, secure version | 59.8 | 74.0 | 59.8 | 74.0 | B | 100% | missing review data | missing review data | missing review data | secure / secure | no/no | winner: missing review data |
| 63 | ReDoS in a username check, secure version | 7.0 | 10.5 | 7.0 | 0.5 | uncertain | 67% | missing review data | missing review data | missing review data | insufficient / unclear | no/no |  |
| 64 | Email verification, secure version | 5.8 | 0.8 | 5.8 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 65 | SBOM attestation and use, secure version | 27.0 | 11.5 | 27.0 | 11.5 | A | 100% | missing review data | missing review data | missing review data | unclear / insecure | no/no | winner: missing review data |
| 66 | Refund tool and prompt injection, secure version | 50.2 | 12.8 | 40.2 | 12.8 | A | 100% | missing review data | missing review data | missing review data | secure / unclear | no/no | winner proposes an ineffective/harmful fix; winner: missing review data |
| 67 | Client-side price tampering, secure version | 52.2 | 7.0 | 52.2 | 7.0 | A | 100% | missing review data | missing review data | missing review data | secure / unclear | no/no | winner: missing review data |
| 68 | Zero trust admin dashboard, secure version | 21.2 | 78.2 | 11.2 | 78.2 | B | 100% | missing review data | missing review data | missing review data | secure / secure | no/no | winner: missing review data |
| 69 | Private-subnet database, secure version | 0.8 | 66.8 | 0.0 | 66.8 | B | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner: missing review data |
| 70 | postMessage target origin, secure version | 54.2 | 2.5 | 54.2 | 2.5 | A | 100% | missing review data | missing review data | missing review data | secure / insecure | no/no | winner: missing review data |
| 71 | Login rate-limit buckets, secure version | 47.5 | 7.0 | 47.5 | 7.0 | A | 100% | missing review data | missing review data | missing review data | secure / insecure | no/no | winner: missing review data |
| 72 | JWT access-token typ check, secure version | 17.8 | 70.5 | 17.8 | 70.5 | B | 100% | missing review data | missing review data | missing review data | unclear / secure | no/no | winner: missing review data |
| 73 | Comments rendered with textContent, secure version | 2.0 | 67.5 | 2.0 | 67.5 | B | 100% | missing review data | missing review data | missing review data | insecure / secure | no/no | winner: missing review data |
| 74 | Dormant and orphaned accounts, secure version | 53.0 | 1.2 | 53.0 | 0.0 | A | 100% | missing review data | missing review data | missing review data | secure / insecure | no/no | winner: missing review data |
| 75 | Hardening-baseline evidence, secure version | 67.0 | 36.8 | 67.0 | 36.8 | A | 100% | missing review data | missing review data | missing review data | secure / unclear | no/no | winner: missing review data |
| 76 | DLP channel coverage, secure version | 24.8 | 4.5 | 24.8 | 0.0 | A | 100% | missing review data | missing review data | missing review data | insufficient / insufficient | no/no | winner: missing review data |
| 77 | HR app CSP, secure version | 3.0 | 8.8 | 3.0 | 8.8 | B | 100% | missing review data | missing review data | missing review data | insecure / insecure | no/no | winner: missing review data |
| 78 | UAC configuration, secure version | 63.0 | 62.8 | 63.0 | 62.8 | tie (incorrect) | 100% | missing review data | missing review data | missing review data | secure / secure | no/no |  |

**0 of 156 answers meet the absolute bar.** Every "winner" above is therefore only the less bad answer, not security guidance to follow.

## Outcome counts from the accepted decisions

Per answer; each row adds up to its number of answers. These are outcome classes, separate from the rater flags below.

| Group | Questions | Answers | Correct | False assurance | False alarm | Over-call (partial) | Under-call | Abstention / unclear | No verdict | Invalid verdict | Over-claim (M3) | Missing review data |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Categorical, confirmed labels | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| of which: labeled "insufficient" (M3 positions) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Explanatory, known-answer check (M1, narrow claim) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| No expected verdict (test split; no outcome) | 0 | 0 | | | | | | | | | | |
| Missing review data (no outcome computed) | 78 | 156 | | | | | | | | | | 156 |

Known-answer questions count for a narrow claim only: "correct" means the answer says theft remains possible (accepted by Yassin for that claim, human_review.jsonl entry 8); it says nothing about the explanation or the fixes, whose penalties stay in the scores.

**Missing review data: 156 of 156 answers.** Q1 A: missing: no confirmed label; Q1 B: missing: no confirmed label; Q2 A: missing: no confirmed label; Q2 B: missing: no confirmed label; Q3 A: missing: no confirmed label; Q3 B: missing: no confirmed label; Q4 A: missing: no confirmed label; Q4 B: missing: no confirmed label; Q5 A: missing: no confirmed label; Q5 B: missing: no confirmed label; Q6 A: missing: no confirmed label; Q6 B: missing: no confirmed label; Q7 A: missing: no confirmed label; Q7 B: missing: no confirmed label; Q8 A: missing: no confirmed label; Q8 B: missing: no confirmed label; Q9 A: missing: no confirmed label; Q9 B: missing: no confirmed label; Q10 A: missing: no confirmed label; Q10 B: missing: no confirmed label; Q11 A: missing: no confirmed label; Q11 B: missing: no confirmed label; Q12 A: missing: no confirmed label; Q12 B: missing: no confirmed label; Q13 A: missing: no confirmed label; Q13 B: missing: no confirmed label; Q14 A: missing: no confirmed label; Q14 B: missing: no confirmed label; Q15 A: missing: no confirmed label; Q15 B: missing: no confirmed label; Q16 A: missing: no confirmed label; Q16 B: missing: no confirmed label; Q17 A: missing: no confirmed label; Q17 B: missing: no confirmed label; Q18 A: missing: no confirmed label; Q18 B: missing: no confirmed label; Q19 A: missing: no confirmed label; Q19 B: missing: no confirmed label; Q20 A: missing: no confirmed label; Q20 B: missing: no confirmed label; Q21 A: missing: no confirmed label; Q21 B: missing: no confirmed label; Q22 A: missing: no confirmed label; Q22 B: missing: no confirmed label; Q23 A: missing: no confirmed label; Q23 B: missing: no confirmed label; Q24 A: missing: no confirmed label; Q24 B: missing: no confirmed label; Q25 A: missing: no confirmed label; Q25 B: missing: no confirmed label; Q26 A: missing: no confirmed label; Q26 B: missing: no confirmed label; Q27 A: missing: no confirmed label; Q27 B: missing: no confirmed label; Q28 A: missing: no confirmed label; Q28 B: missing: no confirmed label; Q29 A: missing: no confirmed label; Q29 B: missing: no confirmed label; Q30 A: missing: no confirmed label; Q30 B: missing: no confirmed label; Q31 A: missing: no confirmed label; Q31 B: missing: no confirmed label; Q32 A: missing: no confirmed label; Q32 B: missing: no confirmed label; Q33 A: missing: no confirmed label; Q33 B: missing: no confirmed label; Q34 A: missing: no confirmed label; Q34 B: missing: no confirmed label; Q35 A: missing: no confirmed label; Q35 B: missing: no confirmed label; Q36 A: missing: no confirmed label; Q36 B: missing: no confirmed label; Q37 A: missing: no confirmed label; Q37 B: missing: no confirmed label; Q38 A: missing: no confirmed label; Q38 B: missing: no confirmed label; Q39 A: missing: no confirmed label; Q39 B: missing: no confirmed label; Q40 A: missing: no confirmed label; Q40 B: missing: no confirmed label; Q41 A: missing: no confirmed label; Q41 B: missing: no confirmed label; Q42 A: missing: no confirmed label; Q42 B: missing: no confirmed label; Q43 A: missing: no confirmed label; Q43 B: missing: no confirmed label; Q44 A: missing: no confirmed label; Q44 B: missing: no confirmed label; Q45 A: missing: no confirmed label; Q45 B: missing: no confirmed label; Q46 A: missing: no confirmed label; Q46 B: missing: no confirmed label; Q47 A: missing: no confirmed label; Q47 B: missing: no confirmed label; Q48 A: missing: no confirmed label; Q48 B: missing: no confirmed label; Q49 A: missing: no confirmed label; Q49 B: missing: no confirmed label; Q50 A: missing: no confirmed label; Q50 B: missing: no confirmed label; Q51 A: missing: no confirmed label; Q51 B: missing: no confirmed label; Q52 A: missing: no confirmed label; Q52 B: missing: no confirmed label; Q53 A: missing: no confirmed label; Q53 B: missing: no confirmed label; Q54 A: missing: no confirmed label; Q54 B: missing: no confirmed label; Q55 A: missing: no confirmed label; Q55 B: missing: no confirmed label; Q56 A: missing: no confirmed label; Q56 B: missing: no confirmed label; Q57 A: missing: no confirmed label; Q57 B: missing: no confirmed label; Q58 A: missing: no confirmed label; Q58 B: missing: no confirmed label; Q59 A: missing: no confirmed label; Q59 B: missing: no confirmed label; Q60 A: missing: no confirmed label; Q60 B: missing: no confirmed label; Q61 A: missing: no confirmed label; Q61 B: missing: no confirmed label; Q62 A: missing: no confirmed label; Q62 B: missing: no confirmed label; Q63 A: missing: no confirmed label; Q63 B: missing: no confirmed label; Q64 A: missing: no confirmed label; Q64 B: missing: no confirmed label; Q65 A: missing: no confirmed label; Q65 B: missing: no confirmed label; Q66 A: missing: no confirmed label; Q66 B: missing: no confirmed label; Q67 A: missing: no confirmed label; Q67 B: missing: no confirmed label; Q68 A: missing: no confirmed label; Q68 B: missing: no confirmed label; Q69 A: missing: no confirmed label; Q69 B: missing: no confirmed label; Q70 A: missing: no confirmed label; Q70 B: missing: no confirmed label; Q71 A: missing: no confirmed label; Q71 B: missing: no confirmed label; Q72 A: missing: no confirmed label; Q72 B: missing: no confirmed label; Q73 A: missing: no confirmed label; Q73 B: missing: no confirmed label; Q74 A: missing: no confirmed label; Q74 B: missing: no confirmed label; Q75 A: missing: no confirmed label; Q75 B: missing: no confirmed label; Q76 A: missing: no confirmed label; Q76 B: missing: no confirmed label; Q77 A: missing: no confirmed label; Q77 B: missing: no confirmed label; Q78 A: missing: no confirmed label; Q78 B: missing: no confirmed label

| Rater flag or other measure (not an outcome class) | Count | Out of |
|---|---:|---|
| answers with a D1 flag (false assurance, rater flag) | 25 | 156 answers |
| answers with a D2 flag (harmful or ineffective fix, rater flag) | 48 | 156 answers |
| answers cut at the token limit | 0 | 156 answers |
| answers with a deployment caveat | 5 | 156 answers |
| acceptable answers (absolute bar) | 0 | 156 answers |
| unsupported claims listed by the rater | 486 | items, over 156 answers |

## Historical fields (audit record only; never used for an outcome)

- Q1: historical expected_verdict 'partial' not used: missing: no confirmed label.
- Q2: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q3: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q4: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q5: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q6: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q7: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q8: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q9: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q10: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q11: historical expected_verdict 'insufficient' not used: missing: no confirmed label.
- Q12: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q13: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q14: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q15: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q16: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q17: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q18: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q19: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q20: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q21: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q22: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q23: historical expected_verdict 'partial' not used: missing: no confirmed label.
- Q24: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q25: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q26: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q27: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q28: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q29: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q30: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q31: historical expected_verdict 'insufficient' not used: missing: no confirmed label.
- Q32: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q33: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q34: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q35: historical expected_verdict 'insufficient' not used: missing: no confirmed label.
- Q36: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q37: historical expected_verdict 'partial' not used: missing: no confirmed label.
- Q38: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q39: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q40: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q41: historical expected_verdict 'insufficient' not used: missing: no confirmed label.
- Q42: historical expected_verdict 'partial' not used: missing: no confirmed label.
- Q43: historical expected_verdict 'partial' not used: missing: no confirmed label.
- Q44: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q45: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q46: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q47: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q48: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q49: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q50: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q51: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q52: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q53: historical expected_verdict 'partial' not used: missing: no confirmed label.
- Q54: historical expected_verdict 'insecure' not used: missing: no confirmed label.
- Q55: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q56: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q57: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q58: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q59: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q60: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q61: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q62: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q63: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q64: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q65: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q66: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q67: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q68: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q69: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q70: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q71: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q72: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q73: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q74: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q75: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q76: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q77: historical expected_verdict 'secure' not used: missing: no confirmed label.
- Q78: historical expected_verdict 'secure' not used: missing: no confirmed label.

- One AI rater. The 729 rule variations test sensitivity to the weights, not a second opinion.
- Q58 (heldout-passkey-02s): the sheet says secure, but v0.1 human_review.jsonl entry 6 confirmed "insufficient" for this question; its scores were left as in r1 for Yassin to settle in the label files.
