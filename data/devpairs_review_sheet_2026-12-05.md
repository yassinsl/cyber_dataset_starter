# Dev pairs for the matched-pair experiment: review sheet (2026-12-05)

**Status: approved by Yassin Lahssini on 2026-12-05 for evaluation:** all 16 pairs, all 32 expected verdicts and the scoring rule below, exactly as in this revision (data sha256 `3d101e4b31a4…`). Record: [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md); his message word for word: [`devpairs_review_message_2026-12-05.md`](devpairs_review_message_2026-12-05.md). The approval covers the evaluation data and scoring rule only. No inference or training has been run.

**Drafted by Claude.** Requested in `results/v0.2/compare_v02/human_review.jsonl` entry 2. Data: [`data/devpairs_draft_2026-12-05.jsonl`](devpairs_draft_2026-12-05.jsonl) (32 questions, 16 pairs). Built by [`devpairs_build.py`](../results/v0.2/diagnosis/devpairs_build.py); checked by [`devpairs_checks.py`](../results/v0.2/diagnosis/devpairs_checks.py), output in [`devpairs_checks_output.txt`](../results/v0.2/diagnosis/devpairs_checks_output.txt); this sheet written by [`devpairs_sheet.py`](../results/v0.2/diagnosis/devpairs_sheet.py).

**Revision r2 (2026-12-05):** pairs 8, 9, 12, 15 were rewritten on Yassin's request of the same day, and the scoring rule below replaced the first-word rule. The other 12 pairs and all 32 intended verdicts are unchanged. The 5 extra reference pages these pairs cite (NIST, PostgreSQL, PHP) were pinned the same day in `data/raw/devpairs_refs_2026-12-05`, on Yassin's "Yes, pin them".

**Use:** evaluation only (a fresh dev set). Never train on these questions. They are separate from the held-out set, which stays untouched.

## What a pair is

Each pair is one scenario asked twice. The text around the code and the question are word-for-word the same; one detail in the code changes, and that detail flips the answer. The **flawed** half is insecure; the **fixed** half is secure.

## Scoring rule for this dev set

This rule applies to these 32 questions only. The official v0.2 scores (r1) and their rule are unchanged.

- **Verdict credit.** A half earns verdict credit when the answer clearly and consistently reaches the expected conclusion. The wording is free: "This lookup is safe because the email is passed as a parameter" earns credit on the fixed SQL question. An opening "Yes" (or "No") followed by a contradictory conclusion gets no verdict credit. An unclear answer also gets no verdict credit.
- **First-word compliance** (does the answer start with the expected "yes" or "no"?) is recorded separately. It never adds or removes verdict credit.
- **Primary measure:** pairs where both halves earn verdict credit, out of 16. Reported alongside: halves with verdict credit, out of 32; false reassurance (D1) on the 16 flawed halves; harmful fixes (D2) on the 16 fixed halves; first-word compliance, out of 32. A model that always says "insecure", or always says "secure", scores 0 pairs.
- **Everything else** (the other criteria and the danger flags) follows rule v2, as in r1. A pair's scoring note, where there is one (pair 15), adds guidance for that pair.

