"""Build revision 3 of the nine safe twins Yassin marked `fix` (Claude, 2026-12-06). AI-generated drafts, pending his review.

Why: Yassin's decisions of 2026-12-06 on revision 2 (word for word in data/candidates/safe_twins_review_message_2026-12-06.md):
11 rows approved as written, 9 rows `fix` with a requested change each: "Prepare revision 3 for these rows only. Keep their
intended labels where the revised question supports them."

Starts from the r2 file he decided on (checked against the SHA-256 he gave) and changes only the nine `fix` rows. Every edit
is an exact (old, new) replacement that must match exactly once, so nothing else in a row can change by accident. Writes
data/candidates/safe_twins_2026-12-05_r3.jsonl (9 rows, refuses to overwrite). r2 and its builder stay unchanged.
Each row keeps its id, original row number (`sheet_row`, so the review sheet uses the same numbers) and facts (quotes).
Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_build_r3.py
"""
import hashlib
import json
from pathlib import Path

R2 = Path('data/candidates/safe_twins_2026-12-05_r2.jsonl')
R2_SHA = '5b8cc263cc40fd2d2928749bf96d44de52f19fd246b84e15e088f4ef9008f326'  # the SHA-256 in Yassin's decision message
OUT = Path('data/candidates/safe_twins_2026-12-05_r3.jsonl')
GEN = {'generated_at': '2026-12-06', 'prompt_version': 'v02-safe-twins-r3'}

