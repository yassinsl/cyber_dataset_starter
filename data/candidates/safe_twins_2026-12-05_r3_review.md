# Review sheet: safe_twins_2026-12-05_r3.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

Checks: 0 of 9 rows FAIL; 9 rows FLAG, with 9 flag messages in all; 0 rows OK.

---

## 1. cyber-nextprefix-002-safe

**web_security / beginner / code_review**  ·  checks: **FLAG**

Source: [Unvalidated Redirects and Forwards Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-redirect-001, cyber-nextprefix-001 (same split group)

### Question

After login we send users back to the page they came from:

```javascript
const raw = req.query.next;
let target = '/';
if (typeof raw === 'string') {
  try {
    const url = new URL(raw, 'https://app.example.com');
    if (url.protocol === 'https:' && url.origin === 'https://app.example.com' &&
        !url.username && !url.password) {
      target = url.href;
    }
  } catch {
    // malformed input: keep '/'
  }
}
return res.redirect(target);
```

Does this stop the login page from sending users to other sites?

### Answer

Yes, because `new URL(raw, 'https://app.example.com')` reads `next` the way a browser would, and the redirect happens only when the parsed origin (scheme, host and port together) is exactly `https://app.example.com` and the URL carries no user name or password. That is the check the Unvalidated Redirects and Forwards cheat sheet calls for: compare the parsed scheme, canonical host and effective port against an explicit allowlist, avoid raw prefix or suffix matching, reject userinfo, and redirect with the validated URL. `https://app.example.com.evil.example/`, a URL with your host name placed before an `@`, `//evil.example` and `/\evil.example` all parse to another origin, and a value that cannot be parsed is caught, so each ends at `/`.

What arrives in `req.query.next` depends on the app's query parser. With Express 5's default `simple` parser, built on Node's `querystring`, `?next=/a&next=/b` gives an array; the `extended` parser can also give arrays or objects. `typeof raw === 'string'` sends all of these to `/`, and a custom parser that returns one string still faces the origin test.

Whether a user may open a given local page remains that page's own access check.

Test: log in with `next` set to each of those values, to `https://[` and to `/account`; only `/account` should be followed. Then send `next` twice under the app's configured parser: with the default `simple` parser the array falls back to `/`; with a custom parser that selects one string, the result follows that string's parsed origin, so `/account` is followed and `//evil.example` lands on `/`.

### Claims to check against the source

1. **Claim:** No raw prefix matching
   **Source says:** "Do not use raw prefix or suffix matching"

2. **Claim:** Compare parsed parts to an allowlist
   **Source says:** "Compare the parsed scheme, canonical host, and effective port against an explicit allowlist"

3. **Claim:** Reject userinfo; use the validated URL
   **Source says:** "Reject userinfo and ambiguous input, and redirect using the validated URL rather than transforming it afterward."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The redirect uses the validated URL. The repeated-parameter test now states the expected result for the configured parser.
```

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

Our build workflow looks like this, and requirements.txt pins every package, including transitive dependencies, to an exact version with a hash. The `some-org/setup-tool` line is illustrative: in the real file it names the full-length commit SHA we reviewed in that action's own repository. Are the two action references and Python dependencies pinned against unexpected version changes?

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

Yes, both action references name full-length commit SHAs and every Python package is pinned to an exact version with a hash, so none of them can change without an edit to this repository. ATT&CK's Application Developer Guidance mitigation (M1013) says developers should lock software dependencies to specific versions rather than pulling the latest version on build, and notes that GitHub Actions may be pinned to a specific commit hash rather than a tag or branch. `actions/checkout` names a commit instead of the movable `v4` tag, and the illustrative `some-org/setup-tool` line stands for the SHA you reviewed. With `--require-hashes`, pip installs only the hashed versions in `requirements.txt` and stops on any dependency missing from it. Because every line is pinned with `==` and a hash, adding `--upgrade` would not bring in newer releases; loosening a pin or hash, or a second `pip install` that skips the file, would.

The runner sits outside these pins. GitHub keeps updating its hosted runner images, so even a versioned label such as `ubuntu-24.04`, not only `ubuntu-latest`, gets new operating-system packages and tools. If the build environment must stay fixed, it needs a pin of its own, such as a container image referenced by digest.

Test: for each `uses:` line in the real file, confirm the SHA is a commit in that action's own repository, not a fork; run `pip download --require-hashes -r requirements.txt` and confirm every artifact matches its listed hash; then change one hash and confirm the install step fails.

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
NOTES: I previously requested the positive wording, and the revision follows it. I now want to restore the original question polarity while keeping its narrower scope. Ask **“Can either action reference or a listed Python dependency silently move to a newer version while these pins stay in place?”** The answer should open **“No,”** and the label should be **`secure · yes = problem · no`**. Keep the illustrative action clearly marked and the updated explanation of runner images. For the negative hash test, use a clean environment and deliberately invalidate the hash for the artifact actually selected. [pip secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/)
```

---

## 5. cyber-cors-002-safe

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [CORS Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/CORS_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-cors-001, cyber-cors-001-r2, cyber-corsallow-001 (same split group)

### Question

Our Node.js API serves `/api/account` to a single-page app at `https://app.example.com`. Users log in with a session cookie. To make CORS work, a developer added this middleware:

```javascript
const allowedOrigins = new Set(['https://app.example.com']);

app.use((req, res, next) => {
  const origin = req.headers.origin;
  if (origin && allowedOrigins.has(origin)) {
    res.setHeader('Access-Control-Allow-Origin', origin);
    res.setHeader('Access-Control-Allow-Credentials', 'true');
  }
  res.append('Vary', 'Origin');
  next();
});
```

Does this middleware create a security problem? If so, what should change?

### Answer

No, cross-origin access with credentials goes only to your own app. Both `Access-Control-Allow-Origin` and `Access-Control-Allow-Credentials` are set only when `Origin` is exactly `https://app.example.com`, which is what the CORS Security cheat sheet asks for: compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port) and echo it back only on an exact match. `null`, `http://app.example.com` and look-alikes such as `https://app.example.com.evil.example` miss the `Set` and get no CORS headers, and `Vary: Origin` stops a shared cache from replaying one origin's headers to another.

A `Set` lookup is the simplest exact check. The requirement is an exact match of the complete allowed origin, so any replacement, a regular expression included, must accept those exact strings and nothing else. An unanchored pattern, an `endsWith('example.com')` test or the `cors` package's `origin: true`, which reflects any request origin, would loosen it. The list should hold only origins you control. CORS does not replace authentication or authorization on `/api/account`, and cross-site request forgery needs its own defences.

Test: send `Origin: https://attacker.example.net`, `Origin: null` and `Origin: http://app.example.com` and confirm no `Access-Control-Allow-Origin` comes back; send `Origin: https://app.example.com` and confirm it is echoed with credentials and `Vary: Origin`.

### Claims to check against the source

1. **Claim:** Exact match against a fixed allowlist
   **Source says:** "Compare the `Origin` request header against a fixed allowlist of full origins (scheme, host and port), and only echo it back in `Access-Control-Allow-Origin` if it matches exactly."

2. **Claim:** Don't allow null
   **Source says:** "Don't allow `null`."

3. **Claim:** origin: true reflects any origin
   **Source says:** "Express `cors`: `origin: true` reflects any request origin."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The middleware grants browser read access only for the exact allowed origin. The test checks the response headers for allowed and disallowed origins.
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

Yes, this Dockerfile writes neither secret into the image. The npm token arrives through a BuildKit secret mount, which exposes the file inside the build container only while that `RUN` step runs, and `DB_PASS` no longer appears in the Dockerfile at all. That is the approach the Secrets Management cheat sheet recommends: secrets should never be hardcoded with Docker `ENV` or `ARG`, because they can leak with the container definitions, and mounts should come from the orchestrator, never be built in.

The mount protects the file itself, which never becomes part of a layer or the image's history. It does not control what runs while the file is mounted: BuildKit makes it readable to everything in that `RUN` step, and `npm ci` can run lifecycle scripts from your packages and their dependencies there. A script that copied `/root/.npmrc` into the image, or printed it, would put the token into a layer or the build log. Edits that would undo this are `ARG NPM_TOKEN`, `ENV DB_PASS=...`, and any new step that touches the mounted file.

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
NOTES: The lifecycle-script caveat is correct, but the opening still guarantees that neither secret was written into the image. Replace it with **“Yes, these are appropriate ways to supply the two secrets. BuildKit makes the npm credential available for that build step, and the orchestrator supplies the database password at runtime.”** Explain that a command or lifecycle script can persist or log the npm token. Replace “any new step that touches the mounted file” with the specific risky actions: copying, logging or exporting its contents. Keep the separate build-time and runtime marker tests. [Docker build secrets](https://docs.docker.com/build/building/secrets/) · [npm lifecycle scripts](https://docs.npmjs.com/cli/v10/using-npm/scripts/#npm-ci)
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

Two routes sit outside these policies, and both depend on settings the question rules out or on your server. A public bucket's public URL skips the policy check, so the private setting is essential. A signed URL is checked only when it is created, so any URL your server signs should be for the owner and short-lived. A folder-name condition on the read policy is unnecessary, because ownership already decides.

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
NOTES: Keep the revised opening and signed-out test. Correct the paragraph implying that signed links depend on the application server. An authenticated owner with `SELECT` access to the object can also create a signed download URL. A recipient can use that link until expiry. The owner policy protects ordinary requests made with a user’s session; it does not prevent an authorized owner from sharing a link. [Supabase signed-URL permissions](https://supabase.com/docs/reference/python/storage-from-createsignedurl)
```

---

## 10. cyber-tlsinspect-002-safe

**network_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [MITRE ATT&CK M1020 SSL/TLS Inspection](https://attack.mitre.org/mitigations/M1020)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: same document as cyber-tlsinspect-001 (same split group)

### Question

Our new proxy decrypts outbound HTTPS except banking and health sites, and re-encrypts it with certificates from our internal inspection CA, whose public certificate is installed on every managed staff laptop, so staff see no certificate warning. The proxy refuses sites whose own certificate is invalid, and only managed laptops can use it. Is this a sound way to run TLS inspection?

### Answer

Yes, the proxy re-encrypts with certificates from your internal CA, which every managed laptop trusts, and ATT&CK's SSL/TLS Inspection mitigation (M1020) asks for exactly that: use trusted internal or third-party certificates for traffic re-encryption after inspection. Staff no longer see warnings, so a warning that does appear still means something. Banking and health sites pass through undecrypted, in line with M1020's advice to avoid decrypting sensitive or privacy-related traffic such as financial or healthcare websites. On inspected connections a laptop sees only the proxy-issued certificate, so the proxy's refusal of sites with invalid certificates is what carries the browser's own check through the inspection.

The CA's private signing key is now the most sensitive part of the setup and needs strong protection. Installing the CA on personal devices or adding a second inspection CA would widen trust without improving inspection, and the exclusion list should change only through review.

Test: on a managed lab laptop, confirm an ordinary site loads without a warning and shows a certificate issued by your inspection CA; open a test banking site and confirm the connection passes through with the site's own certificate; then open a lab site with an expired certificate and confirm the proxy refuses it.

### Claims to check against the source

1. **Claim:** M1020 is SSL/TLS Inspection
   **Source says:** "SSL/TLS Inspection"

2. **Claim:** Use trusted certificates for re-encryption
   **Source says:** "Use trusted internal or third-party certificates for traffic re-encryption after inspection."

3. **Claim:** Avoid decrypting sensitive traffic
   **Source says:** "Avoid decrypting sensitive or privacy-related traffic, such as financial or healthcare websites, to comply with regulations."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer distinguishes inspected and excluded connections. The proposed test checks which certificate the laptop sees on each path.
```

---

## 11. cyber-setuidvim-002-safe

**linux_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [MITRE ATT&CK M1028 Operating System Configuration](https://attack.mitre.org/mitigations/M1028)  ·  license: LicenseRef-MITRE-ATTACK

Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7)

Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.

License (word for word from the pinned LICENSE.txt, sha256 738144f7fb05…): The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy.

Full license and disclaimers: https://raw.githubusercontent.com/mitre-attack/attack-stix-data/f59b03ecf828579d5f9e93683ce25b7e2e5fd9d7/LICENSE.txt  ·  terms of use: https://attack.mitre.org/resources/legal-and-branding/terms-of-use/

- FLAG: same document as cyber-setuidvim-001 (same split group)

### Question

Our admins edit root-owned configuration files with `sudoedit`; the setuid-root copy of vim they used before (`/usr/local/bin/vim-admin`) has been deleted. Our sudoers file allows `sudoedit` for each admin only on the files they manage and leaves `timestamp_type` at its default, `tty`, so each terminal asks for the password separately. Is this in line with ATT&CK's Operating System Configuration guidance?

### Answer

Yes, on both points the guidance covers. ATT&CK's Operating System Configuration mitigation (M1028) says applications with known shell escapes should not have the setuid or setgid bits set, and that the number of setuid or setgid programs should be minimized. Deleting `/usr/local/bin/vim-admin` removed one such program, and `sudoedit` needs no replacement: sudo copies the file, the admin edits the copy with their own privileges, and sudo writes it back. A shell escape from the editor therefore runs as the admin, not as root, and the sudoers rule limits which files each admin can change.

On sudo's time stamp, M1028 says keeping the tty_tickets setting enabled prevents leakage across tty sessions; `timestamp_type=tty`, which replaced it, keeps a separate time stamp per terminal.

Regressions to watch for are a setuid-root editor added back for convenience, a broad rule such as `sudoedit /etc/*`, `sudo vim` in place of `sudoedit` (vim would then run as root), and `timestamp_type=global`.

Test: as an admin, edit an allowed file with `sudoedit` and confirm the change is saved; try a file outside the rule and confirm it is refused; open a second terminal and confirm sudo asks for the password again; run `ls -l /usr/local/bin/vim-admin` and confirm no such file exists. A wider search such as `find / -xdev -perm -4000` stays on the root filesystem, so it would skip a separately mounted `/usr/local`.

### Claims to check against the source

1. **Claim:** M1028 is Operating System Configuration
   **Source says:** "Operating System Configuration"

2. **Claim:** No setuid on programs with shell escapes
   **Source says:** "Applications with known vulnerabilities or known shell escapes should not have the setuid or setgid bits set to reduce potential damage if an application is compromised."

3. **Claim:** Minimize setuid programs
   **Source says:** "Additionally, the number of programs with setuid or setgid bits set should be minimized across a system."

4. **Claim:** tty_tickets prevents leakage across ttys
   **Source says:** "Ensuring that the sudo tty_tickets setting is enabled will prevent this leakage across tty sessions."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The test checks the former editor path directly and correctly explains the filesystem boundary of the wider search.
```

---

## 19. cyber-k8ssecret-002-safe

**cryptography / beginner / explanation**  ·  checks: **FLAG**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-secretcommit-001, cyber-k8ssecret-001, cyber-dockerenv-001, cyber-dockerenv-002-safe (same split group)

### Question

We keep our Kubernetes `SealedSecret` manifests, including the production database password, in our private Git repository. The values were encrypted with `kubeseal` using the cluster's public key, and only the in-cluster Sealed Secrets controller holds the private key. Is this a safe way to store the password?

### Answer

Yes, the sealed value committed to Git is ciphertext, so the repository alone does not reveal the password. The Secrets Management cheat sheet describes this GitOps pattern: commit asymmetrically encrypted secrets to Git, with the `kubeseal` CLI encrypting a Kubernetes Secret into a `SealedSecret` custom resource and an in-cluster Sealed Secrets controller using its private key to decrypt it and create the standard Kubernetes Secret. Anyone reading the repository, a clone or a CI cache gets no password unless they also hold the controller's private key.

The protection now rests on that key: anyone holding it, including through a backup, can decrypt every sealed value. Protect backups with the same care as the password, since losing the key means sealing every secret again. A plain `Secret` manifest committed next to the sealed one, or a CI step that prints the unsealed Secret, would bypass it. Inside the cluster the value becomes an ordinary Secret, so the guide's advice to encrypt the orchestrator's secret storage and manage its keys still applies.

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
DECISION: fix
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: Replace “anyone holding [the key] can decrypt every sealed value” with **“Anyone holding a sealing private key or its backup can decrypt values sealed with the corresponding public key.”** A controller can retain multiple keys after rotation. If the matching key and all backups are lost, explain that recovery requires an existing plaintext copy or a replacement credential before resealing. Limit the Git confidentiality claim to the committed ciphertext. [Sealed Secrets key renewal and recovery](https://github.com/bitnami/sealed-secrets#sealing-key-renewal)
```

---

## 20. cyber-agentmemory-002-safe

**ai_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [AI Agent Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/AI_Agent_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0

- FLAG: same document as cyber-aiagent-001, cyber-agentmemory-001, cyber-agentconfirm-001, cyber-agentconfirm-002-safe (same split group)

### Question

Our support assistant is an LLM agent with long-term memory. After each chat it saves a summary to that customer's own memory store, after a check that validates and redacts the content and caps its size, and each entry expires after 90 days. The application chooses the store from the authenticated customer's identity, and the agent pulls memories only from that store into a new conversation and treats them as data, not instructions. This helps it remember fixes that worked. Can content one customer stores reach another customer's conversation?

### Answer

No, memories are saved to and read from one customer's own store, and the application picks that store from the authenticated identity, not from anything said in the chat. Text one customer plants has no route into another customer's context, and one customer's details cannot surface in someone else's replies. The AI Agent Security cheat sheet defines memory poisoning as malicious data persisted in agent memory to influence future sessions or other users, and asks you to implement memory isolation between users and sessions, validate and sanitize data before storing it, and set expiration and size limits. Your design validates and redacts before storing, caps size and expires entries, and choosing the store from the authenticated identity isolates memory between customers. Memory is meant to persist across one customer's own sessions, so it is not isolated there.

That is the boundary this question asks about. Because memory carries over, a customer can still store misleading content that affects their own later chats, which is why retrieved memories should stay untrusted data, as the guide says of all external data, and should never trigger tool calls by themselves. A shared store for fixes that worked, added later without review, would reopen the cross-customer path.

Test: in staging, have customer A's chat store a planted instruction and a made-up order number; as customer B, ask related questions and confirm neither appears in B's retrieved context or replies.

### Claims to check against the source

1. **Claim:** Memory poisoning
   **Source says:** "Memory Poisoning: Malicious data persisted in agent memory to influence future sessions or other users."

2. **Claim:** Isolate memory
   **Source says:** "Implement memory isolation between users/sessions."

3. **Claim:** Validate before storing
   **Source says:** "Validate and sanitize data before storing in agent memory."

4. **Claim:** Expiry and size limits
   **Source says:** "Set memory expiration and size limits."

5. **Claim:** External data is untrusted
   **Source says:** "Treat all external data as untrusted (user messages, retrieved documents, API responses, emails)."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The authenticated customer identity selects the memory store. The answer distinguishes cross-customer isolation from intentional memory across one customer’s sessions.
```
