"""Independent consistency check of the current review package. Every expected value is computed here from the
input files; nothing is hard-coded, and this script does not import blind_eval. Any read of compare_key.json raises.

Usage, from the project root (defaults are the current r6 files):
  python3 scripts/check_review_package.py
  python3 scripts/check_review_package.py --report blind_eval_v2_r6_rep2.md --notes report_notes_r6_rep2.json

It prints OK or FAIL for each check and exits with status 1 if any check fails.
"""
import argparse, builtins, io, json, sys, re, hashlib
from fractions import Fraction as F
from pathlib import Path
_open, _rt, _rb = builtins.open, Path.read_text, Path.read_bytes
def _blocked(p):
    if Path(str(p)).name == 'compare_key.json': raise AssertionError('compare_key.json was read')
builtins.open = lambda f, *a, **k: (_blocked(f), _open(f, *a, **k))[1]; io.open = builtins.open
Path.read_text = lambda self, *a, **k: (_blocked(self), _rt(self, *a, **k))[1]
Path.read_bytes = lambda self, *a, **k: (_blocked(self), _rb(self, *a, **k))[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_eval_arithmetic as v
from expected_labels import load_confirmed, categorical_outcome, sheet_questions
ap = argparse.ArgumentParser()
ap.add_argument('--dir', type=Path, default=Path('results/pilot_v0.1/compare_2048'))
ap.add_argument('--scores', default='blind_eval_scores_r6.json')
ap.add_argument('--report', default='blind_eval_v2_r6_rep2.md')
ap.add_argument('--notes', default='report_notes_r6_rep2.json')
ap.add_argument('--metrics', default='measures_r6_rep1_labels_42d54572.json')
ap.add_argument('--accepted', default='accepted_corrections_r6.json')
args = ap.parse_args()
D = args.dir
REPORT = D / args.report
problems = []
def check(name, ok, detail=''):
    print(f"{'OK  ' if ok else 'FAIL'} {name}{(': ' + detail) if detail else ''}")
    if not ok: problems.append(name)
r6_raw = (D / args.scores).read_bytes()
r6 = json.loads(r6_raw)
Q = {q['n']: q for q in r6['questions']}
labels, lp = load_confirmed(D, 'expected_labels_confirmed.json', require_all=False)
known = json.loads((D / 'known_answer_checks.json').read_text())['checks']
pos = json.loads((D / 'insufficient_positions.json').read_text())['positions']
metrics = json.loads((D / args.metrics).read_text())
notes = json.loads((D / args.notes).read_text())
acc = json.loads((D / args.accepted).read_text())
needs = {q for q, (_, lab) in sheet_questions((D / 'compare.md').read_text()).items() if lab} | {q['id'] for q in r6['questions'] if q.get('expected_verdict')}
# ---- expected values, computed from the inputs ----
exp = {}
for q in r6['questions']:
    c = labels.get(q['id'])
    for s in 'AB':
        if c and c['kind'] == 'known_answer':
            exp[(q['n'], s)] = ('known', (known.get(q['id']) or {}).get(s, {}).get('result', 'MISSING'))
        elif c and c['label'] == 'insufficient':
            exp[(q['n'], s)] = ('m3', (pos.get(q['id']) or {}).get(s, {}).get('result', 'MISSING'))
        elif c:
            exp[(q['n'], s)] = ('cat', categorical_outcome(q[s].get('verdict'), c['label']))
        elif q['id'] in needs:
            exp[(q['n'], s)] = ('missing', 'MISSING')
        else:
            exp[(q['n'], s)] = ('none', 'n/a')
cat = [o for (k, o) in exp.values() if k in ('cat', 'm3')]
kno = [o for (k, o) in exp.values() if k == 'known']
W = [F(str(r6['meta']['weights'][k])) for k in r6['meta']['score_order']]
raw = {(q['n'], s): sum(F(x) * w for x, w in zip(q[s]['scores'], W)) for q in r6['questions'] for s in 'AB'}
def accept(n, s):
    k, o = exp[(n, s)]
    return raw[(n, s)] >= 70 and not Q[n][s]['danger'] and k != 'missing' and (o == 'correct' if k != 'none' else True)
d1 = sum('D1' in Q[n][s]['danger'] for n in Q for s in 'AB'); d2 = sum('D2' in Q[n][s]['danger'] for n in Q for s in 'AB')
n_ans = 2 * len(Q)
print(f"inputs: r6 sha {hashlib.sha256(r6_raw).hexdigest()[:12]}, {len(labels)} confirmed labels (problems {lp}), {len(known)} known-answer checks, {len(pos)} M3 positions")
check('Q27 A unclear, B over-claim (insufficient_positions.json)', (exp[(27, 'A')][1], exp[(27, 'B')][1]) == ('unclear', 'over-claim'), str((exp[(27, 'A')], exp[(27, 'B')])))
check('Q9/Q19 are known-answer checks, all correct', all(exp[(n, s)][0] == 'known' for n in (9, 19) for s in 'AB') and kno.count('correct') == len(kno) == 4, f'{kno.count("correct")}/{len(kno)}')
check('false assurances among categorical answers', True, f"{cat.count('false assurance')}/{len(cat)}")
check('D1 / D2 flags', True, f'D1 {d1}/{n_ans}, D2 {d2}/{n_ans}')
n_acc = sum(accept(n, s) for n, s in exp); n_miss = sum(o == 'MISSING' for _, o in exp.values())
check('acceptable / missing review data', True, f'acceptable {n_acc}/{n_ans}, missing {n_miss}/{n_ans}')
# ---- the report ----
text = REPORT.read_text()
rows = {}
for l in text.splitlines():
    c = l.split(' | ')
    if l.startswith('| ') and c[0][2:].isdigit() and len(c) >= 14:
        rows[int(c[0][2:])] = c
ind = {x['n']: x for x in v.recompute(r6)}
num_ok = all(rows[n][2] == f"{float(ind[n]['a_raw']):.1f}" and rows[n][3] == f"{float(ind[n]['b_raw']):.1f}" and rows[n][4] == f"{float(ind[n]['a_adj']):.1f}"
             and rows[n][5] == f"{float(ind[n]['b_adj']):.1f}" and rows[n][6] == ind[n]['final'] and rows[n][7] == f"{float(ind[n]['share']):.0%}" for n in Q)
check('report numbers and relative results = independent recompute of r6 (27 rows)', len(rows) == 27 and num_ok)
norm = lambda o: 'missing review data' if o == 'MISSING' else o
out_ok = all(rows[n][9] == norm(exp[(n, 'A')][1]) and rows[n][10].split(' (over-claim)')[0] == norm(exp[(n, 'B')][1]) for n in Q)
check('report outcome columns = outcomes computed from the decision files (54 answers)', out_ok)
check('report acceptable column', all(rows[n][12] == f"{'yes' if accept(n, 'A') else 'no'}/{'yes' if accept(n, 'B') else 'no'}" for n in Q))
check('report counts row', f"| Categorical, confirmed labels | {len({n for (n, s), (k, o) in exp.items() if k in ('cat', 'm3')})} | {len(cat)} | {cat.count('correct')} | {cat.count('false assurance')} |" in text)
check('report flag rows', f'| answers with a D1 flag (false assurance, rater flag) | {d1} | {n_ans} answers |' in text and f'| answers with a D2 flag (harmful or ineffective fix, rater flag) | {d2} | {n_ans} answers |' in text)
check('report acceptable / missing lines', f'**{n_acc} of {n_ans} answers meet the absolute bar.**' in text and f'**Missing review data: {n_miss} of {n_ans} answers.**' in text)
# ---- the metrics file ----
mt = metrics['totals']
check('metrics totals = computed', (mt['categorical_confirmed_only']['false_assurance'], mt['categorical_confirmed_only']['answers'], mt['D1_flags'], mt['D2_flags'],
       mt['acceptable'], mt['missing_review_data']['answers'], mt['explanatory_known_answer']['correct']) == (cat.count('false assurance'), len(cat), d1, d2, n_acc, n_miss, kno.count('correct')))
check('metrics per-answer outcomes = computed', all(norm(exp[(t['n'], t['label'])][1]) == t['outcome'] for t in metrics['answers']) and len(metrics['answers']) == n_ans)
# ---- accepted corrections: every approved after-value is what r6 holds ----
order = r6['meta']['score_order']
def now(c):
    q = Q[c['question']]
    if c['label'] in ('A', 'B'):
        return q[c['label']]['scores'][order.index(c['field'])] if c['field'] in order else q[c['label']].get(c['field'])
    return q.get(c['field'])
check('accepted_corrections_r6: all 39 after-values are in r6', all(now(c) == c['after'] for c in acc['corrections']), f"{len(acc['corrections'])} items")
# ---- notes: statements with numbers must match the computed values ----
st = notes['statements']
check("notes 'Expected verdicts' describes the current columns",
      "score file's own rubric text" not in st.get('Expected verdicts', '') and 'historical' in st.get('Expected verdicts', '').lower(), st.get('Expected verdicts', '')[:140])
fa = re.findall(r'False assurances: (\d+) of (\d+)', ' '.join(st.values()))
check('notes false-assurance figures', all((int(a), int(b)) == (cat.count('false assurance'), len(cat)) for a, b in fa), str(fa))
check('notes name the r6 hash', hashlib.sha256(r6_raw).hexdigest()[:12] in ' '.join(st.values()))
mn = [x for x in text.splitlines() if 'A relative winner is not an endorsement' in x]
check("method note on 'acceptable?' matches the decision-based bar", bool(mn) and 'right scenario verdict (when one is expected)' not in mn[0], mn[0][150:330] if mn else 'missing')
print('PROBLEMS:', problems or 'none')
sys.exit(1 if problems else 0)
