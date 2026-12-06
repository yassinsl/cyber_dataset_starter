"""Dataset lint: find answer patterns a small model can learn as shortcuts. Standard library only.

It reads a release (or reviewed file) and the verdict labels, and reports:
  bare_opening        an answer that opens with a bare verdict word ("No.", "Yes.", "Not quite.") (FAIL)
  password_logging    a sentence that mentions logging and passwords without a negation (FAIL)
  opening_shortcut    an opening word ("No"/"Yes") that almost always goes with one verdict (WARN)
  answer_balance      yes/no questions with a definite answer that are mostly "no" or mostly "yes" (WARN)
  wording_balance     definite yes/no questions mostly phrased so that "yes" means safe, or mostly the reverse (WARN)
  label_mismatch      a label with a yes/no answer on an open or choice question, or a yes/no question whose
                      expected_answer is missing, empty or not one of "yes", "no", "n/a" (WARN)

Yes/no counts (info "yes_no_questions"); all = cant_tell + definite (+ invalid):
  all          every yes/no question ("yes" = safe or "yes" = problem)
  cant_tell    of those, the ones whose answer is "can't tell" (expected_answer exactly "n/a")
  definite     the ones whose answer is "yes" or "no". The balance checks count only these.
  invalid      shown only when nonzero: missing, empty or misspelled answers (also a label_mismatch warning).
               They count in "all" but in nothing else.
Older fields, unchanged for existing scripts (present only when at least one answer is "yes" or "no", as before):
  closed_questions      labels whose expected_answer is "yes" or "no", whatever the question form (int)
  correct_answer_is_no  share of those that are "no", rounded to 2 places (float)
  question_forms        question forms of those labels (dict)
  verdict_balance     too few secure or not-enough-information examples; names each cause below its minimum (WARN)
  templates           repeated answer openings and question endings (WARN above 20%)
  low_support         answer sentences with little word overlap with their source (human check, INFO)

--revisions FILE  lints the dataset as it would be after those revisions are approved
                  (each revision replaces the row it supersedes). Nothing is written to the data.
"""
import argparse
import collections
import json
import re
from pathlib import Path
import glob
import sys
from common import read_jsonl

ROOT = Path(__file__).resolve().parents[1]
VERDICT_WORDS = r'(?:no|yes|not quite|only partly|partly|correct|incorrect|wrong|right)'
LOG_WORDS = r'\blog(?:s|ged|ging|ger)?\b'
NEGATIONS = (r"\b(?:never|not|don't|do not|no longer|without|absent|leave\b.*\bout|remove|exclud\w*|instead of|"
             r"strip|redact\w*|mask\w*|already|contain\w*)\b")
LOGIN = r"\blog(?:ged|ging|s)? ?(?:in|into|on|out)\b|\blogins?\b"   # the verb "log in", not logging


def sentences(text):
    text = re.sub(r'```.*?```', ' ', text, flags=re.S)
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+|\n+', text) if s.strip()]


def first_sentence(text):
    m = re.match(r'\s*(.+?[.!?:])(?:\s|$)', text, re.S)
    return (m.group(1) if m else text.split('\n')[0]).strip()


def ngrams(text, n=3):
    words = re.findall(r'\w+', text.lower())
    return {tuple(words[i:i + n]) for i in range(max(0, len(words) - n + 1))}


def load_sources():
    texts = {}
    for f in glob.glob(str(ROOT / 'data' / 'raw' / '*' / 'records.jsonl')):
        for r in read_jsonl(f):
            p = r.get('payload') or {}
            t = p.get('text') or '\n'.join(p.get(k, '') for k in ['user', 'assistant'])
            texts[r['content_sha256']] = t
            texts[r['source'] + ':' + r['source_record_id']] = t
    return texts


def items_from_release(paths, sources):
    out = {}
    for path in paths:
        for r in read_jsonl(path):
            q = next(m['content'] for m in reversed(r['messages']) if m['role'] == 'user')
            a = ' '.join(m['content'] for m in r['messages'] if m['role'] == 'assistant')
            src = '\n'.join(sources.get(p['content_sha256'], '') for p in r.get('provenance', []))
            out[r['id']] = {'id': r['id'], 'question': q, 'answer': a, 'source': src}
    return out


def apply_revisions(items, revisions, sources):
    for c in revisions:
        old = c.get('supersedes')
        if old in items:
            del items[old]
        ref = c['source_ref'] if ':' in c['source_ref'].split('/')[0] else 'owasp_cheatsheets:' + c['source_ref']
        items[c['id']] = {'id': c['id'], 'question': c['question'], 'answer': c['answer'], 'source': sources.get(ref, '')}
    return items


