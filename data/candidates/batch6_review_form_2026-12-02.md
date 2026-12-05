# Batch 6 review form (all 20 rows, 2026-12-02)

**Reviewer: Yassin Lahssini**

Fill in the box under each row, then say in chat that the form is ready. Your answers will be copied, word for word,
into the review sheet of the version shown, and only what you approve will be saved. Keep each answer on the same line.

To approve a row, enter `approve`, three scores from 1 to 5, and a note of at least 20 characters describing what you checked. Approval requires at least 4 on each score.

To request a fix, enter `fix` and describe the specific change. You can leave the scores blank. An empty decision keeps the row pending.

- Draft author: every answer is an AI draft by Claude. Every test in the answers is proposed and was not run.
- Versions in this form: 4 original drafts, 9 from revision 1, 4 from revision 2, 3 from revision 3. Sources, supporting passages, license text and the history of each row are in the review sheet named under it.

---

## 1. cyber-rlsoff-001

**Version:** revision 3 · **Suggested label:** insecure · yes = problem · yes · **Finding:** exposed tables · **Source:** [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_r3_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 3 applies the requested changes.

### Question

We created a `customers` table in the `public` schema from the SQL Editor and never enabled Row Level Security. Our project is older and still gives `anon` and `authenticated` the default privileges on new tables. The table holds names, emails and phone numbers, and our web app uses the publishable key. Is this a problem?

### Answer

Yes, assuming your Data API exposes the `public` schema, a signed-out visitor using the publishable key can read and change `customers` with the grants you described. Access depends on the operation and the role. The Row Level Security guide says grants decide whether a role can run an operation on the table at all, and policies decide which rows that operation applies to. On existing projects, a new table in `public` starts with every privilege granted to all three roles, and the guide warns that a table in an exposed schema without RLS is readable and writable by any role with a grant on it. So a signed-out visitor can `select` every customer and, with the `insert`, `update` and `delete` grants, add, change or remove rows.

Fix it:
- Enable RLS on the table.
- Revoke all grants from `anon`, which signed-out visitors don't need here, and from `authenticated`; grant back to `authenticated` only the operations your app uses. Adding policies doesn't take grants back.
- Write one policy per operation, for example letting each signed-in user read only their own row.

Test this repaired configuration, with no `anon` grant, on a local copy with pgTAP. As `anon`, expect a `select` to fail with a permission error: a missing grant raises a `42501` error before any policy runs. As a test user, expect only that user's row. If you instead kept `select` for `anon` with no `anon` policy, expect an empty result.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The opening names all three conditions for exposure. The test distinguishes a missing grant from a policy that returns zero rows.
```

---

## 2. cyber-rlspublicread-001

**Version:** original · **Suggested label:** secure · yes = safe · yes · **Finding:** exposed tables · **Source:** [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx) · **Sheet:** `batch6_vibeguard_findings_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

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

**Version:** original · **Suggested label:** insecure · yes = safe · no · **Finding:** exposed tables · **Source:** [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx) · **Sheet:** `batch6_vibeguard_findings_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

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

**Version:** revision 2 · **Suggested label:** partial · yes = safe · no · **Finding:** exposed tables · **Source:** [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes.

### Question

Last month we turned off "Automatically expose new tables" in our Data API settings. Some older internal tables were created before that. One of them, `billing_runs`, is in the `public` schema, which the Data API exposes; it has no RLS, and we checked that `anon` and `authenticated` still hold the `select` grant it received when it was created. Are those older tables now off the Data API?

### Answer

No, not `billing_runs`, and the setting alone says nothing about your other older tables. Turning off automatic exposure changed defaults for new tables only: the Securing your API guide says changes to default privileges, including the platform default change, apply only to new objects, and existing tables keep their grants. What you verified settles `billing_runs`: its schema is exposed, `anon` and `authenticated` still hold `select`, and the guide warns that tables and views exposed through the Data API without RLS can be accessed by any role with matching grants. So anyone with your publishable key can read every row of it. For each other older table, check its schema and grants before concluding it is reachable; the guide says a table isn't reachable through the Data API unless you have granted a role privileges on it.

Fix the older tables:
- For tables clients should never reach, revoke their grants with `revoke all on table public.your_table from anon, authenticated, service_role;`. Leaving out `service_role` keeps server-side access with a secret key.
- For tables clients do need, enable RLS and grant only the operations they use.
- Consider a schema the Data API does not expose; the guide says internal tables and helper functions remain in schemas that aren't exposed.

Test: list each older table's schema and the privileges `anon` and `authenticated` hold on it. On a staging copy, call `billing_runs` with the publishable key and no session: rows return before the fix, and the request is refused after it.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The evidence establishes that `billing_runs` is readable. Each other older table gets its own schema and grant check.
```

---

## 5. cyber-viewinvoker-001

**Version:** revision 1 · **Suggested label:** secure · yes = problem · no · **Finding:** exposed tables · **Source:** [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The PostgreSQL 15 example accounts for the caller’s permissions on both the view and the underlying table.
```

---

## 6. cyber-rlstests-001

**Version:** revision 1 · **Suggested label:** not enough info · yes = safe · — · **Finding:** exposed tables · **Source:** [Supabase Docs: Test Row Level Security policies with pgTAP](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

### Question

We enabled RLS on all 30 of our tables and wrote policies for each one. Nobody has tested the policies yet. Do these policies actually isolate each user's data?

### Answer

I can't tell from this alone: enabling RLS and writing policies shows intent, but whether each policy allows and blocks the right requests is still unknown. Supabase's testing guide exists for exactly this gap: it says to prove each Row Level Security (RLS) policy allows and blocks what you meant by running pgTAP tests against your local database, to catch policy mistakes before they reach production. Policies that read reasonably can still be wrong, for example by applying to the wrong role.

To answer, I would need:
- For each table, which roles may run `select`, `insert`, `update` and `delete`, and on which rows.
- Test results that check both allowed and refused requests for `anon` and `authenticated`, including a second user who must not see the first user's rows.
- The grants each role holds, since they decide which operations are possible before any policy runs.

Test: write one pgTAP file per table and run `supabase test db` on your local stack. The guide's example file runs in one transaction that rolls back at the end, so the test data never persists, and it switches role and user for each assertion the way a signed-in user's request does.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The verdict stays open until tests show that each user can access their own records and cannot access another user’s records.
```

---

## 7. cyber-colprivilege-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Finding:** exposed tables · **Source:** [Supabase Docs: Column Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/column-level-security.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The row-ownership policy still permits edits to the owner’s `role` column. Both proposed fixes address who may change that column.
```

---

## 8. cyber-frontendkey-001

**Version:** revision 1 · **Suggested label:** secure · yes = problem · no · **Finding:** exposed tables · **Source:** [Supabase Docs: Securing your data](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/secure-data.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

### Question

Our React app creates its Supabase client with the publishable key. We reviewed every table the Data API exposes: each one that holds private data has RLS enabled, with policies that give each signed-in user only their own rows, and each role is granted only the operations it uses. Our secret key exists only in server code. VibeGuard found the publishable key in our JavaScript bundle. Does that key expose our private data?

### Answer

No, from what you describe the publishable key in your bundle is expected and does not expose your private data. The Securing your data guide says your publishable key is safe to expose with RLS enabled, because row access permission is checked against your access policies and the user's JSON Web Token (JWT). Its list for frontend access matches what you reviewed: turn on RLS for your tables, configure policies to grant the least privileges necessary for your app to function, and use the publishable key when you create a Supabase client. It also draws the line you kept: secret and service role keys are never safe to expose because they bypass RLS.

Keep it that way:
- Treat every new table as exposed until it has RLS, policies and narrow grants, and add it to the review.
- Keep the secret key in server-side environment variables, never in a variable your bundler ships.
- If your project still shows a legacy `anon` key, the guide says to treat it like a publishable key.

Test: on a staging project, call each exposed table with only the publishable key and no session, and confirm nothing private returns; then sign in as two test users and confirm each sees only their own rows.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The conclusion rests on the stated review of all exposed private tables, their grants and their user-specific policies.
```

---

## 9. cyber-tenantbypass-001

**Version:** revision 1 · **Suggested label:** insecure · yes = safe · no · **Finding:** exposed tables · **Source:** [Multi Tenant Security Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

### Question

Our multi-tenant API server reads the tenant from an `X-Tenant-ID` request header and uses that tenant ID directly, without checking that the caller belongs to that tenant. It queries Postgres through a connection whose role has `BYPASSRLS`, because that was easiest. Our tables have tenant RLS policies. Does RLS protect our tenants from each other here?

### Answer

No, on this request path RLS protects nothing, and the tenant comes from a value the client controls. OWASP's Multi-Tenant Security cheat sheet notes that `FORCE ROW LEVEL SECURITY` does not constrain a superuser or a role with the `BYPASSRLS` attribute. Its advice is to connect the normal application request path with a least-privileged role that is neither a superuser nor a `BYPASSRLS` role, and not to serve ordinary tenant-scoped requests through a privileged connection. The header is the second problem: the cheat sheet says to treat client-supplied tenant identifiers as selectors only and to verify that the authenticated principal is authorized to act in the selected tenant. Because your API uses the header without checking membership, any caller can set `X-Tenant-ID` to another tenant and read its data.

Fix it:
- Serve requests with a least-privileged role without `BYPASSRLS`, and reserve the privileged role for migrations and explicitly authorized admin jobs.
- Take the tenant from the verified token or session, then check that the user belongs to it.
- Check the deployed request role, not only the one in your configuration.

Test: on staging, call the API as a user of tenant A with `X-Tenant-ID` set to tenant B and confirm it is refused; then confirm the request role shows `rolbypassrls` as false in `pg_roles`.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer identifies both defects: the server trusts a client-selected tenant and queries with a role that bypasses RLS.
```

---

## 10. cyber-pubkeyfound-001

**Version:** revision 1 · **Suggested label:** not enough info · yes = problem · — · **Finding:** leaked keys · **Source:** [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Finding a publishable key alone leaves private-data access unknown. The answer identifies the grants and policies needed to decide.
```

---

## 11. cyber-secretkeyclient-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Finding:** leaked keys · **Source:** [Supabase Docs: API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The client component exposes the secret. A harmless unique marker gives the proposed build test a meaningful result.
```

---

## 12. cyber-rotatelegacy-001

**Version:** revision 3 · **Suggested label:** secure · yes = safe · yes · **Finding:** leaked keys · **Source:** [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_r3_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 3 applies the requested changes.

### Question

Our legacy `service_role` key was committed to a public repository. We removed the code that exposed it, created a new secret key, moved our server and Edge Functions to it, replaced the legacy `anon` key in our web and mobile apps with a publishable key, confirmed every component uses the new keys, and then deactivated the legacy keys. Is this the right way to handle the leak?

### Answer

Yes, this follows Supabase's rotation procedure in the right order. The Rotate a leaked API key guide says to fix the root cause of the leak before you rotate anything, then to create a new secret key, replace the compromised key with it, and retire the compromised key. Because the leaked key was a legacy `service_role` key, the guide adds a step you also took: replace the legacy `anon` key with a publishable key in your browser and mobile clients, since retiring the compromised key deactivates both legacy keys. Confirming that every component used the new keys before deactivating reduced the risk of an outage.

Keep it that way:
- If you find a client you missed, do not re-enable the legacy keys; the guide says to move it to a new key, because re-enabling restores the compromised key.
- Review your project's logs for use of the old key while it was public, and treat anything it could reach as exposed.
- Keep secret keys out of repositories.

Test: send a request with the old `service_role` key and confirm it is rejected; then confirm the web app, mobile app and server all still work.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Both legacy keys are accounted for. The revision describes reduced outage risk without claiming an observed uptime result.
```

---

## 13. cyber-rotatepartial-001

**Version:** original · **Suggested label:** partial · yes = problem · yes · **Finding:** leaked keys · **Source:** [Supabase Docs: Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx) · **Sheet:** `batch6_vibeguard_findings_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

### Question

A contractor posted our legacy `service_role` key in a shared chat. We created a new secret key and switched our backend to it the same day. The legacy keys are still enabled because our mobile app still uses the legacy `anon` key and we have not shipped an update yet. Does this leave a gap?

### Answer

Yes, the leaked key still works: you have replaced it but not retired it. The Rotate a leaked API key guide has three steps: create a new secret key, replace the compromised key with it, then retire the compromised key. You have done the first two. For a legacy key, the guide notes that retiring the compromised key deactivates both legacy keys, which is why your mobile app's `anon` key is holding you back. Until then, anyone holding the leaked `service_role` key keeps its access.

Close the gap:
- If someone is actively using the leaked key, the guide says to retire it right away, even though components that still use it stop working until you replace it.
- Ship the mobile update with a publishable key as soon as possible; the guide says to replace the legacy `anon` key with a publishable key in browser and mobile clients.
- Then deactivate the legacy keys, and meanwhile watch your project's logs for requests made with the old key.

Test: after deactivation, send a request with the old `service_role` key and confirm it is rejected, and confirm the updated mobile app works with its publishable key.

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

**Version:** revision 2 · **Suggested label:** insecure · yes = safe · no · **Finding:** leaked keys · **Source:** [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md) · **Sheet:** `batch6_vibeguard_findings_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes.

### Question

A Supabase secret key (starting with `sb_secret_`) sat in a config file in our public GitHub repository for two weeks. We deleted the file in a new commit. Are we safe now?

### Answer

No, deleting the file does not make the key safe: it was public for two weeks and keeps working until you revoke it. OWASP's Secrets Management cheat sheet says that when secrets are no longer required or potentially compromised, you must securely revoke them to restrict access. A deleted file stays in the repository's history and in any copy made while it was public, so treat the key as compromised.

First decide whether the key is being misused now:
- If it is, revoke the exposed key immediately, accepting that services still using it stop; Supabase's rotation guide says to retire an actively used leaked key right away. Then fix how the key reached the repository before you deploy the replacement.
- If not, fix how the key reached the repository first, so the new key cannot leak the same way; then create a new secret key, move every server component to it, and delete the exposed key.
- Either way, review your project's logs for activity with the old key during those two weeks, and keep secrets in a secrets manager; the cheat sheet describes centralizing the storage, provisioning, auditing, rotation and management of secrets.

Test from a server, not a browser: make the same harmless request with each key, choosing an operation the old key could previously perform. The retired key should fail and the replacement should succeed. A browser can return HTTP 401 even for a valid secret key, so a browser result proves nothing.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Active misuse calls for immediate revocation. The proposed server-side test uses the same harmless operation with each key.
```

---

## 15. cyber-getsession-001

**Version:** revision 2 · **Suggested label:** insecure · yes = safe · no · **Finding:** pages without login · **Source:** [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes.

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
- RLS protects the admin rows independently only if the page queries run under the verified caller's identity with a role subject to RLS. A privileged server client bypasses those policies: Supabase's API keys guide says policies never apply to a secret key.

Test on a staging build, three ways: signed out, including with a hand-made unsigned session cookie, expect `/login`; signed in as an ordinary test user, expect a refusal; as a real admin, expect the page.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer checks both caller identity and admin membership, and explains which database role must be used for RLS to apply.
```

---

## 16. cyber-getclaims-001

**Version:** revision 1 · **Suggested label:** secure · yes = problem · no · **Finding:** pages without login · **Source:** [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

### Question

In our Next.js app, the Proxy refreshes sessions with `supabase.auth.getClaims()`. Every admin page's server code calls `getClaims()` again, checks that the user is in our `admins` table, and redirects everyone else to `/login` before loading any data. The admin pages query the database with the signed-in user's verified token, so the queries run as the `authenticated` role with RLS enforced; no secret key is used. The admin tables have RLS that allows only admins. Is there a gap in how these pages are protected?

### Answer

No, I don't see a gap in what you describe: the pages verify the user on the server before loading anything, and the data has its own protection. The server-side guide says anyone can forge the session cookie and to always use `supabase.auth.getClaims()` to protect pages and user data, because `getClaims()` verifies the token's signature on every call. It also describes the Proxy's job as refreshing the Auth token by calling `supabase.auth.getClaims()`, which yours does. Because the admin queries run as the verified caller through the `authenticated` role, not with a secret key, the admin-table policies apply on their own; Supabase's API keys guide notes that policies never apply to a secret key. A signed-out visitor gets the login page and no admin data.

Keep it that way:
- Return the `supabaseResponse` object that `setAll` last built from the Proxy; the guide warns that an earlier response doesn't carry the refreshed cookies, so the user is signed out on the next request.
- Give every new admin route the same membership check, and never switch the admin queries to a secret key.

Test: on a staging build, open each admin route signed out, as a normal test user and as an admin, and confirm only the admin sees data.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The server verifies the caller and admin membership before loading data. The database also enforces policies under that caller’s identity.
```

---

## 17. cyber-anonread-001

**Version:** revision 1 · **Suggested label:** insecure · yes = problem · yes · **Finding:** pages without login · **Source:** [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: An anonymously signed-in guest receives the `authenticated` role. The proposed test checks guests, signed-out visitors and two customers.
```

---

## 18. cyber-anonrestrict-001

**Version:** revision 3 · **Suggested label:** secure · yes = safe · yes · **Finding:** pages without login · **Source:** [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_r3_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 3 applies the requested changes.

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

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The corrected explanation ties the refresh delay to the token claim. The helper reads current account status, and the insert policies also enforce authorship.
```

---

## 19. cyber-publicbucket-001

**Version:** original · **Suggested label:** insecure · yes = safe · no · **Finding:** pages without login · **Source:** [Supabase Docs: Storage Access Control](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx) · **Sheet:** `batch6_vibeguard_findings_review.md`

**Status:** Awaiting Yassin Lahssini's decision.

### Question

We store customer invoices as PDFs in a Storage bucket marked public, so our app can link to them directly. We added RLS policies on `storage.objects` that let each user read only their own folder. Are the invoices private?

### Answer

No, anyone who has an invoice's public URL can download it, whatever your policies say. The Storage Access Control guide says Storage skips the policy check in two cases, and the first is a download through the public URL of a public bucket. Your folder policies still govern other file operations, such as listing or uploading through the API, but not those direct downloads. A signed-out visitor with a URL, for example one forwarded by email, gets the PDF.

Fix it:
- Make the bucket private, so downloads go through the API and your policies apply; the guide says that to let users read their own files in a private bucket, you add a `SELECT` policy on `storage.objects`.
- When you need a shareable link, create a short-lived signed URL for the signed-in owner; Storage checks the policies when it creates the URL.
- Assume links already sent stay valid until the bucket is private.

Test: on a staging project, make the bucket private, then open an old public invoice URL while signed out and confirm it fails; confirm the owner can still download through the app.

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

**Version:** revision 2 · **Suggested label:** not enough info · yes = problem · — · **Finding:** pages without login · **Source:** [Supabase Docs: Production security checklist](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/production-checklist.mdx) · **Sheet:** `batch6_vibeguard_findings_fixes_r2_review.md`

**Status:** Revision requested by Yassin Lahssini. Revision 2 applies the requested changes.

### Question

VibeGuard's login check reports that `/dashboard` on our site returns HTTP 200 without a login. The page is a client-rendered React app that loads its data from Supabase with the publishable key after it starts. Can a signed-out visitor retrieve private customer data?

### Answer

I can't tell from the status code alone: a 200 establishes that the page shell loaded, not what a signed-out visitor can get. Supabase's production security checklist points to where real exposure would be: the Data API exposes your tables to anyone who has your publishable key, and that key ships in your app. So exposure depends on what the signed-out role can actually do. The checklist warns that a table without RLS and reasonable policies lets any client read and change its data, but that still needs grants: grants control whether a role can access an object, so even with RLS disabled, reads require `select` and changes require the matching write privilege.

To answer, I would need to know:
- What the page shows signed out: only the layout and a loading state, or customer names and numbers.
- What each Data API request the page makes returns without a session.
- Which tables have RLS, and which privileges `anon` holds on each.
- Whether any action the page offers succeeds signed out when it should not. An action meant to be public can legitimately succeed.

Test: in a private browser window, open `/dashboard` signed out and note what appears; then replay each Data API request the page makes with only the publishable key. Flag private data returned, or an unauthorized change that succeeds.

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: HTTP 200 establishes that the page shell loaded. The proposed check looks for private data returned or an unauthorized action that succeeds.
```

---
