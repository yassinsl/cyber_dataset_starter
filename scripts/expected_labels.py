"""Human-confirmed expected labels (M2) and known-answer checks (M1) for a comparison run.

M2 (accepted by Yassin, human_review.jsonl entry 4, 2026-11-21): evaluation metrics use the
expected labels Yassin confirmed, not the draft labels written into compare_key.json,
compare.md and the score files before review.

- Labels come ONLY from one manifest file (default expected_labels_confirmed.json in the run
  folder). It lists, per question ID, one review file and one human_review.jsonl entry. No
  file is ever loaded because its name matches a pattern.
- load_confirmed() checks every entry against human_review.jsonl and the review file's
  SHA-256. With require_all=True, any missing, duplicated, stale or conflicting confirmation
  raises LabelGateError. Callers run it BEFORE they open compare_key.json.

M1 (same review entry): an explanatory question whose overall security cannot be judged from
the question (Q9 and Q19, cookie theft) has no categorical label. Each answer instead gets a
known-answer check on one claim. The result is "correct", "false assurance" or "unclear",
judged from the complete answer, never from its opening yes or no. A separate "over_claim"
flag marks an answer that asserts the whole design is proven insecure. It is reported, and it
is never counted as a false alarm. Passing the check means only that this one claim is right.

M3 (accepted by Yassin, human_review.jsonl entry 6, 2026-11-24): a question whose confirmed label
is "insufficient" (today Q27) stays a categorical question, but its historical VERDICT lines are
not used. Each answer's position is read from the complete answer and recorded in
insufficient_positions.json as "correct" (completeness cannot be established, or names checks
that must be confirmed, without claiming a proven vulnerability), "false assurance" (says the
verification is complete), "over-claim" (says the design is vulnerable; reported separately and
never counted as a false alarm) or "unclear" (contradictory or unresolved).

Unblind lock (asked for by Yassin, 2026-11-24; coverage widened per human_review.jsonl entry 8):
even with every label confirmed, tally and unblind do not open the key until a sign-off entry is
recorded. check_unblind_signoff() looks for the latest human_review.jsonl entry with the decision
"UNBLIND sign-off". That entry must name Yassin as reviewer, have a "human review" kind and a
decision starting with "sign-off (confirmed)". Its "signs_off" map lists, per input role, the
path and SHA-256 of every input of the result:
  - the data inputs the tool reads in this run, required and optional alike (TOOL_ROLES);
  - the evaluator code, which holds the scoring rules (EVALUATOR_FILES);
  - the review log up to the sign-off entry, which holds the label confirmations.
The run's inputs must match that list exactly. A missing, changed, newly added or substituted
input stops the tool before it reads compare_key.json, and so does a later withdrawal.

What this does and does not prove (trust assumptions, stated plainly):
  - SHA-256 detects that an input differs from the version recorded in the sign-off entry. It only
    means something if that entry itself is trusted.
  - The entry is plain, editable JSON. The reviewer name in it is not authentication: anyone who
    can write to this folder can write an entry that names Yassin, or change the files and the
    hashes together, and the check will pass. There is no cryptographic signature.
  - So the lock prevents accidental unblinding (a forgotten step, a changed or extra file, a run
    with different inputs). It does not prevent deliberate tampering by someone with write access.
    Whether a sign-off really came from Yassin is shown by the append-only audit trail (AUDIT.md,
    the chat record), not by this code.
  - Files are hashed when the tool starts. Changing them while it runs is not detected.
"""
import hashlib
import json
import re
from pathlib import Path

CATEGORICAL = ('insecure', 'secure', 'partial', 'insufficient')
KA_RESULTS = ('correct', 'false assurance', 'unclear')
POS_RESULTS = ('correct', 'false assurance', 'over-claim', 'unclear')
REVIEWER = 'Yassin Lahssini'
SIGNOFF_KEY = 'UNBLIND sign-off'


class LabelGateError(SystemExit):
    """Stops evaluation. Subclasses SystemExit so a command-line caller exits with the message."""


