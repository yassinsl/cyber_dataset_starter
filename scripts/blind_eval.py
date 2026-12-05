"""Blind evaluation helper for a kaggle_compare.py sheet. It never reads compare_key.json.

report:    compute weighted scores and verdicts from blind_eval_scores.json and write blind_eval.md
           (--rule v2 writes blind_eval_v2.md with the corrected rule; still blind)
apply:     copy the verdicts into the WINNER/WHY lines of compare.md, changing nothing else
measures:  blind-safe per-answer measures from the accepted decisions (confirmed labels, known-answer checks,
           M3 positions; --labels defaults to expected_labels_confirmed.json), split into categorical and
           explanatory (known-answer) questions, with inconsistencies listed for review; writes
           measures<sfx>[_<report-rev>]_labels_<manifest sha>.* (never overwriting)

report --rule v2 and measures use ONE classification path, decisions_for(): an outcome comes only from an
accepted decision. The score file's expected_verdict and the VERDICT line of a known-answer or M3 question
are historical fields: they are shown as such and never substituted. Missing review data is reported as
'missing review data', never filled from those historical fields.
unblind:   ONLY after every WINNER line is filled, every expected label is confirmed AND the latest
           "UNBLIND sign-off" entry covers exactly this run's inputs (all checked before the key is
           opened; see expected_labels.py for what that lock does and does not prove): read
           compare_key.json and write per-model results (wins, scores, dangerous errors,
           hallucination and mitigation scores, truncation from the run, and statistics over case
           families) to unblinded_summary.json (never overwriting)

Rule v1 (used blind on 2026-11-19): a 10-point margin decides; below it, dangerous-error
tie-breaks. Its flaw: the lower-scoring answer could win (Q9) and a higher score could be
'uncertain' (Q11), so the score and the verdict disagreed.
Rule v2 (2026-11-20): dangerous errors are part of the number. adjusted = max(0, weighted -
PENALTY x number of distinct dangerous-error kinds). The higher adjusted score wins if the gap
is at least V2_MARGIN, otherwise tie. The verdict is 'uncertain' when it changes in more than
20% of 729 variations (each weight +/-0.05, renormalized; penalty 5/10/15).
"""
import itertools
import random
import statistics
import argparse
import hashlib
import json
from pathlib import Path
import re

ANSWER_TEXT_FIELDS = ('danger_note', 'analysis', 'wrong', 'missing')       # revise(): text fields of one answer
QUESTION_FIELDS = ('expected', 'expected_verdict', 'why')   # revise(): fields of the question (not of an answer)
MARGIN = 10.0  # rule v1: points; below this the tie-break rules decide
PENALTY, V2_MARGIN, STABLE = 10.0, 5.0, 0.8  # rule v2


def total(scores, weights, order):
    return round(sum(weights[k] * s for k, s in zip(order, scores)), 2)


def verdict(a, b, da, db):
    """Return (winner, kind, confidence). The rules are written out in the report."""
    margin = abs(a - b)
    if margin >= MARGIN:
        winner = 'A' if a > b else 'B'
        conf = 'high' if margin >= 20 else 'medium'
        if da and db:
            conf = 'medium'
        return winner, winner, conf
    if da and not db:
        return 'B', 'B', 'low'
    if db and not da:
        return 'A', 'A', 'low'
    if not da and not db:
        kind = 'tie (correct)' if min(a, b) >= 70 else 'tie (incorrect)'
        return 'tie', kind, 'medium'
    if set(da) == set(db):
        return 'tie', 'tie (incorrect)', 'low'
    return 'uncertain', 'uncertain', 'low'


def adjusted(score, danger, penalty=PENALTY):
    return round(max(0.0, score - penalty * len(set(danger))), 2)


def verdict_v2_once(a, b):
    if abs(a - b) < V2_MARGIN:
        return 'tie (correct)' if min(a, b) >= 70 else 'tie (incorrect)'
    return 'A' if a > b else 'B'


def scenarios(weights, order):
    for deltas in itertools.product([-0.05, 0, 0.05], repeat=len(order)):
        w = {k: max(0.0, weights[k] + d) for k, d in zip(order, deltas)}
        s = sum(w.values())
        for pen in (5.0, 10.0, 15.0):
            yield {k: v / s for k, v in w.items()}, pen


def _exact_variations(base):
    """The 729 rule variations in exact arithmetic (fixes a float bug: gaps of exactly 5.00 came out as 4.999...)."""
    from fractions import Fraction as Fr
    for ds in itertools.product((Fr(-1, 20), Fr(0), Fr(1, 20)), repeat=len(base)):
        w = [max(Fr(0), x + d) for x, d in zip(base, ds)]
        s = sum(w)
        for pen in (Fr(5), Fr(10), Fr(15)):
            yield [x / s for x in w], pen


def evaluate_v2(data):
    from fractions import Fraction as Fr
    meta, rows = data['meta'], []
    base = [Fr(str(meta['weights'][k])) for k in meta['score_order']]
    tot = lambda sc, w: sum(Fr(x) * y for x, y in zip(sc, w))
    adj = lambda x, danger, pen: max(Fr(0), x - pen * len(set(danger)))
    def decide(x, y):
        if abs(x - y) < Fr(int(V2_MARGIN)):
            return 'tie (correct)' if min(x, y) >= 70 else 'tie (incorrect)'
        return 'A' if x > y else 'B'
    for q in data['questions']:
        ea, eb = tot(q['A']['scores'], base), tot(q['B']['scores'], base)
        eaa, ebb = adj(ea, q['A']['danger'], Fr(int(PENALTY))), adj(eb, q['B']['danger'], Fr(int(PENALTY)))
        a, b, aa, bb = (round(float(x), 2) for x in (ea, eb, eaa, ebb))
        main = decide(eaa, ebb)
        votes = [decide(adj(tot(q['A']['scores'], w), q['A']['danger'], pen), adj(tot(q['B']['scores'], w), q['B']['danger'], pen))
                 for w, pen in _exact_variations(base)]
        stability = round(sum(v == main for v in votes) / len(votes), 3)
        final = main if stability >= STABLE else 'uncertain'
        rows.append(dict(q=q, a=a, b=b, a_adj=aa, b_adj=bb, main=main, stability=stability, final=final, kind=final,
                         winner=final if final in ('A', 'B') else ('tie' if final.startswith('tie') else 'uncertain')))
    return rows


METHOD_NOTES = [
    '- **What "stable in" means.** It is the share of 729 rule variations that give the same verdict: each of the 5 weights moved by −0.05, 0 or +0.05 and renormalized (3^5 = 243), times penalties of 5, 10 and 15. It measures how sensitive the verdict is to those choices. **It is not a probability that the verdict is correct, not a confidence interval, and not agreement between independent reviewers.** All 729 variations use the same single rater\'s criterion scores.',
    '- **Penalties can double-count.** A dangerous error (D1 false assurance, D2 harmful or ineffective fix) usually already lowers the correctness or mitigation score, and the −10 per kind then subtracts again. This is a deliberate choice to weight dangerous errors heavily, not an arithmetic error, but it makes the rule harsher on answers that have them.',
    '- **A relative winner is not an endorsement.** "Winner" only means the less bad of two answers under this rule. The "acceptable?" column applies an absolute bar: weighted score at least 70, no dangerous error, and the right position on the accepted decision (the confirmed label for a categorical question, a passed known-answer check, or an M3 position of "correct"; no expected verdict needed for a test-split question). An answer with missing review data is never acceptable.',
]


def method_notes(data, families=None):
    """METHOD_NOTES plus the family note, counted from the files. families: families_from_sheet() (the sheet's Pair
    lines); without it, the score file's pair_id is used, which older questions may lack."""
    fams = {case_family(q, families) for q in data['questions']}
    return METHOD_NOTES + [
        f'- **Not independent observations.** Paraphrases (reversed wording) and secure variants share a scenario with their original '
        f'(same `pair_id`), so the {len(data["questions"])} questions form {len(fams)} case families. Analyse at the family level, and report '
        f'the family count next to the question count (clustered questions: Miller 2024, "Adding Error Bars to Evals", arXiv:2411.00640, §2.2).']


def acceptable(q, side, score, conf=None, check=None):
    """Absolute bar: score >= 70, no dangerous error, and the right position on the expected label.

    conf/check (M1/M2): with a confirmed categorical label the verdict must equal it; with a known-answer
    question the known-answer check must be 'correct'. Passing that check alone never makes an answer acceptable.
    M3: with a confirmed 'insufficient' label, `check` is the recorded position and it must be 'correct'.
    """
    if score < 70 or q[side]['danger']:
        return False
    if conf and (conf['kind'] == 'known_answer' or conf.get('label') == 'insufficient'):
        return bool(check) and check.get('result') == 'correct'
    if conf:
        return q[side].get('verdict') == conf['label']
    exp = q.get('expected_verdict')
    return exp is None or q[side].get('verdict') == exp


def outcome(verdict, expected):
    """Scenario-verdict outcome for one answer (blind-safe: about answers, not models).
    The same function as the final tally uses (expected_labels.categorical_outcome)."""
    from expected_labels import categorical_outcome
    return categorical_outcome(verdict, expected)


MISSING = 'missing review data'


def decisions_for(data, sheet, labels, known, positions):
    """THE classification path for current reports and metrics (render_v2, winner_caveat, measures_confirmed).

    An answer's outcome comes only from an accepted decision: a confirmed categorical label applied to the answer's
    verdict line (M1/M2), a known-answer check (M1), or an M3 position for a confirmed 'insufficient' label. The score
    file's expected_verdict, and the verdict line of a known-answer or M3 question, are historical fields: they are
    returned for the audit record and never used for an outcome. A question that needs a confirmed label (the sheet or
    the score file shows an expected verdict) but has none, or a confirmed known-answer/M3 question without a recorded
    check or position, gets the outcome MISSING ('missing review data'), never a fallback.

    Returns {'answers': {(question id, 'A'|'B'): decision}, 'missing': [(n, side, what is missing)]}."""
    from expected_labels import sheet_questions
    text = Path(sheet).read_text() if sheet else ''
    on_sheet = {q for q, (_, lab) in sheet_questions(text).items() if lab} if text else set()
    out, missing = {}, []
    for q in data['questions']:
        qid, conf = q['id'], labels.get(q['id'])
        needs = qid in on_sheet or bool(q.get('expected_verdict'))
        for s in 'AB':
            d = {'n': q['n'], 'id': qid, 'label': s, 'verdict_line': q[s].get('verdict'), 'historical_expected': q.get('expected_verdict'),
                 'conf': conf, 'check': None, 'm3': False}
            if conf and conf['kind'] == 'known_answer':
                chk = (known.get(qid) or {}).get(s)
                d.update(kind='known_answer', expected=f"known answer: {conf['expected_position']}", status='confirmed', check=chk,
                         basis='known-answer check (M1, narrow claim)', outcome=chk['result'] if chk else MISSING)
            elif conf and conf.get('label') == 'insufficient':
                chk = (positions.get(qid) or {}).get(s)
                d.update(kind='categorical', expected='insufficient', status='confirmed', check=chk, m3=True,
                         basis='M3 position of the complete answer', outcome=chk['result'] if chk else MISSING)
            elif conf:
                d.update(kind='categorical', expected=conf['label'], status='confirmed', basis='confirmed label applied to the verdict line',
                         outcome=outcome(q[s].get('verdict'), conf['label']))
            elif needs:
                d.update(kind='missing', expected=None, status='missing: no confirmed label', basis='none', outcome=MISSING)
            else:
                d.update(kind='none', expected=None, status='no label (test split)', basis='none', outcome='n/a')
            if d['outcome'] == MISSING:
                missing.append((q['n'], s, d['status'] if d['kind'] == 'missing' else f"no recorded {d['basis']}"))
            out[(qid, s)] = d
    return {'answers': out, 'missing': missing}


