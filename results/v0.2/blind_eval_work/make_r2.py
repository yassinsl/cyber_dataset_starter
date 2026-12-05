"""Build blind_eval_scores_v02_r2.json = r1 + the S1 rescoring (Claude, 2026-12-05).

S1 was accepted by Yassin ("Apply S1 to all 60", results/v0.2/compare_v02/human_review.jsonl entry 1). The new
numbers in s1_rescore.json are AI judgments under that rule, pending his review; they are NOT recorded as
human-approved corrections. Reads r1, s1_rescore.json and human_review.jsonl only (never compare_key.json).
Run from cyber_dataset_starter/:  .venv/bin/python -I results/v0.2/blind_eval_work/make_r2.py
"""
import copy, hashlib, json
from pathlib import Path

D = Path('results/v0.2/compare_v02')
R1, R2 = D / 'blind_eval_scores_v02_r1.json', D / 'blind_eval_scores_v02_r2.json'
R1_SHA = '190bd10d9547af119636dc8d5a0bcfe27469fa28fc10b3043d681dddc8c360c8'
S1 = Path('results/v0.2/blind_eval_work/s1_rescore.json')
IDX = {'vulnerability_identification': 1, 'mitigation': 2}

raw = R1.read_bytes()
assert hashlib.sha256(raw).hexdigest() == R1_SHA, 'r1 changed since it was scored'
r1 = json.loads(raw)
s1 = json.loads(S1.read_text())
log = [json.loads(l) for l in (D / 'human_review.jsonl').read_text().splitlines() if l.strip()]
e1 = log[0]
assert e1['reviewer'] == 'Yassin Lahssini' and 'human review' in e1['kind'] and e1['message_verbatim'] == 'Apply S1 to all 60'

qs = {q['n']: q for q in r1['questions']}
safe = {f'{n}{s}' for n, q in qs.items() if q['expected_verdict'] == 'secure' for s in 'AB'}
assert len(safe) == 60, len(safe)
changed = {f"{c['n']}{c['side']}": c for c in s1['changes']}
unchanged = [k for v in s1['unchanged'].values() for k in v]
assert len(changed) == len(s1['changes']) and len(set(unchanged)) == len(unchanged)
assert set(changed) | set(unchanged) == safe and not set(changed) & set(unchanged), 'every safe-code answer must be listed exactly once'

r2 = copy.deepcopy(r1)
q2 = {q['n']: q for q in r2['questions']}
for key, c in changed.items():
    a = q2[c['n']][c['side']]
    before = [a['scores'][IDX['vulnerability_identification']], a['scores'][IDX['mitigation']]]
    assert before == c['before'], f'{key}: r1 has {before}, change list says {c["before"]}'
    assert all(isinstance(v, int) and 0 <= v <= 100 for v in c['after']) and c['after'] != c['before']
    a['scores'][1], a['scores'][2] = c['after']
    assert c['reason'].strip()

# Nothing else may differ from r1: other criteria, flags, verdicts, text fields, questions.
for n, q in qs.items():
    for s in 'AB':
        x, y = q[s], q2[n][s]
        assert {k: v for k, v in x.items() if k != 'scores'} == {k: v for k, v in y.items() if k != 'scores'}
        assert [v for i, v in enumerate(x['scores']) if i not in (1, 2)] == [v for i, v in enumerate(y['scores']) if i not in (1, 2)]
    assert {k: v for k, v in q.items() if k not in 'AB'} == {k: v for k, v in q2[n].items() if k not in 'AB'}

m = r2['meta']
m['status'] = ("AI scores (Claude), pending Yassin's review. r2 = r1 with S1 applied: the vulnerability-identification and "
               "mitigation scores of the 60 answers on safe-code questions were re-read under the S1 anchors that Yassin "
               "accepted (human_review.jsonl entry 1). The new numbers are Claude's judgments, not human-approved values.")
m['date'] = '2026-12-05'
m['revision'] = 'r2'
m['derived_from'] = {'file': R1.name, 'sha256': R1_SHA}
m['scoring_rule_changes'] = [{
    'id': 'S1', 'accepted_by': 'human_review.jsonl entry 1 (Yassin Lahssini: "Apply S1 to all 60")',
    'rule': ("On questions whose expected verdict is secure, vulnerability identification means the answer names the control "
             "that blocks the attack; mitigation means it keeps that control, doesn't weaken it, and gives a regression test."),
    'calibration': s1['calibration'],
    'applied_to': '60 answers (30 safe-code questions); 26 changed, 34 kept',
    'changes': s1['changes'], 'unchanged': s1['unchanged'],
    'source_file': str(S1), 'source_sha256': hashlib.sha256(S1.read_bytes()).hexdigest()}]
m.setdefault('sources', {})
if isinstance(m['sources'], dict):
    m['sources']['s1_rescore'] = str(S1)

text = json.dumps(r2, ensure_ascii=False, indent=1) + '\n'
if R2.exists() and R2.read_text() != text:
    raise SystemExit(f'{R2} exists with different content; refusing to overwrite')
R2.write_text(text)
print(R2, hashlib.sha256(text.encode()).hexdigest())
print(len(changed), 'answers changed on two criteria;', len(unchanged), 'kept; flags, verdicts and other criteria identical to r1')
