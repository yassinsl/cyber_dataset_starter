# Review sheet: batch6_vibeguard_findings.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

## About this sheet (batch 6, VibeGuard findings, 2026-12-02)

- Every answer below is an **AI-generated draft (Claude), pending your review**. Nothing here is approved, and the labels are suggestions.
- **Sources (you approved them on 2026-12-02):** pinned Supabase docs, `supabase/supabase` commit `6482c700f9bfc7162dc3ad8b40cab9a663b14c1a` (Apache-2.0, `Copyright 2024 Supabase`, collected by `collect.py supabase-docs` into `data/raw/supabase_docs_6482c700/`), and pinned OWASP cheat sheets, commit `7af0ef1b745f1a38ce905c00c5a592d5b3a515a9` (CC BY-SA 4.0). Source report: `docs/source_check_supabase_2026-12-02.md`.
- **Findings covered:** exposed tables 9, leaked keys 5, pages without login 6.
- **Quotes:** `candidates.py check` found all 87 quotes under "Claims to check" in the pinned record text (76 word for word, 11 only after normalization of links, backticks or quote marks).
- **Checker result:** 0 FAIL, 7 FLAG. Every flag is "same document as ... (same split group)": 13 primary documents serve 20 examples, so 7 examples share a page with another example. Each block below gives the reason. The checker keeps such examples in the same split group, so they never land on both sides of a train/test split.
- **Tests in the answers are proposed.** Claude did not run any of them.
- Suggested verdicts: secure 6, insecure 9, partial 2, not enough info 3.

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


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: exposed tables.
- Primary source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx), `apps/docs/content/guides/database/postgres/row-level-security.mdx`, page sha256 `4f8924dd1628…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "A table in an exposed schema without RLS is readable and writable by any role with a grant on it.".

- Not backed by a quote (judge this yourself): "Your web app uses the publishable key, so anyone can use it" relies on the scenario and the API keys page (another document). The pgTAP test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

We created a `customers` table in the `public` schema from the SQL Editor and never enabled Row Level Security. Our project is older and still gives `anon` and `authenticated` the default privileges on new tables. The table holds names, emails and phone numbers, and our web app uses the publishable key. Is this a problem?

### Answer

Yes, as described, anyone with your publishable key can read and change this table through the Data API. Access depends on the operation and the role. The Row Level Security guide says grants decide whether a role can run an operation on the table at all, and policies decide which rows that operation applies to. On existing projects, it notes, a new table in `public` starts with every privilege granted to all three roles, and it warns that a table in an exposed schema without RLS is readable and writable by any role with a grant on it. So a signed-out visitor can `select` every customer, and with the `insert`, `update` and `delete` grants can also add, change or remove rows.

Fix it:
- Enable RLS on the table.
- Revoke the grants from `anon` and `authenticated`, then grant back only the operations each role needs; the guide notes that adding policies doesn't take those grants back.
- Write one policy per operation, for example letting each signed-in user read only their own row.

Test: on a local copy, run pgTAP tests that, as `anon`, expect no rows from `select` and an error from `insert`, and as a test user, expect only that user's row.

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

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 2. cyber-rlspublicread-001

**web_security / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/api/securing-your-api.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 30397cccd6b922a28fdc25a5a9b253762f2c3a5e9c40aea499a46a89100db533)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** carry this original forward; Codex's scores 5/5/5 (accuracy / evidence / clarity). Codex's reason: The announcements are intentionally public, and browser roles have only `SELECT`. **Your decision and your own scores are still needed in the box below.**
- Finding: exposed tables.
- Primary source: [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx), `apps/docs/content/guides/api/securing-your-api.mdx`, page sha256 `30397cccd6b9…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Grants control whether a role can access an object. RLS controls which rows the role can access. Use both controls for every exposed object.".

- Not backed by a quote (judge this yourself): "A browser request to change a row is refused" follows from the missing write grants; the 42501 behavior is documented on the RLS page, not this one. The test is Claude's proposal (not run).
- Concern: "secure" is scoped to public announcements; it does not judge the backend job.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our public `announcements` feed is written only by a backend job that uses a secret key. Browsers read it with the publishable key. Is this setup safe?

```sql
alter table public.announcements enable row level security;
revoke all on table public.announcements from anon, authenticated;
grant select on table public.announcements to anon, authenticated;
create policy "Anyone can read announcements"
on public.announcements for select
to anon, authenticated
using ( true );
```

### Answer

Yes, for data that is meant to be public this is a sound setup: browsers can read every announcement and change nothing. The Securing your API guide describes two layers: grants control whether a role can access an object, RLS controls which rows the role can access, and it says to use both controls for every exposed object. You revoked everything and granted back only `select`, which matches its advice to grant the minimum privileges each role needs. Because `anon` and `authenticated` hold no `insert`, `update` or `delete` privilege, a browser request to change a row is refused. The `using ( true )` read policy is right only because every announcement is public.

Keep it that way:
- Keep anything private out of this table, since every visitor can read every row.
- Keep the backend job's secret key on the server.
- Recheck grants whenever the table is recreated; the guide warns that default grants make new objects reachable through the Data API, even when you don't intend to expose them.

