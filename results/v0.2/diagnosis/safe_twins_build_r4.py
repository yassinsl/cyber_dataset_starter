"""Build revision 4 of the four safe twins Yassin marked `fix` at revision 3 (Claude, 2026-12-06). AI-generated drafts,
pending his review.

Why: Yassin's decisions of 2026-12-06 on revision 3 (word for word in
data/candidates/safe_twins_review_message_2026-12-06_part2.md): rows 1, 5, 10, 11 and 20 approved as written; rows 3, 6, 8
and 19 `fix` with a requested change each, "Record `fix` for the following four rows and prepare revision 4."

Starts from the r3 file he decided on (checked against the fingerprint he gave) and changes only the four `fix` rows. Every
edit is an exact (old, new) replacement that must match exactly once, so nothing else in a row can change by accident;
`old=None` replaces the whole field. Writes data/candidates/safe_twins_2026-12-05_r4.jsonl (4 rows, refuses to overwrite).
r3 and its builder stay unchanged. Each row keeps its id, original row number (`sheet_row`) and facts (quotes).
Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/safe_twins_build_r4.py
"""
import hashlib
import json
from pathlib import Path

R3 = Path('data/candidates/safe_twins_2026-12-05_r3.jsonl')
R3_SHA = '4b8dd4970e96642c2567c7b9f8e1ae9638ca5015b4eb3b6f6830b543ab1ce135'  # starts with the fingerprint in his message
OUT = Path('data/candidates/safe_twins_2026-12-05_r4.jsonl')
GEN = {'generated_at': '2026-12-06', 'prompt_version': 'v02-safe-twins-r4'}
REQUEST = 'Yassin 2026-12-06 (part 2), row %d: see data/candidates/safe_twins_review_message_2026-12-06_part2.md'

