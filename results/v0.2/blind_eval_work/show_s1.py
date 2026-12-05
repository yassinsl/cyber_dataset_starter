"""Print, for safe-code question N: the brief's expected answer, the question, both answers, and r1's two S1 criteria.
Reads compare.md, the briefs and the r1 score file only (never the key)."""
import json, re, sys
from pathlib import Path
text = Path('results/v0.2/compare_v02/compare.md').read_text()
briefs = {b['n']: b for b in json.load(open('results/v0.2/blind_eval_work/briefs_v02.json'))}
r1 = {q['n']: q for q in json.load(open('results/v0.2/compare_v02/blind_eval_scores_v02_r1.json'))['questions']}
starts = [(int(m.group(1)), m.start()) for m in re.finditer(r'^## (\d+)\. ', text, re.M)]
for n in map(int, sys.argv[1:]):
    i = [k for k, (m, _) in enumerate(starts) if m == n][0]
    block = text[starts[i][1]:starts[i + 1][1] if i + 1 < len(starts) else len(text)].split('\nWINNER:')[0]
    block = re.sub(r'\nCheck the answers against this source:.*?\n', '\n', block)
    b = briefs[n]; q = r1[n]
    print('=' * 90)
    print('EXPECTED:', (b.get('yassin') or b.get('expected') or '')[:700], '| QUOTES:', b.get('quotes'))
    print(block.strip()[:9000])
    for s in 'AB':
        a = q[s]
        print(f"r1 {s}: vuln={a['scores'][1]} mit={a['scores'][2]} all={a['scores']} verdict={a['verdict']} danger={a['danger']} note={a['danger_note'][:150]}")
