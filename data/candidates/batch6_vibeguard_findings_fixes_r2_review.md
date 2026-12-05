# Review sheet: batch6_vibeguard_findings_fixes_r2.jsonl

For each example: read the question and answer, open the source link, and check every claim.
Then fill in the block at the bottom of the example. Keep each answer on the same line.

- `DECISION: approve` means every claim is checked AND the license shown is OK.
- `DECISION: reject` means drop it. `DECISION: fix` means tell Claude what to change.
- Leave DECISION empty to decide later (it stays pending).
- ACCURACY / EVIDENCE / CLARITY: 1-5. Approval needs 4 or more on all three.
- NOTES: what you checked, in your own words (required).

---

**Reviewer: Yassin Lahssini**

## About this sheet (batch 6, revision 2, 2026-12-02)

- **Revision requested by Yassin Lahssini** for original batch 6 rows 4, 14, 15, 18 and 20. Each block quotes his request word for word.
- These are AI-generated revisions (Claude), pending his decision. Earlier versions are preserved (original drafts and revision 1). Ids are unchanged.
- Primary quotes: 23 of 23 found in the pinned primary records. Supplemental sources: 7 of 7 Ctrl+F texts found; new primary quotes: 1 of 1.
- Checker: 0 FAIL, 0 FLAG on these 5; 0 FAIL, 7 FLAG on the combined 20 (shared pages, unchanged).
- Labels: none changed. Tests in the answers are proposed; Claude did not run any of them.

## 1. cyber-autoexpose-001

**web_security / intermediate / explanation**  ·  checks: **OK**

Source: [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/api/securing-your-api.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 30397cccd6b922a28fdc25a5a9b253762f2c3a5e9c40aea499a46a89100db533)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Original batch row: 4. Status: **Revision requested by Yassin Lahssini.** This AI-generated revision 2 (Claude, 2026-12-02) is pending his decision.
- His request (2026-12-02): Say exactly what was verified. Turning off automatic exposure preserves existing grants. `billing_runs` is confirmed readable because its schema is exposed and its `SELECT` grants remain. For the other older tables, tell the reader to check each table’s schema and grants before concluding it is reachable. [Supabase Data API guide](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx)
- What changed: The answer now says exactly what was verified: turning off automatic exposure preserved existing grants; `billing_runs` is confirmed readable (exposed schema, `select` grants remain); for the other older tables the reader is told to check each table's schema and grants before concluding it is reachable. The test adds that per-table listing.
- Label (Claude suggestion): partial · yes = safe · no (unchanged).
- Question: unchanged from revision 1.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| primary quote | A table needs a grant to be reachable | [Supabase Docs: Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx) (pinned) | "A table isn't reachable through the Data API unless you have granted a role privileges on it." | yes |
| analyst judgment | Only `billing_runs` is confirmed readable (exposed schema, `select` grants verified, no RLS); the other older tables need a per-table check of schema and grants. | — | — | — |
| proposed test (not run) | List each older table's schema and anon/authenticated privileges; billing_runs readable with the publishable key before the fix, refused after. | — | — | — |

- Test in the answer: proposed; Claude did not run it.

### Question

Last month we turned off "Automatically expose new tables" in our Data API settings. Some older internal tables were created before that. One of them, `billing_runs`, is in the `public` schema, which the Data API exposes; it has no RLS, and we checked that `anon` and `authenticated` still hold the `select` grant it received when it was created. Are those older tables now off the Data API?

### Answer

No, not `billing_runs`, and the setting alone says nothing about your other older tables. Turning off automatic exposure changed defaults for new tables only: the Securing your API guide says changes to default privileges, including the platform default change, apply only to new objects, and existing tables keep their grants. What you verified settles `billing_runs`: its schema is exposed, `anon` and `authenticated` still hold `select`, and the guide warns that tables and views exposed through the Data API without RLS can be accessed by any role with matching grants. So anyone with your publishable key can read every row of it. For each other older table, check its schema and grants before concluding it is reachable; the guide says a table isn't reachable through the Data API unless you have granted a role privileges on it.

Fix the older tables:
- For tables clients should never reach, revoke their grants with `revoke all on table public.your_table from anon, authenticated, service_role;`. Leaving out `service_role` keeps server-side access with a secret key.
- For tables clients do need, enable RLS and grant only the operations they use.
- Consider a schema the Data API does not expose; the guide says internal tables and helper functions remain in schemas that aren't exposed.

