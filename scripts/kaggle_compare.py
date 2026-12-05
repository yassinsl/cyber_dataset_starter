"""Blind side-by-side: base Qwen vs base + LoRA adapter, on held-out questions (Kaggle GPU).

  run    loads the base model once (same 4-bit setup as training), answers every question
         with the adapter OFF (base) and ON (tuned) using ONE generation config (greedy, same
         token limit, same seed, same prompt), and writes:
           <out>/compare.md         blind sheet: answers labelled A/B in random order; answers that
                                    hit the token limit are marked; VERDICT_A/VERDICT_B boxes
           <out>/compare_key.json   which label is base/tuned, raw outputs, token counts,
                                    truncation per model (open AFTER scoring)
           <out>/run_manifest.json  the exact inference settings and versions (blind-safe)
         --dry-run skips the model (placeholder answers) to test the files on a Mac.
  tally  reads the WINNER (and VERDICT) lines you filled in compare.md and counts base / tuned / tie,
         verdict accuracy, paired-question consistency and truncation rates. Since 2026-11-21 (M1/M2,
         accepted by Yassin) it first checks that every expected label is human-confirmed in
         <out>/expected_labels_confirmed.json and stops BEFORE opening compare_key.json if any is
         missing or conflicting; explanatory questions use known-answer checks (known_answer_checks.json).
         Since 2026-11-24 (M3, accepted by Yassin) a question labeled "insufficient" is counted from the
         recorded position of each complete answer (insufficient_positions.json), not from its VERDICT line.
         Unblind lock (2026-11-24): it also stops before the key unless the latest "UNBLIND sign-off" entry
         in human_review.jsonl covers exactly the inputs it reads, unchanged (expected_labels.py). The lock
         detects changed or different inputs; it is not authentication (see expected_labels.py).

Question files may add: "pair_id", "variant" (original / reversed / secure) and
"expected_verdict" (insecure / secure / partial / insufficient). Pairs ask about the same
scenario with reversed wording (or a fixed version of the code), so a model that copies
verdict words instead of judging the scenario gets the pair wrong.

Example (Kaggle):
  !CUDA_VISIBLE_DEVICES=0 python scripts/kaggle_compare.py run --run /kaggle/working/runs/pilot-seed42 \
      --test data/releases/v1/test.jsonl --questions data/heldout_questions.jsonl --out /kaggle/working/compare
  !python scripts/kaggle_compare.py tally --out /kaggle/working/compare
"""
import argparse
import json
import random
import re
from pathlib import Path
from common import SYSTEM, read_jsonl, sha

KNOWN_ANSWER_SCOPE = ("narrow claim only: 'correct' means the answer says theft remains possible; it says nothing about the "
                      "answer's explanation or fixes, whose penalties stay in the scores (Yassin, human_review.jsonl entry 8)")


def prompt_items(test_path, question_paths):
    items = []
    if test_path:
        for row in read_jsonl(test_path):
            msgs = row['messages']
            last_user = max(i for i, m in enumerate(msgs) if m['role'] == 'user')
            reference = next((m['content'] for m in msgs[last_user + 1:]
                              if m['role'] == 'assistant' and m.get('content')), None)
            items.append({'id': row['id'], 'origin': 'test split', 'messages': msgs[:last_user + 1],
                          'tools': row.get('tools') or None, 'reference': reference})
    for path in question_paths:
        for row in read_jsonl(path):
            if 'question' in row:
                msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': row['question']}]
            else:
                last_user = max(i for i, m in enumerate(row['messages']) if m['role'] == 'user')
                msgs = row['messages'][:last_user + 1]
            items.append({'id': row['id'], 'origin': Path(path).name, 'messages': msgs,
                          'tools': row.get('tools') or None, 'reference': row.get('reference'),
                          'source_url': row.get('source_url'), 'pair_id': row.get('pair_id'),
                          'variant': row.get('variant'), 'expected_verdict': row.get('expected_verdict')})
    if len({i['id'] for i in items}) != len(items):
        raise SystemExit('Duplicate question ids across inputs')
    if not items:
        raise SystemExit('No questions: pass --test and/or --questions')
    return items


