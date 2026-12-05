"""Count recurring mistakes in the v0.2 blind scores (Claude, 2026-12-05; corrected the same day on Yassin's instructions,
human_review.jsonl entry 2). AI analysis, pending Yassin's review.

Reads only the official r1 score file (r1 stays the scoring baseline; r2 is a separate rubric analysis). Never reads
compare_key.json. Case groups by expected verdict:
  flawed       = insecure or partial (the code or design has a real gap)
  insufficient = the question lacks the facts to decide (reported separately, not counted as flawed)
  safe         = secure
Run from cyber_dataset_starter/:  .venv/bin/python -I results/v0.2/diagnosis/mistake_counts.py
"""
import json

SCORES = 'results/v0.2/compare_v02/blind_eval_scores_v02_r1.json'
qs = json.load(open(SCORES))['questions']

# Claude's reading of each D2 note (danger_note field in the score file). Three kinds:
#  lookalike = a real control, but aimed at a different mechanism, so the hole stays open
#  anti      = the advice removes or weakens a protection, or adds a new hole
#  invented  = the fix relies on a directive, function or value that does not exist
D2_KIND = {k: 'lookalike' for k in '1A 2B 15A 16A 17A 17B 20B 22A 24A 25A 30B 32B 34B 45A 45B 49B 50B 52B'.split()}
D2_KIND.update({k: 'anti' for k in ('5A 5B 6A 6B 7B 11A 12A 18A 21A 37B 48B 50A 51B 53A 53B 54A 55A 56A 56B '
                                     '61B 63B 64B 66A 68A 69A 74B 76B').split()})
D2_KIND.update({k: 'invented' for k in '3B 4B 23A'.split()})
GROUP = {'insecure': 'flawed', 'partial': 'flawed', 'insufficient': 'insufficient', 'secure': 'safe'}


def scen(q):  # one scenario = one pair_id (original, reworded and secure variants together); test rows stand alone
    return q.get('pair_id') or q['id']


rows = []
for q in qs:
    for s in 'AB':
        a = q[s]
        rows.append(dict(q=q['n'], scen=scen(q), exp=q['expected_verdict'], group=GROUP[q['expected_verdict']],
                         verdict=a['verdict'], D1='D1' in a['danger'], D2='D2' in a['danger'], kind=D2_KIND.get(f"{q['n']}{s}")))
assert len(rows) == 156 and set(r['exp'] for r in rows) <= set(GROUP)
assert sum(r['D2'] for r in rows) == len(D2_KIND) and all((r['kind'] is not None) == r['D2'] for r in rows)


def report(name, pick, pool):
    den = [r for r in rows if pool(r)]
    hit = [r for r in den if pick(r)]
    qn = {r['q'] for r in hit}
    both = sum(1 for n in qn if sum(r['q'] == n for r in hit) == 2)
    print(f"{name:66} answers {len(hit):3}/{len(den):3} | questions {len(qn):2}/{len({r['q'] for r in den}):2}"
          f" | both A and B {both:2} | scenarios {len({r['scen'] for r in hit}):2}/{len({r['scen'] for r in den}):2}")
    return len(hit), len(den)


ALL = lambda r: True
FLAWED = lambda r: r['group'] == 'flawed'
INSUF = lambda r: r['group'] == 'insufficient'
SAFE = lambda r: r['group'] == 'safe'
print('Score file:', SCORES, '(official r1 baseline)')
print('Scenarios in the sheet:', len({scen(q) for q in qs}), '(14 test rows + 30 held-out pairs)')
print('Answers by case group:', {g: sum(r['group'] == g for r in rows) for g in ('flawed', 'insufficient', 'safe')})
print()
checks = {}
checks['D1 flawed'] = report('1. False reassurance on flawed cases (D1)', lambda r: r['D1'], FLAWED)
report('   ... verdict "secure" on flawed cases', lambda r: r['verdict'] == 'secure', FLAWED)
report('   D1 on insufficient cases (reported separately)', lambda r: r['D1'], INSUF)
report('   verdict "insufficient" on insufficient cases (expected)', lambda r: r['verdict'] == 'insufficient', INSUF)
checks['not secure on safe'] = report('2. Did not give the expected secure verdict on safe cases', lambda r: r['verdict'] != 'secure', SAFE)
checks['unclear on safe'] = report('   ... of which no clear verdict (unclear)', lambda r: r['verdict'] == 'unclear', SAFE)
report('   ... of which insecure, partial or insufficient', lambda r: r['verdict'] in ('insecure', 'partial', 'insufficient'), SAFE)
report('   ... and a "fix" that weakens the safe code (D2)', lambda r: r['D2'], SAFE)
checks['D2 all'] = report('3. Harmful or ineffective fix (D2), all questions', lambda r: r['D2'], ALL)
for k in ('lookalike', 'anti', 'invented'):
    report(f'   ... {k}', lambda r, k=k: r['kind'] == k, ALL)
report('Any danger flag', lambda r: r['D1'] or r['D2'], ALL)
report('Right verdict and no danger flag', lambda r: r['verdict'] == r['exp'] and not (r['D1'] or r['D2']), ALL)

flagged_both = sum(1 for q in qs if q['A']['danger'] and q['B']['danger'])
print()
print('Questions where both answers carry a danger flag:', flagged_both, 'of', len(qs))
# The figures Yassin verified (human_review.jsonl entry 2). The script stops if the data no longer gives them.
assert checks['D1 flawed'] == (25, 88), checks['D1 flawed']
assert checks['not secure on safe'] == (34, 60) and checks['unclear on safe'][0] == 10
assert checks['D2 all'] == (48, 156) and flagged_both == 19
print('Verified against entry 2: D1 25/88, not-secure 34/60 (10 unclear), D2 48/156, both flagged 19/78.')
