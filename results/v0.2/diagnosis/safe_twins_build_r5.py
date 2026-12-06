"""Build revision 5 of the three safe twins Yassin marked `fix` at revision 4 (Claude, 2026-12-06). AI-generated drafts,
pending his review.

Why: Yassin's decisions of 2026-12-06 on revision 4 (word for word in
data/candidates/safe_twins_review_message_2026-12-06_part3.md): row 19 approved as written; rows 3, 6 and 8 `fix`,
"Create revision 5 for these three rows only. Their questions, verdicts and yes/no labels can stay."

Starts from the r4 file he decided on (checked against the fingerprint he gave) and changes only the three `fix` rows.
Every edit is an exact (old, new) replacement that must match exactly once, so nothing else in a row can change by
accident. Questions, labels, ids, sources, quotes and leakage keys are not touched. Writes
data/candidates/safe_twins_2026-12-05_r5.jsonl (3 rows, refuses to overwrite). r4 and its builder stay unchanged.
Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_build_r5.py
"""
import hashlib
import json
from pathlib import Path

R4 = Path('data/candidates/safe_twins_2026-12-05_r4.jsonl')
R4_SHA = 'a55af08c7f3d06682c648e75aad3963106e7857923ddbeb590a9a8bfed4f0f4d'  # starts with the fingerprint in his message
OUT = Path('data/candidates/safe_twins_2026-12-05_r5.jsonl')
GEN = {'generated_at': '2026-12-06', 'prompt_version': 'v02-safe-twins-r5'}
REQUEST = 'Yassin 2026-12-06 (part 3), row %d: see data/candidates/safe_twins_review_message_2026-12-06_part3.md'
KEEP = ('question', 'draft_label', 'id', 'pair_of', 'facts', 'source_ref', 'leakage_keys', 'sheet_row')

# id -> (original row number, [(old, new), ...] on the answer, change note)
CHANGES = {
    'cyber-cipin-002-safe': (3, [
        ("so none can move to a newer version without an edit to this repository.",
         "so none can move to a newer version without editing this repository."),
        ("ATT&CK's Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to "
         "specific versions rather than pulling the latest version on build, and notes that GitHub Actions may be pinned "
         "to a specific commit hash rather than a tag or branch.",
         "ATT&CK's Application Developer Guidance mitigation (M1013) says to lock software dependencies to specific "
         "versions rather than pulling the latest version on build, and that GitHub Actions may be pinned to a commit "
         "hash rather than a tag or branch."),
        ("Even `--upgrade` cannot bring in a newer release while every line keeps its pin and hash; loosening one, or a "
         "second `pip install` that skips the file, could.",
         "Even `--upgrade` cannot get past a pin and hash, though a `pip install` that skips the file could."),
        ("GitHub keeps updating its hosted runner images, so even a versioned label such as `ubuntu-24.04`, not only "
         "`ubuntu-latest`, gets new operating-system packages and tools. If the build environment must stay fixed, it "
         "needs a pin of its own, such as",
         "GitHub keeps updating its hosted images, so even the versioned `ubuntu-24.04` label, not only "
         "`ubuntu-latest`, gets new packages and tools. A build environment that must stay fixed needs its own pin, "
         "such as"),
        ("In a clean virtual environment with pip's cache disabled, confirm the install succeeds and note which file pip "
         "downloads for one package. Then change that file's listed hash, not another hash on its line, and confirm the "
         "install fails.",
         "For the hashes, use one local test wheel and two fresh virtual environments, with pip's cache disabled. In the "
         "first, install it with the correct hash and confirm success. In the second, install the same wheel with its "
         "expected hash deliberately changed and confirm a hash-mismatch error. Reusing the first environment could "
         "report \"already satisfied\" and skip the check."),
    ], "Hash test replaced with Yassin's design: one local test wheel, two fresh virtual environments with pip's cache "
       "disabled; the first installs with the correct hash and should succeed, the second installs the same wheel with "
       "its expected hash changed and should stop with a hash-mismatch error; reusing the first environment could report "
       "\"already satisfied\" and skip the check. Action-SHA check kept. Tightened to stay within 250 words: shorter "
       "M1013 paraphrase, `--upgrade` sentence and runner paragraph (same points; \"loosening one\" dropped, since the "
       "question assumes the pins stay)."),

    'cyber-dockerenv-002-safe': (6, [
        ("The mount is temporary: Docker makes the file available inside the build container only for that `RUN` "
         "instruction, instead of storing it in the image as `ARG` or `ENV` would. It does not control what runs while "
         "the file is mounted.",
         "The secret mount is temporary. `ENV` persists in the image configuration, and a sensitive `ARG` can appear in "
         "build history or provenance. The mount does not control what runs while the file is mounted."),
    ], "The sentence that treated `ARG` and `ENV` alike is replaced with Yassin's two sentences word for word. The next "
       "sentence now starts \"The mount does not control\" (was \"It\"), because \"It\" would have pointed at `ARG`. The "
       "point that lifecycle scripts `npm ci` runs, including dependencies', can copy or log the mounted token is "
       "unchanged, as are the build-time and runtime marker tests."),

    'cyber-storagefolder-002-safe': (8, [
        ("so the owner can create one with their own session, as can your server. Anyone holding the link can download "
         "the file until it expires.",
         "so the owner can create one, as can your server. An authorized owner can share the signed URL, and its "
         "recipient can use it without signing in as that owner."),
        ("A folder-name condition on the read policy is unnecessary, because ownership already decides.",
         "The read policy needs no folder-name condition, because ownership decides."),
    ], "\"Anyone holding the link can download the file until it expires\" replaced with Yassin's sentence word for word, so "
       "the answer no longer promises a cutoff at expiry (Smart CDN can serve a cached response after the token "
       "expires). To stay within 250 words, \"with their own session\" was cut and the folder-name sentence shortened. "
       "Owner, other-user and signed-out checks unchanged."),
}