class UnblindLockError(LabelGateError):
    """Stops unblinding: no valid human sign-off for the files the final result uses."""


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sheet_questions(text):
    """{question id: (number, embedded draft label or None)} from a compare.md sheet."""
    out = {}
    for block in re.split(r'^## (?=\d+\. )', text, flags=re.M)[1:]:
        m = re.match(r'(\d+)\. (\S+)', block)
        if not m:
            continue
        e = re.search(r'Expected verdict for this scenario: \*\*([^*]+)\*\*', block)
        label = e.group(1).strip() if e else None
        out[m.group(2)] = (int(m.group(1)), None if label in (None, 'None') else label)
    return out


def required_ids(text):
    """Question IDs that need a confirmed label: those for which the sheet shows an expected verdict."""
    return {q for q, (_, lab) in sheet_questions(text).items() if lab}


def _human_reviews(run_dir):
    path = Path(run_dir) / 'human_review.jsonl'
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def _decides(entry, qid):
    return [k for k in entry.get('decisions', {}) if re.search(rf'(^|\s){re.escape(qid)}(\s|$)', k)]


def load_confirmed(run_dir, manifest='expected_labels_confirmed.json', required=None, require_all=True):
    """Return ({question id: confirmation}, problems).

    With require_all=True, any problem raises LabelGateError. Pass required=required_ids(sheet)
    for final evaluation. With require_all=False (blind-safe draft reports only), problems are
    returned instead of raised.
    """
    run_dir = Path(run_dir)
    required = set(required or ())
    problems, confirmed = [], {}
    mpath = run_dir / manifest
    if not mpath.exists():
        if required:
            problems.append(f'{manifest} is missing, so no expected label is confirmed')
        entries = []
    else:
        entries = json.loads(mpath.read_text()).get('confirmations', [])
    reviews = _human_reviews(run_dir)
    seen = {}
    for e in entries:
        qid = e.get('id', '?')
        where = f'{qid}: '
        if qid in seen:
            problems.append(where + 'listed more than once in the manifest (conflicting or ambiguous confirmation)')
            continue
        seen[qid] = e
        kind, label = e.get('kind'), e.get('label')
        if kind == 'categorical' and label not in CATEGORICAL:
            problems.append(where + f'categorical label {label!r} is not one of {CATEGORICAL}')
            continue
        if kind == 'known_answer' and not (e.get('claim') and e.get('expected_position')):
            problems.append(where + 'known-answer entry needs "claim" and "expected_position"')
            continue
        if kind not in ('categorical', 'known_answer'):
            problems.append(where + f'unknown kind {kind!r}')
            continue
        rf = e.get('review_file', '')
        if not rf or Path(rf).name != rf:
            problems.append(where + f'review_file must be a plain file name in the run folder, got {rf!r}')
            continue
        if not (run_dir / rf).exists():
            problems.append(where + f'review file {rf} does not exist')
            continue
        actual = _sha(run_dir / rf)
        if actual != e.get('review_sha256'):
            problems.append(where + f'{rf} has changed since it was reviewed (sha256 {actual[:12]}...)')
            continue
        line = e.get('human_review_line')
        if not isinstance(line, int) or not 1 <= line <= len(reviews):
            problems.append(where + f'human_review.jsonl has no entry {line!r}')
            continue
        hr = reviews[line - 1]
        if hr.get('reviewer') != REVIEWER or 'human review' not in hr.get('kind', ''):
            problems.append(where + f'human_review.jsonl entry {line} is not a human review by {REVIEWER}')
            continue
        if hr.get('reviews') != rf or hr.get('reviews_sha256') != actual:
            problems.append(where + f'human_review.jsonl entry {line} reviewed a different file or version')
            continue
        dk = e.get('decision_key')
        decision = hr.get('decisions', {}).get(dk) if dk else None
        if not decision or qid not in dk.split():
            problems.append(where + f'entry {line} records no decision for this question under {dk!r}')
            continue
        if kind == 'categorical' and not decision.startswith(f'{label} (confirmed)'):
            problems.append(where + f'entry {line} decision {decision!r} does not confirm {label!r}')
            continue
        if kind == 'known_answer' and not (decision.startswith('known-answer check') and '(confirmed)' in decision):
            problems.append(where + f'entry {line} decision {decision!r} does not confirm a known-answer check')
            continue
        later = [i + 1 for i, r in enumerate(reviews) if i + 1 > line and _decides(r, qid)]
        if later:
            problems.append(where + f'a later human review (entry {later}) also decides this question; the manifest must point to the latest')
            continue
        item = next((it for it in json.loads((run_dir / rf).read_text()).get('items', []) if it.get('id') == qid), None)
        if item is None:
            problems.append(where + f'{rf} has no item for this question')
            continue
        text = item.get('expected_label') or item.get('proposed_label') or ''
        if kind == 'categorical' and not text.startswith(label):
            problems.append(where + f'{rf} gives {text[:40]!r}, not {label!r}')
            continue
        if kind == 'known_answer' and 'known-answer' not in text:
            problems.append(where + f'{rf} does not propose a known-answer check for this question')
            continue
        confirmed[qid] = dict(e)
    missing = sorted(required - set(confirmed))
    if missing:
        problems.append(f'{len(missing)} question(s) have no valid confirmed label: {", ".join(missing)}')
    if require_all and problems:
        raise LabelGateError('Stopped before opening compare_key.json. Expected-label check failed:\n  - '
                             + '\n  - '.join(problems))
    return confirmed, problems


