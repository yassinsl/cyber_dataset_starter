# Review sheet: batch6_vibeguard_findings_fixes_r3.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

**Reviewer: Yassin Lahssini**

## About this sheet (batch 6, revision 3, 2026-12-02)

- **Revision requested by Yassin Lahssini** for original batch rows 1, 12 and 18, each from the version he named. Draft author: Claude (AI). Pending his decision.
- Checker: 0 FAIL, 0 FLAG on these 3; 0 FAIL, 7 FLAG on the combined 20 (shared pages, unchanged). Quotes: 16 word for word, 3 after formatting normalization, 0 missing.
- Labels unchanged. Tests in the answers are proposed; Claude did not run any of them.

## 1. cyber-rlsoff-001

**web_security / beginner / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 4f8924dd16283bcb671697076914f9ac048feb069d4a781214c79fe749d0fae3)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Original batch row: 1. Base version: revision 1. Status: **Revision requested by Yassin Lahssini.** AI-generated revision 3 (Claude), pending his decision.
- His request (2026-12-02): Row 1 · `cyber-rlsoff-001` · start from revision 1. Make the opening read: “Yes, assuming your Data API exposes the `public` schema, a signed-out visitor using the publishable key can read and change `customers` with the grants you described.” The question establishes the grants and RLS status. Schema exposure is the remaining assumption. [Pinned Supabase Data API guide](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx)
- What changed: Opening sentence replaced with your wording, which states the remaining assumption (the Data API exposes `public`). Nothing else changed.

**Before (revision 1):** Yes, as described, anyone with your publishable key can read and change this table through the Data API.

**After (revision 3):** Yes, assuming your Data API exposes the `public` schema, a signed-out visitor using the publishable key can read and change `customers` with the grants you described.

### Changed claims and their sources

