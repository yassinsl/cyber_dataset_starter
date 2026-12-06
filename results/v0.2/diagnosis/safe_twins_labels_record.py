"""Record Yassin's approval of the 20 safe-twin labels (Claude, 2026-12-06). Runs once; refuses to run twice.

His message (chat, 2026-12-06) approves "all 20 labels in draft `939454e2dfa9` as written" and asks Claude to "Record my
label decision once, add the 20 labels to the reviewed set, update the checker's default, and rerun it."

This script:
  1. checks the draft is the file he approved (SHA-256 starts with 939454e2dfa9) and entry 8 does not exist yet;
  2. writes data/verdict_labels_reviewed_2026-12-06_safe_twins.jsonl = the 214 rows of the current reviewed set, byte
     for byte, followed by the 20 approved labels (draft author and reviewer recorded);
  3. appends entry 8 to data/verdict_labels_reviews.jsonl with his message word for word.
Changing the checker's default (scripts/dataset_lint.py) and rerunning it are separate steps.
Run from cyber_dataset_starter/:  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_labels_record.py
"""
import hashlib
import json
from pathlib import Path

D = Path('data')
DRAFT = D / 'verdict_labels_draft_2026-12-06_safe_twins.jsonl'
DRAFT_SHA = '939454e2dfa9f6f44e8d56fb175d9bffde7b1ec022cd3db10b7ad5510716d901'
PREV = D / 'verdict_labels_reviewed_2026-12-03_batch9_10.jsonl'
PREV_SHA = '154a9e40964ffd87461c8919b67cf59c080d94913b44d67b2059ec791a099178'
OUT = D / 'verdict_labels_reviewed_2026-12-06_safe_twins.jsonl'
LOG = D / 'verdict_labels_reviews.jsonl'
MESSAGE = ('I approve all 20 labels in draft `939454e2dfa9` as written. Please make two edits to the preview report. In row '
           '19’s summary, specify that decryption requires the matching private key or its backup. In the counts table, '
           'explain that the 44 `n/a` entries comprise 30 inconclusive yes/no questions, 13 open questions, and 1 choice '
           'question.\n\nRecord my label decision once, add the 20 labels to the reviewed set, update the checker’s '
           'default, and rerun it. Report the actual results and confirm that the 234 label records cover 220 current '
           'examples plus 14 historical records.')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    if sha(DRAFT) != DRAFT_SHA:
        raise SystemExit(f'{DRAFT} is not the draft he approved')
    if sha(PREV) != PREV_SHA:
        raise SystemExit(f'{PREV} changed since entry 7')
    log = [json.loads(l) for l in LOG.read_text().splitlines() if l.strip()]
    if OUT.exists() or any(e['entry'] == 8 or e.get('reviews_sha256') == DRAFT_SHA for e in log):
        raise SystemExit('already recorded; nothing written')
    if [e['entry'] for e in log] != list(range(1, 8)):
        raise SystemExit(f'unexpected entries {[e["entry"] for e in log]}')
    draft = [json.loads(l) for l in DRAFT.read_text().splitlines() if l.strip()]
    prev_ids = {json.loads(l)['id'] for l in PREV.read_text().splitlines() if l.strip()}
    if len(draft) != 20 or any(d['id'] in prev_ids for d in draft):
        raise SystemExit('draft must hold 20 labels, none already reviewed')
    new = [{'id': d['id'], 'verdict': d['verdict'], 'question_form': d['question_form'],
            'expected_answer': d['expected_answer'],
            'labeled_by': 'Claude draft 2026-12-06; accepted by Yassin Lahssini 2026-12-06 (verdict_labels_reviews.jsonl entry 8)',
            'status': 'current (approved example, safe twins), human-reviewed', 'reviewed_from_sha256': DRAFT_SHA,
            'label_of_version': d['label_of_version']} for d in draft]
    OUT.write_bytes(PREV.read_bytes() + ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in new).encode())
    entry = {
        'entry': 8, 'recorded_at': '2026-12-06', 'reviewer': 'Yassin Lahssini', 'kind': 'human review (chat message)',
        'reviews': str(DRAFT), 'reviews_sha256': DRAFT_SHA,
        'decision': 'approved: all 20 safe-twin labels as drafted (verdict, question type and expected answer)',
        'accepted_ids': [d['id'] for d in draft],
        'result_file': str(OUT), 'result_sha256': sha(OUT),
        'previous_reviewed_files': [f'{p} (unchanged)' for p in (
            'data/verdict_labels_reviewed.jsonl', 'data/verdict_labels_reviewed_2026-11-29.jsonl',
            'data/verdict_labels_reviewed_2026-11-29_batch4.jsonl', 'data/verdict_labels_reviewed_2026-12-02_batch56.jsonl',
            'data/verdict_labels_reviewed_2026-12-02_batch7.jsonl', 'data/verdict_labels_reviewed_2026-12-03_batch8.jsonl',
            str(PREV))],
        'authorship': 'Labels drafted by Claude on 2026-12-06 (AI draft) from the versions Yassin approved; approved by '
                      'Yassin. The 214 earlier rows are copied unchanged.',
        'message_verbatim': MESSAGE,
        'message_context': 'His message after Claude sent the label review sheet '
                           '`data/verdict_labels_preview_2026-12-06_safe_twins.md` for draft '
                           f'`{DRAFT}` (sha256 {DRAFT_SHA}). The work log entry "17:54 — cyber_dataset_starter — Codex" '
                           '(~/brain/00-inbox/2026-12-06.md) says Codex reviewed the draft and recommended accepting it; '
                           'Yassin sent the decision in chat as his own.',
        'recorded_by': 'Claude, copying the message exactly; Claude made no decision here.'}
    with LOG.open('a') as f:
        f.write(json.dumps(entry, ensure_ascii=False) + '\n')
    print(f'wrote {OUT}: {len(prev_ids)} earlier rows + {len(new)} = {len(prev_ids) + len(new)} rows, sha256 {entry["result_sha256"]}')
    print(f'appended entry 8 to {LOG}')


if __name__ == '__main__':
    main()