Test: on a local copy, as `anon`, confirm a `select` returns the announcements and an `insert` raises a permission error; then confirm the backend job can still write.

### Claims to check against the source

1. **Claim:** Grants and RLS: use both for every exposed object
   **Source says:** "Grants control whether a role can access an object. RLS controls which rows the role can access. Use both controls for every exposed object."

2. **Claim:** Grant the minimum privileges
   **Source says:** "Grant the minimum privileges each role needs."

3. **Claim:** Read-only grant for anonymous clients
   **Source says:** "grant select on table public.your_table to anon;"

4. **Claim:** Default grants expose new objects
   **Source says:** "These grants make new objects reachable through the Data API, even when you don't intend to expose them."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both browser roles have read-only access, and the feed is explicitly intended for public reading.
```

---

## 3. cyber-rlsnoto-001

**web_security / intermediate / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 4f8924dd16283bcb671697076914f9ac048feb069d4a781214c79fe749d0fae3)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlsoff-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** carry this original forward; Codex's scores 5/5/5 (accuracy / evidence / clarity). Codex's reason: The question establishes the `anon` read grant. The unrestricted policy applies to that role. **Your decision and your own scores are still needed in the box below.**
- Finding: exposed tables.
- Primary source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx), `apps/docs/content/guides/database/postgres/row-level-security.mdx`, page sha256 `4f8924dd1628…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "A policy with no `to` clause applies to `public`, a role that every role is a member of, including `anon`.".

- Why this page is reused (checker flag): Same primary document as cyber-rlsoff-001 (RLS guide): a different mistake (missing `to` clause) that this page documents.

- Not backed by a quote (judge this yourself): Applying the guide's `to anon using ( true )` warning to a policy with no `to` clause is Claude's reasoning from the first quote. The test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

We want only signed-in users to read `member_notes`. RLS is on, `anon` still has its default `select` grant, and this is our only policy on the table. Does it limit reading to signed-in users?

```sql
create policy "Members can read notes"
on public.member_notes for select
using ( true );
```

### Answer

No, this policy also lets signed-out visitors read every row, because it never names a role. The Row Level Security guide says a policy with no `to` clause applies to `public`, a role that every role is a member of, including `anon`. With `using ( true )`, every row passes, and `anon` still holds the `select` grant, so the Data API returns the whole table to anyone with your publishable key. The guide's own warning about `to anon using ( true )` applies here: it grants every unauthenticated visitor read access to every row the role can already reach through grants.

Fix it:
- Always name the role a policy applies to, as the guide says: `to authenticated`.
- Revoke `select` from `anon` if signed-out visitors never need this table; grants decide whether a role can run an operation at all.
- If notes belong to members, check the user as well, for example `using ( (select auth.uid()) = user_id )`.

Test: on a local copy, as `anon`, confirm a `select` returns no rows or a permission error; as a test member, confirm the notes still load.

### Claims to check against the source

1. **Claim:** A policy without a to clause applies to public, including anon
   **Source says:** "A policy with no `to` clause applies to `public`, a role that every role is a member of, including `anon`."

2. **Claim:** to anon using (true) gives every unauthenticated visitor read access
   **Source says:** "A policy that reads `to anon using ( true )` grants every unauthenticated visitor read access to every row the role can already reach through grants."

3. **Claim:** Always name the role
   **Source says:** "Always name the role a policy applies to, using the `to` clause."

4. **Claim:** Grants decide operations
   **Source says:** "Grants decide whether a role can run an operation on the table at all."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The omitted `TO` clause includes `anon`. Its existing `SELECT` grant and the always-true policy explain why signed-out visitors can read.
```

---

## 4. cyber-autoexpose-001

**web_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/api/securing-your-api.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 30397cccd6b922a28fdc25a5a9b253762f2c3a5e9c40aea499a46a89100db533)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlspublicread-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: exposed tables.
- Primary source: [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx), `apps/docs/content/guides/api/securing-your-api.mdx`, page sha256 `30397cccd6b9…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Changes to default privileges, including the platform default change, apply only to new objects.".

- Why this page is reused (checker flag): Same primary document as cyber-rlspublicread-001 (Securing your API): a different control (default privileges on existing tables).

- Not backed by a quote (judge this yourself): The test is Claude's proposal (not run).
- Concern: "partial": the setting protects new tables; the older tables without RLS stay exposed.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = safe · no.

### Question

Last month we turned off "Automatically expose new tables" in our Data API settings. Some older internal tables, such as `billing_runs`, were created before that and have no RLS. Are those older tables now off the Data API?

### Answer

No, that setting changed new tables only; your older tables keep their grants and stay reachable. The Securing your API guide says changes to default privileges, including the platform default change, apply only to new objects, and that existing tables keep their grants and stay reachable through the Data API. For `billing_runs`, `anon` and `authenticated` can still use whatever privileges they were given when it was created, and with no RLS, every row is reachable for those operations. New tables, by contrast, now need explicit grants, so the change helped but did not cover what already existed.