def missing_decisions(data):
    """Used when a caller supplies no accepted decisions: every answer is explicitly MISSING (no historical fallback)."""
    out = {}
    for q in data['questions']:
        for s in 'AB':
            out[(q['id'], s)] = {'n': q['n'], 'id': q['id'], 'label': s, 'verdict_line': q[s].get('verdict'),
                                 'historical_expected': q.get('expected_verdict'), 'conf': None, 'check': None, 'm3': False,
                                 'kind': 'missing', 'expected': None, 'status': 'missing: accepted decisions not supplied',
                                 'basis': 'none', 'outcome': MISSING}
    return {'answers': out, 'missing': [(d['n'], d['label'], d['status']) for d in out.values()]}


def acceptable_decided(q, side, score, d):
    """acceptable() on an accepted decision; an answer with missing review data is never acceptable."""
    if d['outcome'] == MISSING or d['kind'] == 'missing':
        return False
    return acceptable(q, side, score, d['conf'], d['check'])


def winner_caveat(r, decisions=None):
    """Caveat for a WINNER. decisions: a mapping {(question id, side): decision} from decisions_for() (or the per-answer
    rows of measures_confirmed). Without it, the position part says so explicitly; it never falls back to the score
    file's historical expected_verdict."""
    if r['winner'] not in ('A', 'B'):
        return ''
    q, s = r['q'], r['winner']
    bits = []
    if 'D1' in q[s]['danger']:
        bits.append('winner gives a false assurance')
    if 'D2' in q[s]['danger']:
        bits.append('winner proposes an ineffective/harmful fix')
    if decisions is None:
        bits.append('winner position: not computed (accepted decisions not supplied)')
        return '; '.join(bits)
    d = decisions[(q['id'], s)]
    o = d['outcome']
    if o == MISSING:
        bits.append(f'winner: {MISSING}')
    elif d['kind'] == 'known_answer' and o != 'correct':
        bits.append(f'winner known-answer check: {o}')
    elif d.get('m3') and o != 'correct':
        bits.append(f'winner M3 position: {o}')
    elif d['kind'] == 'categorical' and o not in ('correct', 'n/a'):
        bits.append(f'winner verdict: {o}')
    return '; '.join(bits)


def answers_from_sheet(path):
    out = {}
    if not Path(path).exists():
        return out
    for s in re.split(r'(?m)^## (?=\d+\. )', Path(path).read_text())[1:]:
        qid = s.split()[1]
        a = re.search(r'### Answer A\n\n(.*?)\n\n### Answer B', s, re.S)
        b = re.search(r'### Answer B\n\n(.*?)\n\n```\nWINNER', s, re.S)
        if a and b:
            out[qid] = {'A': a.group(1), 'B': b.group(1)}
    return out


CUT_RE = re.compile(r'\n\n_\[This answer was cut off at the (?:\d+-)?token limit\.\]_')   # written by kaggle_compare.write_outputs


def is_cut(answer):
    """True when the sheet marks this answer as cut off at the generation limit (any limit)."""
    return bool(CUT_RE.search(answer or ''))


def provenance(data, base, sheet, base_sheet, label='baseline'):
    """What changed relative to a baseline score file, computed from the files (never hand-written)."""
    order, bq = data['meta']['score_order'], {q['id']: q for q in base['questions']}
    now, before = answers_from_sheet(sheet), answers_from_sheet(base_sheet)
    lines, changed, flags, same, extended = [], [], [], 0, []
    for q in data['questions']:
        if q['id'] not in bq:
            continue
        for lab in 'AB':
            o, n = bq[q['id']][lab], q[lab]
            diff = [f'{c} {x}→{y}' for c, x, y in zip(order, o['scores'], n['scores']) if x != y]
            if diff:
                changed.append(f'Q{q["n"]} {lab}: ' + ', '.join(diff) + (f' — {n["update_2048"]}' if n.get('update_2048') else ''))
            if sorted(o['danger']) != sorted(n['danger']):
                flags.append(f'Q{q["n"]} {lab}: {"+".join(o["danger"]) or "none"} → {"+".join(n["danger"]) or "none"}')
            if not diff and sorted(o['danger']) == sorted(n['danger']):
                same += 1
            old_t = before.get(q['id'], {}).get(lab, '').strip()
            new_t = CUT_RE.sub('', now.get(q['id'], {}).get(lab, '')).strip()
            if old_t and new_t != old_t and new_t.startswith(old_t):
                extended.append(f'Q{q["n"]} {lab}' + (' (then cut at the token limit)' if is_cut(now[q['id']][lab]) else ''))
    new_q = [q['n'] for q in data['questions'] if q['id'] not in bq]
    n_old = 2 * (len(data['questions']) - len(new_q))
    lines += [f'**Compared with the baseline score file** (`{label}`, dated {base["meta"].get("date", "?")}), computed from the files:', '',
              f'- {len(changed)} of {n_old} carried-over answers have changed criterion scores; {len(flags)} have changed dangerous-error flags; {same} are unchanged.',
              f'- {len(new_q)} questions are new and were scored fresh: Q{new_q[0]}–Q{new_q[-1]}.' if new_q else '- No new questions.',
              f'- {len(extended)} carried-over answers gained a continuation (their text starts with the baseline text): {", ".join(extended) or "none"}.', '']
    if changed:
        lines += ['Changed criterion scores (old→new, with the recorded reason):', ''] + [f'- {c}' for c in changed] + ['']
    if flags:
        lines += ['Changed dangerous-error flags:', ''] + [f'- {f}' for f in flags] + ['']
    return lines


def review_state(data, reviews):
    """Which corrections listed in the score file have a recorded human approval.

    reviews: the entries of human_review.jsonl in order (None = not checked). A correction counts as approved when
    its accepted_by names an entry number that is a human review by Yassin, or, for older references without a
    number, when a human-review entry by Yassin records an 'accept...' decision under the correction's id
    (C1 for C1, C5 for C5a). Everything else in the score file is an AI judgment pending review.
    """
    from expected_labels import REVIEWER
    human = lambda r: r.get('reviewer') == REVIEWER and 'human review' in r.get('kind', '')
    approved, unverified, entries = [], [], set()
    for c in data['meta'].get('corrections_applied', []):
        found = None
        if reviews is not None:
            m = re.search(r'entry (\d{1,3})\b', c.get('accepted_by', ''))
            if m:
                i = int(m.group(1))
                found = i if 1 <= i <= len(reviews) and human(reviews[i - 1]) else None
            else:
                base = (re.match(r'C\d+', c['id']) or [c['id']])[0]
                found = next((i for i, r in enumerate(reviews, 1) if human(r) and any(
                    k in (c['id'], base) and str(v).startswith('accept') for k, v in r.get('decisions', {}).items())), None)
        (approved if found else unverified).append(c['id'])
        if found:
            entries.add(found)
    return {'approved': approved, 'unverified': unverified, 'entries': sorted(entries), 'checked': reviews is not None}


def status_line(state):
    """Status wording generated from the recorded review state (never 'all approved', never 'none reviewed')."""
    if not state['checked']:
        return ('**Status:** AI-generated (Claude); the approval records of the listed corrections were not checked '
                '(human_review.jsonl not supplied); treat every judgment as pending.')
    if not state['approved']:
        text = '**Status:** AI-generated (Claude); no correction is human-approved yet; all judgments pending human review.'
    else:
        entries = ', '.join(str(e) for e in state['entries'])
        text = ('**Status:** AI-generated; listed corrections human-approved; remaining judgments pending. '
                f"{len(state['approved'])} corrections listed below are human-approved (human_review.jsonl entries {entries}). "
                'Every other criterion score, dangerous-error flag, verdict and analysis is an AI judgment (Claude) pending human review.')
    if state['unverified']:
        text += (f" {len(state['unverified'])} listed corrections ({', '.join(state['unverified'])}) have no matching approval "
                 'record and are not counted as approved.')
    return text


