"""Print the brief and the blind-sheet block of questions N..M (reads compare.md and briefs only)."""
import json, re, sys
from pathlib import Path
text = Path('results/v0.2/compare_v02/compare.md').read_text()
briefs = {b['n']: b for b in json.load(open('results/v0.2/blind_eval_work/briefs_v02.json'))}
starts = [(int(m.group(1)), m.start()) for m in re.finditer(r'^## (\d+)\. ', text, re.M)]
lo, hi = int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else int(sys.argv[1])
for i, (n, s) in enumerate(starts):
    if not lo <= n <= hi:
        continue
    e = starts[i + 1][1] if i + 1 < len(starts) else len(text)
    block = text[s:e].split('\nWINNER:')[0]
    b = {k: v for k, v in briefs[n].items() if k not in ('n',)}
    print('=' * 100); print('BRIEF', json.dumps(b, ensure_ascii=False, indent=0)[:3500]); print('-' * 100); print(block)