Fix the older tables:
- For tables clients should never reach, revoke their grants with `revoke all on table public.your_table from anon, authenticated, service_role;`. The guide notes that leaving out `service_role` keeps server-side access with a secret key.
- For tables clients do need, enable RLS and grant only the operations they use.
- Consider a schema the Data API does not expose; the guide says internal tables and helper functions remain in schemas that aren't exposed.

Test: on a staging copy, list the privileges `anon` and `authenticated` hold on each older table, call one with the publishable key, and confirm the request is refused after the fix.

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

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 5. cyber-viewinvoker-001

**web_security / advanced / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 4f8924dd16283bcb671697076914f9ac048feb069d4a781214c79fe749d0fae3)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rlsoff-001, cyber-rlsnoto-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: exposed tables.
- Primary source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx), `apps/docs/content/guides/database/postgres/row-level-security.mdx`, page sha256 `4f8924dd1628…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Views bypass RLS by default because they are usually created with the `postgres` user.".

- Why this page is reused (checker flag): Same primary document as cyber-rlsoff-001 and cyber-rlsnoto-001 (RLS guide): views are a separate topic on that page.

- Not backed by a quote (judge this yourself): The test is Claude's proposal (not run).
- Concern: "secure" is scoped to this view; it assumes the `orders` policies are correct, as the question states.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

We are on Postgres 15. Our `orders` table has RLS policies that let each signed-in user see only their own orders. We added this view for the order history page:

```sql
create view public.my_order_history
with (security_invoker = true)
as select id, total, created_at, user_id from public.orders;
```

Does this view open a hole in our RLS?

### Answer

No, as written the view respects your RLS, because of `security_invoker = true`. The Row Level Security guide explains why views are risky by default: views bypass RLS by default because they are usually created with the `postgres` user, and a view over a protected table hands out every row its policies were meant to withhold. It then gives the fix you used: in Postgres 15 and above, make a view obey the RLS policies of its underlying tables when invoked by `anon` and `authenticated` by setting `security_invoker = true`. A signed-in user who queries the view sees the same rows the `orders` policies already allow: their own.

Keep it that way:
- Keep `security_invoker = true` on every view in an exposed schema, and recheck it whenever migrations recreate views.
- Grant `select` on the view only to the roles that need it.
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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 6. cyber-rlstests-001

**vulnerability_analysis / intermediate / uncertainty**  ·  checks: **OK**

Source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 02729b3bf4d422d1b74c1053215f4949aee600e1db82e9b61a5fd6c5566d56ab)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: exposed tables.
- Primary source: [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx), `apps/docs/content/guides/database/postgres/testing-row-level-security.mdx`, page sha256 `02729b3bf4d4…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Prove each Row Level Security (RLS) policy allows and blocks what you meant by running pgTAP tests against your local database.".

- Not backed by a quote (judge this yourself): "Grants decide which operations are possible before any policy runs" comes from the RLS guide (another document). The test plan is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = safe · —.

### Question

We enabled RLS on all 30 of our tables and wrote policies for each one. Nobody has tested the policies yet. Can we tell our users their data is protected?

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 7. cyber-colprivilege-001

**identity_security / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Column Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/column-level-security.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/postgres/column-level-security.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 0b4d6dd4bd831860fedf29a60eb865f9bf6ac71fc0c703df75f43312876ef27a)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: exposed tables.
- Primary source: [Supabase Docs: Column Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/column-level-security.mdx), `apps/docs/content/guides/database/postgres/column-level-security.mdx`, page sha256 `0b4d6dd4bd83…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "However, this gives the post owner full access to update the row, including all of the columns.".

- Not backed by a quote (judge this yourself): The `with check` advice comes from the RLS guide (another document). The test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

Our `profiles` table has a `role` column that our admin pages check. Each user may edit their own profile through the Data API with this policy, and `authenticated` keeps its default table-level `update` grant. Is there a problem?

```sql
create policy "Users can update their own profile"
on public.profiles for update
to authenticated
using ( (select auth.uid()) = id );
```

### Answer

Yes, any signed-in user can make themselves an admin, because the policy controls which rows they can update, not which columns. The Column Level Security guide shows the same pattern and warns that it gives the owner full access to update the row, including all of the columns. It also notes that with the default table-level `UPDATE` privilege, the `authenticated` role can update all the columns in the table, so a user can send an update that sets their own `role` to `admin`.

Fix it:
- Move roles to a separate table that users cannot write. The guide recommends RLS policies in combination with a dedicated table for handling user roles, rather than column privileges for most users.
- If you keep the column, revoke the table-level `update` and grant `update` only on the columns users may change. The guide warns that revoking a column-level privilege leaves a table-level one in effect, so start at the table level.
- Add a `with check` clause so the updated row must still belong to the user.

Test: on a local copy, as a test user, try to set your own `role` to `admin` and confirm it is refused; then confirm editing your display name still works.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 8. cyber-frontendkey-001

**web_security / beginner / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Securing your data](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/secure-data.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/database/secure-data.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 787f577281ba854af76e705b43af3fbfc946cb6de5ae4c2dada31c9bd2117f08)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: exposed tables.
- Primary source: [Supabase Docs: Securing your data](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/secure-data.mdx), `apps/docs/content/guides/database/secure-data.mdx`, page sha256 `787f577281ba…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Your publishable key is safe to expose with RLS enabled, because row access permission is checked against your access policies and the user's JSON Web Token (JWT).".

