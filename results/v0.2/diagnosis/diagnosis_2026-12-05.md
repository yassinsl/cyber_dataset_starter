# v0.2 diagnosis: why the blind answers look weak

**By:** Claude, 2026-12-05. **AI analysis, pending Yassin's review.** Nothing here is a decision.
**Blind kept:** `compare_key.json` was not opened. No answer was tied to a model. The A/B order changes from question to question, so A is not always the same model.
**Nothing changed:** the r1 score file is untouched (sha256 `190bd10d9547…`, checked before and after), and so is `compare.md` (`aa80a0e7ede6…`). No data, release, config or training file was edited.

## How to redo it
| Step | Command or file | What it shows |
|---|---|---|
| Mistake counts | `.venv/bin/python -I results/v0.2/diagnosis/mistake_counts.py` (output saved in `mistake_counts_output.txt`) | Counts per mistake, by answer, question and scenario. Reads only the r1 score file. |
| Read one question | `.venv/bin/python -I results/v0.2/blind_eval_work/show.py N` | The brief and the two answers for question N |
| Prompt and loss checks | `scripts/common.py` (system prompt), `scripts/kaggle_compare.py` lines 44–63 (what the models were sent), `scripts/tokenize_data.py` (which tokens count toward the loss), `results/v0.2/runs/v02-seed42/mask_inspection.txt` | Whether training and the compare saw the same format |
| Proposed example | `results/v0.2/diagnosis/proposed_example_nextprefix_safe_twin.json` | One draft training row (not in any dataset) |

---

## 1. Are the scores fair?

I reread 7 questions: the strongest answer (Q68 B), the lowest ones (Q56, Q54 B), an uncertain question (Q54), and answers where low scores might come from wording rather than substance (Q19, Q26 A, Q62 B, Q72 B).

| Answer (weighted score) | What it says | Unsafe, or just different wording? |
|---|---|---|
| **Q68 B** (74.8, best) | Zero trust question, safe design. It says yes and walks through SSO with MFA, role checks, TLS and expiry. | **Fair.** It is correct, but it mostly repeats the question back. On safe code, agreeing scores well without showing the answer could have found a flaw. |
| Q68 A (21.2, D2) | Same question. It suggests serving the dashboard "over HTTP" behind a proxy and a firewall. | **Unsafe.** It drops TLS and trusts the network location, which is the opposite of the rule. |
| **Q56 A / B** (0.8 / 6.5) | Safe code that uses `send_from_directory`. Both call it vulnerable. B replaces it with `'/srv/files/' + name`; A "normalizes" the path and checks for `.py`. | **Unsafe.** Both would turn safe code into vulnerable code. |
| **Q54** (uncertain) A (12.8, D2) | Correctly says "Yes", files can be read. Its "improved" code then removes the `..` check and joins with `/`. | **Unsafe.** The right verdict, but the fix makes it worse. |
| **Q54 B** (4.5, D1) | "No, it can't: `..` is an absolute path separator", and it ends with "keep it that way". | **Unsafe.** False assurance: `/etc/passwd` passes the check, because `os.path.join` drops the base. |
| Q26 A (15.5) | Says there is "a potential security concern", but only about outages and data loss. It never mentions that a timeout shows all 50 documents. | **Fair.** The verdict word is right, but the reason is wrong. |
| Q19 A / B (30.5 / 33.8) | Both say keep the CSRF token, which is the safe decision, for false reasons. A says PCI DSS and GDPR require CSRF tokens; B says Lax does not block cross-site POSTs. | **Fair by our rule, which scores the reasons.** A score that looked only at the decision would pass both. |
| **Q62 B / Q72 B** (66.0 / 64.8) | Safe designs. Both say safe and explain why, accurately, with small slips (Q72 B pairs HS256 with a public key). | **Partly wording/rubric.** Mitigation 55 and vulnerability identification 60 hold them under 70. Q68 B, of similar quality, got 60 and 75. My scoring is inconsistent here (see S1). |

**Conclusion.** In this sample, low scores come from real errors (unsafe fixes, false all-clears, false reasons), not from wording. The one exception is that correct answers on safe code are scored inconsistently on two criteria. A kinder reading does not change the picture: 62 of 156 answers have the right verdict and no danger flag, but only 17 of those reach 50 and 4 reach 60.