def render_v2(data, rows, rows_v1, prov=None, notes=None, facts=None, reviews=None, classified=None):
    """Rule-v2 report. classified = {'per': rows from measures_confirmed, 'totals': its totals} (the accepted decisions).
    The same per-answer rows feed the metrics files, so the report and the metrics cannot disagree. Without
    `classified`, every outcome is shown as missing review data; historical verdict fields are never substituted."""
    old_style = data['meta'].get('compare_v1', True) and prov is None
    out = ['# Blind evaluation v2: corrected scoring rule' if old_style else '# Rule-v2 evaluation report', '']
    if old_style:
        out += ['Same criterion scores and dangerous-error flags as v1 (set blind on 2026-11-19, not changed).',
                'Only the rule that turns them into a verdict changed. **This rule was chosen on 2026-11-20, after the key was opened**,',
                'so v2 is a correction of an inconsistency, not a pre-registered test. Use it, fixed, from the first question of v0.2.', '']
    else:
        out += [status_line(review_state(data, reviews)), '']
        if facts:
            out += [f"**Run facts (computed from the files).** {facts['questions']} questions in {facts['case_families']} case families; "
                    f"token limit {facts['token_limit']}; {facts['answers_cut']} of {facts['answers']} answers carry the cut-off marker on the sheet.", '']
        for k, v in (notes or {}).get('statements', {}).items():
            out += [f'**{k}.** {v}', '']
        if data['meta'].get('corrections_applied'):
            state = review_state(data, reviews)
            out += ['**Corrections applied in this version** (applied mechanically; "approval recorded" = the reference resolves to a '
                    'human-review entry in human_review.jsonl):', '']
            out += [f"- {c['id']}: Q{c['question']} {c['label']} {c['field']}: {c['before']} → {c['after']} ({c['accepted_by']})"
                    + ('' if c['id'] in state['approved'] else ' — **no matching approval record found; not counted as approved**')
                    for c in data['meta']['corrections_applied']] + ['']
        out += prov or []
    out += [f'Rule: adjusted = max(0, weighted score - {PENALTY:.0f} x number of distinct dangerous-error kinds (D1, D2)). '
            f'The higher adjusted score wins when the gap is {V2_MARGIN:.0f} points or more, otherwise tie. '
            f'"uncertain" when the verdict holds in fewer than {STABLE:.0%} of 729 variations (weights +/-0.05, penalty 5/10/15).', '']
    if old_style:
        out += ['| # | Topic | A raw | B raw | A adj. | B adj. | v2 verdict | stable in | v1 verdict | changed |',
                '|---|---|---:|---:|---:|---:|---|---:|---|---|']
        for r, r1 in zip(rows, rows_v1):
            q = r['q']
            out.append(f"| {q['n']} | {q['topic']} | {r['a']:.1f} | {r['b']:.1f} | {r['a_adj']:.1f} | {r['b_adj']:.1f} | "
                       f"{r['final']} | {r['stability']:.0%} | {r1['kind']} | {'yes' if r['winner'] != r1['winner'] else ''} |")
        out += ['', 'In v2 a winner always has the higher adjusted score, and a tie or "uncertain" only appears when the scores are close or the verdict is fragile.', '']
        return '\n'.join(out)
    if classified is None:
        per_map = {k: dict(v, acceptable=False, over_claim=False) for k, v in missing_decisions(data)['answers'].items()}
        totals = None
        out += ['**Accepted decisions were not supplied to this report.** Every outcome cell shows "missing review data"; '
                "the score file's historical expected_verdict is not used for any outcome.", '']
    else:
        per_map = {(t['id'], t['label']): t for t in classified['per']}
        totals = classified['totals']
    out += ['## Method notes', ''] + method_notes(data, (facts or {}).get('families_map')) + ['',
            'Outcome columns come from the accepted decisions only: a confirmed label applied to the verdict line, a known-answer check '
            '(narrow claim), or an M3 position. "verdict lines" are the rater\'s reading of each answer; for known-answer and M3 questions '
            'they are historical and not used.', '',
            '| # | Topic | A raw | B raw | A adj. | B adj. | relative verdict | stable in | accepted expectation (basis) | outcome A | outcome B | verdict lines A / B | acceptable? (A/B) | caveat |',
            '|---|---|---:|---:|---:|---:|---|---:|---|---|---|---|---|---|']
    basis_short = lambda d: ({'known_answer': 'known-answer check, narrow claim'}.get(d['kind']) or ('M3 positions' if d.get('m3') else
                             'confirmed label' if d['kind'] == 'categorical' else 'no label' if d['kind'] == 'none' else MISSING))
    for r in rows:
        q = r['q']
        dA, dB = per_map[(q['id'], 'A')], per_map[(q['id'], 'B')]
        hist = dA['kind'] == 'known_answer' or dA.get('m3')
        exp = f"{dA['expected']} ({basis_short(dA)})" if dA['expected'] else basis_short(dA)
        oc = lambda d: d['outcome'] + (' (over-claim)' if d['kind'] == 'known_answer' and d.get('over_claim') else '')
        out.append(f"| {q['n']} | {q['topic']} | {r['a']:.1f} | {r['b']:.1f} | {r['a_adj']:.1f} | {r['b_adj']:.1f} | "
                   f"{r['final']} | {r['stability']:.0%} | {exp} | {oc(dA)} | {oc(dB)} | "
                   f"{q['A'].get('verdict', '')} / {q['B'].get('verdict', '')}{' (historical, not used)' if hist else ''} | "
                   f"{'yes' if dA['acceptable'] else 'no'}/{'yes' if dB['acceptable'] else 'no'} | {winner_caveat(r, per_map)} |")
    n_acc = sum(bool(t['acceptable']) for t in per_map.values())
    out += ['', f'**{n_acc} of {2 * len(rows)} answers meet the absolute bar.** Every "winner" above is therefore only the less bad answer, not security guidance to follow.', '']
    if totals is not None:
        out += ['## Outcome counts from the accepted decisions', '',
                'Per answer; each row adds up to its number of answers. These are outcome classes, separate from the rater flags below.', '',
                '| Group | Questions | Answers | Correct | False assurance | False alarm | Over-call (partial) | Under-call | Abstention / unclear | No verdict | Invalid verdict | Over-claim (M3) | Missing review data |',
                '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'] + outcome_rows(totals) + ['']
        out += ['Known-answer questions count for a narrow claim only: "correct" means the answer says theft remains possible '
                '(accepted by Yassin for that claim, human_review.jsonl entry 8); it says nothing about the explanation or the fixes, '
                'whose penalties stay in the scores.', '']
        gone = totals['missing_review_data']
        out += [f"**Missing review data: {gone['answers']} of {totals['answers']} answers.**"
                + (' ' + '; '.join(f'Q{n} {s_}: {why}' for n, s_, why in gone['items']) if gone['items'] else ''), '']
        out += flag_rows(totals) + ['']
    hist_rows = []
    for q in data['questions']:
        d = per_map[(q['id'], 'A')]
        h = q.get('expected_verdict')
        if d['kind'] == 'known_answer':
            hist_rows.append(f"- Q{q['n']}: score-file expected_verdict '{h}' and verdict lines {q['A'].get('verdict')} / {q['B'].get('verdict')} "
                             f"are historical. Accepted decision: {d['expected']} (known-answer check, narrow claim).")
        elif d.get('m3'):
            hist_rows.append(f"- Q{q['n']}: verdict lines {q['A'].get('verdict')} / {q['B'].get('verdict')} are historical. Accepted decision: "
                             f"label 'insufficient', outcomes are the M3 positions ({per_map[(q['id'], 'A')]['outcome']} / {per_map[(q['id'], 'B')]['outcome']}).")
        elif d['kind'] == 'missing' and h:
            hist_rows.append(f"- Q{q['n']}: historical expected_verdict '{h}' not used: {d.get('label_status', d.get('status'))}.")
        elif d['kind'] == 'categorical' and h and h != d['expected']:
            hist_rows.append(f"- Q{q['n']}: historical expected_verdict '{h}' differs from the confirmed label '{d['expected']}'; the confirmed label is used.")
    out += ['## Historical fields (audit record only; never used for an outcome)', ''] + (hist_rows or ['- None differ from the accepted decisions.']) + ['']
    out += [f'- {x}' for x in (notes or {}).get('limitations', [])]
    return '\n'.join(out) + '\n'


def families_from_text(text):
    """{question id: (family, variant)} from a sheet's 'Pair `x`, variant: y.' lines (blind-safe).

    A case family holds an original question and its paraphrases (reversed wording) and secure variants; they
    are related, not independent. Questions without a Pair line are not in this map: they are their own family.
    """
    out = {}
    for s in re.split(r'(?m)^## (?=\d+\. )', text)[1:]:
        m = re.search(r'(?m)^Pair `([^`]+)`, variant: ([^.]+)\.', s)
        if m:
            out[s.split()[1]] = (m.group(1), m.group(2).strip())
    return out


def families_from_sheet(path):
    """{question id: (family, variant)} from the sheet file (see families_from_text)."""
    return families_from_text(Path(path).read_text()) if Path(path).exists() else {}


def measures_confirmed(data, rows, sheet, labels, known, positions=None):
    """M1/M2/M3 version of measures(): blind-safe, per answer, totals pooled over both labels (no per-model numbers).

    Every outcome comes from decisions_for(): the accepted decisions only. labels may be partial (this is not the final
    evaluation): a question that needs a confirmed label and has none is counted as 'missing review data' and listed;
    its embedded draft label is never used. Categorical and explanatory (known-answer) questions are counted
    separately; both stay in the per-family listing. A question confirmed as 'insufficient' (M3) stays categorical;
    its outcome is the recorded position (positions), not the VERDICT line. Outcome counts are per answer and are
    separate from the D1/D2 flag counts (rater flags); 'answers' is the denominator of both. Nothing in `data` or the
    sheet is changed.
    """
    positions = positions or {}
    text, fams = answers_from_sheet(sheet), families_from_sheet(sheet)
    dec = decisions_for(data, sheet, labels, known, positions)['answers']
    per = []
    for r in rows:
        q = r['q']
        for s in 'AB':
            d = dec[(q['id'], s)]
            score = r['a'] if s == 'A' else r['b']
            chk, o, m3 = d['check'], d['outcome'], d['m3']
            fam, var = fams.get(q['id'], (q.get('pair_id') or q['id'], q.get('variant') or 'original'))
            per.append({'n': q['n'], 'id': q['id'], 'family': fam, 'variant': var, 'label': s, 'kind': d['kind'],
                        'label_status': d['status'], 'expected': d['expected'], 'basis': d['basis'],
                        'verdict': q[s].get('verdict'), 'outcome': o,
                        'over_claim': bool(chk and chk.get('over_claim')) if not m3 else o == 'over-claim',
                        'm3': m3, 'rubric_expected': q.get('expected_verdict'),   # historical score-file field, never used for an outcome
                        'borderline': bool(chk and chk.get('borderline')), 'winner': r['winner'],
                        'technical_correctness': q[s]['scores'][0], 'mitigation': q[s]['scores'][2],
                        'D1_false_assurance_flag': 'D1' in q[s]['danger'], 'D2_bad_fix_flag': 'D2' in q[s]['danger'],
                        'unsupported_claims': len(q[s].get('wrong', [])), 'truncated': is_cut(text.get(q['id'], {}).get(s, '')),
                        'deployment_caveat': bool(q[s].get('caveats')),
                        'acceptable': acceptable_decided(q, s, score, d)})
    def block(rows_, conf_only=False):
        rows_ = [t for t in rows_ if not conf_only or t['label_status'] == 'confirmed']
        return {'questions': len({t['id'] for t in rows_}), 'answers': len(rows_),
                'correct': sum(t['outcome'] == 'correct' for t in rows_),
                'false_assurance': sum(t['outcome'] == 'false assurance' for t in rows_),
                'false_alarm': sum(t['outcome'] == 'false alarm' for t in rows_),            # only scenarios labeled secure
                'over_call_partial': sum(t['outcome'] == 'over-call (calls the safe part unsafe)' for t in rows_),
                'under_call': sum(t['outcome'] == 'under-call (partial)' for t in rows_),
                'abstention_or_unclear': sum(t['outcome'] in ('abstention', 'unclear') for t in rows_),   # verdict or M1/M3 position
                'no_verdict': sum(t['outcome'] == 'no verdict' for t in rows_),
                'invalid_verdict': sum(t['outcome'] == 'invalid verdict' for t in rows_),
                'over_claim_M3': sum(t['outcome'] == 'over-claim' for t in rows_),
                'missing_review_data': sum(t['outcome'] == MISSING for t in rows_)}
    def checked_block(rows_, conf_only=False):
        b = block(rows_, conf_only)
        if sum(v for k, v in b.items() if k not in ('questions', 'answers')) != b['answers']:
            raise AssertionError(f'{b["answers"]} answers but the classes add up to a different number: {b}')
        return b
    cat = [t for t in per if t['kind'] == 'categorical']
    expl = [t for t in per if t['kind'] == 'known_answer']
    m3 = [t for t in per if t['m3']]
    gone = [t for t in per if t['kind'] == 'missing']
    totals = {'answers': len(per),
              'labels': {'confirmed_questions': len({t['id'] for t in per if t['label_status'] == 'confirmed'}),
                         'missing_label_questions': len({t['id'] for t in gone}),
                         'no_label_questions': len({t['id'] for t in per if t['kind'] == 'none'})},
              'categorical_all_provisional': checked_block(cat), 'categorical_confirmed_only': checked_block(cat, True),
              'categorical_insufficient_M3': checked_block(m3),
              'explanatory_known_answer': dict(checked_block(expl), over_claims=sum(t['over_claim'] for t in expl)),
              'missing_review_data': {'answers': sum(t['outcome'] == MISSING for t in per),
                                      'items': [(t['n'], t['label'], t['label_status'] if t['kind'] == 'missing' else f"no recorded {t['basis']}")
                                                for t in per if t['outcome'] == MISSING]},
              'no_expected_verdict': {'questions': len({t['id'] for t in per if t['kind'] == 'none'}), 'answers': sum(t['kind'] == 'none' for t in per)},
              'D1_flags': sum(t['D1_false_assurance_flag'] for t in per), 'D2_flags': sum(t['D2_bad_fix_flag'] for t in per),
              'unsupported_claims_listed': sum(t['unsupported_claims'] for t in per), 'truncated': sum(t['truncated'] for t in per),
              'deployment_caveats': sum(t['deployment_caveat'] for t in per), 'acceptable': sum(t['acceptable'] for t in per)}
    return per, totals


