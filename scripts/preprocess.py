"""Validate, quarantine, deduplicate and split. Python 3.11+, standard library.

Regex screening and lexical similarity are triage, not proofs of privacy or truth.
The release command requires a separately reviewed record and license decision.
"""
import argparse
import collections
import ipaddress
import json
import re
from pathlib import Path
from common import CATEGORIES, canonical, sha, write_jsonl, read_jsonl

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_SOURCES = {'secqa', 'primevul_test', 'cybersecurityeval', 'deepset_test'}
PATTERNS = {
    'private_key': r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
    'provider_key': r'\b(?:AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{24,})\b',
    'jwt': r'\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b',
    'email': r'\b[A-Za-z0-9._%+-]+@(?!(?:example\.(?:com|org|net))\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',
    'phone': r'(?<!\w)\+[1-9][0-9 ()-]{8,18}[0-9](?!\w)',
    'credential_assignment': r'''(?i)\b(?:api_key|password|access_token|client_secret)\s*[:=]\s*["'](?!<REDACTED>)[A-Za-z0-9_+/=-]{12,}["']''',
}
DOC_NETS = [ipaddress.ip_network(x) for x in ['192.0.2.0/24', '198.51.100.0/24', '203.0.113.0/24', '127.0.0.0/8']]

def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield str(key)
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)

def pii_flags(row):
    # Scan the real string values, not JSON text: in JSON a newline is the two
    # characters "\n", so a Python decorator line "@app.get" became "n@app.get"
    # and looked like an email address.
    text = '\n'.join(_strings(row))
    flags = [name for name, pat in PATTERNS.items() if re.search(pat, text)]
    for addr in re.findall(r'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])', text):
        try:
            ip = ipaddress.ip_address(addr)
            if str(ip) != '0.0.0.0' and not any(ip in net for net in DOC_NETS):
                flags.append('non_example_ipv4')
        except ValueError:
            pass
    return sorted(set(flags))

def validate_schema(value, schema, root=None, path='$'):
    """Subset used by schema.json; fail closed on unsupported schema keywords."""
    root = schema if root is None else root
    supported = {'$schema', '$id', '$defs', '$ref', 'title', 'description', 'type', 'enum',
                 'const', 'required', 'properties', 'additionalProperties', 'items',
                 'minItems', 'minLength', 'minimum', 'maximum', 'pattern'}
    if set(schema) - supported:
        raise ValueError('unsupported schema keyword')
    if '$ref' in schema:
        target = root
        for part in schema['$ref'].removeprefix('#/').split('/'):
            target = target[part]
        return validate_schema(value, target, root, path)
    types = {'object': lambda x: isinstance(x, dict), 'array': lambda x: isinstance(x, list),
             'string': lambda x: isinstance(x, str), 'null': lambda x: x is None,
             'boolean': lambda x: isinstance(x, bool),
             'number': lambda x: type(x) in (int, float), 'integer': lambda x: type(x) is int}
    kinds = schema.get('type', list(types))
    kinds = [kinds] if isinstance(kinds, str) else kinds
    if not any(types[k](value) for k in kinds):
        raise ValueError(path + ': type')
    if 'enum' in schema and value not in schema['enum']:
        raise ValueError(path + ': enum')
    if 'const' in schema and value != schema['const']:
        raise ValueError(path + ': const')
    if isinstance(value, dict):
        if any(key not in value for key in schema.get('required', [])):
            raise ValueError(path + ': missing field')
        props = schema.get('properties', {})
        if schema.get('additionalProperties') is False and set(value) - set(props):
            raise ValueError(path + ': unexpected field')
        for key in value.keys() & props.keys():
            validate_schema(value[key], props[key], root, path + '.' + key)
    if isinstance(value, list):
        if len(value) < schema.get('minItems', 0):
            raise ValueError(path + ': too few items')
        for i, item in enumerate(value):
            if 'items' in schema:
                validate_schema(item, schema['items'], root, path + f'[{i}]')
    if isinstance(value, str):
        if len(value) < schema.get('minLength', 0) or ('pattern' in schema and not re.search(schema['pattern'], value)):
            raise ValueError(path + ': invalid string')
    if type(value) in (int, float):
        if not float('-inf') < value < float('inf') or value < schema.get('minimum', float('-inf')) or value > schema.get('maximum', float('inf')):
            raise ValueError(path + ': invalid number')

