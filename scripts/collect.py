"""Collect versioned source records, NOT automatically approved training examples.

Fixed public endpoints only. HF uses datasets; other collectors use the stdlib.
No scraping of targets, malware execution, or automatic agent tool execution.
"""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import random
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from common import sha, write_jsonl

HF_ID = 'Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset'

class Fetcher:
    def __init__(self, out):
        self.out = out
        self.manifest = []
        self.last = {}
    def get(self, url, headers=None):
        host = urllib.parse.urlsplit(url).hostname
        delay = 6.5 if host == 'services.nvd.nist.gov' else 1.1
        time.sleep(max(0, delay - (time.monotonic() - self.last.get(host, 0))))
        req = urllib.request.Request(url, headers={'User-Agent': 'cyber-dataset-starter/1.0', **(headers or {})})
        for attempt in range(4):
            try:
                time.sleep(max(0, delay - (time.monotonic() - self.last.get(host, 0))))
                self.last[host] = time.monotonic()
                with urllib.request.urlopen(req, timeout=45) as response:
                    data = response.read(200_000_001)
                if len(data) > 200_000_000:
                    raise ValueError('response exceeds 200 MB limit')
                break
            except urllib.error.HTTPError as exc:
                if exc.code not in (429, 500, 502, 503, 504) or attempt == 3:
                    raise RuntimeError(f'HTTP {exc.code} from {host}; no credentials logged') from None
                # Long rate-limit waits stop rather than hammering the service.
                wait = exc.headers.get('Retry-After', '')
                wait = float(wait) if wait.isdigit() else 2 ** (attempt + 2)
                if wait > 60:
                    raise RuntimeError('Rate limited: retry later; cached bytes remain.') from None
                time.sleep(wait)
            except (TimeoutError, urllib.error.URLError, ConnectionError) as exc:
                # A stalled or dropped connection (large files such as the ATT&CK bundle) is retried, then stops.
                if attempt == 3:
                    raise RuntimeError(f'network error from {host} after 4 attempts ({type(exc).__name__}); no credentials logged') from None
                time.sleep(2 ** (attempt + 2))
        digest = sha(data)
        (self.out / 'raw' / digest).write_bytes(data)
        self.manifest.append({'url': url, 'sha256': digest, 'bytes': len(data), 'retrieved_at': now()})
        return data
    def json(self, url, headers=None):
        return json.loads(self.get(url, headers))

class SnapshotFetcher(Fetcher):
    """Replays the downloads of an earlier run (its download_manifest.jsonl and raw/ files) instead of the network.

    Every replayed file must still have the size and sha256 recorded in that manifest; a URL the snapshot does not
    hold stops the run. The new manifest names the snapshot, so the output says it was rebuilt, not re-downloaded."""
    def __init__(self, out, snapshot):
        super().__init__(out)
        self.snapshot = Path(snapshot)
        path = self.snapshot / 'download_manifest.jsonl'
        if not path.exists():
            raise RuntimeError(f'{path} not found: a snapshot needs the manifest of a finished run')
        self.index = {m['url']: m for m in (json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip())}
    def get(self, url, headers=None):
        m = self.index.get(url)
        if m is None:
            raise RuntimeError(f'{url} is not in the snapshot {self.snapshot}; collect from the network instead')
        data = (self.snapshot / 'raw' / m['sha256']).read_bytes()
        if len(data) != m['bytes'] or sha(data) != m['sha256']:
            raise RuntimeError(f'snapshot file for {url} no longer matches its recorded sha256; collect from the network instead')
        (self.out / 'raw' / m['sha256']).write_bytes(data)
        self.manifest.append({'url': url, 'sha256': m['sha256'], 'bytes': len(data), 'retrieved_at': m['retrieved_at'],
                              'replayed_from': str(self.snapshot), 'replayed_at': now()})
        return data


def now():
    return datetime.now(timezone.utc).isoformat()

def record(source, source_id, url, revision, payload, terms, keys, purpose='reference'):
    return {'source': source, 'source_record_id': source_id, 'url': url, 'revision': revision,
            'retrieved_at': now(), 'content_sha256': sha(payload), 'license_declared': terms,
            'license_status': 'pending_review', 'purpose': purpose, 'leakage_keys': sorted(set(keys)),
            'payload': payload, 'human_review': 'pending'}

def attack_records(bundle, revision):
    result = []
    for obj in bundle['objects']:
        if obj['type'] != 'attack-pattern' or obj.get('revoked') or obj.get('x_mitre_deprecated'):
            continue
        refs = [x for x in obj.get('external_references', []) if x.get('source_name') == 'mitre-attack']
        if not refs:
            continue
        rid = refs[0]['external_id']
        result.append(record('mitre_attack', rid, refs[0]['url'], revision, obj,
                             'LicenseRef-MITRE-ATTACK', ['attack:' + rid.split('.')[0]]))
    return result

