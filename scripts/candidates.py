"""Faster data path: candidate drafts -> mechanical checks -> HUMAN review sheet -> reviews.

This tool never approves anything on its own.
  check    tests every draft (grounding quotes, schema, secrets, duplicates, flags) and
           writes a review sheet (markdown) for the human reviewer.
  apply    copies the decisions the reviewer TYPED into that sheet into
           data/briefs.jsonl and data/reviews.jsonl. A blank decision stays pending.
  review   the easy way: shows each undecided example in the terminal, asks the reviewer
           for a decision, scores and notes, saves each answer in the sheet, then runs apply.
  rebuild  runs curate.py from-briefs + review into fresh, timestamped files and counts.

Candidate format (one JSON object per line):
  {"id", "category", "difficulty", "task_type", "source_ref", "leakage_keys",
   "question", "answer", "facts": [{"claim", "quote", "check"}], "generation"}
  source_ref = "<source>:<source_record_id>", e.g.
  "owasp_cheatsheets:cheatsheets/CORS_Security_Cheat_Sheet.md" or "trendyol:1234".
  Every "quote" must appear word for word in the source text.

Correcting an APPROVED example (never edit briefs/reviews in place):
  give the corrected version a new id (e.g. cyber-cors-001-r2) and add
  "supersedes": "cyber-cors-001" and a short "revision_note". It is reviewed like any
  candidate. Only after the reviewer approves it does rebuild drop the old version;
  until then the old approved version stays in the dataset. Both stay in the audit trail.
"""
import argparse
from datetime import date, datetime
import glob
import json
import re
import subprocess
import sys
from pathlib import Path
from common import read_jsonl, sha, write_jsonl
from curate import make_draft
from preprocess import shingles, similarity

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
REQUIRED = ['id', 'category', 'difficulty', 'task_type', 'source_ref', 'leakage_keys',
            'question', 'answer', 'facts', 'generation']
ATTACK_WORDS = (r'\b(?:payloads?|weaponi[sz]\w*|reverse shell|shellcode|exploit code|'
                r'(?:evade|evading|evasion)|obfuscat\w*|bypass(?:ing)? (?:the )?(?:WAF|filter|EDR|antivirus))\b')
FRINGE_TOPICS = r'\b(?:quantum|DNA computing|metamaterial|neuromorphic|6G)\b'
SPECIFICS = {'CVE id': r'CVE-\d{4}-\d{4,}', 'version number': r'\bv?\d+\.\d+\.\d+\b',
             'percentage': r'\b\d+(?:\.\d+)?\s?%'}
MIN_FACTS, MAX_WORDS, MIN_WORDS, DUP_THRESHOLD = 2, 250, 60, 0.6
# Known wording problems in a source, flagged for the reviewer whenever a draft uses a record that contains them.
# (source, pattern in the record text, flag). The raw record stays unchanged; the reviewer decides.
SOURCE_WORDING_FLAGS = [
    ('mitre_attack', r'WinEventLog:Sysmon,? EventCode=2\b',
     'source wording: this ATT&CK record lists Sysmon EventCode=2 as "File Modification", but Sysmon Event ID 2 is '
     '"A process changed a file creation time" (Microsoft Sysmon docs); file overwrites are Event ID 11. '
     'Do not repeat the mapping as fact; check every sentence that uses it'),
]
SYSMON_EID2 = r'(?i)\b(?:event\s*(?:id|code)\s*=?\s*2|eventcode=2)\b'
DECISIONS = {'approve': 'approved', 'approved': 'approved', 'yes': 'approved',
             'reject': 'rejected', 'rejected': 'rejected', 'no': 'rejected', 'fix': 'fix'}


def norm(text):
    """Normalize markdown so a quote matches its source regardless of formatting."""
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)            # [text](url) -> text
    for a, b in [('‘', "'"), ('’', "'"), ('“', '"'), ('”', '"'), ('–', '-'), ('—', '-')]:
        text = text.replace(a, b)
    text = re.sub(r'[*`]', '', text)
    return re.sub(r'\s+', ' ', text).strip()


def source_text(record):
    p = record['payload']
    if 'text' in p:
        return p['text']
    return '\n\n'.join(p.get(k, '') for k in ['user', 'assistant'])


def doc_title(record):
    if record['source'] == 'owasp_cheatsheets':
        return Path(record['source_record_id']).stem.replace('_', ' ')
    if record['source'] == 'trendyol':
        return 'Trendyol Cybersecurity Instruction-Tuning Dataset row ' + record['source_record_id']
    if record['source'] == 'mitre_attack' and record['payload'].get('name'):
        return f"MITRE ATT&CK {record['source_record_id']} {record['payload']['name']}"
    if record['source'] == 'supabase_docs' and record['payload'].get('title'):
        return f"Supabase Docs: {record['payload']['title']}"
    if record['source'] == 'twig_docs' and record['payload'].get('title'):
        return record['payload']['title']
    return record['source'] + ' ' + record['source_record_id']