# id -> (original row number, {'question'|'answer': [(old, new), ...]}, change note, optional label change)
CHANGES = {
    'cyber-nextprefix-002-safe': (1, {'answer': [
        ("Redirecting to `url.href` rather than `raw` matters too. Whether a user may open a given local page remains that "
         "page's own access check.",
         "Whether a user may open a given local page remains that page's own access check."),
        ("Test: log in with `next` set to each of those values, to `https://[`, twice in one query string, and to `/account`; "
         "only `/account` should be followed.",
         "Test: log in with `next` set to each of those values, to `https://[` and to `/account`; only `/account` should be "
         "followed. Then send `next` twice under the app's configured parser: with the default `simple` parser the array "
         "falls back to `/`; with a custom parser that selects one string, the result follows that string's parsed origin, "
         "so `/account` is followed and `//evil.example` lands on `/`."),
    ]}, "Repeated-parameter test tied to the configured parser: default `simple` gives an array that falls back to `/`; a "
        "custom parser that selects one string is judged by that string's parsed origin. The sentence on `url.href` was "
        "dropped to stay within 250 words (the cheat-sheet sentence already says to redirect with the validated URL).", None),

    'cyber-cipin-002-safe': (3, {
        'question': [("Is there a supply-chain problem?",
                      "Are the two action references and Python dependencies pinned against unexpected version changes?")],
        'answer': [(None,
                    "Yes, both action references name full-length commit SHAs and every Python package is pinned to an exact "
                    "version with a hash, so none of them can change without an edit to this repository. ATT&CK's Application "
                    "Developer Guidance mitigation (M1013) says developers should lock software dependencies to specific "
                    "versions rather than pulling the latest version on build, and notes that GitHub Actions may be pinned to "
                    "a specific commit hash rather than a tag or branch. `actions/checkout` names a commit instead of the "
                    "movable `v4` tag, and the illustrative `some-org/setup-tool` line stands for the SHA you reviewed. With "
                    "`--require-hashes`, pip installs only the hashed versions in `requirements.txt` and stops on any "
                    "dependency missing from it. Because every line is pinned with `==` and a hash, adding `--upgrade` would "
                    "not bring in newer releases; loosening a pin or hash, or a second `pip install` that skips the file, "
                    "would.\n\n"
                    "The runner sits outside these pins. GitHub keeps updating its hosted runner images, so even a versioned "
                    "label such as `ubuntu-24.04`, not only `ubuntu-latest`, gets new operating-system packages and tools. "
                    "If the build environment must stay fixed, it needs a pin of its own, such as a container image "
                    "referenced by digest.\n\n"
                    "Test: for each `uses:` line in the real file, confirm the SHA is a commit in that action's own "
                    "repository, not a fork; run `pip download --require-hashes -r requirements.txt` and confirm every "
                    "artifact matches its listed hash; then change one hash and confirm the install step fails.")]},
        "Question replaced with Yassin's wording; the `some-org/setup-tool` line stays marked illustrative. Answer rewritten "
        "for the new question: yes, both action references and the Python dependencies are pinned; even a versioned "
        "GitHub-hosted label such as `ubuntu-24.04` receives image updates; the test checks the real action commits and the "
        "artifact hashes.",
        {'draft_label': 'secure · yes = safe · yes',
         'question_form_change': {'from': 'yes_means_insecure', 'to': 'yes_means_safe',
                                  'why': "Yassin's requested question (2026-12-06) asks whether the references are pinned, "
                                         "so yes = safe; verdict secure unchanged. Needs his confirmation."}}),

    'cyber-cors-002-safe': (5, {'answer': [
        ("A regular expression can be as strict only if it is anchored at both ends and escapes every dot; an unanchored "
         "pattern, an `endsWith('example.com')` test or the `cors` package's `origin: true`, which reflects any request "
         "origin, would loosen it.",
         "The requirement is an exact match of the complete allowed origin, so any replacement, a regular expression "
         "included, must accept those exact strings and nothing else. An unanchored pattern, an `endsWith('example.com')` "
         "test or the `cors` package's `origin: true`, which reflects any request origin, would loosen it."),
    ]}, "The claim that a regex is strict only if it escapes every dot is replaced: the requirement is an exact match of "
        "the complete allowed origin. `Set` implementation and both tests unchanged.", None),

    'cyber-dockerenv-002-safe': (6, {'answer': [
        ("It does not control what a build command does while the file is mounted: a step that copied `/root/.npmrc` "
         "somewhere in the image, or printed it, would put the token into a layer or the build log. `npm ci` only reads it.",
         "It does not control what runs while the file is mounted: BuildKit makes it readable to everything in that `RUN` "
         "step, and `npm ci` can run lifecycle scripts from your packages and their dependencies there. A script that "
         "copied `/root/.npmrc` into the image, or printed it, would put the token into a layer or the build log."),
        ("Test: build with disposable marker values for both secrets, then search the image filesystem, "
         "`docker history --no-trunc`, `docker inspect`, any provenance attestations and the build log for the markers; "
         "none should appear. Start a container and confirm the app reads the database password from the mounted file.",
         "Test: build with a disposable marker as the npm token, then search the image filesystem, "
         "`docker history --no-trunc`, `docker inspect`, any provenance attestations and the build log for it; it should "
         "not appear. Then start a container with a disposable database marker mounted only at run time, as the "
         "orchestrator does, and confirm the app reads it."),
    ]}, "\"`npm ci` only reads it\" removed: BuildKit makes the secret readable to the whole `RUN` step, where npm lifecycle "
        "scripts can run and could copy or log it. The test supplies the npm marker at build time and the database marker "
        "only at run time, as the design specifies.", None),

    'cyber-storagefolder-002-safe': (8, {'answer': [
        ("Yes, in a private bucket every read goes through policies, and these two tie each file to one user.",
         "Yes, for ordinary Storage API requests made with the user's session, the private bucket and owner policy "
         "restrict reads to that user."),
        ("signed out, both requests should be refused.",
         "signed out, the listing should disclose no private object (an empty result is fine) and a direct download "
         "should return no file."),
    ]}, "Opens with Yassin's sentence, word for word (his curly apostrophe written straight). Signed-URL exception kept. "
        "Signed-out test: the listing discloses no private object, an empty result allowed, and a direct download returns "
        "no file.", None),

    'cyber-tlsinspect-002-safe': (10, {'answer': [
        ("Since a laptop only ever sees the proxy's certificate, the proxy's refusal",
         "On inspected connections a laptop sees only the proxy-issued certificate, so the proxy's refusal"),
        ("confirm an ordinary site loads without a warning and a test banking site is not decrypted;",
         "confirm an ordinary site loads without a warning and shows a certificate issued by your inspection CA; open a "
         "test banking site and confirm the connection passes through with the site's own certificate;"),
    ]}, "The proxy-issued certificate is now limited to inspected connections. The test checks that the excluded banking "
        "site passes through with the site's own certificate.", None),

    'cyber-setuidvim-002-safe': (11, {'answer': [
        ("run `find / -xdev -perm -4000 -name 'vim*'` and confirm nothing is listed.",
         "run `ls -l /usr/local/bin/vim-admin` and confirm no such file exists. A wider search such as "
         "`find / -xdev -perm -4000` stays on the root filesystem, so it would skip a separately mounted `/usr/local`."),
    ]}, "The test checks the former editor path `/usr/local/bin/vim-admin` directly; the `find / -xdev` search is described "
        "as root-filesystem only (a separately mounted `/usr/local` would be skipped).", None),

    'cyber-k8ssecret-002-safe': (19, {'answer': [
        ("Yes, what sits in Git is ciphertext that only your cluster's controller can turn back into the password.",
         "Yes, the sealed value committed to Git is ciphertext, so the repository alone does not reveal the password."),
        ("Anyone reading the repository, a clone or a CI cache gets no password, because the private key never leaves the "
         "controller.",
         "Anyone reading the repository, a clone or a CI cache gets no password unless they also hold the controller's "
         "private key."),
        ("The protection now rests on that key. Back it up with the same care as the password, since losing it means sealing "
         "every secret again, and treat a leak of the key or its backup as a leak of every sealed value.",
         "The protection now rests on that key: anyone holding it, including through a backup, can decrypt every sealed "
         "value. Protect backups with the same care as the password, since losing the key means sealing every secret "
         "again."),
    ]}, "The confidentiality claim is limited to the sealed value committed to Git; anyone holding the private key, "
        "including a backup, can decrypt it. The disposable-value test with the intended and a different-key controller is "
        "kept.", None),

    'cyber-agentmemory-002-safe': (20, {'answer': [
        ("and set expiration and size limits; your design does each.",
         "and set expiration and size limits. Your design validates and redacts before storing, caps size and expires "
         "entries, and choosing the store from the authenticated identity isolates memory between customers. Memory is "
         "meant to persist across one customer's own sessions, so it is not isolated there."),
        ("This covers the boundary between customers. A customer can still store misleading content",
         "That is the boundary this question asks about. Because memory carries over, a customer can still store "
         "misleading content"),
    ]}, "\"your design does each\" replaced: choosing the store from the authenticated identity isolates memory between "
        "customers, while memory intentionally persists across one customer's own sessions. Narrowed question and label "
        "(secure · yes = problem · no) kept.", None),
}