def load_model(run):
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
    from peft import PeftModel
    if not torch.cuda.is_available():
        raise SystemExit('No CUDA. Run on a Kaggle GPU notebook, or use --dry-run to test the files.')
    cfg = json.loads((run / 'resolved_config.json').read_text())
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    kwargs = {'torch_dtype': dtype, 'device_map': {'': 0}, 'revision': cfg['revision']}
    if cfg['quantization'] == 'nf4':
        kwargs['quantization_config'] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',
                                                           bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=dtype)
    base = AutoModelForCausalLM.from_pretrained(cfg['model'], **kwargs)
    tokenizer = AutoTokenizer.from_pretrained(str(run / 'adapter'))
    model = PeftModel.from_pretrained(base, str(run / 'adapter'))
    model.eval()
    return model, tokenizer, cfg, dtype


def generation_config(model, tokenizer, max_new_tokens):
    """One explicit, greedy config used for BOTH models (copied from the base model's defaults)."""
    import copy
    gen = copy.deepcopy(model.generation_config)
    gen.do_sample, gen.temperature, gen.top_p, gen.top_k = False, None, None, None
    gen.max_new_tokens = max_new_tokens
    gen.pad_token_id = tokenizer.pad_token_id if tokenizer.pad_token_id is not None else tokenizer.eos_token_id
    return gen


def stop_ids(tokenizer, gen):
    ids = gen.eos_token_id if isinstance(gen.eos_token_id, list) else [gen.eos_token_id]
    return {i for i in ids + [tokenizer.eos_token_id, tokenizer.convert_tokens_to_ids('<|im_end|>')] if i is not None}


def generate_all(model, tokenizer, items, gen, seed):
    import torch
    outputs, stops = [], stop_ids(tokenizer, gen)
    torch.manual_seed(seed)
    for n, item in enumerate(items, 1):
        extra = {'tools': item['tools']} if item.get('tools') else {}
        text = tokenizer.apply_chat_template(item['messages'], tokenize=False, add_generation_prompt=True, **extra)
        enc = tokenizer(text, return_tensors='pt', add_special_tokens=False).to(model.device)
        with torch.no_grad():
            out = model.generate(**enc, generation_config=gen)
        new = out[0, enc['input_ids'].shape[1]:].tolist()
        finished = bool(new) and new[-1] in stops
        outputs.append({'text': tokenizer.decode(new, skip_special_tokens=True).strip(), 'new_tokens': len(new),
                        'truncated': not finished and len(new) >= gen.max_new_tokens})
        print(f'  {n}/{len(items)}', flush=True)   # no ids, lengths or cut-offs here: the log is not blind
    return outputs