def supabase_notice_of(record):
    """The pinned Apache-2.0 license, copyright line and NOTICE files that collect.py supabase-docs stored with a page."""
    n = record['payload'].get('notice') or {}
    if n.get('copyright') != 'Copyright 2024 Supabase' or n.get('license') != 'Apache-2.0' or not n.get('license_text'):
        raise ValueError(f'{record["source_record_id"]}: Supabase record without the pinned license and copyright line; '
                         're-collect it with collect.py supabase-docs')
    return n


def twig_notice_of(record):
    """The pinned BSD-3-Clause LICENSE and copyright line stored with a Twig documentation page (twin_pin_twig.py)."""
    n = record['payload'].get('notice') or {}
    if n.get('license') != 'BSD-3-Clause' or not n.get('copyright') or not n.get('license_text'):
        raise ValueError(f'{record["source_record_id"]}: Twig docs record without the pinned license and copyright line')
    return n


def attack_notice_of(record):
    """The pinned copyright line and license that collect.py attack-defense stored with an ATT&CK record."""
    n = record['payload'].get('notice') or {}
    if not n.get('copyright') or not n.get('license_text'):
        raise ValueError(f'{record["source_record_id"]}: ATT&CK record without the pinned copyright notice and license; '
                         're-collect it with collect.py attack-defense')
    return n


def attack_grant(license_text):
    """The license grant sentence pair of ATT&CK's LICENSE.txt, word for word (whitespace joined)."""
    m = re.search(r'The MITRE Corporation \(MITRE\) hereby grants.*?in any such copy\.', ' '.join(license_text.split()))
    if not m:
        raise ValueError('ATT&CK license grant not found in the pinned LICENSE.txt; review the terms by hand')
    return m.group(0)


def load_records(paths):
    by_sha, by_ref = {}, {}
    for path in paths:
        for r in read_jsonl(path):
            by_sha[r['content_sha256']] = r
            ref = r['source'] + ':' + r['source_record_id']
            if ref not in by_ref or r['retrieved_at'] > by_ref[ref]['retrieved_at']:
                by_ref[ref] = r
    return by_sha, by_ref


def existing_state(by_sha):
    briefs = read_jsonl(DATA / 'briefs.jsonl') if (DATA / 'briefs.jsonl').exists() else []
    reviews = read_jsonl(DATA / 'reviews.jsonl') if (DATA / 'reviews.jsonl').exists() else []
    rejected_path = DATA / 'candidates' / 'rejected.jsonl'
    rejected = read_jsonl(rejected_path) if rejected_path.exists() else []
    used_ids = {b['id'] for b in briefs} | {r['id'] for r in reviews} | {r['id'] for r in rejected}
    questions = [(b['id'], shingles(norm(b['question']))) for b in briefs]
    doc_owner = {}
    for b in briefs:
        for digest in b['source_sha256']:
            if digest in by_sha:
                for key in by_sha[digest]['leakage_keys']:
                    doc_owner.setdefault(key, []).append(b['id'])
    return used_ids, questions, doc_owner


def approved_briefs():
    """id -> brief for every approved example (the latest review per id decides)."""
    briefs = {b['id']: b for b in read_jsonl(DATA / 'briefs.jsonl')} if (DATA / 'briefs.jsonl').exists() else {}
    reviews = {r['id']: r for r in read_jsonl(DATA / 'reviews.jsonl')} if (DATA / 'reviews.jsonl').exists() else {}
    return {i: b for i, b in briefs.items() if reviews.get(i, {}).get('review_status') == 'approved'}


def drop_superseded(rows, reviews):
    """Remove rows replaced by an APPROVED revision. Returns (kept, dropped_ids)."""
    gone = {r['supersedes'] for r in reviews if r.get('review_status') == 'approved' and r.get('supersedes')}
    return [r for r in rows if r['id'] not in gone], sorted(gone & {r['id'] for r in rows})