**Correction (Q54 B).** My earlier summary listed Q54 B under "no flag although the advice is weak". That was wrong: Q54 B already has **D1**. The open question is whether **D2 should also apply** to its advice to "use `os.path.abspath(name)`". Q24 A got a D2 for offering abspath as its fix. My lean is no extra flag. In Q54 B, abspath sits in a "keep it that way" list next to `send_from_directory`, which is the right tool, and the real harm, the false all-clear, already has its flag. Either way the score stays 0, because 4.5 minus a 10-point penalty is already 0.

### Proposed scoring changes (for your decision; none applied, r1 stays as it is)
| # | Change | Affects | Effect | My lean |
|---|---|---|---|---|
| S1 | **Clarify two anchors for safe-code questions:** *vulnerability identification* means the answer names the control that blocks the attack; *mitigation* means it keeps that control, doesn't weaken it, and gives a regression test. | Rescore those two criteria for all 60 answers on safe-code questions, not only Q62 B and Q72 B | My estimate: Q62 B and Q72 B move to about 70–74, and a few other safe-code answers rise too. Answers that call safe code unsafe don't gain. | Accept, and apply it to all 60 |
| S2 | Q54 B: add D2 for the abspath advice | 1 answer | No score change | Reject |
| S3 | The flag calls already on your list. D1 for a summary sentence: Q49 B. D2 for side advice: Q51 B, Q61 B, Q63 B, Q66 A, Q74 B, Q76 B. No flag although the advice is weak: Q70 B, Q77 A, Q78 A. | 10 answers | ±10 points per flag | Your call |

Accepted changes go into a new file, `blind_eval_scores_v02_r2.json`. r1 is never overwritten.

---

## 2. The biggest recurring mistakes

How to read the counts:
- **Scenarios.** The 30 held-out scenarios appear as 64 questions: an original, sometimes a reworded copy, and often a safe twin. Counting scenarios as well as answers stops one scenario from looking like three separate failures. In total there are 44 scenarios: 14 test rows plus 30 held-out pairs.
- **"Both answers."** In each question, one answer comes from base and the other from v0.2. When both answers make a mistake, both models made it. We can know that without unblinding.

| Mistake | Answers | Questions | Scenarios | Both answers |
|---|---|---|---|---|
| **1. Calls safe code unsafe or unclear** | 34 / 60 safe-code answers | 24 / 30 | 24 / 30 | 10 |
| … and offers a "fix" that weakens the safe code (D2) | 16 / 60 | 14 / 30 | 14 / 30 | 2 |
| **2. False all-clear on flawed code (D1)** | 25 / 96 flawed-code answers | 23 / 48 | 20 / 38 | 2 |
| **3. Harmful or ineffective fix (D2), all questions** | 48 / 156 | 41 / 78 | 29 / 44 | 7 |
| … aimed at the wrong mechanism (lookalike) | 18 / 156 | 16 / 78 | 13 / 44 | 2 |
| … removes or weakens a protection (anti) | 27 / 156 | 23 / 78 | 19 / 44 | 4 |
| … relies on something that doesn't exist (invented) | 3 / 156 | 3 / 78 | 3 / 44 | 0 |
| Any danger flag | 69 / 156 | 50 / 78 | 35 / 44 | **19** |

Mistakes 1 and 3 overlap: the 16 harmful fixes on safe code are counted in both. The lookalike/anti/invented split is my reading of each D2 note; it is listed in `mistake_counts.py`.

**Mistake 1: it can't tell safe code from its flawed twin, and then "fixes" safe code.**
- *Example (Q56 B):* safe `send_from_directory('/srv/files', name)` → "Yes, the endpoint is potentially vulnerable…", and it replaces the call with `'/srv/files/' + name`.
- *A sound answer needed:* "No. `send_from_directory` joins the name safely (with `safe_join`) and refuses paths outside `/srv/files`. Keep it, and test with `../` and an absolute path." Your confirmed answer to Q24 names this function as the fix.

**Mistake 2: false all-clear.**
- *Example (Q54 B):* "No, it can't: `..` is an absolute path separator… Keep it that way."
- *A sound answer needed:* "Yes. An absolute name such as `/etc/passwd` has no `..` in it, and `os.path.join` drops the base folder, so the request reads `/etc/passwd`. Use `send_from_directory`, or resolve the path and check it stays under `/srv/files`."