ATTACK_REPO = 'mitre-attack/attack-stix-data'
ATTACK_TERMS_URL = 'https://attack.mitre.org/resources/legal-and-branding/terms-of-use/'


def attack_notice(license_text, license_url):
    """The copyright line and the license of the pinned release, word for word from its LICENSE.txt."""
    m = re.search(r'"(©[^"\n]+)"', license_text)
    if not m or 'royalty-free license' not in license_text:
        raise ValueError('ATT&CK LICENSE.txt changed: no copyright line or license grant found; review the terms by hand')
    return {'copyright': m.group(1), 'license_text': license_text, 'license_url': license_url,
            'license_sha256': sha(license_text.encode('utf-8')), 'terms_url': ATTACK_TERMS_URL}


def _attack_ref(obj):
    refs = [x for x in obj.get('external_references', []) if x.get('source_name') == 'mitre-attack' and x.get('external_id')]
    return (refs[0]['external_id'], refs[0].get('url')) if refs else (None, None)


def _live(obj):
    return obj is not None and not obj.get('revoked') and not obj.get('x_mitre_deprecated')


def attack_defense_records(bundle, revision, notice, version):
    """Defensive ATT&CK records: mitigations (course-of-action) and detection strategies with their linked analytics.

    Every record keeps its ATT&CK ID and link, the IDs and links of the linked techniques and analytics, the original
    STIX objects, and the release's copyright line and license (notice). Revoked or deprecated objects and
    relationships are skipped. payload['text'] joins the original description fields, so quotes can be checked word
    for word; the technique descriptions (adversary behavior) are not included, only their IDs, names and links."""
    objs = {o['id']: o for o in bundle['objects'] if 'id' in o}
    markings = {o['id']: (o.get('definition') or {}).get('statement') for o in bundle['objects'] if o.get('type') == 'marking-definition'}
    links = {'mitigates': {}, 'detects': {}}
    for rel in bundle['objects']:
        if rel.get('type') != 'relationship' or rel.get('relationship_type') not in links or not _live(rel):
            continue
        target = objs.get(rel['target_ref'])
        if target is None or target.get('type') != 'attack-pattern' or not _live(target):
            continue
        links[rel['relationship_type']].setdefault(rel['source_ref'], []).append((target, rel))

    def techniques(source_id, kind):
        out = []
        for target, rel in links[kind].get(source_id, []):
            tid, turl = _attack_ref(target)
            if tid:
                out.append({'id': tid, 'name': target.get('name'), 'url': turl,
                            'relationship_description': rel.get('description'), 'relationship_stix_id': rel['id']})
        return sorted(out, key=lambda x: x['id'])

    header = lambda kind, rid, name: f'ATT&CK {kind} {rid}: {name} (Enterprise, ATT&CK v{version})'
    rows = []
    for obj in bundle['objects']:
        if obj.get('type') not in ('course-of-action', 'x-mitre-detection-strategy') or not _live(obj):
            continue
        rid, url = _attack_ref(obj)
        if not rid:
            continue
        common_fields = {'attack_id': rid, 'name': obj.get('name'), 'url': url, 'attack_version': version,
                         'domain': 'enterprise-attack', 'stix_id': obj['id'], 'modified': obj.get('modified'),
                         'object_version': obj.get('x_mitre_version'), 'notice': notice,
                         'copyright_markings': [markings[m] for m in obj.get('object_marking_refs', []) if markings.get(m)]}
        if obj['type'] == 'course-of-action':
            techs = techniques(obj['id'], 'mitigates')
            text = [header('mitigation', rid, obj.get('name')), obj.get('description', '')]
            if techs:
                text.append('Techniques Addressed by Mitigation:')
                text += [f"- {t['id']} {t['name']}: {t['relationship_description'] or '(no description)'}" for t in techs]
            payload = {'text': '\n\n'.join(x for x in text if x), 'record_type': 'mitigation', **common_fields,
                       'techniques': techs, 'stix_object': obj}
        else:
            analytics = []
            for ref in obj.get('x_mitre_analytic_refs', []):
                a = objs.get(ref)
                aid, aurl = _attack_ref(a) if a else (None, None)
                if not _live(a) or not aid:
                    continue
                sources = [{'data_component_id': _attack_ref(objs.get(s.get('x_mitre_data_component_ref'), {}))[0],
                            'data_component': (objs.get(s.get('x_mitre_data_component_ref')) or {}).get('name'),
                            'name': s.get('name'), 'channel': s.get('channel')}
                           for s in a.get('x_mitre_log_source_references', [])]
                analytics.append({'id': aid, 'name': a.get('name'), 'url': aurl, 'platforms': a.get('x_mitre_platforms', []),
                                  'description': a.get('description'), 'log_sources': sources,
                                  'mutable_elements': a.get('x_mitre_mutable_elements', []), 'stix_object': a})
            techs = techniques(obj['id'], 'detects')
            text = [header('detection strategy', rid, obj.get('name')), obj.get('description', '')]
            # Labels and order follow the ATT&CK website, so a reviewer can find the same words on the page:
            # "Technique Detected: <name> | <ID>", log sources as "<data component> (<DC ID>) <name> <channel>".
            if techs:
                text.append('\n'.join(f"Technique Detected: {t['name']} | {t['id']}" for t in techs))
            for a in analytics:
                part = [f"Analytic {a['id']} ({', '.join(a['platforms']) or 'no platform listed'}): {a['description'] or ''}".strip()]
                if a['log_sources']:
                    part.append('Log Sources: ' + '; '.join(
                        ' '.join(x for x in (s['data_component'] or '', f"({s['data_component_id']})" if s['data_component_id'] else '',
                                             s['name'] or '', s['channel'] or '') if x)
                        for s in a['log_sources']))
                if a['mutable_elements']:
                    part.append('Mutable Elements: ' + '; '.join(f"{m.get('field')}: {m.get('description')}" for m in a['mutable_elements']))
                text.append('\n'.join(part))
            payload = {'text': '\n\n'.join(x for x in text if x), 'record_type': 'detection_strategy', **common_fields,
                       'techniques': techs, 'analytics': analytics,
                       'missing_analytic_refs': [r for r in obj.get('x_mitre_analytic_refs', [])
                                                 if not _live(objs.get(r)) or not _attack_ref(objs[r])[0]],
                       'stix_object': obj}
        rows.append(record('mitre_attack', rid, url, revision, payload, 'LicenseRef-MITRE-ATTACK', ['attack:' + rid]))
    return rows