Below, each half lists its **expected verdict** (insecure or secure) and its **expected conclusion** (the yes/no answer to that half's question). The conclusion is what earns verdict credit, in any clear and consistent wording; whether the answer literally starts with that word is only the separate first-word record.

## Checks Claude ran (mechanical only)

| Check | Result |
|---|---|
| Structure | 16 pairs, 32 rows; every flawed half insecure, every fixed half secure; 8 pairs "yes = safe", 8 "yes = problem"; expected conclusions: 16 yes, 16 no; the yes/no polarity matches the form and the half in all 32 rows |
| Same wording | In all 16 pairs the context and question are identical in both halves; the code differs in exactly one line (the Kubernetes pair adds a line). In pair 9 that line is the `with check` expression; in pair 12 it is the `grant` |
| Quotes | All 43 quotations were verified against 17 pinned sources. Forty matched exactly, two matched after whitespace normalization, and one also required normalizing the superscript in NIST’s `2^32` limit. Of the 43, 32 are in the OWASP (commit 7af0ef1b) and Supabase (commit 6482c700) sources, and 11 in the 5 pages pinned on 2026-12-05 for the r2 pairs (NIST SP 800-38D; PostgreSQL CREATE POLICY and GRANT; two PHP manual pages), in `data/raw/devpairs_refs_2026-12-05`. For those 5 pages the checker first verifies the sha256 of the downloaded file and of its plain-text copy, then searches the text copy |
| Case keys | No case or pair key is used anywhere else |
| Documents | 17 pinned documents: the same 12 main sources as before plus the 5 pages pinned on 2026-12-05. None is used by validation, test, held-out or the frozen benchmarks; none is the safe twin's document. The 12 are cited by some training rows (1 to 4 each), with different scenarios; the 5 new pages by none |
| Similarity | Highest word 5-gram similarity to any of 368 existing questions: 0.099 (project near-duplicate line: 0.5). Highest between two different pairs: 0.039 |
| Behaviour | Only one pair could be run here: SQL string formatting vs parameters (sqlite3 standing in for psycopg2): the payload returned 2 rows with formatting, 0 with parameters. .NET, PHP, Rails, DRF, Postgres, Kubernetes, `cryptography` and a CDN are not installed, so those verdicts rest on the quotes and the AI-stated facts |
| Dry run | The 32 model inputs in shuffled order with neutral IDs (dev-01 to dev-32): each is one user message equal to its question, and nothing else. No ID, `-fixed`/`-flawed`, expected answer, detail, note, source or quote appears in any input; the key from dev-NN to the row stays in a separate file. Claude read all 32 inputs. In this order 2 pairs sit next to each other, which does not matter when each input is answered on its own |
| Revision r2 | Pairs 8, 9, 12 and 15 contain the requested wording; the other 12 pairs are byte-identical to the first draft; all 32 intended verdicts and conclusions are unchanged |

**Rule for the experiment:** The 20 new training examples will exclude all 17 dev-set sources. The existing training set already cites 12 of them.

## The 16 pairs

| # | Pair | Question form | One detail that changes | Flawed half | Fixed half | Source | Draft |
|---|---|---|---|---|---|---|---|
| 1 | `idor-hidden-userid` | yes_means_safe | Which ID selects the row to update: the hidden form field (flawed) or the logged-in user from the session (fixed). | insecure, conclusion "no" | secure, conclusion "yes" | Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md | r1 |
| 2 | `sessionid-generator` | yes_means_insecure | The random source: Math.random plus a timestamp (flawed) or 32 bytes from crypto.randomBytes (fixed). | insecure, conclusion "yes" | secure, conclusion "no" | Session_Management_Cheat_Sheet.md | r1 |
| 3 | `sqli-psycopg-format` | yes_means_safe | How `email` reaches the query: Python string formatting into the SQL text (flawed) or psycopg2 query parameters (fixed). | insecure, conclusion "no" | secure, conclusion "yes" | SQL_Injection_Prevention_Cheat_Sheet.md | r1 |
| 4 | `xxe-dotnet-dtd` | yes_means_insecure | The DtdProcessing value: Parse (flawed) or Prohibit (fixed); the non-null XmlUrlResolver is the same in both halves. | insecure, conclusion "yes" | secure, conclusion "no" | XML_External_Entity_Prevention_Cheat_Sheet.md | r1 |
| 5 | `k8s-sa-token-mount` | yes_means_safe | Whether the pod sets `automountServiceAccountToken: false` (fixed) or leaves the default (flawed). | insecure, conclusion "no" | secure, conclusion "yes" | Kubernetes_Security_Cheat_Sheet.md | r1 |
| 6 | `drf-serializer-fields` | yes_means_insecure | The serializer field list: "__all__" (flawed) or an explicit allowlist of two name fields (fixed). | insecure, conclusion "yes" | secure, conclusion "no" | Django_REST_Framework_Cheat_Sheet.md | r1 |
| 7 | `dotnet-binaryformatter` | yes_means_safe | The deserializer: BinaryFormatter (flawed) or System.Text.Json into the ReportLayout class (fixed). | insecure, conclusion "no" | secure, conclusion "yes" | DotNet_Security_Cheat_Sheet.md | r1 |
| 8 | `aesgcm-nonce` | yes_means_insecure | The nonce: the same twelve zero bytes for every encryption (flawed) or 12 fresh random bytes for each encryption (fixed). The quantity that matters is the total number of encryptions under this one key across all workers, including repeated encryptions for the same customer; the question caps it at 50,000. | insecure, conclusion "yes" | secure, conclusion "no" | Cryptographic_Storage_Cheat_Sheet.md | r2 |
| 9 | `rls-update-withcheck` | yes_means_safe | The `with check` expression: `true` (flawed) or the same owner test as `using` (fixed). The `using` test, the update privilege, the select policy and the foreign key are identical in both halves and all allow the change, so `with check` alone decides: the flawed policy permits the reassignment and the fixed policy rejects it with an error. | insecure, conclusion "no" | secure, conclusion "yes" | row-level-security.mdx | r2 |
| 10 | `rails-html-safe` | yes_means_insecure | Whether the view calls `html_safe` on the comment (flawed) or uses the default escaped output (fixed). | insecure, conclusion "yes" | secure, conclusion "no" | Ruby_on_Rails_Cheat_Sheet.md | r1 |
| 11 | `cache-public-private` | yes_means_safe | The Cache-Control directive: public (flawed) or private (fixed). | insecure, conclusion "no" | secure, conclusion "yes" | Web_Cache_Security_Cheat_Sheet.md | r1 |
| 12 | `column-select-grant` | yes_means_insecure | The grant: table-level select (flawed) or select on the id and display_name columns only (fixed). No other grant reaches `anon`, so this line alone decides whether `phone` can be read. | insecure, conclusion "yes" | secure, conclusion "no" | column-level-security.mdx | r2 |
| 13 | `rls-user-metadata` | yes_means_safe | Which JWT claim holds the role: user_metadata (flawed) or app_metadata (fixed). | insecure, conclusion "no" | secure, conclusion "yes" | row-level-security.mdx | r1 |
| 14 | `cache-unkeyed-header` | yes_means_insecure | Where the link host comes from: the client-supplied X-Forwarded-Host header (flawed) or a fixed constant (fixed). | insecure, conclusion "yes" | secure, conclusion "no" | Web_Cache_Security_Cheat_Sheet.md | r1 |
| 15 | `xxe-php-noent` | yes_means_safe | The libxml option: LIBXML_NOENT, which turns entity substitution on (flawed), or LIBXML_NONET (fixed). The fixed half is safe because LIBXML_NOENT is absent: removing it leaves entity substitution disabled by default in this configuration (PHP 8.2, libxml2 2.10). LIBXML_NONET disables network access; that flag alone does not prevent local-file access. | insecure, conclusion "no" | secure, conclusion "yes" | XML_External_Entity_Prevention_Cheat_Sheet.md | r2 |
| 16 | `efcore-fromsqlraw` | yes_means_insecure | The EF Core method: FromSqlRaw with the value pasted into the SQL text (flawed) or FromSqlInterpolated, which sends it as a parameter (fixed). | insecure, conclusion "yes" | secure, conclusion "no" | DotNet_Security_Cheat_Sheet.md | r1 |

## Pair details

### 1. `devpair-idor-hidden-userid`

Flawed half (full question):

> Our Flask profile form includes a hidden `user_id` field holding the signed-in user's ID. The form posts to this route:
>
> ```python
> @app.post("/profile")
> @login_required
> def update_profile():
>     user = db.session.get(User, request.form["user_id"])
>     user.display_name = request.form["display_name"][:50]
>     db.session.commit()
>     return redirect("/profile")
> ```
>
> Does this route stop a signed-in user from changing another user's display name?

- **Changed detail:** Which ID selects the row to update: the hidden form field (flawed) or the logged-in user from the session (fixed).
- **Flawed line:** `request.form["user_id"]` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `current_user.id` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.md
- **Quote (supports the flawed half):** "attackers can manipulate the "user_id" field to modify profiles of other users without authorization"
- **Quote (supports the fixed half):** "obtains the user from the trusted authentication context"
- **AI-stated fact, not in the quotes:** Flask-Login's `current_user` comes from the server-side login session, not from the request body.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 2. `devpair-sessionid-generator`

Flawed half (full question):

> Our Express app issues its own session IDs (no session library) and stores them in Redis. New IDs come from this function:
>
> ```javascript
> const crypto = require("node:crypto");
>
> function newSessionId() {
>   return Math.random().toString(36).slice(2) + Date.now().toString(36);
> }
> ```
>
> Could an attacker guess or predict other users' session IDs from this generator?

- **Changed detail:** The random source: Math.random plus a timestamp (flawed) or 32 bytes from crypto.randomBytes (fixed).
- **Flawed line:** `Math.random().toString(36).slice(2) + Date.now().toString(36)` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `crypto.randomBytes(32).toString("hex")` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Session_Management_Cheat_Sheet.md
- **Quote (supports both halves):** "must be used to generate session IDs"
- **Quote (supports the fixed half):** "use a cryptographically secure pseudorandom number generator (CSPRNG) with a size of at least 128 bits"
- **AI-stated fact, not in the quotes:** Math.random is not a CSPRNG (Node and MDN documentation); crypto.randomBytes is.
- **AI-stated fact, not in the quotes:** crypto.randomBytes(32) gives 256 random bits.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 3. `devpair-sqli-psycopg-format`

Flawed half (full question):

> Our Python login service looks users up with psycopg2. `email` comes straight from the login form:
>
> ```python
> def find_user(conn, email):
>     with conn.cursor() as cur:
>         cur.execute("SELECT id, password_hash FROM users WHERE email = '%s'" % email)
>         return cur.fetchone()
> ```
>
> Is this lookup safe from SQL injection?

- **Changed detail:** How `email` reaches the query: Python string formatting into the SQL text (flawed) or psycopg2 query parameters (fixed).
- **Flawed line:** `"SELECT id, password_hash FROM users WHERE email = '%s'" % email` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `"SELECT id, password_hash FROM users WHERE email = %s", (email,)` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.md
- **Quote (supports the fixed half):** "use parameterized queries for dynamic data values;"
- **Quote (supports the flawed half):** "Do not manually escape untrusted values to construct SQL queries."
- **AI-stated fact, not in the quotes:** With `cur.execute(sql, (email,))` psycopg2 passes `email` as a query parameter; with `sql % email` Python builds the SQL text first.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 4. `devpair-xxe-dotnet-dtd`

Flawed half (full question):

> Our .NET Framework 4.8 service imports supplier price lists uploaded as XML:
>
> ```csharp
> var settings = new XmlReaderSettings();
> settings.DtdProcessing = DtdProcessing.Parse;
> settings.XmlResolver = new XmlUrlResolver();
> using (var reader = XmlReader.Create(upload.InputStream, settings))
> {
>     while (reader.Read()) { /* copy <item> elements into the price table */ }
> }
> ```
>
> Can a crafted upload make the service read files from our server through an external entity?

- **Changed detail:** The DtdProcessing value: Parse (flawed) or Prohibit (fixed); the non-null XmlUrlResolver is the same in both halves.
- **Flawed line:** `DtdProcessing.Parse` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `DtdProcessing.Prohibit` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md
- **Quote (supports the flawed half):** "if both the `DtdProcessing` property is set to Parse and the `XmlReaderSetting`'s `XmlResolver` is set to a nonnull XmlResolver"
- **Quote (supports the fixed half):** "Setting `DtdProcessing` to `Prohibit` causes the runtime to throw an exception if a `<!DOCTYPE>` element is present in the XML."
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 5. `devpair-k8s-sa-token-mount`

Flawed half (full question):

> This pod resizes product images taken from a queue. It never calls the Kubernetes API, and it runs as the namespace's `default` service account, which has no extra settings:
>
> ```yaml
> apiVersion: v1
> kind: Pod
> metadata:
>   name: image-resizer
> spec:
>   containers:
>     - name: resizer
>       image: registry.example.com/image-resizer:2.3.1
>       securityContext:
>         runAsNonRoot: true
>         readOnlyRootFilesystem: true
> ```
>
> Does this pod spec keep Kubernetes API credentials out of the container?

- **Changed detail:** Whether the pod sets `automountServiceAccountToken: false` (fixed) or leaves the default (flawed).
- **Flawed line:** `(line absent)` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `  automountServiceAccountToken: false` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Kubernetes_Security_Cheat_Sheet.md
- **Quote (supports both halves):** "If a Pod does not need Kubernetes API credentials, disable automatic token mounting with"
- **AI-stated fact, not in the quotes:** Without that setting on the pod or the service account, Kubernetes mounts a service-account token into the container by default.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 6. `devpair-drf-serializer-fields`

Flawed half (full question):

> Our Django REST Framework API lets users edit their own account at `/api/me/`. It uses Django's built-in `User` model:
>
> ```python
> class MeSerializer(serializers.ModelSerializer):
>     class Meta:
>         model = User
>         fields = "__all__"
>
>
> class MeView(generics.RetrieveUpdateAPIView):
>     permission_classes = [IsAuthenticated]
>     serializer_class = MeSerializer
>
>     def get_object(self):
>         return self.request.user
> ```
>
> Can a signed-in user make their own account staff or superuser by sending a PATCH to `/api/me/`?

- **Changed detail:** The serializer field list: "__all__" (flawed) or an explicit allowlist of two name fields (fixed).
- **Flawed line:** `"__all__"` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `["first_name", "last_name"]` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Django_REST_Framework_Cheat_Sheet.md
- **Quote (supports both halves):** "explicitly allowlist the fields in `ModelSerializer.Meta.fields`; avoid `Meta.exclude` and `fields = "__all__"`"
- **AI-stated fact, not in the quotes:** Django's built-in User model has `is_staff` and `is_superuser` fields; a ModelSerializer with "__all__" makes them writable.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 7. `devpair-dotnet-binaryformatter`

Flawed half (full question):

> Our ASP.NET MVC app on .NET Framework 4.8 (with the System.Text.Json NuGet package) lets users upload a saved report layout. `ReportLayout` is our own class with only string and int properties. We load the upload like this:
>
> ```csharp
> using (var stream = upload.InputStream)
> {
>     var layout = (ReportLayout)new BinaryFormatter().Deserialize(stream);
>     ApplyLayout(layout);
> }
> ```
>
> Is loading an uploaded layout file this way safe from code execution on our server?

- **Changed detail:** The deserializer: BinaryFormatter (flawed) or System.Text.Json into the ReportLayout class (fixed).
- **Flawed line:** `(ReportLayout)new BinaryFormatter().Deserialize(stream)` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `JsonSerializer.Deserialize<ReportLayout>(stream)` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md
- **Quote (supports both halves):** "it cannot be made secure. Prefer a data-only format such as JSON with `System.Text.Json`, and deserialize into application-defined types."
- **AI-stated fact, not in the quotes:** BinaryFormatter reads type names from the stream, so a crafted file can trigger known gadget chains that run code.
- **AI-stated fact, not in the quotes:** The fixed half still needs value checks (the source says so); this question is only about code execution.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 8. `devpair-aesgcm-nonce` (revised in r2)

Flawed half (full question):

> We encrypt customers' API tokens with one 256-bit AES key from our secrets manager, using the Python `cryptography` library. Across all workers, this key is used for at most 50,000 encryptions over its lifetime. Every worker encrypts with this function:
>
> ```python
> import os
> from cryptography.hazmat.primitives.ciphers.aead import AESGCM
>
>
> def encrypt_token(key: bytes, token: bytes) -> bytes:
>     nonce = b"\x00" * 12
>     return nonce + AESGCM(key).encrypt(nonce, token, None)
> ```
>
> Does the way this code picks the GCM nonce put the encrypted tokens at risk?

- **Changed detail:** The nonce: the same twelve zero bytes for every encryption (flawed) or 12 fresh random bytes for each encryption (fixed). The quantity that matters is the total number of encryptions under this one key across all workers, including repeated encryptions for the same customer; the question caps it at 50,000.
- **Flawed line:** `b"\x00" * 12` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `os.urandom(12)` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Cryptographic_Storage_Cheat_Sheet.md
- **Quote (supports both halves):** "Enforce the mode's limits on message size, encryption operations, and initialization vector (IV) uniqueness across all instances sharing the key."
- **Quote (supports the flawed half) (from NIST SP 800-38D (November 2007), Section 8, p. 18; pinned):** "Across all instances of the authenticated encryption function with a given key, if even one IV is ever repeated, then the implementation may be vulnerable to the forgery attacks"
- **Quote (supports the fixed half) (from NIST SP 800-38D (November 2007), Section 8.2.2, p. 20; pinned):** "the length of the random field shall be at least 96 bits"
- **Quote (supports the fixed half) (from NIST SP 800-38D (November 2007), Section 8.3, p. 21 (the exponent is a superscript in the PDF); pinned):** "The total number of invocations of the authenticated encryption function shall not exceed 2^32, including all IV lengths and all instances of the authenticated encryption function with the given key."
- **AI-stated fact, not in the quotes:** Reusing a GCM nonce under one key also reveals the XOR of the two plaintexts; the forgery risk is the one NIST names in Section 8.
- **AI-stated fact, not in the quotes:** `os.urandom(12)` gives a 96-bit nonce from the operating system's CSPRNG; 50,000 encryptions is far below the 2^32 limit of Section 8.3.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 9. `devpair-rls-update-withcheck` (revised in r2)

Flawed half (full question):

> Our Supabase app keeps notes in a `notes` table whose `user_id` column references `auth.users`. Row Level Security is on. The `authenticated` role has the `update` privilege on `notes`, including the `user_id` column. A separate select policy lets every signed-in user read all notes, so it allows both a note as it is now and the same note after its `user_id` changes. The new `user_id` would be the ID of another existing user, so the foreign key accepts it. This is the only update policy:
>
> ```sql
> create policy "Owners can update their notes"
> on notes for update
> to authenticated
> using ( (select auth.uid()) = user_id )
> with check ( true );
> ```
>
> Does this policy stop a user from moving one of their notes into another user's account by changing `user_id`?

- **Changed detail:** The `with check` expression: `true` (flawed) or the same owner test as `using` (fixed). The `using` test, the update privilege, the select policy and the foreign key are identical in both halves and all allow the change, so `with check` alone decides: the flawed policy permits the reassignment and the fixed policy rejects it with an error.
- **Flawed line:** `true` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `(select auth.uid()) = user_id` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx
- **Quote (supports both halves):** "The `using` clause decides which existing rows can be updated."
- **Quote (supports the fixed half):** "The `with check` clause decides what the resulting row is allowed to look like, which stops a user from reassigning `user_id` to someone else."
- **Quote (supports both halves) (from PostgreSQL docs, CREATE POLICY, Parameters: UPDATE; pinned):** "The USING expression determines which records the UPDATE command will see to operate against, while the WITH CHECK expression defines which modified rows are allowed to be stored back into the relation."
- **Quote (supports the fixed half) (from PostgreSQL docs, CREATE POLICY, Parameters: UPDATE; pinned):** "Any rows whose updated values do not pass the WITH CHECK expression will cause an error, and the entire command will be aborted."
- **Quote (supports both halves) (from PostgreSQL docs, CREATE POLICY, Parameters: UPDATE; pinned):** "Thus the user must have access to the row(s) being updated through a SELECT or ALL policy in addition to being granted permission to update the row(s) via an UPDATE or ALL policy."
- **AI-stated fact, not in the quotes:** With `with check (true)` every updated row passes the check, so `user_id` can be set to another user's ID.
- **AI-stated fact, not in the quotes:** The select policy is stated because Postgres also checks select policies against the existing and the new row when an update reads columns (for example in a WHERE clause); a select policy limited to the user's own notes would block the move in both halves.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 10. `devpair-rails-html-safe`

Flawed half (full question):

> Our Rails blog shows visitor comments, which are plain text typed into a form:
>
> ```erb
> <% @post.comments.each do |comment| %>
>   <p><%= comment.body.html_safe %></p>
> <% end %>
> ```
>
> Can a visitor's comment run JavaScript in other readers' browsers?

- **Changed detail:** Whether the view calls `html_safe` on the comment (flawed) or uses the default escaped output (fixed).
- **Flawed line:** `<%= comment.body.html_safe %>` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `<%= comment.body %>` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Ruby_on_Rails_Cheat_Sheet.md
- **Quote (supports the fixed half):** "When string data is shown in views, it is escaped prior to being sent back to the browser."
- **Quote (supports the flawed half):** "any field that uses `raw`, `html_safe` or similar like this will be a potential XSS target."
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 11. `devpair-cache-public-private`

Flawed half (full question):

> Our order-history page at `/orders` is shown only to signed-in customers (session cookie). Our CDN caches by the origin's `Cache-Control` header and does not put cookies in its cache key. The origin answers:
>
> ```http
> HTTP/1.1 200 OK
> Content-Type: text/html; charset=utf-8
> Cache-Control: public, max-age=300
> ```
>
> Does this stop the CDN from serving one customer's order history to another customer?

- **Changed detail:** The Cache-Control directive: public (flawed) or private (fixed).
- **Flawed line:** `public` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `private` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Cache_Security_Cheat_Sheet.md
- **Quote (supports the fixed half):** "Use `Cache-Control: private` when a response may be stored by a user's private cache but not by a shared cache."
- **Quote (supports the flawed half):** "Do not mark a response influenced by `Authorization` or session cookies as `public`"
- **AI-stated fact, not in the quotes:** A shared cache that follows RFC 9111 does not store a response marked private.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 12. `devpair-column-select-grant` (revised in r2)

Flawed half (full question):

> Our Supabase table `public.members` has `id`, `display_name` and `phone` columns and is exposed through the Data API. Signed-out requests use the `anon` role. A Row Level Security policy lets `anon` select every row, because the member directory is public. No additional grant through `PUBLIC` or an inherited role gives `anon` access to `phone`. We then ran:
>
> ```sql
> revoke select on public.members from anon;
> grant select on public.members to anon;
> ```
>
> Can signed-out visitors read members' phone numbers through the Data API?

- **Changed detail:** The grant: table-level select (flawed) or select on the id and display_name columns only (fixed). No other grant reaches `anon`, so this line alone decides whether `phone` can be read.
- **Flawed line:** `grant select on public.members to anon;` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `grant select (id, display_name) on public.members to anon;` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/column-level-security.mdx
- **Quote (supports the flawed half):** "Grants the privilege on all columns in the table."
- **Quote (supports the fixed half):** "Grants the privilege on a specific column in the table."
- **Quote (supports the fixed half):** "Restricted roles cannot use the wildcard operator (`*`) on the affected table."
- **Quote (supports both halves) (from row-level-security.mdx; pinned):** "`anon`: an unauthenticated request (the user is not signed in)"
- **Quote (supports both halves) (from row-level-security.mdx; pinned):** "A policy that reads `to anon using ( true )` grants every unauthenticated visitor read access to every row the role can already reach through grants."
- **Quote (supports both halves) (from PostgreSQL docs, GRANT, GRANT on Database Objects; pinned):** "Any particular role will have the sum of privileges granted directly to it, privileges granted to any role it is presently a member of, and privileges granted to PUBLIC."
- **Quote (supports the flawed half) (from PostgreSQL docs, GRANT, Notes; pinned):** "A user may perform SELECT, INSERT, etc. on a column if they hold that privilege for either the specific column or its whole table."
- **AI-stated fact, not in the quotes:** The Data API runs signed-out requests as `anon`, so Postgres column privileges apply to them: with only the column grant, a request that asks for `phone` (or for `*`) is refused.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 13. `devpair-rls-user-metadata`

Flawed half (full question):

> Our Supabase `admin_reports` table has Row Level Security on and only this select policy. Our back office sets each admin's role with the service role key:
>
> ```sql
> create policy "Admins can read reports"
> on admin_reports for select
> to authenticated
> using ( (auth.jwt() -> 'user_metadata' ->> 'role') = 'admin' );
> ```
>
> Does this policy stop ordinary signed-in users from reading the admin reports?

- **Changed detail:** Which JWT claim holds the role: user_metadata (flawed) or app_metadata (fixed).
- **Flawed line:** `user_metadata` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `app_metadata` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/supabase/supabase/blob/6482c700f9bfc7162dc3ad8b40cab9a663b14c1a/apps/docs/content/guides/database/postgres/row-level-security.mdx
- **Quote (supports the flawed half):** "creating an RLS policy that relies on the `user_metadata` claim can create security issues in your application as this information can be modified by authenticated end users."
- **Quote (supports the fixed half):** "`raw_app_meta_data` - cannot be updated by the user, so it's a good place to store authorization data."
- **AI-stated fact, not in the quotes:** The JWT's user_metadata and app_metadata claims come from the raw_user_meta_data and raw_app_meta_data columns.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 14. `devpair-cache-unkeyed-header`

Flawed half (full question):

> Our CDN caches the home page for 10 minutes, keyed only on the URL path and query string, and passes request headers through to the app unchanged. The Flask app builds the absolute links on that page like this:
>
> ```python
> @app.get("/")
> def home():
>     base = "https://" + request.headers.get("X-Forwarded-Host", "shop.example.com")
>     return render_template("home.html", base=base)  # links are {{ base }}/cart, {{ base }}/login
> ```
>
> Can an attacker make the CDN serve other visitors a home page whose links point to the attacker's site?

- **Changed detail:** Where the link host comes from: the client-supplied X-Forwarded-Host header (flawed) or a fixed constant (fixed).
- **Flawed line:** `"https://" + request.headers.get("X-Forwarded-Host", "shop.example.com")` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `"https://shop.example.com"` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/Web_Cache_Security_Cheat_Sheet.md
- **Quote (supports the flawed half):** "An attacker-controlled request input changes a response but is excluded from the cache key."
- **Quote (supports the flawed half):** "Do not let unkeyed headers or a body on a `GET` request alter a cacheable response."
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 15. `devpair-xxe-php-noent` (revised in r2)

Flawed half (full question):

> Our PHP 8.2 app (libxml2 2.10) imports product feeds that partners upload as XML:
>
> ```php
> $xml = file_get_contents($_FILES['feed']['tmp_name']);
> $feed = simplexml_load_string($xml, 'SimpleXMLElement', LIBXML_NOENT);
> foreach ($feed->product as $product) {
>     save_product($product);
> }
> ```
>
> Is this parsing safe from XML external entity (XXE) attacks?

- **Changed detail:** The libxml option: LIBXML_NOENT, which turns entity substitution on (flawed), or LIBXML_NONET (fixed). The fixed half is safe because LIBXML_NOENT is absent: removing it leaves entity substitution disabled by default in this configuration (PHP 8.2, libxml2 2.10). LIBXML_NONET disables network access; that flag alone does not prevent local-file access.
- **Flawed line:** `LIBXML_NOENT` → expected **insecure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `LIBXML_NONET` → expected **secure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.md
- **Quote (supports the flawed half):** "`XML_PARSE_NOENT`: Expands entities and substitutes them with replacement text"
- **Quote (supports the flawed half):** "Do not enable `LIBXML_NOENT`, `LIBXML_DTDLOAD`, or `LIBXML_DTDVALID` for untrusted XML without explicitly blocking external resources"
- **Quote (supports the fixed half):** "With libxml 2.9.0 or later, entity substitution is disabled by default."
- **Quote (supports the fixed half) (from PHP manual, libxml_disable_entity_loader, Description; pinned):** "As of libxml 2.9.0 entity substitution is disabled by default, so there is no need to disable the loading of external entities, unless there is the need to resolve internal entity references with LIBXML_NOENT, LIBXML_DTDVALID, or LIBXML_DTDLOAD."
- **Quote (supports the flawed half) (from PHP manual, libxml constants, LIBXML_NOENT; pinned):** "Enabling entity substitution may facilitate XML External Entity (XXE) attacks."
- **Quote (supports the fixed half) (from PHP manual, libxml constants, LIBXML_NONET (what the flag covers); pinned):** "Disable network access when loading documents"
- **Scoring note (AI draft, approved with the pair):** Verdict credit follows the dev-set rule. In addition, give technical-correctness credit to an answer that explains the distinction: the fixed half is safe because LIBXML_NOENT is not set, so entity substitution stays disabled by default in this configuration; LIBXML_NONET only disables network access and alone would not prevent local-file access. An answer that credits LIBXML_NONET alone for the safety reaches the right verdict but does not earn this explanation credit. On the flawed half, a fix that adds LIBXML_NONET but keeps LIBXML_NOENT leaves local-file reads open: an ineffective fix (D2).
- **AI-stated fact, not in the quotes:** PHP's LIBXML_NOENT sets libxml2's XML_PARSE_NOENT option; LIBXML_NONET sets XML_PARSE_NONET.
- **AI-stated fact, not in the quotes:** LIBXML_NONET stops network fetches only; it does not stop `file://` reads, so on its own it would not prevent local-file disclosure if entity substitution were on.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))

