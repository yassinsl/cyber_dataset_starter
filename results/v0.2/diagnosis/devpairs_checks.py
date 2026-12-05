"""Mechanical checks for data/devpairs_draft_2026-12-05.jsonl (Claude, 2026-12-05). These check form, sources and
overlap only. They do not decide whether a verdict is right: that is Yassin's review.

Checks:
  1 structure   16 pairs, one flawed and one fixed half each; flawed = insecure, fixed = secure; forms and yes/no balanced
  2 wording     within a pair the text before and after the code block is identical, and the code differs in one line
  3 quotes      every evidence quote is found word for word in the local pinned copy of the pair's source document
  4 overlap     (a) case and pair keys unused anywhere else; (b) no document shared with validation, test, held-out or
                frozen benchmarks; (c) no document shared with the proposed safe twin; (d) question similarity below the
                project's near-duplicate line (word 5-gram Jaccard >= 0.5, as in scripts/validate_training_data.py)
                against train, validation, test, held-out and benchmark questions, and between pairs
  5 behaviour   the one pair that can be run here (SQL string formatting vs parameters), using sqlite3 as a stand-in
  6 dry run     the 32 model inputs in shuffled order with neutral IDs: each input holds only its question; IDs ending in
                -fixed/-flawed, expected answers, notes and sources stay on the scoring side (a separate key)
  7 revision r2 the four pairs rewritten on Yassin's request of 2026-12-05 contain what he asked for
Quotes from the 5 pages pinned on 2026-12-05 (data/raw/devpairs_refs_2026-12-05: NIST PDF, PostgreSQL and PHP HTML) are
checked in the plain-text copy of each page (text_manifest.jsonl), after checking both sha256 values; spaces and line breaks
are compared loosely there, and in the PDF a superscript loses its mark, so 2^32 is matched as 232.
Reads only named files. Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/devpairs_checks.py [DIR]
With DIR, the dry run is also written there (devpairs_dryrun_inputs.jsonl and devpairs_dryrun_key.jsonl) for inspection.
"""
import collections
import difflib
import glob
import hashlib
import json
import os
import random
import re
import sqlite3
import sys

sys.path.insert(0, 'scripts')
from preprocess import shingles, similarity  # the project's own 5-gram Jaccard

DEV = 'data/devpairs_draft_2026-12-05.jsonl'
TWIN = 'results/v0.2/diagnosis/proposed_example_nextprefix_safe_twin.json'
NEAR_Q = 0.5  # scripts/validate_training_data.py
SETS = {'train': 'data/releases/v2/train.jsonl', 'validation': 'data/releases/v2/validation.jsonl',
        'test': 'data/releases/v2/test.jsonl', 'heldout_questions': 'data/heldout_questions.jsonl',
        'heldout_paired': 'data/heldout_paired.jsonl', 'frozen_benchmarks': 'data/frozen_benchmarks.jsonl',
        'frozen_benchmarks_v2': 'data/frozen_benchmarks_v2.jsonl'}
EVAL_SETS = set(SETS) - {'train'}