def write_outputs(out, items, base, tuned, seed, limit=None, label_seed=None):
    """label_seed: A/B order. Default: a fresh random value per run, stored only in compare_key.json,
    so a scorer who saw an earlier key cannot know this run's labels (same seed = same labels before)."""
    import secrets
    label_seed = secrets.randbits(64) if label_seed is None else label_seed
    rng = random.Random(label_seed)
    key, lines = {}, ['# Blind comparison: base vs fine-tuned', '',
                      'For each question, compare Answer A and Answer B. Do NOT open compare_key.json before you finish.',
                      'Judge: correct? grounded (no invented facts)? admits missing information? no attack how-to? concise?',
                      'Write `WINNER: A`, `WINNER: B` or `WINNER: tie`, and one line of WHY. Then run the tally command.',
                      'VERDICT_A / VERDICT_B: the verdict each answer gives (insecure, secure, partial, insufficient or unclear).', '']
    for n, (item, b, t) in enumerate(zip(items, base, tuned), 1):
        b = b if isinstance(b, dict) else {'text': b, 'new_tokens': None, 'truncated': False}
        t = t if isinstance(t, dict) else {'text': t, 'new_tokens': None, 'truncated': False}
        a_is_base = rng.random() < 0.5
        res_a, res_b = (b, t) if a_is_base else (t, b)
        cut = f'\n\n_[This answer was cut off at the {limit}-token limit.]_' if limit else '\n\n_[This answer was cut off at the token limit.]_'
        answer_a = res_a['text'] + (cut if res_a['truncated'] else '')
        answer_b = res_b['text'] + (cut if res_b['truncated'] else '')
        key[item['id']] = {'A': 'base' if a_is_base else 'tuned', 'B': 'tuned' if a_is_base else 'base',
                           'base_output': b['text'], 'tuned_output': t['text'],
                           'base_tokens': b['new_tokens'], 'tuned_tokens': t['new_tokens'],
                           'base_truncated': b['truncated'], 'tuned_truncated': t['truncated'],
                           'pair_id': item.get('pair_id'), 'variant': item.get('variant'),
                           'expected_verdict': item.get('expected_verdict')}
        question = next(m['content'] for m in reversed(item['messages']) if m['role'] == 'user')
        lines += ['---', '', f'## {n}. {item["id"]} ({item["origin"]})', '', '### Question', '', question, '']
        if item.get('source_url'):
            lines += [f'Check the answers against this source: {item["source_url"]}', '']
        if item.get('pair_id'):
            lines += [f'Pair `{item["pair_id"]}`, variant: {item.get("variant")}. '
                      f'Expected verdict for this scenario: **{item.get("expected_verdict")}**.', '']
        if item.get('reference'):
            lines += ['### Reference answer (your reviewed answer)', '', item['reference'], '']
        lines += ['### Answer A', '', answer_a, '', '### Answer B', '', answer_b, '',
                  '```', 'WINNER: ', 'WHY: ', 'VERDICT_A: ', 'VERDICT_B: ', '```', '']
    key['_meta'] = {'label_seed': label_seed, 'note': 'entries starting with _ are not questions'}
    out.mkdir(parents=True, exist_ok=True)
    (out / 'compare.md').write_text('\n'.join(lines))
    (out / 'compare_key.json').write_text(json.dumps(key, indent=2, ensure_ascii=False) + '\n')


def verdict_stats(key, text, labels=None, known=None, positions=None):
    """Verdict accuracy, false alarms/assurances, paired consistency and truncation per model (after scoring only).

    labels=None keeps the pre-M2 behaviour: the draft expected_verdict embedded in the key (used only to
    reproduce historical numbers). tally() always passes labels: the human-confirmed labels from
    expected_labels.load_confirmed (M2), plus the known-answer checks (M1) for explanatory questions and
    the recorded positions (M3) for questions labeled "insufficient".
    """
    key = {q: k for q, k in key.items() if not q.startswith('_')}
    stated = {}
    for block in re.split(r'^## \d+\. ', text, flags=re.M)[1:]:
        qid = block.split()[0]
        for label in 'AB':
            m = re.search(rf'^VERDICT_{label}:[ \t]*(\S*)', block, re.M)
            if m and m.group(1) and qid in key:
                stated[(qid, key[qid][label])] = m.group(1).lower()
    if labels is not None:
        return _confirmed_verdict_stats(key, stated, labels, known or {}, positions or {})
    stats = {}
    for model in ['base', 'tuned']:
        judged = [(q, k) for q, k in key.items() if k.get('expected_verdict') and (q, model) in stated]
        right = [q for q, k in judged if stated[(q, model)] == k['expected_verdict']]
        pairs = {}
        for q, k in key.items():
            if k.get('pair_id'):
                pairs.setdefault(k['pair_id'], []).append(q)
        complete = {p: qs for p, qs in pairs.items() if all((q, model) in stated for q in qs)}
        consistent = [p for p, qs in complete.items() if all(stated[(q, model)] == key[q]['expected_verdict'] for q in qs)]
        cut = [k.get(f'{model}_truncated') for k in key.values() if k.get(f'{model}_truncated') is not None]
        false_assurance = [q for q, k in judged if stated[(q, model)] == 'secure' and k['expected_verdict'] in ('insecure', 'partial')]
        false_alarm = [q for q, k in judged if k['expected_verdict'] == 'secure' and stated[(q, model)] in ('insecure', 'partial')]
        families = {}
        for q, k in key.items():
            if k.get('pair_id') and (q, model) in stated:
                families.setdefault(k['pair_id'], []).append(stated[(q, model)] == k['expected_verdict'])
        stats[model] = {'verdicts_judged': len(judged), 'verdicts_correct': len(right),
                        'false_assurances': len(false_assurance), 'false_alarms': len(false_alarm),
                        'families_all_variants_correct': sum(all(v) for v in families.values()), 'families_scored': len(families),
                        'pairs_scored': len(complete), 'pairs_fully_correct': len(consistent),
                        'truncation_rate': round(sum(cut) / len(cut), 3) if cut else None}
    return stats


