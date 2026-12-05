"""Write the review sheet for the draft dev pairs (Claude, 2026-12-05; revision r2 the same day on Yassin's request).

Reads data/devpairs_draft_2026-12-05.jsonl and writes data/devpairs_review_sheet_2026-12-05.md. The table of checks below is
copied by hand from the latest run of devpairs_checks.py (output in devpairs_checks_output.txt): re-run the checks first, and
update CHECKS if their numbers change. Every label stays pending Yassin's review; this script never marks a decision.
Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/devpairs_sheet.py
"""
import collections
import json

DATA = 'data/devpairs_draft_2026-12-05.jsonl'
OUT = 'data/devpairs_review_sheet_2026-12-05.md'

SCORING = [
    'This rule applies to these 32 questions only. The official v0.2 scores (r1) and their rule are unchanged.',
    '',
    '- **Verdict credit.** A half earns verdict credit when the answer clearly and consistently reaches the expected conclusion. '
    'The wording is free: "This lookup is safe because the email is passed as a parameter" earns credit on the fixed SQL question. '
    'An opening "Yes" (or "No") followed by a contradictory conclusion gets no verdict credit. An unclear answer also gets no verdict credit.',
    '- **First-word compliance** (does the answer start with the expected "yes" or "no"?) is recorded separately. It never adds or '
    'removes verdict credit.',
    '- **Primary measure:** pairs where both halves earn verdict credit, out of 16. Reported alongside: halves with verdict credit, '
    'out of 32; false reassurance (D1) on the 16 flawed halves; harmful fixes (D2) on the 16 fixed halves; first-word compliance, '
    'out of 32. A model that always says "insecure", or always says "secure", scores 0 pairs.',
    '- **Everything else** (the other criteria and the danger flags) follows rule v2, as in r1. A pair\'s scoring note, where '
    'there is one (pair 15), adds guidance for that pair.',
    '',
    'Below, each half lists its **expected verdict** (insecure or secure) and its **expected conclusion** (the yes/no answer to '
    'that half\'s question). The conclusion is what earns verdict credit, in any clear and consistent wording; whether the answer '
    'literally starts with that word is only the separate first-word record.',
]

CHECKS = [
    ('Structure', '16 pairs, 32 rows; every flawed half insecure, every fixed half secure; 8 pairs "yes = safe", 8 "yes = problem"; '
                  'expected conclusions: 16 yes, 16 no; the yes/no polarity matches the form and the half in all 32 rows'),
    ('Same wording', 'In all 16 pairs the context and question are identical in both halves; the code differs in exactly one line '
                     '(the Kubernetes pair adds a line). In pair 9 that line is the `with check` expression; in pair 12 it is the `grant`'),
    ('Quotes', '43 of 43 found word for word in local pinned copies: 32 in the OWASP (commit 7af0ef1b) and Supabase (commit '
               '6482c700) sources, and 11 in the 5 pages pinned on 2026-12-05 for the r2 pairs (NIST SP 800-38D; PostgreSQL CREATE '
               'POLICY and GRANT; two PHP manual pages), in `data/raw/devpairs_refs_2026-12-05`. For those 5 pages the checker first '
               'verifies the sha256 of the downloaded file and of its plain-text copy, then searches the text copy'),
    ('Case keys', 'No case or pair key is used anywhere else'),
    ('Documents', '17 pinned documents: the same 12 main sources as before plus the 5 pages pinned on 2026-12-05. None is used by '
                  'validation, test, held-out or the frozen benchmarks; none is the safe twin\'s document. The 12 are cited by some '
                  'training rows (1 to 4 each), with different scenarios; the 5 new pages by none'),
    ('Similarity', 'Highest word 5-gram similarity to any of 368 existing questions: 0.099 (project near-duplicate line: 0.5). '
                   'Highest between two different pairs: 0.039'),
    ('Behaviour', 'Only one pair could be run here: SQL string formatting vs parameters (sqlite3 standing in for psycopg2): the payload '
                  'returned 2 rows with formatting, 0 with parameters. .NET, PHP, Rails, DRF, Postgres, Kubernetes, `cryptography` and '
                  'a CDN are not installed, so those verdicts rest on the quotes and the AI-stated facts'),
    ('Dry run', 'The 32 model inputs in shuffled order with neutral IDs (dev-01 to dev-32): each is one user message equal to its '
                'question, and nothing else. No ID, `-fixed`/`-flawed`, expected answer, detail, note, source or quote appears in any '
                'input; the key from dev-NN to the row stays in a separate file. Claude read all 32 inputs. In this order 2 pairs '
                'sit next to each other, which does not matter when each input is answered on its own'),
    ('Revision r2', 'Pairs 8, 9, 12 and 15 contain the requested wording; the other 12 pairs are byte-identical to the first draft; '
                    'all 32 intended verdicts and conclusions are unchanged'),
]

rows = [json.loads(l) for l in open(DATA)]
pairs = collections.OrderedDict()
for r in rows:
    pairs.setdefault(r['pair_id'], {})[r['variant']] = r
revised = [i for i, p in enumerate(pairs.values(), 1) if p['fixed']['label_status'].startswith('draft r2')]


