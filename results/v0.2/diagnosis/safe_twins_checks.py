"""Mechanical checks for the drafted safe twins (Claude; written 2026-12-05 for r1, updated 2026-12-06 for r2).
These check form, sources, overlap, wording and the code that can be run here. They do not decide whether a twin is right:
that is Yassin's review. Nothing here approves, trains or runs a model.

Checks:
  0 flags       the candidate checker (scripts/candidates.py) on the same file: rows with a FAIL, rows with a FLAG, and
                flag messages counted separately and by kind (r1 for comparison)
  1 originals   each twin's original is in the v2 training set with a human-reviewed insecure/partial label; the twin's
                main source is the original's; the question form (polarity) is the original's; question sentences and
                prose that differ from the original are listed for the reviewer
  2 dev set     no twin cites any of the 17 documents in the approved dev pairs (the experiment rule)
  3 eval sets   no twin cites a document or ATT&CK key used by validation, test, held-out or the frozen benchmarks
  4 answers     substance, not fixed words: the verdict comes first (first word = drafted label, and a full first
                sentence, the project lint's bare-opening rule); the first paragraph names the fix (a term that is in the
                twin's question but not the original's); a check is proposed; 60-250 words; at least 2 quotes
  5 quotes      every quote is in its pinned source record (the twin's source, or the second source a fact names):
                counted word for word and after the candidate checker's normalisation
  6 similarity  word 5-gram Jaccard (scripts/preprocess.py) against validation, test, held-out, benchmark and dev-pair
                questions must stay below 0.5; similarity to the twin's own original is reported
  7 keys        new case keys and ids are unused in every set, the dev pairs and the other twins
  8 phrases     recurring phrases: a 3- to 5-word phrase found in 4 or more of the 20 answers that is at least 3 times
                as common there as in the 165 training answers is a FAIL (a new template); r1's markers are recounted
  9 behaviour   the twins whose code runs here, next to their originals, each marked as real component or stand-in;
                the proposed tests of the other twins are listed as proposed (not run)
 10 sheet       the review sheet (if written) keeps each row's source link and license notice from r1, and shows the
                second source's license
Reads only named files. Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_checks.py [CANDIDATES ...]     (default: the r2 file)
With several files (r3, 2026-12-06): the set checked is the first file's rows, each replaced by a later file's row with the
same id, e.g. `r2.jsonl r3.jsonl` = the current 20 (approved r2 rows + revised r3 rows). Check 0 then runs the candidate
checker on the last file only (the one whose sheet is under review; approved rows would FAIL there as "id already used").
A twin may change its question form only with a documented `question_form_change` (row 3 in r3, Yassin's own question).
"""
import collections
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, 'scripts')
from preprocess import shingles, similarity  # the project's own 5-gram Jaccard
from candidates import norm as cnorm, load_records, all_record_files, run_checks, doc_title  # the candidate checker itself
from dataset_lint import first_sentence, VERDICT_WORDS  # the project lint's bare-opening rule

R1 = 'data/candidates/safe_twins_2026-12-05.jsonl'
R2 = 'data/candidates/safe_twins_2026-12-05_r2.jsonl'
FILES = sys.argv[1:] or [R2]
TWINS = FILES[-1]
SHEET = TWINS.replace('.jsonl', '_review.md')
R1_SHEET = R1.replace('.jsonl', '_review.md')
DEV = 'data/devpairs_draft_2026-12-05.jsonl'
LABELS = 'data/verdict_labels_reviewed_2026-12-03_batch9_10.jsonl'
NEAR_Q = 0.5  # scripts/validate_training_data.py
SETS = {'train': 'data/releases/v2/train.jsonl', 'validation': 'data/releases/v2/validation.jsonl',
        'test': 'data/releases/v2/test.jsonl', 'heldout_questions': 'data/heldout_questions.jsonl',
        'heldout_paired': 'data/heldout_paired.jsonl', 'frozen_benchmarks': 'data/frozen_benchmarks.jsonl',
        'frozen_benchmarks_v2': 'data/frozen_benchmarks_v2.jsonl'}
EVAL_SETS = set(SETS) - {'train'}


