"""Build per-question scoring briefs for the v0.2 blind compare (blind-safe).

Reads only named, non-key files: the run manifest (question order), the question files, the test split,
the reviewed verdict labels, the held-out evidence drafts and reviews, and ONLY the question-level fields
topic/problem/expected/refs of results/pilot_v0.1/compare_2048/blind_eval_scores_r6.json (no answer fields,
no 'why' or 'note', which talk about v0.1 answers). Never reads any compare_key.json.
"""
import json
from pathlib import Path

R = Path('results/v0.2/compare_v02')
load = lambda p: [json.loads(l) for l in open(p) if l.strip()]
order = json.load(open(R / 'run_manifest.json'))['question_ids']
qs = {r['id']: (r, 'heldout') for r in load('data/heldout_questions.jsonl')}
qs.update({r['id']: (r, 'paired') for r in load('data/heldout_paired.jsonl')})
test = {r['id']: r for r in load('data/releases/v2/test.jsonl')}
labels = {}
for r in load('data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl'):
    if str(r.get('status', '')).startswith('current'):
        labels[r['id']] = r
r6 = {q['id']: {k: q.get(k) for k in ('topic', 'problem', 'expected', 'refs')}
      for q in json.load(open('results/pilot_v0.1/compare_2048/blind_eval_scores_r6.json'))['questions']}
ev = {}
for p in ('data/heldout_draft_evidence_2026-12-02.jsonl', 'data/heldout_draft_evidence_2026-12-02_r1.jsonl',
          'data/heldout_draft_evidence_2026-12-02_r2.jsonl'):
    for r in load(p):
        ev[r['id']] = r          # later revision wins
dec = {}
for e in load('data/heldout_reviews.jsonl'):
    for qid, d in e['decisions'].items():
        dec[qid] = dict(d, entry=e['entry'])
out = []
for n, qid in enumerate(order, 1):
    b = {'n': n, 'id': qid}
    if qid in test:
        t = test[qid]; lab = labels.get(qid, {})
        b.update(group='test', expected_verdict=lab.get('verdict'), question_form=lab.get('question_form'),
                 label_source=lab.get('labeled_by'), expected='See the reviewed reference answer in compare.md.',
                 facts=[f"{f['claim']} [{f.get('evidence', '')}]" for f in t.get('verified_facts', [])],
                 refs=[p.get('url') or p.get('source_url') or p.get('source_id') for p in t.get('provenance', [])])
    else:
        q, grp = qs[qid]
        b.update(group=grp, pair_id=q['pair_id'], variant=q['variant'], question_form=q['question_form'],
                 expected_verdict=q['expected_verdict'], source_url=q['source_url'])
        if qid in r6:
            b.update(origin='v0.1 Task 6 question (question-level fields of r6)', **r6[qid])
        elif qid in ev:
            e, d = ev[qid], dec.get(qid, {})
            b.update(origin='new 2026-12-02', expected=e.get('why_note'), quotes=e.get('supporting_quotes'),
                     expected_answer=e.get('expected_answer'),
                     yassin=f"entry {d.get('entry')}: {d.get('decision')} {d.get('verdict')}; {d.get('notes_verbatim')}",
                     refs=[e['source_url']] + [x['url'] for x in e.get('reviewer_references', [])])
        else:
            b.update(origin='MISSING')
    out.append(b)
Path('results/v0.2/blind_eval_work/briefs_v02.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
from collections import Counter
print(Counter(b['group'] for b in out), Counter(b.get('origin', 'test') for b in out))
print('missing expected_verdict:', [b['id'] for b in out if not b.get('expected_verdict')])