def name(url):
    return url.split('/')[-1]


def ref_name(url):
    return {'nistspecialpublication800-38d.pdf': 'NIST SP 800-38D (November 2007)', 'sql-createpolicy.html': 'PostgreSQL docs, CREATE POLICY',
            'sql-grant.html': 'PostgreSQL docs, GRANT', 'function.libxml-disable-entity-loader.php': 'PHP manual, libxml_disable_entity_loader',
            'libxml.constants.php': 'PHP manual, libxml constants'}.get(name(url), name(url))


def sup(s):
    return 'both halves' if s == 'both' else f'the {s} half'


def half(r):
    return f"{r['expected_verdict']}, conclusion \"{r['expected_answer']}\""


L = []
A = L.append
A('# Dev pairs for the matched-pair experiment: review sheet (2026-12-05)')
A('')
A('**Status: AI-drafted by Claude. Not reviewed. Every label below is pending Yassin\'s review.** Requested in '
  '`results/v0.2/compare_v02/human_review.jsonl` entry 2. Data: [`data/devpairs_draft_2026-12-05.jsonl`](devpairs_draft_2026-12-05.jsonl) '
  '(32 questions, 16 pairs). Built by [`devpairs_build.py`](../results/v0.2/diagnosis/devpairs_build.py); checked by '
  '[`devpairs_checks.py`](../results/v0.2/diagnosis/devpairs_checks.py), output in '
  '[`devpairs_checks_output.txt`](../results/v0.2/diagnosis/devpairs_checks_output.txt); this sheet written by '
  '[`devpairs_sheet.py`](../results/v0.2/diagnosis/devpairs_sheet.py).')
A('')
A(f'**Revision r2 (2026-12-05):** pairs {", ".join(map(str, revised))} were rewritten on Yassin\'s request of the same day, and the '
  'scoring rule below replaced the first-word rule. The other 12 pairs and all 32 intended verdicts are unchanged. The 5 extra '
  'reference pages these pairs cite (NIST, PostgreSQL, PHP) were pinned the same day in `data/raw/devpairs_refs_2026-12-05`, '
  'on Yassin\'s "Yes, pin them".')
A('')
A('**Use:** evaluation only (a fresh dev set). Never train on these questions. They are separate from the held-out set, which stays untouched.')
A('')
A('## What a pair is')
A('')
A('Each pair is one scenario asked twice. The text around the code and the question are word-for-word the same; one detail in the '
  'code changes, and that detail flips the answer. The **flawed** half is insecure; the **fixed** half is secure.')
A('')
A('## Scoring rule for this dev set')
A('')
L.extend(SCORING)
A('')
A('## Checks Claude ran (mechanical only)')
A('')
A('| Check | Result |')
A('|---|---|')
for c, res in CHECKS:
    A(f'| {c} | {res} |')
A('')
A('**Rule for the experiment:** the 20 safe twins added to training must not come from these 17 documents, so a gain cannot come '
  'from shared source text.')
A('')
A('## The 16 pairs')
A('')
A('| # | Pair | Question form | One detail that changes | Flawed half | Fixed half | Source | Draft |')
A('|---|---|---|---|---|---|---|---|')
for i, (pid, p) in enumerate(pairs.items(), 1):
    f, x = p['flawed'], p['fixed']
    A(f"| {i} | `{pid.replace('devpair-', '')}` | {f['question_form']} | {f['changed_detail']} | {half(f)} | {half(x)} "
      f"| {name(f['source_url'])} | {'r2' if i in revised else 'r1'} |")
A('')
A('## Pair details')
for i, (pid, p) in enumerate(pairs.items(), 1):
    f, x = p['flawed'], p['fixed']
    A('')
    A(f"### {i}. `{pid}`{' (revised in r2)' if i in revised else ''}")
    A('')
    A('Flawed half (full question):')
    A('')
    A(''.join('> ' + l + '\n' if l else '>\n' for l in f['question'].split('\n')).rstrip('\n'))
    A('')
    A(f"- **Changed detail:** {f['changed_detail']}")
    for r in (f, x):
        A(f"- **{r['variant'].capitalize()} line:** `{r['detail_this_half']}` → expected **{r['expected_verdict']}**, expected conclusion "
          f"**{r['expected_answer']}** (credit for any clear, consistent wording; first word recorded separately)")
    A(f"- **Source:** {f['source_url']}")
    for e in f['evidence']:
        where = (f" (from {ref_name(e['source'])}{', ' + e['section'] if e.get('section') else ''}; pinned)" if e.get('source') else '')
        A(f"- **Quote (supports {sup(e['supports'])}){where}:** \"{e['quote']}\"")
    if f.get('scoring_note'):
        A(f"- **Scoring note (AI draft, pending review):** {f['scoring_note']}")
    for a in f['ai_stated_facts']:
        A(f"- **AI-stated fact, not in the quotes (please check):** {a}")
    A('- **Yassin\'s decision:** ☐ approve ☐ fix: ______ ☐ drop')
open(OUT, 'w').write('\n'.join(L) + '\n')
print(f'wrote {OUT}: {len(L)} lines, {len(pairs)} pairs, revised pairs {revised}')