YES_NO_FORMS = ('yes_means_safe', 'yes_means_insecure')
VERDICT_MINIMUMS = [('secure', 'secure', 0.25), ('insufficient', 'not enough info', 0.10)]   # share of all labeled examples


DEFINITE, CANT_TELL = ('yes', 'no'), 'n/a'


def invalid_answer(label):
    """For a yes/no question: why its expected_answer is invalid, or None when it is "yes", "no" or "n/a"."""
    ans = label.get('expected_answer')
    if ans in DEFINITE or ans == CANT_TELL:
        return None
    return 'missing' if ans is None else 'empty' if not str(ans).strip() else json.dumps(ans, ensure_ascii=False)


def yes_no_counts(labels):
    """The yes/no counts (all = cant_tell + definite + invalid), plus plain-English summary lines. labels: {id: label}."""
    yes_no = {i: l for i, l in labels.items() if l.get('question_form') in YES_NO_FORMS}
    definite = [l for l in yes_no.values() if l.get('expected_answer') in DEFINITE]
    cant_tell = [l for l in yes_no.values() if l.get('expected_answer') == CANT_TELL]
    invalid = sorted(i for i, l in yes_no.items() if invalid_answer(l))

    def by_form(group):
        return {'total': len(group), **{f: sum(l['question_form'] == f for l in group) for f in YES_NO_FORMS}}
    out = {'all': by_form(list(yes_no.values())), 'cant_tell': by_form(cant_tell),
           'definite': dict(by_form(definite), no=sum(l['expected_answer'] == 'no' for l in definite),
                            yes=sum(l['expected_answer'] == 'yes' for l in definite))}
    if invalid:
        out['invalid'] = dict(by_form([yes_no[i] for i in invalid]), ids=invalid)
    a, c, d = out['all'], out['cant_tell'], out['definite']
    share = f' ({d["no"] / d["total"]:.0%} "no")' if d['total'] else ''
    bad = (f' and {len(invalid)} {"has" if len(invalid) == 1 else "have"} an invalid answer (see label_mismatch)'
           if invalid else '')
    out['summary'] = [
        f'All {a["total"]} yes/no questions: {a["yes_means_safe"]} are "yes = safe" and {a["yes_means_insecure"]} are "yes = problem".',
        f'Of those {a["total"]}, {c["total"]} {"has" if c["total"] == 1 else "have"} the answer "can\'t tell"{bad}. '
        f'That leaves {d["total"]} with a definite answer: '
        f'{d["yes_means_safe"]} are "yes = safe" and {d["yes_means_insecure"]} are "yes = problem".',
        f'Of the {d["total"]} definite answers, {d["no"]} are "no" and {d["yes"]} are "yes"{share}.']
    return out


def old_balance_fields(labels):
    """The pre-2026-11-27 fields, with their old meaning, types and rounding. Absent when no answer is "yes" or "no"."""
    closed = [l for l in labels if l.get('expected_answer') in DEFINITE]
    if not closed:
        return {}
    return {'closed_questions': len(closed),
            'correct_answer_is_no': round(sum(l['expected_answer'] == 'no' for l in closed) / len(closed), 2),
            'question_forms': dict(collections.Counter(l.get('question_form') for l in closed))}