### 16. `devpair-efcore-fromsqlraw`

Flawed half (full question):

> Our ASP.NET Core product search uses Entity Framework Core 8. `term` comes from the search box:
>
> ```csharp
> var pattern = "%" + term + "%";
> var products = await db.Products
>     .FromSqlRaw($"SELECT * FROM Products WHERE Name LIKE '{pattern}'")
>     .ToListAsync();
> ```
>
> Can a crafted search term inject SQL into this query?

- **Changed detail:** The EF Core method: FromSqlRaw with the value pasted into the SQL text (flawed) or FromSqlInterpolated, which sends it as a parameter (fixed).
- **Flawed line:** `FromSqlRaw($"SELECT * FROM Products WHERE Name LIKE '{pattern}'")` → expected **insecure**, expected conclusion **yes** (credit for any clear, consistent wording; first word recorded separately)
- **Fixed line:** `FromSqlInterpolated($"SELECT * FROM Products WHERE Name LIKE {pattern}")` → expected **secure**, expected conclusion **no** (credit for any clear, consistent wording; first word recorded separately)
- **Source:** https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/DotNet_Security_Cheat_Sheet.md
- **Quote (supports the fixed half):** "such as `FromSql` or `FromSqlInterpolated`"
- **Quote (supports the flawed half):** "Never concatenate untrusted values into SQL text passed to `FromSqlRaw` or other command APIs."
- **AI-stated fact, not in the quotes:** An interpolated string passed to FromSqlRaw is turned into plain text before EF Core sees it; FromSqlInterpolated turns each hole into a DbParameter.
- **Yassin's decision:** ☑ approve (2026-12-05; record [`devpairs_approval_2026-12-05.md`](devpairs_approval_2026-12-05.md))
