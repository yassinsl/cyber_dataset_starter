# Next session — build more reviewed examples

Today's goal: author + review **3–5 new examples**. Work toward your first ~10.
You already have 1 approved (cyber-webcache-001). The machine is built — this is reps.

## How the files work
GROW these (your source of truth, append one line per example):
- data/briefs.jsonl    = your authored briefs (question + grounded answer)
- data/reviews.jsonl   = your review decisions (scores, notes, verified_facts)
REGENERATE these (delete + rebuild each run; never hand-edit):
- data/drafts.jsonl    = built from briefs
- data/reviewed.jsonl  = final approved set

## Checklist

[ ] 1. Confirm last session is intact:
       python3 -c "import json; r=[json.loads(l) for l in open('data/reviewed.jsonl')]; print(sum(x['quality']['review_status']=='approved' for x in r),'approved')"

[ ] 2. (If you need new material) collect a few more source records:
       python3 scripts/collect.py owasp  --limit 8  --out data/raw/owasp2
       # or: python3 scripts/collect.py github --limit 20 --out data/raw/github1

[ ] 3. For EACH new example (aim for 3–5):
       a. Read ONE source doc; pick ONE concrete, teachable point.
       b. Write a brief: a clear question + an answer where EVERY claim is in the source.
          Append it as one JSON line to data/briefs.jsonl.
       c. REVIEW it against the source yourself: does each claim trace to the text?
          Score accuracy / evidence / clarity (need >=4 to approve).
          Append your decision as one JSON line to data/reviews.jsonl.

[ ] 4. Rebuild drafts from ALL briefs (list every records.jsonl your briefs use):
       rm -f data/drafts.jsonl
       python3 scripts/curate.py from-briefs --briefs data/briefs.jsonl \
         --records data/raw/owasp_test/records.jsonl data/raw/owasp2/records.jsonl \
         --out data/drafts.jsonl

[ ] 5. Apply ALL reviews:
       rm -f data/reviewed.jsonl
       python3 scripts/curate.py review --drafts data/drafts.jsonl \
         --reviews data/reviews.jsonl --out data/reviewed.jsonl

[ ] 6. Count what's approved:
       python3 -c "import json; r=[json.loads(l) for l in open('data/reviewed.jsonl')]; print(sum(x['quality']['review_status']=='approved' for x in r),'of',len(r),'approved')"

## Done when
data/reviewed.jsonl holds ~5–10 approved examples, each grounded and checked.

## The three rules that keep it honest
1. Every claim in an answer must trace to the source. If it can't, fix it or reject it.
2. No attack/exploit how-to. Explain the mechanism, compare secure vs vulnerable, give the fix + a test.
3. YOU are the reviewer. The scores are your judgment after reading the source, not a rubber stamp.

## Remember
One example is not trainable. After ~30–50 approved examples we do the first REAL
Kaggle training run (not --smoke) and compare base vs fine-tuned.

Tip: paste each step's output to Claude and it will run and check it with you.