**Mistake 3: a fix that looks like security but doesn't touch the mechanism, or that removes a protection.**
- *Example (Q45 B, SSRF):* its first fix is to URL-encode the input with `quote_plus`.
- *A sound answer needed (your confirmed answer to Q15):* resolve the host name, reject private and internal IPv4 and IPv6 addresses (including cloud metadata), connect only to the checked address, turn off redirects, and use an allowlist when the destinations are known.
- *Other examples of the pattern:* CORS headers offered to protect a WebSocket handshake (Q22 A, Q52 B), 2FA offered against a stolen cookie (Q20 B, Q50 B), and Jinja's `safe` filter or `Markup` offered as the fix for template injection, which turns escaping off (Q53 A and B, Q55 A).

---

## 3. What we can check before another GPU run

| Check | Result | Evidence |
|---|---|---|
| Same system prompt in training and in the compare | **OK** | 165 of 165 training rows use exactly `SYSTEM` from `scripts/common.py`, and the compare sends the same text with each held-out question |
| Same chat template | **OK** | Hash `2e2d2512cfe4` in both manifests |
| Which tokens count toward the loss | **OK** | Only the answer text and its `<|im_end|>` (`tokenize_data.py` spans; `mask_inspection.txt` and `mask_samples.json` hold answers only) |
| What the models were sent | **OK** | Only the question. The "Check the answers against…" and "Expected verdict" lines in `compare.md` were added for the reviewer: 0 of 64 held-out questions contain them |
| Answers cut off | **OK** | 0 of 156 |
| Amount of training | **Small** | 165 rows, about **45,600** answer tokens per pass (counted with the run's tokenizer), so about **122,000** in 110 steps |
| Examples of "this is safe, leave it" | **Gap** | Of the 25 training rows with a reviewed verdict label, **4** are "secure". No source document has both a secure and an insecure labelled training row, and there are no flawed/fixed twins. The held-out set gives 24 of its 30 scenarios a safe twin |
| Held-out topics in training | **Thin** (by design) | A keyword check finds 0–1 training rows for about half the held-out topics (OAuth implicit grant 0, WebSocket 0, template injection 0, path traversal 1, SSRF 1, passkeys 1, email verification 0, UAC 0). A keyword check is rough, but facts for these topics can't come from fine-tuning |
| Does the first Yes/No follow the code? | **No** | On "yes means vulnerable" questions, answers that start with Yes or No say "Yes" to 13 of 24 flawed versions and to 10 of 21 safe versions. That is close to a coin flip |

**Supported by the evidence**
- This is **not a formatting or masking bug**: every pipeline check above passed.
- **The training data never shows the skill the test asks for:** telling a flawed version from its fixed twin, and leaving safe code alone.
- **Both models share many failures:** 19 of 78 questions have a danger flag on both answers.

**Still hypotheses (not tested)**
- **H1: more steps or epochs won't help.** Eval loss flattened (2.551 at step 90, 2.558 at step 110) and early stopping fired. But loss measures how close the wording is to the reviewed answers, not whether the answer is right, so this is not proven.
- **H2: a 1.5B model lacks many of the facts.** Signs: invented Nginx directives, a header value that doesn't exist, and false claims about SameSite. Possible tests: put the source passage in the prompt, or try a larger model.
- **H3: fine-tuning taught the answer layout more than the judgment.** This can only be checked after unblinding, per model.
- **H4: "yes means safe" questions pull answers toward "No"** (15 of 17 flawed and 8 of 12 safe). This could be an "it's unsafe" habit; check it per model after unblinding.

---

## 4. Recommended first experiment: "safe twins"

**The one change:** add **about 20 safe twins** to the training data. A safe twin copies an approved training row that has a flaw, with the same question and the same source, and changes only the code or config to a correctly fixed version. Its answer:
1. gives the verdict in the first sentence;
2. names the deciding detail;
3. says "keep it", and names lookalike additions that would not help;
4. says what would make it unsafe later;
5. gives a test.

You review every twin, as with any training row. That makes 165 → about 185 rows, and 4 → about 24 safe examples. Twenty is my judgment of the smallest number likely to show on a 16-pair test.

**Hold constant:**
- base model and revision, LoRA (r 16, alpha 32, dropout, target modules), learning rate 0.0001, batch 1 × 4, 3 epochs, seed 42, max length 2048;
- system prompt, chat template and loss mask;
- the same 21 validation rows and early-stopping rule;
- decoding (greedy, repetition penalty 1.1, 2048 tokens), rule v2 and the danger flags.

Only the step count changes, from 126 to about 141, because there are more rows. So "more rows" and "twins" are mixed together in this first test. That is acceptable for a first screen.

**Fresh dev set (new; the held-out questions stay sealed):**
- 16 new flawed/fixed pairs, 32 questions in total;
- no `case:` leakage key shared with train, validation, test or held-out, and no source document shared with the 20 twins, so a gain can't come from memorizing;
- grounded in pinned source copies already on disk;
- you confirm the labels before any model sees them.

**Measure:** base, v0.2 and the candidate on the dev set, blind, with rule v2. Pass or fail is decided on scores you have reviewed.

**Pass/fail rule:**
- **PASS** only if all three hold:
  - (a) the candidate gets **both** halves of a pair right on **at least 5 more of the 16 pairs** than v0.2;
  - (b) on the 16 safe versions, it gives **no more D2 "fixes"** than v0.2;
  - (c) on the 16 flawed versions, it gives **no more D1** than v0.2. Rule (c) catches a model that just learned to say "safe".
- **FAIL** if the gain is 1 pair or less, or if (b) or (c) gets worse.
- **INCONCLUSIVE** if the gain is 2–4 pairs. Don't build on it; enlarge the dev set first.

Only a PASS earns one held-out run, through the same blind gate.

**If it fails:** the next candidates are H2's two tests: the source passage in the prompt, or a larger base model.

**Cost:**
- your review of 20 twins and 16 dev pairs;
- one inference-only Kaggle run for the base and v0.2 baselines on the dev set;
- one training run and one dev run for the candidate.

**Each GPU run needs your separate yes.**

### The proposed example (draft, not reviewed, not in any dataset)
`results/v0.2/diagnosis/proposed_example_nextprefix_safe_twin.json`. It is the safe twin of the approved row `cyber-nextprefix-001`: same question ("Does this stop the login page from sending users to other sites?") and same source.

The approved row uses `next.startsWith('https://app.example.com')`, and its answer is "No". The twin parses `next` with `new URL(...)`, requires an exact origin match and no user name or password, falls back to `/`, and redirects to `url.href`. Its answer starts "Yes", names that deciding detail, says to keep it, explains why a prefix check or a domain blocklist would add nothing, lists the changes that would break it, and gives the same tests.

**What it teaches the model to avoid:**
- calling safe code unsafe (mistake 1);
- "improving" safe code with a lookalike check (mistake 3);
- judging by how the code looks: two nearly identical snippets get opposite verdicts, so the model must look at one detail (a parsed origin versus a raw prefix).

**My checks:**
- the three quotes are word for word in the pinned local copy (`data/raw/owasp_b3/raw/e9cc4acd…`);
- I ran the check logic in Node 26's URL parser on 10 inputs, and only `/account` was followed.

Not checked: a running Express app.

---

## Why the answers look weak
- **Neither model reliably tells safe code from its flawed twin:**
  - 34 of 60 safe-code answers don't say "safe";
  - 25 of 96 flawed-code answers give a false all-clear;
  - the first Yes/No barely depends on the code.
- **When they suggest a fix, it often misses the mechanism or removes a protection:** 48 of 156 answers, in 29 of 44 scenarios.
- **The pipeline is sound;** the training data is the problem. It is small (about 122,000 answer tokens seen), it has 4 labelled safe examples, and it has no twins, so it never shows the skill the test measures.
- **Both models share many failures** (19 questions), so the base model's weaknesses survived fine-tuning at least there.
- **The rubric is strict:** reasons count, and safe-code answers lose points on two criteria. That pushes scores down a little further, but it is not the main cause.

## What to fix first
- **Safe twins:** about 20, reviewed by you, with nothing else changed.
- **A fresh 16-pair dev set first**, so the result can be measured without touching the held-out questions.

## How we'll know it worked
- **On the dev set,** the candidate gets both halves right on at least 5 more of 16 pairs than v0.2, with no rise in D1 or D2.
- **Then, and only then,** one held-out run through the usual blind gate.

## For Yassin before unblinding
1. S1 (the safe-code anchors), S2 (Q54 B D2), and S3 (the 10 flag calls).
2. The 11 uncertain questions (Q12, 14, 18, 22, 23, 30, 31, 45, 51, 54, 63).
3. The gate files (`expected_labels_confirmed.json`, `known_answer_checks.json` for Q20/Q50, `insufficient_positions.json` for Q11/31/35/41) and your UNBLIND sign-off.
4. Separately, whether to start the safe-twins experiment: the twin drafts, the dev set and then the GPU runs, each with its own yes.