def main():
    if OUT.exists():
        raise SystemExit(f'{OUT} exists; revisions are never overwritten')
    raw = R4.read_bytes()
    if hashlib.sha256(raw).hexdigest() != R4_SHA:
        raise SystemExit(f'{R4} is not the file Yassin decided on (SHA-256 differs)')
    r4 = {t['id']: t for t in (json.loads(l) for l in raw.decode().splitlines() if l.strip())}
    out = []
    for cid, (row, pairs, note) in sorted(CHANGES.items(), key=lambda x: x[1][0]):
        t = json.loads(json.dumps(r4[cid]))
        if t['sheet_row'] != row:
            raise SystemExit(f'{cid} is row {t["sheet_row"]}, not {row}')
        for old, new in pairs:
            if t['answer'].count(old) != 1:
                raise SystemExit(f'{cid}: answer edit does not match exactly once: {old[:70]}')
            t['answer'] = t['answer'].replace(old, new)
        t['generation'] = {**t['generation'], **GEN}
        t['draft_revision'] = 'r5'
        t['r5_change'] = note
        t['r5_request'] = REQUEST % row
        if any(t[k] != r4[cid][k] for k in KEEP):
            raise SystemExit(f'{cid}: a field that must stay changed')
        words = len(t['answer'].split())
        if not 60 <= words <= 250:
            raise SystemExit(f'{cid}: {words} words')
        out.append(t)
    with OUT.open('w') as f:
        for t in out:
            f.write(json.dumps(t, ensure_ascii=False) + '\n')
    for t in out:
        print(f'{t["sheet_row"]:2} {t["id"]:32} {len(r4[t["id"]]["answer"].split()):3} -> {len(t["answer"].split()):3} words'
              f'  {t["draft_label"]}')
    print(f'wrote {OUT}: {len(out)} rows (revision r5); r4 unchanged ({R4})')


if __name__ == '__main__':
    main()