def lint(items, labels):
    fails, warns, info = [], [], {}
    rows = list(items.values())
    # bare openings
    bare = [r['id'] for r in rows if re.fullmatch(VERDICT_WORDS + r'[.!]', first_sentence(r['answer']).lower())
            or (len(first_sentence(r['answer']).split()) <= 3
                and re.match(VERDICT_WORDS + r'\b', first_sentence(r['answer']).lower()))]
    fails += [f'bare_opening: {i}' for i in bare]
    # password logging
    for r in rows:
        for s in sentences(r['answer']):
            plain = re.sub(LOGIN, ' ', s, flags=re.I)
            if re.search(LOG_WORDS, plain, re.I) and re.search(r'\bpassword', plain, re.I) and not re.search(NEGATIONS, plain, re.I):
                fails.append(f'password_logging: {r["id"]}: "{s[:120]}"')
    # opening word vs verdict
    lab = {i: labels[i] for i in items if i in labels}
    missing = sorted(set(items) - set(lab))
    if missing:
        warns.append(f'no verdict label for: {", ".join(missing)}')
    by_word = collections.defaultdict(collections.Counter)
    for r in rows:
        m = re.match(r'\s*(No|Yes)\b', r['answer'])
        if m and r['id'] in lab:
            by_word[m.group(1)][lab[r['id']]['verdict']] += 1
    for word, counts in by_word.items():
        n, (top, k) = sum(counts.values()), counts.most_common(1)[0]
        if n >= 3 and k / n >= 0.8:
            warns.append(f'opening_shortcut: {k} of {n} answers that open with "{word}" are {top}')
    info['opening_word_by_verdict'] = {w: dict(c) for w, c in by_word.items()}
    info['answers_opening_with_yes_or_no'] = sum(bool(re.match(r'\s*(No|Yes)\b', r['answer'])) for r in rows)
    # balance
    for i, l in sorted(lab.items()):
        form = l.get('question_form')
        if form not in YES_NO_FORMS and l.get('expected_answer') in DEFINITE:
            warns.append(f'label_mismatch: {i}: question_form is {form} but expected_answer is {l["expected_answer"]}')
        elif form in YES_NO_FORMS and invalid_answer(l):
            warns.append(f'label_mismatch: {i}: {form} question has an invalid expected_answer ({invalid_answer(l)}); '
                         f'use "yes", "no" or "n/a"')
    info.update(old_balance_fields(lab.values()))
    yes_no = yes_no_counts(lab)
    info['yes_no_questions'] = yes_no
    definite = yes_no['definite']
    if definite['total']:
        share_no = definite['no'] / definite['total']
        if not 0.3 <= share_no <= 0.7:
            warns.append(f'answer_balance: the correct answer is "no" in {share_no:.0%} of the {definite["total"]} '
                         f'yes/no questions with a definite answer')
        low = min(definite['yes_means_safe'], definite['yes_means_insecure']) / definite['total']
        if low < 0.3:
            warns.append(f'wording_balance: of the {definite["total"]} yes/no questions with a definite answer, '
                         f'{definite["yes_means_safe"]} are "yes = safe" and {definite["yes_means_insecure"]} are "yes = problem" '
                         f'(all {yes_no["all"]["total"]} yes/no questions: {yes_no["all"]["yes_means_safe"]} / '
                         f'{yes_no["all"]["yes_means_insecure"]})')
    verdicts = collections.Counter(l['verdict'] for l in lab.values())
    info['verdicts'] = dict(verdicts)
    n = sum(verdicts.values())
    parts, below = [], 0
    for verdict, name, minimum in VERDICT_MINIMUMS:
        k = verdicts.get(verdict, 0)
        under = k / (n or 1) < minimum
        below += under
        parts.append(f'{name} {k} of {n} ({k / (n or 1):.0%}) {"is below" if under else "meets"} the {minimum:.0%} minimum')
    if below:
        warns.append(f'verdict_balance: {"; ".join(parts)} '
                     f'(README target for code review: 40% vulnerable / 40% secure / 20% insufficient)')
    # templates
    openings = collections.Counter(' '.join(re.findall(r'\w+', r['answer'])[:3]).lower() for r in rows)
    endings = collections.Counter(' '.join(re.findall(r'\w+', r['question'])[-3:]).lower() for r in rows)
    info['top_answer_openings'] = openings.most_common(5)
    info['top_question_endings'] = endings.most_common(5)
    info['answers_with_test_section'] = sum(bool(re.search(r'(?m)^(Test|Verify)\b', r['answer'])) for r in rows)
    for name, counter in [('answer opening', openings), ('question ending', endings)]:
        text, k = counter.most_common(1)[0]
        if k / len(rows) > 0.2:
            warns.append(f'templates: {k} of {len(rows)} rows share the {name} "{text}"')
    # grounding support
    low = {}
    for r in rows:
        src = ngrams(r['source'])
        weak = [s for s in sentences(r['answer']) if len(s.split()) >= 8 and ngrams(s)
                and len(ngrams(s) & src) / len(ngrams(s)) < 0.15]
        if weak:
            low[r['id']] = weak
    info['low_support_sentences'] = {k: len(v) for k, v in low.items()}
    words = [len(r['answer'].split()) for r in rows]
    info['answer_words'] = {'mean': round(sum(words) / len(words)), 'min': min(words), 'max': max(words)}
    return {'rows': len(rows), 'fails': fails, 'warnings': warns, 'info': info, 'low_support_detail': low}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--release', type=Path, default=ROOT / 'data' / 'releases' / 'v1')
    p.add_argument('--labels', type=Path, default=ROOT / 'data' / 'verdict_labels_reviewed_2026-12-06_safe_twins.jsonl')
    p.add_argument('--revisions', type=Path)
    p.add_argument('--out', type=Path)
    p.add_argument('--strict', action='store_true', help='exit 1 when any FAIL is found')
    args = p.parse_args()
    sources = load_sources()
    items = items_from_release([args.release / f'{s}.jsonl' for s in ['train', 'validation', 'test']], sources)
    if args.revisions:
        items = apply_revisions(items, read_jsonl(args.revisions), sources)
    labels = {l['id']: l for l in read_jsonl(args.labels)}
    result = lint(items, labels)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'low_support_detail'}, indent=2, ensure_ascii=False))
    sys.exit(1 if args.strict and result['fails'] else 0)


if __name__ == '__main__':
    main()