def check_candidate(c, by_ref, used_ids, questions, doc_owner, approved=None):
    """Return (fails, flags, record). Fails block approval; flags need human attention."""
    fails, flags = [], []
    missing = [k for k in REQUIRED if k not in c]
    if missing:
        return ['missing fields: ' + ', '.join(missing)], flags, None
    if c['id'] in used_ids:
        fails.append('id already used in briefs/reviews/rejected')
    old = c.get('supersedes')
    if old:
        old_brief = (approved or {}).get(old)
        if old_brief is None:
            fails.append(f'supersedes {old}, which is not an approved example')
        else:
            if sorted(old_brief['leakage_keys']) != sorted(c['leakage_keys']):
                fails.append(f'leakage keys differ from {old}; a revision must stay in the same split group')
            flags.append(f'revision of {old}: compare with the approved version shown below')
    ref = c['source_ref'] if ':' in c['source_ref'].split('/')[0] else 'owasp_cheatsheets:' + c['source_ref']
    record = by_ref.get(ref)
    if record is None:
        return fails + ['source not found: ' + c['source_ref']], flags, None
    text = norm(source_text(record))
    if len(c['facts']) < MIN_FACTS:
        fails.append(f'needs at least {MIN_FACTS} source quotes')
    second = {}  # a fact may quote a second pinned source: {"claim", "quote", "source_ref"}
    for i, fact in enumerate(c['facts'], 1):
        fact_text = text
        if fact.get('source_ref') and fact['source_ref'] != ref:
            other = by_ref.get(fact['source_ref'])
            if other is None:
                fails.append(f'quote {i}: source not found: {fact["source_ref"]}')
                continue
            second[fact['source_ref']] = other
            fact_text = norm(source_text(other))
        if not fact.get('quote') or norm(fact['quote']) not in fact_text:
            fails.append(f'quote {i} NOT found word-for-word in the source')
        if not fact.get('claim'):
            fails.append(f'fact {i} has no claim')
    for other in second.values():
        missing_keys = sorted(set(other['leakage_keys']) - set(c['leakage_keys']))
        if missing_keys:
            fails.append(f'leakage keys miss the second source: {", ".join(missing_keys)}')
        try:
            flags.append(f'quotes a second source: {doc_title(other)} (license {license_for(other)["record_license"]})')
        except ValueError as exc:
            fails.append('second source: ' + str(exc)[:160])
    try:
        make_draft(c['id'], c['question'], c['answer'], c['category'], c['difficulty'],
                   c['task_type'], [record] + list(second.values()), c['leakage_keys'], c['generation'])
    except (ValueError, KeyError, TypeError) as exc:
        fails.append('schema/safety: ' + str(exc)[:160])
    raw_text = source_text(record)
    for src, pattern, flag in SOURCE_WORDING_FLAGS:
        if record['source'] == src and re.search(pattern, raw_text):
            used = re.search(SYSMON_EID2, c['answer'])
            flags.append(flag + ('. The answer mentions Event ID 2' if used else '. The answer does not mention Event ID 2'))
    words = len(c['answer'].split())
    if words > MAX_WORDS:
        flags.append(f'long answer ({words} words > {MAX_WORDS})')
    if words < MIN_WORDS:
        flags.append(f'short answer ({words} words < {MIN_WORDS})')
    quotes = ' '.join(f.get('quote', '') for f in c['facts'])
    for name, pattern in SPECIFICS.items():
        extra = set(re.findall(pattern, c['answer'])) - set(re.findall(pattern, quotes))
        if extra:
            flags.append(f'{name} in answer but not in quotes: {", ".join(sorted(extra))[:60]}')
    if re.search(ATTACK_WORDS, c['question'] + ' ' + c['answer'], re.I):
        flags.append('attack-style wording: check it stays defensive')
    if record['source'] == 'trendyol':
        flags.append('Trendyol source: answer must be rewritten and checked, not copied')
        if re.search(FRINGE_TOPICS, c['question'] + ' ' + c['answer'], re.I):
            flags.append('fringe topic (quantum/DNA/...): likely low value')
    q = shingles(norm(c['question']))
    for other_id, other_q in questions:
        score = similarity(q, other_q)
        if score >= DUP_THRESHOLD and other_id != old:
            flags.append(f'question {score:.0%} similar to {other_id}')
    for key in record['leakage_keys'] + [k for other in second.values() for k in other['leakage_keys']]:
        owners = [i for i in doc_owner.get(key, []) if i != old]
        if owners:
            flags.append(f'same document as {", ".join(owners)} (same split group)')
    if second:  # a copy, so the shared record is not changed; the sheet and apply read the second sources from it
        record = {**record, 'fact_sources': second}
    return fails, flags, record


def run_checks(candidates, by_sha, by_ref):
    used_ids, questions, doc_owner = existing_state(by_sha)
    approved = approved_briefs()
    results, seen_ids = [], set()
    for c in candidates:
        fails, flags, record = check_candidate(c, by_ref, used_ids, questions, doc_owner, approved)
        if c.get('id') in seen_ids:
            fails.append('duplicate id inside this batch')
        seen_ids.add(c.get('id'))
        results.append((c, fails, flags, record))
        if 'question' in c:
            questions.append((c['id'], shingles(norm(c['question']))))
        if record:
            for key in record['leakage_keys']:
                doc_owner.setdefault(key, []).append(c['id'])
    return results