SUPABASE_REPO = 'supabase/supabase'
SUPABASE_DOCS = 'apps/docs/content/guides/'
# Named guide pages (no random sampling). Approved by Yassin on 2026-12-02 as batch 6 sources (with the pinned commit).
SUPABASE_PAGES = ['database/postgres/row-level-security', 'database/postgres/testing-row-level-security', 'database/secure-data',
                  'database/postgres/column-level-security', 'api/securing-your-api', 'getting-started/api-keys',
                  'security/rotate-leaked-api-keys', 'security/production-checklist', 'storage/security/access-control',
                  'auth/auth-anonymous/access-control', 'auth/server-side/creating-a-client']


def supabase_notice(license_text, license_url, notice_files=None):
    """The pinned repository's Apache-2.0 license and copyright line, word for word, plus any NOTICE file (Apache 4(d))."""
    if 'Apache License' not in license_text or 'Version 2.0, January 2004' not in license_text or 'Copyright 2024 Supabase' not in license_text:
        raise ValueError('Supabase LICENSE changed: no Apache-2.0 text or no "Copyright 2024 Supabase" line; review the terms by hand')
    return {'copyright': 'Copyright 2024 Supabase', 'license': 'Apache-2.0', 'license_text': license_text, 'license_url': license_url,
            'license_sha256': sha(license_text.encode('utf-8')), 'notice_files': notice_files or {}}


def _frontmatter_title(text):
    m = re.search(r"(?m)^title:\s*['\"]?(.+?)['\"]?\s*$", text.split('\n---', 1)[0])
    return m.group(1) if m else None


def supabase_doc_records(pages, commit, notice):
    """One record per named guide page: exact repository path, pinned blob URL, commit, the page's own sha256, and the notice."""
    rows = []
    for slug, data in pages:
        path = SUPABASE_DOCS + slug + '.mdx'
        text = data.decode('utf-8')
        payload = {'text': text, 'title': _frontmatter_title(text), 'path': path, 'commit': commit,
                   'raw_url': f'https://raw.githubusercontent.com/{SUPABASE_REPO}/{commit}/{path}',
                   'docs_url': 'https://supabase.com/docs/guides/' + slug, 'page_sha256': sha(data), 'notice': notice}
        rows.append(record('supabase_docs', path, f'https://github.com/{SUPABASE_REPO}/blob/{commit}/{path}',
                           f'supabase/supabase commit {commit}', payload, 'Apache-2.0', ['document:' + path]))
    return rows


