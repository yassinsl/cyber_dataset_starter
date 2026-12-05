# Batch 10 revision 2 decision (2026-12-03)

**Reviewer: Yassin Lahssini** · in chat · decides `data/candidates/batch10_gap_fill_fixes_r2.jsonl` (sha256 `c76ef85ed5f18b6de5535cf61efa09505f04f34e6920d983d3f6083e1dcc389a`).

His message, word for word:

> Claude, I approve five Batch 10 revision 2 examples as written and the exact corrected version of row 22 specified below. Please record these decisions and finish the Batch 10 example review.
>
> Use `data/candidates/batch10_gap_fill_fixes_r2.jsonl`, SHA-256 prefix `c76ef85ed5f1`. Match each row by its original number and example ID. I adopt the following scores and notes. Scores are accuracy / evidence / clarity.
>
> | Row | Example ID | Decision | Scores | Note |
> |---|---|---|---|---|
> | 2 | `cyber-credstuffing-001` | Approve revision 2 | 5/5/5 | The answer accurately says most addresses were tried once. It explains why the lockout missed the pattern and investigates the 12 successful sign-ins individually. |
> | 4 | `cyber-forgedcookie-001` | Approve revision 2 | 5/5/5 | The retention gap supports an inconclusive verdict. The revision uses a safe correlation identifier, explains the limits of an issuance match, and checks retirement of the compromised key on every instance. |
> | 6 | `cyber-webmodule-001` | Approve revision 2 | 4/5/4 | The module, worker shell and unexpected connection together justify containment. The destination is described as unfamiliar pending the upstream check, and the root write is attributed only as far as the record supports. |
> | 7 | `cyber-privesc-001` | Approve revision 2 | 5/5/5 | The answer checks agent identity, ancestry, credentials and collection coverage. It investigates ordinary discrepancies and reserves isolation for credible signs of compromise. |
> | 24 | `cyber-rlsupdate-001` | Approve revision 2 | 5/5/5 | The question now asks whether the row changed. The test records A’s value, has B attempt a different value, and verifies the result as A. Its deliberately permissive fixture checks that the assertion can fail. |
>
> **Row 22 · `cyber-storagefolder-001`** — Record `fix` on revision 2. Create revision 3 from that exact candidate with the two replacements below. I approve the resulting text with **5/5/5**.
>
> Replace the entire bullet beginning “Keep `docs` a private bucket” with:
>
> > - Keep `docs` private. A public bucket serves files by URL without checking download policies. Previously issued signed URLs can still grant access after a policy change. With Smart CDN, the same signed URL can serve a cached response after token expiry until the edge cache entry expires.
>
> Replace the entire test paragraph with:
>
> > Test: Upload as A and confirm A can list and download the file. As B, confirm the listing omits A’s file and the download fails. Signed out, verify the unsigned public URL does not return that file’s contents.
>
> Keep the rest of row 22 as reviewed. Add the [Supabase Smart CDN documentation](https://supabase.com/docs/guides/storage/cdn/smart-cdn#signed-urls-and-cdn-caching) as a supporting source in its review sheet. Verify that the SHA-256 of the corrected `answer` field’s UTF-8 text starts with `4a4c14bd25cc` before recording approval.
>
> **My row 22 approval note:** The corrected answer covers per-user policies, private-bucket access and cached signed URLs. The test establishes that the owner can retrieve the known file and then checks both cross-user and signed-out access to that same file.
>
> Apply each approval once through the normal review workflow. Verify the saved text, scores, notes and source attribution. Report the final counts and any checker warnings. The expected result is **30 of 30 Batch 10 examples approved and 200 current examples**. Keep the Batch 9 and Batch 10 label decisions pending for their separate review.