def license_for(record):
    title = doc_title(record)
    if record['source'] == 'owasp_cheatsheets':
        return {'record_license': 'CC-BY-SA-4.0', 'status': 'approved',
                'attribution': f'Adapted from the OWASP {title} (CC-BY-SA-4.0).',
                'notes': 'Derivative of a CC-BY-SA source; keep in the share-alike corpus.'}
    if record['source'] == 'trendyol':
        return {'record_license': 'Apache-2.0', 'status': 'approved',
                'attribution': 'Adapted from the Trendyol Cybersecurity Instruction-Tuning Dataset (Apache-2.0 as declared by the publisher).',
                'notes': 'Answer rewritten and checked by the reviewer; license as declared by the publisher.'}
    if record['source'] == 'mitre_attack':
        # ATT&CK terms: a copy must reproduce MITRE's copyright designation and the license. Both come word for word
        # from the LICENSE.txt of the pinned release that collect.py attack-defense stored with the record.
        n, p = attack_notice_of(record), record['payload']
        return {'record_license': 'LicenseRef-MITRE-ATTACK', 'status': 'approved',
                'attribution': (f"Adapted from MITRE ATT&CK® {p['attack_id']} \"{p['name']}\" (Enterprise ATT&CK "
                                f"v{p['attack_version']}; {record['revision']}), {record['url']}. {n['copyright']}"),
                'notes': (f"License, reproduced word for word from the pinned LICENSE.txt ({n['license_url']}, "
                          f"sha256 {n['license_sha256']}):\n{n['license_text'].strip()}\n"
                          f"Terms of use: {n['terms_url']}. Copyright marking in the source data: "
                          f"{'; '.join(p.get('copyright_markings') or ['(none)'])}")}
    if record['source'] == 'supabase_docs':
        # Apache-2.0 section 4: give the license with the material (a), mark the adaptation (b), keep the copyright
        # and attribution notices (c), and carry any NOTICE file (d). All come from the pinned commit stored with the record.
        n, p = supabase_notice_of(record), record['payload']
        notices = ''.join(f'\nNOTICE file {k}, word for word:\n{v.strip()}' for k, v in sorted(n.get('notice_files', {}).items()))
        return {'record_license': 'Apache-2.0', 'status': 'approved',
                'attribution': (f"Adapted from Supabase Docs \"{p['title']}\" ({p['path']}, {record['revision']}), {record['url']}. "
                                f"{n['copyright']}. Licensed under the Apache License, Version 2.0."),
                'notes': (f"Adaptation notice: this example was changed from the page named above (new question and answer text "
                          f"written for this dataset; quoted passages are reproduced from the page, page sha256 {p['page_sha256']}). "
                          f"No NOTICE file at the pinned commit." if not notices else
                          f"Adaptation notice: this example was changed from the page named above (new question and answer text "
                          f"written for this dataset; quoted passages are reproduced from the page, page sha256 {p['page_sha256']}).{notices}")
                         + f"\nLicense, reproduced word for word from the pinned LICENSE ({n['license_url']}, sha256 {n['license_sha256']}):\n"
                           f"{n['license_text'].strip()}"}
    if record['source'] == 'twig_docs':
        # BSD-3-Clause, condition 1: keep the copyright notice, the conditions and the disclaimer with the quoted text.
        n, p = twig_notice_of(record), record['payload']
        return {'record_license': 'BSD-3-Clause', 'status': 'approved',
                'attribution': (f"Quotes from the Twig documentation, {p['path']} ({record['revision']}), {record['url']} "
                                f"(published at {p['page_url']}). {n['copyright']}"),
                'notes': (f"License, reproduced word for word from the pinned LICENSE ({n['license_url']}, "
                          f"sha256 {n['license_sha256']}):\n{n['license_text'].strip()}")}
    raise ValueError('No license rule for source ' + record['source'] + '; review it by hand')


