"""Build the draft dev-pair set for the matched-pair experiment (Claude, 2026-12-05; asked for in
results/v0.2/compare_v02/human_review.jsonl entry 2). AI-DRAFTED, NOT REVIEWED: every label is pending Yassin.

Each pair is one scenario in two halves. The question text is the same in both halves except ONE detail,
and that detail flips the verdict: the flawed half is insecure, the fixed half is secure.
These questions are for evaluation only (dev set). They must never be used for training.

Revision r2 (Claude, 2026-12-05, on Yassin's request of the same day): pairs 8 (aesgcm-nonce), 9 (rls-update-withcheck),
12 (column-select-grant) and 15 (xxe-php-noent) were rewritten; their rows carry STATUS_R2. The other 12 pairs are unchanged.
Revised pairs may also cite other pinned documents: a quote with a 'source' URL (and, for the pages pinned on 2026-12-05 in
data/raw/devpairs_refs_2026-12-05 by devpairs_pin_refs.py, a 'section'). Pair 15 also has a 'scoring_note'. All of these are
scoring-side fields: a model only ever sees 'question'.

Writes data/devpairs_draft_2026-12-05.jsonl (32 rows). Run from cyber_dataset_starter/:
  .venv/bin/python -I results/v0.2/diagnosis/devpairs_build.py
Then check it with results/v0.2/diagnosis/devpairs_checks.py and rebuild the sheet with devpairs_sheet.py.
"""
import json

OUT = 'data/devpairs_draft_2026-12-05.jsonl'
OWASP = 'https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/'
SUPA = 'https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/'
STATUS = 'draft (Claude 2026-12-05), pending Yassin'
STATUS_R2 = 'draft r2 (Claude 2026-12-05), pending Yassin'

# Reference pages for the r2 pairs, pinned on 2026-12-05 in data/raw/devpairs_refs_2026-12-05 (Yassin: "Yes, pin them").
NIST = 'https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf'  # SP 800-38D, November 2007
PG_POLICY = 'https://www.postgresql.org/docs/current/sql-createpolicy.html'  # "current" was PostgreSQL 19 when read
PG_GRANT = 'https://www.postgresql.org/docs/current/sql-grant.html'
PHP_LOADER = 'https://www.php.net/manual/en/function.libxml-disable-entity-loader.php'
PHP_CONST = 'https://www.php.net/manual/en/libxml.constants.php'

