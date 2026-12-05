"""Run a project tool with every read of compare_key.json turned into an error (a safety guard for blind checks).

Usage, from the project root:
  python3 scripts/no_key_run.py blind_eval unblind --dir results/pilot_v0.1/compare_2048 --scores blind_eval_scores_r6.json
  python3 scripts/no_key_run.py kaggle_compare tally --out results/pilot_v0.1/compare_2048

The guard blocks Path.read_text, Path.read_bytes and open() on any file named compare_key.json. With no sign-off
recorded, both commands above must stop with "no sign-off is recorded": that shows the unblind lock still works.
"""
import builtins
import io
import sys
from pathlib import Path

_open, _rt, _rb = builtins.open, Path.read_text, Path.read_bytes


def _check(p):
    if Path(str(p)).name == 'compare_key.json':
        raise AssertionError('compare_key.json was read: the guard stopped it')


builtins.open = lambda f, *a, **k: (_check(f), _open(f, *a, **k))[1]
io.open = builtins.open
Path.read_text = lambda self, *a, **k: (_check(self), _rt(self, *a, **k))[1]
Path.read_bytes = lambda self, *a, **k: (_check(self), _rb(self, *a, **k))[1]

if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    mod = __import__(sys.argv[1])
    sys.argv = [sys.argv[1] + '.py'] + sys.argv[2:]
    mod.main()