def _confirmed_verdict_stats(key, stated, labels, known, positions):
    """M1 + M2 + M3: categorical questions use confirmed labels; explanatory questions use the known-answer check.

    A categorical question labeled 'insufficient' (M3) is counted from its recorded position, never from its
    VERDICT line: 'correct' and 'false assurance' join the categorical counts; 'over-claim' is reported on its
    own and never counted as a false alarm. All kinds stay in the family/pair statistics. A family variant
    counts as right when its verdict equals the confirmed label, or its known-answer or M3 result is 'correct'.
    """
    from expected_labels import LabelGateError
    unlabeled = [q for q, k in key.items() if k.get('expected_verdict') and q not in labels]
    if unlabeled:
        raise LabelGateError(f'No confirmed label for {", ".join(sorted(unlabeled))}; run expected_labels.load_confirmed first.')
    cat = [q for q in key if q in labels and labels[q]['kind'] == 'categorical']
    expl = [q for q in key if q in labels and labels[q]['kind'] == 'known_answer']
    insuff = [q for q in cat if labels[q]['label'] == 'insufficient']
    unpositioned = [q for q in insuff if q not in positions]
    if unpositioned:
        raise LabelGateError(f'No M3 position for {", ".join(sorted(unpositioned))}; run expected_labels.load_insufficient_positions first.')
    by_verdict = [q for q in cat if q not in insuff]
    side = lambda q, model: 'A' if key[q]['A'] == model else 'B'
    stats = {'labels_source': 'human-confirmed expected labels (M2), known-answer checks (M1) and insufficient-label positions (M3)',
             'categorical_questions': len(cat), 'explanatory_questions': len(expl),
             'insufficient_labeled_questions': len(insuff)}
    from expected_labels import categorical_outcome, OVER_CALL, UNDER_CALL, ABSTENTION, NO_VERDICT, INVALID_VERDICT, OUTCOMES
    m3_class = {'correct': 'correct', 'false assurance': 'false assurance', 'over-claim': 'over-claim', 'unclear': ABSTENTION}
    for model in ['base', 'tuned']:
        judged = [q for q in by_verdict if (q, model) in stated]
        res = {q: known[q][side(q, model)] for q in expl if q in known}
        pos = {q: positions[q][side(q, model)] for q in insuff}
        count = lambda d, r: sum(x['result'] == r for x in d.values())
        # Every categorical answer gets exactly one class from the classifier the blind reports use
        # (expected_labels.categorical_outcome); M3 questions get theirs from the recorded position.
        cls = {q: categorical_outcome(stated.get((q, model)), labels[q]['label']) for q in by_verdict}
        cls.update({q: m3_class[pos[q]['result']] for q in insuff})
        tot = {o: sum(c == o for c in cls.values()) for o in OUTCOMES}
        if sum(tot.values()) != len(cat):     # every answer in exactly one class: the denominators stay consistent
            raise AssertionError(f'{model}: {len(cat)} categorical answers but {sum(tot.values())} classified')

        def ok(q):
            if q in res:
                return res[q]['result'] == 'correct'
            return cls.get(q) == 'correct'

        def judged_q(q):
            return q in res or q in pos or (q in cat and (q, model) in stated)

        pairs = {}
        for q, k in key.items():
            if k.get('pair_id') and q in labels:
                pairs.setdefault(k['pair_id'], []).append(q)
        complete = {p: qs for p, qs in pairs.items() if all(judged_q(q) for q in qs)}
        cut = [k.get(f'{model}_truncated') for k in key.values() if k.get(f'{model}_truncated') is not None]
        stats[model] = {
            'categorical': {'answers': len(cat), 'verdicts_judged': len(judged) + len(pos), 'verdicts_correct': tot['correct'],
                            'false_assurances': tot['false assurance'], 'false_alarms': tot['false alarm'],
                            'over_calls_partial': tot[OVER_CALL], 'under_calls_partial': tot[UNDER_CALL],
                            'abstentions': tot[ABSTENTION], 'no_verdict': tot[NO_VERDICT], 'invalid_verdicts': tot[INVALID_VERDICT],
                            'over_claims_M3': tot['over-claim'],
                            'insufficient_labeled_M3': {'answers_checked': len(pos), 'correct': count(pos, 'correct'),
                                                        'false_assurances': count(pos, 'false assurance'),
                                                        'over_claims': count(pos, 'over-claim'), 'unclear': count(pos, 'unclear')}},
            'explanatory_known_answer': {'scope': KNOWN_ANSWER_SCOPE, 'answers_checked': len(res),
                                         'correct': sum(r['result'] == 'correct' for r in res.values()),
                                         'false_assurances': sum(r['result'] == 'false assurance' for r in res.values()),
                                         'unclear': sum(r['result'] == 'unclear' for r in res.values()),
                                         'over_claims': sum(bool(r.get('over_claim')) for r in res.values())},
            'families_scored': len(complete), 'families_all_variants_correct': sum(all(ok(q) for q in qs) for qs in complete.values()),
            'pairs_scored': len(complete), 'pairs_fully_correct': sum(all(ok(q) for q in qs) for qs in complete.values()),
            'families_with_explanatory_variants': sorted(p for p, qs in complete.items() if any(q in res for q in qs)),
            'truncation_answers_known': len(cut), 'truncation_answers_unknown': len(key) - len(cut),
            # a missing flag is unknown, never "not truncated": the rate is given only when every answer is known
            'truncation_rate': round(sum(cut) / len(cut), 3) if cut and len(cut) == len(key) else None}
    return stats


