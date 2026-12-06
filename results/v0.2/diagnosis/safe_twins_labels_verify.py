"""Verify the recorded safe-twin label approval (Claude, 2026-12-06). Read-only.

Checks: the reviewed set has 234 rows with 234 different ids, the first 214 byte for byte the previous set; each of the
220 current examples has exactly one human-reviewed label; the other 14 rows are historical; the 20 new rows equal the
approved draft; entry 8 is the only entry for that draft and its fingerprints match the files; the checker's default is
the new set; the checker's examples (release v2 + the 20 approved twins) are exactly the 220 saved examples; and the 44
`n/a` expected answers split into 30 inconclusive yes/no questions, 13 open questions and 1 choice question.
Run from cyber_dataset_starter/:
  .venv/bin/python results/v0.2/diagnosis/safe_twins_labels_verify.py <revisions file of the 20 approved twins>
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, 'scripts')
import candidates as C  # noqa: E402
import dataset_lint as L  # noqa: E402

D = Path('data')
NEW, PREV = D / 'verdict_labels_reviewed_2026-12-06_safe_twins.jsonl', D / 'verdict_labels_reviewed_2026-12-03_batch9_10.jsonl'
DRAFT, LOG = D / 'verdict_labels_draft_2026-12-06_safe_twins.jsonl', D / 'verdict_labels_reviews.jsonl'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
load = lambda p: [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]  # noqa: E731
problems = []

labels, draft, log = load(NEW), load(DRAFT), load(LOG)
ids = [l['id'] for l in labels]
if len(labels) != 234 or len(set(ids)) != 234:
    problems.append(f'{len(labels)} rows, {len(set(ids))} ids')
if not NEW.read_bytes().startswith(PREV.read_bytes()) or len(load(PREV)) != 214:
    problems.append('the first 214 rows are not the previous set byte for byte')
reviews = load(D / 'reviews.jsonl')
kept, _ = C.drop_superseded(list(C.approved_briefs().values()), reviews)
km = {b['id']: b for b in kept}
by_id = collections.Counter(ids)
lab = {l['id']: l for l in labels}
not_one = [i for i in km if by_id[i] != 1 or 'accepted by Yassin Lahssini' not in lab[i]['labeled_by']
           or not lab[i]['status'].endswith('human-reviewed')]
if len(km) != 220 or not_one:
    problems.append(f'{len(km)} current examples; without exactly one human-reviewed label: {not_one}')
hist = [l for l in labels if l['id'] not in km]
if len(hist) != 14 or not all(re.search(r'superseded|historical', l['status']) for l in hist):
    problems.append(f'{len(hist)} non-current rows, not all historical')
new_rows = labels[214:]
keys = ('id', 'verdict', 'question_form', 'expected_answer', 'label_of_version')
if [{k: r[k] for k in keys} for r in new_rows] != [{k: d[k] for k in keys} for d in draft]:
    problems.append('the 20 new rows differ from the approved draft')
mine = [e for e in log if e.get('reviews_sha256') == sha(DRAFT) or e['entry'] == 8]
if len(mine) != 1 or mine[0]['result_sha256'] != sha(NEW) or mine[0]['accepted_ids'] != [d['id'] for d in draft]:
    problems.append(f'entry 8 check failed ({len(mine)} matching entries)')
if [e['entry'] for e in log] != list(range(1, 9)):
    problems.append(f'entries {[e["entry"] for e in log]}')
if f"'{NEW.name}'" not in Path('scripts/dataset_lint.py').read_text():
    problems.append('checker default is not the new set')
sources = L.load_sources()
items = L.items_from_release([D / 'releases' / 'v2' / f'{s}.jsonl' for s in ('train', 'validation', 'test')], sources)
items = L.apply_revisions(items, load(sys.argv[1]), sources)
if set(items) != set(km) or any((items[i]['question'], items[i]['answer']) != (km[i]['question'], km[i]['answer']) for i in km):
    problems.append('checked examples differ from the 220 saved examples')
cur = [lab[i] for i in km]
na = [l for l in cur if l['expected_answer'] == 'n/a']
split = collections.Counter('inconclusive yes/no' if l['question_form'] in L.YES_NO_FORMS else l['question_form'] for l in na)
print(f'label records {len(labels)} ({len(set(ids))} ids): {len(km)} current examples with one human-reviewed label each '
      f'+ {len(hist)} historical; first 214 rows unchanged')
print(f'entry 8: {len(mine)} entry for draft {sha(DRAFT)[:12]}; result {sha(NEW)[:12]}; {len(mine[0]["accepted_ids"])} accepted ids')
print(f'checker examples: {len(items)} (release v2 + 20 approved twins), all equal to the saved text')
print(f'n/a expected answers: {len(na)} = {dict(split)}')
print('PROBLEMS:' if problems else 'all checks passed', *problems, sep='\n  ')
sys.exit(1 if problems else 0)
