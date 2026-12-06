"""Verify the saved safe-twin approvals (Claude, 2026-12-06): each approved twin has exactly one brief and one review,
the saved text equals the revision he approved, and the scores and note equal the table in his saved message.
Twins without an approval must have no saved record, and must be exactly the rows of the newest revision file (pending).
Updated 2026-12-06 (part 3): his r4 decision (row 19) is a sentence, not a table, and is read with its own pattern.
Updated 2026-12-06 (part 4): his r5 decisions are bold row headings, each followed by a "Review note:" line.
Updated 2026-12-06 (part 5): his r6 decision is a filled review box only; it belongs to the one row of the r6 file.
All 20 are now decided, so nothing may be pending.
Usage: python results/v0.2/diagnosis/safe_twins_verify_saved.py"""
import json, re, sys
from pathlib import Path
C = Path('data/candidates')
DRAFTS = {r: C / f'safe_twins_2026-12-05_{r}.jsonl' for r in ('r2', 'r3', 'r4', 'r5', 'r6')}
MESSAGES = {'r2': C / 'safe_twins_review_message_2026-12-06.md', 'r3': C / 'safe_twins_review_message_2026-12-06_part2.md',
            'r4': C / 'safe_twins_review_message_2026-12-06_part3.md',
            'r5': C / 'safe_twins_review_message_2026-12-06_part4.md',
            'r6': C / 'safe_twins_review_message_2026-12-06_part5.md'}
NEWEST = None  # rows still pending must be exactly this file's rows; None = nothing may be pending

def table(path):
    """His approval table: row -> (short name, (a, e, c), note)."""
    out = {}
    for m in re.finditer(r'(?m)^\| (\d+) \| (\w+) \| (\d)/(\d)/(\d) \| (.+) \|$', path.read_text()):
        out[int(m[1])] = (m[2], (int(m[3]), int(m[4]), int(m[5])), m[6])
    # part 3 form: Approve row 19, `cyber-k8ssecret-002-safe`, as written. Accuracy 5, evidence 5, clarity 5. My note: “...”
    for m in re.finditer(r'(?m)^Approve row (\d+), `cyber-(\w+)-002-safe`, as written\. Accuracy (\d), evidence (\d), '
                         r'clarity (\d)\. My note: “(.+)”$', path.read_text()):
        out[int(m[1])] = (m[2], (int(m[3]), int(m[4]), int(m[5])), m[6])
    # part 4 form: **Row 3 · `cyber-cipin-002-safe` · APPROVE · Accuracy 5 / Evidence 5 / Clarity 5**, then Review note: ...
    for m in re.finditer(r'(?m)^\*\*Row (\d+) · `cyber-(\w+)-002-safe` · APPROVE · Accuracy (\d) / Evidence (\d) / '
                         r'Clarity (\d)\*\*\n\nReview note: (.+)$', path.read_text()):
        out[int(m[1])] = (m[2], (int(m[3]), int(m[4]), int(m[5])), m[6])
    # part 5 form: the filled box only (DECISION/ACCURACY/EVIDENCE/CLARITY/NOTES) for the single row of the r6 file
    if path.name.endswith('_part5.md'):
        m = re.search(r'(?m)^DECISION: approve *\nACCURACY: (\d) *\nEVIDENCE: (\d) *\nCLARITY: (\d) *\nNOTES: (.+)$',
                      path.read_text().split('\n---\n', 1)[1])
        (only,) = drafts['r6'].values()
        out[only['sheet_row']] = (only['id'][len('cyber-'):-len('-002-safe')], (int(m[1]), int(m[2]), int(m[3])), m[4])
    return out

drafts = {rev: {json.loads(l)['id']: json.loads(l) for l in p.read_text().splitlines()} for rev, p in DRAFTS.items()}
row_of = {r['id']: r['sheet_row'] for rev in ('r6', 'r5', 'r4', 'r3') for r in drafts[rev].values()}
row_of.update({cid: r.get('sheet_row', n) for n, (cid, r) in enumerate(drafts['r2'].items(), 1) if cid not in row_of})
all_ids = set(drafts['r2'])
briefs = [json.loads(l) for l in Path('data/briefs.jsonl').read_text().splitlines()]
reviews = [json.loads(l) for l in Path('data/reviews.jsonl').read_text().splitlines()]
problems, approved = [], {}
for rev, msg in MESSAGES.items():
    for row, (short, scores, note) in table(msg).items():
        cid = f'cyber-{short}-002-safe'
        if row_of.get(cid) != row:
            problems.append(f'{cid}: his row {row} but sheet row {row_of.get(cid)}')
        approved[cid] = (rev, scores, note)
for cid in sorted(all_ids):
    b = [x for x in briefs if x['id'] == cid]
    r = [x for x in reviews if x['id'] == cid]
    if cid not in approved:
        if b or r:
            problems.append(f'{cid}: not approved but has {len(b)} brief(s), {len(r)} review(s)')
        continue
    rev, scores, note = approved[cid]
    if len(b) != 1 or len(r) != 1:
        problems.append(f'{cid}: {len(b)} briefs, {len(r)} reviews (want 1 and 1)'); continue
    b, r, d = b[0], r[0], drafts[rev][cid]
    for k in ('question', 'answer', 'leakage_keys'):
        if b[k] != d[k]:
            problems.append(f'{cid}: brief {k} differs from {rev}')
    got = (r['reviewer'], r['reviewed_at'], r['review_status'], (r['accuracy'], r['evidence'], r['clarity']), r['notes'])
    want = ('Yassin Lahssini', '2026-12-06', 'approved', scores, note)
    if got != want:
        problems.append(f'{cid}: review {got} != {want}')
    lic = r.get('licensing') or {}
    if not (lic.get('attribution') and lic.get('notes') and lic.get('status') == 'approved'):
        problems.append(f'{cid}: licensing incomplete')
    if len(r.get('verified_facts', [])) != len(d['facts']):
        problems.append(f'{cid}: {len(r.get("verified_facts", []))} verified facts, {len(d["facts"])} in the draft')
tw = next(x for x in reviews if x['id'] == 'cyber-twigraw-002-safe')
extra = tw['licensing'].get('additional_sources', [])
if [e['record_license'] for e in extra] != ['BSD-3-Clause', 'BSD-3-Clause'] or not all('Twig' in e['attribution'] for e in extra):
    problems.append('row 18: the two Twig BSD sources are not both kept')
by_rev = {}
for cid, (rev, _, _) in approved.items():
    by_rev[rev] = by_rev.get(rev, 0) + 1
print(f'approved and saved: {len(approved)} ({", ".join(f"{n} at {k}" for k, n in sorted(by_rev.items()))}); '
      f'pending: {len(all_ids - set(approved))} ({", ".join(sorted(f"row {row_of[c]} {c}" for c in all_ids - set(approved)))})')
if all_ids - set(approved) != (set(drafts[NEWEST]) if NEWEST else set()):
    problems.append(f'pending rows {sorted(all_ids - set(approved))} are not the expected ones ({NEWEST or "none"})')
print('briefs', len(briefs), 'reviews', len(reviews))
print('PROBLEMS:' if problems else 'all checks passed', *problems, sep='\n  ')
sys.exit(1 if problems else 0)