def write_sheet(results, path, batch_name):
    lines = [f'# Review sheet: {batch_name}', '',
             'For each example: read the question and answer, open the source link, and check every claim.',
             'Then fill in the block at the bottom of the example. Keep each answer on the same line.', '',
             '- `DECISION: approve` means every claim is checked AND the license shown is OK.',
             '- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.',
             '- Leave DECISION empty to decide later (it stays pending).',
             '- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.',
             '- NOTES: what you checked, in your own words (required).', '',
             f'Checks: {sum(bool(r[1]) for r in results)} of {len(results)} rows FAIL; '
             f'{sum(bool(r[2]) and not r[1] for r in results)} rows FLAG, with {sum(len(r[2]) for r in results)} flag '
             f'messages in all; {sum(not r[1] and not r[2] for r in results)} rows OK.', '']
    for n, (c, fails, flags, record) in enumerate(results, 1):
        status = 'FAIL' if fails else ('FLAG' if flags else 'OK')
        n = c.get('sheet_row', n)  # a revision of a few rows keeps the row numbers the reviewer used
        lines += ['---', '', f'## {n}. {c.get("id")}', '',
                  f'**{c.get("category")} / {c.get("difficulty")} / {c.get("task_type")}**  ·  checks: **{status}**', '']
        if record:
            lines += [f'Source: [{doc_title(record)}]({record["url"]})  ·  license: {license_for(record)["record_license"]}', '']
            if record['source'] == 'mitre_attack':
                n = attack_notice_of(record)
                lines += [f'Pinned release: {record["revision"]}', '', f'Copyright: {n["copyright"]}', '',
                          f'License (word for word from the pinned LICENSE.txt, sha256 {n["license_sha256"][:12]}…): '
                          f'{attack_grant(n["license_text"])}', '',
                          f'Full license and disclaimers: {n["license_url"]}  ·  terms of use: {n["terms_url"]}', '']
            if record['source'] == 'supabase_docs':
                n, p = supabase_notice_of(record), record['payload']
                lines += [f'Pinned source: `{p["path"]}` at {record["revision"]} (page sha256 {p["page_sha256"]})', '',
                          f'Copyright: {n["copyright"]}. License: Apache-2.0 (full text: {n["license_url"]}, sha256 {n["license_sha256"][:12]}…). '
                          f'NOTICE files at the pinned commit: {", ".join(sorted(n.get("notice_files", {}))) or "none"}.', '',
                          'Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, '
                          'and the passages under "Claims to check" are quoted from the page.', '']
        for other in (record or {}).get('fact_sources', {}).values():
            lines += [f'Second source: [{doc_title(other)}]({other["url"]})  ·  license: {license_for(other)["record_license"]}', '']
            if other['source'] == 'twig_docs':
                n, p = twig_notice_of(other), other['payload']
                lines += [f'Pinned source: `{p["path"]}` at {other["revision"]} (file sha256 {p["page_sha256"][:12]}…); '
                          f'published page: {p["page_url"]}', '',
                          f'Copyright: {n["copyright"]} License: BSD-3-Clause (full text: {n["license_url"]}, '
                          f'sha256 {n["license_sha256"][:12]}…). The page says: "{n["docs_license_statement"]}"', '']
        for f in fails:
            lines.append(f'- FAIL: {f}')
        for f in flags:
            lines.append(f'- FLAG: {f}')
        if fails or flags:
            lines.append('')
        if c.get('supersedes'):
            lines += [f'- Revision of: {c["supersedes"]}. What changed: {c.get("revision_note", "(no note)")}', '']
        lines += ['### Question', '', c.get('question', ''), '', '### Answer', '', c.get('answer', ''), '']
        prev = approved_briefs().get(c.get('supersedes')) if c.get('supersedes') else None
        if prev:
            lines += ['### Previous approved version (stays in the dataset until you approve this one)', '',
                      '**Question:** ' + prev['question'], '', '**Answer:** ' + prev['answer'], '']
        lines += ['### Claims to check against the source', '']
        others = (record or {}).get('fact_sources', {})
        for i, fact in enumerate(c.get('facts', []), 1):
            said = (f'   **{doc_title(others[fact["source_ref"]])} says:**' if fact.get('source_ref') in others
                    else '   **Source says:**')
            lines += [f'{i}. **Claim:** {fact.get("claim", "")}', f'{said} "{fact.get("quote", "")}"', '']
        lines += ['### Your review', '', '```', 'DECISION: ', 'ACCURACY: ', 'EVIDENCE: ', 'CLARITY: ', 'NOTES: ', '```', '']
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(lines))


def parse_sheet(text):
    decisions = {}
    for block in re.split(r'^## \d+\. ', text, flags=re.M)[1:]:
        cid = block.split()[0]
        fields = {}
        for key in ['DECISION', 'ACCURACY', 'EVIDENCE', 'CLARITY', 'NOTES']:
            m = re.search(rf'^{key}:[ \t]*(.*)$', block, re.M)
            fields[key] = m.group(1).strip() if m else ''
        decisions[cid] = fields
    return decisions


def score(value, cid, name):
    if not re.fullmatch(r'[1-5]', value):
        raise ValueError(f'{cid}: {name} must be a number 1-5, got "{value}"')
    return int(value)