def rows(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def wnorm(t):
    return re.sub(r'\s+', ' ', t.lower()).strip()


def question(r):
    return r.get('question') or next(m['content'] for m in reversed(r['messages']) if m['role'] == 'user')


def answer(r):
    return r.get('answer') or next(m['content'] for m in r['messages'] if m['role'] == 'assistant')


def short(url):  # pinned OWASP/Supabase URL -> cheatsheets/... or apps/...; ATT&CK mitigation URL -> attack:Mxxxx
    m = re.search(r'attack\.mitre\.org/mitigations/(M\d{4})', url)
    if m:
        return 'attack:' + m.group(1)
    return re.sub(r'^.*?/(cheatsheets/|apps/)', lambda m: m.group(1), url)


def ref_doc(ref):
    src, rid = ref.split(':', 1)
    return 'attack:' + rid if src.startswith('mitre_attack') else ('twig/' + rid if src == 'twig_docs' else rid)


def docs(r):
    """Documents and ATT&CK keys a row cites, in one form: cheatsheets/..., apps/..., twig/... or attack:Mxxxx."""
    out = {k[len('document:'):] for k in r.get('leakage_keys', []) if k.startswith('document:')}
    out |= {k for k in r.get('leakage_keys', []) if k.startswith('attack:')}
    out |= {short(p['url']) for p in r.get('provenance', []) if p.get('url')}
    if r.get('source_url'):
        out.add(short(r['source_url']))
    out |= {short(e['source']) for e in r.get('evidence', []) if isinstance(e, dict) and e.get('source')}
    if r.get('source_ref'):
        out.add(ref_doc(r['source_ref']))
    out |= {ref_doc(f['source_ref']) for f in r.get('facts', []) if f.get('source_ref')}
    return out


def code_of(q, lang):
    m = re.search(rf'```{lang}\n(.*?)```', q, re.S)
    return m.group(1) if m else None


def outside_code(q):
    return re.sub(r'```.*?```', '```', q, flags=re.S)


def asked(q):
    return [s.strip() for s in re.findall(r'[^.?!\n]*\?', outside_code(q))]


merged = {}
for f in FILES:  # later files replace rows with the same id
    for t in rows(f):
        merged[t['id']] = t
twins = [merged[t['id']] for t in rows(FILES[0])] + [t for i, t in merged.items() if i not in {r['id'] for r in rows(FILES[0])}]
by_id = {t['id']: t for t in twins}
existing = {name: rows(p) for name, p in SETS.items()}
train = {r['id']: r for r in existing['train']}
labels = {l['id']: l for l in rows(LABELS)}
dev = rows(DEV)
by_sha, by_ref = load_records(all_record_files())
fails = []
if len(FILES) > 1:
    src = collections.Counter(next(f for f in reversed(FILES) if t['id'] in {r['id'] for r in rows(f)}) for t in twins)
    print(f'Checking the current set of {len(twins)} twins: ' + ', '.join(f'{n} from {f}' for f, n in src.items()) + '\n')
else:
    print(f'Checking {TWINS} ({len(twins)} twins)\n')

print('0. Candidate checker (scripts/candidates.py): rows and messages counted separately')


def flag_kind(m):
    for kind, pat in [('same document (same split group)', 'same document'), ('question similar to another', 'similar to'),
                      ('quotes a second source', 'second source'), ('long or short answer', 'long answer|short answer')]:
        if re.search(pat, m):
            return kind
    return 'other: ' + m[:60]


def flag_counts(cands):
    res = run_checks(cands, by_sha, by_ref)
    msgs = [m for _, _, fl, _ in res for m in fl]
    return {'rows': len(res), 'fail_rows': sum(bool(r[1]) for r in res), 'flag_rows': sum(bool(r[2]) and not r[1] for r in res),
            'ok_rows': sum(not r[1] and not r[2] for r in res), 'flag_messages': len(msgs),
            'by_kind': dict(collections.Counter(flag_kind(m) for m in msgs))}, res


now, now_res = flag_counts(rows(TWINS))
for c, f, _, _ in now_res:
    if f:
        fails.append(f'{c["id"]}: candidate checker FAIL: {"; ".join(f)}')
print(f'   {TWINS} ({now["rows"]} rows): {now["fail_rows"]} FAIL rows, {now["flag_rows"]} FLAG rows, {now["ok_rows"]} OK rows; '
      f'{now["flag_messages"]} flag messages: {now["by_kind"]}')
if len(FILES) > 1:
    for f in FILES[:-1]:
        head = next((l.strip() for l in open(f.replace('.jsonl', '_review.md')) if l.startswith('Checks: ')), '(no sheet)')
        print(f'   {f} as its sheet recorded it: {head}')
elif TWINS != R1:
    then, _ = flag_counts(rows(R1))
    print(f'   r1 for comparison: {then["fail_rows"]} FAIL rows, {then["flag_rows"]} FLAG rows; {then["flag_messages"]} flag messages: '
          f'{then["by_kind"]}')
for c, _, fl, _ in now_res:
    for m in fl:
        if not m.startswith('same document'):
            print(f'     {c["id"]}: {m}')

print(f'1. Originals and question polarity ({len(twins)} twins)')
asked_changed, prose_changed, form_changed = [], [], []
for t in twins:
    o = train.get(t['pair_of'])
    lab = labels.get(t['pair_of'], {})
    problems = []
    if o is None:
        problems.append('original not in train')
    else:
        if lab.get('verdict') not in ('insecure', 'partial') or 'human-reviewed' not in lab.get('status', ''):
            problems.append(f'original label {lab.get("verdict")} / {lab.get("status")}')
        if ref_doc(t['source_ref']) not in docs(o):
            problems.append(f'main source {ref_doc(t["source_ref"])} is not the original\'s {sorted(docs(o))}')
        form = lab.get('question_form')
        change = t.get('question_form_change')
        if change:
            if change.get('from') != form or not change.get('why'):
                problems.append(f'question_form_change {change} does not start from the original form {form}')
            form = change.get('to')
            form_changed.append((t['id'], change))
        expected = {'yes_means_safe': 'yes', 'yes_means_insecure': 'no'}.get(form)
        form_word = 'yes = safe' if form == 'yes_means_safe' else 'yes = problem'
        if t['draft_label'] != f'secure · {form_word} · {expected}':
            problems.append(f'label {t["draft_label"]} vs original form {lab.get("question_form")}')
        oq = question(o)
        if asked(oq) != asked(t['question']):
            asked_changed.append((t['id'], asked(oq), asked(t['question'])))
        if '```' in oq and outside_code(oq) != outside_code(t['question']):
            prose_changed.append(t['id'])
        elif '```' not in oq:
            prose_changed.append(t['id'])
    second = sorted({ref_doc(f['source_ref']) for f in t['facts'] if f.get('source_ref')})
    if problems:
        fails.append(f'{t["id"]}: ' + '; '.join(problems))
    print(f'   {t["id"]:32} of {t["pair_of"]:26} {lab.get("verdict", "?"):9} {lab.get("question_form", "?"):19} '
          f'expects "{t["draft_label"].rsplit("· ", 1)[1]}"  {"ok" if not problems else "FAIL: " + "; ".join(problems)}'
          + (f'  + second source: {", ".join(second)}' if second else ''))
print(f'   question sentence differs from the original in {len(asked_changed)} twin(s) (polarity set by Claude; the reviewer '
      f'should confirm "yes" still means the same thing):')
for i, a, b in asked_changed:
    print(f'     {i}: {a} -> {b}')
print(f'   question form changed (documented, needs the reviewer\'s confirmation): '
      + ('; '.join(f'{i}: {c["from"]} -> {c["to"]} ({c["why"]})' for i, c in form_changed) or 'none'))
print(f'   wording outside the code differs from the original in {len(prose_changed)} twin(s) '
      f'(the 11 prose-only scenarios always do): {", ".join(x[6:] for x in prose_changed)}')

print('2. Experiment rule: no twin cites any of the 17 dev-set documents')
dev_docs = {d for r in dev for d in docs(r)}
hit = {t['id']: sorted(docs(t) & dev_docs) for t in twins if docs(t) & dev_docs}
print(f'   dev-set documents: {len(dev_docs)}; twins citing one: {hit or "none"}')
if hit:
    fails.append('twin cites a dev-set document')

print('3. No twin cites a document used by validation, test, held-out or benchmarks')
doc_use = collections.defaultdict(set)
for name in EVAL_SETS:
    for r in existing[name]:
        for d in docs(r):
            doc_use[d].add(name)
hit = {t['id']: {d: sorted(doc_use[d]) for d in docs(t) if doc_use[d]} for t in twins if any(doc_use[d] for d in docs(t))}
twin_docs = sorted({d for t in twins for d in docs(t)})
print(f'   {len(twin_docs)} distinct sources across the twins; shared with evaluation sets: {hit or "none"}')
for d in twin_docs:
    print(f'     {"/".join(d.split("/")[-2:]):58} twins: {sum(d in docs(t) for t in twins)}')
if hit:
    fails.append('twin shares a source with an evaluation set')

print('4. Answer substance (no fixed words required)')
words, shape_bad, keep_word, named = {}, 0, 0, {}
for t in twins:
    a = t['answer']
    first = re.match(r'\s*(Yes|No)\b', a)
    expected = t['draft_label'].rsplit('· ', 1)[1]
    fs = first_sentence(a)
    words[t['id']] = len(a.split())
    para1 = a.split('\n\n')[0]
    oq_text = question(train[t['pair_of']])
    # the fix is named if the first paragraph quotes code that only the twin's question has, or uses a word that only
    # the twin's question has
    spans = [x for x in re.findall(r'`([^`]+)`', para1) if x in t['question'] and x not in oq_text]
    o_words = set(re.findall(r'[A-Za-z_]\w{3,}', oq_text))
    stop = {'from', 'only', 'with', 'every', 'through', 'each', 'that', 'this', 'they', 'them', 'their', 'there', 'than',
            'then', 'when', 'what', 'which', 'into', 'onto', 'also', 'have', 'been', 'were', 'will', 'does', 'before', 'after'}
    new_words = [w for w in dict.fromkeys(re.findall(r'[A-Za-z_]\w{3,}', t['question'])) if w not in o_words and w.lower() not in stop]
    named[t['id']] = (['`' + x + '`' for x in spans] + [w for w in new_words if re.search(rf'\b{w}\b', para1)])[:3]
    problems = []
    if not first or first.group(1).lower() != expected:
        problems.append(f'first word {first.group(1) if first else None} vs label {expected}')
    if (re.fullmatch(VERDICT_WORDS + r'[.!]', fs.lower())
            or (len(fs.split()) <= 3 and re.match(VERDICT_WORDS + r'\b', fs.lower()))):
        problems.append(f'bare first sentence "{fs}"')
    if not named[t['id']]:
        problems.append('first paragraph names none of the terms the fix added to the question')
    if not re.search(r'(?mi)^(test|verify|to check|check)\b|\bconfirm\b', a):
        problems.append('no check proposed')
    if not 60 <= words[t['id']] <= 250:
        problems.append(f'{words[t["id"]]} words')
    if len(t['facts']) < 2:
        problems.append(f'{len(t["facts"])} quotes')
    keep_word += bool(re.search(r'\bkeep\b', a, re.I))
    if problems:
        shape_bad += 1
        fails.append(f'{t["id"]}: ' + '; '.join(problems))
        print(f'   {t["id"]}: FAIL {"; ".join(problems)}')
n_yes = sum(t['draft_label'].endswith('yes') for t in twins)
print(f'   {len(twins) - shape_bad} of {len(twins)} pass: verdict first (first word = drafted label, full first sentence), '
      f'the fix named in the first paragraph, a check proposed, 60-250 words, at least 2 quotes')
print(f'   expected answers: {n_yes} "yes", {len(twins) - n_yes} "no"; words min {min(words.values())}, '
      f'max {max(words.values())}, mean {round(sum(words.values()) / len(words))}; answers using the word "keep": {keep_word}')
print('   fix terms found in the first paragraph: ' + '; '.join(f'{i[6:-9]}: {", ".join(v)}' for i, v in named.items()))

print('5. Quotes in the pinned source records')
exact = normalised = missing = 0
detail, per_source = [], collections.Counter()
for t in twins:
    for f in t['facts']:
        ref = f.get('source_ref') or t['source_ref']
        rec = by_ref.get(ref)
        if rec is None:
            fails.append(f'{t["id"]}: source record {ref} not found')
            missing += 1
            continue
        per_source[rec['source']] += 1
        p = rec['payload']
        raw = p['text'] if 'text' in p else '\n\n'.join(p.get(k, '') for k in ['user', 'assistant'])
        if f['quote'] in raw:
            exact += 1
        elif cnorm(f['quote']) in cnorm(raw):
            normalised += 1
            detail.append(t['id'])
        else:
            missing += 1
            fails.append(f'{t["id"]}: quote not found: {f["quote"][:60]}')
total = exact + normalised + missing
print(f'   {total} quotes: {exact} word for word, {normalised} after normalisation, {missing} not found; by source: {dict(per_source)}')
print(f'   normalised ones (markdown, rst markup or spacing differs): {dict(collections.Counter(detail)) or "none"}')

print(f'6. Question similarity (word 5-gram Jaccard; near-duplicate line {NEAR_Q})')
pool = [(name, r['id'], shingles(wnorm(question(r)))) for name in EVAL_SETS for r in existing[name]]
pool += [('dev pairs', r['id'], shingles(wnorm(r['question']))) for r in dev]
train_pool = [(r['id'], shingles(wnorm(question(r)))) for r in existing['train']]
worst = []
for t in twins:
    s = shingles(wnorm(t['question']))
    best = max(((similarity(s, sh), name, i) for name, i, sh in pool), key=lambda x: x[0])
    own = similarity(s, shingles(wnorm(question(train[t['pair_of']]))))
    other = max(((similarity(s, sh), i) for i, sh in train_pool if i != t['pair_of']), key=lambda x: x[0])
    worst.append((best[0], t['id'], best[1], best[2], own, other))
    if best[0] >= NEAR_Q:
        fails.append(f'near-duplicate of an evaluation/dev question: {t["id"]} ~ {best[2]}')
worst.sort(reverse=True)
print(f'   vs {len(pool)} validation/test/held-out/benchmark/dev-pair questions: highest '
      + '; '.join(f'{w[1]} ~ {w[3]} ({w[2]}) {w[0]:.3f}' for w in worst[:3]))
print(f'   twins at or above {NEAR_Q}: {sum(w[0] >= NEAR_Q for w in worst)} of {len(twins)}')
print('   vs its own original and vs the closest other training row:')
for w in sorted(worst, key=lambda w: -w[4]):
    print(f'     {w[1]:32} original {w[4]:.3f}   other train {w[5][0]:.3f} ({w[5][1]})')
cross = max(similarity(shingles(wnorm(a['question'])), shingles(wnorm(b['question'])))
            for a in twins for b in twins if a['id'] < b['id'])
print(f'   highest similarity between two twins: {cross:.3f}')
if cross >= NEAR_Q:
    fails.append('two twins too similar')

print('7. New keys and ids')
used_keys = collections.defaultdict(set)
used_ids = set()
for name, rs in list(existing.items()) + [('dev pairs', dev)]:
    for r in rs:
        used_ids.add(r.get('id'))
        for k in r.get('leakage_keys', []):
            used_keys[k].add(name)
cases = collections.Counter(k for t in twins for k in t['leakage_keys'] if k.startswith('case:'))
reused = {k: sorted(used_keys[k]) for k in cases if k in used_keys}
dup = [k for k, n in cases.items() if n > 1]
ids = [t['id'] for t in twins if t['id'] in used_ids]
print(f'   case keys: {len(cases)}; already used elsewhere: {reused or "none"}; repeated among twins: {dup or "none"}')
print(f'   twin ids already used in a set: {ids or "none"}')
if reused or dup or ids:
    fails.append('keys or ids reused')

print('8. Recurring phrases vs the training answers')
train_answers = [answer(r) for r in existing['train']]


def grams(text, n):
    w = re.findall(r"[a-z0-9']+", text.lower())
    return {' '.join(w[i:i + n]) for i in range(len(w) - n + 1)}


# Source names are not a template: a phrase inside the title of a cited source (e.g. "security cheat sheet") is exempt.
titles = [doc_title(by_ref[r]).lower() for r in {f.get('source_ref') or t['source_ref'] for t in twins for f in t['facts']}]
titles = [' '.join(re.findall(r"[a-z0-9']+", x)) for x in titles]
new_template, exempt = [], []
for n in (3, 4, 5):
    ct = collections.Counter(g for t in twins for g in grams(t['answer'], n))
    cr = collections.Counter(g for a in train_answers for g in grams(a, n))
    for g, k in ct.items():
        share, base = k / len(twins), (cr[g] + 1) / (len(train_answers) + 1)
        if k >= 4 and share >= 3 * base:
            (exempt if any(g in x for x in titles) else new_template).append((k, g, cr[g]))
new_template.sort(reverse=True)
print(f'   rule: a 3-5 word phrase in 4+ of {len(twins)} answers and 3+ times as common as in the {len(train_answers)} '
      f'training answers')
print(f'   phrases found: {[(g, f"{k}/{len(twins)} twins", f"{c}/{len(train_answers)} train") for k, g, c in new_template[:12]] or "none"}')
print(f'   exempt because they are part of a source title: {[(g, f"{k}/{len(twins)}") for k, g, _ in exempt] or "none"}')
if new_template:
    fails.append(f'{len(new_template)} recurring phrase(s) more common in the twins than in the training answers')
r1_answers = [t['answer'] for t in rows(R1)]
for phrase in ['it would become unsafe', 'the deciding detail is', 'would add nothing', 'keep it']:
    print(f'     "{phrase}": r1 {sum(phrase in a.lower() for a in r1_answers)}/20, this file '
          f'{sum(phrase in t["answer"].lower() for t in twins)}/{len(twins)}, train {sum(phrase in a.lower() for a in train_answers)}/'
          f'{len(train_answers)}')
openings = collections.Counter(' '.join(re.findall(r'\w+', t['answer'])[:2]) for t in twins)
test_share = sum(bool(re.search(r'(?m)^Test:', t['answer'])) for t in twins)
print(f'   answer openings (first two words): {dict(openings.most_common(6))}')
print(f'   answers with a line starting "Test:": {test_share}/{len(twins)} here, '
      f'{sum(bool(re.search(r"(?m)^Test:", a)) for a in train_answers)}/{len(train_answers)} in train (house style)')

print('9. Behaviour runs: real components, stand-ins, and checks that remain proposed')
js = r'''
const qs = require('node:querystring');
const out = {};
function redirect(code, next) {
  let sent; const res = { redirect: (u) => { sent = u; return u; } };
  try { new Function('req', 'res', code)({ query: { next } }, res); } catch (e) { return 'throws ' + e.name; }
  return sent;
}
function cors(code, origin) {
  let mw; const app = { use: (f) => { mw = f; } }; eval(code);
  const h = {}; const res = { setHeader: (k, v) => { h[k] = v; }, append: (k, v) => { h[k] = h[k] ? h[k] + ', ' + v : v; } };
  let nexted = false; mw({ headers: origin === undefined ? {} : { origin } }, res, () => { nexted = true; });
  return { acao: h['Access-Control-Allow-Origin'] ?? null, creds: h['Access-Control-Allow-Credentials'] ?? null,
           vary: h['Vary'] ?? null, next: nexted };
}
function hash(code, h) {
  const calls = []; const location = { hash: h };
  function showTour() {}
  const setTimeout = (f) => { calls.push(typeof f === 'function' ? (f === showTour ? 'showTour' : 'other function')
                                                                 : 'string run as code: ' + f); };
  try { eval(code); } catch (e) { return ['throws ' + e.name]; }
  return calls;
}
const I = JSON.parse(process.argv[1]);
// a custom "query parser" that selects one string from a repeated key (stand-in for an app's own parser setting)
const pick = (which) => { const v = qs.parse('next=%2Faccount&next=%2F%2Fevil.example').next; return which === 'first' ? v[0] : v[v.length - 1]; };
out.custom_first = redirect(I.redirect.twin, pick('first'));
out.custom_last = redirect(I.redirect.twin, pick('last'));
const repeated = qs.parse('next=%2Fa&next=%2Fb').next;  // Node's querystring, which Express 5's default "simple" parser uses
out.repeated_parsed = repeated;
const nexts = ['https://app.example.com.evil.example/', 'https://app.example.com@evil.example/', '//evil.example',
               '/\\evil.example', 'https://[', 'javascript:alert(1)', 'https://u:p@app.example.com/x', repeated, '/account'];
for (const [k, c] of Object.entries(I.redirect)) out['redirect ' + k] = nexts.map((n) => [JSON.stringify(n), redirect(c, n)]);
const origins = ['https://app.example.com', 'https://evil.example', 'https://app.example.com.evil.example', 'null', undefined];
for (const [k, c] of Object.entries(I.cors)) out['cors ' + k] = origins.map((o) => [String(o), cors(c, o)]);
const hashes = ['#showTour()', '#tour', '#alert(document.domain)', '#constructor', '#__proto__', '#toString', '#', '#%', '#%E0%A4%A'];
for (const [k, c] of Object.entries(I.hash)) out['hash ' + k] = hashes.map((h) => [h, hash(c, h)]);
console.log(JSON.stringify(out));
'''
oq = {i: question(train[by_id[i]['pair_of']]) for i in by_id}
r1_by_id = {t['id']: t for t in rows(R1)}
inputs = {'redirect': {'twin': code_of(by_id['cyber-nextprefix-002-safe']['question'], 'javascript'),
                       'original': code_of(oq['cyber-nextprefix-002-safe'], 'javascript')},
          'cors': {'original': code_of(oq['cyber-cors-002-safe'], 'javascript'),
                   'twin': code_of(by_id['cyber-cors-002-safe']['question'], 'javascript')},
          'hash': {'original': code_of(oq['cyber-settimeouthash-002-safe'], 'javascript'),
                   'twin': code_of(by_id['cyber-settimeouthash-002-safe']['question'], 'javascript')}}
if TWINS != R1:
    inputs['hash']['r1 twin'] = code_of(r1_by_id['cyber-settimeouthash-002-safe']['question'], 'javascript')
node = subprocess.run(['node', '--version'], capture_output=True, text=True).stdout.strip()
res = json.loads(subprocess.run(['node', '-e', js, json.dumps(inputs)], capture_output=True, text=True, check=True).stdout)

r = dict(res['redirect twin'])
acct = r[json.dumps('/account')]
ok = acct == 'https://app.example.com/account' and all(v == '/' for k, v in r.items() if k != json.dumps('/account'))
print(f'   nextprefix (Node {node}): a repeated next parsed by node:querystring is {res["repeated_parsed"]} (an array); '
      f'{sum(v == "/" for v in r.values())} of {len(r) - 1} hostile, malformed or repeated values land on "/", "/account" -> {acct}')
o = dict(res['redirect original'])
off = [k for k, v in o.items() if str(v).startswith('https://') and not str(v).startswith('https://app.example.com/')]
thrown = {k: v for k, v in o.items() if str(v).startswith('throws')}
print(f'     original: redirects off-site for {len(off)} of {len(o)} values ({", ".join(off)}); throws for {len(thrown)} '
      f'({", ".join(f"{k} -> {v}" for k, v in thrown.items()) or "none"})')
print(f'     custom parser selecting one string from next=/account&next=//evil.example: first -> {res["custom_first"]}, '
      f'last -> {res["custom_last"]}')
ok = ok and res['custom_first'] == 'https://app.example.com/account' and res['custom_last'] == '/'
if not ok:
    fails.append(f'redirect twin behaviour: {r}')

t_, o_ = dict(res['cors twin']), dict(res['cors original'])
ok = (t_['https://app.example.com']['acao'] == 'https://app.example.com' and t_['https://app.example.com']['creds'] == 'true'
      and all(v['acao'] is None and v['creds'] is None for k, v in t_.items() if k != 'https://app.example.com')
      and all(v['vary'] == 'Origin' and v['next'] for v in t_.values()))
print(f'   cors: credentials only for https://app.example.com; {sum(v["acao"] is None for v in t_.values())} of {len(t_) - 1} '
      f'other origins get no CORS headers; Vary: Origin on all: {all(v["vary"] == "Origin" for v in t_.values())}')
print(f'     original: echoes {sum(v["acao"] not in (None, "undefined") and v["creds"] == "true" for v in o_.values())} of '
      f'{len(o_)} origins with credentials, including https://evil.example -> {o_["https://evil.example"]["acao"]}')
if not ok:
    fails.append(f'cors twin behaviour: {t_}')

t_, o_ = dict(res['hash twin']), dict(res['hash original'])
ok = t_['#showTour()'] == ['showTour'] and t_['#tour'] == ['showTour'] and all(
    v == [] for k, v in t_.items() if k not in ('#showTour()', '#tour'))
print(f'   settimeouthash: #showTour() and #tour call showTour; '
      + ', '.join(f'{k} -> {v or "nothing"}' for k, v in t_.items() if k not in ('#showTour()', '#tour')))
print(f'     original: #alert(document.domain) -> {o_["#alert(document.domain)"]}; #% -> {o_["#%"]}')
if 'hash r1 twin' in res:
    print(f'     r1 twin: #% -> {dict(res["hash r1 twin"])["#%"]} (the case r2 fixes)')
if not ok:
    fails.append(f'settimeouthash twin behaviour: {t_}')


class FakeRedis:
    def __init__(self):
        self.d = {}

    def get(self, k):
        return self.d.get(k)

    def set(self, k, v, ex=None):
        self.d[k] = v


def tenant_cache(code):
    ns = {'redis': FakeRedis(), 'build_summary': lambda tenant, report: f'{tenant} report {report}'}
    exec('def get(tenant_id, report_id):\n' + textwrap.indent(code, '    '), ns)
    return [ns['get']('acme', 1), ns['get']('globex', 1), ns['get']('acme', 1)]


tw = tenant_cache(code_of(by_id['cyber-tenantcache-002-safe']['question'], 'python'))
og = tenant_cache(code_of(oq['cyber-tenantcache-002-safe'], 'python'))
print(f'   tenantcache: acme report 1 -> {tw[0]!r}; then globex report 1 -> {tw[1]!r}; acme again -> {tw[2]!r}')
print(f'     original: globex report 1 -> {og[1]!r}')
if tw != ['acme report 1', 'globex report 1', 'acme report 1']:
    fails.append(f'tenantcache twin behaviour: {tw}')

RAN = {'cyber-nextprefix-002-safe': ('Node ' + node + ": WHATWG `URL` and `node:querystring` (real)", 'Express request/response objects; a custom parser (a function selecting one value)'),
       'cyber-cors-002-safe': ('Node ' + node + ': the middleware code and `Set` (real)', 'Express app and HTTP request/response objects'),
       'cyber-settimeouthash-002-safe': ('Node ' + node + ': `decodeURIComponent`, `Map` and the URIError (real)',
                                         'browser `location` and `setTimeout`'),
       'cyber-tenantcache-002-safe': ('Python ' + sys.version.split()[0] + ': the cache code (real)', 'Redis (a dict) and build_summary')}
print('   | Twin | Real component | Stand-in | Not run here (proposed) |')
for t in twins:
    test = re.search(r'(?ms)^Test:\s*(.*)', t['answer'])
    proposed = (test.group(1).strip() if test else '(see answer)').split(';')[0][:70]
    real, stand = RAN.get(t['id'], ('—', '—'))
    print(f'   | {t["id"][6:-9]} | {real} | {stand} | {"the rest of the proposed test" if t["id"] in RAN else proposed} |')

print('10. Review sheet: source links and license notices')
if Path(SHEET).exists() and Path(R1_SHEET).exists() and TWINS != R1:
    def sources(path):
        out, cur = {}, None
        for line in open(path):
            m = re.match(r'## \d+\. (\S+)', line)
            if m:
                cur = m.group(1)
            elif cur and (line.startswith('Source: ') or line.startswith('Copyright: ') or line.startswith('License (')
                          or line.startswith('Pinned ') or line.startswith('Full license')):
                out.setdefault(cur, []).append(line.strip())
        return out
    a, b = sources(R1_SHEET), sources(SHEET)
    a = {i: v for i, v in a.items() if i in b}  # a partial revision's sheet holds only its own rows
    kept = [i for i in a if all(x in b.get(i, []) for x in a[i])]
    print(f'   rows whose r1 source link and license lines all appear unchanged in the new sheet: {len(kept)} of {len(a)}')
    extra = {i: [x for x in b[i] if x not in a.get(i, [])] for i in b if [x for x in b[i] if x not in a.get(i, [])]}
    print(f'   lines added: {sum(len(v) for v in extra.values())} in {", ".join(extra) or "no row"}')
    text = open(SHEET).read()
    print(f'   second-source lines shown: {text.count("Second source: [")}; BSD-3-Clause notices: {text.count("License: BSD-3-Clause")}')
    if len(kept) != len(a):
        fails.append('a source link or license line from r1 is missing in the new sheet')
else:
    print('   (sheet not written yet, or checking r1 itself: skipped)')

print()
print('RESULT: ' + ('all checks passed' if not fails else f'{len(fails)} problem(s):'))
for f in fails:
    print('  - ' + f)
sys.exit(1 if fails else 0)