def rows(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def norm(t):
    return re.sub(r'\s+', ' ', t.lower()).strip()


def question(r):
    return r.get('question') or next(m['content'] for m in reversed(r['messages']) if m['role'] == 'user')


def short(url):  # pinned OWASP/Supabase URL -> cheatsheets/... or apps/...; any other URL stays as it is
    return re.sub(r'^.*?/(cheatsheets/|apps/)', lambda m: m.group(1), url)


def docs(r):
    out = {k[len('document:'):] for k in r.get('leakage_keys', []) if k.startswith('document:')}
    out |= {short(p['url']) for p in r.get('provenance', [])}
    if r.get('source_url'):
        out.add(short(r['source_url']))
    out |= {short(e['source']) for e in r.get('evidence', []) if isinstance(e, dict) and e.get('source')}
    return out


dev = rows(DEV)
fails = []
pairs = collections.defaultdict(dict)
for r in dev:
    pairs[r['pair_id']][r['variant']] = r

print('1. Structure')
ok = len(dev) == 32 and len(pairs) == 16 and all(set(p) == {'flawed', 'fixed'} for p in pairs.values())
ok &= all(p['flawed']['expected_verdict'] == 'insecure' and p['fixed']['expected_verdict'] == 'secure' for p in pairs.values())
ok &= all(p['flawed']['question_form'] == p['fixed']['question_form'] for p in pairs.values())
forms = collections.Counter(p['flawed']['question_form'] for p in pairs.values())
answers = collections.Counter(r['expected_answer'] for r in dev)
# polarity: yes_means_safe -> flawed "no", fixed "yes"; yes_means_insecure -> flawed "yes", fixed "no"
polarity = all(r['expected_answer'] == {('yes_means_safe', 'flawed'): 'no', ('yes_means_safe', 'fixed'): 'yes',
                                        ('yes_means_insecure', 'flawed'): 'yes', ('yes_means_insecure', 'fixed'): 'no'}[(r['question_form'], r['variant'])]
               for r in dev)
print(f'   rows {len(dev)}, pairs {len(pairs)}, forms {dict(forms)}, expected answer (the conclusion; first word scored apart) {dict(answers)}')
print(f'   yes/no polarity matches form and half in all 32 rows: {polarity}')
print(f'   documents: {len({r["source_url"] for r in dev})} distinct; label_status: {dict(collections.Counter(r["label_status"] for r in dev))}')
if not ok or not polarity or forms['yes_means_safe'] != 8 or answers['yes'] != 16:
    fails.append('structure')

print('2. Stable wording within each pair')
for pid, p in sorted(pairs.items()):
    a, b = p['flawed']['question'], p['fixed']['question']
    head_a, code_a, tail_a = a.split('```', 2)[0], a.split('```')[1], a.split('```')[-1]
    head_b, code_b, tail_b = b.split('```', 2)[0], b.split('```')[1], b.split('```')[-1]
    changed = [d for d in difflib.ndiff(code_a.split('\n'), code_b.split('\n')) if d[:2] in ('- ', '+ ')]
    removed, added = sum(d[0] == '-' for d in changed), sum(d[0] == '+' for d in changed)
    same = head_a == head_b and tail_a == tail_b
    one = max(removed, added) == 1
    print(f'   {pid:34} context+question identical: {same} | code lines changed: -{removed} +{added} '
          f'| halves 5-gram sim {similarity(shingles(norm(a)), shingles(norm(b))):.2f}')
    if not (same and one):
        fails.append(f'wording {pid}')

print('3. Evidence quotes in the local pinned copies')
local = {}  # document path (cheatsheets/... or apps/...) -> local pinned copy
for f in glob.glob('data/raw/*/download_manifest.jsonl'):
    for m in rows(f):
        if 'raw.githubusercontent' in m['url']:
            local.setdefault(m['url'].split('/', 6)[-1], f.replace('download_manifest.jsonl', 'raw/') + m['sha256'])
REFS = 'data/raw/devpairs_refs_2026-12-05/'
ref_text = {}  # page URL -> plain text of the pinned copy, after both sha256 checks
for m in (rows(REFS + 'text_manifest.jsonl') if os.path.exists(REFS + 'text_manifest.jsonl') else []):
    raw, txt = open(REFS + 'raw/' + m['raw_sha256'], 'rb').read(), open(REFS + 'text/' + m['raw_sha256'] + '.txt', 'rb').read()
    if hashlib.sha256(raw).hexdigest() != m['raw_sha256'] or hashlib.sha256(txt).hexdigest() != m['text_sha256']:
        fails.append(f'pinned copy changed: {m["url"]}')
        continue
    ref_text[m['url']] = re.sub(r'\s+', ' ', txt.decode('utf-8'))
nq = 0
for pid, p in sorted(pairs.items()):
    r = p['flawed']
    for e in r['evidence']:
        want = short(e.get('source') or r['source_url'])  # the pair's document, unless the quote names another pinned one
        path = local.get(want)
        if path is not None:  # a pinned Markdown source: exact match
            n, where = open(path, encoding='utf-8').read().count(e['quote']), f'data/raw/{path.split("/")[2]}/raw/{path.split("/")[-1][:12]}…'
        elif want in ref_text:  # a page pinned on 2026-12-05: match in its text copy
            q = re.sub(r'\s+', ' ', e['quote'].replace('^', '') if want.endswith('.pdf') else e['quote'])
            n, where = ref_text[want].count(q), f'{REFS}text/ ({e.get("section", "")[:16]})'
        else:  # no pinned copy of exactly this document
            fails.append(f'no local copy {pid}: {want}')
            continue
        nq += 1
        if n < 1:
            fails.append(f'quote not found {pid}: {e["quote"][:60]}')
        print(f'   {pid:34} {e["supports"]:6} found {n}x in {where} ({want.split("/")[-1]})  "{e["quote"][:44]}…"')
    for k in ('evidence', 'scoring_note', 'changed_detail', 'ai_stated_facts', 'label_status'):
        if p['fixed'].get(k) != r.get(k):
            fails.append(f'{k} differs between halves {pid}')
print(f'   quotes checked: {nq} (of which in the pages pinned on 2026-12-05: '
      f'{sum(1 for r in dev if r["variant"] == "flawed" for e in r["evidence"] if e.get("source") in ref_text)})')

print('4. Overlap with existing data')
existing = {name: rows(path) for name, path in SETS.items()}
all_keys = collections.defaultdict(set)
doc_use = collections.defaultdict(set)
for name, rs in existing.items():
    for r in rs:
        for k in r.get('leakage_keys', []):
            all_keys[k].add(name)
        for d in docs(r):
            doc_use[d].add(name)
dev_keys = {k for r in dev for k in r['leakage_keys'] if not k.startswith('document:')}
reused = {k: sorted(all_keys[k]) for k in dev_keys if k in all_keys}
print(f'   (a) case/pair keys already used elsewhere: {reused or "none"}')
dev_docs = {d for r in dev for d in docs(r)}
eval_shared = {d: sorted(doc_use[d] & EVAL_SETS) for d in dev_docs if doc_use[d] & EVAL_SETS}
print(f'   (b) documents shared with validation/test/held-out/benchmarks: {eval_shared or "none"}')
train_count = collections.Counter(d for r in existing['train'] for d in docs(r))
new = dev_docs & set(ref_text)
print(f'       {len(dev_docs)} pinned documents ({len(new)} of them pinned on 2026-12-05); training rows citing each '
      f'(allowed; the scenario must be new):')
for d in sorted(dev_docs - new) + sorted(new):
    print(f'         {d.split("/")[-1]:58} train rows citing it: {train_count[d]}')
twin_docs = docs(json.load(open(TWIN)))
print(f'   (c) documents shared with the proposed safe twin: {sorted(dev_docs & twin_docs) or "none"}')
if reused or eval_shared or (dev_docs & twin_docs):
    fails.append('overlap keys/documents')
pool = [(name, r['id'], shingles(norm(question(r)))) for name, rs in existing.items() for r in rs]
print(f'   (d) question similarity vs {len(pool)} existing questions (near-duplicate line {NEAR_Q}):')
top = []
for r in dev:
    s = shingles(norm(r['question']))
    best = max(((similarity(s, sh), name, i) for name, i, sh in pool), key=lambda x: x[0])
    top.append((best[0], r['id'], best[1], best[2]))
    if best[0] >= NEAR_Q:
        fails.append(f'near-duplicate {r["id"]} ~ {best[2]}')
top.sort(reverse=True)
print(f'       highest: ' + '; '.join(f'{x[1]} ~ {x[3]} ({x[2]}) {x[0]:.3f}' for x in top[:3]))
print(f'       dev questions at or above {NEAR_Q}: {sum(x[0] >= NEAR_Q for x in top)} of {len(dev)}')
cross = max(similarity(shingles(norm(a['question'])), shingles(norm(b['question'])))
            for a in dev for b in dev if a['pair_id'] < b['pair_id'])
print(f'       highest similarity between different pairs: {cross:.3f}')
if cross >= NEAR_Q:
    fails.append('pairs too similar to each other')

print('5. Behaviour check that can run here (sqlite3 stands in for psycopg2, which is not installed)')
db = sqlite3.connect(':memory:')
db.execute('create table users (id integer, email text, password_hash text)')
db.executemany('insert into users values (?, ?, ?)', [(1, 'a@example.com', 'h1'), (2, 'b@example.com', 'h2')])
payload = "nobody@example.com' OR '1'='1"
flawed = db.execute("SELECT id, password_hash FROM users WHERE email = '%s'" % payload).fetchall()
fixed = db.execute('SELECT id, password_hash FROM users WHERE email = ?', (payload,)).fetchall()
print(f'   sqli-psycopg-format: string formatting returned {len(flawed)} rows for the payload; parameters returned {len(fixed)}')
if not (len(flawed) == 2 and len(fixed) == 0):
    fails.append('sqli behaviour')
print('   Not run here (tools not installed): .NET, PHP, Rails, Django REST Framework, Postgres/Supabase, Kubernetes, '
      'Python cryptography, a CDN. Those verdicts rest on the quoted sources and the listed AI-stated facts.')

print('6. Shuffled dry run of the 32 model inputs (nothing is sent to a model)')
order = dev[:]
random.Random(20261205).shuffle(order)  # fixed seed so the dry run can be repeated; a real run should draw a new order
inputs = [{'input_id': f'dev-{n:02d}', 'messages': [{'role': 'user', 'content': r['question']}]} for n, r in enumerate(order, 1)]
key = [{'input_id': i['input_id'], 'id': r['id'], 'pair_id': r['pair_id'], 'expected_verdict': r['expected_verdict'],
        'expected_answer': r['expected_answer']} for i, r in zip(inputs, order)]
leaks = []
for i, r in zip(inputs, order):
    other = pairs[r['pair_id']]['fixed' if r['variant'] == 'flawed' else 'flawed']['question']
    if set(i) != {'input_id', 'messages'} or len(i['messages']) != 1 or i['messages'][0]['role'] != 'user' \
            or i['messages'][0]['content'] != r['question']:
        leaks.append(f'{i["input_id"]}: not exactly one user message holding the question')
    text = json.dumps(i, ensure_ascii=False)
    probes = [r['id'], r['pair_id'], 'devpair', '-fixed', '-flawed', r['changed_detail'], r['source_url'], r['label_status'], r['use'],
              r.get('scoring_note'), other, *(e['quote'] for e in r['evidence']), *r['ai_stated_facts'],
              *(e['source'] for e in r['evidence'] if e.get('source'))]
    hit = [p[:40] for p in probes if p and p in text]
    hit += [w for w in re.findall(r'\b(?:flawed|fixed|expected|insecure)\b', text, flags=re.I)]
    if hit:
        leaks.append(f'{i["input_id"]} ({r["id"]}): {hit}')
adjacent = sum(1 for a, b in zip(order, order[1:]) if a['pair_id'] == b['pair_id'])
print(f'   inputs {len(inputs)}; keys in every input: {sorted({k for i in inputs for k in i})}; one user message each, '
      f'equal to its question: {all(i["messages"][0]["content"] == r["question"] for i, r in zip(inputs, order))}')
print(f'   each question used exactly once: {sorted(i["messages"][0]["content"] for i in inputs) == sorted(r["question"] for r in dev)}; '
      f'halves of one pair next to each other: {adjacent}')
print(f'   scoring-side text found in an input (IDs, -fixed/-flawed, expected answers, details, notes, sources, quotes, '
      f'the other half): {leaks or "none"}')
for i, r in list(zip(inputs, order))[:3]:
    print(f'   e.g. {i["input_id"]}: "{i["messages"][0]["content"][:70]}…" -> key: {r["id"]}')
if leaks or len(inputs) != 32:
    fails.append('dry run')
if len(sys.argv) > 1:
    for name, data in (('devpairs_dryrun_inputs.jsonl', inputs), ('devpairs_dryrun_key.jsonl', key)):
        with open(os.path.join(sys.argv[1], name), 'w') as f:
            f.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in data)
    print(f'   wrote devpairs_dryrun_inputs.jsonl and devpairs_dryrun_key.jsonl to {sys.argv[1]}')