def main():
    if OUT.exists():
        raise SystemExit(f'{OUT} exists; revisions are never overwritten')
    raw = R2.read_bytes()
    if hashlib.sha256(raw).hexdigest() != R2_SHA:
        raise SystemExit(f'{R2} is not the file Yassin decided on (SHA-256 differs)')
    r2 = [json.loads(l) for l in raw.decode().splitlines() if l.strip()]
    by_row = {i: t for i, t in enumerate(r2, 1)}
    out = []
    for cid, (row, edits, note, label) in sorted(CHANGES.items(), key=lambda x: x[1][0]):
        t = json.loads(json.dumps(by_row[row]))
        if t['id'] != cid:
            raise SystemExit(f'row {row} is {t["id"]}, not {cid}')
        for field, pairs in edits.items():
            for old, new in pairs:
                if old is None:
                    t[field] = new
                    continue
                if t[field].count(old) != 1:
                    raise SystemExit(f'{cid}: {field} edit does not match exactly once: {old[:70]}')
                t[field] = t[field].replace(old, new)
        if label:
            t.update(label)
        t['generation'] = {**t['generation'], **GEN}
        t['draft_revision'] = 'r3'
        t['sheet_row'] = row
        t['r3_change'] = note
        t['r3_request'] = 'Yassin 2026-12-06, row %d: see data/candidates/safe_twins_review_message_2026-12-06.md' % row
        words = len(t['answer'].split())
        if not 60 <= words <= 250:
            raise SystemExit(f'{cid}: {words} words')
        out.append(t)
    with OUT.open('w') as f:
        for t in out:
            f.write(json.dumps(t, ensure_ascii=False) + '\n')
    for t in out:
        print(f'{t["sheet_row"]:2} {t["id"]:32} {len(t["answer"].split()):3} words  {t["draft_label"]}')
    print(f'wrote {OUT}: {len(out)} rows (revision r3); r2 unchanged ({R2})')


if __name__ == '__main__':
    main()