| Kind | Claim | Source | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Exposure through the Data API is the condition for grant-based access without RLS | [Supabase Docs: Securing your API (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx), Enable RLS policies | "Tables and views exposed through the Data API without RLS can be accessed by any role with matching grants." | yes |
| analyst judgment | The question establishes the grants and RLS status; exposure of the `public` schema is the remaining assumption, now stated in the opening. | — | — | — |

- Test in the answer: proposed; Claude did not run it.

### Question

We created a `customers` table in the `public` schema from the SQL Editor and never enabled Row Level Security. Our project is older and still gives `anon` and `authenticated` the default privileges on new tables. The table holds names, emails and phone numbers, and our web app uses the publishable key. Is this a problem?

### Answer

Yes, assuming your Data API exposes the `public` schema, a signed-out visitor using the publishable key can read and change `customers` with the grants you described. Access depends on the operation and the role. The Row Level Security guide says grants decide whether a role can run an operation on the table at all, and policies decide which rows that operation applies to. On existing projects, a new table in `public` starts with every privilege granted to all three roles, and the guide warns that a table in an exposed schema without RLS is readable and writable by any role with a grant on it. So a signed-out visitor can `select` every customer and, with the `insert`, `update` and `delete` grants, add, change or remove rows.

Fix it:
- Enable RLS on the table.
- Revoke all grants from `anon`, which signed-out visitors don't need here, and from `authenticated`; grant back to `authenticated` only the operations your app uses. Adding policies doesn't take grants back.
- Write one policy per operation, for example letting each signed-in user read only their own row.

Test this repaired configuration, with no `anon` grant, on a local copy with pgTAP. As `anon`, expect a `select` to fail with a permission error: a missing grant raises a `42501` error before any policy runs. As a test user, expect only that user's row. If you instead kept `select` for `anon` with no `anon` policy, expect an empty result.

### Claims to check against the source

1. **Claim:** A table without RLS in an exposed schema is readable and writable by roles with grants
   **Source says:** "A table in an exposed schema without RLS is readable and writable by any role with a grant on it."

2. **Claim:** Grants decide operations; policies decide rows
   **Source says:** "Grants decide whether a role can run an operation on the table at all. Policies decide which rows that operation applies to."

3. **Claim:** New public tables start with every privilege for all three roles
   **Source says:** "On existing projects, a new table in `public` starts with every privilege already granted to all three roles."

4. **Claim:** Policies don't take grants back
   **Source says:** "Adding policies doesn't take those grants back."

5. **Claim:** Enable RLS on every exposed table
   **Source says:** "Enable RLS on every table in an exposed schema."

6. **Claim:** A missing grant raises 42501 before any policy runs
   **Source says:** "A missing grant raises a `42501` error before any policy runs."

7. **Claim:** A using clause filtering rows out raises nothing
   **Source says:** "raises nothing, matches zero rows"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The opening names all three conditions for exposure. The test distinguishes a missing grant from a policy that returns zero rows.
```

---

## 2. cyber-rotatelegacy-001

**incident_response / intermediate / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/security/rotate-leaked-api-keys.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 73116f819d5e5091bb2e6c4ff3a3a25d9cb7578ad63685926a793385d9915822)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Original batch row: 12. Base version: original. Status: **Revision requested by Yassin Lahssini.** AI-generated revision 3 (Claude), pending his decision.
- His request (2026-12-02): Row 12 · `cyber-rotatelegacy-001` · start from the original. Replace “avoided an outage” with “reduced the risk of an outage.” The scenario confirms that the components migrated. It gives no uptime result. [Pinned Supabase key-rotation guide](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx)
- What changed: "avoided an outage" replaced with "reduced the risk of an outage". Nothing else changed.

**Before (original):** Confirming that every component used the new keys before deactivating avoided an outage.

**After (revision 3):** Confirming that every component used the new keys before deactivating reduced the risk of an outage.

### Changed claims and their sources

| Kind | Claim | Source | Ctrl+F text | Found |
|---|---|---|---|---|
| primary quote | Wait until every component uses the new key before retiring | [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx) (pinned) | "Unless someone is actively using the leaked key, wait until every component uses the new key before you start." | yes |
| analyst judgment | The scenario confirms the migration but gives no uptime result, so the answer claims a reduced risk, not an avoided outage. | — | — | — |

- Test in the answer: proposed; Claude did not run it.

### Question

Our legacy `service_role` key was committed to a public repository. We removed the code that exposed it, created a new secret key, moved our server and Edge Functions to it, replaced the legacy `anon` key in our web and mobile apps with a publishable key, confirmed every component uses the new keys, and then deactivated the legacy keys. Is this the right way to handle the leak?

### Answer

Yes, this follows Supabase's rotation procedure in the right order. The Rotate a leaked API key guide says to fix the root cause of the leak before you rotate anything, then to create a new secret key, replace the compromised key with it, and retire the compromised key. Because the leaked key was a legacy `service_role` key, the guide adds a step you also took: replace the legacy `anon` key with a publishable key in your browser and mobile clients, since retiring the compromised key deactivates both legacy keys. Confirming that every component used the new keys before deactivating reduced the risk of an outage.

Keep it that way:
- If you find a client you missed, do not re-enable the legacy keys; the guide says to move it to a new key, because re-enabling restores the compromised key.
- Review your project's logs for use of the old key while it was public, and treat anything it could reach as exposed.
- Keep secret keys out of repositories.

Test: send a request with the old `service_role` key and confirm it is rejected; then confirm the web app, mobile app and server all still work.

### Claims to check against the source

1. **Claim:** Fix the root cause first
   **Source says:** "Fix the root cause of the leak before you rotate anything."

2. **Claim:** Create, replace, retire
   **Source says:** "To rotate the key, create a new secret key, replace the compromised key with it, then retire the compromised key."

3. **Claim:** Legacy service_role: also replace anon; retiring deactivates both
   **Source says:** "If the compromised key is a legacy `service_role` key, also replace the legacy `anon` key with a publishable key in your browser and mobile clients. Retiring the compromised key deactivates both legacy keys."

4. **Claim:** Do not re-enable legacy keys
   **Source says:** "If you find a client you missed after you deactivate the legacy keys, move it to a new key rather than re-enabling them, because re-enabling restores the compromised key."

5. **Claim:** Confirm every component uses the new key
   **Source says:** "Confirm that every component now uses the new key."

6. **Claim:** Wait until every component uses the new key
   **Source says:** "Unless someone is actively using the leaked key, wait until every component uses the new key before you start."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both legacy keys are accounted for. The revision describes reduced outage risk without claiming an observed uptime result.
```

---

## 3. cyber-anonrestrict-001

**identity_security / advanced / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 e50606a28f7043a2ab7e55a54e9c61d00081d4f50b995d7055f8df2ccae7c765)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Original batch row: 18. Base version: revision 2. Status: **Revision requested by Yassin Lahssini.** AI-generated revision 3 (Claude), pending his decision.
- His request (2026-12-02): Row 18 · `cyber-anonrestrict-001` · start from revision 2. Correct the stale-token explanation in both the answer and its evidence note. Use this wording: “After a guest links an identity, their existing token can still mark them as anonymous until it refreshes. Your helper reads `is_anonymous` from the caller’s current `auth.users` row, so it recognizes the change as soon as that row is updated.” In the evidence note, quote the passage that begins “If your policies check the `is_anonymous` claim” so the condition is visible. Keep the `secure` label and the three proposed insert tests. [Pinned Supabase anonymous-access guide](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)
- What changed: The stale-token explanation is replaced with your wording, in the answer, and the evidence note now quotes the passage beginning "If your policies check the `is_anonymous` claim", so the condition is visible. Label and the three proposed insert tests unchanged.

