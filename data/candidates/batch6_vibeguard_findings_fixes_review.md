# Review sheet: batch6_vibeguard_findings_fixes.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 6, revision 1, 2026-12-02)

- These are **AI-generated revisions (Claude), pending your review**, of 15 batch 6 drafts. Each follows a correction request that you pasted on 2026-12-02 (a **Codex recommendation**, AI feedback, not a human review); the request is copied word for word in each block.
- The other 5 drafts are carried forward unchanged (Codex recommends them; its scores are noted in `batch6_vibeguard_findings_review.md`, outside the review boxes).
- Original drafts are preserved in `batch6_vibeguard_findings.jsonl`. Ids are unchanged (none was approved).
- **Primary quotes:** 71 of 71 found in the pinned primary records (Supabase commit `6482c700f9bf`, OWASP commit `7af0ef1b745f`).
- **Supplemental sources** (listed separately in each block, not part of the one-document quote check): 14 of 14 Ctrl+F texts found. Pinned Supabase pages are checked against the collected record text; PostgreSQL and Next.js pages were downloaded on 2026-12-02.
- **Checker:** 0 FAIL, 4 FLAG on these 15 (shared pages within the revision file); 0 FAIL, 7 FLAG on the combined 20 (same as the original baseline).
- **Labels:** none changed. **Tests in the answers are proposed;** Claude did not run any of them.

### Balance projection (hypothetical, not a result)

**Current state (2026-12-02): batch 5 examples were approved; batch 5 labels and batch 6 human decisions remain pending.**

Only if the batch 5 suggested labels are accepted, and all 20 batch 6 rows (current versions: 5 original, 15 revision 1) are approved with their suggested labels, the dataset check over 110 examples would give:

- Failures: 0. Warnings: 0.
- Verdicts: insecure 48, partial 17, secure 29, insufficient 13, explanation 3.
- All 96 yes/no questions: 49 are "yes = safe" and 47 are "yes = problem". Of those 96, 13 have the answer "can't tell". That leaves 83 with a definite answer: 46 are "yes = safe" and 37 are "yes = problem". Of the 83 definite answers, 44 are "no" and 39 are "yes" (53% "no").
- Answers that open with "No", by verdict: {'insecure': 17, 'secure': 10, 'partial': 2}; with "Yes": {'insecure': 16, 'partial': 8, 'secure': 15}.
- Revision 1 changes no labels, so these counts equal the earlier projection.

A correct label must not be changed to improve these numbers.

## 1. cyber-rlsoff-001