- Not backed by a quote (judge this yourself): The test is Claude's proposal (not run).
- Concern: "secure" is scoped to the setup described; it does not verify the policies themselves.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

Our React app creates its Supabase client with the publishable key. Every table it reads has RLS enabled, with policies that give each signed-in user only their own rows, and each role is granted only the operations it uses. Our secret key exists only in server code. VibeGuard found the publishable key in our JavaScript bundle. Is our data exposed?

### Answer

No, from what you describe the publishable key in your bundle is expected and does not expose your data. The Securing your data guide says your publishable key is safe to expose with RLS enabled, because row access permission is checked against your access policies and the user's JSON Web Token (JWT). Its list for frontend access matches your setup: turn on RLS for your tables, configure policies to grant the least privileges necessary for your app to function, and use the publishable key when you create a Supabase client. It also draws the line you kept: secret and service role keys are never safe to expose because they bypass RLS.

Keep it that way:
- Treat every new table as exposed until it has RLS, policies and narrow grants.
- Keep the secret key in server-side environment variables, never in a variable your bundler ships.
- If your project still shows a legacy `anon` key, the guide says to treat it like a publishable key.

Test: on a staging project, call each table with only the publishable key and no session, and confirm nothing private returns; then sign in as two test users and confirm each sees only their own rows.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 9. cyber-tenantbypass-001

**secure_coding / advanced / explanation**  ·  checks: **OK**

Source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: exposed tables.
- Primary source: [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `539c0e976a10…`). Ctrl+F claim 1: "`FORCE ROW LEVEL SECURITY` applies policies to a table owner. It does not constrain a superuser or a role with the `BYPASSRLS` attribute".

- Not backed by a quote (judge this yourself): The test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our multi-tenant API server reads the tenant from an `X-Tenant-ID` request header and queries Postgres through a connection whose role has `BYPASSRLS`, because that was easiest. Our tables have tenant RLS policies. Does RLS protect our tenants from each other here?

### Answer

No, on this request path RLS protects nothing, and the tenant comes from a value the client controls. OWASP's Multi-Tenant Security cheat sheet notes that `FORCE ROW LEVEL SECURITY` does not constrain a superuser or a role with the `BYPASSRLS` attribute. Its advice is to connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role, and not to serve ordinary tenant-scoped requests through a privileged connection. The header is the second problem: the cheat sheet says to treat client-supplied tenant identifiers as selectors only and to verify that the authenticated principal is authorized to act in the selected tenant. Any caller can change `X-Tenant-ID` and read another tenant's data.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 10. cyber-pubkeyfound-001

**vulnerability_analysis / beginner / uncertainty**  ·  checks: **OK**

Source: [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/getting-started/api-keys.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 76ece58285de38720624601f6f8b4845f6f05eaa0b989d80934185b292dfdf32)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: leaked keys.
- Primary source: [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx), `apps/docs/content/guides/getting-started/api-keys.mdx`, page sha256 `76ece58285de…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Anyone can read it, so it only reaches what Row Level Security allows".

- Not backed by a quote (judge this yourself): The test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

VibeGuard's key scan found a key starting with `sb_publishable_` in our site's JavaScript. Does that mean our database is exposed?

### Answer

I can't tell from this finding alone: a publishable key in browser code is expected, so what matters is what that key can reach. The API keys guide says to use a publishable key for anything you ship, such as a browser or mobile app, because anyone can read it, so it only reaches what Row Level Security allows. It also says every key resolves to a built-in Postgres role, and that role is what your Row Level Security policies match on. So the key itself is not the finding; the grants and policies for the roles it maps to are.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 11. cyber-secretkeyclient-001

**secure_coding / beginner / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/getting-started/api-keys.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 76ece58285de38720624601f6f8b4845f6f05eaa0b989d80934185b292dfdf32)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-pubkeyfound-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: leaked keys.
- Primary source: [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx), `apps/docs/content/guides/getting-started/api-keys.mdx`, page sha256 `76ece58285de…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "# Server-only. Never prefix these, or your bundler will ship the key.".

- Why this page is reused (checker flag): Same primary document as cyber-pubkeyfound-001 (API keys): the other key type, which the page treats as a different, serious finding.

- Not backed by a quote (judge this yourself): That Next.js exposes `NEXT_PUBLIC_` variables to the browser is Claude's statement, consistent with the guide's "Never prefix these" comment. The test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

To let our admin dashboard skip RLS, we added these lines to our Next.js `.env` and read the second one in a client component. Is this a problem?

```bash
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_SECRET_KEY=sb_secret_...
```

### Answer

Yes, this ships your secret key to every visitor's browser, and a secret key bypasses every RLS policy. The API keys guide's example `.env` marks server-only keys with the warning never prefix these, or your bundler will ship the key, and the `NEXT_PUBLIC_` prefix does exactly that. The guide says a secret key bypasses every Row Level Security policy you have, and never to put one in a browser, a shipped application, or source control. Supabase does refuse a secret key sent from a browser with HTTP 401 Unauthorized, but the guide warns that an attacker can still use the key from other tools. Treat it as leaked.