Test: list each older table's schema and the privileges `anon` and `authenticated` hold on it. On a staging copy, call `billing_runs` with the publishable key and no session: rows return before the fix, and the request is refused after it.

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

7. **Claim:** A table needs a grant to be reachable
   **Source says:** "A table isn't reachable through the Data API unless you have granted a role privileges on it."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 4
NOTES: The evidence establishes that `billing_runs` is readable. Each other older table gets its own schema and grant check.
```

---

## 2. cyber-secretcommit-001

**incident_response / beginner / explanation**  ·  checks: **OK**

Source: [Secrets Management Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md)  ·  license: CC-BY-SA-4.0


- Original batch row: 14. Status: **Revision requested by Yassin Lahssini.** This AI-generated revision 2 (Claude, 2026-12-02) is pending his decision.
- His request (2026-12-02): If misuse is active, revoke the exposed key immediately. Fix the path that leaked it before deploying the replacement. For the proposed verification, make the same harmless server-side request with each key. Choose an operation the old key previously could perform. The retired key should fail and the replacement should succeed. A browser can return 401 even for a valid secret key. [Rotation guide](https://supabase.com/docs/guides/security/rotate-leaked-api-keys) · [API keys guide](https://supabase.com/docs/guides/getting-started/api-keys)
- What changed: Active misuse now means revoking the exposed key immediately, then fixing the leak path before deploying the replacement. The verification now makes the same harmless server-side request with each key (an operation the old key could perform): the retired key fails and the replacement succeeds; a browser test is ruled out because a browser gets 401 even for a valid secret key.
- Label (Claude suggestion): insecure · yes = safe · no (unchanged).
- Question: unchanged from revision 1.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Actively used leaked key: retire right away | [Supabase Docs: Rotate a leaked API key (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx), Procedure | "If someone is actively using the leaked key, retire it right away with the steps in Retire the compromised key, even though components that still use it stop working until you replace it." | yes |
| supplemental source | Fix the leak path before the new key | [Supabase Docs: Rotate a leaked API key (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx), Prerequisites | "Fix the root cause of the leak before you rotate anything. Otherwise the new key can leak the same way." | yes |
| supplemental source | A browser gets 401 even with a valid secret key | [Supabase Docs: API keys (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx), Secret keys and elevated access | "A secret key doesn't work in a browser. Supabase matches on the `User-Agent` header and returns HTTP 401 Unauthorized." | yes |
| analyst judgment | With active misuse, revoke first and fix the leak path before deploying the replacement; without it, fix the path first, then replace and retire. | — | — | — |
| proposed test (not run) | Same harmless server-side request with each key, using an operation the old key could perform: old key fails, replacement succeeds. | — | — | — |

- Test in the answer: proposed; Claude did not run it.

### Question

A Supabase secret key (starting with `sb_secret_`) sat in a config file in our public GitHub repository for two weeks. We deleted the file in a new commit. Are we safe now?

### Answer

No, deleting the file does not make the key safe: it was public for two weeks and keeps working until you revoke it. OWASP's Secrets Management cheat sheet says that when secrets are no longer required or potentially compromised, you must securely revoke them to restrict access. A deleted file stays in the repository's history and in any copy made while it was public, so treat the key as compromised.

First decide whether the key is being misused now:
- If it is, revoke the exposed key immediately, accepting that services still using it stop; Supabase's rotation guide says to retire an actively used leaked key right away. Then fix how the key reached the repository before you deploy the replacement.
- If not, fix how the key reached the repository first, so the new key cannot leak the same way; then create a new secret key, move every server component to it, and delete the exposed key.
- Either way, review your project's logs for activity with the old key during those two weeks, and keep secrets in a secrets manager; the cheat sheet describes centralizing the storage, provisioning, auditing, rotation and management of secrets.

Test from a server, not a browser: make the same harmless request with each key, choosing an operation the old key could previously perform. The retired key should fail and the replacement should succeed. A browser can return HTTP 401 even for a valid secret key, so a browser result proves nothing.

### Claims to check against the source

1. **Claim:** Revoke potentially compromised secrets
   **Source says:** "When secrets are no longer required or potentially compromised, you must securely revoke them to restrict access."

2. **Claim:** Centralize secrets management
   **Source says:** "There is a growing need for organizations to centralize the storage, provisioning, auditing, rotation and management of secrets to control access to secrets and prevent them from leaking and compromising the organization."

3. **Claim:** Automate rotation
   **Source says:** "It is therefore better to automate the rotation of keys or at least ensure that the process is sufficiently supported by IT."

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: Active misuse calls for immediate revocation. The proposed server-side test uses the same harmless operation with each key.
```