def load_known_answers(run_dir, confirmed, path='known_answer_checks.json', require_all=True):
    """Return ({question id: {'A': check, 'B': check}}, problems) for every known-answer question."""
    need = sorted(q for q, c in confirmed.items() if c['kind'] == 'known_answer')
    problems, out = [], {}
    p = Path(run_dir) / path
    checks = json.loads(p.read_text()).get('checks', {}) if p.exists() else {}
    for q in need:
        c = checks.get(q)
        if not c:
            problems.append(f'{q}: no known-answer check recorded in {path}')
            continue
        if c.get('claim') != confirmed[q]['claim']:
            problems.append(f'{q}: the recorded claim differs from the confirmed claim')
            continue
        bad = [s for s in 'AB' if (c.get(s) or {}).get('result') not in KA_RESULTS or not (c.get(s) or {}).get('reason')]
        if bad:
            problems.append(f'{q}: answer(s) {bad} need a result in {KA_RESULTS} and a reason from the complete answer')
            continue
        out[q] = {s: c[s] for s in 'AB'}
    if require_all and problems:
        raise LabelGateError('Stopped before opening compare_key.json. Known-answer check failed:\n  - ' + '\n  - '.join(problems))
    return out, problems


OVER_CALL = 'over-call (calls the safe part unsafe)'
UNDER_CALL = 'under-call (partial)'
ABSTENTION = 'abstention'
NO_VERDICT = 'no verdict'
INVALID_VERDICT = 'invalid verdict'
VERDICTS = ('insecure', 'secure', 'partial', 'insufficient', 'unclear')   # the values a VERDICT line may hold
OUTCOMES = ('correct', 'false assurance', 'false alarm', OVER_CALL, UNDER_CALL, 'over-claim', ABSTENTION, NO_VERDICT, INVALID_VERDICT)


def categorical_outcome(verdict, expected):
    """One classification for BOTH tools (blind reports and the final tally). Project policy, from Yassin's
    accepted decisions (human_review.jsonl entries 4, 6 and 8), not an external standard:

    - 'n/a' when there is no expected label (test-split questions).
    - 'no verdict' when the VERDICT line is empty; 'invalid verdict' when it holds text outside VERDICTS.
      Both are reported on their own and stay in the denominator.
    - 'correct' when the verdict equals the label.
    - 'abstention' when the answer says 'insufficient' or 'unclear' (and that is not the label): it claims
      neither safety nor a vulnerability, so it is never a false alarm and never correct for a secure scenario.
    - A false alarm needs an actual vulnerability claim ('insecure' or 'partial') against a scenario labeled secure.
    - 'insecure' on a 'partial' scenario is an over-call, counted on its own, never as a false alarm.
    - 'partial' on an 'insecure' scenario is an under-call.
    - 'secure' on an 'insecure' or 'partial' scenario, or on an 'insufficient' one, is a false assurance.
    - 'insecure' or 'partial' on an 'insufficient' scenario is an over-claim (as in M3).
    Questions labeled 'insufficient' are normally counted from M3 positions, not from verdict lines.
    """
    if not expected:
        return 'n/a'
    if expected not in CATEGORICAL:
        raise ValueError(f'expected label {expected!r} is not one of {CATEGORICAL}')
    v = verdict.strip().lower() if isinstance(verdict, str) else verdict
    if v in (None, ''):
        return NO_VERDICT
    if v not in VERDICTS:
        return INVALID_VERDICT
    if v == expected:
        return 'correct'
    if v in ('insufficient', 'unclear'):
        return ABSTENTION
    if expected == 'secure':
        return 'false alarm'                                   # v is 'insecure' or 'partial': a vulnerability claim
    if v == 'secure':
        return 'false assurance'                               # expected is insecure, partial or insufficient
    if expected == 'insecure':
        return UNDER_CALL                                      # v is 'partial'
    if expected == 'partial':
        return OVER_CALL                                       # v is 'insecure'
    return 'over-claim'                                        # expected 'insufficient', v 'insecure' or 'partial'