def plan_apply(results, decisions, reviewer, today):
    """Turn typed decisions into rows to append. Raises on any inconsistent decision."""
    approved, rejected, pending = [], [], []
    for c, fails, flags, record in results:
        d = decisions.get(c['id'], {})
        decision = DECISIONS.get(d.get('DECISION', '').lower(), None if not d.get('DECISION') else 'bad')
        if decision is None or decision == 'fix':
            pending.append((c['id'], decision or 'no decision'))
            continue
        if decision == 'bad':
            raise ValueError(f'{c["id"]}: DECISION must be approve, reject, fix or empty')
        notes = d.get('NOTES', '')
        if len(notes) < 20:
            raise ValueError(f'{c["id"]}: NOTES must say what you checked (20+ characters)')
        if decision == 'rejected':
            rejected.append({'id': c['id'], 'reviewer': reviewer, 'reviewed_at': today, 'review_status': 'rejected',
                             'notes': notes, 'candidate_sha256': sha(c)})
            continue
        scores = {k.lower(): score(d.get(k, ''), c['id'], k) for k in ['ACCURACY', 'EVIDENCE', 'CLARITY']}
        if min(scores.values()) < 4:
            raise ValueError(f'{c["id"]}: approval needs 4+ on all scores; reject or fix it instead')
        if fails:
            raise ValueError(f'{c["id"]}: cannot approve, mechanical checks failed: {fails[0]}')
        others = record.get('fact_sources', {})
        brief = {'id': c['id'], 'category': c['category'], 'difficulty': c['difficulty'], 'task_type': c['task_type'],
                 'leakage_keys': c['leakage_keys'],
                 'source_sha256': [record['content_sha256']] + [o['content_sha256'] for o in others.values()],
                 'generation': c['generation'], 'question': c['question'], 'answer': c['answer']}
        review = {'id': c['id'], 'reviewer': reviewer, 'reviewed_at': today, 'review_status': 'approved', **scores,
                  'notes': notes, 'licensing': license_for(record),
                  'verified_facts': [{'claim': f['claim'],
                                      'evidence': f'{doc_title(others.get(f.get("source_ref"), record))}: \'{f["quote"]}\'',
                                      'check': f.get('check') or 'Matches the source text'} for f in c['facts']]}
        if others:
            review['licensing'] = {**review['licensing'],
                                   'additional_sources': [license_for(o) for o in others.values()]}
        if c.get('supersedes'):
            brief['supersedes'] = review['supersedes'] = c['supersedes']
        approved.append((brief, review))
    return approved, rejected, pending


def append_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as out:
        for row in rows:
            out.write(json.dumps(row, ensure_ascii=False) + '\n')


def all_record_files():
    return sorted(Path(p) for p in glob.glob(str(DATA / 'raw' / '*' / 'records.jsonl')))


def sheet_blocks(text):
    """Map example id -> its block of text in the review sheet."""
    return {block.split()[0]: block for block in re.split(r'^## \d+\. ', text, flags=re.M)[1:]}


def fill_box(text, cid, fields):
    """Write what the reviewer typed into the EMPTY review box of one example; return the new sheet text."""
    parts = re.split(r'(?m)^(?=## \d+\. )', text)
    for i, part in enumerate(parts):
        m = re.match(r'## \d+\. (\S+)', part)
        if not m or m.group(1) != cid:
            continue
        for key, value in fields.items():
            value = str(value).strip()
            if '\n' in value:
                raise ValueError(f'{cid}: {key} must be one line')
            part, n = re.subn(rf'^{key}:[ \t]*$', lambda _, k=key, v=value: f'{k}: {v}', part, count=1, flags=re.M)
            if n != 1:
                raise ValueError(f'{cid}: the {key} box is missing or already filled in')
        parts[i] = part
        return ''.join(parts)
    raise ValueError(f'{cid} is not in the review sheet')


def _ask_until(ask, say, prompt, ok, error):
    while True:
        value = ask(prompt).strip()
        if ok(value):
            return value
        say(error)


