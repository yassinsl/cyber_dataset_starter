"""Validate a frozen release against the run that trained on it. CPU only, no model download.

Checks (every row, every split):
  masking      assistant-only labels: the supervised text equals exactly the assistant turns plus their
               end-of-turn token; no system or user text is supervised; nothing is cut by max_length
  tokens       eos/pad tokens, the chat-template hash recorded by train.py, the largest row vs max_length
  duplicates   exact and near-duplicate questions/answers across all rows (word 5-gram Jaccard)
  leakage      leakage keys and source documents never shared between splits; held-out questions and
               frozen benchmarks never share a document or a near-identical question with any split
  reproduce    data hashes and config match the run's manifest and resolved config; script hashes
  preserve     sha256 of every file of the original run results (writes SHA256SUMS once, then verifies)

Needs: pip install -r requirements-check.txt  (transformers for the tokenizer; no torch)
Example:
  python scripts/validate_training_data.py --release data/releases/v1 --run results/pilot_v0.1/runs/pilot-seed42 \
      --config configs/qwen_1_5b_qlora_pilot.json --results results/pilot_v0.1 \
      --questions data/heldout_questions.jsonl data/heldout_paired.jsonl --benchmarks data/frozen_benchmarks.jsonl \
      --out results/phase1_validation
"""
import argparse
import hashlib
import itertools
import json
import re
from pathlib import Path
import sys
from common import read_jsonl, sha
from preprocess import validate, shingles, similarity
from tokenize_data import encode

NEAR_Q, NEAR_A = 0.5, 0.5
SPLITS = ['train', 'validation', 'test']


def file_sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def norm(text):
    return re.sub(r'\s+', ' ', text.lower()).strip()


def last_user(row):
    return next(m['content'] for m in reversed(row['messages']) if m['role'] == 'user')


def answers(row):
    return ' '.join(m['content'] for m in row['messages'] if m['role'] == 'assistant')


def documents(row):
    return {k for k in row['leakage_keys'] if k.startswith('document:')} | {p['url'] for p in row.get('provenance', [])}