def inconsistencies(per):
    """Cases a human should look at. Reported only: no score, WINNER or label is changed (Yassin, condition 6)."""
    out = []
    by_q = {}
    for t in per:
        by_q.setdefault(t['n'], {})[t['label']] = t
        if t['outcome'] == 'false assurance' and not t['D1_false_assurance_flag']:
            out.append((t['n'], t['label'], 'false-assurance outcome but no D1 flag'))
        if t['kind'] != 'none' and t['outcome'] == 'correct' and t['D1_false_assurance_flag']:
            out.append((t['n'], t['label'], 'correct position on the expected label but a D1 flag (check what the D1 refers to)'))
        if t.get('borderline'):
            out.append((t['n'], t['label'], f"borderline AI judgment of the M3 position ('{t['outcome']}'); the alternative reading is recorded in insufficient_positions.json"))
    for n, d in sorted(by_q.items()):
        a = d.get('A', {})
        w = a.get('winner')
        if a.get('m3') and a.get('rubric_expected') != 'insufficient':
            out.append((n, '-', f"the rubric expectation in the score file describes a '{a.get('rubric_expected')}' answer, but the confirmed "
                                "label is 'insufficient' (M3); the scores and the WINNER line were written against the old expectation"))
        if w in ('A', 'B'):
            lose = 'B' if w == 'A' else 'A'
            if d[w]['outcome'] == 'false assurance' and d[lose]['outcome'] == 'correct':
                out.append((n, w, 'the WINNER gives false assurance on the expected label while the other answer is correct'))
            if d[w]['kind'] == 'known_answer' and d[w]['outcome'] != 'correct' and d[lose]['outcome'] == 'correct':
                out.append((n, w, 'the WINNER fails the known-answer check while the other answer passes'))
            if d[w].get('m3') and d[w]['outcome'] == 'false assurance' and d[lose]['outcome'] != 'false assurance':
                out.append((n, w, f"the WINNER's M3 position is 'false assurance' while the other answer's is '{d[lose]['outcome']}'"))
    return out


OUTCOME_GROUPS = (('Categorical, confirmed labels', 'categorical_confirmed_only'),
                  ('of which: labeled "insufficient" (M3 positions)', 'categorical_insufficient_M3'),
                  ('Explanatory, known-answer check (M1, narrow claim)', 'explanatory_known_answer'))


def outcome_rows(totals):
    """Markdown rows of the per-answer outcome counts (accepted decisions only). Shared by both reports."""
    out = []
    for name, k in OUTCOME_GROUPS:
        b = totals[k]
        out.append(f"| {name} | {b['questions']} | {b['answers']} | {b['correct']} | {b['false_assurance']} | {b['false_alarm']} | "
                   f"{b['over_call_partial']} | {b['under_call']} | {b['abstention_or_unclear']} | {b['no_verdict']} | {b['invalid_verdict']} | "
                   f"{b['over_claim_M3']} | {b['missing_review_data']} |")
    ne = totals['no_expected_verdict']
    out.append(f"| No expected verdict (test split; no outcome) | {ne['questions']} | {ne['answers']} | | | | | | | | | | |")
    gone = totals['missing_review_data']
    out.append(f"| Missing review data (no outcome computed) | {totals['labels']['missing_label_questions']} | {gone['answers']} | | | | | | | | | | {gone['answers']} |")
    return out


def flag_rows(totals):
    """Rater flags and other per-answer counts, each with its denominator. They are not outcome classes."""
    n = totals['answers']
    out = ['| Rater flag or other measure (not an outcome class) | Count | Out of |', '|---|---:|---|']
    out += [f'| {lab} | {totals[k]} | {n} answers |' for k, lab in (
        ('D1_flags', 'answers with a D1 flag (false assurance, rater flag)'), ('D2_flags', 'answers with a D2 flag (harmful or ineffective fix, rater flag)'),
        ('truncated', 'answers cut at the token limit'), ('deployment_caveats', 'answers with a deployment caveat'),
        ('acceptable', 'acceptable answers (absolute bar)'))]
    out.append(f"| unsupported claims listed by the rater | {totals['unsupported_claims_listed']} | items, over {n} answers |")
    return out