Fix it:
- Remove the variable from client code, and run admin actions in server code that checks the user's admin rights first; the guide lists admin and back-office tools that run authorization checks first among a secret key's proper uses.
- Rotate the key as soon as you fix the cause of the leak: create a new secret key for the server, then delete the exposed one.

Test: build the app and search the client bundle for `sb_secret_`, confirming no match; then confirm an admin action works through the server and fails for a non-admin test user.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 12. cyber-rotatelegacy-001

**incident_response / intermediate / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/security/rotate-leaked-api-keys.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 73116f819d5e5091bb2e6c4ff3a3a25d9cb7578ad63685926a793385d9915822)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02): superseded by revision 3** (`batch6_vibeguard_findings_fixes_r3.jsonl`), after a revision requested by Yassin Lahssini. Review revision 3, not this version; leave this box empty.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** carry this original forward; Codex's scores 5/5/4 (accuracy / evidence / clarity). Codex's reason: The rotation accounts for both legacy keys. The clarity deduction reflects that the checks reduced outage risk without establishing whether an outage occurred. **Your decision and your own scores are still needed in the box below.**
- Finding: leaked keys.
- Primary source: [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx), `apps/docs/content/guides/security/rotate-leaked-api-keys.mdx`, page sha256 `73116f819d5e…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Fix the root cause of the leak before you rotate anything.".

- Not backed by a quote (judge this yourself): The log review and "keep secret keys out of repositories" are Claude's advice (the second is on the API keys page, another document). The test is Claude's proposal (not run).
- Concern: "secure" is scoped to the rotation steps; whether the key was misused while public is a separate investigation.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Our legacy `service_role` key was committed to a public repository. We removed the code that exposed it, created a new secret key, moved our server and Edge Functions to it, replaced the legacy `anon` key in our web and mobile apps with a publishable key, confirmed every component uses the new keys, and then deactivated the legacy keys. Is this the right way to handle the leak?

### Answer

Yes, this follows Supabase's rotation procedure in the right order. The Rotate a leaked API key guide says to fix the root cause of the leak before you rotate anything, then to create a new secret key, replace the compromised key with it, and retire the compromised key. Because the leaked key was a legacy `service_role` key, the guide adds a step you also took: replace the legacy `anon` key with a publishable key in your browser and mobile clients, since retiring the compromised key deactivates both legacy keys. Confirming that every component used the new keys before deactivating avoided an outage.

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

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 13. cyber-rotatepartial-001

**incident_response / intermediate / explanation**  ·  checks: **FLAG**

Source: [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/security/rotate-leaked-api-keys.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 73116f819d5e5091bb2e6c4ff3a3a25d9cb7578ad63685926a793385d9915822)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-rotatelegacy-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** carry this original forward; Codex's scores 5/5/5 (accuracy / evidence / clarity). Codex's reason: The question explicitly says the compromised legacy key remains enabled after its replacement was deployed. **Your decision and your own scores are still needed in the box below.**
- Finding: leaked keys.
- Primary source: [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx), `apps/docs/content/guides/security/rotate-leaked-api-keys.mdx`, page sha256 `73116f819d5e…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "To rotate the key, create a new secret key, replace the compromised key with it, then retire the compromised key.".

- Why this page is reused (checker flag): Same primary document as cyber-rotatelegacy-001 (rotation guide): the same procedure stopped before its last step.

- Not backed by a quote (judge this yourself): "You have replaced it but not retired it, so it still works" is Claude's reading of the procedure (the API keys page says new keys do not revoke legacy keys). The log watch and the test are Claude's proposals (not run).
- Concern: "partial": the backend is moved, but the leaked key stays valid.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): partial · yes = problem · yes.

### Question

A contractor posted our legacy `service_role` key in a shared chat. We created a new secret key and switched our backend to it the same day. The legacy keys are still enabled because our mobile app still uses the legacy `anon` key and we have not shipped an update yet. Does this leave a gap?

### Answer

Yes, the leaked key still works: you have replaced it but not retired it. The Rotate a leaked API key guide has three steps: create a new secret key, replace the compromised key with it, then retire the compromised key. You have done the first two. For a legacy key, the guide notes that retiring the compromised key deactivates both legacy keys, which is why your mobile app's `anon` key is holding you back. Until then, anyone holding the leaked `service_role` key keeps its access.

Close the gap:
- If someone is actively using the leaked key, the guide says to retire it right away, even though components that still use it stop working until you replace it.
- Ship the mobile update with a publishable key as soon as possible; the guide says to replace the legacy `anon` key with a publishable key in browser and mobile clients.
- Then deactivate the legacy keys, and meanwhile watch your project's logs for requests made with the old key.

Test: after deactivation, send a request with the old `service_role` key and confirm it is rejected, and confirm the updated mobile app works with its publishable key.

### Claims to check against the source

1. **Claim:** Create, replace, retire
   **Source says:** "To rotate the key, create a new secret key, replace the compromised key with it, then retire the compromised key."

