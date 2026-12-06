"""Build revision 6 of the one safe twin Yassin marked `fix` at revision 5 (Claude, 2026-12-06). AI-generated draft,
pending his review.

Why: Yassin's decisions of 2026-12-06 on revision 5 (word for word in
data/candidates/safe_twins_review_message_2026-12-06_part4.md): rows 3 and 8 approved as written; row 6 `fix`, "Prepare
the one-sentence revision for row 6", with his replacement text.

Starts from the r5 file he decided on (checked against the fingerprint he gave) and changes one sentence of row 6's
answer, by an exact (old, new) replacement that must match exactly once. Question, label, id, sources, quotes and
leakage keys are not touched. Writes data/candidates/safe_twins_2026-12-05_r6.jsonl (1 row, refuses to overwrite).
r5 and its builder stay unchanged. Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_build_r6.py
"""
import hashlib
import json
from pathlib import Path

R5 = Path('data/candidates/safe_twins_2026-12-05_r5.jsonl')
R5_SHA = 'ca21cb52dc57bb28f81a916a2019173ca3e609e91066473052bc1c503219dfe7'  # starts with the fingerprint in his message
OUT = Path('data/candidates/safe_twins_2026-12-05_r6.jsonl')
GEN = {'generated_at': '2026-12-06', 'prompt_version': 'v02-safe-twins-r6'}
KEEP = ('question', 'draft_label', 'id', 'pair_of', 'facts', 'source_ref', 'leakage_keys', 'sheet_row')
CID, ROW = 'cyber-dockerenv-002-safe', 6
OLD = ("Every command in that step can read it, including the lifecycle scripts `npm ci` runs, which can come from your "
       "dependencies.")
NEW = ("While the secret is mounted, a process with permission to read `/root/.npmrc` can access it. That includes a "
       "dependency install script if npm runs it with those permissions.")  # Yassin's replacement, word for word
NOTE = ("The sentence \"Every command in that step can read it, including the lifecycle scripts `npm ci` runs, which can come "
        "from your dependencies.\" is replaced with Yassin's two sentences word for word. Nothing else changed; the "
        "build-time and runtime marker tests are unchanged and remain proposed (not run).")


def main():
    if OUT.exists():
        raise SystemExit(f'{OUT} exists; revisions are never overwritten')
    raw = R5.read_bytes()
    if hashlib.sha256(raw).hexdigest() != R5_SHA:
        raise SystemExit(f'{R5} is not the file Yassin decided on (SHA-256 differs)')
    r5 = {t['id']: t for t in (json.loads(l) for l in raw.decode().splitlines() if l.strip())}
    t = json.loads(json.dumps(r5[CID]))
    if t['sheet_row'] != ROW:
        raise SystemExit(f'{CID} is row {t["sheet_row"]}, not {ROW}')
    if t['answer'].count(OLD) != 1:
        raise SystemExit(f'{CID}: the sentence to replace does not match exactly once')
    t['answer'] = t['answer'].replace(OLD, NEW)
    t['generation'] = {**t['generation'], **GEN}
    t['draft_revision'] = 'r6'
    t['r6_change'] = NOTE
    t['r6_request'] = ('Yassin 2026-12-06 (part 4), row 6: see '
                       'data/candidates/safe_twins_review_message_2026-12-06_part4.md')
    if any(t[k] != r5[CID][k] for k in KEEP):
        raise SystemExit(f'{CID}: a field that must stay changed')
    words = len(t['answer'].split())
    if not 60 <= words <= 250:
        raise SystemExit(f'{CID}: {words} words')
    OUT.write_text(json.dumps(t, ensure_ascii=False) + '\n')
    print(f'{ROW:2} {CID:32} {len(r5[CID]["answer"].split()):3} -> {words:3} words  {t["draft_label"]}')
    print(f'wrote {OUT}: 1 row (revision r6); r5 unchanged ({R5})')


if __name__ == '__main__':
    main()