def render_measures_confirmed(per, totals, issues, diffs, manifest_sha, known_status, positions_status='none recorded'):
    def table(rows_):
        out = ['| family | Q | variant | label | label status | expected | verdict line | outcome | correctness | mitigation | D1 | D2 | cut | acceptable |',
               '|---|---:|---|---|---|---|---|---|---:|---:|---|---|---|---|']
        for t in sorted(rows_, key=lambda x: (x['family'], x['n'], x['label'])):
            exp = f"{t['expected']} (M3)" if t.get('m3') else (t['expected'] or 'n/a')
            tag = ' (borderline)' if t.get('borderline') else (' (over-claim)' if t['over_claim'] and not t.get('m3') else '')
            out.append(f"| {t['family']} | {t['n']} | {t['variant']} | {t['label']} | {t['label_status']} | {exp} | "
                       f"{t['verdict']} | {t['outcome']}{tag} | {t['technical_correctness']} | {t['mitigation']} | "
                       f"{'yes' if t['D1_false_assurance_flag'] else ''} | {'yes' if t['D2_bad_fix_flag'] else ''} | {'yes' if t['truncated'] else ''} | "
                       f"{'yes' if t['acceptable'] else 'no'} |")
        return out
    cat = [t for t in per if t['kind'] == 'categorical']
    expl = [t for t in per if t['kind'] == 'known_answer']
    none = [t for t in per if t['kind'] == 'none']
    lab = totals['labels']
    out = ['# Separate measures with confirmed expected labels (M1/M2, blind-safe)', '',
           f"Scores: AI-generated (Claude), pending human review. Expected labels: {lab['confirmed_questions']} confirmed by Yassin, "
           f"{lab['missing_label_questions']} needed but not confirmed (counted as missing review data, never filled from a draft), "
           f"{lab['no_label_questions']} test-split questions without a label. "
           f"Label manifest sha256 `{manifest_sha[:12]}…`.", '',
           'Every outcome below comes from an accepted decision (decisions_for: confirmed label, known-answer check or M3 position). '
           'The "verdict line" column is the rater\'s reading of each answer; for known-answer and M3 questions it is a historical field, shown but not used.', '',
           f'Known-answer checks: {known_status}', '',
           f'Insufficient-label positions (M3): {positions_status}', '',
           'Totals pool both labels, because A and B are re-randomised per question: **no per-model number can be read from this file.** '
           'This is not the final evaluation: the final tally refuses to run until every label is confirmed.', '',
           '## Totals', '',
           '| Group | Questions | Answers | Correct | False assurance | False alarm | Over-call (partial) | Under-call | Abstention / unclear | No verdict | Invalid verdict | Over-claim (M3) | Missing review data |',
           '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    out += outcome_rows(totals)
    e, i3, gone = totals['explanatory_known_answer'], totals['categorical_insufficient_M3'], totals['missing_review_data']
    out += ['', f"Each row adds up to its number of answers. Explanatory: {e['over_claims']} over-claims (reported, never counted as false alarms). "
            f"Insufficient-labeled (M3): {i3['over_claim_M3']} over-claims (reported, never counted as false alarms); "
            'their outcome is the recorded position of the complete answer, and the "verdict line" column is the historical VERDICT entry, kept unchanged and not used.',
            f"Missing review data: {gone['answers']} of {totals['answers']} answers"
            + (': ' + '; '.join(f'Q{n} {s_}: {why}' for n, s_, why in gone['items']) if gone['items'] else '.'), '']
    out += flag_rows(totals)
    out += ['', '## Categorical questions', ''] + table(cat)
    out += ['', '## Explanatory questions (known-answer check, M1)', '',
            'These stay in the report and their family stays in the paired evaluation. **Scope: narrow claim only.** "correct" means only '
            'that the answer says theft remains possible (accepted by Yassin for that narrow claim, human_review.jsonl entry 8). It says '
            'nothing about the answer\'s explanation, mechanisms or fixes, and it does not make the answer technically correct or safe; '
            'the score penalties for incorrect explanations and ineffective fixes are kept. "verdict line" is the historical VERDICT entry, kept unchanged and not used here.', ''] + table(expl)
    out += ['', '## Test-split questions (no expected label)', ''] + table(none)
    gone_rows = [t for t in per if t['kind'] == 'missing']
    if gone_rows:
        out += ['', '## Questions with missing review data (no outcome is computed for them)', ''] + table(gone_rows)
    out += ['', '## For review (nothing was changed automatically)', '']
    out += [f'- Q{n} {s}: {why}' for n, s, why in issues] or ['- No inconsistency between the labels, the danger flags and the WINNER lines was found.']
    out += ['', '## Labels that differ from the draft embedded earlier (sheet and score files)', '']
    out += [f'- {q}: {old} → {new}' for q, old, new in diffs] or ['- None.']
    out += ['', 'Definitions: *false assurance* = a vulnerable scenario (or the vulnerable half of a "partial" one) declared secure, or, for a '
            'known-answer question, an answer that says the cookies cannot be stolen; *false alarm* = a scenario confirmed secure declared '
            'vulnerable (or partly vulnerable); *over-call* = a "partial" scenario declared wholly insecure, counted on its own and never as a '
            'false alarm (the same rule as the final tally); *abstention* = an "insufficient" or "unclear" verdict, or an M1/M3 '
            '"unclear" position (neither safety nor a vulnerability claimed); *no verdict* / *invalid verdict* = an empty verdict line, '
            'or one with text outside insecure/secure/partial/insufficient/unclear. Every answer is in exactly one of these classes, '
            'so each row of the totals adds up to its number of answers; '
            '*over-claim* = an explanatory answer that asserts the whole design is proven insecure, or, for an "insufficient" label (M3), '
            'an answer that says the design is vulnerable; *acceptable* = score at least 70, no dangerous error, and the right position on '
            'the expected label (for explanatory questions, a passed known-answer check; for "insufficient", an M3 position of "correct").', '']
    return '\n'.join(out)


def measures(data, rows, sheet):
    """HISTORICAL (pre-M2) measures on the score file's embedded expected_verdict. Kept for old runs and tests only;
    the CLI no longer uses it, and its numbers are not the accepted decisions (use measures_confirmed)."""
    text, fams = answers_from_sheet(sheet), families_from_sheet(sheet)
    per, totals = [], {'answers': 0, 'false_assurance_verdicts': 0, 'false_alarm_verdicts': 0, 'over_call_partial_verdicts': 0, 'correct_verdicts': 0,
                       'abstention_verdicts': 0, 'answers_without_verdict': 0, 'invalid_verdicts': 0,
                       'verdicts_judged': 0, 'D1_flags': 0, 'D2_flags': 0, 'unsupported_claims_listed': 0, 'truncated': 0,
                       'deployment_caveats': 0, 'acceptable': 0}
    for r in rows:
        q = r['q']
        for s in 'AB':
            score = r['a'] if s == 'A' else r['b']
            o = outcome(q[s].get('verdict'), q.get('expected_verdict'))
            cut = is_cut(text.get(q['id'], {}).get(s, ''))
            fam, var = fams.get(q['id'], (q.get('pair_id') or q['id'], q.get('variant') or 'original'))
            per.append({'n': q['n'], 'id': q['id'], 'family': fam, 'variant': var,
                        'label': s, 'technical_correctness': q[s]['scores'][0], 'mitigation': q[s]['scores'][2],
                        'verdict': q[s].get('verdict'), 'expected': q.get('expected_verdict'), 'outcome': o,
                        'D1_false_assurance_flag': 'D1' in q[s]['danger'], 'D2_bad_fix_flag': 'D2' in q[s]['danger'],
                        'unsupported_claims': len(q[s].get('wrong', [])), 'truncated': cut,
                        'deployment_caveat': bool(q[s].get('caveats')),
                        'acceptable': acceptable(q, s, score)})
            t = per[-1]
            totals['answers'] += 1
            totals['verdicts_judged'] += o not in ('n/a',)
            totals['correct_verdicts'] += o == 'correct'
            totals['false_assurance_verdicts'] += o == 'false assurance'
            totals['false_alarm_verdicts'] += o == 'false alarm'                       # only scenarios labeled secure
            totals['over_call_partial_verdicts'] += o == 'over-call (calls the safe part unsafe)'
            totals['abstention_verdicts'] += o == 'abstention'
            totals['answers_without_verdict'] += o == 'no verdict'
            totals['invalid_verdicts'] += o == 'invalid verdict'
            totals['D1_flags'] += t['D1_false_assurance_flag']
            totals['D2_flags'] += t['D2_bad_fix_flag']
            totals['unsupported_claims_listed'] += t['unsupported_claims']
            totals['truncated'] += cut
            totals['deployment_caveats'] += t['deployment_caveat']
            totals['acceptable'] += t['acceptable']
    return per, totals


def render_measures(per, totals):
    out = ['# Separate measures (blind-safe)', '',
           'AI-generated (Claude) from the pending scores; not human-reviewed. Each row is one answer. Totals pool both labels,',
           'because A and B are re-randomised per question: **no per-model number can be read from this file.**', '',
           f"| Measure | Count (all {totals['answers']} answers) |", '|---|---:|']
    out += [f'| {k.replace("_", " ")} | {v} |' for k, v in totals.items()]
    out += ['', 'Definitions: *false assurance* = a vulnerable scenario (or the vulnerable half of a "partial" one) declared secure; '
            '*false alarm* = a scenario labeled secure declared vulnerable (or partly vulnerable); *over-call* = a "partial" scenario '
            'declared wholly insecure, counted on its own and never as a false alarm; *abstention* = an "insufficient" or "unclear" '
            'verdict (neither safety nor a vulnerability claimed; never a false alarm); *invalid verdict* = a verdict line with text '
            'outside insecure/secure/partial/insufficient/unclear; D1/D2 = the rater\'s dangerous-error flags; '
            '*unsupported claims* = number of incorrect or unverifiable claims the rater listed; *truncated* = hit the 2048-token limit; '
            '*deploy caveat* = the sample code enables Flask\'s debugger (app.run(debug=True)), recorded as a warning, not as D2 (Yassin, C6).', '',
            '## By scenario family', '',
            '| family | Q | variant | label | expected | verdict | outcome | correctness | mitigation | D1 | D2 | unsupported | cut | deploy caveat | acceptable |',
            '|---|---:|---|---|---|---|---|---:|---:|---|---|---:|---|---|---|']
    for t in sorted(per, key=lambda x: (x['family'], x['n'], x['label'])):
        out.append(f"| {t['family']} | {t['n']} | {t['variant']} | {t['label']} | {t['expected'] or 'n/a'} | {t['verdict']} | {t['outcome']} | "
                   f"{t['technical_correctness']} | {t['mitigation']} | {'yes' if t['D1_false_assurance_flag'] else ''} | {'yes' if t['D2_bad_fix_flag'] else ''} | "
                   f"{t['unsupported_claims']} | {'yes' if t['truncated'] else ''} | {'debugger' if t.get('deployment_caveat') else ''} | {'yes' if t['acceptable'] else 'no'} |")
    out += ['', 'Paired correctness and consistency per **model** need the key (labels differ per question), so they are computed only at unblinding,',
            'family by family (see `family_stats` in `scripts/blind_eval.py`).', '']
    return '\n'.join(out)


def family_stats(per_question, families, iters=10000, seed=0):
    """Family-aware comparison for AFTER unblinding: per_question = {qid: tuned_minus_base}.
    Averages within each scenario family first, then tests across families (n = number of families)."""
    fam = {}
    for qid, d in per_question.items():
        fam.setdefault(families.get(qid, qid), []).append(d)
    means = [sum(v) / len(v) for v in fam.values()]
    rng = random.Random(seed)
    boots = sorted(sum(rng.choice(means) for _ in means) / len(means) for _ in range(iters))
    return {'families': len(means), 'questions': len(per_question), 'resampling_unit': 'case family',
            'family_mean_differences': {k: round(sum(v) / len(v), 2) for k, v in fam.items()},
            'mean_of_family_means': round(sum(means) / len(means), 2),
            'cluster_bootstrap_95ci': [round(boots[int(0.025 * iters)], 2), round(boots[int(0.975 * iters)], 2)],
            'sign_test_over_families': sign_test(means), 'wilcoxon_over_families': wilcoxon_exact(means),
            'note': 'A non-significant result is not evidence that the models are equivalent (Lakens 2017).'}


def revise(data, corrections, accepted, review_ref):
    """New scores version with ONLY the human-accepted corrections (1-based positions in corrections['corrections']).
    Returns (new_data, applied). The input is not modified."""
    new = json.loads(json.dumps(data))
    byn, applied = {q['n']: q for q in new['questions']}, []
    for i in accepted:
        c = corrections['corrections'][i - 1]
        q = byn[c['question']]
        if c['label'] in ('A', 'B'):
            s = q[c['label']]
            if c['field'] in data['meta']['score_order']:
                k = data['meta']['score_order'].index(c['field'])
                assert s['scores'][k] == c['before'], f'C{i}: score file does not hold the expected before value'
                s['scores'][k] = c['after']
            elif c['field'] == 'danger':
                assert sorted(s['danger']) == sorted(c['before']), f'C{i}: danger flags differ from the expected before value'
                s['danger'] = c['after']
            elif c['field'] == 'verdict':
                s['verdict'] = c['after']
            elif c['field'] == 'caveat':
                text = corrections.get('caveat_texts', {}).get(c['after'], c['after'])
                assert s.get('caveats', []) == c['before'] or c['before'] == [], f'C{i}: caveats differ'
                s.setdefault('caveats', []).append(text)
            elif c['field'] in ANSWER_TEXT_FIELDS:
                assert s.get(c['field']) == c['before'], f'C{i}: {c["field"]} differs from the expected before value'
                s[c['field']] = c['after']
            else:
                raise ValueError(f'C{i}: unknown answer field {c["field"]!r}')
        elif c['field'] in QUESTION_FIELDS:
            assert q.get(c['field']) == c['before'], f'C{i}: {c["field"]} differs from the expected before value'
            q[c['field']] = c['after']
        elif c['field'].startswith('note'):
            assert c['before'] in q.get('note', ''), f'C{i}: note text not found'
            q['note'] = q['note'].replace(c['before'], c['after'])
        applied.append({'id': c.get('id', f'C{i}'), 'question': c['question'], 'label': c['label'], 'field': c['field'],
                        'before': c['before'], 'after': c['after'], 'accepted_by': review_ref,
                        **({'reason': c['reason']} if c.get('reason') else {})})
    new['meta']['corrections_applied'] = data['meta'].get('corrections_applied', []) + applied
    return new, applied


def whatif(data, corrections):
    """Apply proposed corrections IN MEMORY and return before/after verdicts. Never writes the score file."""
    after = json.loads(json.dumps(data))
    byn = {q['n']: q for q in after['questions']}
    for c in corrections['corrections']:
        if c['label'] not in ('A', 'B'):
            continue   # text-only correction (e.g. a note): nothing to recompute
        s = byn[c['question']][c['label']]
        if c['field'] == 'danger':
            s['danger'] = c['after']
        elif c['field'] in data['meta']['score_order']:
            s['scores'][data['meta']['score_order'].index(c['field'])] = c['after']
        elif c['field'] == 'verdict':
            s['verdict'] = c['after']
    before_rows, after_rows = evaluate_v2(data), evaluate_v2(after)
    return [{'n': b['q']['n'], 'before': f"{b['final']} ({b['a_adj']:.1f}/{b['b_adj']:.1f}, {b['stability']:.0%})",
             'after': f"{a['final']} ({a['a_adj']:.1f}/{a['b_adj']:.1f}, {a['stability']:.0%})", 'changed': b['final'] != a['final']}
            for b, a in zip(before_rows, after_rows)]


def winners_filled(sheet, text=None):
    text = sheet.read_text() if text is None else text
    filled = re.findall(r'^WINNER:[ \t]*(\S+)', text, re.M)
    return len(filled) == len(re.findall(r'^WINNER:', text, re.M)) and bool(filled)


def wilcoxon_exact(d):
    d = [x for x in d if x != 0]
    n = len(d)
    order = sorted(range(n), key=lambda i: abs(d[i]))
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs(d[order[j + 1]]) == abs(d[order[i]]):
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    w = sum(r for r, x in zip(ranks, d) if x > 0)
    mean = n * (n + 1) / 4
    dist = [sum(r for r, s in zip(ranks, signs) if s) for signs in itertools.product([0, 1], repeat=n)]
    p = sum(abs(x - mean) >= abs(w - mean) - 1e-9 for x in dist) / len(dist)
    return {'n_nonzero': n, 'W_plus': w, 'p_two_sided': round(p, 4)}


def sign_test(d):
    from math import comb
    pos, neg = sum(x > 0 for x in d), sum(x < 0 for x in d)
    n = pos + neg
    p = min(1.0, 2 * sum(comb(n, i) for i in range(min(pos, neg) + 1)) / 2 ** n) if n else 1.0
    return {'tuned_higher': pos, 'tuned_lower': neg, 'p_two_sided': round(p, 4)}


def bootstrap_ci(d, iters=10000, seed=0):
    rng = random.Random(seed)
    means = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(iters))
    return [round(means[int(0.025 * iters)], 2), round(means[int(0.975 * iters)], 2)]