**Before (revision 2):** Your helper reads the current caller's own `auth.users` row through `auth.uid()`, as the guide's helper does, which also avoids a stale claim: a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes.

**After (revision 3):** After a guest links an identity, their existing token can still mark them as anonymous until it refreshes. Your helper reads `is_anonymous` from the caller's current `auth.users` row, so it recognizes the change as soon as that row is updated.

### Changed claims and their sources

| Kind | Claim | Source | Ctrl+F text | Found |
|---|---|---|---|---|
| primary quote | The stale-token problem applies to policies that check the claim | [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx) (pinned) | "If your policies check the `is_anonymous` claim, a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes, which can take up to the JWT expiry time." | yes |
| analyst judgment | The helper reads the current `auth.users` row, so it sees the change once that row is updated, unlike a claim check. | — | — | — |

- Test in the answer: proposed; Claude did not run it.

### Question

Guests sign in anonymously to browse our news feed, and only permanent users may post. RLS is enabled on `public.news_feed`, and `authenticated` has `INSERT` on the table. Here are our insert policies. `private.is_permanent_user()` is a `security definer` function in a schema the Data API doesn't expose; it reads the current caller's own row in `auth.users`, found with `auth.uid()`, returns true only if `is_anonymous` is false, and sets `search_path = ''`. Is this setup safe?

```sql
create policy "Only permanent users can post"
on public.news_feed as restrictive for insert
to authenticated
with check ( (select private.is_permanent_user()) );

create policy "Signed-in users can post as themselves"
on public.news_feed for insert
to authenticated
with check ( (select auth.uid()) = author_id );
```

### Answer

Yes, as written guests cannot post and permanent users can post only as themselves. `authenticated` holds `insert` and RLS is on, so every insert must pass your policies, and PostgreSQL combines them strictly: all the permissive policy expressions are combined using OR, all the restrictive ones using AND, and the results using AND. Your restrictive policy requires a permanent user; your permissive policy requires `author_id` to be the caller. The anonymous-access guide explains why this split matters: an anonymous user uses the `authenticated` role, so the role alone cannot separate guests, and it says to make the anonymous-user check a restrictive policy so other policies can't bypass it. After a guest links an identity, their existing token can still mark them as anonymous until it refreshes. Your helper reads `is_anonymous` from the caller's current `auth.users` row, so it recognizes the change as soon as that row is updated.

Keep it that way:
- Keep the function in the unexposed schema with `search_path = ''`, as the guide says.
- Add the same restrictive check to `update` and `delete` if guests must not change posts either.

Test on a local copy: as a guest, confirm an `insert` is refused; as a permanent user, confirm posting with your own `author_id` succeeds; as that permanent user, confirm posting with another user's `author_id` is refused.

### Claims to check against the source

1. **Claim:** Anonymous users use the authenticated role
   **Source says:** "An anonymous user uses the `authenticated` role, like a permanent user."

2. **Claim:** Make the check restrictive
   **Source says:** "Make the anonymous-user check a restrictive policy so other policies can't bypass it."

3. **Claim:** Read the current state through a security definer function
   **Source says:** "To check the current state, read `is_anonymous` from `auth.users` through a `security definer` function."

4. **Claim:** Unexposed schema and empty search_path
   **Source says:** "Create the function in a schema the Data API doesn't expose, such as `private`, and set `search_path = ''`."

5. **Claim:** A claim check treats a linked guest as anonymous until the session refreshes
   **Source says:** "If your policies check the `is_anonymous` claim, a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes, which can take up to the JWT expiry time."

6. **Claim:** The guide's helper checks the caller's own row via auth.uid()
   **Source says:** "where id = (select auth.uid()) and is_anonymous is false"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The corrected explanation ties the refresh delay to the token claim. The helper reads current account status, and the insert policies also enforce authorship.
```
