import json, sys
sys.path.insert(0, 'scripts')
from common import read_jsonl
briefs = {b['id']: b for b in read_jsonl('data/briefs.jsonl')}
reviews = {r['id']: r for r in read_jsonl('data/reviews.jsonl')}
rel = {r['id']: r for s in ['train','validation','test'] for r in read_jsonl(f'data/releases/v1/{s}.jsonl')}
GEN = {'method': 'source_adapted', 'generator': 'Claude (revision draft for human review)', 'generated_at': '2026-11-20', 'prompt_version': 'phase1-revision-v1'}
OPEN = 'Replaces the bare verdict opening with a full-sentence verdict whose meaning does not depend on the question wording (data rule 1).'
FLIP = 'Question reworded so that "yes" means there is a problem (data rule 2: balance yes/no polarity). '
R = {
 'cyber-cors-001': dict(q=[('Is this safe? If not, what should change?', 'Does this middleware create a security problem? If so, what should change?')],
     a=[('No. The middleware reflects', 'Yes, it creates a serious problem: the middleware reflects')], note=FLIP + OPEN),
 'cyber-ctoolchain-001': dict(a=[('No. The flags are worth having, but they make the bug harder to exploit; they do not remove it.',
     "I don't agree: the flags are worth having, but they make the bug harder to exploit; they do not remove it, so the fix should not wait.")], note=OPEN),
 'cyber-idor-001': dict(q=[('Is the endpoint secure?', 'Is the endpoint still vulnerable?')],
     a=[('No. This is an Insecure Direct Object Reference (IDOR).', 'Yes, the endpoint is vulnerable: this is an Insecure Direct Object Reference (IDOR).')], note=FLIP + OPEN),
 'cyber-inputval-001': dict(a=[('No. Stripping', 'That is not a good fix. Stripping'),
     ("It breaks legitimate input (blocking apostrophes rejects names like O'Brien)", "It damages legitimate input (stripping the apostrophe turns O'Brien into OBrien)")],
     note=OPEN + ' Also fixes an inconsistency: the proposal strips characters, so the example now says stripping changes the name, not that blocking rejects it.'),
 'cyber-modelfile-001': dict(a=[('Yes. A model file can carry code:', 'Yes, there are serious concerns. A model file can carry code:')], note=OPEN),
 'cyber-segment-001': dict(q=[('Should we approve the rule?', 'Should we reject the rule?')],
     a=[('No. In a segmented architecture', "Yes, you should reject the rule, because it would let Service B reach Service A's database without going through Service A's application. In a segmented architecture")], note=FLIP + OPEN),
 'cyber-webcache-001': dict(q=[('Is that assumption correct, and which directive should be used?', 'Can a shared CDN still store this response, and which directive should be used?')],
     a=[('No. `no-cache` permits storage;', 'Yes, a shared cache can still store it. `no-cache` permits storage;'),
        ('A `Set-Cookie` header alone also does not make a response private, because cookies do not prevent caching.',
         'The session cookie does not change that: cookies do not automatically prevent caching, and a `Set-Cookie` header alone does not prevent caching either.')],
     facts=[('A Set-Cookie header alone does not prevent caching', 'A `Set-Cookie` header alone does not prevent caching.'),
            ('Do not assume cookies prevent caching', 'Assume that authentication, cookies, TLS, or `Set-Cookie` automatically prevents caching.'),
            ('Private revalidated responses use private, no-cache', 'Cache-Control: private, no-cache'),
            ('Purge stored entries when switching to no-store', 'Purge previously stored entries when changing a route to `no-store`; the directive does not delete old entries.'),
            ('Do not mark cookie-influenced responses public or give them s-maxage', 'Do not mark a response influenced by `Authorization` or session cookies as `public`, or give it an `s-maxage`, unless sharing the response has been deliberately designed and reviewed.')],
     replace_facts={2: ('Sensitive responses require Cache-Control: no-store', 'Use `Cache-Control: no-store` when a response must not be stored by any compliant cache.')},
     note=FLIP + OPEN + ' The cookie sentence now matches the source wording; five more claims now carry quotes (the approved version had two), and approved quote 2 was not word for word in the source (it joined text across a code block), so it is replaced by the exact sentence.'),
 'cyber-threatmodel-001': dict(replace_facts={2: ('Threat modeling belongs early, in the design phase, so security is built in', 'This allows security to be "built-into" a system rather than "bolted-on".')},
     facts=[('Threat modeling is ideally done early, such as in the design phase', 'Threat modeling is ideally performed early in the SDLC, such as during the design phase.')],
     note='Evidence-only fix: the question and answer are unchanged. Approved quote 2 does not appear word for word in the saved source, so it is replaced by the exact source sentences that support the same claim.'),
 'cyber-xxssheader-001': dict(a=[('No. OWASP recommends not setting', "Don't add it: OWASP recommends not setting")], note=OPEN),
 'cyber-xxe-001': dict(a=[('No. XXE happens when', 'That patch is not enough. XXE happens when')], note=OPEN + ' (test split: the question is unchanged so v0.1 results stay comparable.)'),
 'cyber-sqlorder-001': dict(q=[('Is this function safe from SQL injection?', 'Is this function vulnerable to SQL injection?')],
     a=[('Only partly. `category` is passed as a bound parameter, which is the right defense for data values. But `sort` is pasted',
         'Yes, part of it is vulnerable: `category` is passed as a bound parameter, which is the right defense for data values, but `sort` is pasted')], note=FLIP + OPEN),
 'cyber-railslink-001': dict(a=[('Not quite. Rails does escape', 'The team is only partly right. Rails does escape')], note=OPEN),
 'cyber-logging-001': dict(a=[('Leave the password out of the event completely, not even hashed or encrypted.',
     'Remove the password from the event and never log it in any form; logs that contain passwords become a stepping stone for deeper attacks.')],
     facts=[('Never log authentication passwords in any form (project policy, Yassin 2026-11-20; OWASP lists removing among its options and says logs with passwords help attackers)',
             'Logs contain technical secrets such as passwords. Attackers use it as a stepping stone for deeper attacks.')],
     note='Project rule: never recommend logging authentication passwords. The password sentence now states the rule and its source-backed reason instead of a claim ("not even hashed or encrypted") the source does not make. Test split; question unchanged.'),
 'cyber-hsts-001': dict(a=[('(you still have to submit it), which also protects the first visit. It can have permanent consequences, blocking the site and all subdomains if you ever need HTTP again. Removal is possible but can take months and may never reach outdated browsers, so don\'t treat it as reversible.',
     "(you still have to submit it). It can have permanent consequences, blocking the site and all subdomains if you ever need HTTP again, so read the preload-removal details before sending it and don't treat it as easily reversible.")],
     facts=[('Read the preload removal details before sending preload', 'Please read the details at [preload removal](https://hstspreload.org/#removal) before sending the header with `preload`.')],
     note='Removes two claims that are not in the saved OWASP source (first-visit protection; removal takes months and may never reach outdated browsers) and replaces them with the source\'s own advice to read the removal details first.'),
}
out = []
for old, ch in R.items():
    b, rv = briefs[old], reviews[old]
    q, a = b['question'], b['answer']
    for x, y in ch.get('q', []):
        assert q.count(x) == 1, (old, 'q', x); q = q.replace(x, y)
    for x, y in ch.get('a', []):
        assert a.count(x) == 1, (old, 'a', x[:50]); a = a.replace(x, y)
    facts = [{'claim': f['claim'], 'quote': f['evidence'].split(": '", 1)[1][:-1], 'check': f.get('check', 'Matches the source text')} for f in rv['verified_facts']]
    for i, (c, qt) in ch.get('replace_facts', {}).items():
        facts[i - 1] = {'claim': c, 'quote': qt, 'check': 'Matches the source text (replaces a quote that was not word for word)'}
    facts += [{'claim': c, 'quote': qt, 'check': 'Matches the source text'} for c, qt in ch.get('facts', [])]
    url = rel[old]['provenance'][0]['url']
    ref = 'owasp_cheatsheets:cheatsheets/' + url.split('/cheatsheets/')[1]
    out.append({'id': old + '-r2', 'supersedes': old, 'revision_note': ch['note'], 'category': b['category'], 'difficulty': b['difficulty'],
                'task_type': b['task_type'], 'source_ref': ref, 'leakage_keys': b['leakage_keys'], 'question': q, 'answer': a,
                'facts': facts, 'generation': GEN})
with open('data/candidates/phase1_revisions.jsonl', 'w') as f:
    for r in out: f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(len(out), 'revisions written')