# id -> (original row number, {'question'|'answer': [(old, new), ...]}, change note, label fields to set, keys to drop)
CHANGES = {
    'cyber-cipin-002-safe': (3, {
        'question': [("Are the two action references and Python dependencies pinned against unexpected version changes?",
                      "Can either action reference or a listed Python dependency silently move to a newer version while "
                      "these pins stay in place?")],
        'answer': [(None,
                    "No, both action references name full-length commit SHAs and every Python package is pinned with `==` "
                    "and a hash, so none can move to a newer version without an edit to this repository. ATT&CK's "
                    "Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to "
                    "specific versions rather than pulling the latest version on build, and notes that GitHub Actions may be "
                    "pinned to a specific commit hash rather than a tag or branch. `actions/checkout` names a commit instead "
                    "of the movable `v4` tag, and the illustrative `some-org/setup-tool` line stands for the SHA you "
                    "reviewed. With `--require-hashes`, pip installs only the hashed versions in `requirements.txt` and "
                    "stops on any dependency missing from it. Even `--upgrade` cannot bring in a newer release while every "
                    "line keeps its pin and hash; loosening one, or a second `pip install` that skips the file, could.\n\n"
                    "The runner sits outside these pins. GitHub keeps updating its hosted runner images, so even a versioned "
                    "label such as `ubuntu-24.04`, not only `ubuntu-latest`, gets new operating-system packages and tools. "
                    "If the build environment must stay fixed, it needs a pin of its own, such as a container image "
                    "referenced by digest.\n\n"
                    "Test: confirm each `uses:` SHA is a commit in that action's own repository, not a fork. In a clean "
                    "virtual environment with pip's cache disabled, confirm the install succeeds and note which file pip "
                    "downloads for one package. Then change that file's listed hash, not another hash on its line, and "
                    "confirm the install fails.")]},
        "Question replaced with Yassin's wording, which restores the original polarity (yes = problem) with the narrower "
        "scope; the answer opens \"No,\". The illustrative `some-org/setup-tool` line and the runner-image paragraph are kept. "
        "Test: install in a clean virtual environment with pip's cache disabled, then invalidate the hash of the file pip "
        "actually downloaded (not another hash on the same line) and confirm the install fails. `pip download` was dropped.",
     {'draft_label': 'secure · yes = problem · no'}, ['question_form_change']),

    'cyber-dockerenv-002-safe': (6, {'answer': [
        ("Yes, this Dockerfile writes neither secret into the image. The npm token arrives through a BuildKit secret mount, "
         "which exposes the file inside the build container only while that `RUN` step runs, and `DB_PASS` no longer appears "
         "in the Dockerfile at all.",
         "Yes, these are appropriate ways to supply the two secrets. BuildKit makes the npm credential available for that "
         "build step, and the orchestrator supplies the database password at runtime."),
        ("The mount protects the file itself, which never becomes part of a layer or the image's history. It does not "
         "control what runs while the file is mounted: BuildKit makes it readable to everything in that `RUN` step, and "
         "`npm ci` can run lifecycle scripts from your packages and their dependencies there. A script that copied "
         "`/root/.npmrc` into the image, or printed it, would put the token into a layer or the build log. Edits that would "
         "undo this are `ARG NPM_TOKEN`, `ENV DB_PASS=...`, and any new step that touches the mounted file.",
         "The mount is temporary: Docker makes the file available inside the build container only for that `RUN` "
         "instruction, instead of storing it in the image as `ARG` or `ENV` would. It does not control what runs while the "
         "file is mounted. Every command in that step can read it, including the lifecycle scripts `npm ci` runs, which can "
         "come from your dependencies. A command or script could persist the token by copying `/root/.npmrc` into the "
         "image, or log it by printing it to the build output. Edits that would undo this are `ARG NPM_TOKEN`, "
         "`ENV DB_PASS=...`, and any command that copies, logs or exports the mounted file's contents."),
    ]}, "Opening replaced with Yassin's two sentences word for word (no claim that neither secret was written into the "
        "image). The mount is described as temporary for that `RUN` instruction; any command or lifecycle script in the "
        "step can persist the token (copying it into the image) or log it. \"any new step that touches the mounted file\" "
        "replaced with copying, logging or exporting its contents. Build-time and runtime marker tests unchanged.",
     None, []),

    'cyber-storagefolder-002-safe': (8, {'answer': [
        ("Two routes sit outside these policies, and both depend on settings the question rules out or on your server. "
         "A public bucket's public URL skips the policy check, so the private setting is essential. A signed URL is checked "
         "only when it is created, so any URL your server signs should be for the owner and short-lived.",
         "Two routes sit outside these per-request checks. A public bucket's public URL skips the policy check, so the "
         "private setting is essential. A signed URL is checked only when it is created, and creating one needs `select` "
         "access to the object, so the owner can create one with their own session, as can your server. Anyone holding the "
         "link can download the file until it expires. The owner policy protects ordinary requests made with a user's "
         "session; it does not prevent an authorized owner from sharing a link."),
    ]}, "The signed-URL paragraph no longer implies that signed links depend on the application server: creating one needs "
        "`select` access to the object, so the owner can create one too; anyone holding it can download until expiry; the "
        "owner policy protects ordinary session requests and does not stop an authorized owner from sharing a link. "
        "Opening and signed-out test unchanged.", None, []),

    'cyber-k8ssecret-002-safe': (19, {'answer': [
        ("Yes, the sealed value committed to Git is ciphertext, so the repository alone does not reveal the password.",
         "Yes, the sealed value committed to Git is ciphertext, so that committed value does not reveal the password."),
        ("Anyone reading the repository, a clone or a CI cache gets no password unless they also hold the controller's "
         "private key.",
         "Reading that ciphertext in the repository, a clone or a CI cache gives no password without the matching private "
         "key."),
        ("The protection now rests on that key: anyone holding it, including through a backup, can decrypt every sealed "
         "value. Protect backups with the same care as the password, since losing the key means sealing every secret again.",
         "Anyone holding a sealing private key or its backup can decrypt values sealed with the corresponding public key. "
         "The controller can keep several keys after rotation, and each still decrypts what it sealed, so protect every "
         "key and backup like the password. If the matching key and all backups are lost, recovery requires an existing "
         "plaintext copy or a replacement credential before resealing."),
        ("or a CI step that prints the unsealed Secret, would bypass it.",
         "or a CI step that prints the unsealed Secret, would bypass the encryption."),
    ]},"Yassin's sentence on sealing keys used word for word. Added: a controller can keep several keys after rotation; if "
        "the matching key and all backups are lost, recovery requires an existing plaintext copy or a replacement credential "
        "before resealing. The Git claim is limited to the committed ciphertext. Test unchanged.", None, []),
}


def main():
    if OUT.exists():
        raise SystemExit(f'{OUT} exists; revisions are never overwritten')
    raw = R3.read_bytes()
    if hashlib.sha256(raw).hexdigest() != R3_SHA:
        raise SystemExit(f'{R3} is not the file Yassin decided on (SHA-256 differs)')
    r3 = {t['id']: t for t in (json.loads(l) for l in raw.decode().splitlines() if l.strip())}
    out = []
    for cid, (row, edits, note, label, drop) in sorted(CHANGES.items(), key=lambda x: x[1][0]):
        t = json.loads(json.dumps(r3[cid]))
        if t['sheet_row'] != row:
            raise SystemExit(f'{cid} is row {t["sheet_row"]}, not {row}')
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
        for key in drop:
            t.pop(key)
        t['generation'] = {**t['generation'], **GEN}
        t['draft_revision'] = 'r4'
        t['r4_change'] = note
        t['r4_request'] = REQUEST % row
        words = len(t['answer'].split())
        if not 60 <= words <= 250:
            raise SystemExit(f'{cid}: {words} words')
        out.append(t)
    with OUT.open('w') as f:
        for t in out:
            f.write(json.dumps(t, ensure_ascii=False) + '\n')
    for t in out:
        print(f'{t["sheet_row"]:2} {t["id"]:32} {len(t["answer"].split()):3} words  {t["draft_label"]}')
    print(f'wrote {OUT}: {len(out)} rows (revision r4); r3 unchanged ({R3})')


if __name__ == '__main__':
    main()
