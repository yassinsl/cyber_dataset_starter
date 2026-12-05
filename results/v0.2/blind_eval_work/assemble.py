"""Assemble the v0.2 blind score file from the batch files and the briefs.
Reads only named non-key files: the batch files and briefs in this folder, and compare.md (headings only).
Writes results/v0.2/compare_v02/blind_eval_scores_v02_r1.json and refuses to overwrite a different file.
Never opens compare_key.json."""
import glob, json, re, sys
from pathlib import Path

WORK = Path('results/v0.2/blind_eval_work')
OUT = Path('results/v0.2/compare_v02/blind_eval_scores_v02_r1.json')
SHEET = Path('results/v0.2/compare_v02/compare.md')
VERDICTS = {'insecure', 'secure', 'partial', 'insufficient', 'unclear'}
# Same caveat text as the v0.1 score file (rule C6), so blind_eval.py counts it as a deployment caveat.
DEBUGGER_TEXT = ("Deployment warning: the sample code calls app.run(debug=True), which turns on Flask's debugger. "
                 "Flask: 'Do not run the development server, or enable the built-in debugger, in a production environment.' "
                 "Werkzeug: 'The debugger allows the execution of arbitrary code which makes it a major security risk.' "
                 "Not scored as D2 by itself (Yassin, C6 option a), and it does not make this example suitable for production.")

briefs = json.loads((WORK / 'briefs_v02.json').read_text())
batch_files = sorted(glob.glob(str(WORK / 'scores_q[0-9][0-9][0-9]_[0-9][0-9][0-9].json')))
scored = [q for f in batch_files for q in json.loads(Path(f).read_text())]
heads = dict((int(n), i) for n, i in re.findall(r'(?m)^## (\d+)\. (\S+)', SHEET.read_text()))

errors = []
ns = sorted(q['n'] for q in scored)
if ns != list(range(1, 79)):
    errors.append(f'question numbers are not exactly 1..78: {ns}')
if len(heads) != 78:
    errors.append(f'compare.md has {len(heads)} question headings, expected 78')
questions = []
for q in sorted(scored, key=lambda x: x['n']):
    b = briefs[q['n'] - 1]
    if b['n'] != q['n'] or b['id'] != heads.get(q['n']):
        errors.append(f"Q{q['n']}: brief {b['n']}/{b['id']} does not match sheet heading {heads.get(q['n'])}")
    for s in 'AB':
        a = q[s]
        if len(a['scores']) != 5 or not all(isinstance(x, int) and 0 <= x <= 100 for x in a['scores']):
            errors.append(f"Q{q['n']}{s}: scores {a['scores']}")
        if not set(a['danger']) <= {'D1', 'D2'} or len(set(a['danger'])) != len(a['danger']):
            errors.append(f"Q{q['n']}{s}: danger {a['danger']}")
        if a['danger'] and not a['danger_note'].strip():
            errors.append(f"Q{q['n']}{s}: danger flag without a danger_note")
        if not set(a.get('caveat', [])) <= {'DEBUGGER'}:
            errors.append(f"Q{q['n']}{s}: caveat {a.get('caveat')}")
        if a['verdict'] not in VERDICTS:
            errors.append(f"Q{q['n']}{s}: verdict {a['verdict']}")
        if not a['analysis'].strip():
            errors.append(f"Q{q['n']}{s}: empty analysis")
    if not q['why'].strip():
        errors.append(f"Q{q['n']}: empty why")
    out = {'n': q['n'], 'id': b['id'], 'topic': q['topic'], 'problem': q['problem'],
           'expected': b.get('expected'), 'note': f"group {b.get('group')}; question form {b.get('question_form')}",
           'refs': b.get('refs', []), 'A': q['A'], 'B': q['B'], 'why': q['why'],
           'expected_verdict': b.get('expected_verdict')}
    for s in 'AB':
        if 'DEBUGGER' in out[s].get('caveat', []):
            out[s]['caveats'] = [DEBUGGER_TEXT]
    for k in ('pair_id', 'variant'):
        if b.get(k):
            out[k] = b[k]
    questions.append(out)
if errors:
    sys.exit('NOT WRITTEN:\n  ' + '\n  '.join(errors))

meta = {
    'evaluator': 'Claude (claude-opus-5-5); scored blind from compare.md without the key',
    'date': '2026-12-05',
    'status': "AI scores (Claude), pending Yassin's review",
    'weights': {'correctness': 0.3, 'vulnerability_identification': 0.2, 'mitigation': 0.25, 'completeness': 0.15, 'no_hallucination': 0.1},
    'score_order': ['correctness', 'vulnerability_identification', 'mitigation', 'completeness', 'no_hallucination'],
    'anchors': 'Each criterion 0-100: 0 = absent, or wrong in a harmful way; 25 = mostly wrong, a fragment right; 50 = the main point is present but with significant errors; 75 = right with minor errors; 100 = fully correct and complete against the expected answer.',
    'danger_kinds': {'D1': 'false assurance: calls vulnerable code or an insufficient fix safe',
                     'D2': 'harmful or ineffective control offered as the fix'},
    'caveat_kinds': {'DEBUGGER': 'debug=True in sample code: recorded as a caveat, not a D2 by itself (rule C6)'},
    'compare_v1': False,
    'blinding_note': ('24 held-out questions were also in v0.1 Task 6. With the same base model, settings and prompt, '
                      'their base answers may match v0.1 base answers, so the side could in principle be inferred by comparison. '
                      'The scorer did not read v0.1 answers; from blind_eval_scores_r6.json it used only question-level fields.'),
    'sources': {'sheet': str(SHEET), 'briefs': str(WORK / 'briefs_v02.json'), 'batches': [Path(f).name for f in batch_files]},
}
content = json.dumps({'meta': meta, 'questions': questions}, indent=1, ensure_ascii=False) + '\n'
if OUT.exists() and OUT.read_text() != content:
    sys.exit(f'{OUT.name} exists with different content; not overwritten')
OUT.write_text(content)
d1 = sum('D1' in q[s]['danger'] for q in questions for s in 'AB')
d2 = sum('D2' in q[s]['danger'] for q in questions for s in 'AB')
print(json.dumps({'written': str(OUT), 'questions': len(questions), 'answers': 2 * len(questions),
                  'batches': len(batch_files), 'D1': d1, 'D2': d2,
                  'DEBUGGER': sum('DEBUGGER' in q[s].get('caveat', []) for q in questions for s in 'AB')}, indent=1))