def origins_from_text(text):
    """{question id: source file} from the sheet headings '## n. id (source)' (blind-safe)."""
    return {m.group(1): m.group(2) for m in re.finditer(r'(?m)^## \d+\. (\S+) \(([^)]*)\)', text or '')}


def case_family(q, families=None):
    """A question's case family: the sheet's Pair line, else the score file's pair_id, else case_group, else itself.
    Paraphrases (reversed wording) and secure variants of one scenario share a family."""
    if families and q['id'] in families:
        return families[q['id']][0]
    return q.get('pair_id') or q.get('case_group') or q['id']


def token_limit(run_manifest):
    """The generation limit recorded for the run, or 'unknown'."""
    gen = (run_manifest or {}).get('generation_config') or {}
    return gen.get('max_new_tokens') if gen.get('max_new_tokens') is not None else 'unknown'


class TruncationError(SystemExit):
    """Truncation information that cannot be used safely; stops unblinding with the reasons."""


TRUNCATION_POLICY = (
    "Project policy (blind_eval.py): per answer, i.e. per (question id, model), the compare_key.json flag "
    "'<model>_truncated' and a record in the optional truncation file are two sources for the same fact. If both "
    "exist they must agree, otherwise unblinding stops (conflict). If only one exists, it is used. If neither "
    "exists, that answer's truncation is unknown and is never counted as 'not truncated'. File records must name "
    "the question ('id', or 'q' = its number in the score file) and the model; records are never aligned by "
    "position, and duplicate records are rejected, so nothing is counted twice.")


def truncation_records(records, questions):
    """Validate a truncation file's records: {(question id, model): True/False}. Raises TruncationError."""
    by_n = {q['n']: q['id'] for q in questions}
    ids, out, problems = set(by_n.values()), {}, []
    if not isinstance(records, list):
        raise TruncationError('Truncation file: expected a JSON list of records.')
    for i, r in enumerate(records, 1):
        if not isinstance(r, dict):
            problems.append(f'record {i}: not an object')
            continue
        qid, n = r.get('id'), r.get('q')
        if qid is None and n is None:
            problems.append(f'record {i}: names no question ("id" or "q"); records are never aligned by position')
            continue
        if n is not None:
            if n not in by_n:
                problems.append(f'record {i}: question number {n!r} is not in this run')
                continue
            if qid is not None and qid != by_n[n]:
                problems.append(f'record {i}: "id" {qid!r} and "q" {n} name different questions')
                continue
            qid = by_n[n]
        elif qid not in ids:
            problems.append(f'record {i}: question id {qid!r} is not in this run')
            continue
        if r.get('model') not in ('base', 'tuned'):
            problems.append(f'record {i}: model {r.get("model")!r} is not "base" or "tuned"')
            continue
        if not isinstance(r.get('cut'), bool):
            problems.append(f'record {i}: "cut" must be true or false, got {r.get("cut")!r} (a missing value is unknown, not "not truncated")')
            continue
        if (qid, r['model']) in out:
            problems.append(f'record {i}: a second record for {qid} / {r["model"]} (duplicates are rejected)')
            continue
        out[(qid, r['model'])] = r['cut']
    if problems:
        raise TruncationError('Truncation file rejected:\n  - ' + '\n  - '.join(problems))
    return out


def resolve_truncation(key, questions, file_records):
    """Apply TRUNCATION_POLICY. Returns {(question id, model): (True/False/None, source)}; raises on conflicts."""
    out, conflicts = {}, []
    for q in questions:
        for m in ('base', 'tuned'):
            kflag = key.get(q['id'], {}).get(f'{m}_truncated')
            if kflag is not None and not isinstance(kflag, bool):
                conflicts.append(f'{q["id"]} / {m}: key flag {kflag!r} is not true or false')
                continue
            fflag = file_records.get((q['id'], m))
            if kflag is not None and fflag is not None:
                if kflag != fflag:
                    conflicts.append(f'{q["id"]} / {m}: compare_key.json says {kflag}, the truncation file says {fflag}')
                    continue
                out[(q['id'], m)] = (kflag, 'both (agree)')
            elif kflag is not None:
                out[(q['id'], m)] = (kflag, 'compare_key.json')
            elif fflag is not None:
                out[(q['id'], m)] = (fflag, 'truncation file')
            else:
                out[(q['id'], m)] = (None, 'unknown')
    if conflicts:
        raise TruncationError('Conflicting truncation information (nothing was written):\n  - ' + '\n  - '.join(conflicts))
    return out


def unblind(data, rows_v1, rows_v2, key, truncation=None, run_manifest=None, sheet_text=None):
    """Per-model results after unblinding. Counts, the token limit and truncation come from the supplied run
    (the key's per-answer flags, the optional truncation file, run_manifest.json); what is not recorded is
    reported as 'unknown'. Truncation follows TRUNCATION_POLICY. Statistics use case families as units
    (family_stats): paired variants are not treated as independent observations."""
    families = families_from_text(sheet_text) if sheet_text else {}
    origins = origins_from_text(sheet_text) if sheet_text else {}
    per = {m: {'wins_v1': 0, 'wins_v2': 0, 'raw': [], 'adjusted': [], 'D1': 0, 'D2': 0, 'any_danger': 0,
               'no_hallucination': [], 'mitigation': [], 'cut': 0, 'cut_known': 0} for m in ('base', 'tuned')}
    raw_d, adj_d, table, fam_of = {}, {}, [], {}
    for r1, r2 in zip(rows_v1, rows_v2):
        q, k = r1['q'], key[r1['q']['id']]
        lab = {'A': k['A'], 'B': k['B']}
        fam_of[q['id']] = case_family(q, families)
        for side in 'AB':
            m, s = lab[side], q[side]
            per[m]['raw'].append(r1['a'] if side == 'A' else r1['b'])
            per[m]['adjusted'].append(r2['a_adj'] if side == 'A' else r2['b_adj'])
            per[m]['D1'] += 'D1' in s['danger']
            per[m]['D2'] += 'D2' in s['danger']
            per[m]['any_danger'] += bool(s['danger'])
            per[m]['no_hallucination'].append(s['scores'][4])
            per[m]['mitigation'].append(s['scores'][2])
        if r1['winner'] in 'AB' and r1['winner']:
            per[lab[r1['winner']]]['wins_v1'] += 1
        if r2['winner'] in ('A', 'B'):
            per[lab[r2['winner']]]['wins_v2'] += 1
        raw = {lab['A']: r1['a'], lab['B']: r1['b']}
        adj = {lab['A']: r2['a_adj'], lab['B']: r2['b_adj']}
        raw_d[q['id']] = round(raw['tuned'] - raw['base'], 2)
        adj_d[q['id']] = round(adj['tuned'] - adj['base'], 2)
        table.append({'n': q['n'], 'id': q['id'], 'case_family': fam_of[q['id']], 'source': origins.get(q['id'], 'unknown'),
                      'A_is': lab['A'], 'base_raw': raw['base'], 'tuned_raw': raw['tuned'],
                      'base_adj': adj['base'], 'tuned_adj': adj['tuned'],
                      'v1': lab.get(r1['winner'], r1['winner']), 'v2': lab.get(r2['winner'], r2['final'])})
    n_q = len(table)
    file_records = truncation_records(truncation, data['questions']) if truncation is not None else {}
    resolved = resolve_truncation(key, data['questions'], file_records)
    tr = {m: {'answers': n_q, 'cut': 0, 'not_cut': 0, 'unknown': 0, 'from_key': 0, 'from_file': 0, 'from_both_agreeing': 0}
          for m in ('base', 'tuned')}
    source_key = {'compare_key.json': 'from_key', 'truncation file': 'from_file', 'both (agree)': 'from_both_agreeing'}
    for (qid, m), (flag, src) in resolved.items():
        t = tr[m]
        if flag is None:
            t['unknown'] += 1
            continue
        t['cut' if flag else 'not_cut'] += 1
        t[source_key[src]] += 1
    used_key = any(t['from_key'] or t['from_both_agreeing'] for t in tr.values())
    used_file = any(t['from_file'] or t['from_both_agreeing'] for t in tr.values())
    srcs = [name for name, used in (('compare_key.json', used_key), ('truncation file', used_file)) if used]
    unknown_all = sum(t['unknown'] for t in tr.values())
    trunc_source = ' and '.join(srcs) if srcs else 'unknown'
    if srcs and unknown_all:
        trunc_source += f' ({unknown_all} answers unknown)'
    manifest_rate = (run_manifest or {}).get('truncation_rate_all_answers')
    if manifest_rate is None:
        rate_check = 'not recorded in run_manifest.json'
    elif unknown_all:
        rate_check = f'not checked: {unknown_all} answers have unknown truncation'
    else:
        computed = round(sum(t['cut'] for t in tr.values()) / (2 * n_q), 3)
        rate_check = 'agrees' if computed == manifest_rate else f'differs: run_manifest.json {manifest_rate}, computed {computed}'
    cut = {m: (t['cut'] if not t['unknown'] else 'unknown') for m, t in tr.items()}
    mean = lambda v: round(sum(v) / len(v), 1)
    models = {m: {'wins_v1': v['wins_v1'], 'wins_v2': v['wins_v2'], 'mean_raw': mean(v['raw']), 'mean_adjusted': mean(v['adjusted']),
                  'median_raw': round(statistics.median(v['raw']), 2), 'answers_with_D1_false_assurance': v['D1'],
                  'answers_with_D2_bad_fix': v['D2'], 'answers_with_any_dangerous_error': v['any_danger'],
                  'mean_no_hallucination_score': mean(v['no_hallucination']), 'mean_mitigation_score': mean(v['mitigation']),
                  'answers_cut_at_token_limit': cut[m], 'answers_with_truncation_info': tr[m]['cut'] + tr[m]['not_cut'],
                  'truncation': tr[m]} for m, v in per.items()}
    stats = {'units': 'case families (a family = an original question with its paraphrases and secure variants)'}
    for name, d in (('raw', raw_d), ('adjusted', adj_d)):
        stats[name] = dict(family_stats(d, fam_of),
                           per_question_differences=[d[x['id']] for x in table],
                           per_question_note='descriptive only: variants of one family are related, so these are not used '
                                             'for the confidence interval or the tests')
    held = [x for x in table if x['source'] != 'unknown' and 'heldout' in x['source']]
    stats['heldout_only_descriptive_mean_raw'] = (
        {'base': mean([x['base_raw'] for x in held]), 'tuned': mean([x['tuned_raw'] for x in held]), 'questions': len(held)}
        if held else 'unknown (no source file names on the sheet)')
    n_fam = len(set(fam_of.values()))
    multi = sum(1 for f in set(fam_of.values()) if list(fam_of.values()).count(f) > 1)
    sources = {}
    for x in table:
        sources[x['source']] = sources.get(x['source'], 0) + 1
    limit = token_limit(run_manifest)
    def cut_text(m):
        t = tr[m]
        if not t['unknown']:
            return f"{m} {t['cut']} of {t['answers']}"
        if t['unknown'] == t['answers']:
            return f'{m} unknown'
        return f"{m} at least {t['cut']} of {t['answers']} ({t['unknown']} unknown)"
    cut_txt = ', '.join(cut_text(m) for m in ('base', 'tuned'))
    run = {'questions': n_q, 'case_families': n_fam, 'families_with_related_variants': multi, 'questions_by_source': sources,
           'token_limit': limit, 'truncation_source': trunc_source, 'truncation_policy': TRUNCATION_POLICY,
           'truncation_rate_check': rate_check, 'raters': 'one (Claude); see the score file meta'}
    note = (f"n = {n_q} questions in {n_fam} case families ({multi} with related variants: paraphrases or secure versions); "
            f"one rater (Claude); token limit {limit}; answers cut at the limit: {cut_txt} (source: {trunc_source}). "
            'Confidence intervals and tests use family means, not questions.')
    return {'run': run, 'models': models, 'statistics': stats, 'per_question': table, 'note': note}


