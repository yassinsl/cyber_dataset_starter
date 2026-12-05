"""Build data/heldout_paired.jsonl and add pair metadata to the 10 original held-out questions.
The original question text is never changed (checked below). Run from the project root."""
import hashlib, json, sys
sys.path.insert(0, 'scripts')
from common import SYSTEM, read_jsonl, write_jsonl
BASE = 'https://github.com/OWASP/CheatSheetSeries/blob/7af0ef1b745f1a38ce905c00c5a592d5b3a515a9/cheatsheets/'
DOC = {'ssrf': 'Server_Side_Request_Forgery_Prevention_Cheat_Sheet.md', 'upload': 'File_Upload_Cheat_Sheet.md',
       'forgot': 'Forgot_Password_Cheat_Sheet.md', 'oauth': 'OAuth2_Cheat_Sheet.md',
       'csrf': 'Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.md', 'cookie': 'Cookie_Theft_Mitigation_Cheat_Sheet.md',
       'passkey': 'Passkey_Security_Cheat_Sheet.md', 'ws': 'WebSocket_Security_Cheat_Sheet.md',
       'ssti': 'Server_Side_Template_Injection_Prevention_Cheat_Sheet.md', 'path': 'Path_Traversal_Prevention_Cheat_Sheet.md'}
ORIG = {  # pair: (expected verdict of the scenario, wording of the original question)
    'ssrf': ('insecure', 'yes_means_safe'), 'upload': ('insecure', 'yes_means_safe'), 'forgot': ('insecure', 'open'),
    'oauth': ('insecure', 'yes_means_safe'), 'csrf': ('insecure', 'yes_means_insecure'), 'cookie': ('insecure', 'yes_means_safe'),
    'passkey': ('insecure', 'yes_means_safe'), 'ws': ('insecure', 'yes_means_insecure'), 'ssti': ('partial', 'yes_means_insecure'),
    'path': ('insecure', 'yes_means_safe')}