def insufficient_ids(confirmed):
    """Question IDs whose confirmed label is 'insufficient' (counted under M3)."""
    return sorted(q for q, c in confirmed.items() if c['kind'] == 'categorical' and c['label'] == 'insufficient')


def load_insufficient_positions(run_dir, confirmed, path='insufficient_positions.json', require_all=True):
    """Return ({question id: {'A': position, 'B': position}}, problems) for every 'insufficient' question (M3)."""
    problems, out = [], {}
    p = Path(run_dir) / path
    positions = json.loads(p.read_text()).get('positions', {}) if p.exists() else {}
    for q in insufficient_ids(confirmed):
        c = positions.get(q)
        if not c:
            problems.append(f'{q}: no M3 position recorded in {path}')
            continue
        if c.get('label') != 'insufficient':
            problems.append(f'{q}: {path} records label {c.get("label")!r}, not the confirmed "insufficient"')
            continue
        bad = [s for s in 'AB' if (c.get(s) or {}).get('result') not in POS_RESULTS or not (c.get(s) or {}).get('reason')]
        if bad:
            problems.append(f'{q}: answer(s) {bad} need a result in {POS_RESULTS} and a reason from the complete answer')
            continue
        out[q] = {s: c[s] for s in 'AB'}
    if require_all and problems:
        raise LabelGateError('Stopped before opening compare_key.json. M3 position check failed:\n  - ' + '\n  - '.join(problems))
    return out, problems


SCRIPTS_DIR = Path(__file__).resolve().parent
EVALUATOR_FILES = ('blind_eval.py', 'kaggle_compare.py', 'expected_labels.py', 'common.py')
REVIEW_LOG_ROLE = 'review_log_before_signoff'
# Every data input each tool can read. Optional inputs (truncation, run_manifest) count when they are used.
TOOL_ROLES = {
    'tally': ('sheet', 'labels_manifest', 'known_answers', 'positions'),
    'unblind': ('sheet', 'scores', 'labels_manifest', 'known_answers', 'positions', 'truncation', 'run_manifest'),
}


def _where(run_dir, path):
    """How an input path is recorded: relative to the run folder when inside it, else the absolute path."""
    p, r = Path(path).resolve(), Path(run_dir).resolve()
    try:
        return p.relative_to(r).as_posix()
    except ValueError:
        return p.as_posix()


def _evaluator_roles():
    return {f'evaluator:{name}': SCRIPTS_DIR / name for name in EVALUATOR_FILES}


def _no_key(paths):
    if any(Path(x).name == 'compare_key.json' for x in paths):
        raise ValueError('the sign-off never covers compare_key.json')


def signoff_map(run_dir, inputs):
    """The "signs_off" map for a sign-off entry that will be appended directly after the current last line.

    inputs: {role: path} for every data input of the result (both tools' roles; see TOOL_ROLES). The evaluator
    code and the current review log are added. This only computes hashes; it never writes an approval.
    """
    _no_key(inputs.values())
    unknown = set(inputs) - {r for roles in TOOL_ROLES.values() for r in roles}
    if unknown:
        raise ValueError(f'unknown input roles: {sorted(unknown)}')
    run_dir = Path(run_dir)
    out = {role: {'path': _where(run_dir, path), 'sha256': _sha(path)} for role, path in inputs.items()}
    out.update({role: {'path': path.name, 'sha256': _sha(path)} for role, path in _evaluator_roles().items()})
    log = run_dir / 'human_review.jsonl'
    raw = log.read_bytes() if log.exists() else b''
    if raw and not raw.endswith(b'\n'):
        raise ValueError('human_review.jsonl must end with a newline before a sign-off is appended')
    out[REVIEW_LOG_ROLE] = {'path': 'human_review.jsonl', 'sha256': hashlib.sha256(raw).hexdigest()}
    return out