# form: yes_means_safe -> flawed "no", fixed "yes"; yes_means_insecure -> flawed "yes", fixed "no".
# code: '{D}' is replaced by the half's detail; a line that holds only '{D}' is dropped when the detail is empty.
PAIRS = [
    dict(slug='idor-hidden-userid', form='yes_means_safe', lang='python',
         doc='Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md',
         context='Our Flask profile form includes a hidden `user_id` field holding the signed-in user\'s ID. The form posts to this route:',
         code='@app.post("/profile")\n@login_required\ndef update_profile():\n    user = db.session.get(User, {D})\n'
              '    user.display_name = request.form["display_name"][:50]\n    db.session.commit()\n    return redirect("/profile")',
         flawed='request.form["user_id"]', fixed='current_user.id',
         ask='Does this route stop a signed-in user from changing another user\'s display name?',
         detail='Which ID selects the row to update: the hidden form field (flawed) or the logged-in user from the session (fixed).',
         evidence=[('flawed', 'attackers can manipulate the "user_id" field to modify profiles of other users without authorization'),
                   ('fixed', 'obtains the user from the trusted authentication context')],
         ai_facts=['Flask-Login\'s `current_user` comes from the server-side login session, not from the request body.']),
    dict(slug='sessionid-generator', form='yes_means_insecure', lang='javascript', doc='Session_Management_Cheat_Sheet.md',
         context='Our Express app issues its own session IDs (no session library) and stores them in Redis. New IDs come from this function:',
         code='const crypto = require("node:crypto");\n\nfunction newSessionId() {\n  return {D};\n}',
         flawed='Math.random().toString(36).slice(2) + Date.now().toString(36)', fixed='crypto.randomBytes(32).toString("hex")',
         ask='Could an attacker guess or predict other users\' session IDs from this generator?',
         detail='The random source: Math.random plus a timestamp (flawed) or 32 bytes from crypto.randomBytes (fixed).',
         evidence=[('both', 'must be used to generate session IDs'),
                   ('fixed', 'use a cryptographically secure pseudorandom number generator (CSPRNG) with a size of at least 128 bits')],
         ai_facts=['Math.random is not a CSPRNG (Node and MDN documentation); crypto.randomBytes is.',
                   'crypto.randomBytes(32) gives 256 random bits.']),
    dict(slug='sqli-psycopg-format', form='yes_means_safe', lang='python', doc='SQL_Injection_Prevention_Cheat_Sheet.md',
         context='Our Python login service looks users up with psycopg2. `email` comes straight from the login form:',
         code='def find_user(conn, email):\n    with conn.cursor() as cur:\n        cur.execute({D})\n        return cur.fetchone()',
         flawed='"SELECT id, password_hash FROM users WHERE email = \'%s\'" % email',
         fixed='"SELECT id, password_hash FROM users WHERE email = %s", (email,)',
         ask='Is this lookup safe from SQL injection?',
         detail='How `email` reaches the query: Python string formatting into the SQL text (flawed) or psycopg2 query parameters (fixed).',
         evidence=[('fixed', 'use parameterized queries for dynamic data values;'),
                   ('flawed', 'Do not manually escape untrusted values to construct SQL queries.')],
         ai_facts=['With `cur.execute(sql, (email,))` psycopg2 passes `email` as a query parameter; with `sql % email` Python builds the SQL text first.']),
    dict(slug='xxe-dotnet-dtd', form='yes_means_insecure', lang='csharp', doc='XML_External_Entity_Prevention_Cheat_Sheet.md',
         context='Our .NET Framework 4.8 service imports supplier price lists uploaded as XML:',
         code='var settings = new XmlReaderSettings();\nsettings.DtdProcessing = {D};\nsettings.XmlResolver = new XmlUrlResolver();\n'
              'using (var reader = XmlReader.Create(upload.InputStream, settings))\n{\n    while (reader.Read()) { /* copy <item> elements into the price table */ }\n}',
         flawed='DtdProcessing.Parse', fixed='DtdProcessing.Prohibit',
         ask='Can a crafted upload make the service read files from our server through an external entity?',
         detail='The DtdProcessing value: Parse (flawed) or Prohibit (fixed); the non-null XmlUrlResolver is the same in both halves.',
         evidence=[('flawed', 'if both the `DtdProcessing` property is set to Parse and the `XmlReaderSetting`\'s `XmlResolver` is set to a nonnull XmlResolver'),
                   ('fixed', 'Setting `DtdProcessing` to `Prohibit` causes the runtime to throw an exception if a `<!DOCTYPE>` element is present in the XML.')],
         ai_facts=[]),
    dict(slug='k8s-sa-token-mount', form='yes_means_safe', lang='yaml', doc='Kubernetes_Security_Cheat_Sheet.md',
         context='This pod resizes product images taken from a queue. It never calls the Kubernetes API, and it runs as the namespace\'s `default` service account, which has no extra settings:',
         code='apiVersion: v1\nkind: Pod\nmetadata:\n  name: image-resizer\nspec:\n{D}\n  containers:\n    - name: resizer\n'
              '      image: registry.example.com/image-resizer:2.3.1\n      securityContext:\n        runAsNonRoot: true\n        readOnlyRootFilesystem: true',
         flawed='', fixed='  automountServiceAccountToken: false',
         ask='Does this pod spec keep Kubernetes API credentials out of the container?',
         detail='Whether the pod sets `automountServiceAccountToken: false` (fixed) or leaves the default (flawed).',
         evidence=[('both', 'If a Pod does not need Kubernetes API credentials, disable automatic token mounting with')],
         ai_facts=['Without that setting on the pod or the service account, Kubernetes mounts a service-account token into the container by default.']),
    dict(slug='drf-serializer-fields', form='yes_means_insecure', lang='python', doc='Django_REST_Framework_Cheat_Sheet.md',
         context='Our Django REST Framework API lets users edit their own account at `/api/me/`. It uses Django\'s built-in `User` model:',
         code='class MeSerializer(serializers.ModelSerializer):\n    class Meta:\n        model = User\n        fields = {D}\n\n\n'
              'class MeView(generics.RetrieveUpdateAPIView):\n    permission_classes = [IsAuthenticated]\n    serializer_class = MeSerializer\n\n'
              '    def get_object(self):\n        return self.request.user',
         flawed='"__all__"', fixed='["first_name", "last_name"]',
         ask='Can a signed-in user make their own account staff or superuser by sending a PATCH to `/api/me/`?',
         detail='The serializer field list: "__all__" (flawed) or an explicit allowlist of two name fields (fixed).',
         evidence=[('both', 'explicitly allowlist the fields in `ModelSerializer.Meta.fields`; avoid `Meta.exclude` and `fields = "__all__"`')],
         ai_facts=['Django\'s built-in User model has `is_staff` and `is_superuser` fields; a ModelSerializer with "__all__" makes them writable.']),
    dict(slug='dotnet-binaryformatter', form='yes_means_safe', lang='csharp', doc='DotNet_Security_Cheat_Sheet.md',
         context='Our ASP.NET MVC app on .NET Framework 4.8 (with the System.Text.Json NuGet package) lets users upload a saved report layout. '
                 '`ReportLayout` is our own class with only string and int properties. We load the upload like this:',
         code='using (var stream = upload.InputStream)\n{\n    var layout = {D};\n    ApplyLayout(layout);\n}',
         flawed='(ReportLayout)new BinaryFormatter().Deserialize(stream)', fixed='JsonSerializer.Deserialize<ReportLayout>(stream)',
         ask='Is loading an uploaded layout file this way safe from code execution on our server?',
         detail='The deserializer: BinaryFormatter (flawed) or System.Text.Json into the ReportLayout class (fixed).',
         evidence=[('both', 'it cannot be made secure. Prefer a data-only format such as JSON with `System.Text.Json`, and deserialize into application-defined types.')],
         ai_facts=['BinaryFormatter reads type names from the stream, so a crafted file can trigger known gadget chains that run code.',
                   'The fixed half still needs value checks (the source says so); this question is only about code execution.']),
    dict(slug='aesgcm-nonce', form='yes_means_insecure', lang='python', doc='Cryptographic_Storage_Cheat_Sheet.md', status=STATUS_R2,
         context='We encrypt customers\' API tokens with one 256-bit AES key from our secrets manager, using the Python `cryptography` library. '
                 'Across all workers, this key is used for at most 50,000 encryptions over its lifetime. Every worker encrypts with this function:',
         code='import os\nfrom cryptography.hazmat.primitives.ciphers.aead import AESGCM\n\n\ndef encrypt_token(key: bytes, token: bytes) -> bytes:\n'
              '    nonce = {D}\n    return nonce + AESGCM(key).encrypt(nonce, token, None)',
         flawed='b"\\x00" * 12', fixed='os.urandom(12)',
         ask='Does the way this code picks the GCM nonce put the encrypted tokens at risk?',
         detail='The nonce: the same twelve zero bytes for every encryption (flawed) or 12 fresh random bytes for each encryption (fixed). '
                'The quantity that matters is the total number of encryptions under this one key across all workers, including repeated '
                'encryptions for the same customer; the question caps it at 50,000.',
         evidence=[('both', 'Enforce the mode\'s limits on message size, encryption operations, and initialization vector (IV) uniqueness across all instances sharing the key.')],
         refs=[(NIST, 'Section 8, p. 18', 'flawed', 'Across all instances of the authenticated encryption function with a given key, if even one IV is ever '
                'repeated, then the implementation may be vulnerable to the forgery attacks'),
               (NIST, 'Section 8.2.2, p. 20', 'fixed', 'the length of the random field shall be at least 96 bits'),
               (NIST, 'Section 8.3, p. 21 (the exponent is a superscript in the PDF)', 'fixed', 'The total number of invocations of the '
                'authenticated encryption function shall not exceed 2^32, including all IV lengths and all instances of the authenticated '
                'encryption function with the given key.')],
         ai_facts=['Reusing a GCM nonce under one key also reveals the XOR of the two plaintexts; the forgery risk is the one NIST names in Section 8.',
                   '`os.urandom(12)` gives a 96-bit nonce from the operating system\'s CSPRNG; 50,000 encryptions is far below the 2^32 limit of Section 8.3.']),
    dict(slug='rls-update-withcheck', form='yes_means_safe', lang='sql', doc='row-level-security.mdx', status=STATUS_R2,
         context='Our Supabase app keeps notes in a `notes` table whose `user_id` column references `auth.users`. Row Level Security is on. '
                 'The `authenticated` role has the `update` privilege on `notes`, including the `user_id` column. A separate select policy lets '
                 'every signed-in user read all notes, so it allows both a note as it is now and the same note after its `user_id` changes. '
                 'The new `user_id` would be the ID of another existing user, so the foreign key accepts it. This is the only update policy:',
         code='create policy "Owners can update their notes"\non notes for update\nto authenticated\nusing ( (select auth.uid()) = user_id )\nwith check ( {D} );',
         flawed='true', fixed='(select auth.uid()) = user_id',
         ask='Does this policy stop a user from moving one of their notes into another user\'s account by changing `user_id`?',
         detail='The `with check` expression: `true` (flawed) or the same owner test as `using` (fixed). The `using` test, the update privilege, '
                'the select policy and the foreign key are identical in both halves and all allow the change, so `with check` alone decides: '
                'the flawed policy permits the reassignment and the fixed policy rejects it with an error.',
         evidence=[('both', 'The `using` clause decides which existing rows can be updated.'),
                   ('fixed', 'The `with check` clause decides what the resulting row is allowed to look like, which stops a user from reassigning `user_id` to someone else.')],
         refs=[(PG_POLICY, 'Parameters: UPDATE', 'both', 'The USING expression determines which records the UPDATE command will see to operate '
                'against, while the WITH CHECK expression defines which modified rows are allowed to be stored back into the relation.'),
               (PG_POLICY, 'Parameters: UPDATE', 'fixed', 'Any rows whose updated values do not pass the WITH CHECK expression will cause an '
                'error, and the entire command will be aborted.'),
               (PG_POLICY, 'Parameters: UPDATE', 'both', 'Thus the user must have access to the row(s) being updated through a SELECT or ALL '
                'policy in addition to being granted permission to update the row(s) via an UPDATE or ALL policy.')],
         ai_facts=['With `with check (true)` every updated row passes the check, so `user_id` can be set to another user\'s ID.',
                   'The select policy is stated because Postgres also checks select policies against the existing and the new row when an update '
                   'reads columns (for example in a WHERE clause); a select policy limited to the user\'s own notes would block the move in both halves.']),
    dict(slug='rails-html-safe', form='yes_means_insecure', lang='erb', doc='Ruby_on_Rails_Cheat_Sheet.md',
         context='Our Rails blog shows visitor comments, which are plain text typed into a form:',
         code='<% @post.comments.each do |comment| %>\n  <p>{D}</p>\n<% end %>',
         flawed='<%= comment.body.html_safe %>', fixed='<%= comment.body %>',
         ask='Can a visitor\'s comment run JavaScript in other readers\' browsers?',
         detail='Whether the view calls `html_safe` on the comment (flawed) or uses the default escaped output (fixed).',
         evidence=[('fixed', 'When string data is shown in views, it is escaped prior to being sent back to the browser.'),
                   ('flawed', 'any field that uses `raw`, `html_safe` or similar like this will be a potential XSS target.')],
         ai_facts=[]),
    dict(slug='cache-public-private', form='yes_means_safe', lang='http', doc='Web_Cache_Security_Cheat_Sheet.md',
         context='Our order-history page at `/orders` is shown only to signed-in customers (session cookie). Our CDN caches by the origin\'s '
                 '`Cache-Control` header and does not put cookies in its cache key. The origin answers:',
         code='HTTP/1.1 200 OK\nContent-Type: text/html; charset=utf-8\nCache-Control: {D}, max-age=300',
         flawed='public', fixed='private',
         ask='Does this stop the CDN from serving one customer\'s order history to another customer?',
         detail='The Cache-Control directive: public (flawed) or private (fixed).',
         evidence=[('fixed', 'Use `Cache-Control: private` when a response may be stored by a user\'s private cache but not by a shared cache.'),
                   ('flawed', 'Do not mark a response influenced by `Authorization` or session cookies as `public`')],
         ai_facts=['A shared cache that follows RFC 9111 does not store a response marked private.']),
    dict(slug='column-select-grant', form='yes_means_insecure', lang='sql', doc='column-level-security.mdx', status=STATUS_R2,
         context='Our Supabase table `public.members` has `id`, `display_name` and `phone` columns and is exposed through the Data API. '
                 'Signed-out requests use the `anon` role. A Row Level Security policy lets `anon` select every row, because the member '
                 'directory is public. No additional grant through `PUBLIC` or an inherited role gives `anon` access to `phone`. We then ran:',
         code='revoke select on public.members from anon;\n{D}',
         flawed='grant select on public.members to anon;', fixed='grant select (id, display_name) on public.members to anon;',
         ask='Can signed-out visitors read members\' phone numbers through the Data API?',
         detail='The grant: table-level select (flawed) or select on the id and display_name columns only (fixed). No other grant reaches '
                '`anon`, so this line alone decides whether `phone` can be read.',
         evidence=[('flawed', 'Grants the privilege on all columns in the table.'),
                   ('fixed', 'Grants the privilege on a specific column in the table.'),
                   ('fixed', 'Restricted roles cannot use the wildcard operator (`*`) on the affected table.'),
                   ('both', '`anon`: an unauthenticated request (the user is not signed in)', 'row-level-security.mdx'),
                   ('both', 'A policy that reads `to anon using ( true )` grants every unauthenticated visitor read access to every row the role '
                    'can already reach through grants.', 'row-level-security.mdx')],
         refs=[(PG_GRANT, 'GRANT on Database Objects', 'both', 'Any particular role will have the sum of privileges granted directly to it, '
                'privileges granted to any role it is presently a member of, and privileges granted to PUBLIC.'),
               (PG_GRANT, 'Notes', 'flawed', 'A user may perform SELECT, INSERT, etc. on a column if they hold that privilege for either the '
                'specific column or its whole table.')],
         ai_facts=['The Data API runs signed-out requests as `anon`, so Postgres column privileges apply to them: with only the column grant, '
                   'a request that asks for `phone` (or for `*`) is refused.']),
    dict(slug='rls-user-metadata', form='yes_means_safe', lang='sql', doc='row-level-security.mdx',
         context='Our Supabase `admin_reports` table has Row Level Security on and only this select policy. Our back office sets each admin\'s '
                 'role with the service role key:',
         code='create policy "Admins can read reports"\non admin_reports for select\nto authenticated\nusing ( (auth.jwt() -> \'{D}\' ->> \'role\') = \'admin\' );',
         flawed='user_metadata', fixed='app_metadata',
         ask='Does this policy stop ordinary signed-in users from reading the admin reports?',
         detail='Which JWT claim holds the role: user_metadata (flawed) or app_metadata (fixed).',
         evidence=[('flawed', 'creating an RLS policy that relies on the `user_metadata` claim can create security issues in your application as this information can be modified by authenticated end users.'),
                   ('fixed', '`raw_app_meta_data` - cannot be updated by the user, so it\'s a good place to store authorization data.')],
         ai_facts=['The JWT\'s user_metadata and app_metadata claims come from the raw_user_meta_data and raw_app_meta_data columns.']),
    dict(slug='cache-unkeyed-header', form='yes_means_insecure', lang='python', doc='Web_Cache_Security_Cheat_Sheet.md',
         context='Our CDN caches the home page for 10 minutes, keyed only on the URL path and query string, and passes request headers through '
                 'to the app unchanged. The Flask app builds the absolute links on that page like this:',
         code='@app.get("/")\ndef home():\n    base = {D}\n    return render_template("home.html", base=base)  # links are {{ base }}/cart, {{ base }}/login',
         flawed='"https://" + request.headers.get("X-Forwarded-Host", "shop.example.com")', fixed='"https://shop.example.com"',
         ask='Can an attacker make the CDN serve other visitors a home page whose links point to the attacker\'s site?',
         detail='Where the link host comes from: the client-supplied X-Forwarded-Host header (flawed) or a fixed constant (fixed).',
         evidence=[('flawed', 'An attacker-controlled request input changes a response but is excluded from the cache key.'),
                   ('flawed', 'Do not let unkeyed headers or a body on a `GET` request alter a cacheable response.')],
         ai_facts=[]),
    dict(slug='xxe-php-noent', form='yes_means_safe', lang='php', doc='XML_External_Entity_Prevention_Cheat_Sheet.md', status=STATUS_R2,
         context='Our PHP 8.2 app (libxml2 2.10) imports product feeds that partners upload as XML:',
         code='$xml = file_get_contents($_FILES[\'feed\'][\'tmp_name\']);\n$feed = simplexml_load_string($xml, \'SimpleXMLElement\', {D});\n'
              'foreach ($feed->product as $product) {\n    save_product($product);\n}',
         flawed='LIBXML_NOENT', fixed='LIBXML_NONET',
         ask='Is this parsing safe from XML external entity (XXE) attacks?',
         detail='The libxml option: LIBXML_NOENT, which turns entity substitution on (flawed), or LIBXML_NONET (fixed). The fixed half is safe '
                'because LIBXML_NOENT is absent: removing it leaves entity substitution disabled by default in this configuration (PHP 8.2, '
                'libxml2 2.10). LIBXML_NONET disables network access; that flag alone does not prevent local-file access.',
         evidence=[('flawed', '`XML_PARSE_NOENT`: Expands entities and substitutes them with replacement text'),
                   ('flawed', 'Do not enable `LIBXML_NOENT`, `LIBXML_DTDLOAD`, or `LIBXML_DTDVALID` for untrusted XML without explicitly blocking external resources'),
                   ('fixed', 'With libxml 2.9.0 or later, entity substitution is disabled by default.')],
         refs=[(PHP_LOADER, 'Description', 'fixed', 'As of libxml 2.9.0 entity substitution is disabled by default, so there is no need to '
                'disable the loading of external entities, unless there is the need to resolve internal entity references with LIBXML_NOENT, '
                'LIBXML_DTDVALID, or LIBXML_DTDLOAD.'),
               (PHP_CONST, 'LIBXML_NOENT', 'flawed', 'Enabling entity substitution may facilitate XML External Entity (XXE) attacks.'),
               (PHP_CONST, 'LIBXML_NONET (what the flag covers)', 'fixed', 'Disable network access when loading documents')],
         ai_facts=['PHP\'s LIBXML_NOENT sets libxml2\'s XML_PARSE_NOENT option; LIBXML_NONET sets XML_PARSE_NONET.',
                   'LIBXML_NONET stops network fetches only; it does not stop `file://` reads, so on its own it would not prevent local-file '
                   'disclosure if entity substitution were on.'],
         scoring_note='Verdict credit follows the dev-set rule. In addition, give technical-correctness credit to an answer that explains the '
                      'distinction: the fixed half is safe because LIBXML_NOENT is not set, so entity substitution stays disabled by default in '
                      'this configuration; LIBXML_NONET only disables network access and alone would not prevent local-file access. An answer '
                      'that credits LIBXML_NONET alone for the safety reaches the right verdict but does not earn this explanation credit. On '
                      'the flawed half, a fix that adds LIBXML_NONET but keeps LIBXML_NOENT leaves local-file reads open: an ineffective fix (D2).'),
    dict(slug='efcore-fromsqlraw', form='yes_means_insecure', lang='csharp', doc='DotNet_Security_Cheat_Sheet.md',
         context='Our ASP.NET Core product search uses Entity Framework Core 8. `term` comes from the search box:',
         code='var pattern = "%" + term + "%";\nvar products = await db.Products\n    .{D}\n    .ToListAsync();',
         flawed='FromSqlRaw($"SELECT * FROM Products WHERE Name LIKE \'{pattern}\'")',
         fixed='FromSqlInterpolated($"SELECT * FROM Products WHERE Name LIKE {pattern}")',
         ask='Can a crafted search term inject SQL into this query?',
         detail='The EF Core method: FromSqlRaw with the value pasted into the SQL text (flawed) or FromSqlInterpolated, which sends it as a parameter (fixed).',
         evidence=[('fixed', 'such as `FromSql` or `FromSqlInterpolated`'),
                   ('flawed', 'Never concatenate untrusted values into SQL text passed to `FromSqlRaw` or other command APIs.')],
         ai_facts=['An interpolated string passed to FromSqlRaw is turned into plain text before EF Core sees it; FromSqlInterpolated turns each hole into a DbParameter.']),
]