def validate(row, release=False):
    validate_schema(row, json.loads((ROOT / 'schema.json').read_text()))
    msgs = row['messages']
    if msgs[0]['role'] != 'system' or msgs[-1]['role'] != 'assistant' or not any(m['role'] == 'user' for m in msgs):
        raise ValueError('conversation endpoints')
    definitions = {t['function']['name']: t['function']['parameters'] for t in row['tools']}
    if len(definitions) != len(row['tools']):
        raise ValueError('duplicate tool definition')
    pending, used, expect = {}, set(), 'user'
    for msg in msgs[1:]:
        role = msg['role']
        if role == 'system' or role != expect:
            raise ValueError('conversation order')
        if msg.get('tool_calls') and role != 'assistant':
            raise ValueError('non-assistant tool call')
        if role == 'user':
            expect = 'assistant'
        elif role == 'assistant':
            for call in msg.get('tool_calls', []):
                name, args, cid = call['function']['name'], call['function']['arguments'], call['id']
                if cid in used or name not in definitions:
                    raise ValueError('unknown tool or duplicate call id')
                validate_schema(args, definitions[name])
                pending[cid] = name
                used.add(cid)
            expect = 'tool' if pending else 'user'
            if not msg.get('content') and not msg.get('tool_calls'):
                raise ValueError('empty assistant message')
        elif role == 'tool':
            cid = msg.get('tool_call_id')
            if cid not in pending or msg.get('name') != pending[cid]:
                raise ValueError('unmatched tool result')
            pending.pop(cid)
            expect = 'tool' if pending else 'assistant'
    if pending:
        raise ValueError('incomplete tool trace')
    if row['tools'] and row['lab']['environment'] != 'isolated_fixture':
        raise ValueError('tool traces require an isolated fixture')
    if len(' '.join(m.get('content') or '' for m in msgs if m['role'] == 'assistant').split()) < 20:
        raise ValueError('insufficient explanation')
    flags = pii_flags(row)
    if flags:
        raise ValueError('sensitive_data:' + ','.join(flags))
    # CVE names in answers must also occur in the prompt/tool evidence or explicit verified facts.
    evidence = canonical([m for m in msgs if m['role'] in {'user', 'tool'}]) + canonical(row['verified_facts'])
    answers = canonical([m for m in msgs if m['role'] == 'assistant'])
    if set(re.findall(r'CVE-\d{4}-\d{4,}', answers)) - set(re.findall(r'CVE-\d{4}-\d{4,}', evidence)):
        raise ValueError('unsupported CVE identifier')
    if any(p['source_id'] in BENCHMARK_SOURCES or p['purpose'] == 'evaluation' for p in row['provenance']):
        raise ValueError('evaluation-only source')
    if release:
        q = row['quality']
        if q['review_status'] != 'approved' or not q['reviewer'] or not q['reviewed_at']:
            raise ValueError('human review pending')
        if row['licensing']['status'] != 'approved' or not row['licensing']['record_license']:
            raise ValueError('license review pending')
        if any(q[k] is None or q[k] < 4 for k in ['accuracy', 'evidence', 'clarity']):
            raise ValueError('quality scores below release threshold')
        if not q['notes'].strip() or not row['verified_facts']:
            raise ValueError('substantive review notes and evidence checks required')
        if any(p['revision'] is None or p['content_sha256'] is None for p in row['provenance']):
            raise ValueError('unpinned provenance')
        if row['lab']['environment'] == 'isolated_fixture' and not row['lab']['executed']:
            raise ValueError('lab trace has not been reproduced')

def normalized(row, roles):
    return re.sub(r'\s+', ' ', canonical([m for m in row['messages'] if m['role'] in roles])).strip()

def shingles(text, n=5):
    tokens = re.findall(r'\w+|[^\w\s]', text)
    return {tuple(tokens[i:i+n]) for i in range(max(1, len(tokens)-n+1))}

def similarity(a, b):
    return len(a & b) / len(a | b) if a | b else 1.0

