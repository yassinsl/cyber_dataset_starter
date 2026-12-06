"""Pin the two Twig documentation pages cited by safe twin 18 (cyber-twigraw-002-safe), revision r2 (Claude, 2026-12-06).

Why: Yassin's revision request of 2026-12-06 for row 18: "Cite Twig's nl2br documentation for the deciding claim" and
"Distinguish rendering the original comment with `raw` from appending `raw` after text has already been escaped", with links
to https://twig.symfony.com/doc/3.x/filters/nl2br.html and https://twig.symfony.com/doc/3.x/filters/raw.html.

Those web pages are built from doc/filters/nl2br.rst and doc/filters/raw.rst in twigphp/Twig, branch 3.x (each page's
"Edit it" link points there). This script pins both files and the repository LICENSE at one commit, so the quotes can be
checked against fixed bytes. The pages say "Twig documentation is licensed under the new BSD license"; the LICENSE file is
BSD-3-Clause.

Writes data/raw/twig_docs_<commit8>/ (refuses to overwrite): raw/ (the three files as downloaded), download_manifest.jsonl,
pin_record.json and records.jsonl (the project's source-record format, see scripts/collect.py `record`).
Downloads only the three URLs below. Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/twin_pin_twig.py
"""
import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, 'scripts')
from common import sha  # the project's canonical payload hash

COMMIT = '7d57e522ddebefa3e49d356a8a51c39edef98e93'  # head of twigphp/Twig branch 3.x on 2026-12-06 (gh api), dated 2026-12-05
REPO = 'https://github.com/twigphp/Twig'
FILES = {'doc/filters/nl2br.rst': 'https://twig.symfony.com/doc/3.x/filters/nl2br.html',
         'doc/filters/raw.rst': 'https://twig.symfony.com/doc/3.x/filters/raw.html',
         'LICENSE': None}
OUT = Path('data/raw') / f'twig_docs_{COMMIT[:8]}'
COPYRIGHT = 'Copyright (c) 2009-present by the Twig Team.'


def now():
    return datetime.now(timezone.utc).isoformat()


def main():
    if OUT.exists():
        raise SystemExit(f'{OUT} exists; pins are never overwritten')
    (OUT / 'raw' / 'doc' / 'filters').mkdir(parents=True)
    got, manifest = {}, []
    for path in FILES:
        url = f'https://raw.githubusercontent.com/twigphp/Twig/{COMMIT}/{path}'
        with urllib.request.urlopen(url, timeout=30) as r:
            body = r.read()
        (OUT / 'raw' / path).write_bytes(body)
        got[path] = body
        manifest.append({'bytes': len(body), 'retrieved_at': now(), 'sha256': hashlib.sha256(body).hexdigest(), 'url': url})
    license_text = got['LICENSE'].decode()
    if COPYRIGHT not in license_text or 'Redistribution and use in source and binary forms' not in license_text:
        raise SystemExit('LICENSE is not the expected BSD-3-Clause text; review it by hand')
    notice = {'copyright': COPYRIGHT, 'license': 'BSD-3-Clause', 'license_text': license_text,
              'license_url': f'{REPO}/blob/{COMMIT}/LICENSE', 'license_sha256': hashlib.sha256(got['LICENSE']).hexdigest(),
              'docs_license_statement': 'Twig documentation is licensed under the new BSD license.'}
    records = []
    for path, page in FILES.items():
        if page is None:
            continue
        text = got[path].decode()
        payload = {'text': text, 'path': path, 'page_url': page, 'page_sha256': hashlib.sha256(got[path]).hexdigest(),
                   'title': f'Twig documentation, filter "{Path(path).stem}" (3.x)', 'notice': notice}
        records.append({'source': 'twig_docs', 'source_record_id': path, 'url': f'{REPO}/blob/{COMMIT}/{path}',
                        'revision': COMMIT, 'retrieved_at': now(), 'content_sha256': sha(payload),
                        'license_declared': 'BSD-3-Clause', 'license_status': 'pending_review', 'purpose': 'reference',
                        'leakage_keys': [f'document:twig/{path}'], 'payload': payload, 'human_review': 'pending'})
    with open(OUT / 'download_manifest.jsonl', 'w') as f:
        for m in manifest:
            f.write(json.dumps(m) + '\n')
    with open(OUT / 'records.jsonl', 'w') as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    (OUT / 'pin_record.json').write_text(json.dumps({
        'pinned_by': 'Claude', 'date': '2026-12-06',
        'approval': 'Yassin, revision request of 2026-12-06, row 18: "Cite Twig\'s nl2br documentation for the deciding claim." '
                    '(links to the nl2br and raw pages)',
        'why': 'evidence quotes for safe twin cyber-twigraw-002-safe, revision r2 (data/candidates/safe_twins_2026-12-05_r2.jsonl)',
        'use': 'training-example evidence, pending Yassin\'s review; not in any release',
        'licence': 'BSD-3-Clause (LICENSE at the pinned commit); the pages state "Twig documentation is licensed under the new BSD license."',
        'commit': COMMIT, 'files': manifest}, indent=2) + '\n')
    for m in manifest:
        print(f'{m["url"].split(COMMIT + "/")[1]:24} {m["bytes"]:6} bytes  sha256 {m["sha256"][:12]}')
    print(f'wrote {OUT}: {len(records)} records')


if __name__ == '__main__':
    main()