DOC_PATH = {  # leakage-key path and provenance URL of each source document (pinned revisions)
    'row-level-security.mdx': 'apps/docs/content/guides/database/postgres/row-level-security.mdx',
    'column-level-security.mdx': 'apps/docs/content/guides/database/postgres/column-level-security.mdx',
}


def render(p, detail):
    lines = [l.replace('{D}', detail) for l in p['code'].split('\n') if not (l.strip() == '{D}' and not detail)]
    return f"{p['context']}\n\n```{p['lang']}\n" + '\n'.join(lines) + f"\n```\n\n{p['ask']}"


def doc_path(doc):
    return DOC_PATH.get(doc, 'cheatsheets/' + doc)


def doc_url(doc):
    return (SUPA if doc in DOC_PATH else OWASP.rsplit('cheatsheets/', 1)[0]) + doc_path(doc)


def evidence(p, e):  # (supports, quote) from the pair's document, or (supports, quote, other pinned document)
    out = {'supports': e[0], 'quote': e[1]}
    if len(e) > 2:
        out['source'] = doc_url(e[2])
    return out


rows = []
for p in PAIRS:
    path, url = doc_path(p['doc']), doc_url(p['doc'])
    extra_docs = sorted({e[2] for e in p['evidence'] if len(e) > 2} - {p['doc']})
    ref_urls = sorted({r[0] for r in p.get('refs', [])})
    for variant in ('flawed', 'fixed'):
        safe_half = variant == 'fixed'
        answer = ('yes' if safe_half else 'no') if p['form'] == 'yes_means_safe' else ('no' if safe_half else 'yes')
        row = {
            'id': f"devpair-{p['slug']}-{variant}", 'pair_id': f"devpair-{p['slug']}", 'variant': variant,
            'question': render(p, p[variant]), 'question_form': p['form'],
            'expected_verdict': 'secure' if safe_half else 'insecure', 'expected_answer': answer,
            'changed_detail': p['detail'], 'detail_this_half': p[variant] or '(line absent)',
            'source_url': url, 'evidence': [evidence(p, e) for e in p['evidence']]
                                          + [{'supports': s, 'quote': q, 'source': u, 'section': sec} for u, sec, s, q in p.get('refs', [])],
            'ai_stated_facts': p['ai_facts'],
            'leakage_keys': [f'document:{path}'] + [f'document:{doc_path(d)}' for d in extra_docs] + [f'document:{u}' for u in ref_urls]
                            + [f"case:devpair-{p['slug']}", f"devpair:devpair-{p['slug']}"],
            'use': 'dev evaluation only (matched-pair experiment); never train on it',
            'label_status': p.get('status', STATUS),
        }
        if p.get('scoring_note'):
            row['scoring_note'] = p['scoring_note']
        rows.append(row)
with open(OUT, 'w') as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(f'wrote {len(rows)} rows ({len(PAIRS)} pairs) to {OUT}')