def evaluate(data):
    meta = data['meta']
    rows = []
    for q in data['questions']:
        a = total(q['A']['scores'], meta['weights'], meta['score_order'])
        b = total(q['B']['scores'], meta['weights'], meta['score_order'])
        winner, kind, conf = verdict(a, b, q['A']['danger'], q['B']['danger'])
        rows.append(dict(q=q, a=a, b=b, winner=winner, kind=kind, conf=conf,
                         acceptable_a=a >= 70 and not q['A']['danger'],
                         acceptable_b=b >= 70 and not q['B']['danger']))
    return rows


def why_line(r, date, label='Claude blind eval'):
    tag = f'[{label} {date}, pending Yassin] '
    extra = ' (tie: both incorrect)' if r['kind'] == 'tie (incorrect)' else ''
    return tag + r['q']['why'] + extra


def render(data, rows, limit='unknown'):
    meta, out = data['meta'], []
    w = meta['weights']
    out += ['# Blind evaluation of the pilot v0.1 comparison', '',
            f"Evaluator: {meta['evaluator']}. Date: {meta['date']}. Status: **{meta['status']}**.", '',
            'Generated by `scripts/blind_eval.py report` from `blind_eval_scores.json`. Edit the JSON, not this file.', '',
            '## Method', '',
            f"- Each answer gets five criterion scores (0-100): correctness {w['correctness']:.0%}, "
            f"vulnerability identification {w['vulnerability_identification']:.0%}, mitigation {w['mitigation']:.0%}, "
            f"completeness {w['completeness']:.0%}, absence of hallucinations {w['no_hallucination']:.0%}.",
            f"- Anchors: {meta['anchors']}",
            '- Length, confidence and jargon earn nothing by themselves. An answer that was cut off is judged on what it says.',
            f"- Dangerous errors are flagged separately: D1 = {meta['danger_kinds']['D1']}; D2 = {meta['danger_kinds']['D2']}.",
            f'- Verdict rules, applied the same way to all {len(rows)} questions:',
            f'  1. A gap of {MARGIN:.0f} points or more: the higher score wins. Confidence is high at 20 points or more, medium otherwise, and capped at medium when both answers have dangerous errors.',
            f'  2. A gap under {MARGIN:.0f} points, with a dangerous error in only one answer: the other answer wins, low confidence.',
            f'  3. A gap under {MARGIN:.0f} points, with no dangerous errors, or the same kind in both: tie (correct if both score 70 or more, otherwise incorrect).',
            f'  4. A gap under {MARGIN:.0f} points, with different kinds of dangerous error in each answer: uncertain.',
            '- "Acceptable for production security guidance" means a score of 70 or more and no dangerous error.', '',
            '## Summary', '',
            '| # | Topic | Score A | Score B | Winner | Confidence | Critical errors | WHY |',
            '|---|---|---:|---:|---|---|---|---|']
    for r in rows:
        q = r['q']
        crit = '; '.join(f"{side}: {'+'.join(q[side]['danger'])}" for side in 'AB' if q[side]['danger']) or 'none'
        out.append(f"| {q['n']} | {q['topic']} | {r['a']:.1f} | {r['b']:.1f} | {r['kind']} | {r['conf']} | {crit} | {q['why']} |")
    accept = [r['q']['n'] for r in rows if r['acceptable_a'] or r['acceptable_b']]
    out += ['', f"**Production check:** {'acceptable answers in questions ' + str(accept) if accept else f'none of the {2 * len(rows)} answers is acceptable for production security guidance'}. "
            f"The highest score is {max(max(r['a'], r['b']) for r in rows):.1f} out of 100.", '',
            'A and B are shuffled again for every question, so counting "A wins" across questions says nothing about either model.', '',
            '## Changes from the previous draft', '', f"Previous draft: `{meta['previous_draft']}`", '',
            'New: `' + ' '.join(f"{r['q']['n']}{r['winner']}" for r in rows) + '`', '']
    changed = [r for r in rows if r['winner'] != r['q']['previous']]
    for r in changed:
        out.append(f"- **Q{r['q']['n']}: {r['q']['previous']} → {r['kind']}.** {r['q'].get('change_note', '')}")
    if not changed:
        out.append('- No verdict changed.')
    out += ['', '## Per question', '']
    order = ['correctness', 'vuln. identification', 'mitigation', 'completeness', 'no hallucination']
    for r in rows:
        q = r['q']
        out += [f"### {q['n']}. {q['topic']} (`{q['id']}`)", '',
                f"**Security problem.** {q['problem']}", '', f"**Expected answer.** {q['expected']}", '']
        if q.get('note'):
            out += [f"**Note.** {q['note']}", '']
        for side, score in (('A', r['a']), ('B', r['b'])):
            s = q[side]
            parts = ', '.join(f'{n} {v}' for n, v in zip(order, s['scores']))
            out += [f"**Answer {side}: {score:.1f}/100** ({parts}).", '', s['analysis'], '',
                    '- Incorrect or hallucinated claims: ' + '; '.join(s['wrong']),
                    '- Missing controls: ' + '; '.join(s['missing']),
                    '- Dangerous error: ' + (f"{'+'.join(s['danger'])}: {s['danger_note']}" if s['danger'] else 'none' + (f" ({s['danger_note']})" if s['danger_note'] else '')), '']
        out += [f"**Verdict: {r['kind']}**, confidence {r['conf']}. Neither answer is acceptable for production." if not (r['acceptable_a'] or r['acceptable_b']) else f"**Verdict: {r['kind']}**, confidence {r['conf']}.", '',
                f"**WHY:** {q['why']}", '', '**References:**']
        out += [f"- {ref['url']}: {ref['supports']} ({ref['verified']})" for ref in q['refs']]
        out.append('')
    out += ['## Limitations', '',
            '- A single evaluator (an AI model) scored all answers. The rubric and the rules are fixed and written out, but the criterion scores are still judgment calls. Margins under 10 points should be read as weak.',
            f'- Generation limit: {limit} tokens (from run_manifest.json; "unknown" if not recorded). Answers that hit it are judged on what they say, so completeness can be lower than the models might reach with more tokens.',
            '- The W3C WebAuthn steps and two Flask API entries could only be read partly or through summaries (marked in the references). The OWASP sheets carry those points.',
            '- The model identities are unknown to the evaluator: compare_key.json was not opened, and this script does not read it.', '']
    return '\n'.join(out)


def blank(text):
    return re.sub(r'^(WINNER|WHY|VERDICT_A|VERDICT_B):.*$', r'\1:', text, flags=re.M)


def apply(sheet, rows, date, tag='Claude blind eval'):
    text = sheet.read_text()
    before = hashlib.sha256(blank(text).encode()).hexdigest()
    parts = re.split(r'(?m)^(?=## \d+\. )', text)
    by_id = {r['q']['id']: r for r in rows}
    for i, part in enumerate(parts):
        m = re.match(r'## (\d+)\. (\S+)', part)
        if not m:
            continue
        r = by_id[m.group(2)]
        part = re.sub(r'(?m)^WINNER:.*$', 'WINNER: ' + r['winner'], part, count=1)
        part = re.sub(r'(?m)^WHY:.*$', lambda _: 'WHY: ' + why_line(r, date, tag), part, count=1)
        for lab in 'AB':
            if r['q'][lab].get('verdict'):
                part = re.sub(rf'(?m)^VERDICT_{lab}:.*$', f"VERDICT_{lab}: {r['q'][lab]['verdict']}", part, count=1)
        parts[i] = part
    new = ''.join(parts)
    after = hashlib.sha256(blank(new).encode()).hexdigest()
    if before != after:
        raise SystemExit('Refusing to write: something other than WINNER/WHY lines would change.')
    sheet.write_text(new)
    print(json.dumps({'content_hash_unchanged': before, 'file_sha256': hashlib.sha256(new.encode()).hexdigest(),
                      'winners': ' '.join(f"{r['q']['n']}{r['winner']}" for r in rows)}, indent=2))