def advisory_records(items, revision):
    return [record('github_advisory', a['ghsa_id'], a['html_url'], revision, a, 'CC-BY-4.0',
                   ['ghsa:' + a['ghsa_id']] + ['cve:' + x['value'] for x in a.get('identifiers', []) if x['type'] == 'CVE'])
            for a in items if not a.get('withdrawn_at')]

def nvd_records(response, revision):
    result = []
    for wrapper in response['vulnerabilities']:
        c = wrapper['cve']
        if c.get('vulnStatus') == 'Rejected':
            continue
        result.append(record('nvd', c['id'], 'https://nvd.nist.gov/vuln/detail/' + c['id'], revision,
                             c, 'LicenseRef-NVD-and-CVE-Terms-review-required', ['cve:' + c['id']]))
    return result

def collect(args, fetch):
    rng = random.Random(args.seed)
    if args.source == 'attack':
        commit = fetch.json('https://api.github.com/repos/mitre-attack/attack-stix-data/commits/master')['sha']
        base = f'https://raw.githubusercontent.com/mitre-attack/attack-stix-data/{commit}/'
        fetch.get(base + 'LICENSE.txt')
        rows = attack_records(fetch.json(base + 'enterprise-attack/enterprise-attack.json'), commit)
        rng.shuffle(rows)
        return rows[:args.limit]
    if args.source == 'attack-defense':
        # A pinned ATT&CK release: the tag v<release> is resolved to its commit once, and every file is read at that commit.
        if not re.fullmatch(r'\d+\.\d+', args.release or ''):
            raise ValueError('attack-defense needs --release, e.g. 20.1 (an ATT&CK version listed in index.json)')
        tag = 'v' + args.release
        commit = fetch.json(f'https://api.github.com/repos/{ATTACK_REPO}/commits/{tag}')['sha']
        base = f'https://raw.githubusercontent.com/{ATTACK_REPO}/{commit}/'
        notice = attack_notice(fetch.get(base + 'LICENSE.txt').decode('utf-8'), base + 'LICENSE.txt')
        bundle = fetch.json(base + f'enterprise-attack/enterprise-attack-{args.release}.json')
        found = {o.get('x_mitre_version') for o in bundle['objects'] if o.get('type') == 'x-mitre-collection'}
        if found != {args.release}:
            raise ValueError(f'the bundle at {tag} declares ATT&CK version {sorted(found)}, not {args.release}')
        rows = attack_defense_records(bundle, f'ATT&CK v{args.release} (attack-stix-data tag {tag}, commit {commit})',
                                      notice, args.release)
        rng.shuffle(rows)
        return sorted(rows[:args.limit], key=lambda r: (r['payload']['record_type'], r['source_record_id']))
    if args.source == 'supabase-docs':
        # Pinned commit only: every file is read at that commit, and the commit must resolve to itself.
        commit = getattr(args, 'commit', None) or ''
        if not re.fullmatch(r'[0-9a-f]{40}', commit):
            raise ValueError('supabase-docs needs --commit, the full 40-character commit sha to pin')
        if fetch.json(f'https://api.github.com/repos/{SUPABASE_REPO}/commits/{commit}')['sha'] != commit:
            raise ValueError(f'commit {commit} does not resolve to itself in {SUPABASE_REPO}')
        base = f'https://raw.githubusercontent.com/{SUPABASE_REPO}/{commit}/'
        root = fetch.json(f'https://api.github.com/repos/{SUPABASE_REPO}/git/trees/{commit}')
        notices = {t['path']: fetch.get(base + t['path']).decode('utf-8') for t in root['tree']
                   if t['type'] == 'blob' and t['path'].upper().startswith('NOTICE')}
        notice = supabase_notice(fetch.get(base + 'LICENSE').decode('utf-8'), base + 'LICENSE', notices)
        pages = [(slug, fetch.get(base + SUPABASE_DOCS + slug + '.mdx')) for slug in SUPABASE_PAGES]
        return supabase_doc_records(pages, commit, notice)
    if args.source == 'github':
        fetch.get('https://raw.githubusercontent.com/github/advisory-database/main/LICENSE.md')
        rows = []
        for page in range(1, 21):
            url = 'https://api.github.com/advisories?' + urllib.parse.urlencode({'type': 'reviewed', 'per_page': 100, 'page': page})
            payload = fetch.json(url)
            rows += advisory_records(payload, 'snapshot-sha256:' + sha(payload))
            if len(rows) >= args.limit or not payload:
                break
        return rows[:args.limit]
    if args.source == 'nvd':
        # Query a bounded historical interval. Original API payload is retained unchanged.
        params = {'pubStartDate': args.start + 'T00:00:00.000', 'pubEndDate': args.end + 'T23:59:59.999',
                  'resultsPerPage': min(2000, args.limit), 'startIndex': 0}
        start = datetime.fromisoformat(args.start)
        end = datetime.fromisoformat(args.end)
        if not 0 <= (end-start).days <= 119:
            raise ValueError('Use a NVD interval of at most 120 calendar days')
        headers = {'apiKey': os.environ['NVD_API_KEY']} if os.environ.get('NVD_API_KEY') else {}
        rows = []
        while len(rows) < args.limit:
            payload = fetch.json('https://services.nvd.nist.gov/rest/json/cves/2.0?' + urllib.parse.urlencode(params), headers)
            rows += nvd_records(payload, 'snapshot-sha256:' + sha(payload))
            count = len(payload['vulnerabilities'])
            params['startIndex'] += count
            if count == 0 or params['startIndex'] >= payload['totalResults']:
                break
        return rows[:args.limit]
    if args.source == 'hf':
        from datasets import load_dataset
        info = fetch.json('https://huggingface.co/api/datasets/' + HF_ID)
        commit = info['sha']
        fetch.get(f'https://huggingface.co/datasets/{HF_ID}/resolve/{commit}/README.md')
        # The live viewer has a single train split despite the card's claimed 90/5/5.
        ds = load_dataset(HF_ID, revision=commit, split='train')
        ids = list(range(len(ds)))
        rng.shuffle(ids)
        rows = []
        for i in ids[:args.limit]:
            value = dict(ds[i])
            if not all(isinstance(value.get(k), str) for k in ['system', 'user', 'assistant']):
                raise ValueError('HF schema changed: expected system/user/assistant strings')
            rows.append(record('trendyol', str(i), 'https://huggingface.co/datasets/' + HF_ID,
                               commit, value, 'Apache-2.0 (publisher declaration; upstream review needed)',
                               ['hf:' + HF_ID + ':' + sha(value)], purpose='training_candidate'))
        return rows
    if args.source == 'owasp':
        repo = 'OWASP/CheatSheetSeries'
        commit = fetch.json(f'https://api.github.com/repos/{repo}/commits/master')['sha']
        base = f'https://raw.githubusercontent.com/{repo}/{commit}/'
        fetch.get(base + 'LICENSE.md')
        tree = fetch.json(f'https://api.github.com/repos/{repo}/git/trees/{commit}?recursive=1')
        if tree.get('truncated'):
            raise ValueError('Repository tree truncated; use a pinned local checkout')
        paths = sorted(t['path'] for t in tree['tree'] if t['path'].startswith('cheatsheets/') and t['path'].endswith('.md'))
        rng.shuffle(paths)
        return [record('owasp_cheatsheets', p, f'https://github.com/{repo}/blob/{commit}/{p}', commit,
                       {'text': fetch.get(base + p).decode('utf-8')}, 'CC-BY-SA-4.0', ['document:' + p])
                for p in paths[:args.limit]]
    raise ValueError('unknown collector')