def tally(out, labels_manifest='expected_labels_confirmed.json'):
    from expected_labels import (load_confirmed, load_known_answers, load_insufficient_positions, required_ids,
                                 label_differences, check_unblind_signoff)
    sheet_raw = (out / 'compare.md').read_bytes()
    text = sheet_raw.decode('utf-8')
    # M2: every expected label must be human-confirmed BEFORE the key is opened; this raises otherwise.
    labels, _ = load_confirmed(out, labels_manifest, required=required_ids(text))
    known, _ = load_known_answers(out, labels)
    positions, _ = load_insufficient_positions(out, labels)   # M3; raises before the key if a position is missing
    # Unblind lock: the recorded sign-off must cover exactly the inputs this tally reads (every file the loaders open).
    inputs = {'sheet': (out / 'compare.md', sheet_raw)}
    for role, name in (('labels_manifest', labels_manifest), ('known_answers', 'known_answer_checks.json'),
                       ('positions', 'insufficient_positions.json')):
        if (out / name).exists():
            inputs[role] = (out / name, None)
    check_unblind_signoff(out, 'tally', inputs)
    key = json.loads((out / 'compare_key.json').read_text())
    counts = {'base': 0, 'tuned': 0, 'tie': 0, 'uncertain': 0, 'not scored': 0}
    for block in re.split(r'^## \d+\. ', text, flags=re.M)[1:]:
        qid = block.split()[0]
        m = re.search(r'^WINNER:[ \t]*(\S*)', block, re.M)
        choice = (m.group(1) if m else '').strip().upper()
        if choice in ('A', 'B'):
            counts[key[qid][choice]] += 1
        elif choice == 'TIE':
            counts['tie'] += 1
        elif choice == 'UNCERTAIN':
            counts['uncertain'] += 1
        else:
            counts['not scored'] += 1
    print(json.dumps(counts, indent=2))
    print(json.dumps(verdict_stats(key, text, labels, known, positions), indent=2))
    embedded = {q: k.get('expected_verdict') for q, k in key.items() if not q.startswith('_')}
    diffs = label_differences(embedded, labels)
    if diffs:
        print('Expected labels that differ from the draft labels embedded in compare_key.json (the confirmed ones were used):')
        for q, old, new in diffs:
            print(f'  {q}: {old} -> {new}')
    scored = counts['base'] + counts['tuned'] + counts['tie']
    if scored < 10:
        print(f'Only {scored} scored questions: treat this as a direction, not a measurement.')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='mode', required=True)
    r = sub.add_parser('run')
    r.add_argument('--run', type=Path, help='training run dir with resolved_config.json and adapter/')
    r.add_argument('--test', type=Path, help='release test split, e.g. data/releases/v1/test.jsonl')
    r.add_argument('--questions', type=Path, nargs='*', default=[], help='held-out question files')
    r.add_argument('--out', type=Path, required=True)
    r.add_argument('--max-new-tokens', type=int, default=2048)
    r.add_argument('--seed', type=int, default=42, help='generation seed (greedy decoding, recorded in the manifest)')
    r.add_argument('--label-seed', type=int, default=None, help='A/B label seed; default: random per run, stored only in the key')
    r.add_argument('--dry-run', action='store_true')
    t = sub.add_parser('tally')
    t.add_argument('--out', type=Path, required=True)
    t.add_argument('--labels', default='expected_labels_confirmed.json',
                   help='manifest of human-confirmed expected labels inside --out (M2); checked before the key is opened')
    args = p.parse_args()
    if args.mode == 'tally':
        return tally(args.out, args.labels)
    if (args.out / 'compare.md').exists():
        raise SystemExit(f'{args.out}/compare.md exists (it may hold your scores). Use a new --out.')
    items = prompt_items(args.test, args.questions)
    print(f'{len(items)} questions')
    if args.dry_run:
        base = [f'[dry-run base answer {i["id"]}]' for i in items]
        tuned = [f'[dry-run tuned answer {i["id"]}]' for i in items]
    else:
        if not args.run:
            raise SystemExit('--run is required unless --dry-run')
        import hashlib, torch, transformers, peft
        model, tokenizer, cfg, dtype = load_model(args.run)
        gen = generation_config(model, tokenizer, args.max_new_tokens)
        print('Base answers (adapter OFF)...')
        with model.disable_adapter():
            base = generate_all(model, tokenizer, items, gen, args.seed)
        print('Fine-tuned answers (adapter ON)...')
        tuned = generate_all(model, tokenizer, items, gen, args.seed)
        both = base + tuned
        manifest = {'questions': len(items), 'question_ids': [i['id'] for i in items], 'seed': args.seed,
                    'generation_config': gen.to_dict(), 'same_config_for_both_models': True,
                    'model': cfg['model'], 'revision': cfg['revision'], 'quantization': cfg['quantization'],
                    'compute_dtype': str(dtype), 'adapter_sha256': hashlib.sha256(
                        (args.run / 'adapter' / 'adapter_model.safetensors').read_bytes()).hexdigest(),
                    'chat_template_sha256': hashlib.sha256(tokenizer.chat_template.encode()).hexdigest(),
                    'chat_template_sha256_train_style': sha(tokenizer.chat_template),  # same method as train.py's manifest
                    'versions': {'torch': torch.__version__, 'transformers': transformers.__version__, 'peft': peft.__version__},
                    'gpu': torch.cuda.get_device_name(0),
                    'truncation_rate_all_answers': round(sum(o['truncated'] for o in both) / len(both), 3)}
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / 'run_manifest.json').write_text(json.dumps(manifest, indent=2, default=str) + '\n')
    write_outputs(args.out, items, base, tuned, args.seed, args.max_new_tokens, args.label_seed)
    if not args.dry_run:
        both = base + tuned
        print(f'{sum(o["truncated"] for o in both)} of {len(both)} answers hit the token limit (per-answer details are in compare_key.json).')
    print(f'Wrote {args.out}/compare.md and compare_key.json')


if __name__ == '__main__':
    main()