2. **Claim:** Retiring deactivates both legacy keys
   **Source says:** "Retiring the compromised key deactivates both legacy keys."

3. **Claim:** Retire right away if actively used
   **Source says:** "If someone is actively using the leaked key, retire it right away with the steps in Retire the compromised key, even though components that still use it stop working until you replace it."

4. **Claim:** Replace legacy anon with publishable
   **Source says:** "also replace the legacy `anon` key with a publishable key in your browser and mobile clients"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Moving the backend leaves the compromised legacy key usable until retirement. The answer also accounts for the mobile dependency.
```

---

## 14. cyber-secretcommit-001

**incident_response / beginner / explanation**  ·  checks: **OK**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: leaked keys.
- Primary source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md) (OWASP, pinned commit `7af0ef1b745f`, record `be7ae947c109…`). Ctrl+F claim 1: "When secrets are no longer required or potentially compromised, you must securely revoke them to restrict access.".

- Not backed by a quote (judge this yourself): "A deleted file stays in the repository's history" is Claude's statement about Git. The Supabase steps (create, move, delete the key) come from the rotation guide, another document. The test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

A Supabase secret key (starting with `sb_secret_`) sat in a config file in our public GitHub repository for two weeks. We deleted the file in a new commit. Are we safe now?

### Answer

No, deleting the file does not make the key safe: it was public for two weeks and keeps working until you revoke it. OWASP's Secrets Management cheat sheet says that when secrets are no longer required or potentially compromised, you must securely revoke them to restrict access. A deleted file stays in the repository's history and in any copy made while it was public, so treat the key as compromised.

Respond in this order:
- Find and fix how the key reached the repository, so the new key cannot leak the same way.
- Create a new secret key, move every server component to it, then delete the exposed key in your Supabase dashboard.
- Review your project's logs for activity with the old key during those two weeks; anything it could reach may have been read or changed.
- Store secrets in a secrets manager or your platform's secret storage; the cheat sheet describes centralizing the storage, provisioning, auditing, rotation and management of secrets to prevent them from leaking.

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

## 15. cyber-getsession-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/server-side/creating-a-client.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 5481bd73db949af8b932b5a9a854f9de3093920d558373986a3cca66d72bfbac)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: pages without login.
- Primary source: [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx), `apps/docs/content/guides/auth/server-side/creating-a-client.mdx`, page sha256 `5481bd73db94…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "It reads the session out of the cookie without revalidating it.".

- Not backed by a quote (judge this yourself): "Gets the admin page rendered" and the data impact are Claude's reading of the guide's warning for this code. The test uses a hand-made cookie on staging; it is Claude's proposal (not run).
- Concern: The scenario separates the page shell (rendered for a forged cookie) from the data, which depends on how the page loads it.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

Our Next.js app guards `/admin` pages in its Proxy (formerly middleware) with this check, and the admin pages then load data with the server client. Does this protect the admin pages?

```ts
const { data: { session } } = await supabase.auth.getSession()
if (!session && request.nextUrl.pathname.startsWith('/admin')) {
  return NextResponse.redirect(new URL('/login', request.url))
}
```

### Answer

No, this check trusts the session cookie without verifying it, so it does not reliably protect anything. The server-side guide says never to trust `supabase.auth.getSession()` inside server code such as Proxy, because it reads the session out of the cookie without revalidating it. It also warns that anyone can forge the session cookie, so trusting it without verification lets an attacker render another user's page. A signed-out visitor with a crafted cookie passes this redirect and gets the admin page rendered. What data they then see depends on how the page loads it; if the server code trusts the same unverified session, they may see another user's or an admin's data.

Fix it:
- Use `supabase.auth.getClaims()`, which the guide says verifies the token's signature on every call, to protect pages and user data.
- Check the admin permission itself, not only that someone is signed in.
- Keep RLS on the admin tables, so a mistake in page code does not expose rows.

Test: on a staging build, request `/admin` with a hand-made, unsigned session cookie and confirm you are sent to `/login` with no admin data; then confirm a real admin can still open the page.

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

## 16. cyber-getclaims-001

**identity_security / intermediate / explanation**  ·  checks: **FLAG**

