# Review sheet: safe_twins_2026-12-05_r4.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

Checks: 0 of 4 rows FAIL; 4 rows FLAG, with 4 flag messages in all; 0 rows OK.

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

No, both action references name full-length commit SHAs and every Python package is pinned with `==` and a hash, so none can move to a newer version without an edit to this repository. ATT&CK's Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to specific versions rather than pulling the latest version on build, and notes that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. `actions/checkout` names a commit instead of the movable `v4` tag, and the illustrative `some-org/setup-tool` line stands for the SHA you reviewed. With `--require-hashes`, pip installs only the hashed versions in `requirements.txt` and stops on any dependency missing from it. Even `--upgrade` cannot bring in a newer release while every line keeps its pin and hash; loosening one, or a second `pip install` that skips the file, could.

The runner sits outside these pins. GitHub keeps updating its hosted runner images, so even a versioned label such as `ubuntu-24.04`, not only `ubuntu-latest`, gets new operating-system packages and tools. If the build environment must stay fixed, it needs a pin of its own, such as a container image referenced by digest.

Test: confirm each `uses:` SHA is a commit in that action's own repository, not a fork. In a clean virtual environment with pip's cache disabled, confirm the install succeeds and note which file pip downloads for one package. Then change that file's listed hash, not another hash on its line, and confirm the install fails.

### Claims to check against the source

1. **Claim:** M1013 is Application Developer Guidance
   **Source says:** "Application Developer Guidance"

2. **Claim:** Lock dependencies to specific versions
   **Source says:** "where possible, developers should lock software dependencies to specific versions rather than pulling the latest version on build."

3. **Claim:** Pin GitHub Actions to a commit hash
   **Source says:** "GitHub Actions may be pinned to a specific commit hash rather than a tag or branch."

### Your review

```
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: fix the hash test. Use two fresh virtual environments. In the first, with pip’s cache disabled, install the correctly pinned artifact and confirm success. In the second, install the same artifact with its expected hash deliberately changed and confirm a hash-mismatch error. Use a single local test wheel so the artifact is identical in both runs. Reusing the first environment can produce “already satisfied” and skip the check. Keep the action-SHA check. Tighten the wording to stay within 250 words. [pip install reference](https://pip.pypa.io/en/stable/cli/pip_install/#cmdoption-force-reinstall)
```

---

## 6. cyber-dockerenv-002-safe

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001, cyber-dockerenv-001 (same split group)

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

The mount is temporary: Docker makes the file available inside the build container only for that `RUN` instruction, instead of storing it in the image as `ARG` or `ENV` would. It does not control what runs while the file is mounted. Every command in that step can read it, including the lifecycle scripts `npm ci` runs, which can come from your dependencies. A command or script could persist the token by copying `/root/.npmrc` into the image, or log it by printing it to the build output. Edits that would undo this are `ARG NPM_TOKEN`, `ENV DB_PASS=...`, and any command that copies, logs or exports the mounted file's contents.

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
NOTES: distinguish `ARG`, `ENV` and the secret mount. Replace the sentence that treats `ARG` and `ENV` alike with: “The secret mount is temporary. `ENV` persists in the image configuration, and a sensitive `ARG` can appear in build history or provenance.” Keep the point that npm dependency lifecycle scripts running with access to the mounted file can copy or log it. Retain the separate build-time and runtime marker tests. [Docker build variables](https://docs.docker.com/build/building/variables/) · [npm install-script policy](https://docs.npmjs.com/cli/v11/commands/npm-ci#allow-scripts)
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

Two routes sit outside these per-request checks. A public bucket's public URL skips the policy check, so the private setting is essential. A signed URL is checked only when it is created, and creating one needs `select` access to the object, so the owner can create one with their own session, as can your server. Anyone holding the link can download the file until it expires. The owner policy protects ordinary requests made with a user's session; it does not prevent an authorized owner from sharing a link. A folder-name condition on the read policy is unnecessary, because ownership already decides.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: clarify what sharing a signed link permits. Replace “Anyone holding the link can download the file until it expires” with: “An authorized owner can share the signed URL, and its recipient can use it without signing in as that owner.” This answers the privacy question directly. Smart CDN can serve a cached response after token expiry, so avoid promising an exact cutoff. Keep the owner, other-user and signed-out checks. [Supabase signed URLs](https://supabase.com/docs/reference/python/storage-from-createsignedurl) · [Smart CDN behavior](https://supabase.com/docs/guides/storage/cdn/smart-cdn)
```

---

## 19. cyber-k8ssecret-002-safe

**cryptography / beginner / explanation**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001, cyber-dockerenv-001, cyber-dockerenv-002-safe (same split group)

### Question

We keep our Kubernetes `SealedSecret` manifests, including the production database password, in our private Git repository. The values were encrypted with `kubeseal` using the cluster's public key, and only the in-cluster Sealed Secrets controller holds the private key. Is this a safe way to store the password?

### Answer

Yes, the sealed value committed to Git is ciphertext, so that committed value does not reveal the password. The Secrets Management cheat sheet describes this GitOps pattern: commit asymmetrically encrypted secrets to Git, with the `kubeseal` CLI encrypting a Kubernetes Secret into a `SealedSecret` custom resource and an in-cluster Sealed Secrets controller using its private key to decrypt it and create the standard Kubernetes Secret. Reading that ciphertext in the repository, a clone or a CI cache gives no password without the matching private key.

Anyone holding a sealing private key or its backup can decrypt values sealed with the corresponding public key. The controller can keep several keys after rotation, and each still decrypts what it sealed, so protect every key and backup like the password. If the matching key and all backups are lost, recovery requires an existing plaintext copy or a replacement credential before resealing. A plain `Secret` manifest committed next to the sealed one, or a CI step that prints the unsealed Secret, would bypass the encryption. Inside the cluster the value becomes an ordinary Secret, so the guide's advice to encrypt the orchestrator's secret storage and manage its keys still applies.

Test: seal a throwaway value with the same `kubeseal` setup, apply it to a lab namespace, and confirm the controller creates a Secret holding exactly that value; then apply the same manifest to a lab cluster whose controller has a different key and confirm it is not unsealed.

### Claims to check against the source

1. **Claim:** Commit asymmetrically encrypted secrets
   **Source says:** "commit asymmetrically encrypted secrets to Git (the GitOps pattern)"

2. **Claim:** kubeseal creates a SealedSecret
   **Source says:** "the `kubeseal` CLI encrypts a Kubernetes Secret into a `SealedSecret` custom resource"

3. **Claim:** Only the controller decrypts
   **Source says:** "The encrypted resource is committed to Git, and an in-cluster Sealed Secrets controller uses its private key to decrypt the resource and create the standard Kubernetes Secret."

4. **Claim:** Encrypt the orchestrator storage
   **Source says:** "When the orchestrator stores secrets (e.g., Kubernetes Secrets), make sure that the storage backend of the orchestrator is encrypted and you manage the keys well."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer correctly limits decryption to values sealed with the matching key, covers rotation and backups, and proposes a disposable-value test with a different-key controller.
```
