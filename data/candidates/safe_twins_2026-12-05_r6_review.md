# Review sheet: safe_twins_2026-12-05_r6.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

Checks: 0 of 1 rows FAIL; 1 rows FLAG, with 1 flag messages in all; 0 rows OK.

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

The secret mount is temporary. `ENV` persists in the image configuration, and a sensitive `ARG` can appear in build history or provenance. The mount does not control what runs while the file is mounted. While the secret is mounted, a process with permission to read `/root/.npmrc` can access it. That includes a dependency install script if npm runs it with those permissions. A command or script could persist the token by copying `/root/.npmrc` into the image, or log it by printing it to the build output. Edits that would undo this are `ARG NPM_TOKEN`, `ENV DB_PASS=...`, and any command that copies, logs or exports the mounted file's contents.

Test: build with a disposable marker as the npm token, then search the image filesystem, `docker history --no-trunc`, `docker inspect`, any provenance attestations and the build log for it; it should not appear. Then start a container with a disposable database marker mounted only at run time, as the orchestrator does, and confirm the app reads it.

### Claims to check against the source

1. **Claim:** Never hardcode secrets with ENV or ARG
   **Source says:** "secrets themselves should never be hardcoded using docker ENV or docker ARG commands, as these can easily leak with the container definitions."

2. **Claim:** Mounts come from the orchestrator
   **Source says:** "Ensure that these mounts are mounted in by the orchestrator and never built-in, as this will leak the secret with the container definition."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: Both quotations match the pinned OWASP copy, and OWASP confirms the CC BY-SA 4.0 license. The answer correctly distinguishes the temporary npm credential from the database password supplied at runtime. Revision 6 fixes the earlier overstatement: a dependency script can read the mounted credential only if npm runs the script and its process has read permission. The label `secure · yes = safe · yes` fits the question. One small wording point: `ARG NPM_TOKEN` is risky when a secret value is passed through it. The declaration alone contains no token. The marker tests are proposed and were not run.
```