**web_security / beginner / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 4f8924dd16283bcb671697076914f9ac048feb069d4a781214c79fe749d0fae3)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 3** (`batch6_vibeguard_findings_fixes_r3.jsonl`), after a revision requested by Yassin Lahssini. Review revision 3, not this version; leave this box empty.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Make the proposed test match the repaired grants. If `anon` has no `SELECT`, expect a permission error. If it retains `SELECT` and no applicable RLS policy allows a row, expect an empty result. State which configuration the test uses. [Supabase RLS guide](https://supabase.com/docs/guides/database/postgres/row-level-security)
- What changed: The fix now states the configuration (no `anon` grant), and the test expects a permission error for `anon`, citing the guide's 42501 rule; the alternative configuration (kept `select`, no policy) expects an empty result.
- Label (Claude suggestion): insecure · yes = problem · yes (unchanged).
- Question: unchanged.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| primary quote | A missing grant raises 42501 before any policy runs | [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx) (pinned) | "A missing grant raises a `42501` error before any policy runs." | yes |
| primary quote | Denied by a using clause: no error, zero rows | [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx) (pinned) | "raises nothing, matches zero rows" | yes |
| analyst judgment | The repaired configuration revokes every `anon` grant; the alternative (kept `select`, no `anon` policy) is named with its different expected result. | — | — | — |
| proposed test (not run) | pgTAP: as anon, a permission error; as a test user, only their row; with a kept anon select and no anon policy, an empty result. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

We created a `customers` table in the `public` schema from the SQL Editor and never enabled Row Level Security. Our project is older and still gives `anon` and `authenticated` the default privileges on new tables. The table holds names, emails and phone numbers, and our web app uses the publishable key. Is this a problem?

### Answer

Yes, as described, anyone with your publishable key can read and change this table through the Data API. Access depends on the operation and the role. The Row Level Security guide says grants decide whether a role can run an operation on the table at all, and policies decide which rows that operation applies to. On existing projects, a new table in `public` starts with every privilege granted to all three roles, and the guide warns that a table in an exposed schema without RLS is readable and writable by any role with a grant on it. So a signed-out visitor can `select` every customer and, with the `insert`, `update` and `delete` grants, add, change or remove rows.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 2. cyber-autoexpose-001

**web_security / intermediate / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/api/securing-your-api.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 30397cccd6b922a28fdc25a5a9b253762f2c3a5e9c40aea499a46a89100db533)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch6_vibeguard_findings_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Establish whether `billing_runs` is in an exposed schema and which existing grants it has. If the intended lesson is that it remains readable, put the exposed schema and existing `SELECT` grant in the question. The setting for new tables alone cannot establish current access. [Supabase Data API guide](https://supabase.com/docs/guides/api/securing-your-api)
- What changed: The question now establishes that `billing_runs` is in the exposed `public` schema, has no RLS, and that `anon` and `authenticated` still hold `select` (checked). The answer draws the "readable" conclusion from those facts.
- Label (Claude suggestion): partial · yes = safe · no (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| primary quote | Exposed without RLS: any role with matching grants | [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx) (pinned) | "Tables and views exposed through the Data API without RLS can be accessed by any role with matching grants." | yes |
| analyst judgment | Current access now follows from facts in the question (exposed `public` schema, `select` grant checked, no RLS), not from the new-table setting. | — | — | — |
| proposed test (not run) | Publishable key, no session: rows before the fix, refused after. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

Last month we turned off "Automatically expose new tables" in our Data API settings. Some older internal tables were created before that. One of them, `billing_runs`, is in the `public` schema, which the Data API exposes; it has no RLS, and we checked that `anon` and `authenticated` still hold the `select` grant it received when it was created. Are those older tables now off the Data API?

### Answer

No, that setting changed new tables only; your older tables keep their grants and stay reachable. The Securing your API guide says changes to default privileges, including the platform default change, apply only to new objects, and that existing tables keep their grants and stay reachable through the Data API. `billing_runs` is in an exposed schema and `anon` and `authenticated` still hold `select` on it, and the guide warns that tables and views exposed through the Data API without RLS can be accessed by any role with matching grants. So anyone with your publishable key can read every row. New tables, by contrast, now need explicit grants, so the change helped but did not cover what already existed.

Fix the older tables:
- For tables clients should never reach, revoke their grants with `revoke all on table public.your_table from anon, authenticated, service_role;`. The guide notes that leaving out `service_role` keeps server-side access with a secret key.
- For tables clients do need, enable RLS and grant only the operations they use.
- Consider a schema the Data API does not expose; the guide says internal tables and helper functions remain in schemas that aren't exposed.

Test: on a staging copy, call `billing_runs` with the publishable key and no session, confirm rows come back before the fix, then confirm the request is refused after it.

### Claims to check against the source

1. **Claim:** Default-privilege changes apply only to new objects
   **Source says:** "Changes to default privileges, including the platform default change, apply only to new objects."

2. **Claim:** Existing tables keep their grants
   **Source says:** "Existing tables keep their grants and stay reachable through the Data API."

3. **Claim:** Revoke grants to remove Data API access
   **Source says:** "revoke all on table public.your_table from anon, authenticated, service_role;"

4. **Claim:** Leave out service_role for server access
   **Source says:** "Leave out `service_role` to keep server-side access with a secret key."

5. **Claim:** Internal objects in unexposed schemas
   **Source says:** "Internal tables and helper functions remain in schemas that aren't exposed."

6. **Claim:** Exposed tables without RLS: any role with matching grants
   **Source says:** "Tables and views exposed through the Data API without RLS can be accessed by any role with matching grants."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 3. cyber-viewinvoker-001

**web_security / advanced / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 4f8924dd16283bcb671697076914f9ac048feb069d4a781214c79fe749d0fae3)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlsoff-001 (same split group)


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Keep the verdict for the PostgreSQL 15 invoker view. Explain that default view behavior depends on the owner’s privileges and RLS status. With `security_invoker = true`, the caller needs the relevant privileges on the view and underlying relations, and the caller’s RLS policies apply. [PostgreSQL 15 CREATE VIEW](https://www.postgresql.org/docs/15/sql-createview.html)
- What changed: The answer now explains default view behavior from the owner's privileges and RLS status, and what `security_invoker = true` changes (the caller's privileges on the view and base table, and the caller's RLS), citing PostgreSQL 15. Verdict unchanged.
- Label (Claude suggestion): secure · yes = problem · no (unchanged).
- Question: unchanged.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Default: the view owner's permissions decide access | [PostgreSQL 15: CREATE VIEW](https://www.postgresql.org/docs/15/sql-createview.html), Notes | "By default, access to the underlying base relations referenced in the view is determined by the permissions of the view owner." | yes |
| supplemental source | Default: the view owner's RLS policies apply | [PostgreSQL 15: CREATE VIEW](https://www.postgresql.org/docs/15/sql-createview.html), Notes | "If any of the underlying base relations has row-level security enabled, then by default, the row-level security policies of the view owner are applied" | yes |
| supplemental source | security_invoker: the invoking user's policies and permissions | [PostgreSQL 15: CREATE VIEW](https://www.postgresql.org/docs/15/sql-createview.html), Notes | "However, if the view has security_invoker set to true, then the policies and permissions of the invoking user are used instead" | yes |
| supplemental source | security_invoker: the caller needs permissions on the view and base relations | [PostgreSQL 15: CREATE VIEW](https://www.postgresql.org/docs/15/sql-createview.html), Notes | "Thus, the user of a security invoker view must have the relevant permissions on the view and its underlying base relations." | yes |
| analyst judgment | "Whether RLS binds that owner": on Supabase, views are usually owned by `postgres`, which the RLS guide says bypasses RLS by default. | — | — | — |
| proposed test (not run) | Two test users see only their own orders through the view; anon sees none. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

We are on Postgres 15. Our `orders` table has RLS policies that let each signed-in user see only their own orders. We added this view for the order history page:

```sql
create view public.my_order_history
with (security_invoker = true)
as select id, total, created_at, user_id from public.orders;
```

Does this view open a hole in our RLS?

### Answer

No, as written the view respects your RLS, because of `security_invoker = true`. The Row Level Security guide explains the risk it avoids: views bypass RLS by default because they are usually created with the `postgres` user. PostgreSQL's manual gives the reason: by default, access to the underlying base relations is determined by the permissions of the view owner, and the owner's row-level security policies apply, so a default view's results depend on its owner's privileges and whether RLS binds that owner. With `security_invoker` set to true, the policies and permissions of the invoking user are used instead, and the user of a security invoker view must have the relevant permissions on the view and its underlying base relations. A signed-in user querying your view sees what the `orders` policies already allow, their own orders, provided they hold `select` on both the view and `orders`.

Keep it that way:
- Keep `security_invoker = true` on every view in an exposed schema, and recheck it whenever migrations recreate views.
- Grant `select` on the view and the table only to the roles that need it.
- On older Postgres versions, the guide says to revoke access from `anon` and `authenticated` or put the view in an unexposed schema instead.

Test: on a local copy, sign in as two test users and confirm each sees only their own orders through the view, and that `anon` sees none.

### Claims to check against the source

1. **Claim:** Views bypass RLS by default
   **Source says:** "Views bypass RLS by default because they are usually created with the `postgres` user."

2. **Claim:** A view can hand out protected rows
   **Source says:** "A view over a protected table hands out every row its policies were meant to withhold, so a view needs the same attention as a table."

3. **Claim:** security_invoker in Postgres 15 and above
   **Source says:** "In Postgres 15 and above, make a view obey the RLS policies of its underlying tables when invoked by `anon` and `authenticated` by setting `security_invoker = true`."

4. **Claim:** Older versions: revoke or unexposed schema
   **Source says:** "In older versions of Postgres, protect your views by revoking access from the `anon` and `authenticated` roles, or by putting them in an unexposed schema."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The PostgreSQL 15 example accounts for the caller’s permissions on both the view and the underlying table.
```

---

## 4. cyber-rlstests-001

**vulnerability_analysis / intermediate / uncertainty**  ·  checks: **OK**

Source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 02729b3bf4d422d1b74c1053215f4949aee600e1db82e9b61a5fd6c5566d56ab)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): End the question with **“Do these policies actually isolate each user’s data?”** The untested policy behavior supports `not enough info · yes = safe · —`.
- What changed: Question ending changed to "Do these policies actually isolate each user's data?" Answer unchanged.
- Label (Claude suggestion): not enough info · yes = safe · — (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| analyst judgment | The question now asks directly whether the untested policies isolate each user's data; "not enough info" follows from the untested behavior. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

We enabled RLS on all 30 of our tables and wrote policies for each one. Nobody has tested the policies yet. Do these policies actually isolate each user's data?

### Answer

I can't tell from this alone: enabling RLS and writing policies shows intent, but whether each policy allows and blocks the right requests is still unknown. Supabase's testing guide exists for exactly this gap: it says to prove each Row Level Security (RLS) policy allows and blocks what you meant by running pgTAP tests against your local database, to catch policy mistakes before they reach production. Policies that read reasonably can still be wrong, for example by applying to the wrong role.

To answer, I would need:
- For each table, which roles may run `select`, `insert`, `update` and `delete`, and on which rows.
- Test results that check both allowed and refused requests for `anon` and `authenticated`, including a second user who must not see the first user's rows.
- The grants each role holds, since they decide which operations are possible before any policy runs.

Test: write one pgTAP file per table and run `supabase test db` on your local stack. The guide's example file runs in one transaction that rolls back at the end, so the test data never persists, and it switches role and user for each assertion the way a signed-in user's request does.

### Claims to check against the source

1. **Claim:** Prove each policy allows and blocks what you meant
   **Source says:** "Prove each Row Level Security (RLS) policy allows and blocks what you meant by running pgTAP tests against your local database."

2. **Claim:** Catch mistakes before production
   **Source says:** "Catch policy mistakes before they reach production."

3. **Claim:** The test file rolls back
   **Source says:** "The file runs in one transaction that rolls back at the end, so the test data never persists."

4. **Claim:** Role and user per assertion
   **Source says:** "`set local role` and `request.jwt.claim.sub` set the role and user each assertion runs as, the way a signed-in user's request does."

5. **Claim:** Run the tests
   **Source says:** "supabase test db"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The verdict stays open until tests show that each user can access their own records and cannot access another user’s records.
```

---

## 5. cyber-colprivilege-001

**identity_security / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Column Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/column-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/column-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 0b4d6dd4bd831860fedf29a60eb865f9bf6ac71fc0c703df75f43312876ef27a)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Keep the column-permission finding. For the shown `UPDATE` policy, PostgreSQL already reuses `USING` when `WITH CHECK` is omitted. Explain that protecting the `role` column requires narrowing update privileges or moving roles to a protected table. The proposed test should confirm that editing a display name still works while editing the role is refused. [PostgreSQL CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html)
- What changed: The "add a `with check` clause" advice is replaced: PostgreSQL already reuses `using` when `with check` is omitted (PostgreSQL CREATE POLICY), so protecting `role` needs narrower update privileges or a protected roles table. Test unchanged in substance, display-name case first.
- Label (Claude suggestion): insecure · yes = problem · yes (unchanged).
- Question: unchanged.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | UPDATE policy without WITH CHECK reuses USING | [PostgreSQL (current): CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html), UPDATE | "If only a USING clause is specified, then that clause will be used for both USING and WITH CHECK cases." | yes |
| analyst judgment | "A row-ownership check does not limit which columns change." | — | — | — |
| proposed test (not run) | Display-name edit works; setting your own role to admin is refused. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

Our `profiles` table has a `role` column that our admin pages check. Each user may edit their own profile through the Data API with this policy, and `authenticated` keeps its default table-level `update` grant. Is there a problem?

```sql
create policy "Users can update their own profile"
on public.profiles for update
to authenticated
using ( (select auth.uid()) = id );
```

### Answer

Yes, any signed-in user can make themselves an admin, because the policy controls which rows they can update, not which columns. The Column Level Security guide shows the same pattern and warns that it gives the owner full access to update the row, including all of the columns. It also notes that with the default table-level `UPDATE` privilege, the `authenticated` role can update all the columns in the table, so a user can send an update that sets their own `role` to `admin`. Adding a `with check` clause would not close this: PostgreSQL already uses the `using` clause for both cases when `with check` is omitted, and a row-ownership check does not limit which columns change.

Fix it by narrowing what users can update:
- Move roles to a separate table that users cannot write. The guide recommends RLS policies in combination with a dedicated table for handling user roles, rather than column privileges for most users.
- Or revoke the table-level `update` and grant `update` only on the columns users may change; the guide warns that revoking a column-level privilege leaves a table-level one in effect, so start at the table level.

Test: on a local copy, as a test user, confirm editing your display name still works and that setting your own `role` to `admin` is refused.

### Claims to check against the source

1. **Claim:** Row policy gives full update of all columns
   **Source says:** "However, this gives the post owner full access to update the row, including all of the columns."

2. **Claim:** Default table-level UPDATE privilege
   **Source says:** "By default, our table will have a table-level `UPDATE` privilege, which means that the `authenticated` role can update all the columns in the table."

3. **Claim:** Recommended: a dedicated roles table
   **Source says:** "Instead, we recommend using RLS policies in combination with a dedicated table for handling user roles."

4. **Claim:** Table-level privilege stays in effect
   **Source says:** "If you have both, and you revoke the column-level privilege, the table-level privilege will still be in effect."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The row-ownership policy still permits edits to the owner’s `role` column. Both proposed fixes address who may change that column.
```

---

## 6. cyber-frontendkey-001

**web_security / beginner / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Securing your data](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/secure-data.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/secure-data.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 787f577281ba854af76e705b43af3fbfc946cb6de5ae4c2dada31c9bd2117f08)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Close the scope gap between “every table our React app reads” and “our data.” Either ask about only the named tables, or establish that every client-reachable table containing private data was reviewed. Keep the point that finding a publishable key in browser code is expected.
- What changed: Scope gap closed: the question now says every table the Data API exposes was reviewed and each one holding private data has RLS, owner-only policies and narrow grants; it asks "Does that key expose our private data?" The point that a publishable key in browser code is expected is kept.
- Label (Claude suggestion): secure · yes = problem · no (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| analyst judgment | The question now establishes that every Data API-exposed table holding private data was reviewed, so "our private data" is in scope. | — | — | — |

- Concern: "secure" is scoped to the reviewed setup; it does not verify the policies themselves.
- Test in the answer: proposed; Claude did not run it.

### Question

Our React app creates its Supabase client with the publishable key. We reviewed every table the Data API exposes: each one that holds private data has RLS enabled, with policies that give each signed-in user only their own rows, and each role is granted only the operations it uses. Our secret key exists only in server code. VibeGuard found the publishable key in our JavaScript bundle. Does that key expose our private data?

### Answer

No, from what you describe the publishable key in your bundle is expected and does not expose your private data. The Securing your data guide says your publishable key is safe to expose with RLS enabled, because row access permission is checked against your access policies and the user's JSON Web Token (JWT). Its list for frontend access matches what you reviewed: turn on RLS for your tables, configure policies to grant the least privileges necessary for your app to function, and use the publishable key when you create a Supabase client. It also draws the line you kept: secret and service role keys are never safe to expose because they bypass RLS.

Keep it that way:
- Treat every new table as exposed until it has RLS, policies and narrow grants, and add it to the review.
- Keep the secret key in server-side environment variables, never in a variable your bundler ships.
- If your project still shows a legacy `anon` key, the guide says to treat it like a publishable key.

Test: on a staging project, call each exposed table with only the publishable key and no session, and confirm nothing private returns; then sign in as two test users and confirm each sees only their own rows.

### Claims to check against the source

1. **Claim:** Publishable key safe with RLS
   **Source says:** "Your publishable key is safe to expose with RLS enabled, because row access permission is checked against your access policies and the user's JSON Web Token (JWT)."

2. **Claim:** Frontend: RLS and least privileges
   **Source says:** "Turn on Row Level Security (RLS) for your tables and properly configure your access policies to grant the least privileges necessary for your app to function"

3. **Claim:** Use the publishable key in clients
   **Source says:** "Use your Supabase publishable key when you create a Supabase client"

4. **Claim:** Secret and service role keys are never safe to expose
   **Source says:** "Unlike your publishable key, your secret and service role keys are never safe to expose because they bypass RLS."

5. **Claim:** Legacy anon key: treat like publishable
   **Source says:** "Older projects may also show an `anon` key. Treat it like a publishable key"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The conclusion rests on the stated review of all exposed private tables, their grants and their user-specific policies.
```

---

## 7. cyber-tenantbypass-001

**secure_coding / advanced / explanation**  ·  checks: **OK**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): The `BYPASSRLS` role establishes that RLS does not enforce tenant isolation on this request path. To conclude that cross-tenant disclosure is possible through the header, state that the API uses the supplied tenant ID without checking the caller’s membership. Otherwise keep disclosure conditional. [OWASP Multi-Tenant Security](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
- What changed: The question now states that the API uses the header's tenant ID without checking the caller's membership, so the disclosure conclusion follows from the facts given.
- Label (Claude suggestion): insecure · yes = safe · no (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| analyst judgment | The cross-tenant disclosure conclusion now rests on a fact stated in the question: the API uses the header's tenant ID without a membership check. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

Our multi-tenant API server reads the tenant from an `X-Tenant-ID` request header and uses that tenant ID directly, without checking that the caller belongs to that tenant. It queries Postgres through a connection whose role has `BYPASSRLS`, because that was easiest. Our tables have tenant RLS policies. Does RLS protect our tenants from each other here?

### Answer

No, on this request path RLS protects nothing, and the tenant comes from a value the client controls. OWASP's Multi-Tenant Security cheat sheet notes that `FORCE ROW LEVEL SECURITY` does not constrain a superuser or a role with the `BYPASSRLS` attribute. Its advice is to connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role, and not to serve ordinary tenant-scoped requests through a privileged connection. The header is the second problem: the cheat sheet says to treat client-supplied tenant identifiers as selectors only and to verify that the authenticated principal is authorized to act in the selected tenant. Because your API uses the header without checking membership, any caller can set `X-Tenant-ID` to another tenant and read its data.

Fix it:
- Serve requests with a least-privileged role without `BYPASSRLS`, and reserve the privileged role for migrations and explicitly authorized admin jobs.
- Take the tenant from the verified token or session, then check that the user belongs to it.
- Check the deployed request role, not only the one in your configuration.

Test: on staging, call the API as a user of tenant A with `X-Tenant-ID` set to tenant B and confirm it is refused; then confirm the request role shows `rolbypassrls` as false in `pg_roles`.

### Claims to check against the source

1. **Claim:** FORCE RLS does not constrain superusers or BYPASSRLS roles
   **Source says:** "`FORCE ROW LEVEL SECURITY` applies policies to a table owner. It does not constrain a superuser or a role with the `BYPASSRLS` attribute"

2. **Claim:** Least-privileged role for requests
   **Source says:** "Connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role."

3. **Claim:** No privileged connection for tenant requests
   **Source says:** "Do not serve ordinary tenant-scoped requests through a privileged connection."

4. **Claim:** Client tenant IDs are selectors only
   **Source says:** "Treat client-supplied tenant identifiers as selectors only. Verify that the authenticated principal is authorized to act in the selected tenant."

5. **Claim:** Reserve privileged connections
   **Source says:** "Reserve privileged connections for migrations and explicitly authorized administrative jobs."

6. **Claim:** Check the deployed role
   **Source says:** "Check the deployed request role, not only the role declared in source-controlled configuration."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer identifies both defects: the server trusts a client-selected tenant and queries with a role that bypasses RLS.
```

---

## 8. cyber-pubkeyfound-001

**vulnerability_analysis / beginner / uncertainty**  ·  checks: **OK**

Source: [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/getting-started/api-keys.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 76ece58285de38720624601f6f8b4845f6f05eaa0b989d80934185b292dfdf32)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Ask **“Given only this scan result, is any private database data accessible?”** The answer can then explain what evidence is missing and retain `not enough info · yes = problem · —`.
- What changed: Question ending changed to "Given only this scan result, is any private database data accessible?"; the answer's first words now say "this scan result". Label unchanged.
- Label (Claude suggestion): not enough info · yes = problem · — (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| analyst judgment | The question now asks only what this scan result shows, which keeps "not enough info". | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

VibeGuard's key scan found a key starting with `sb_publishable_` in our site's JavaScript. Given only this scan result, is any private database data accessible?

### Answer

I can't tell from this scan result alone: a publishable key in browser code is expected, so what matters is what that key can reach. The API keys guide says to use a publishable key for anything you ship, such as a browser or mobile app, because anyone can read it, so it only reaches what Row Level Security allows. It also says every key resolves to a built-in Postgres role, and that role is what your Row Level Security policies match on. So the key itself is not the finding; the grants and policies for the roles it maps to are.

To answer, I would need to know:
- Whether RLS is enabled on every table the Data API exposes; the guide asks you to confirm that you have enabled Row Level Security on all tables.
- Which privileges `anon` and `authenticated` hold on each table.
- Whether any policy gives signed-out visitors rows that should be private.
- Whether a secret or legacy `service_role` key also appears anywhere in the site, which would be a different and serious finding.

Test: on a staging copy, call each exposed table with only that publishable key and no session, record which rows each request returns, and repeat as a signed-in test user.

### Claims to check against the source

1. **Claim:** Publishable key: anyone can read it; reaches what RLS allows
   **Source says:** "Anyone can read it, so it only reaches what Row Level Security allows"

2. **Claim:** Every key resolves to a Postgres role
   **Source says:** "Every key resolves to a built-in Postgres role, and that role is what your Row Level Security policies match on."

3. **Claim:** Shipped environments are public
   **Source says:** "These environments are always considered public because anyone can retrieve the key from the source code or build artifacts."

4. **Claim:** Confirm RLS on all tables
   **Source says:** "You have enabled Row Level Security on all tables."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Finding a publishable key alone leaves private-data access unknown. The answer identifies the grants and policies needed to decide.
```

---

## 9. cyber-secretkeyclient-001

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/getting-started/api-keys.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 76ece58285de38720624601f6f8b4845f6f05eaa0b989d80934185b292dfdf32)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-pubkeyfound-001 (same split group)


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Keep the insecure verdict. In the proposed build test, use a unique, harmless stand-in value in the server-secret variable and check that the value is absent from the production-equivalent client assets. A search for the generic `sb_secret_` prefix can match SDK or example text. Retain the admin and non-admin checks. [Next.js environment variables](https://nextjs.org/docs/app/guides/environment-variables)
- What changed: The build test now uses a unique, harmless stand-in value in the server-secret variable and checks the production client assets for that value, instead of searching for the generic `sb_secret_` prefix. The Next.js inlining behavior is now cited (supplemental). Admin and non-admin checks kept.
- Label (Claude suggestion): insecure · yes = problem · yes (unchanged).
- Question: unchanged.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Next.js inlines NEXT_PUBLIC_ values into browser JavaScript | [Next.js: Environment variables](https://nextjs.org/docs/app/guides/environment-variables), Bundling Environment Variables for the Browser | "It will be inlined into any JavaScript sent to the browser." | yes |
| supplemental source | Other variables stay in the Node.js environment | [Next.js: Environment variables](https://nextjs.org/docs/app/guides/environment-variables), Bundling Environment Variables for the Browser | "Non-NEXT_PUBLIC_ environment variables are only available in the Node.js environment, meaning they aren't accessible to the browser" | yes |
| analyst judgment | "A search for `sb_secret_` alone can match SDK or example text." | — | — | — |
| proposed test (not run) | Unique harmless stand-in value in the server variable; production build; value absent from client assets; admin works through the server, non-admin refused. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

To let our admin dashboard skip RLS, we added these lines to our Next.js `.env` and read the second one in a client component. Is this a problem?

```bash
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_SECRET_KEY=sb_secret_...
```

### Answer

Yes, this ships your secret key to every visitor's browser, and a secret key bypasses every RLS policy. Next.js inlines `NEXT_PUBLIC_` values into any JavaScript sent to the browser, and the API keys guide's example `.env` warns about server-only keys: never prefix these, or your bundler will ship the key. The guide says a secret key bypasses every Row Level Security policy you have, and never to put one in a browser, a shipped application, or source control. Supabase refuses a secret key sent from a browser with HTTP 401 Unauthorized, but the guide warns that an attacker can still use the key from other tools. Treat it as leaked.

Fix it:
- Rename the variable without the `NEXT_PUBLIC_` prefix, read it only in server code, and run admin actions there after checking the user's admin rights; the guide lists admin tools that run authorization checks first among a secret key's proper uses.
- Rotate the key as soon as you fix the cause of the leak.

Test: put a unique, harmless stand-in value, such as a random marker string, in the server-secret variable, make a production build, and confirm that value is absent from the client assets. A search for `sb_secret_` alone can match SDK or example text. Then confirm an admin action works through the server and fails for a non-admin test user.

### Claims to check against the source

1. **Claim:** Never prefix server-only keys
   **Source says:** "# Server-only. Never prefix these, or your bundler will ship the key."

2. **Claim:** Secret key bypasses every policy; never in a browser
   **Source says:** "A secret key bypasses every Row Level Security policy you have. Never put one in a browser, a shipped application, or source control."

3. **Claim:** Browser block returns 401, but other tools still work
   **Source says:** "The browser block returns HTTP 401 Unauthorized, but an attacker can still use the key from other tools."

4. **Claim:** Admin tools must check authorization first
   **Source says:** "Admin and back-office tools that run authorization checks first."

5. **Claim:** Rotate after fixing the cause
   **Source says:** "Rotate a leaked key as soon as you fix the cause of the leak."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The client component exposes the secret. A harmless unique marker gives the proposed build test a meaningful result.
```

---

## 10. cyber-secretcommit-001

**incident_response / beginner / explanation**  ·  checks: **OK**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch6_vibeguard_findings_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Add the incident-response decision that changes the order of operations. If unauthorized use is active, retire the exposed key immediately and account for the service interruption. Otherwise describe the normal replacement, migration and retirement sequence. Use the pinned Supabase rotation guide for these product-specific steps and keep OWASP as the primary source. [Supabase key rotation](https://supabase.com/docs/guides/security/rotate-leaked-api-keys)
- What changed: Added the incident decision that changes the order: active misuse means retiring the key immediately and accepting the interruption; otherwise the normal replace-then-retire sequence. These product steps cite the pinned Supabase rotation guide (supplemental); OWASP stays the primary source.
- Label (Claude suggestion): insecure · yes = safe · no (unchanged).
- Question: unchanged.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Actively used leaked key: retire right away | [Supabase Docs: Rotate a leaked API key (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx), Procedure | "If someone is actively using the leaked key, retire it right away with the steps in Retire the compromised key, even though components that still use it stop working until you replace it." | yes |
| supplemental source | Otherwise: wait until every component uses the new key | [Supabase Docs: Rotate a leaked API key (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx), 3. Retire the compromised key | "Unless someone is actively using the leaked key, wait until every component uses the new key before you start." | yes |
| supplemental source | Normal sequence: create, replace, retire | [Supabase Docs: Rotate a leaked API key (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx), Procedure | "To rotate the key, create a new secret key, replace the compromised key with it, then retire the compromised key." | yes |
| analyst judgment | The incident decision (active misuse or not) sets the order of operations. | — | — | — |
| proposed test (not run) | Old key rejected after deletion; servers work with the new key. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

A Supabase secret key (starting with `sb_secret_`) sat in a config file in our public GitHub repository for two weeks. We deleted the file in a new commit. Are we safe now?

### Answer

No, deleting the file does not make the key safe: it was public for two weeks and keeps working until you revoke it. OWASP's Secrets Management cheat sheet says that when secrets are no longer required or potentially compromised, you must securely revoke them to restrict access. A deleted file stays in the repository's history and in any copy made while it was public, so treat the key as compromised.

First decide whether the key is being misused now:
- If it is, retire it immediately and accept that services still using it stop until they have the new key. Supabase's rotation guide says to retire an actively used leaked key right away, even though components that still use it stop working.
- If not, fix how the key reached the repository, create a new secret key, move every server component to it, and only then delete the exposed key; the guide says to wait until every component uses the new key.
- Either way, review your project's logs for activity with the old key during those two weeks.
- Store secrets in a secrets manager; the cheat sheet describes centralizing the storage, provisioning, auditing, rotation and management of secrets to prevent them from leaking.

Test: after deleting the old key, send a request with it and confirm it is rejected; then confirm your servers work with the new key.

### Claims to check against the source

1. **Claim:** Revoke potentially compromised secrets
   **Source says:** "When secrets are no longer required or potentially compromised, you must securely revoke them to restrict access."

2. **Claim:** Centralize secrets management
   **Source says:** "There is a growing need for organizations to centralize the storage, provisioning, auditing, rotation and management of secrets to control access to secrets and prevent them from leaking and compromising the organization."

3. **Claim:** Automate rotation
   **Source says:** "It is therefore better to automate the rotation of keys or at least ensure that the process is sufficiently supported by IT."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 11. cyber-getsession-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/server-side/creating-a-client.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 5481bd73db949af8b932b5a9a854f9de3093920d558373986a3cca66d72bfbac)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch6_vibeguard_findings_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Explain both defects in the guard: it trusts an unverified session and never checks admin membership. An ordinary signed-in non-admin demonstrates the second defect. Test signed-out, signed-in non-admin and authorized-admin cases. Keep claims about exposed data conditional on what the server and database authorize.
- What changed: The answer now names both defects: an unverified session and no admin membership check (an ordinary signed-in user passes). Data exposure is kept conditional. The test now covers signed-out, signed-in non-admin and admin cases.
- Label (Claude suggestion): insecure · yes = safe · no (unchanged).
- Question: unchanged.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| analyst judgment | Second defect: the guard never checks admin membership, so an ordinary signed-in user passes. | — | — | — |
| analyst judgment | Exposure of admin data stays conditional on what the server code and the database authorize. | — | — | — |
| proposed test (not run) | Signed out (with a hand-made unsigned cookie): /login; ordinary signed-in user: refused; admin: page. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

Our Next.js app guards `/admin` pages in its Proxy (formerly middleware) with this check, and the admin pages then load data with the server client. Does this protect the admin pages?

```ts
const { data: { session } } = await supabase.auth.getSession()
if (!session && request.nextUrl.pathname.startsWith('/admin')) {
  return NextResponse.redirect(new URL('/login', request.url))
}
```

### Answer

No, this guard has two defects. First, it trusts the session cookie without verifying it: the server-side guide says never to trust `supabase.auth.getSession()` inside server code such as Proxy, because it reads the session out of the cookie without revalidating it, and it warns that anyone can forge the session cookie, so trusting it without verification lets an attacker render another user's page. Second, it checks only that a session exists, never that the user is an admin, so any ordinary signed-in user passes it too. Whether someone who passes then sees admin data depends on what the page's server code and the database authorize for that request.

Fix it:
- Use `supabase.auth.getClaims()`, which the guide says verifies the token's signature on every call, to protect pages and user data.
- Then check admin membership on the server before rendering anything.
- Keep RLS on the admin tables, so a mistake in page code does not expose rows.

Test on a staging build, three ways: signed out, including with a hand-made unsigned session cookie, expect `/login`; signed in as an ordinary test user, expect a refusal; as a real admin, expect the page.

### Claims to check against the source

1. **Claim:** getSession reads the cookie without revalidating
   **Source says:** "It reads the session out of the cookie without revalidating it."

2. **Claim:** The session cookie can be forged
   **Source says:** "Anyone can forge the session cookie, so trusting it without verification lets an attacker render another user's page."

3. **Claim:** Use getClaims to protect pages
   **Source says:** "Always use `supabase.auth.getClaims()` to protect pages and user data."

4. **Claim:** getClaims verifies the signature
   **Source says:** "`getClaims()` verifies the token's signature on every call."

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 12. cyber-getclaims-001

**identity_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/server-side/creating-a-client.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 5481bd73db949af8b932b5a9a854f9de3093920d558373986a3cca66d72bfbac)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-getsession-001 (same split group)


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): To claim that RLS independently protects the underlying data, say in the question that the admin-page query runs under the verified caller’s identity with an RLS-enforcing database role. Keep the server-side admin membership check. [Supabase API keys](https://supabase.com/docs/guides/getting-started/api-keys)
- What changed: The question now states that admin-page queries run under the verified caller's identity through the `authenticated` role with RLS enforced, and no secret key is used; the answer cites the API keys guide (supplemental) for why that matters. The server-side membership check is kept.
- Label (Claude suggestion): secure · yes = problem · no (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Policies never apply to a secret key | [Supabase Docs: API keys (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx), Postgres roles and Row Level Security | "Policies never apply to a secret key, because `service_role` has the `BYPASSRLS` attribute." | yes |
| supplemental source | A signed-in user with a publishable key maps to authenticated | [Supabase Docs: API keys (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx), Postgres roles and Row Level Security | "Write your Row Level Security policies for the `anon` and `authenticated` roles." | yes |
| analyst judgment | The independent RLS protection now rests on the question's statement that admin queries run as the verified caller under `authenticated` with no secret key. | — | — | — |
| proposed test (not run) | Each admin route: signed out, normal user, admin; only the admin sees data. | — | — | — |

- Concern: "secure" is scoped to page protection as described; it assumes the admin-table RLS is correct.
- Test in the answer: proposed; Claude did not run it.

### Question

In our Next.js app, the Proxy refreshes sessions with `supabase.auth.getClaims()`. Every admin page's server code calls `getClaims()` again, checks that the user is in our `admins` table, and redirects everyone else to `/login` before loading any data. The admin pages query the database with the signed-in user's verified token, so the queries run as the `authenticated` role with RLS enforced; no secret key is used. The admin tables have RLS that allows only admins. Is there a gap in how these pages are protected?

### Answer

No, I don't see a gap in what you describe: the pages verify the user on the server before loading anything, and the data has its own protection. The server-side guide says anyone can forge the session cookie and to always use `supabase.auth.getClaims()` to protect pages and user data, because `getClaims()` verifies the token's signature on every call. It also describes the Proxy's job as refreshing the Auth token by calling `supabase.auth.getClaims()`, which yours does. Because the admin queries run as the verified caller through the `authenticated` role, not with a secret key, the admin-table policies apply on their own; Supabase's API keys guide notes that policies never apply to a secret key. A signed-out visitor gets the login page and no admin data.

Keep it that way:
- Return the `supabaseResponse` object that `setAll` last built from the Proxy; the guide warns that an earlier response doesn't carry the refreshed cookies, so the user is signed out on the next request.
- Give every new admin route the same membership check, and never switch the admin queries to a secret key.

Test: on a staging build, open each admin route signed out, as a normal test user and as an admin, and confirm only the admin sees data.

### Claims to check against the source

1. **Claim:** Forged cookies; use getClaims
   **Source says:** "Anyone can forge the session cookie, so trusting it without verification lets an attacker render another user's page. Always use `supabase.auth.getClaims()` to protect pages and user data."

2. **Claim:** getClaims verifies the signature
   **Source says:** "`getClaims()` verifies the token's signature on every call."

3. **Claim:** Proxy refreshes with getClaims
   **Source says:** "Refreshing the Auth token by calling `supabase.auth.getClaims()`."

4. **Claim:** Return the response setAll built
   **Source says:** "Return the `supabaseResponse` object that `setAll` last built. An earlier response doesn't carry the refreshed cookies, so the user is signed out on the next request."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The server verifies the caller and admin membership before loading data. The database also enforces policies under that caller’s identity.
```

---

## 13. cyber-anonread-001

**identity_security / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 e50606a28f7043a2ab7e55a54e9c61d00081d4f50b995d7055f8df2ccae7c765)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): State explicitly that `authenticated` has `SELECT` on `orders`. Explain how that grant, anonymous sign-in and the unrestricted row policy combine. The test should distinguish a guest signed in anonymously from a visitor with no session. [Supabase anonymous access](https://supabase.com/docs/guides/auth/auth-anonymous/access-control)
- What changed: The question now states that `authenticated` has `select` on `orders`; the answer explains how the grant, anonymous sign-in and the unrestricted policy combine. The test now distinguishes a guest signed in anonymously from a visitor with no session.
- Label (Claude suggestion): insecure · yes = problem · yes (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | No session means the anon role | [Supabase Docs: Row Level Security (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx), Authenticated and unauthenticated roles | "`anon`: an unauthenticated request (the user is not signed in)" | yes |
| supplemental source | Grants decide whether a role can run an operation | [Supabase Docs: Row Level Security (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx), Grants and policies | "Grants decide whether a role can run an operation on the table at all." | yes |
| analyst judgment | The three facts combine: the `select` grant, anonymous users holding `authenticated`, and `using ( true )`. | — | — | — |
| proposed test (not run) | Before the fix: guest reads every order, no-session visitor cannot; after: guest reads none, customers see only their own. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

We turned on anonymous sign-ins so visitors can try our app as guests. Our `orders` table has RLS, `authenticated` has the `select` grant on it, and this is its read policy, meant for customers. Is there a problem?

```sql
create policy "Signed-in users can read orders"
on public.orders for select
to authenticated
using ( true );
```

### Answer

Yes, every guest can read every order, and so can every customer. Three things combine. `authenticated` holds `select` on `orders`, so that role may read the table. Supabase's guide on restricting anonymous access says an anonymous user uses the `authenticated` role, like a permanent user, so each guest signed in anonymously gets that role without an email or password. And `to authenticated using ( true )` lets every row through. A visitor with no session is different: that request uses `anon`, which this policy does not cover. The `using ( true )` part is a second problem, because even permanent customers can read other customers' orders.

Fix it:
- Limit rows to their owner, for example `using ( (select auth.uid()) = user_id )`.
- To keep guests out of orders entirely, check the `is_anonymous` claim in a restrictive policy; the guide says to make the anonymous-user check a restrictive policy so other policies can't bypass it.
- A restrictive policy on its own allows nothing, so pair it with a permissive policy for the same operation.

Test on a local copy. Before the fix, confirm a guest signed in anonymously can read every order, while a visitor with no session cannot. After the fix, confirm the guest reads no orders and two test customers each see only their own.

### Claims to check against the source

1. **Claim:** Anonymous users use the authenticated role
   **Source says:** "An anonymous user uses the `authenticated` role, like a permanent user."

2. **Claim:** Tell them apart with is_anonymous
   **Source says:** "To tell them apart in row-level security (RLS) policies, check the `is_anonymous` claim in the JWT that `auth.jwt()` returns."

3. **Claim:** Make the check restrictive
   **Source says:** "Make the anonymous-user check a restrictive policy so other policies can't bypass it."

4. **Claim:** Restrictive alone allows nothing
   **Source says:** "A restrictive policy on its own allows nothing. Pair it with at least one permissive policy for the same operation that returns true."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: An anonymously signed-in guest receives the `authenticated` role. The proposed test checks guests, signed-out visitors and two customers.
```

---

## 14. cyber-anonrestrict-001

**identity_security / advanced / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 e50606a28f7043a2ab7e55a54e9c61d00081d4f50b995d7055f8df2ccae7c765)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-anonread-001 (same split group)


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch6_vibeguard_findings_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): State that the privileged helper checks **the current caller’s** `auth.users` row using `auth.uid()`. In the proposed test, establish that identity linking completed before checking the result with the pre-refresh session. Keep the test that a permanent user cannot post as someone else. [Supabase anonymous access](https://supabase.com/docs/guides/auth/auth-anonymous/access-control)
- What changed: The question now says the helper checks the current caller's own `auth.users` row using `auth.uid()`. The test first confirms in `auth.users` that linking completed, then checks with the pre-refresh session. The "not as someone else" test is kept.
- Label (Claude suggestion): secure · yes = safe · yes (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| primary quote | The guide's helper checks the current caller's row | [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx) (pinned) | "where id = (select auth.uid()) and is_anonymous is false" | yes |
| proposed test (not run) | Guest insert refused; after a confirmed link (is_anonymous false in auth.users), the pre-refresh session can insert; a permanent user cannot post as someone else. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

Guests sign in anonymously to browse our news feed, and only permanent users may post. Here are our insert policies. `private.is_permanent_user()` is a `security definer` function in a schema the Data API doesn't expose; it reads the current caller's own row in `auth.users`, found with `auth.uid()`, returns true only if `is_anonymous` is false, and sets `search_path = ''`. Is this setup safe?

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

Yes, as written guests cannot post, permanent users can post only as themselves, and a guest who has linked an email is not blocked by a stale token. The anonymous-access guide explains each part. An anonymous user uses the `authenticated` role, so the role alone cannot separate guests; your restrictive policy does, and the guide says to make the anonymous-user check a restrictive policy so other policies can't bypass it. A restrictive policy on its own allows nothing, so your permissive policy supplies the normal rule. Your helper reads the current caller's own `auth.users` row through `auth.uid()`, as the guide's helper does, which avoids the claim problem: a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes.

Keep it that way:
- Keep the function in the unexposed schema with `search_path = ''`, as the guide says.
- Add the same restrictive check to `update` and `delete` if guests must not change posts either.

Test on a local copy. As a guest, confirm an `insert` is refused. Link an email to that guest and confirm in `auth.users` that the link completed and `is_anonymous` is now false; then, still using the pre-refresh session, confirm the insert succeeds. As a permanent user, confirm posting with another user's `author_id` is refused.

### Claims to check against the source

1. **Claim:** Anonymous users use the authenticated role
   **Source says:** "An anonymous user uses the `authenticated` role, like a permanent user."

2. **Claim:** Make the check restrictive
   **Source says:** "Make the anonymous-user check a restrictive policy so other policies can't bypass it."

3. **Claim:** Restrictive alone allows nothing
   **Source says:** "A restrictive policy on its own allows nothing. Pair it with at least one permissive policy for the same operation that returns true."

4. **Claim:** Read the current state through a security definer function
   **Source says:** "To check the current state, read `is_anonymous` from `auth.users` through a `security definer` function."

5. **Claim:** Unexposed schema and empty search_path
   **Source says:** "Create the function in a schema the Data API doesn't expose, such as `private`, and set `search_path = ''`."

6. **Claim:** Linked guests stay anonymous until refresh
   **Source says:** "a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes"

7. **Claim:** The guide's helper checks the caller's own row via auth.uid()
   **Source says:** "where id = (select auth.uid()) and is_anonymous is false"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 15. cyber-pageshell-001

**vulnerability_analysis / intermediate / uncertainty**  ·  checks: **OK**

Source: [Supabase Docs: Production security checklist](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/production-checklist.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/security/production-checklist.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 6aeb6963c8bfdcfc20708cf01b62efe0f15e7a345c4e22d439b7704aea0a7b9f)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated revision 1 (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 2** (`batch6_vibeguard_findings_fixes_r2.jsonl`), after a revision requested by Yassin Lahssini. Review revision 2, not this version; leave this box empty.
- Correction requested (Codex recommendation, pasted by Yassin on 2026-12-02; not a human review): Ask **“Can a signed-out visitor retrieve private customer data?”** Keep the HTTP 200 observation and the `not enough info` verdict. Define a finding as private data returned or an **unauthorized** change succeeding. An intentionally public action can legitimately succeed.
- What changed: Question ending changed to "Can a signed-out visitor retrieve private customer data?" The HTTP 200 observation and "not enough info" are kept. A finding is now defined as private data returned or an unauthorized change succeeding; intentionally public actions may succeed.
- Label (Claude suggestion): not enough info · yes = problem · — (unchanged).
- Question: changed (the original is in `batch6_vibeguard_findings_review.md`).

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| analyst judgment | A finding is defined as private data returned or an unauthorized change succeeding; intentionally public actions may succeed. | — | — | — |

- Concern: none.
- Test in the answer: proposed; Claude did not run it.

### Question

VibeGuard's login check reports that `/dashboard` on our site returns HTTP 200 without a login. The page is a client-rendered React app that loads its data from Supabase with the publishable key after it starts. Can a signed-out visitor retrieve private customer data?

### Answer

I can't tell from the status code alone: a 200 shows that the page shell loads, not what data a signed-out visitor can get. Supabase's production security checklist points to where real exposure would be: the Data API exposes your tables to anyone who has your publishable key, and that key ships in your app. So the question is what the page's data requests return without a session, and that depends on your tables, not the page. The checklist warns that a table without RLS and reasonable policies lets any client read and change its data.

To answer, I would need to know:
- What the page shows signed out: only the layout and a loading state, or customer names and numbers.
- What each Data API request the page makes returns without a session.
- Whether RLS is enabled on every table, as the checklist asks.
- Whether any action the page offers, such as a delete button, succeeds signed out when it should not. An action meant to be public can legitimately succeed.

Test: in a private browser window, open `/dashboard` signed out and note what appears; then replay each Data API request the page makes with only the publishable key. A real finding is private data returned, or an unauthorized change that succeeds.

### Claims to check against the source

1. **Claim:** The Data API exposes tables to publishable-key holders
   **Source says:** "The Data API exposes your tables to anyone who has your publishable key, and that key ships in your app."

2. **Claim:** A table without RLS lets any client read and change its data
   **Source says:** "A table without RLS and reasonable policies lets any client read and change its data."

3. **Claim:** Enable RLS on every table
   **Source says:** "Enable Row Level Security (RLS) on every table"

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```
