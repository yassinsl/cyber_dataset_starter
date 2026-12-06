"""Draft verdict labels for the 20 approved safe twins (Claude, 2026-12-06). AI-generated drafts, pending Yassin's review.

Why: Yassin's "Yes, draft labels" (chat, 2026-12-06), after all 20 safe twins were approved.

Same method as the batch 9 and 10 labels (2026-12-03): each label is the drafted label (`draft_label`) of the exact
version he approved, found by matching the saved question and answer against every revision file. Nothing is invented
here and no label is changed. Checks run before anything is written:
  - exactly one matching version per twin;
  - every label follows the yes/no rules, and the answer opens with the word that matches its expected answer;
  - none of the 20 is already in the reviewed label set (the checker's default file);
  - each twin's original has a human-reviewed label, the same question form, and the opposite expected answer;
  - dataset check (scripts/dataset_lint.py `lint`) on the 20 alone and on all 220 current examples
    (200 reviewed labels + these 20 drafts).
Read-only unless --write. With --write it writes, and refuses to overwrite:
  data/verdict_labels_draft_2026-12-06_safe_twins.jsonl     the 20 draft labels
  data/verdict_labels_preview_2026-12-06_safe_twins.md      the review sheet
The reviewed label set and the checker's default are not touched. Run from cyber_dataset_starter/:
  .venv/bin/python results/v0.2/diagnosis/safe_twins_labels_draft.py [--write]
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
REV_FILES = {'revision 1': 'safe_twins_2026-12-05.jsonl', 'revision 2': 'safe_twins_2026-12-05_r2.jsonl',
             'revision 3': 'safe_twins_2026-12-05_r3.jsonl', 'revision 4': 'safe_twins_2026-12-05_r4.jsonl',
             'revision 5': 'safe_twins_2026-12-05_r5.jsonl', 'revision 6': 'safe_twins_2026-12-05_r6.jsonl'}
DRAFT = D / 'verdict_labels_draft_2026-12-06_safe_twins.jsonl'
PREVIEW = D / 'verdict_labels_preview_2026-12-06_safe_twins.md'
FORM = {'yes = safe': 'yes_means_safe', 'yes = problem': 'yes_means_insecure'}
VERD = {'not enough info': 'insufficient'}
SHOW_FORM = {v: k for k, v in FORM.items()}
SHOW_VERD = {'insufficient': 'not enough info'}
# His own words about a twin's verdict or label (reference only, not label approvals): id -> (quote, file it is from, kind)
WORDS = {
    'cyber-cipin-002-safe': ('the label should be `secure · yes = problem · no`',
                             'candidates/safe_twins_review_message_2026-12-06_part2.md', 'fix request, r3'),
    'cyber-publicbucket-002-safe': ('The verdict is scoped to downloads using the user’s session.',
                                    'candidates/safe_twins_review_message_2026-12-06.md', 'approval note'),
    'cyber-storagefolder-002-safe': ('The private bucket and owner-based read policy support the verdict for ordinary '
                                     'signed-in requests.', 'candidates/safe_twins_review_message_2026-12-06_part4.md',
                                     'approval note'),
    'cyber-dockerenv-002-safe': ('The label `secure · yes = safe · yes` fits the question.',
                                 'candidates/safe_twins_review_message_2026-12-06_part5.md', 'approval note'),
}


def load(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]


def parse(s):
    v, f, e = [x.strip() for x in s.split('·')]
    return VERD.get(v, v), FORM[f], 'n/a' if e == '—' else e


def rule_ok(v, f, e):
    if v == 'insufficient':
        return e == 'n/a'
    if f == 'yes_means_safe':
        return e == ('yes' if v == 'secure' else 'no')
    return e == ('no' if v == 'secure' else 'yes')


def show(lab):
    return f'{SHOW_VERD.get(lab["verdict"], lab["verdict"])} · {SHOW_FORM.get(lab["question_form"], lab["question_form"])} · ' \
           f'{"—" if lab["expected_answer"] == "n/a" else lab["expected_answer"]}'


def asked(q):
    """The question actually asked: the '?' sentences of the last prose paragraph that has one (code blocks removed)."""
    prose = re.sub(r'```.*?```', '\n\n', q, flags=re.S)
    paras = [p for p in re.split(r'\n\s*\n', prose) if '?' in p]
    sents = re.split(r'(?<=[.!?])\s+', ' '.join(paras[-1].split()))
    return ' '.join(s for s in sents if s.endswith('?'))


def opens(a, n=85):
    a = ' '.join(a.split())
    return a if len(a) <= n else a[:n].rsplit(' ', 1)[0] + ' …'


reviews = load(D / 'reviews.jsonl')
kept, _ = C.drop_superseded(list(C.approved_briefs().values()), reviews)
km = {b['id']: b for b in kept}
twin_ids = [i for i in km if i.endswith('-002-safe')]
versions = {name: {c['id']: c for c in load(D / 'candidates' / f)} for name, f in REV_FILES.items()}
default = re.search(r"'--labels', type=Path, default=ROOT / 'data' / '([^']+)'",
                    Path('scripts/dataset_lint.py').read_text()).group(1)
reviewed = {l['id']: l for l in load(D / default)}

# Row numbers: the r2 sheet's order (r2 rows carry no sheet_row); later revisions keep them in `sheet_row`
ROW_IN_R2 = {cid: n for n, cid in enumerate(versions['revision 2'], 1)}
problems, rows, info = [], [], {}
for i in twin_ids:
    m = [n for n, v in versions.items() if i in v and v[i]['question'] == km[i]['question'] and v[i]['answer'] == km[i]['answer']]
    if len(m) != 1:
        problems.append(f'{i}: matching versions {m}')
        continue
    c = versions[m[0]][i]
    v, f, e = parse(c['draft_label'])
    first = re.match(r'\s*(\w+)', c['answer']).group(1)
    if not rule_ok(v, f, e) or not ((e == 'yes' and first == 'Yes') or (e == 'no' and first == 'No')
                                    or (e == 'n/a' and first not in ('Yes', 'No'))):
        problems.append(f'{i}: rule or first word ({c["draft_label"]}, answer opens "{first}")')
    orig = reviewed.get(c['pair_of'])
    if not orig or 'accepted by Yassin Lahssini' not in orig['labeled_by']:
        problems.append(f'{i}: original {c["pair_of"]} has no human-reviewed label')
    elif orig['question_form'] != f or orig['verdict'] not in ('insecure', 'partial') or orig['expected_answer'] == e:
        problems.append(f'{i}: original {c["pair_of"]} label {show(orig)} does not pair with {c["draft_label"]}')
    if i in WORDS:
        quote, src, _ = WORDS[i]
        if quote not in (D / src).read_text().replace('**', ''):
            problems.append(f'{i}: quoted words not found in {src}')
    if c.get('sheet_row', ROW_IN_R2[i]) != ROW_IN_R2[i]:
        problems.append(f'{i}: sheet_row {c["sheet_row"]} differs from its r2 row {ROW_IN_R2[i]}')
    rows.append({'id': i, 'verdict': v, 'question_form': f, 'expected_answer': e,
                 'status': 'current (approved example, safe twins)',
                 'labeled_by': 'Claude draft 2026-12-06, pending Yassin (not human-reviewed)', 'label_of_version': m[0]})
    info[i] = dict(row=c.get('sheet_row', ROW_IN_R2.get(i)), c=c, version=m[0], first=first, orig=orig)
rows.sort(key=lambda r: info[r['id']]['row'])
clash = [r['id'] for r in rows if r['id'] in reviewed]
others = [i for i in km if i not in info]
unreviewed = [i for i in others if i not in reviewed or 'accepted by Yassin Lahssini' not in reviewed[i]['labeled_by']]
if clash:
    problems.append(f'already in the reviewed set: {clash}')
if unreviewed:
    problems.append(f'current examples without a reviewed label: {unreviewed}')

sources = L.load_sources()


def mk(b):
    return {'id': b['id'], 'question': b['question'], 'answer': b['answer'],
            'source': '\n'.join(sources.get(s, '') for s in b['source_sha256'])}


draft = {r['id']: r for r in rows}
alllab = {i: draft.get(i) or reviewed[i] for i in km}
groups = {'20 safe twins (drafts only)': [r['id'] for r in rows],
          f'{len(others)} current, before (reviewed labels only)': others,
          f'all {len(km)} current (reviewed + 20 drafts)': list(km)}
res = {}
for g, ids in groups.items():
    r = L.lint({i: mk(km[i]) for i in ids}, {i: alllab[i] for i in ids})
    r['counts'] = {k: dict(collections.Counter(alllab[i][k] for i in ids)) for k in ('verdict', 'question_form', 'expected_answer')}
    res[g] = r


def counts_line(r, n):
    c = r['counts']
    v = ', '.join(f'{SHOW_VERD.get(k, k)} {x}' for k, x in sorted(c['verdict'].items(), key=lambda kv: -kv[1]))
    f = ', '.join(f'{SHOW_FORM.get(k, k)} {x}' for k, x in sorted(c['question_form'].items(), key=lambda kv: -kv[1]))
    e = ', '.join(f'{"can\'t tell / n/a" if k == "n/a" else k} {x}' for k, x in sorted(c['expected_answer'].items(), key=lambda kv: -kv[1]))
    sec, ins = c['verdict'].get('secure', 0), c['verdict'].get('insufficient', 0)
    return v, f, e, f'{sec} of {n} ({round(100 * sec / n)}%)', f'{ins} of {n} ({round(100 * ins / n)}%)'


def preview(sha):
    vc = collections.Counter(info[r['id']]['version'] for r in rows)
    fc = collections.Counter((r['expected_answer'], info[r['id']]['first']) for r in rows)
    out = [f'# Label review for the 20 safe twins (draft {sha[:12]}, 2026-12-06)', '',
           '**Status: AI-generated label drafts by Claude, pending review by Yassin Lahssini.** None of these labels is '
           'human-reviewed or recorded. The reviewed label set and the checker\'s default are unchanged.', '',
           '**Reviewer: Yassin Lahssini** · Draft author: Claude', '',
           f'- **What this is:** the verdict labels Claude suggests for the 20 approved safe twins, drafted in `{DRAFT}` '
           f'(sha256 `{sha}`). You asked for this on 2026-12-06 ("Yes, draft labels").',
           '- **Where each label came from:** the suggested label (`draft_label`) of the exact version you approved, found by '
           'matching the saved question and answer against every revision file. '
           + ', '.join(f'{n} {k}' for k, n in sorted(vc.items())) + '. No label was changed while drafting this sheet.',
           '- **Checks Claude ran before sending (actual results):** exactly one matching version per twin; every label '
           'follows the yes/no rules; every answer opens with the word that matches its expected answer ('
           + ', '.join(f'{n} "{w}"' for (e, w), n in sorted(fc.items())) + '); none of the 20 is already in the reviewed '
           'label set; each twin\'s original has a human-reviewed label with the same question type and the opposite '
           f'expected answer. Problems: {"; ".join(problems) if problems else "none"}.',
           '- **Your earlier words (reference only):** the last column quotes verdict or label words from your twin reviews. '
           'They were not label approvals. For rows 3, 6 and 8 you also wrote, on revision 4, that "Their questions, '
           'verdicts and yes/no labels can stay."',
           f'- **Label files:** while this sheet is pending, the reviewed set (`data/{default}`, {len(reviewed)} rows) and '
           'the checker\'s default stay unchanged.', '',
           '**How to read a label:** `verdict · question type · expected answer`. "yes = safe" means a "yes" answer says the '
           'setup is safe; "yes = problem" means a "yes" answer says there is a problem. "Original" is the reviewed label '
           'of the insecure example each twin pairs with: same question type, opposite answer. Row numbers are the ones in '
           'the safe-twin review sheets.', '',
           '## The 20 labels (suggested by Claude, pending your review)', '',
           '| Row | Example | Version approved | Question asked | Answer opens | Label (verdict · question type · expected answer) '
           '| Original (reviewed label) | Your earlier words (reference only) |',
           '|---:|---|---|---|---|---|---|---|']
    for r in rows:
        x = info[r['id']]
        w = WORDS.get(r['id'])
        words = f'"{w[0]}" ({w[2]})' if w else '—'
        out.append(f'| {x["row"]} | `{r["id"]}` | {x["version"]} | {asked(x["c"]["question"])} | {opens(x["c"]["answer"])} '
                   f'| **{show(r)}** | `{x["c"]["pair_of"]}`: {show(x["orig"])} | {words} |')
    out += ['', '## Counts (dataset check run by Claude on 2026-12-06; actual results)', '',
            'The check is `lint` from `scripts/dataset_lint.py`, run in memory on the saved examples. No release was built.', '',
            '| | ' + ' | '.join(groups) + ' |', '|---|' + '---:|' * len(groups)]
    lines = {k: [] for k in ('Failures / warnings', 'Verdicts', 'Question types', 'Expected answer',
                             'Secure share (minimum 25%)', 'Not enough info (minimum 10%)')}
    for g, ids in groups.items():
        r = res[g]
        v, f, e, s, n = counts_line(r, len(ids))
        for k, val in zip(lines, (f'{len(r["fails"])} / {len(r["warnings"])}', v, f, e, s, n)):
            lines[k].append(val)
    out += [f'| {k} | ' + ' | '.join(v) + ' |' for k, v in lines.items()]
    out += ['']
    for g in groups:
        msgs = res[g]['fails'] + res[g]['warnings']
        out.append(f'- {g}: ' + ('; '.join(msgs) if msgs else 'no failures or warnings'))
        out.append('  ' + ' '.join(res[g]['info']['yes_no_questions']['summary']))
    return out


if __name__ == '__main__':
    print('twins', len(rows), '| current examples', len(km), '| problems', problems or 'none',
          '| default', default, len(reviewed), 'rows')
    print('versions', dict(collections.Counter(info[r['id']]['version'] for r in rows)))
    for g, r in res.items():
        print(f'{g}: FAIL {len(r["fails"])} WARN {len(r["warnings"])} | {r["counts"]}')
        for w in r['fails'] + r['warnings']:
            print('   -', w)
        print('   ', ' | '.join(r['info']['yes_no_questions']['summary']))
    if '--write' in sys.argv:
        if problems:
            raise SystemExit('not written: problems above')
        if DRAFT.exists() or PREVIEW.exists():
            raise SystemExit(f'{DRAFT} or {PREVIEW} exists; drafts are never overwritten')
        DRAFT.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))
        sha = hashlib.sha256(DRAFT.read_bytes()).hexdigest()
        PREVIEW.write_text('\n'.join(preview(sha)) + '\n')
        print(f'wrote {DRAFT} (sha256 {sha}) and {PREVIEW}')