def build(rows, benchmarks, seed=42):
    """Union leakage families BEFORE dropping duplicate rows; fixed input => fixed split."""
    rows = sorted(rows, key=lambda r: r['id'])
    if len({r['id'] for r in rows}) != len(rows):
        raise ValueError('duplicate record ids: resolve before building')
    parent = list(range(len(rows)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    def union(i, j):
        parent[find(j)] = find(i)
    keys, duplicates, rejected = {}, set(), []
    full = [normalized(r, {'user', 'assistant', 'tool'}) + canonical(r['tools']) for r in rows]
    prompts = [shingles(normalized(r, {'user', 'tool'}) + canonical(r['tools'])) for r in rows]
    answers = [shingles(normalized(r, {'assistant'})) for r in rows]
    seen_full = {}
    for i, row in enumerate(rows):
        for key in row['leakage_keys']:
            if key in keys:
                union(i, keys[key])
            keys[key] = i
        if full[i] in seen_full:
            j = seen_full[full[i]]
            union(i, j)
            duplicates.add(i)
        else:
            seen_full[full[i]] = i
        for j in range(i):
            p = similarity(prompts[i], prompts[j])
            a = similarity(answers[i], answers[j])
            if p >= .80 or (a >= .90 and len(answers[i]) >= 30):
                union(i, j)
            # Retain subtly different code/prompt pairs; only quarantine prose variants
            # with identical inputs. Inspect all quarantines before freezing a release.
            if prompts[i] == prompts[j] and a >= .93 and rows[i]['task_type'] not in {'code_review', 'patch_validation'}:
                duplicates.add(i)
    # Benchmarks have id, messages, tools, leakage_keys. Compare questions even if answers differ.
    contaminated = set()
    for b in benchmarks:
        bp = shingles(normalized(b, {'user', 'tool'}) + canonical(b.get('tools', [])))
        bk = set(b['leakage_keys'])
        for i, r in enumerate(rows):
            if bk.intersection(r['leakage_keys']) or similarity(bp, prompts[i]) >= .80:
                contaminated.add(find(i))
    groups = collections.defaultdict(list)
    for i, r in enumerate(rows):
        groups[find(i)].append((i, r))
    out = {s: [] for s in ['train', 'validation', 'test']}
    audit = []
    for members in groups.values():
        all_keys = sorted({k for _, r in members for k in r['leakage_keys']})
        group_id = sha(all_keys)
        bucket = int(sha([seed, group_id])[:8], 16) % 100
        split = 'train' if bucket < 80 else 'validation' if bucket < 90 else 'test'
        for i, row in members:
            why = 'benchmark_overlap' if find(i) in contaminated else ('duplicate' if i in duplicates else None)
            if why:
                rejected.append({'id': row['id'], 'reason': why, 'sha256': sha(row)})
            else:
                out[split].append(row)
            audit.append({'id': row['id'], 'group': group_id, 'split': None if why else split})
    return out, rejected, audit

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['audit', 'release'])
    ap.add_argument('--input', required=True, type=Path)
    ap.add_argument('--out', required=True, type=Path)
    ap.add_argument('--benchmarks', type=Path)
    args = ap.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        raise SystemExit('Use a fresh output directory; split artifacts are immutable.')
    args.out.mkdir(parents=True, exist_ok=True)
    valid, rejected = [], []
    with args.input.open(encoding='utf-8') as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line, parse_constant=lambda _: (_ for _ in ()).throw(ValueError('non-finite JSON')))
                validate(row, release=args.mode == 'release')
                valid.append(row)
            except (ValueError, TypeError, KeyError) as exc:
                # No raw text/PII in rejection reports.
                rejected.append({'line': line_no, 'sha256': sha(line.encode()), 'reason': str(exc)[:180]})
    benchmarks = read_jsonl(args.benchmarks) if args.benchmarks else []
    report = {'mode': args.mode, 'input_sha256': sha(args.input.read_bytes()),
              'valid': len(valid), 'benchmark_records_checked': len(benchmarks),
              'limitations': ['No semantic truth verifier', 'Regex PII screen is incomplete',
                              'Lexical dedup does not catch all paraphrases', 'Human review required']}
    if args.mode == 'release':
        if not benchmarks:
            raise SystemExit('Supply a nonempty frozen benchmark exclusion manifest for release.')
        splits, extra, audit = build(valid, benchmarks)
        rejected.extend(extra)
        for name, records in splits.items():
            write_jsonl(args.out / (name + '.jsonl'), records)
        write_jsonl(args.out / 'split_manifest.jsonl', audit)
        report['split_counts'] = {k: len(v) for k, v in splits.items()}
        report['training_ready'] = all(splits.values())
    else:
        write_jsonl(args.out / 'candidates.jsonl', valid)
        report['training_ready'] = False
    write_jsonl(args.out / 'rejections.jsonl', rejected)
    report['rejected'] = len(rejected)
    (args.out / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
