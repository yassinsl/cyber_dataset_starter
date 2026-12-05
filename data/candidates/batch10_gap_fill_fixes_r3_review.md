# Review sheet: batch10_gap_fill_fixes_r3.jsonl

**Reviewer: Yassin Lahssini** · Draft author: Claude (revision 2), with two passages written by Yassin Lahssini

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 10, row 22, revision 3, 2026-12-03)

> **Status (2026-12-03): approved by you (5/5/5) and saved** (`batch10_approval_2026-12-03_part3.md`). **Batch 10: 30 of 30 approved; 200 current examples** (214 approved records, 14 superseded). The batch 9 and batch 10 label decisions stay pending for their separate review.

- Revision 3 is revision 2 of row 22 (`batch10_gap_fill_fixes_r2.jsonl`, sha256 `c76ef85ed5f1…`) with **your two replacements, word for word**; nothing else changed. Copy of your message: `batch10_review_message_2026-12-03_part3.md`.
- Before your approval was recorded, Claude checked that the sha256 of the corrected `answer` (UTF-8) starts with `4a4c14bd25cc`, as you stated: it is `4a4c14bd25cc…`. 239 words.
- Checks Claude ran (actual): `candidates.py check` 0 FAIL, 1 FLAG ("same document as cyber-publicbucket-001 (same split group)"); quotes 6 of 6 found in the pinned page; label unchanged; 199 project tests pass.
- Test in the answer: proposed; Claude did not run it.

## 22. cyber-storagefolder-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-publicbucket-001 (same split group)

- Status: revision 3 (revision 2 by Claude + your two replacements, 2026-12-03). **Approved by you**; saved.
- Proposed verdict label (Claude draft, pending your separate label review): insecure · yes = safe · no (unchanged).
- What changed (your words): the bullet "- Keep `docs` a private bucket. Storage …" became "- Keep `docs` private. A public bucket serves files by URL without checking download policies. Previously issued signed URLs can still grant access after a policy change. With Smart CDN, the same signed URL can serve a cached response after token expiry until the edge cache entry expires." The test paragraph became "Test: Upload as A and confirm A can list and download the file. As B, confirm the listing omits A’s file and the download fails. Signed out, verify the unsigned public URL does not return that file’s contents."
- Supporting source (outside page, not one of this row's quoted facts): [Supabase Smart CDN documentation](https://supabase.com/docs/guides/storage/cdn/smart-cdn#signed-urls-and-cdn-caching), section "Signed URLs and CDN caching". Read by Claude's page reader on 2026-12-03 (nothing downloaded): it says a cached response "can continue to be served for the same signed URL" until the CDN cache duration expires, even if the token has expired. This supports the Smart CDN sentence you wrote.

<details><summary>Answer before (revision 2)</summary>

No, both policies treat `private` as one shared folder. The first folder name must equal the constant `'private'`, so any signed-in user can upload there and, through the `select` policy, read and list every file in it, other users' documents included. Supabase's storage access-control guide uses this policy to let authenticated users upload into a folder called `private`; it doesn't make files private per user.

Fix both policies, keeping the bucket check:
- Uploads: use the guide's per-user example, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`, with your app uploading to `<user id>/file.pdf`.
- Reads: compare the file's owner with the signed-in user, as the guide's "Individual user Access" example does: `(select auth.jwt()->>'sub') = owner_id`.
- Keep `docs` a private bucket. Storage skips policies for downloads through a public bucket's URL and for signed URLs, so signed URLs made under the old policies keep working until they expire; check how long yours last.
- Before switching, confirm each existing file's `owner_id` matches the user its folder names: a moved file belongs to whoever moved it, and files created with the service key have no owner. Check whether anyone already read files that weren't theirs.

Test: with two test users, upload a file as user A. As user B, list the folder and assert A's file isn't in the results, since an empty listing also succeeds; then assert B's download fails. Without signing in, confirm the file's public URL returns nothing. User A should still list and download it.

</details>

### Question

Our Supabase app lets each signed-in user upload private documents to the `docs` bucket. We created these two policies:

```sql
create policy "uploads" on storage.objects for insert to authenticated
with check (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');

create policy "reads" on storage.objects for select to authenticated
using (bucket_id = 'docs' and (storage.foldername(name))[1] = 'private');
```

Do these keep each user's documents visible only to that user?

### Answer

No, both policies treat `private` as one shared folder. The first folder name must equal the constant `'private'`, so any signed-in user can upload there and, through the `select` policy, read and list every file in it, other users' documents included. Supabase's storage access-control guide uses this policy to let authenticated users upload into a folder called `private`; it doesn't make files private per user.

Fix both policies, keeping the bucket check:
- Uploads: use the guide's per-user example, `(storage.foldername(name))[1] = (select auth.jwt()->>'sub')`, with your app uploading to `<user id>/file.pdf`.
- Reads: compare the file's owner with the signed-in user, as the guide's "Individual user Access" example does: `(select auth.jwt()->>'sub') = owner_id`.
- Keep `docs` private. A public bucket serves files by URL without checking download policies. Previously issued signed URLs can still grant access after a policy change. With Smart CDN, the same signed URL can serve a cached response after token expiry until the edge cache entry expires.
- Before switching, confirm each existing file's `owner_id` matches the user its folder names: a moved file belongs to whoever moved it, and files created with the service key have no owner. Check whether anyone already read files that weren't theirs.

Test: Upload as A and confirm A can list and download the file. As B, confirm the listing omits A’s file and the download fails. Signed out, verify the unsigned public URL does not return that file’s contents.

### Claims to check against the source

1. **Claim:** The example is one shared folder called private
   **Source says:** "This example demonstrates how you would allow authenticated users to upload files to a folder called private inside my_bucket_id:"

2. **Claim:** Per-user folder example
   **Source says:** "This example demonstrates how you would allow authenticated users to upload files to a folder called with their users.id inside my_bucket_id:"

3. **Claim:** Per-user folder condition
   **Source says:** "(storage.foldername(name))[1] = (select auth.jwt()->>'sub')"

4. **Claim:** Owner-only reads
   **Source says:** "Allow a user to access a file that was previously uploaded by the same user:"

5. **Claim:** Owner condition
   **Source says:** "using ( (select auth.jwt()->>'sub') = owner_id );"

6. **Claim:** Policies are skipped for public-bucket URLs and signed URLs
   **Source says:** "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The corrected answer covers per-user policies, private-bucket access and cached signed URLs. The test establishes that the owner can retrieve the known file and then checks both cross-user and signed-out access to that same file.
```
