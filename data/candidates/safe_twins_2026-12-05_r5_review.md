# Review sheet: safe_twins_2026-12-05_r5.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

Checks: 0 of 3 rows FAIL; 3 rows FLAG, with 3 flag messages in all; 0 rows OK.

---

## 3. cyber-cipin-002-safe

**secure_coding / intermediate / code_review**  ·  checks: **FLAG**

Source: [MITRE ATT&CK M1013 Application Developer Guidance](https://attack.mitre.org/mitigations/M1013)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: same document as cyber-cipin-001 (same split group)

### Question

Our build workflow looks like this, and requirements.txt pins every package, including transitive dependencies, to an exact version with a hash. The `some-org/setup-tool` line is illustrative: in the real file it names the full-length commit SHA we reviewed in that action's own repository. Can either action reference or a listed Python dependency silently move to a newer version while these pins stay in place?

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262  # v4.4.0
      - uses: some-org/setup-tool@<full-length commit SHA>  # illustrative
      - run: pip install --require-hashes -r requirements.txt
      - run: make release
```

### Answer

No, both action references name full-length commit SHAs and every Python package is pinned with `==` and a hash, so none can move to a newer version without editing this repository. ATT&CK's Application Developer Guidance mitigation (M1013) says to lock software dependencies to specific versions rather than pulling the latest version on build, and that GitHub Actions may be pinned to a commit hash rather than a tag or branch. `actions/checkout` names a commit instead of the movable `v4` tag, and the illustrative `some-org/setup-tool` line stands for the SHA you reviewed. With `--require-hashes`, pip installs only the hashed versions in `requirements.txt` and stops on any dependency missing from it. Even `--upgrade` cannot get past a pin and hash, though a `pip install` that skips the file could.

The runner sits outside these pins. GitHub keeps updating its hosted images, so even the versioned `ubuntu-24.04` label, not only `ubuntu-latest`, gets new packages and tools. A build environment that must stay fixed needs its own pin, such as a container image referenced by digest.

Test: confirm each `uses:` SHA is a commit in that action's own repository, not a fork. For the hashes, use one local test wheel and two fresh virtual environments, with pip's cache disabled. In the first, install it with the correct hash and confirm success. In the second, install the same wheel with its expected hash deliberately changed and confirm a hash-mismatch error. Reusing the first environment could report "already satisfied" and skip the check.

### Claims to check against the source

1. **Claim:** M1013 is Application Developer Guidance
   **Source says:** "Application Developer Guidance"

2. **Claim:** Lock dependencies to specific versions
   **Source says:** "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build."

3. **Claim:** Pin GitHub Actions to a commit hash
   **Source says:** "GitHub Actions may be pinned to a specific commit hash rather than a tag or branch."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The full commit SHAs fix the two action references, and the version pins and hashes fix the listed Python dependencies. The answer correctly limits that conclusion to those components. The independent offline test installed the wheel with the correct hash, rejected the same wheel with a changed hash in a second fresh environment, and returned “already satisfied” when the first environment was reused. That last result explains why the two fresh environments matter. [GitHub’s pinning guidance](https://docs.github.com/en/actions/reference/security/secure-use) · [Verified checkout commit](https://github.com/actions/checkout/commit/11d5960a326750d5838078e36cf38b85af677262) · [pip secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/)
```

---

## 6. cyber-dockerenv-002-safe

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001, cyber-dockerenv-001, cyber-k8ssecret-002-safe (same split group)

### Question

Our Dockerfile builds the app image like this, and CI pushes the image to our registry:

```dockerfile
# syntax=docker/dockerfile:1
RUN --mount=type=secret,id=npmrc,target=/root/.npmrc npm ci
# DB_PASS is not set in the image: the orchestrator mounts it from our secret manager at run time
```

Is this an acceptable way to handle these secrets?

### Answer

Yes, these are appropriate ways to supply the two secrets. BuildKit makes the npm credential available for that build step, and the orchestrator supplies the database password at runtime. That is the approach the Secrets Management cheat sheet recommends: secrets should never be hardcoded with Docker `ENV` or `ARG`, because they can leak with the container definitions, and mounts should come from the orchestrator, never be built in.

The secret mount is temporary. `ENV` persists in the image configuration, and a sensitive `ARG` can appear in build history or provenance. The mount does not control what runs while the file is mounted. Every command in that step can read it, including the lifecycle scripts `npm ci` runs, which can come from your dependencies. A command or script could persist the token by copying `/root/.npmrc` into the image, or log it by printing it to the build output. Edits that would undo this are `ARG NPM_TOKEN`, `ENV DB_PASS=...`, and any command that copies, logs or exports the mounted file's contents.

Test: build with a disposable marker as the npm token, then search the image filesystem, `docker history --no-trunc`, `docker inspect`, any provenance attestations and the build log for it; it should not appear. Then start a container with a disposable database marker mounted only at run time, as the orchestrator does, and confirm the app reads it.

### Claims to check against the source

1. **Claim:** Never hardcode secrets with ENV or ARG
   **Source says:** "secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions."

2. **Claim:** Mounts come from the orchestrator
   **Source says:** "Ensure that these mounts are mounted in by the orchestrator and never built-in, as this will leak the secret with the container definition."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: The verdict and the explanation of `ARG` and `ENV` are sound. Change “Every command in that step can read it, including the lifecycle scripts npm ci runs, which can come from your dependencies.” Docker documents that the secret file defaults to owner UID `0` and mode `0400`. A process needs read permission, and npm’s settings determine which dependency scripts run. [Dockerfile secret-mount reference](https://docs.docker.com/reference/dockerfile/#run---mounttypesecret) · [Docker build variables](https://docs.docker.com/build/building/variables/) · [npm ci settings](https://docs.npmjs.com/cli/v11/commands/npm-ci/) Use this replacement: “While the secret is mounted, a process with permission to read `/root/.npmrc` can access it. That includes a dependency install script if npm runs it with those permissions.” Keep the build-time and runtime marker checks labeled as proposed. The research supports taking dependency code seriously. Docker and npm document the specific permission and execution behavior. [Zimmermann et al., USENIX Security 2019](https://www.usenix.org/conference/usenixsecurity19/presentation/zimmerman)
```

---

## 8. cyber-storagefolder-002-safe

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-publicbucket-001, cyber-storagefolder-001, cyber-publicbucket-002-safe (same split group)

### Question

Our Supabase app lets each signed-in user upload private documents to the `docs` bucket, which is set to private. These two policies are the only ones that let anyone read from or upload to it:

```sql
create policy "uploads" on storage.objects for insert to authenticated
with check (bucket_id = 'docs' and (storage.foldername(name))[1] = (select auth.jwt()->>'sub'));

create policy "reads" on storage.objects for select to authenticated
using (bucket_id = 'docs' and (select auth.jwt()->>'sub') = owner_id);
```

Do these keep each user's documents visible only to that user?

### Answer

Yes, for ordinary Storage API requests made with the user's session, the private bucket and owner policy restrict reads to that user. Uploads must land in a folder named with the uploader's own user ID, the per-user folder condition from Supabase's Storage access-control guide, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`. Reads require `(select auth.jwt()->>'sub') = owner_id`, the guide's condition for letting a user access only files they own. Policies on `storage.objects` control every file operation, including listing, download and creating signed URLs, so another signed-in user's listing leaves the file out and their download fails, and a signed-out visitor matches neither policy.

Two routes sit outside these per-request checks. A public bucket's public URL skips the policy check, so the private setting is essential. A signed URL is checked only when it is created, and creating one needs `select` access to the object, so the owner can create one, as can your server. An authorized owner can share the signed URL, and its recipient can use it without signing in as that owner. The owner policy protects ordinary requests made with a user's session; it does not prevent an authorized owner from sharing a link. The read policy needs no folder-name condition, because ownership decides.

Test: as user A, upload a file, then list and download it; as user B, the listing should omit it and the download should fail; signed out, the listing should disclose no private object (an empty result is fine) and a direct download should return no file.

### Claims to check against the source

1. **Claim:** Per-user folder condition
   **Source says:** "(storage.foldername(name))[1] = (select auth.jwt()->>'sub')"

2. **Claim:** Owner-only access
   **Source says:** "(select auth.jwt()->>'sub') = owner_id"

3. **Claim:** Policies cover every file operation
   **Source says:** "Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs."

4. **Claim:** Two cases skip the policy check
   **Source says:** "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The private bucket and owner-based read policy support the verdict for ordinary signed-in requests. The answer also explains the important exception: an authorized owner can create a signed URL and share it with someone who has no owner session. The only clarity issue is “as can your server.” The preceding sentence supplies the condition that the server must also have authority to sign. The user A, user B and signed-out checks are appropriate proposed tests. [Supabase Storage access control](https://supabase.com/docs/guides/storage/security/access-control) · [Supabase private-file downloads and signed URLs](https://supabase.com/docs/guides/storage/serving/downloads)
```