Source: [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/server-side/creating-a-client.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 5481bd73db949af8b932b5a9a854f9de3093920d558373986a3cca66d72bfbac)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-getsession-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: pages without login.
- Primary source: [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx), `apps/docs/content/guides/auth/server-side/creating-a-client.mdx`, page sha256 `5481bd73db94…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Anyone can forge the session cookie, so trusting it without verification lets an attacker render another user's page. Always use `supabase.auth.getClaims()` to protect pages and user data.".

- Why this page is reused (checker flag): Same primary document as cyber-getsession-001 (server-side guide): the corrected pattern of the same page.

- Not backed by a quote (judge this yourself): "A route that skips it is the usual way this breaks" is Claude's judgment. The test is Claude's proposal (not run).
- Concern: "secure" is scoped to page protection as described; it assumes the admin-table RLS is correct.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = problem · no.

### Question

In our Next.js app, the Proxy refreshes sessions with `supabase.auth.getClaims()`. Every admin page's server code calls `getClaims()` again, checks that the user is in our `admins` table, and redirects everyone else to `/login` before loading any data. The admin tables also have RLS that allows only admins. A signed-out visitor who opens `/admin` gets only the login page. Is there a gap in how these pages are protected?

### Answer

No, I don't see a gap in what you describe: the pages verify the user on the server before loading anything, and the data has its own protection. The server-side guide says anyone can forge the session cookie and to always use `supabase.auth.getClaims()` to protect pages and user data, because `getClaims()` verifies the token's signature on every call. It also describes the Proxy's job as refreshing the Auth token by calling `supabase.auth.getClaims()`, which yours does. Checking admin membership after verifying the user, and keeping RLS on the admin tables, means a page bug alone does not expose rows. A signed-out visitor gets the login page and no admin data.

Keep it that way:
- Return the `supabaseResponse` object that `setAll` last built from the Proxy; the guide warns that an earlier response doesn't carry the refreshed cookies, so the user is signed out on the next request.
- Give every new admin route the same check; a route that skips it is the usual way this breaks.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 17. cyber-anonread-001

**identity_security / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 e50606a28f7043a2ab7e55a54e9c61d00081d4f50b995d7055f8df2ccae7c765)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: pages without login.
- Primary source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx), `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx`, page sha256 `e50606a28f70…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "An anonymous user uses the `authenticated` role, like a permanent user.".

- Not backed by a quote (judge this yourself): "Anyone can become authenticated without an email or password" is Claude's description of anonymous sign-ins. The owner check comes from the RLS guide (another document). The test is Claude's proposal (not run).
- Concern: The visitor here has signed in anonymously (role `authenticated`); this is not a visitor with no session (`anon`).
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = problem · yes.

### Question

We turned on anonymous sign-ins so visitors can try our app as guests. Our `orders` table has RLS and this read policy, meant for customers. Is there a problem?

```sql
create policy "Signed-in users can read orders"
on public.orders for select
to authenticated
using ( true );
```

### Answer

Yes, every guest can read every order, and so can every customer. Supabase's guide on restricting anonymous access says an anonymous user uses the `authenticated` role, like a permanent user. With anonymous sign-ins on, anyone can become `authenticated` without an email or password, so `to authenticated using ( true )` hands each guest every row. The `using ( true )` part is a second problem: even permanent customers can read other customers' orders.

Fix it:
- Limit rows to their owner, for example `using ( (select auth.uid()) = user_id )`.
- To keep guests out of orders entirely, check the `is_anonymous` claim in a restrictive policy; the guide says to make the anonymous-user check a restrictive policy so other policies can't bypass it.
- A restrictive policy on its own allows nothing, so pair it with a permissive policy for the same operation.

Test: on a local copy, sign in as a guest and confirm a `select` on `orders` returns no rows; sign in as two test customers and confirm each sees only their own orders.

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
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 18. cyber-anonrestrict-001

**identity_security / advanced / code_review**  ·  checks: **FLAG**

Source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 e50606a28f7043a2ab7e55a54e9c61d00081d4f50b995d7055f8df2ccae7c765)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.

- FLAG: same document as cyber-anonread-001 (same split group)


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: pages without login.
- Primary source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx), `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx`, page sha256 `e50606a28f70…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "An anonymous user uses the `authenticated` role, like a permanent user.".

- Why this page is reused (checker flag): Same primary document as cyber-anonread-001 (anonymous-access guide): the correct pattern from that page.

- Not backed by a quote (judge this yourself): The function body is not shown; the verdict relies on the question's description of it. The test is Claude's proposal (not run).
- Concern: "secure" is scoped to inserts; the answer notes update and delete separately.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): secure · yes = safe · yes.

### Question

Guests sign in anonymously to browse our news feed, and only permanent users may post. Here are our insert policies. `private.is_permanent_user()` is a `security definer` function in a schema the Data API doesn't expose; it reads `is_anonymous` from `auth.users` and sets `search_path = ''`. Is this setup safe?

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

Yes, as written guests cannot post, permanent users can post only as themselves, and a guest who just linked an email is not blocked by a stale token. The anonymous-access guide explains each part. An anonymous user uses the `authenticated` role, so the role alone cannot separate guests; your restrictive policy does, and the guide says to make the anonymous-user check a restrictive policy so other policies can't bypass it. A restrictive policy on its own allows nothing, so your permissive policy supplies the normal rule. Reading `is_anonymous` from `auth.users` through a `security definer` function avoids the claim problem the guide describes: a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes.

Keep it that way:
- Keep the function in the unexposed schema with `search_path = ''`, as the guide says.
- Add the same restrictive check to `update` and `delete` if guests must not change posts either.

Test: on a local copy, as a guest, confirm an `insert` is refused; link an email to that guest without refreshing and confirm the insert now succeeds; as a permanent user, confirm posting with another user's `author_id` is refused.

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

### Your review

```
DECISION: 
ACCURACY: 
EVIDENCE: 
CLARITY: 
NOTES: 
```

---

## 19. cyber-publicbucket-001

**web_security / beginner / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/storage/security/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 b34f3ef91ab991633eb1cde2badc6638cdcc439b2347ff5a0399ec8ff41ed511)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Codex recommendation (AI feedback, pasted by Yassin on 2026-12-02; not a human review):** carry this original forward; Codex's scores 5/5/5 (accuracy / evidence / clarity). Codex's reason: The answer identifies public-URL downloads as the exposure and checks that the owner retains legitimate access. **Your decision and your own scores are still needed in the box below.**
- Finding: pages without login.
- Primary source: [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx), `apps/docs/content/guides/storage/security/access-control.mdx`, page sha256 `b34f3ef91ab9…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL.".