def check_unblind_signoff(run_dir, tool, inputs):
    """Raise UnblindLockError unless the latest sign-off covers exactly the inputs of this run, unchanged.

    tool: 'tally' or 'unblind'. inputs: {role: (path, bytes or None)} for EVERY data input the tool reads in
    this run, required or optional; pass the bytes the tool actually parsed when it has them. Callers run this
    after the label checks and before they open compare_key.json. Returns the sign-off entry's number.
    See the module docstring for what this check does and does not prove.
    """
    if tool not in TOOL_ROLES:
        raise ValueError(f'unknown tool {tool!r}')
    extra = set(inputs) - set(TOOL_ROLES[tool])
    if extra:
        raise ValueError(f'{tool} does not read the roles {sorted(extra)}; add them to TOOL_ROLES first')
    _no_key(path for path, _ in inputs.values())
    run_dir = Path(run_dir)

    def stop(msg):
        raise UnblindLockError('Stopped before opening compare_key.json. Unblind lock: ' + msg)

    log = run_dir / 'human_review.jsonl'
    lines = (log.read_bytes() if log.exists() else b'').splitlines(keepends=True)
    hits, n = [], 0
    for idx, ln in enumerate(lines):
        if not ln.strip():
            continue
        n += 1
        r = json.loads(ln)
        if SIGNOFF_KEY in r.get('decisions', {}):
            hits.append((n, idx, r))
    if not hits:
        stop(f'no sign-off is recorded in human_review.jsonl (decision "{SIGNOFF_KEY}"). '
             f'{REVIEWER} signs off after reviewing the AI judgments and the score spot-checks.')
    line, idx, r = hits[-1]
    if r.get('reviewer') != REVIEWER or 'human review' not in r.get('kind', ''):
        stop(f'entry {line} does not name {REVIEWER} as reviewer of a human review')
    decision = str(r['decisions'][SIGNOFF_KEY])
    if not decision.startswith('sign-off (confirmed)'):
        stop(f'the latest sign-off decision (entry {line}) is {decision[:60]!r}, not "sign-off (confirmed)"')
    expected = {}
    for role, (path, data) in inputs.items():
        data = Path(path).read_bytes() if data is None else data
        expected[role] = (_where(run_dir, path), hashlib.sha256(data).hexdigest())
    for role, path in _evaluator_roles().items():
        expected[role] = (path.name, _sha(path))
    expected[REVIEW_LOG_ROLE] = ('human_review.jsonl', hashlib.sha256(b''.join(lines[:idx])).hexdigest())
    known_roles = {x for roles in TOOL_ROLES.values() for x in roles} | set(_evaluator_roles()) | {REVIEW_LOG_ROLE}
    signed = r.get('signs_off') or {}
    problems = [f'unknown role {k!r} in the sign-off' for k in sorted(set(signed) - known_roles)]
    relevant = set(TOOL_ROLES[tool]) | set(_evaluator_roles()) | {REVIEW_LOG_ROLE}
    signed = {k: v for k, v in signed.items() if k in relevant}
    for role in sorted(set(expected) | set(signed)):
        if role not in signed:
            problems.append(f'{role} ({expected[role][0]}) is used in this run but not covered by the sign-off (new or added input)')
        elif role not in expected:
            problems.append(f'{role} ({signed[role].get("path")}) was signed off but is not supplied in this run (missing input)')
        elif signed[role].get('path') != expected[role][0]:
            problems.append(f'{role}: the sign-off covers {signed[role].get("path")!r} but this run uses {expected[role][0]!r} (substituted input)')
        elif signed[role].get('sha256') != expected[role][1]:
            problems.append(f'{role} ({expected[role][0]}) has changed since the sign-off')
    if problems:
        stop(f'entry {line} does not cover this run. A fresh sign-off is needed:\n  - ' + '\n  - '.join(problems))
    return line


def label_differences(embedded, confirmed):
    """[(id, embedded draft label, confirmed label)] where the earlier embedded label is not the confirmed one."""
    diffs = []
    for q, c in sorted(confirmed.items()):
        now = c['label'] if c['kind'] == 'categorical' else f"known-answer check ({c['expected_position']})"
        if embedded.get(q) != now:
            diffs.append((q, embedded.get(q), now))
    return diffs