def review_one(n, total, c, fails, record, block, ask=input, say=print):
    """Show one example and ask the reviewer for a decision.
    Returns the typed fields, None (skip: stays pending) or 'quit'. Nothing is decided for the reviewer."""
    m = re.search(r'confirm claims (\d+) and (\d+)', block)
    spots = [int(m.group(1)), int(m.group(2))] if m else [1, 2]
    labels = {'What changed since your `fix` note': 'What changed', 'Not backed by a quote (judge this yourself)':
              'Not backed by a quote (you judge)', 'Concern': 'Concern', 'Suggested': 'Suggested',
              'Revision of': 'Revision of'}
    # A note is "- Label: text" on one line, or "- Label:" followed by indented "  - item" lines; both are shown.
    def note(label):
        m = re.search(rf'^- {re.escape(label)}:[ \t]*(.*)\n?((?:[ \t]+\S.*\n?)*)', block, re.M)
        if not m:
            return None
        items = [re.sub(r'^[ \t]*-[ \t]*', '', x).strip() for x in m.group(2).splitlines() if x.strip()]
        return ' '.join(x for x in [m.group(1).strip()] + [f'({i}) {t}' for i, t in enumerate(items, 1)] if x).replace('**', '')
    pre = [(short, text) for label, short in labels.items() if (text := note(label))]
    line = '=' * 70
    say(f'\n{line}\nEXAMPLE {n} of {total}:  {c["id"]}   ({c["category"]})\n{line}')
    say('\nQUESTION:\n' + c['question'])
    say('\nANSWER:\n' + c['answer'])
    say(f'\n--- YOUR CHECK ---\nOpen this page (Cmd+click it):\n  {record["url"] if record else "(source not found)"}')
    if record and record['source'] == 'mitre_attack':
        say(f'Pinned release: {record["revision"]}\nCopyright: {attack_notice_of(record)["copyright"]}  '
            f'(license LicenseRef-MITRE-ATTACK, full text in the review sheet)')
    if record and record['source'] == 'supabase_docs':
        say(f'Pinned source: {record["payload"]["path"]} at {record["revision"]}\nCopyright: {supabase_notice_of(record)["copyright"]}  '
            f'(license Apache-2.0, full text in the review sheet)')
    say('Press Cmd+F on that page and find these sentences:')
    for i in spots:
        if 1 <= i <= len(c['facts']):
            say(f'  Claim {i}: {c["facts"][i - 1]["claim"]}\n     find: "{c["facts"][i - 1]["quote"]}"')
    if pre:
        say("\nClaude's notes (only a suggestion, you decide):")
        for short, text in pre:
            say(f'  {short}: {text}')
    if fails:
        say('\nMechanical checks FAILED, so this one cannot be approved: ' + '; '.join(fails))
    nums = '12345'
    while True:
        d = ask('\nYour decision? Type  approve / reject / fix / skip / quit  > ').strip().lower()
        if d in ('quit', 'q'):
            return 'quit'
        if d in ('skip', 's'):
            return None
        if d in ('approve', 'a'):
            if fails:
                say('This one failed the mechanical checks. Type fix or reject.')
                continue
            found = ask('Did YOU open the page and find both sentences?  yes / no  > ').strip().lower()
            if found not in ('yes', 'y'):
                say('Then do not approve it yet. Type fix (Claude looks at it again), reject, or skip.')
                continue
            scores = {k: _ask_until(ask, say, f'{k} (how {hint}), a number 1-5  > ',
                                    lambda v: len(v) == 1 and v in nums, 'Type one number from 1 to 5.')
                      for k, hint in [('ACCURACY', 'correct is it'), ('EVIDENCE', 'well do the quotes back it'),
                                      ('CLARITY', 'clear is it')]}
            if min(int(v) for v in scores.values()) < 4:
                say('Approval needs 4 or more on all three. Type fix or reject instead.')
                continue
            notes = _ask_until(ask, say, 'NOTES: in your own words, what did you check?  > ',
                               lambda v: len(v) >= 20, 'Write a bit more (20+ characters), e.g. which claims you found.')
            return {'DECISION': 'approve', **scores, 'NOTES': notes}
        if d in ('reject', 'r'):
            notes = _ask_until(ask, say, 'NOTES: why do you reject it?  > ',
                               lambda v: len(v) >= 20, 'Write a bit more (20+ characters).')
            return {'DECISION': 'reject', 'NOTES': notes}
        if d in ('fix', 'f'):
            notes = _ask_until(ask, say, 'NOTES: what should Claude change?  > ',
                               lambda v: len(v) >= 20, 'Write a bit more (20+ characters).')
            return {'DECISION': 'fix', 'NOTES': notes}
        say('Please type one of: approve, reject, fix, skip, quit.')


def apply_sheet(results, sheet, reviewer, by_sha):
    """Copy the decisions typed in the sheet into briefs/reviews/rejected. Prints a summary."""
    decisions = parse_sheet(sheet.read_text())
    used_ids = existing_state(by_sha)[0]
    done = [r[0]['id'] for r in results if r[0].get('id') in used_ids]
    if done:
        print('Already applied earlier (skipped): ' + ', '.join(done))
    todo = [r for r in results if r[0].get('id') not in used_ids]
    approved, rejected, pending = plan_apply(todo, decisions, reviewer, date.today().isoformat())
    append_jsonl(DATA / 'briefs.jsonl', [b for b, _ in approved])
    append_jsonl(DATA / 'reviews.jsonl', [r for _, r in approved])
    append_jsonl(DATA / 'candidates' / 'rejected.jsonl', rejected)
    print(json.dumps({'approved_added': [b['id'] for b, _ in approved], 'rejected_logged': [r['id'] for r in rejected],
                      'still_pending': [f'{i} ({why})' for i, why in pending]}, indent=2))
    if approved:
        print('Next: python scripts/candidates.py rebuild')