def check_masking(row, tok, max_length):
    """Return (problems, info) for one row."""
    problems = []
    enc = encode(row, tok, max_length)
    ids, labels = enc['input_ids'], enc['labels']
    end_id = tok.convert_tokens_to_ids('<|im_end|>')
    spans, cur = [], []
    for token, label in zip(ids, labels):
        if label != -100:
            cur.append(token)
        elif cur:
            spans.append(cur)
            cur = []
    if cur:
        spans.append(cur)
    turns = [m for m in row['messages'] if m['role'] == 'assistant']
    if len(spans) != len(turns):
        problems.append(f'{len(spans)} supervised spans for {len(turns)} assistant turns')
    for span, turn in zip(spans, turns):
        text = tok.decode(span)
        if end_id not in span:
            problems.append('assistant span has no <|im_end|> token')
        if text.rstrip('\n') != turn['content'] + '<|im_end|>':
            problems.append('supervised text differs from the assistant turn + <|im_end|>')
        if '<|im_start|>' in text:
            problems.append('a turn header is supervised')
    supervised = tok.decode([t for t, l in zip(ids, labels) if l != -100])
    for m in row['messages']:
        if m['role'] in ('system', 'user') and len(m['content']) > 40 and m['content'][:40] in supervised:
            problems.append(f'{m["role"]} text is supervised')
    return problems, {'tokens': len(ids), 'supervised_tokens': sum(l != -100 for l in labels)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--release', type=Path, required=True)
    p.add_argument('--run', type=Path, required=True)
    p.add_argument('--config', type=Path, required=True)
    p.add_argument('--results', type=Path, help='folder of the original run results to checksum')
    p.add_argument('--questions', type=Path, nargs='*', default=[])
    p.add_argument('--benchmarks', type=Path)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    from transformers import AutoTokenizer
    fails, warns, report = [], [], {}

    # tokens and template
    tok = AutoTokenizer.from_pretrained(str(args.run / 'adapter'))
    manifest = json.loads((args.run / 'manifest.json').read_text())
    resolved = json.loads((args.run / 'resolved_config.json').read_text())
    tmpl = sha(tok.chat_template)
    report['tokens'] = {'eos_token': tok.eos_token, 'pad_token': tok.pad_token, 'im_end_id': tok.convert_tokens_to_ids('<|im_end|>'),
                        'chat_template_sha256': tmpl, 'matches_run_manifest': tmpl == manifest['chat_template_sha256']}
    if tmpl != manifest['chat_template_sha256']:
        fails.append('chat template differs from the one recorded by train.py')
    if tok.eos_token != '<|im_end|>':
        warns.append(f'eos token is {tok.eos_token!r}, not <|im_end|>')

    # rows, schema and masking
    rows = {s: read_jsonl(args.release / f'{s}.jsonl') for s in SPLITS}
    masking = []
    for split, items in rows.items():
        for row in items:
            try:
                validate(row, release=True)
                problems, info = check_masking(row, tok, resolved['max_length'])
            except ValueError as exc:
                problems, info = [f'encode/validate failed: {exc}'], {}
            masking.append({'id': row['id'], 'split': split, **info, 'problems': problems})
            fails += [f'{row["id"]}: {x}' for x in problems]
    longest = max(m.get('tokens', 0) for m in masking)
    report['masking'] = {'rows_checked': len(masking), 'rows_with_problems': sum(bool(m['problems']) for m in masking),
                         'longest_row_tokens': longest, 'max_length': resolved['max_length'],
                         'multi_turn_rows': sum(sum(x['role'] == 'user' for x in r['messages']) > 1 for s in rows.values() for r in s),
                         'tool_rows': sum(bool(r.get('tools')) for s in rows.values() for r in s), 'rows': masking}

    # duplicates and leakage
    flat = [(s, r) for s in SPLITS for r in rows[s]]
    ids = [r['id'] for _, r in flat]
    if len(set(ids)) != len(ids):
        fails.append('duplicate ids across splits')
    near = []
    for (s1, a), (s2, b) in itertools.combinations(flat, 2):
        qa, qb = norm(last_user(a)), norm(last_user(b))
        if qa == qb or norm(answers(a)) == norm(answers(b)):
            fails.append(f'exact duplicate: {a["id"]} / {b["id"]}')
        q = similarity(shingles(qa), shingles(qb))
        ans = similarity(shingles(norm(answers(a))), shingles(norm(answers(b))))
        if q >= NEAR_Q or ans >= NEAR_A:
            near.append({'a': a['id'], 'b': b['id'], 'question_sim': round(q, 3), 'answer_sim': round(ans, 3)})
    max_q = max((similarity(shingles(norm(last_user(a))), shingles(norm(last_user(b)))) for (_, a), (_, b) in itertools.combinations(flat, 2)), default=0)
    key_splits, doc_splits = {}, {}
    for s, r in flat:
        for k in r['leakage_keys']:
            key_splits.setdefault(k, set()).add(s)
        for d in documents(r):
            doc_splits.setdefault(d, set()).add(s)
    shared_keys = {k: sorted(v) for k, v in key_splits.items() if len(v) > 1}
    shared_docs = {k: sorted(v) for k, v in doc_splits.items() if len(v) > 1}
    if shared_keys or shared_docs:
        fails.append(f'leakage: {len(shared_keys)} keys and {len(shared_docs)} documents shared between splits')
    held = []
    for path in args.questions + ([args.benchmarks] if args.benchmarks else []):
        for q in read_jsonl(path):
            text = q.get('question') or last_user(q)
            qk = set(q.get('leakage_keys', []))
            for s, r in flat:
                overlap = qk & set(r['leakage_keys'])
                sim = similarity(shingles(norm(text)), shingles(norm(last_user(r))))
                if overlap or sim >= NEAR_Q:
                    held.append({'question': q['id'], 'file': path.name, 'row': r['id'], 'split': s,
                                 'shared_keys': sorted(overlap), 'question_sim': round(sim, 3)})
    if held:
        fails.append(f'{len(held)} held-out/benchmark questions overlap a release row')
    report['duplicates_and_leakage'] = {'near_duplicates': near, 'max_question_similarity': round(max_q, 3),
                                        'keys_shared_between_splits': shared_keys, 'documents_shared_between_splits': shared_docs,
                                        'heldout_or_benchmark_overlaps': held,
                                        'thresholds': {'question': NEAR_Q, 'answer': NEAR_A}}
    if near:
        warns.append(f'{len(near)} near-duplicate pairs (inspect: same split group is fine, across splits is not)')

    # reproducibility
    cfg = json.loads(args.config.read_text())
    diff = {k: [cfg.get(k), resolved.get(k)] for k in set(cfg) | set(resolved) if cfg.get(k) != resolved.get(k)}
    data_ok = {s: file_sha(args.release / f'{s}.jsonl') == manifest['data_sha256'][s] for s in ['train', 'validation']}
    if not all(data_ok.values()):
        fails.append(f'release data differs from what the run trained on: {data_ok}')
    if set(diff) - {'revision'}:
        fails.append(f'config differs from the run beyond the revision: {sorted(set(diff) - {"revision"})}')
    if cfg.get('revision') in (None, ''):
        warns.append('config does not pin the model revision; the run resolved ' + str(resolved.get('revision')))
    root = Path(__file__).resolve().parent
    report['reproducibility'] = {'data_sha256_matches_manifest': data_ok, 'config_vs_resolved_diff': diff,
                                 'model': resolved['model'], 'resolved_revision': resolved.get('revision'),
                                 'seed': resolved.get('seed'), 'environment_freeze_present': (args.run / 'environment.txt').exists(),
                                 'script_sha256': {n: file_sha(root / n) for n in ['train.py', 'tokenize_data.py', 'preprocess.py', 'kaggle_compare.py']}}

    # preserve the original results
    if args.results:
        sums_path = args.results / 'SHA256SUMS'
        files = sorted(f for f in args.results.rglob('*') if f.is_file() and f.name not in ('SHA256SUMS', 'AUDIT.md'))  # the audit log is append-only by design
        current = {str(f.relative_to(args.results)): file_sha(f) for f in files}
        if sums_path.exists():
            saved = dict(line.split('  ', 1)[::-1] for line in sums_path.read_text().splitlines() if line)
            changed = sorted(k for k in saved if current.get(k) != saved[k])
            added = sorted(set(current) - set(saved))
            report['preserve'] = {'verified_files': len(saved), 'changed_or_missing': changed, 'new_files': added}
            if changed:
                warns.append(f'{len(changed)} results files changed since SHA256SUMS was written: {changed}')
        else:
            sums_path.write_text(''.join(f'{h}  {k}\n' for k, h in current.items()))
            report['preserve'] = {'written': str(sums_path), 'files': len(current)}

    report['fails'], report['warnings'] = fails, warns
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / 'training_infra.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    summary = {k: report[k] for k in ['tokens']} | {
        'masking': {k: v for k, v in report['masking'].items() if k != 'rows'},
        'near_duplicates': len(near), 'max_question_similarity': round(max_q, 3),
        'keys_shared_between_splits': len(shared_keys), 'documents_shared_between_splits': len(shared_docs),
        'heldout_overlaps': len(held), 'reproducibility': {k: v for k, v in report['reproducibility'].items() if k != 'script_sha256'},
        'preserve': report.get('preserve'), 'fails': fails, 'warnings': warns}
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
