# Source check for batch 6: Supabase documentation and OWASP (2026-12-02, corrected)

**Decision (Yassin, 2026-12-02):** batch 6 uses the pinned Supabase documentation alongside the pinned OWASP cheat sheets. All batch 6 examples come back as AI drafts pending his review.

- Supabase: repository `supabase/supabase`, pinned commit **`6482c700f9bfc7162dc3ad8b40cab9a663b14c1a`**. Collected with `scripts/collect.py supabase-docs` into `data/raw/supabase_docs_6482c700/` (11 records, 14 downloads; every page's sha256 below).
- OWASP: `OWASP/CheatSheetSeries`, pinned commit **`7af0ef1b745f1a38ce905c00c5a592d5b3a515a9`**, already collected in `data/raw/owasp_b3/` and `data/raw/owasp_b4/`.

Ctrl+F texts below are body passages, as they appear on the rendered page (links and code formatting removed).

## 1. Licenses

### Supabase: Apache-2.0

| What to check | Link | Ctrl+F on the page | Result |
|---|---|---|---|
| License file | [LICENSE at the pinned commit](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/LICENSE) | `Version 2.0, January 2004` | found (Apache License 2.0; stored sha256 `c29468abcd62…`) |
| Copyright line | same file | `Copyright 2024 Supabase` | found |
| No different license for the docs | [apps/docs at the pinned commit](https://github.com/supabase/supabase/tree/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs) | look for a LICENSE file | none |
| No NOTICE file (Apache section 4(d)) | [repository root at the pinned commit](https://github.com/supabase/supabase/tree/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a) | look for `NOTICE` | none; the collector checks the root at the pinned commit and would store a NOTICE file if one existed |

How we follow Apache-2.0 (section 4 and section 6 of the LICENSE):

| Rule | Ctrl+F in LICENSE | How the project follows it |
|---|---|---|
| Give a copy of the license | `You must give any other recipients of the Work or Derivative Works a copy of this License` | `candidates.py` puts the full license text, word for word from the pinned file, in each example's license notes; the review sheet links it with its sha256 |
| Mark the adaptation | `You must cause any modified files to carry prominent notices stating that You changed the files` | each example's attribution says "Adapted from Supabase Docs …", and its notes carry an adaptation notice |
| Keep the copyright and attribution notices | `Copyright 2024 Supabase` | kept in every attribution, with the page path and pinned commit |
| No trademark use | `This License does not grant permission to use the trade names, trademarks, service marks, or product names of the Licensor` | "Supabase" only names the source and the product being checked |

### OWASP: CC BY-SA 4.0
[LICENSE.md at the pinned commit](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/LICENSE.md). The existing project rule is kept: "Adapted from the OWASP <cheat sheet> (CC-BY-SA-4.0)", kept in the share-alike corpus.

## 2. What each finding means, precisely

**Exposed tables.** Access depends on the operation and the role. Grants decide which operations a role may run on a table; RLS policies decide which rows each operation reaches. A `SELECT` grant permits reading; inserting, updating or deleting needs the corresponding `INSERT`, `UPDATE` or `DELETE` privilege. On projects that still grant defaults, `anon`, `authenticated` and `service_role` receive every privilege on new `public` tables, so a table without RLS is then readable and writable by those roles.
- Ctrl+F, [Row Level Security](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx): `Grants decide whether a role can run an operation on the table at all. Policies decide which rows that operation applies to.`
- Ctrl+F, [Securing your API](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx): `A table isn't reachable through the Data API unless you have granted a role privileges on it. Grant the minimum privileges each role needs.`

**Leaked keys.** Every scenario names the exact key type. A **publishable key** (`sb_publishable_…`, or the legacy `anon` key) is meant for client applications: finding it in browser code is expected and does not by itself show that private data is exposed; what it reaches depends on grants and RLS. A **secret key** (`sb_secret_…`) or legacy **`service_role`** key in a client is a different finding: it bypasses RLS. Rotation advice applies to secret and `service_role` keys.
- Ctrl+F, [API keys](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx): `Anyone can read it, so it only reaches what Row Level Security allows` (publishable) and `It bypasses Row Level Security, so it must never leave your control` (secret)
- Ctrl+F, [Rotate a leaked API key](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx): `Replace a leaked secret key or service_role key with a new secret key`

**Pages or actions without login.** A Supabase **anonymous Auth user** has signed in (anonymously) and uses the `authenticated` role; that is not the same as a visitor with no session, who uses `anon`. For a visitor with no session, the server-side guide applies: the server must verify the user before rendering private data. Each scenario separates a publicly visible page shell (HTML, layout, loading state) from unauthorized access to private data or actions, and states exactly what the signed-out visitor could see or do.
- Ctrl+F, [Restrict anonymous user access](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx): `An anonymous user uses the authenticated role, like a permanent user.`
- Ctrl+F, [Creating a Supabase client for SSR](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx): `It reads the session out of the cookie without revalidating it.`

**OWASP coverage (corrected).** OWASP does cover PostgreSQL RLS: the Multi-Tenant Security cheat sheet has a PostgreSQL RLS implementation and warns that superusers and `BYPASSRLS` roles bypass it. Supabase supplies the product-specific guidance on keys, roles and the Data API.
- Ctrl+F, [OWASP Multi-Tenant Security](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md): `Row-Level Security Implementation (PostgreSQL)` and `Connect the normal application request path with a least-privileged role that is neither a superuser nor a BYPASSRLS role.`

## 3. The pinned pages

| # | Page | Pinned source | Page sha256 | Finding | Ctrl+F (body) |
|---|---|---|---|---|---|
| 1 | Row Level Security | [row-level-security.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx) | `4f8924dd1628…` | exposed tables | `Grants decide whether a role can run an operation on the table at all.` |
| 2 | Test Row Level Security policies with pgTAP | [testing-row-level-security.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/testing-row-level-security.mdx) | `02729b3bf4d4…` | exposed tables | `Prove each Row Level Security (RLS) policy allows and blocks what you meant by running pgTAP tests against your local database.` |
| 3 | Securing your data | [secure-data.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/secure-data.mdx) | `787f577281ba…` | exposed tables | `Protect exposed tables with Row Level Security (RLS) and grant only the privileges each role needs.` |
| 4 | Column Level Security | [column-level-security.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/column-level-security.mdx) | `0b4d6dd4bd83…` | exposed tables | `However, this gives the post owner full access to update the row, including all of the columns.` |
| 5 | Securing your API | [securing-your-api.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/api/securing-your-api.mdx) | `30397cccd6b9…` | exposed tables | `Grant the minimum privileges each role needs.` |
| 6 | API keys | [api-keys.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/getting-started/api-keys.mdx) | `76ece58285de…` | leaked keys | `It bypasses Row Level Security, so it must never leave your control` |
| 7 | Rotate a leaked API key | [rotate-leaked-api-keys.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/rotate-leaked-api-keys.mdx) | `73116f819d5e…` | leaked keys | `Fix the root cause of the leak before you rotate anything.` |
| 8 | Production security checklist | [production-checklist.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/security/production-checklist.mdx) | `6aeb6963c8bf…` | all three | `The Data API exposes your tables to anyone who has your publishable key, and that key ships in your app.` |
| 9 | Storage Access Control | [access-control.mdx (storage)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/storage/security/access-control.mdx) | `b34f3ef91ab9…` | open access | `By default Storage does not allow any uploads to buckets without RLS policies.` |
| 10 | Restrict anonymous user access | [access-control.mdx (anonymous Auth)](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/auth-anonymous/access-control.mdx) | `e50606a28f70…` | anonymous sign-ins | `An anonymous user uses the authenticated role, like a permanent user.` |
| 11 | Creating a Supabase client for SSR | [creating-a-client.mdx](https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/auth/server-side/creating-a-client.mdx) | `5481bd73db94…` | no-session visitors | `It reads the session out of the cookie without revalidating it.` |

OWASP sheets for batch 6 (pinned `7af0ef1b745f…`): [Multi-Tenant Security](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md) (record `539c0e976a10…`),
[Secrets Management](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Secrets_Management_Cheat_Sheet.md) (record `be7ae947c109…`),
[Authorization Decisions and Output Handling](https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Authorization_Decisions_And_Output_Handling_Cheat_Sheet.md) (record `bd38976f5dad…`).

Batch 5 is not affected: it still waits for your scores and decisions in `data/candidates/batch5_review_form_2026-12-02.md`.