---

## 3. cyber-getsession-001

**secure_coding / intermediate / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/server-side/creating-a-client.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 5481bd73db949af8b932b5a9a854f9de3093920d558373986a3cca66d72bfbac)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Original batch row: 15. Status: **Revision requested by Yassin Lahssini.** This AI-generated revision 2 (Claude, 2026-12-02) is pending his decision.
- His request (2026-12-02): Keep the two findings about session verification and admin membership. Fix the bullet about database protection: RLS independently protects the rows when the server queries under the verified caller’s identity using a role subject to RLS. A privileged server client can bypass those policies. Keep the signed-out, ordinary-user and admin test cases. [Server-side client guide](https://supabase.com/docs/guides/auth/server-side/creating-a-client) · [API keys guide](https://supabase.com/docs/guides/getting-started/api-keys)
- What changed: The database-protection bullet is corrected: RLS protects the rows independently only when the server queries under the verified caller's identity with a role subject to RLS, and a privileged server client (secret key) bypasses the policies (API keys guide). The two findings and the three test cases are kept.
- Label (Claude suggestion): insecure · yes = safe · no (unchanged).
- Question: unchanged from revision 1.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Policies never apply to a secret key | [Supabase Docs: API keys (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx), Postgres roles and Row Level Security | "Policies never apply to a secret key, because `service_role` has the `BYPASSRLS` attribute." | yes |
| analyst judgment | RLS protects the rows independently only when queries run as the verified caller with a role subject to RLS. | — | — | — |
| proposed test (not run) | Signed out (with a hand-made unsigned cookie): /login; ordinary signed-in user: refused; admin: page. | — | — | — |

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
- RLS protects the admin rows independently only if the page queries run under the verified caller's identity with a role subject to RLS. A privileged server client bypasses those policies: Supabase's API keys guide says policies never apply to a secret key.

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
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: The answer checks both caller identity and admin membership, and explains which database role must be used for RLS to apply.
```

---

## 4. cyber-anonrestrict-001

**identity_security / advanced / code_review**  ·  checks: **OK**

Source: [Supabase Docs: Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/auth/auth-anonymous/access-control.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 e50606a28f7043a2ab7e55a54e9c61d00081d4f50b995d7055f8df2ccae7c765)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Original batch row: 18. Status: **Revision requested by Yassin Lahssini.** This AI-generated revision 2 (Claude, 2026-12-02) is pending his decision.
- **Superseded for review (2026-12-02): superseded by revision 3** (`batch6_vibeguard_findings_fixes_r3.jsonl`), after a revision requested by Yassin Lahssini. Review revision 3, not this version; leave this box empty.
- His request (2026-12-02): Add this sentence to the **question**: “RLS is enabled on `public.news_feed`, and `authenticated` has `INSERT` on the table.” Keep the helper tied to the current caller’s `auth.users` row. The proposed test should show that a guest is denied, a permanent user can post as themselves, and posting as another user is denied. [PostgreSQL CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html) · [Supabase anonymous access](https://supabase.com/docs/guides/auth/auth-anonymous/access-control)
- What changed: The question now says "RLS is enabled on `public.news_feed`, and `authenticated` has `INSERT` on the table." The answer explains how PostgreSQL combines the restrictive and permissive policies. The helper stays tied to the current caller's `auth.users` row. The test now shows the three cases you named; the identity-linking step was removed from the test.
- Label (Claude suggestion): secure · yes = safe · yes (unchanged).
- Question: changed from revision 1.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Permissive OR, restrictive AND, results AND | [PostgreSQL (current): CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html), Notes (combining multiple policies) | "Thus all the PERMISSIVE policy expressions are combined using OR, all the RESTRICTIVE policy expressions are combined using AND, and the results are combined using AND." | yes |
| analyst judgment | The question now states that RLS is enabled and `authenticated` has `INSERT`, so every insert goes through both policies. | — | — | — |
| proposed test (not run) | Guest insert refused; permanent user posting as themselves succeeds; posting with another user's author_id refused. | — | — | — |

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

Yes, as written guests cannot post and permanent users can post only as themselves. `authenticated` holds `insert` and RLS is on, so every insert must pass your policies, and PostgreSQL combines them strictly: all the permissive policy expressions are combined using OR, all the restrictive ones using AND, and the results using AND. Your restrictive policy requires a permanent user; your permissive policy requires `author_id` to be the caller. The anonymous-access guide explains why this split matters: an anonymous user uses the `authenticated` role, so the role alone cannot separate guests, and it says to make the anonymous-user check a restrictive policy so other policies can't bypass it. Your helper reads the current caller's own `auth.users` row through `auth.uid()`, as the guide's helper does, which also avoids a stale claim: a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes.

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

5. **Claim:** Linked guests stay anonymous until refresh
   **Source says:** "a guest who links an email, phone, or OAuth identity is still treated as anonymous until their session refreshes"

6. **Claim:** The guide's helper checks the caller's own row via auth.uid()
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

## 5. cyber-pageshell-001

**vulnerability_analysis / intermediate / uncertainty**  ·  checks: **OK**

Source: [Supabase Docs: Production security checklist](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/production-checklist.mdx)  ·  license: Apache-2.0

Pinned source: `apps/docs/content/guides/security/production-checklist.mdx` at supabase/supabase commit 6482c700f9bfc7162dc3ad8b40cab9a663b14c1a (page sha256 6aeb6963c8bfdcfc20708cf01b62efe0f15e7a345c4e22d439b7704aea0a7b9f)

Copyright: Copyright 2024 Supabase. License: Apache-2.0 (full text: https://raw.githubusercontent.com/supabase/supabase/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE, sha256 c29468abcd62…). NOTICE files at the pinned commit: none.

Adaptation: this example is adapted (changed) from the page above; its question and answer are new text, and the passages under "Claims to check" are quoted from the page.


- Original batch row: 20. Status: **Revision requested by Yassin Lahssini.** This AI-generated revision 2 (Claude, 2026-12-02) is pending his decision.
- His request (2026-12-02): Keep the **not enough info** verdict. Explain that HTTP 200 establishes that the page shell loaded. Private data exposure depends on the signed-out role’s actual access. Even with RLS disabled, reads require `SELECT` and changes require the corresponding write privileges. The proposed test should flag private data returned or an unauthorized change that succeeds. [Supabase Data API guide](https://supabase.com/docs/guides/api/securing-your-api)
- What changed: The answer now says HTTP 200 establishes that the page shell loaded, and that exposure depends on the signed-out role's actual access: even with RLS disabled, reads need `select` and changes need the matching write privilege (Supabase grant passages, supplemental). "Not enough info" is kept. The test flags private data returned or an unauthorized change that succeeds.
- Label (Claude suggestion): not enough info · yes = problem · — (unchanged).
- Question: unchanged from revision 1.

### Changed claims and their sources

| Kind | Claim | Source and section | Ctrl+F text | Found |
|---|---|---|---|---|
| supplemental source | Grants control access to an object; RLS controls rows | [Supabase Docs: Securing your API (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx), Grants and RLS | "Grants control whether a role can access an object. RLS controls which rows the role can access." | yes |
| supplemental source | Grants decide whether a role can run an operation | [Supabase Docs: Row Level Security (pinned)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx), Grants and policies | "Grants decide whether a role can run an operation on the table at all." | yes |
| analyst judgment | "Even with RLS disabled, reads require `select` and changes require the matching write privilege" (from the two grant passages). | — | — | — |
| proposed test (not run) | Signed out: note what /dashboard shows; replay each Data API request with only the publishable key; flag private data returned or an unauthorized change that succeeds. | — | — | — |

- Test in the answer: proposed; Claude did not run it.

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

### Claims to check against the source

1. **Claim:** The Data API exposes tables to publishable-key holders
   **Source says:** "The Data API exposes your tables to anyone who has your publishable key, and that key ships in your app."

2. **Claim:** A table without RLS lets any client read and change its data
   **Source says:** "A table without RLS and reasonable policies lets any client read and change its data."

3. **Claim:** Enable RLS on every table
   **Source says:** "Enable Row Level Security (RLS) on every table"

### Your review

```
DECISION: approve
ACCURACY: 5
EVIDENCE: 5
CLARITY: 5
NOTES: HTTP 200 establishes that the page shell loaded. The proposed check looks for private data returned or an unauthorized action that succeeds.
```