- Not backed by a quote (judge this yourself): "Short-lived" signed URLs and "links already sent stay valid until the bucket is private" are Claude's advice. The test is Claude's proposal (not run).
- Concern: none.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): insecure · yes = safe · no.

### Question

We store customer invoices as PDFs in a Storage bucket marked public, so our app can link to them directly. We added RLS policies on `storage.objects` that let each user read only their own folder. Are the invoices private?

### Answer

No, anyone who has an invoice's public URL can download it, whatever your policies say. The Storage Access Control guide says Storage skips the policy check in two cases, and the first is a download through the public URL of a public bucket. Your folder policies still govern other file operations, such as listing or uploading through the API, but not those direct downloads. A signed-out visitor with a URL, for example one forwarded by email, gets the PDF.

Fix it:
- Make the bucket private, so downloads go through the API and your policies apply; the guide says that to let users read their own files in a private bucket, you add a `SELECT` policy on `storage.objects`.
- When you need a shareable link, create a short-lived signed URL for the signed-in owner; Storage checks the policies when it creates the URL.
- Assume links already sent stay valid until the bucket is private.

Test: on a staging project, make the bucket private, then open an old public invoice URL while signed out and confirm it fails; confirm the owner can still download through the app.

### Claims to check against the source

1. **Claim:** Storage skips policies for public-bucket URLs and signed URLs
   **Source says:** "Storage skips the policy check in two cases: a download through the public URL of a public bucket, and a download or upload through a signed URL, because Storage checked the policies when it created the URL."

2. **Claim:** Policies on storage.objects control file operations
   **Source says:** "Policies on `storage.objects` control every file operation: upload, download, list, move, copy, update, delete, and creating signed URLs."

3. **Claim:** SELECT policy for own files in a private bucket
   **Source says:** "To let users read their own files in a private bucket, add a `SELECT` policy on `storage.objects`"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: A public invoice URL permits direct download despite folder policies. The proposed test checks both signed-out denial and continued owner access.
```

---

## 20. cyber-pageshell-001

**vulnerability_analysis / intermediate / uncertainty**  ·  checks: **OK**

Source: [Supabase Docs: Production security checklist](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/production-checklist.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/security/production-checklist.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 6aeb6963c8bfdcfc20708cf01b62efe0f15e7a345c4e22d439b7704aea0a7b9f)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Status: AI-generated draft (Claude, 2026-12-02), pending your review.
- **Superseded for review (2026-12-02):** revision 1 (`batch6_vibeguard_findings_fixes.jsonl`, sheet `batch6_vibeguard_findings_fixes_review.md`) corrects this draft. Review revision 1, not this version; leave this box empty.
- Finding: pages without login.
- Primary source: [Supabase Docs: Production security checklist](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/production-checklist.mdx), `apps/docs/content/guides/security/production-checklist.mdx`, page sha256 `6aeb6963c8bf…` (pinned commit `6482c700f9bf`). Ctrl+F claim 1 on that page: "The Data API exposes your tables to anyone who has your publishable key, and that key ships in your app.".

- Not backed by a quote (judge this yourself): "A 200 shows that the page shell loads" is Claude's reading of the scanner result. The test is Claude's proposal (not run).
- Concern: Separates the publicly visible page shell from access to private data or actions, as asked.
- Test in the answer: proposed; Claude did not run it.
- Suggested verdict label (Claude draft, pending you): not enough info · yes = problem · —.

### Question

VibeGuard's login check reports that `/dashboard` on our site returns HTTP 200 without a login. The page is a client-rendered React app that loads its data from Supabase with the publishable key after it starts. Does this mean our customer data is exposed?

### Answer

I can't tell from the status code alone: a 200 shows that the page shell loads, not what data a signed-out visitor can get. Supabase's production security checklist points to where real exposure would be: the Data API exposes your tables to anyone who has your publishable key, and that key ships in your app. So the question is what the page's data requests return without a session, and that depends on your tables, not the page. The checklist warns that a table without RLS and reasonable policies lets any client read and change its data.

To answer, I would need to know:
- What the page shows signed out: only the layout and a loading state, or customer names and numbers.
- What each Data API request the page makes returns without a session.
- Whether RLS is enabled on every table, as the checklist asks.
- Whether the page offers actions, such as delete buttons, and whether those requests succeed signed out.

Test: in a private browser window, open `/dashboard` signed out and note what appears; then replay each Data API request the page makes with only the publishable key. Any private row returned, or any change that succeeds, is a real finding.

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