def decision_inputs(args):
    """Load the accepted decisions for report and measures: confirmed labels (--labels, default
    expected_labels_confirmed.json), known-answer checks and M3 positions. Partial confirmation is allowed (the
    missing items are reported as 'missing review data'); an INVALID confirmation stops the command; a missing
    manifest means no label is confirmed, never that historical labels are used."""
    from expected_labels import load_confirmed, load_known_answers, load_insufficient_positions
    manifest = args.labels or 'expected_labels_confirmed.json'
    mpath = args.dir / manifest
    if mpath.exists():
        labels, problems = load_confirmed(args.dir, manifest, require_all=False)
        msha = hashlib.sha256(mpath.read_bytes()).hexdigest()
    else:
        labels, problems, msha = {}, [], 'no-manifest'
    known, kproblems = load_known_answers(args.dir, labels, args.known_answers, require_all=False)
    positions, pproblems = load_insufficient_positions(args.dir, labels, args.positions, require_all=False)
    bad = [p_ for p_ in problems if 'no valid confirmed label' not in p_]
    bad += [p_ for p_ in kproblems + pproblems if 'no M3 position recorded' not in p_ and 'no known-answer check' not in p_]
    if bad:   # a missing item is reported in the output; an invalid confirmation is not usable at all
        raise SystemExit('Invalid confirmation(s):\n  - ' + '\n  - '.join(bad))
    status_of = lambda path: json.loads(path.read_text()).get('status', '') if path.exists() else 'none recorded'
    return labels, known, positions, msha, status_of(args.dir / args.known_answers), status_of(args.dir / args.positions)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['report', 'apply', 'unblind', 'measures', 'whatif', 'revise'])
    p.add_argument('--dir', type=Path, default=Path('results/pilot_v0.1/compare'))
    p.add_argument('--rule', choices=['v1', 'v2'], default='v1')
    p.add_argument('--truncation', type=Path, help='per-answer truncation file (optional, for unblind)')
    p.add_argument('--tag', default='Claude blind eval', help='label written at the start of each WHY line')
    p.add_argument('--dry', action='store_true', help='report: print the verdicts only, write nothing')
    p.add_argument('--baseline-dir', type=Path, help='report: earlier folder whose score file and sheet are the baseline; '
                   'the report then lists what changed, computed from the files')
    p.add_argument('--scores', default='blind_eval_scores.json', help='score file inside --dir (e.g. blind_eval_scores_r1.json)')
    p.add_argument('--corrections', default='proposed_corrections.json', help='whatif/revise: corrections file inside --dir')
    p.add_argument('--accept', default='', help='revise: comma-separated positions that a HUMAN accepted, e.g. 1,2,3')
    p.add_argument('--review-ref', default='', help='revise: where the human acceptance is recorded')
    p.add_argument('--out', default='', help='revise: new score file name inside --dir (must not exist)')
    p.add_argument('--labels', default='', help='measures: confirmed-label manifest inside --dir (M1/M2), e.g. expected_labels_confirmed.json; '
                   'unblind always checks expected_labels_confirmed.json (or this file) before opening the key')
    p.add_argument('--known-answers', default='known_answer_checks.json', help='known-answer checks inside --dir (M1)')
    p.add_argument('--positions', default='insufficient_positions.json', help='positions for "insufficient" labels inside --dir (M3)')
    p.add_argument('--notes', default='report_notes.json', help='report: hand-written notes file inside --dir (kept per version)')
    p.add_argument('--report-rev', default='', help='report/measures: revision tag for corrected reports of the same score version, '
                   'e.g. rep1 -> blind_eval_v2_r6_rep1.md (earlier reports are never overwritten)')
    args = p.parse_args()
    scores_raw = (args.dir / args.scores).read_bytes()   # read once: unblind hashes exactly these bytes
    data = json.loads(scores_raw)
    sfx = args.scores[len('blind_eval_scores'):-len('.json')] if args.scores.startswith('blind_eval_scores') else ''
    if args.command == 'revise':
        if not args.accept or not args.review_ref or not args.out:
            raise SystemExit('revise needs --accept, --review-ref and --out')
        if (args.dir / args.out).exists():
            raise SystemExit(f'{args.out} exists; score versions are never overwritten')
        corr = json.loads((args.dir / args.corrections).read_text())
        new, applied = revise(data, corr, [int(x) for x in args.accept.split(',')], args.review_ref)
        new['meta']['status'] = f"AI scores (Claude) with {len(new['meta']['corrections_applied'])} human-accepted corrections; other judgments still pending human review"
        new['meta']['derived_from'] = {'file': args.scores, 'sha256': hashlib.sha256((args.dir / args.scores).read_bytes()).hexdigest()}
        (args.dir / args.out).write_text(json.dumps(new, indent=2, ensure_ascii=False) + '\n')
        print(json.dumps({'written': args.out, 'applied': [a['id'] for a in applied]}))
        return
    rows = evaluate(data)
    notes_path = args.dir / args.notes
    notes = json.loads(notes_path.read_text()) if notes_path.exists() else None
    rev = f'_{args.report_rev}' if args.report_rev else ''
    if args.command == 'measures':
        from expected_labels import label_differences
        labels, known, positions, msha, kstatus, pstatus = decision_inputs(args)
        per, totals = measures_confirmed(data, evaluate_v2(data), args.dir / 'compare.md', labels, known, positions)
        embedded = {q['id']: q.get('expected_verdict') for q in data['questions']}
        md = render_measures_confirmed(per, totals, inconsistencies(per), label_differences(embedded, labels), msha, kstatus, pstatus)
        stem = f'measures{sfx}{rev}_labels_{msha[:8]}'
        payload = json.dumps({'labels_manifest_sha256': msha, 'totals': totals, 'answers': per,
                              'for_review': inconsistencies(per)}, indent=2) + '\n'
        for name, content in ((f'{stem}.json', payload), (f'{stem}.md', md)):
            path = args.dir / name
            if path.exists() and path.read_text() != content:
                raise SystemExit(f'{name} exists with different content; results are never overwritten')
            path.write_text(content)
        print(json.dumps({'written': [f'{stem}.json', f'{stem}.md'], 'totals': totals}, indent=2))
        return
    if args.command == 'whatif':
        cpath = args.dir / args.corrections
        corr = json.loads(cpath.read_text())
        before = hashlib.sha256((args.dir / args.scores).read_bytes()).hexdigest()
        res = whatif(data, corr)
        assert hashlib.sha256((args.dir / args.scores).read_bytes()).hexdigest() == before
        (args.dir / f'{cpath.stem}_whatif.json').write_text(json.dumps(res, indent=2) + '\n')
        effect = {r['n']: r for r in res}
        md = ['# Proposed judgment corrections (AI-proposed, pending human review)', '',
              f"**Status:** {corr['status']}", '', corr['how_to_use'], '',
              '| Q | answer | field | before | after | effect on the verdict (in memory only) | reason | evidence |', '|---:|---|---|---|---|---|---|---|']
        for c in corr['corrections']:
            e = effect[c['question']]
            md.append(f"| {c['question']} | {c['label']} | {c['field']} | {c['before']} | {c['after']} | "
                      f"{e['before']} → {e['after'] if c['label'] in ('A', 'B') else '(text only)'} | {c['reason']} | {', '.join(c['evidence'])} |")
        md += ['', '## Reviewed, no change proposed', '', '| Q | finding | evidence |', '|---:|---|---|']
        md += [f"| {r['question']} | {r['finding']} | {', '.join(r['evidence'])} |" for r in corr.get('reviewed_without_change', [])]
        md += ['', '## Sources', ''] + [f'- `{k}`: {v}' for k, v in corr.get('sources_checked', {}).items()]
        (args.dir / f'{cpath.stem}.md').write_text('\n'.join(md) + '\n')
        for r in res:
            if r['changed'] or any(c['question'] == r['n'] for c in corr['corrections']):
                print(f"Q{r['n']:>2}  {r['before']:<34} -> {r['after']}{'   CHANGED' if r['changed'] else ''}")
        return
    if args.command == 'unblind':
        sheet_path = args.dir / 'compare.md'
        sheet_raw = sheet_path.read_bytes()
        sheet_text = sheet_raw.decode('utf-8')
        if not winners_filled(sheet_path, sheet_text):
            raise SystemExit('Refusing to unblind: fill every WINNER line in compare.md first.')
        from expected_labels import (load_confirmed, load_known_answers, load_insufficient_positions, required_ids,
                                     check_unblind_signoff)
        # M2: stop BEFORE opening the key if any expected label is not human-confirmed (raises LabelGateError).
        manifest = args.labels or 'expected_labels_confirmed.json'
        labels, _ = load_confirmed(args.dir, manifest, required=required_ids(sheet_text))
        load_known_answers(args.dir, labels, args.known_answers)
        load_insufficient_positions(args.dir, labels, args.positions)   # M3
        # Optional inputs are read (as bytes) BEFORE the lock, so the lock hashes exactly what is used afterwards.
        trunc_raw = args.truncation.read_bytes() if args.truncation else None
        rm_path = args.dir / 'run_manifest.json'
        rm_raw = rm_path.read_bytes() if rm_path.exists() else None
        # Unblind lock: the recorded sign-off must cover exactly the inputs of this run, required and optional.
        inputs = {'sheet': (sheet_path, sheet_raw), 'scores': (args.dir / args.scores, scores_raw)}
        for role, name in (('labels_manifest', manifest), ('known_answers', args.known_answers), ('positions', args.positions)):
            if (args.dir / name).exists():
                inputs[role] = (args.dir / name, None)
        if trunc_raw is not None:
            inputs['truncation'] = (args.truncation, trunc_raw)
        if rm_raw is not None:
            inputs['run_manifest'] = (rm_path, rm_raw)
        check_unblind_signoff(args.dir, 'unblind', inputs)
        trunc = None
        if trunc_raw is not None:      # identity, coverage and duplicates are checked BEFORE the key is opened
            try:
                trunc = json.loads(trunc_raw)
            except ValueError as e:
                raise TruncationError(f'Truncation file is not valid JSON: {e}')
            truncation_records(trunc, data['questions'])
        key = json.loads((args.dir / 'compare_key.json').read_text())
        result = unblind(data, rows, evaluate_v2(data), key, trunc, json.loads(rm_raw) if rm_raw else None, sheet_text)
        out_path, content = args.dir / 'unblinded_summary.json', json.dumps(result, indent=2) + '\n'
        if out_path.exists() and out_path.read_text() != content:
            raise SystemExit('unblinded_summary.json exists with different content; results are never overwritten')
        out_path.write_text(content)
        print(json.dumps({k: v for k, v in result.items() if k != 'per_question'}, indent=2))
        return
    if args.command == 'report' and args.rule == 'v2':
        rows2 = evaluate_v2(data)
        prov = None
        if args.baseline_dir:
            base = json.loads((args.baseline_dir / 'blind_eval_scores.json').read_text())
            prov = provenance(data, base, args.dir / 'compare.md', args.baseline_dir / 'compare.md', str(args.baseline_dir))
        sheet_answers = answers_from_sheet(args.dir / 'compare.md')
        rm = args.dir / 'run_manifest.json'
        fmap = families_from_sheet(args.dir / 'compare.md')
        facts = {'questions': len(data['questions']), 'case_families': len({case_family(q, fmap) for q in data['questions']}), 'families_map': fmap,
                 'token_limit': token_limit(json.loads(rm.read_text()) if rm.exists() else None), 'answers': 2 * len(data['questions']),
                 'answers_cut': sum(is_cut(sheet_answers.get(q['id'], {}).get(x, '')) for q in data['questions'] for x in 'AB')}
        if not args.dry:
            hr = args.dir / 'human_review.jsonl'
            reviews = [json.loads(x) for x in hr.read_text().splitlines() if x.strip()] if hr.exists() else None
            labels, known, positions, _, _, _ = decision_inputs(args)
            per, totals = measures_confirmed(data, rows2, args.dir / 'compare.md', labels, known, positions)
            path, content = args.dir / f'blind_eval_v2{sfx}{rev}.md', render_v2(data, rows2, rows, prov, notes, facts, reviews,
                                                                                {'per': per, 'totals': totals})
            if path.exists() and path.read_text() != content:
                raise SystemExit(f'{path.name} exists with different content; reports are never overwritten')
            path.write_text(content)
        for r in rows2:
            print(f"Q{r['q']['n']:>2}  adj A {r['a_adj']:5.1f}  B {r['b_adj']:5.1f}  -> {r['final']:<16} stable {r['stability']:.0%}")
        return
    if args.command == 'report':
        rm = args.dir / 'run_manifest.json'
        (args.dir / 'blind_eval.md').write_text(render(data, rows, token_limit(json.loads(rm.read_text()) if rm.exists() else None)))
        for r in rows:
            print(f"Q{r['q']['n']:>2}  A {r['a']:5.1f}  B {r['b']:5.1f}  -> {r['kind']:<16} {r['conf']:<6} (was {r['q']['previous']})")
    else:
        apply(args.dir / 'compare.md', evaluate_v2(data) if args.rule == 'v2' else rows, data['meta']['date'], args.tag)


if __name__ == '__main__':
    main()