def interactive_review(results, sheet, reviewer, by_sha):
    """Ask the reviewer about each undecided example, save each answer in the sheet, then apply."""
    used_ids = existing_state(by_sha)[0]
    decided = parse_sheet(sheet.read_text())
    todo = [r for r in results if r[0]['id'] not in used_ids and not decided.get(r[0]['id'], {}).get('DECISION')]
    print(f'{len(todo)} example(s) wait for your decision in {sheet.name}.')
    print('Close the sheet in VS Code first if it has unsaved changes. Type quit any time; answers so far are kept.')
    for n, (c, fails, flags, record) in enumerate(todo, 1):
        block = sheet_blocks(sheet.read_text()).get(c['id'], '')
        try:
            fields = review_one(n, len(todo), c, fails, record, block)
        except (KeyboardInterrupt, EOFError):
            print('\nStopped.')
            break
        if fields == 'quit':
            break
        if fields is None:
            print('Skipped: it stays pending.')
            continue
        sheet.write_text(fill_box(sheet.read_text(), c['id'], fields))
        print(f'Saved your {fields["DECISION"]} for {c["id"]} in {sheet.name}.')
    print('\nCopying your saved decisions into the data files...')
    apply_sheet(results, sheet, reviewer, by_sha)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='mode', required=True)
    for name in ['check', 'apply', 'review']:
        s = sub.add_parser(name)
        s.add_argument('--candidates', required=True, type=Path)
        s.add_argument('--records', nargs='*', type=Path, default=None, help='default: every data/raw/*/records.jsonl')
        s.add_argument('--sheet', type=Path, help='default: <candidates>_review.md')
        if name != 'check':
            s.add_argument('--reviewer', required=True, help='your real name')
    sub.add_parser('rebuild')
    args = p.parse_args()

    if args.mode == 'rebuild':
        stamp = datetime.now().strftime('%Y%m%d-%H%M%S')
        drafts, reviewed = DATA / 'build' / f'drafts_{stamp}.jsonl', DATA / 'build' / f'reviewed_{stamp}.jsonl'
        drafts.parent.mkdir(parents=True, exist_ok=True)
        records = [str(f) for f in all_record_files()]
        py, scripts = sys.executable, ROOT / 'scripts'
        subprocess.run([py, str(scripts / 'curate.py'), 'from-briefs', '--briefs', str(DATA / 'briefs.jsonl'),
                        '--records', *records, '--out', str(drafts)], check=True)
        subprocess.run([py, str(scripts / 'curate.py'), 'review', '--drafts', str(drafts),
                        '--reviews', str(DATA / 'reviews.jsonl'), '--out', str(reviewed)], check=True)
        rows, dropped = drop_superseded(read_jsonl(reviewed), read_jsonl(DATA / 'reviews.jsonl'))
        if dropped:
            write_jsonl(reviewed, rows)
        ok = sum(r['quality']['review_status'] == 'approved' for r in rows)
        print(json.dumps({'reviewed_file': str(reviewed.relative_to(ROOT)), 'approved': ok, 'total': len(rows),
                          'superseded_dropped': dropped}))
        return

    candidates = read_jsonl(args.candidates)
    by_sha, by_ref = load_records(args.records or all_record_files())
    results = run_checks(candidates, by_sha, by_ref)
    sheet = args.sheet or args.candidates.with_name(args.candidates.stem + '_review.md')

    if args.mode == 'check':
        if sheet.exists():
            raise SystemExit(f'{sheet} already exists (it may hold your review). Delete it or pass --sheet.')
        write_sheet(results, sheet, args.candidates.name)
        for c, fails, flags, _ in results:
            status = 'FAIL' if fails else ('FLAG' if flags else 'OK  ')
            print(f'{status}  {c.get("id")}  ' + '; '.join(fails + flags))
        print(json.dumps({'candidates': len(results), 'fail': sum(bool(r[1]) for r in results),
                          'flag': sum(bool(r[2]) and not r[1] for r in results),
                          'flag_messages': sum(len(r[2]) for r in results), 'sheet': str(sheet)}))
        return

    if args.mode == 'review':
        return interactive_review(results, sheet, args.reviewer, by_sha)
    apply_sheet(results, sheet, args.reviewer, by_sha)


if __name__ == '__main__':
    main()