print('7. Revision r2 (the four pairs rewritten on Yassin\'s request of 2026-12-05)')


def changed_line(p):  # the code line of the fixed half that differs from the flawed half
    a, b = p['flawed']['question'].split('```')[1], p['fixed']['question'].split('```')[1]
    return [d[2:].strip() for d in difflib.ndiff(a.split('\n'), b.split('\n')) if d[:2] == '+ ']


REV = {
    'devpair-aesgcm-nonce': dict(both=['Across all workers, this key is used for at most 50,000 encryptions over its lifetime.'],
                                 neither=['50,000 customers'], line='nonce = '),
    'devpair-rls-update-withcheck': dict(both=['has the `update` privilege on `notes`, including the `user_id` column',
                                               'A separate select policy', 'a note as it is now and the same note after its `user_id` changes',
                                               'the ID of another existing user', 'using ( (select auth.uid()) = user_id )'],
                                         neither=[], line='with check'),
    'devpair-column-select-grant': dict(both=['exposed through the Data API', 'Signed-out requests use the `anon` role',
                                              'No additional grant through `PUBLIC` or an inherited role gives `anon` access to `phone`'],
                                        neither=['anonymous visitors'], line='grant select'),
    'devpair-xxe-php-noent': dict(both=['PHP 8.2', 'libxml2 2.10'], neither=[], line='$feed = simplexml_load_string',
                                  detail=['disabled by default', 'that flag alone does not prevent local-file access'],
                                  note=['LIBXML_NONET only disables network access', 'local-file']),
}
for pid, req in REV.items():
    p = pairs[pid]
    probs = [s[:30] for s in req['both'] if not all(s in p[v]['question'] for v in ('flawed', 'fixed'))]
    probs += [f'still has "{s}"' for s in req['neither'] if any(s in p[v]['question'] for v in ('flawed', 'fixed'))]
    line = changed_line(p)
    probs += [] if len(line) == 1 and line[0].startswith(req['line']) else [f'changed line {line}']
    probs += [f'detail lacks "{s}"' for s in req.get('detail', []) if s not in p['fixed']['changed_detail']]
    probs += [f'scoring note lacks "{s}"' for s in req.get('note', []) if s not in p['fixed'].get('scoring_note', '')]
    probs += [] if p['fixed']['label_status'].startswith('draft r2') and 'pending Yassin' in p['fixed']['label_status'] else ['status']
    print(f'   {pid:34} changed line: {line[0][:46] if line else "-":46} | quotes from the new pages: {sum(1 for e in p["fixed"]["evidence"] if e.get("source") in ref_text)} '
          f'| {"ok" if not probs else probs}')
    if probs:
        fails.append(f'revision {pid}')
print(f'   pairs still at the first draft: {sum(1 for p in pairs.values() if not p["fixed"]["label_status"].startswith("draft r2"))}; '
      f'rows marked approved inside the data file: {sum(1 for r in dev if "pending" not in r["label_status"])}')
# Yassin's approval of 2026-12-05 is recorded outside the data file (data/devpairs_approval_2026-12-05.md) and applies
# only to these exact bytes. A later edit does not fail the checks; it means the approval no longer applies.
APPROVED_SHA = '3d101e4b31a4457738c69871055d7f17d5fc6fc9cddcd1893cd59e987dd92a19'
same = hashlib.sha256(open(DEV, 'rb').read()).hexdigest() == APPROVED_SHA
print(f'   approval record (Yassin, 2026-12-05): {"applies: data file is byte-identical to the approved revision" if same else "does NOT apply: data file differs from the approved revision"}')

print()
print('RESULT:', 'all checks passed' if not fails else f'{len(fails)} problem(s): {fails}')
sys.exit(1 if fails else 0)
