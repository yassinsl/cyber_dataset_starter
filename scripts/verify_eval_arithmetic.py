"""Independent re-computation of the rule-v2 arithmetic (does not import blind_eval.py).

Recomputes, with exact fractions and its own loops: weighted scores, penalties, adjusted scores,
gaps, verdicts and the sensitivity ("stable in") share over the 729 variations, then compares
them with what blind_eval.py produced and with the WINNER/VERDICT lines in compare.md.
It never reads compare_key.json.

  python scripts/verify_eval_arithmetic.py --dir results/pilot_v0.1/compare_2048
"""
import argparse
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import re
import subprocess
import sys

MARGIN, STABLE, PENALTIES, DELTAS = F(5), F(4, 5), (F(5), F(10), F(15)), (F(-1, 20), F(0), F(1, 20))


def weighted(scores, weights):
    return sum(F(s) * w for s, w in zip(scores, weights))


def adjusted_exact(score, danger, penalty):
    return max(F(0), score - penalty * len(set(danger)))


def decide(a, b):
    if abs(a - b) < MARGIN:
        return 'tie (correct)' if min(a, b) >= 70 else 'tie (incorrect)'
    return 'A' if a > b else 'B'


def variations(base):
    for ds in itertools.product(DELTAS, repeat=len(base)):
        w = [max(F(0), x + d) for x, d in zip(base, ds)]
        total = sum(w)
        for pen in PENALTIES:
            yield [x / total for x in w], pen


def recompute(data):
    order = data['meta']['score_order']
    base = [F(str(data['meta']['weights'][k])) for k in order]
    assert sum(base) == 1, 'weights must sum to 1'
    rows = []
    for q in data['questions']:
        a_raw, b_raw = weighted(q['A']['scores'], base), weighted(q['B']['scores'], base)
        a_adj, b_adj = adjusted_exact(a_raw, q['A']['danger'], F(10)), adjusted_exact(b_raw, q['B']['danger'], F(10))
        main = decide(a_adj, b_adj)
        votes = [decide(adjusted_exact(weighted(q['A']['scores'], w), q['A']['danger'], p),
                        adjusted_exact(weighted(q['B']['scores'], w), q['B']['danger'], p)) for w, p in variations(base)]
        share = F(sum(v == main for v in votes), len(votes))
        final = main if share >= STABLE else 'uncertain'
        rows.append({'n': q['n'], 'a_raw': a_raw, 'b_raw': b_raw, 'a_adj': a_adj, 'b_adj': b_adj, 'gap': abs(a_adj - b_adj),
                     'main': main, 'share': share, 'final': final, 'variations': len(votes),
                     'winner': final if final in ('A', 'B') else ('tie' if final.startswith('tie') else 'uncertain')})
    return rows


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--dir', type=Path, required=True)
    p.add_argument('--scores', default='blind_eval_scores.json')
    p.add_argument('--no-sheet', action='store_true', help='skip the WINNER/VERDICT comparison (for a score version not yet applied to compare.md)')
    args = p.parse_args()
    data = json.loads((args.dir / args.scores).read_text())
    mine = recompute(data)
    script = Path(__file__).with_name('blind_eval.py')
    out = subprocess.run([sys.executable, str(script), 'report', '--rule', 'v2', '--dir', str(args.dir), '--dry', '--scores', args.scores],
                         capture_output=True, text=True, check=True).stdout
    theirs = {}
    for line in out.splitlines():
        m = re.match(r'Q\s*(\d+)\s+adj A\s+([\d.]+)\s+B\s+([\d.]+)\s+-> (.+?)\s+stable (\d+)%', line)
        if m:
            theirs[int(m.group(1))] = (float(m.group(2)), float(m.group(3)), m.group(4).strip(), int(m.group(5)))
    sheet = (args.dir / 'compare.md').read_text()
    lines = {}
    for block in re.split(r'(?m)^## (?=\d+\. )', sheet)[1:]:
        n = int(block.split('.')[0])
        get = lambda k: (re.search(rf'(?m)^{k}:[ \t]*(\S*)', block) or [None, ''])[1]
        lines[n] = {'WINNER': get('WINNER'), 'VERDICT_A': get('VERDICT_A'), 'VERDICT_B': get('VERDICT_B')}
    problems, notes = [], []
    for r in mine:
        n = r['n']
        t = theirs.get(n)
        if t is None:
            problems.append(f'Q{n}: blind_eval.py printed no row')
            continue
        if abs(float(r['a_adj']) - t[0]) > 0.051 or abs(float(r['b_adj']) - t[1]) > 0.051:
            problems.append(f'Q{n}: adjusted scores differ ({float(r["a_adj"]):.2f}/{float(r["b_adj"]):.2f} vs {t[0]}/{t[1]})')
        if r['final'] != t[2]:
            problems.append(f'Q{n}: verdict differs ({r["final"]} vs {t[2]})')
        if round(float(r['share']) * 100) != t[3]:
            problems.append(f'Q{n}: stability differs ({float(r["share"]):.1%} vs {t[3]}%)')
        if args.no_sheet:
            pass
        elif data['meta'].get('compare_v1', True):
            if lines.get(n, {}).get('WINNER') != r['winner']:
                notes.append(f'Q{n}: historical sheet holds the rule-v1 verdict {lines.get(n, {}).get("WINNER")!r}; rule v2 gives {r["winner"]!r} (expected, not an error)')
        elif lines.get(n, {}).get('WINNER') != r['winner']:
            problems.append(f'Q{n}: sheet WINNER {lines.get(n, {}).get("WINNER")!r} vs computed {r["winner"]!r}')
        q = next(x for x in data['questions'] if x['n'] == n)
        for lab in 'AB':
            if not args.no_sheet and q[lab].get('verdict') and lines[n][f'VERDICT_{lab}'] != q[lab]['verdict']:
                problems.append(f'Q{n}: sheet VERDICT_{lab} differs from the score file')
        if abs(r['gap'] - MARGIN) < F(1, 2):
            notes.append(f'Q{n}: gap {float(r["gap"]):.2f} is within 0.5 of the 5-point margin')
        if abs(r['share'] - STABLE) < F(1, 20):
            notes.append(f'Q{n}: stability {float(r["share"]):.1%} is within 5 points of the 80% threshold')
    report = {'questions': len(mine), 'variations_per_question': mine[0]['variations'], 'mismatches': problems, 'close_calls': notes,
              'rows': [{'n': r['n'], 'a_raw': round(float(r['a_raw']), 4), 'b_raw': round(float(r['b_raw']), 4),
                        'a_adj': round(float(r['a_adj']), 4), 'b_adj': round(float(r['b_adj']), 4),
                        'verdict': r['final'], 'stable_share': round(float(r['share']), 4)} for r in mine]}
    (args.dir / ('arithmetic_check' + args.scores[len('blind_eval_scores'):])).write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'rows'}, indent=2))
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