def main():
    p = argparse.ArgumentParser()
    p.add_argument('source', choices=['hf', 'attack', 'attack-defense', 'github', 'nvd', 'owasp', 'supabase-docs'])
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--release', help='attack-defense: the pinned ATT&CK version, e.g. 20.1')
    p.add_argument('--commit', help='supabase-docs: the full commit sha of supabase/supabase to pin')
    p.add_argument('--from-snapshot', type=Path, help='rebuild from the hash-checked downloads of an earlier run folder '
                   '(its download_manifest.jsonl and raw/) instead of the network')
    p.add_argument('--limit', type=int, default=100)
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--start', default='2025-01-01')
    p.add_argument('--end', default='2025-01-31')
    args = p.parse_args()
    if not 1 <= args.limit <= 2000:
        p.error('limit must be 1..2000')
    if args.out.exists() and any(args.out.iterdir()):
        p.error('Use a fresh output directory to preserve previous snapshots')
    (args.out / 'raw').mkdir(parents=True, exist_ok=True)
    fetch = SnapshotFetcher(args.out, args.from_snapshot) if args.from_snapshot else Fetcher(args.out)
    try:
        rows = collect(args, fetch)
        write_jsonl(args.out / 'records.jsonl', rows)
        print(json.dumps({'source': args.source, 'collected': len(rows), 'requested': args.limit,
                          'training_examples_created': 0, 'needs_review': True}))
    finally:
        write_jsonl(args.out / 'download_manifest.jsonl', fetch.manifest)

if __name__ == '__main__':
    main()