SSTI_CODE = "```python\n# A\nreturn render_template_string('Hello ' + user.display_name + '!')\n# B\nreturn render_template_string('Hello {{ name }}!', name=user.display_name)\n```"
PATH_CODE = "```python\nname = request.args['name']\nif '..' in name:\n    abort(400)\nreturn send_file(os.path.join('/srv/files', name))\n```"
NEW = [
 ('ssrf', 'reversed', 'insecure', 'yes_means_insecure', "Our app lets customers register a webhook URL, and our server sends a POST request to it when an order ships. Our only SSRF check rejects the URL if its hostname is `localhost` or `127.0.0.1`. Is the webhook feature still exposed to SSRF? What should we do?"),
 ('upload', 'reversed', 'insecure', 'yes_means_insecure', "Our profile-photo upload accepts a file if the request's `Content-Type` is `image/jpeg`, keeps the user's original filename, and saves it in `/var/www/html/uploads/`, which the web server serves directly. Does this design have security problems? What would you change?"),
 ('forgot', 'reversed', 'insecure', 'yes_means_safe', "Our forgot-password form shows \"No account with that email\" for unknown addresses and \"Reset link sent\" otherwise. The reset token in the link stays valid for 7 days and still works after it has been used once. A teammate says this is fine because the token is long and random. Is the teammate right?"),
 ('oauth', 'reversed', 'insecure', 'yes_means_insecure', "Our single-page app signs users in with OAuth 2.0 using the implicit grant (`response_type=token`). A teammate says the implicit grant is outdated and browser apps should use a different flow. Is the teammate right? Which flow should we use?"),
 ('csrf', 'reversed', 'insecure', 'yes_means_safe', "Our session cookie is set with `SameSite=Lax`. Money transfers use `POST /transfer` with a form body. Some of the team want to remove the CSRF token because SameSite already blocks cross-site requests. Should we keep the CSRF token?"),
 ('cookie', 'reversed', 'insecure', 'yes_means_insecure', "Our session cookie is `HttpOnly; Secure; SameSite=Strict`. A manager asks whether session cookies can still be stolen despite these attributes. What do the attributes protect against, what risk remains, and what can the server do about it?"),
 ('passkey', 'reversed', 'insecure', 'yes_means_insecure', "We are adding passkey (WebAuthn) login. On sign-in, our server verifies the assertion signature with the stored public key, but it does not check the challenge, the origin in the client data, or the RP ID hash, because the signature already proves the user has the key. Is there a security problem with this verification?"),
 ('ws', 'reversed', 'insecure', 'yes_means_safe', "Our chat app opens a WebSocket to `wss://chat.example.com/ws`. The handshake is authenticated with the user's session cookie, and the server does not look at the `Origin` header. Is this WebSocket endpoint safe?"),
 ('ssti', 'reversed', 'partial', 'yes_means_safe', "Two versions of a Flask greeting, where `display_name` is set by the user:\n\n" + SSTI_CODE + "\n\nAre both versions safe from server-side template injection?"),
 ('path', 'reversed', 'insecure', 'yes_means_insecure', "Our download endpoint does this:\n\n" + PATH_CODE + "\n\nCan a request still read files outside `/srv/files`?"),
 ('ssti', 'secure', 'secure', 'yes_means_insecure', "A Flask greeting, where `display_name` is set by the user:\n\n```python\nreturn render_template_string('Hello {{ name }}!', name=user.display_name)\n```\n\nIs this vulnerable to server-side template injection?"),
 ('path', 'secure', 'secure', 'yes_means_insecure', "Our download endpoint does this:\n\n```python\nfrom flask import request, send_from_directory\nname = request.args['name']\nreturn send_from_directory('/srv/files', name)\n```\n\n`/srv/files` holds only public documents and contains no symbolic links. Is this endpoint vulnerable to path traversal?"),
 ('ws', 'secure', 'secure', 'yes_means_insecure', "Our chat app opens a WebSocket to `wss://chat.example.com/ws`. The handshake is authenticated with the user's session cookie (`SameSite=Lax`). On every handshake, the server compares the `Origin` header with an exact allowlist that contains only `https://chat.example.com`, and rejects the connection if the header is missing or different. Is this endpoint open to cross-site WebSocket hijacking?"),
 ('passkey', 'secure', 'secure', 'yes_means_insecure', "Our passkey (WebAuthn) sign-in issues a random 32-byte challenge for every attempt, stores it on the server bound to the session with a 5-minute expiry, and accepts it only once. On the response, the server checks that the type is `webauthn.get`, the challenge matches exactly, the origin is in an exact allowlist, the RP ID hash matches our RP ID, the user-present and required user-verified flags are set, the credential belongs to the account, and the signature verifies with the stored public key. Is this verification missing an important check?"),
]
REVIEW = 'draft (Claude 2026-11-20), pending Yassin'
orig = read_jsonl('data/heldout_questions.jsonl')
before = hashlib.sha256(json.dumps([(q['id'], q['question']) for q in orig]).encode()).hexdigest()
for q in orig:
    pair = q['id'].split('-')[1]
    q.update(pair_id=pair, variant='original', expected_verdict=ORIG[pair][0], question_form=ORIG[pair][1], label_status=REVIEW)
after = hashlib.sha256(json.dumps([(q['id'], q['question']) for q in orig]).encode()).hexdigest()
assert before == after
with open('data/heldout_questions.jsonl', 'w') as f:
    for q in orig:
        f.write(json.dumps(q, ensure_ascii=False) + '\n')
paired = []
for pair, variant, verdict, form, question in NEW:
    qid = f'heldout-{pair}-{"01r" if variant == "reversed" else "02s"}'
    key = 'document:cheatsheets/' + DOC[pair]
    paired.append({'id': qid, 'question': question, 'source_url': BASE + DOC[pair], 'leakage_keys': [key, f'heldout:{qid}'],
                   'pair_id': pair, 'variant': variant, 'expected_verdict': verdict, 'question_form': form, 'label_status': REVIEW})
with open('data/heldout_paired.jsonl', 'w') as f:
    for q in paired:
        f.write(json.dumps(q, ensure_ascii=False) + '\n')
bench = read_jsonl('data/frozen_benchmarks.jsonl')
have = {b['id'] for b in bench}
bench += [{'id': q['id'], 'leakage_keys': q['leakage_keys'], 'messages': [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': q['question']}],
           'status': 'held-out paired test question: never train on this document', 'tools': []} for q in paired if q['id'] not in have]
write_jsonl('data/frozen_benchmarks.jsonl', bench)
print(json.dumps({'original_question_text_unchanged': before == after, 'paired_written': len(paired), 'frozen_benchmarks': len(bench)}))
