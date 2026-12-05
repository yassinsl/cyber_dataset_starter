"""Facts about the v2 training labels used in the corrected v0.2 diagnosis (Claude, 2026-12-05; human_review.jsonl entry 2).

Joins data/releases/v2/train.jsonl by exact example ID to the current reviewed labels,
data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl, and checks that every training ID matches exactly once.
Then counts sources with both secure and insecure rows, and looks for deliberately matched flawed/fixed pairs.
Reads only those two files. Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/training_label_facts.py
"""
import collections, difflib, itertools, json, re

TRAIN = 'data/releases/v2/train.jsonl'
LABELS = 'data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl'
train = [json.loads(l) for l in open(TRAIN) if l.strip()]
labels = [json.loads(l) for l in open(LABELS) if l.strip()]

count = collections.Counter(x['id'] for x in labels)
ids = [r['id'] for r in train]
assert len(ids) == len(set(ids)), 'duplicate training IDs'
bad = {i: count[i] for i in ids if count[i] != 1}
assert not bad, f'training IDs that do not match exactly once: {bad}'
lab = {x['id']: x['verdict'] for x in labels}
print(f'Join: {len(ids)} training rows, each matched exactly once in {LABELS} ({len(labels)} label rows; '
      f'{len(set(lab) - set(ids))} labels belong to rows outside train).')

v = collections.Counter(lab[i] for i in ids)
cr = [r for r in train if r['task_type'] == 'code_review']
vcr = collections.Counter(lab[r['id']] for r in cr)
print('Training verdicts:', dict(v.most_common()))
print(f"Secure: {v['secure']} of {len(ids)} training rows; {vcr['secure']} of {len(cr)} code-review rows {dict(vcr.most_common())}")
print(f"Projection: adding 20 reviewed secure twins would give {v['secure'] + 20} secure training rows.")

by_url = collections.defaultdict(list)
for r in train:
    for u in {p['url'] for p in r['provenance']}:
        by_url[u].append(r)
both = {u: rs for u, rs in by_url.items() if {'secure', 'insecure'} <= {lab[r['id']] for r in rs}}
print(f'\nSource URLs: {len(by_url)}; with both a secure and an insecure training row: {len(both)}')
for u, rs in sorted(both.items(), key=lambda x: x[0].split('/')[-1]):
    print(f"  {u.split('/')[-1]:58} secure {[r['id'] for r in rs if lab[r['id']] == 'secure']} "
          f"insecure {[r['id'] for r in rs if lab[r['id']] == 'insecure']}")

# Deliberately matched flawed/fixed pairs. Evidence that would identify one:
#  (a) an explicit field (pair_id, pair_of, twin, counterpart, variant);
#  (b) pairing words in the review notes, generation record or leakage keys;
#  (c) a shared case-key stem (e.g. case:x and case:x-fixed);
#  (d) the same question wording: same source, opposite labels, question text at least 80% similar.
fields = sorted({k for r in train for k in r if re.search('pair|twin|counterpart|variant', k)})
words = collections.Counter(w for r in train for w in ('twin', 'counterpart', 'pair_of', 'minimal pair', 'fixed version', 'vulnerable version')
                            if w in json.dumps({k: r[k] for k in ('quality', 'generation', 'leakage_keys')}).lower())
stem = lambda k: re.sub(r'[-_]?(safe|fixed|secure|vuln|flawed|insecure|v?\d+)$', '', k)
stems = collections.defaultdict(set)
for r in train:
    for k in r['leakage_keys']:
        if k.startswith('case:'):
            stems[stem(k)].add(r['id'])
shared = {k: sorted(s) for k, s in stems.items() if len(s) > 1}
q = lambda r: next(m['content'] for m in r['messages'] if m['role'] == 'user')
sims = sorted(((round(difflib.SequenceMatcher(None, q(a), q(b)).ratio(), 2), a['id'], b['id'])
               for rs in both.values() for a, b in itertools.combinations(rs, 2)
               if {lab[a['id']], lab[b['id']]} == {'secure', 'insecure'}), reverse=True)
matched = [s for s in sims if s[0] >= 0.8]
print('\nDeliberately matched flawed/fixed pairs:')
print('  (a) pairing fields:', fields or 'none')
print('  (b) pairing words in notes/generation/leakage keys:', dict(words) or 'none')
print('  (c) shared case-key stems:', shared or 'none')
print(f'  (d) same-source opposite-label row combinations: {len(sims)}; question similarity >= 0.80: {len(matched)}; '
      f'highest: {sims[:3]}')
print(f'  => deliberately matched pairs found: {len(matched) + len(shared)}')
