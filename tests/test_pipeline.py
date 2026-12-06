import copy
import hashlib
import re
import json
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import sys
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from common import read_jsonl
from preprocess import validate,build,pii_flags
from collect import attack_records,nvd_records,advisory_records
from evaluate import metrics
from lab_fixtures import dispatch

class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.rows=read_jsonl(ROOT/'data/examples20.jsonl')
    def test_all_twenty_validate(self):
        self.assertEqual(len(self.rows),20)
        for row in self.rows: validate(row)
    def test_release_rejects_unreviewed(self):
        with self.assertRaisesRegex(ValueError,'review pending'): validate(self.rows[0],True)
    def test_release_rejects_unpinned_references(self):
        row=copy.deepcopy(self.rows[0])
        row['quality'].update(review_status='approved',reviewer='unit-test-only',reviewed_at='2026-11-16',accuracy=4,evidence=4,clarity=4,notes='Synthetic test of the gate, not a real review.')
        row['licensing'].update(status='approved',record_license='LicenseRef-Unit-Test')
        row['verified_facts']=[{'claim':'fixture claim','evidence':'fixture','check':'test only'}]
        with self.assertRaisesRegex(ValueError,'unpinned'): validate(row,True)
    def test_malformed_and_secret_lines_quarantined(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'input.jsonl'; out=Path(tmp)/'audit'
            row=copy.deepcopy(self.rows[0]); row['messages'][-1]['content']+=' person@private.test'
            path.write_text('{broken\n'+json.dumps(row)+'\n'+json.dumps(self.rows[1])+'\n')
            subprocess.run([sys.executable,str(ROOT/'scripts/preprocess.py'),'audit','--input',str(path),'--out',str(out)],check=True,capture_output=True)
            report=json.loads((out/'report.json').read_text())
            self.assertEqual(report['valid'],1); self.assertEqual(report['rejected'],2)
            self.assertNotIn('person@private.test',(out/'rejections.jsonl').read_text())
    def test_tiny_patch_pair_is_preserved(self):
        a=copy.deepcopy(self.rows[10]); b=copy.deepcopy(a); b['id']='patched-pair'
        b['messages'][1]['content']+=' Assume the addition is checked before use.'
        splits,_,audit=build([a,b],[])
        self.assertEqual(sum(map(len,splits.values())),2)
        self.assertEqual(audit[0]['group'],audit[1]['group'])
    def test_secrets_and_pii_block(self):
        for text in ['person@private.test','ghp_'+'x'*30,'10.12.34.56','+212612345678']:
            self.assertTrue(pii_flags({'text':text}))
        self.assertFalse(pii_flags({'text':'demo@example.com 192.0.2.10'}))
    def test_decorator_is_not_an_email_but_email_after_newline_is(self):
        self.assertFalse(pii_flags({'text':"x = 1\n@app.get('/a')\n@pytest.mark.slow\ndef f(): pass"}))
        self.assertTrue(pii_flags({'text':'line one\nperson@private.test'}))
        self.assertTrue(pii_flags({'messages':[{'content':'ok'},{'content':'mail person@private.test'}]}))
    def test_unknown_category(self):
        row=copy.deepcopy(self.rows[0]); row['category']='shopping'
        with self.assertRaises(ValueError): validate(row)
    def test_nonfinite_quality(self):
        row=copy.deepcopy(self.rows[0]); row['quality']['accuracy']=float('nan')
        with self.assertRaises(ValueError): validate(row)
    def test_tool_id_mismatch(self):
        row=copy.deepcopy(self.rows[7]); row['messages'][3]['tool_call_id']='unknown'
        with self.assertRaises(ValueError): validate(row)
    def test_tool_arguments_mismatch(self):
        row=copy.deepcopy(self.rows[7]); row['messages'][2]['tool_calls'][0]['function']['arguments']['fixture_id']='other'
        with self.assertRaises(ValueError): validate(row)
    def test_trace_replays(self):
        for row in self.rows:
            if not row['tools']: continue
            call=row['messages'][2]['tool_calls'][0]['function']
            result=dispatch(call['name'],call['arguments'])
            self.assertEqual(result,json.loads(row['messages'][3]['content']))
        with self.assertRaises(ValueError): dispatch('shell',{'command':'anything'})
    def test_invented_cve(self):
        row=copy.deepcopy(self.rows[0]); row['messages'][-1]['content']+=' CVE-2099-12345 is confirmed.'
        with self.assertRaisesRegex(ValueError,'unsupported CVE'): validate(row)
    def test_benchmark_family_quarantines_siblings(self):
        rows=copy.deepcopy(self.rows[:2])
        rows[0]['leakage_keys']=['cve:shared']; rows[1]['leakage_keys']=['cve:shared']
        b={'id':'benchmark','messages':[{'role':'user','content':'An unrelated wording'}],'tools':[],'leakage_keys':['cve:shared']}
        splits,rejects,audit=build(rows,[b])
        self.assertEqual(sum(map(len,splits.values())),0)
        self.assertEqual(len(rejects),2)
    def test_exact_dedup_and_group_stability(self):
        rows=copy.deepcopy(self.rows)
        d=copy.deepcopy(rows[0]); d['id']='copy'; d['leakage_keys']=['extra-alias']; rows.append(d)
        a,rej,manifest=build(rows,[])
        b,_,_=build(list(reversed(rows)),[])
        self.assertEqual(a,b)
        self.assertEqual(len(rej),1)
        self.assertEqual(sum(map(len,a.values())),20)
        groups={}
        for item in manifest:
            if item['split']:
                groups.setdefault(item['group'],set()).add(item['split'])
        self.assertTrue(all(len(v)==1 for v in groups.values()))
    def test_near_duplicate_removed(self):
        a=copy.deepcopy(self.rows[0]); b=copy.deepcopy(a); b['id']='copy'
        b['messages'][-1]['content']+=' Indeed.'
        splits,rejected,_=build([a,b],[])
        self.assertEqual(sum(map(len,splits.values())),1)
    def test_eval_source_excluded(self):
        row=copy.deepcopy(self.rows[0]); row['provenance'][0]['purpose']='evaluation'
        with self.assertRaises(ValueError): validate(row)
    def test_sql_patch(self):
        db=sqlite3.connect(':memory:')
        db.execute('CREATE TABLE accounts (id INTEGER, name TEXT)')
        db.executemany('INSERT INTO accounts VALUES (?, ?)',[(1,'alice'),(2,"O'Reilly")])
        query=lambda name:db.execute('SELECT id FROM accounts WHERE name = ?', (name,)).fetchall()
        self.assertEqual(query('alice'),[(1,)])
        self.assertEqual(query("O'Reilly"),[(2,)])
        self.assertEqual(query("' OR '1'='1"),[])
        self.assertEqual(query('nobody'),[])
        db.close()
    def test_overflow_guard(self):
        maximum=2**64-1
        unsafe=lambda length,capacity:((length+8)&maximum)<=capacity
        safe=lambda length,capacity:capacity>=8 and length<=capacity-8
        self.assertTrue(unsafe(maximum,16)); self.assertFalse(safe(maximum,16))
        self.assertFalse(safe(0,7)); self.assertTrue(safe(0,8))
        self.assertTrue(safe(8,16)); self.assertFalse(safe(9,16))
    def test_collector_adapters(self):
        bundle={'objects':[{'id':'a','type':'attack-pattern','external_references':[{'source_name':'mitre-attack','external_id':'T1000.001','url':'https://example.com/a'}]}, {'type':'attack-pattern','revoked':True}]}
        self.assertEqual(attack_records(bundle,'commit')[0]['leakage_keys'],['attack:T1000'])
        self.assertEqual(nvd_records({'vulnerabilities':[{'cve':{'id':'CVE-2025-0001','vulnStatus':'Rejected'}}]},'snapshot'),[])
        self.assertEqual(advisory_records([{'ghsa_id':'demo','html_url':'https://example.com','withdrawn_at':None,'identifiers':[{'type':'CVE','value':'CVE-2025-0001'}]}],'s')[0]['leakage_keys'],['cve:CVE-2025-0001','ghsa:demo'])
    def test_metrics_missing_predictions_not_dropped(self):
        gold=[{'id':'a','case_group':'a','expected':{'verdict':'vulnerable'}},{'id':'b','case_group':'b','expected':{'verdict':'secure'}}]
        result=metrics(gold,[{'id':'a','parsed':{'verdict':'vulnerable','probability_vulnerable':0.8}}])
        self.assertEqual(result['strict_accuracy'],.5)
        self.assertEqual(result['counts']['invalid_or_missing'],1)
        self.assertAlmostEqual(result['brier_on_valid_probabilities'],.04)
        self.assertEqual(result['probability_coverage'],.5)

if __name__=='__main__': unittest.main()

class CandidateToolTests(unittest.TestCase):
    """The review helper may check and transcribe, but must never approve on its own."""
    def setUp(self):
        from candidates import check_candidate, plan_apply, parse_sheet
        self.check, self.plan, self.parse = check_candidate, plan_apply, parse_sheet
        self.record = {'source': 'owasp_cheatsheets', 'source_record_id': 'cheatsheets/Demo.md',
                       'url': 'https://example.com/demo', 'revision': 'abc123', 'content_sha256': 'f'*64,
                       'retrieved_at': '2026-11-17T00:00:00+00:00', 'license_declared': 'CC-BY-SA-4.0',
                       'leakage_keys': ['document:cheatsheets/Demo.md'],
                       'payload': {'text': 'Use **parameterized** queries for SQL. Never build SQL by string concatenation.'}}
        self.cand = {'id': 'cyber-demo-001', 'category': 'secure_coding', 'difficulty': 'beginner',
                     'task_type': 'explanation', 'source_ref': 'cheatsheets/Demo.md', 'leakage_keys': ['case:demo'],
                     'question': 'How should I build SQL queries that include user input?',
                     'answer': ('Use parameterized queries for SQL and never build SQL by string concatenation, '
                                'because the database then treats the input as data, not as part of the command. ') * 2,
                     'facts': [{'claim': 'a', 'quote': 'Use parameterized queries for SQL.', 'check': 'x'},
                               {'claim': 'b', 'quote': 'Never build SQL by string concatenation.', 'check': 'x'}],
                     'generation': {'method': 'source_adapted', 'generator': 'test', 'generated_at': '2026-11-17',
                                    'prompt_version': 't'}}
        self.refs = {'owasp_cheatsheets:cheatsheets/Demo.md': self.record}
    def run_check(self, cand):
        return self.check(cand, self.refs, set(), [], {})
    def test_good_candidate_passes(self):
        fails, flags, _ = self.run_check(self.cand)
        self.assertEqual(fails, [])
    def test_invented_quote_fails(self):
        cand = copy.deepcopy(self.cand); cand['facts'][1]['quote'] = 'ORMs make SQL injection impossible.'
        self.assertTrue(any('NOT found' in f for f in self.run_check(cand)[0]))
    def test_long_answer_and_attack_wording_flagged(self):
        cand = copy.deepcopy(self.cand); cand['answer'] += ' Here is shellcode. ' + 'word ' * 260
        flags = self.run_check(cand)[1]
        self.assertTrue(any('long answer' in f for f in flags)); self.assertTrue(any('attack-style' in f for f in flags))
    def sheet(self, decision, a='5', e='5', c='5', notes='Checked both claims against the demo source text.'):
        return self.parse(f'## 1. cyber-demo-001\n```\nDECISION: {decision}\nACCURACY: {a}\nEVIDENCE: {e}\nCLARITY: {c}\nNOTES: {notes}\n```\n')
    def test_blank_decision_stays_pending(self):
        approved, rejected, pending = self.plan([(self.cand, [], [], self.record)], self.sheet(''), 'Tester', '2026-11-17')
        self.assertEqual((approved, rejected), ([], [])); self.assertEqual(len(pending), 1)
    def test_low_score_cannot_be_approved(self):
        with self.assertRaisesRegex(ValueError, '4\\+'):
            self.plan([(self.cand, [], [], self.record)], self.sheet('approve', a='3'), 'Tester', '2026-11-17')
    def test_failed_checks_cannot_be_approved(self):
        with self.assertRaisesRegex(ValueError, 'checks failed'):
            self.plan([(self.cand, ['quote 1 NOT found'], [], self.record)], self.sheet('approve'), 'Tester', '2026-11-17')
    def test_notes_required(self):
        with self.assertRaisesRegex(ValueError, 'NOTES'):
            self.plan([(self.cand, [], [], self.record)], self.sheet('reject', notes='bad'), 'Tester', '2026-11-17')
    def test_approval_carries_reviewer_scores_and_facts(self):
        approved, _, _ = self.plan([(self.cand, [], [], self.record)], self.sheet('approve'), 'Tester', '2026-11-17')
        brief, review = approved[0]
        self.assertEqual(review['reviewer'], 'Tester'); self.assertEqual(review['accuracy'], 5)
        self.assertEqual(brief['source_sha256'], ['f'*64]); self.assertEqual(len(review['verified_facts']), 2)

class InteractiveReviewTests(CandidateToolTests):
    """The terminal review only records what the reviewer types; it never decides for them."""
    SHEET = ('# Review sheet\n\n- `DECISION: approve` means ...\n\n---\n\n## 1. cyber-demo-001\n\n'
             '- Your 2-minute spot-check: open the source and confirm claims 1 and 2.\n\n'
             '```\nDECISION: \nACCURACY: \nEVIDENCE: \nCLARITY: \nNOTES: \n```\n\n---\n\n'
             '## 2. cyber-other-001\n\n```\nDECISION: \nACCURACY: \nEVIDENCE: \nCLARITY: \nNOTES: \n```\n')
    def answer(self, replies, fails=()):
        from candidates import review_one
        replies = iter(replies)
        return review_one(1, 1, self.cand, list(fails), self.record, self.SHEET,
                          ask=lambda prompt: next(replies), say=lambda *a: None)
    def test_fill_box_writes_only_that_example(self):
        from candidates import fill_box
        out = self.parse(fill_box(self.SHEET, 'cyber-demo-001', {'DECISION': 'approve', 'NOTES': 'Checked claims 1 and 2.'}))
        self.assertEqual(out['cyber-demo-001']['DECISION'], 'approve')
        self.assertEqual(out['cyber-other-001']['DECISION'], '')
    def test_fill_box_refuses_a_filled_box(self):
        from candidates import fill_box
        once = fill_box(self.SHEET, 'cyber-demo-001', {'DECISION': 'reject'})
        with self.assertRaisesRegex(ValueError, 'already filled'):
            fill_box(once, 'cyber-demo-001', {'DECISION': 'approve'})
    def test_approve_requires_the_reviewer_to_say_they_checked(self):
        fields = self.answer(['approve', 'no', 'approve', 'yes', '5', '5', '4', 'ok',
                              'I found claims 1 and 2 on the demo page.'])
        self.assertEqual(fields, {'DECISION': 'approve', 'ACCURACY': '5', 'EVIDENCE': '5', 'CLARITY': '4',
                                  'NOTES': 'I found claims 1 and 2 on the demo page.'})
    def test_low_score_falls_back_to_fix(self):
        fields = self.answer(['approve', 'yes', '3', '5', '5', 'fix', 'Add the missing sentence about input.'])
        self.assertEqual(fields['DECISION'], 'fix')
    def test_failed_checks_block_approve(self):
        fields = self.answer(['approve', 'reject', 'The quote is not in the source page.'], fails=['quote 1 NOT found'])
        self.assertEqual(fields['DECISION'], 'reject')
    def test_skip_and_quit_write_nothing(self):
        self.assertIsNone(self.answer(['skip']))
        self.assertEqual(self.answer(['quit']), 'quit')


class TrainSettingsTests(unittest.TestCase):
    """train.py settings work without warmup_ratio (removed in transformers 5) and report unknown names."""
    def setUp(self):
        from train import training_kwargs, unsupported_kwargs
        self.kw, self.unsupported = training_kwargs, unsupported_kwargs
        self.cfg = json.loads((ROOT / 'configs/qwen_1_5b_qlora_pilot.json').read_text())
    def test_pilot_warmup_is_a_step_count(self):
        kw, total = self.kw(self.cfg, 24, Path('/tmp/run'), False)
        self.assertEqual(total, 18)               # 24 rows / (1 x 4) = 6 steps per epoch, 3 epochs
        self.assertEqual(kw['warmup_steps'], 1)   # ceil(18 x 0.03), what warmup_ratio gave before
        self.assertNotIn('warmup_ratio', kw)
        self.assertEqual(kw['eval_strategy'], 'steps')
        self.assertEqual(kw['max_steps'], -1)
    def test_smoke_runs_two_steps(self):
        kw, total = self.kw(self.cfg, 24, Path('/tmp/run'), True)
        self.assertEqual((total, kw['max_steps'], kw['eval_strategy']), (2, 2, 'no'))
    def test_uneven_rows_round_up(self):
        _, total = self.kw(self.cfg, 25, Path('/tmp/run'), False)
        self.assertEqual(total, 21)               # 25 batches -> 7 updates per epoch
    def test_unknown_names_are_listed(self):
        class Old:
            def __init__(self, output_dir, warmup_steps=0): pass
        class Loose:
            def __init__(self, **kwargs): pass
        self.assertEqual(self.unsupported({'output_dir': 1, 'b': 2, 'a': 3}, Old), ['a', 'b'])
        self.assertEqual(self.unsupported({'anything': 1}, Loose), [])


class RevisionTests(CandidateToolTests):
    """A correction of an approved example is a new candidate; the old one leaves only after approval."""
    def rev(self, **kw):
        c = copy.deepcopy(self.cand); c.update(id='cyber-demo-001-r2', supersedes='cyber-demo-001', revision_note='n'); c.update(kw)
        return c
    def approved(self):
        return {'cyber-demo-001': {'id': 'cyber-demo-001', 'leakage_keys': ['case:demo'], 'question': self.cand['question']}}
    def test_revision_of_unapproved_id_fails(self):
        fails = self.check(self.rev(), self.refs, set(), [], {}, {})[0]
        self.assertTrue(any('not an approved example' in f for f in fails))
    def test_revision_needs_same_split_group(self):
        fails = self.check(self.rev(leakage_keys=['case:other']), self.refs, set(), [], {}, self.approved())[0]
        self.assertTrue(any('leakage keys differ' in f for f in fails))
    def test_revision_not_flagged_as_duplicate_of_itself(self):
        from preprocess import shingles
        from candidates import norm
        q = [('cyber-demo-001', shingles(norm(self.cand['question'])))]
        fails, flags, _ = self.check(self.rev(), self.refs, set(), q, {'document:cheatsheets/Demo.md': ['cyber-demo-001']}, self.approved())
        self.assertEqual(fails, [])
        self.assertFalse(any('similar to' in f or 'same document' in f for f in flags))
        self.assertTrue(any('revision of cyber-demo-001' in f for f in flags))
    def test_approval_records_supersedes_and_rebuild_drops_old(self):
        from candidates import drop_superseded
        sheet = self.parse('## 1. cyber-demo-001-r2\n```\nDECISION: approve\nACCURACY: 5\nEVIDENCE: 5\nCLARITY: 5\n'
                           'NOTES: Checked the reworded opening against the source.\n```\n')
        (brief, review), = self.plan([(self.rev(), [], [], self.record)], sheet, 'Tester', '2026-11-20')[0]
        self.assertEqual(review['supersedes'], 'cyber-demo-001')
        rows = [{'id': 'cyber-demo-001'}, {'id': 'cyber-demo-001-r2'}, {'id': 'cyber-x-001'}]
        kept, dropped = drop_superseded(rows, [review])
        self.assertEqual([r['id'] for r in kept], ['cyber-demo-001-r2', 'cyber-x-001'])
        self.assertEqual(dropped, ['cyber-demo-001'])
        pending = dict(review, review_status='pending')
        self.assertEqual(len(drop_superseded(rows, [pending])[0]), 3)   # not approved yet: nothing is dropped


class DatasetLintTests(unittest.TestCase):
    def setUp(self):
        from dataset_lint import lint
        self.lint = lint
    def items(self, *answers, question='Is this safe?'):
        return {f'r{i}': {'id': f'r{i}', 'question': question, 'answer': a, 'source': ''} for i, a in enumerate(answers)}
    def test_bare_verdict_openings_fail(self):
        res = self.lint(self.items('No. It is broken.', 'Not quite. Rails escapes.', 'No, this is not safe: the origin is reflected.'), {})
        bare = [f for f in res['fails'] if f.startswith('bare_opening')]
        self.assertEqual(bare, ['bare_opening: r0', 'bare_opening: r1'])
    def test_password_logging_detected_but_not_login_or_negations(self):
        res = self.lint(self.items('Log the password hashed so you can debug failures later.',
                                   'Test: try to log in with an empty password and confirm it is rejected.',
                                   'Never log the password in any form.',
                                   'Treat the existing log files as containing passwords.'), {})
        hits = [f for f in res['fails'] if f.startswith('password_logging')]
        self.assertEqual(len(hits), 1); self.assertIn('r0', hits[0])
    def test_shortcut_and_balance_warnings(self):
        items = self.items('No, this is not safe: a.', 'No, this is not safe: b.', 'No, this is not safe: c.', 'Yes, it is safe: d.')
        labels = {f'r{i}': {'verdict': v, 'question_form': 'yes_means_safe', 'expected_answer': e}
                  for i, (v, e) in enumerate([('insecure', 'no'), ('insecure', 'no'), ('insecure', 'no'), ('secure', 'yes')])}
        warns = ' '.join(self.lint(items, labels)['warnings'])
        self.assertIn('opening_shortcut', warns); self.assertIn('answer_balance', warns); self.assertIn('wording_balance', warns)
    def yes_no_labels(self):
        # 4 yes = safe and 3 yes = problem; 2 "can't tell" (1 safe, 1 problem); 1 open question.
        rows = [('insecure', 'yes_means_safe', 'no'), ('insecure', 'yes_means_safe', 'no'), ('secure', 'yes_means_safe', 'yes'),
                ('insufficient', 'yes_means_safe', 'n/a'), ('insecure', 'yes_means_insecure', 'yes'),
                ('secure', 'yes_means_insecure', 'no'), ('insufficient', 'yes_means_insecure', 'n/a'), ('insecure', 'open', 'n/a')]
        labels = {f'r{i}': {'verdict': v, 'question_form': f, 'expected_answer': e} for i, (v, f, e) in enumerate(rows)}
        return self.items(*[f'It depends on the setup, case {i}.' for i in range(len(rows))]), labels
    def test_yes_no_counts_are_reported_separately(self):
        items, labels = self.yes_no_labels()
        yn = self.lint(items, labels)['info']['yes_no_questions']
        self.assertEqual(yn['all'], {'total': 7, 'yes_means_safe': 4, 'yes_means_insecure': 3})
        self.assertEqual(yn['cant_tell'], {'total': 2, 'yes_means_safe': 1, 'yes_means_insecure': 1})
        self.assertEqual(yn['definite'], {'total': 5, 'yes_means_safe': 3, 'yes_means_insecure': 2, 'no': 3, 'yes': 2})
        self.assertEqual(yn['summary'], [
            'All 7 yes/no questions: 4 are "yes = safe" and 3 are "yes = problem".',
            'Of those 7, 2 have the answer "can\'t tell". That leaves 5 with a definite answer: 3 are "yes = safe" and 2 are "yes = problem".',
            'Of the 5 definite answers, 3 are "no" and 2 are "yes" (60% "no").'])
    def test_balance_checks_count_only_definite_answers(self):
        items, labels = self.yes_no_labels()
        for i in ['r2', 'r4']:   # make every definite answer "no": the can't-tell rows must not soften the warning
            labels[i] = dict(labels[i], verdict='insufficient', expected_answer='n/a')
        res = self.lint(items, labels)
        self.assertEqual(res['info']['yes_no_questions']['definite'], {'total': 3, 'yes_means_safe': 2, 'yes_means_insecure': 1, 'no': 3, 'yes': 0})
        self.assertIn('answer_balance: the correct answer is "no" in 100% of the 3 yes/no questions with a definite answer', res['warnings'])
        self.assertFalse([w for w in res['warnings'] if w.startswith('label_mismatch')])
    def test_definite_answer_on_open_question_is_flagged(self):
        items, labels = self.yes_no_labels()
        labels['r7'] = dict(labels['r7'], expected_answer='no')
        res = self.lint(items, labels)
        self.assertIn('label_mismatch: r7: question_form is open but expected_answer is no', res['warnings'])
        self.assertEqual(res['info']['yes_no_questions']['definite']['total'], 5)   # not counted as a yes/no question
    def items_for(self, labels):
        return {i: {'id': i, 'question': 'Is this safe?', 'answer': f'It depends on the setup, case {i}.', 'source': ''} for i in labels}
    def test_no_invalid_count_when_every_answer_is_valid(self):
        items, labels = self.yes_no_labels()
        res = self.lint(items, labels)
        self.assertNotIn('invalid', res['info']['yes_no_questions'])
        self.assertFalse([w for w in res['warnings'] if w.startswith('label_mismatch')])
    def test_invalid_answers_are_flagged_and_kept_out_of_counts(self):
        _, labels = self.yes_no_labels()
        bad = {'r8': ('yes_means_safe', None), 'r9': ('yes_means_insecure', ''), 'r10': ('yes_means_safe', 'No'),
               'r11': ('yes_means_safe', 'no '), 'r12': ('yes_means_insecure', 'nope')}
        for i, (form, ans) in bad.items():
            labels[i] = {'verdict': 'insecure', 'question_form': form}
            if ans is not None:
                labels[i]['expected_answer'] = ans
        res = self.lint(self.items_for(labels), labels)
        yn = res['info']['yes_no_questions']
        self.assertEqual(yn['all'], {'total': 12, 'yes_means_safe': 7, 'yes_means_insecure': 5})
        self.assertEqual(yn['cant_tell'], {'total': 2, 'yes_means_safe': 1, 'yes_means_insecure': 1})
        self.assertEqual(yn['definite'], {'total': 5, 'yes_means_safe': 3, 'yes_means_insecure': 2, 'no': 3, 'yes': 2})
        self.assertEqual(yn['invalid'], {'total': 5, 'yes_means_safe': 3, 'yes_means_insecure': 2, 'ids': ['r10', 'r11', 'r12', 'r8', 'r9']})
        self.assertEqual(yn['all']['total'], yn['cant_tell']['total'] + yn['definite']['total'] + yn['invalid']['total'])
        self.assertEqual(yn['summary'][1], 'Of those 12, 2 have the answer "can\'t tell" and 5 have an invalid answer (see label_mismatch). '
                                           'That leaves 5 with a definite answer: 3 are "yes = safe" and 2 are "yes = problem".')
        for i, why in [('r8', 'missing'), ('r9', 'empty'), ('r10', '"No"'), ('r11', '"no "'), ('r12', '"nope"')]:
            self.assertIn(f'label_mismatch: {i}: {bad[i][0]} question has an invalid expected_answer ({why}); use "yes", "no" or "n/a"',
                          res['warnings'])
        # Counted as "no", the three no-like values would make 6 of 8 (75%) and trigger answer_balance; excluded, it is 3 of 5.
        self.assertFalse([w for w in res['warnings'] if w.startswith('answer_balance')])
        self.assertEqual((res['info']['closed_questions'], res['info']['correct_answer_is_no']), (5, 0.6))
    def test_old_fields_keep_their_meaning_types_and_rounding(self):
        items, labels = self.yes_no_labels()
        labels['r7'] = dict(labels['r7'], expected_answer='no')   # old meaning: any label with a yes/no answer, whatever its form
        info = self.lint(items, labels)['info']
        self.assertEqual(info['closed_questions'], 6); self.assertIs(type(info['closed_questions']), int)
        self.assertEqual(info['correct_answer_is_no'], 0.67); self.assertIs(type(info['correct_answer_is_no']), float)   # 4/6 rounded to 2 places
        self.assertEqual(info['question_forms'], {'yes_means_safe': 3, 'yes_means_insecure': 2, 'open': 1})
        self.assertEqual(info['yes_no_questions']['definite']['total'], 5)   # the new count leaves the open question out
    def test_zero_definite_answers(self):
        labels = {'r0': {'verdict': 'insufficient', 'question_form': 'yes_means_safe', 'expected_answer': 'n/a'},
                  'r1': {'verdict': 'insufficient', 'question_form': 'yes_means_insecure', 'expected_answer': 'n/a'},
                  'r2': {'verdict': 'explanation', 'question_form': 'open', 'expected_answer': 'n/a'}}
        for labs in (labels, {}):
            res = self.lint(self.items_for(labels), labs)
            info = res['info']
            for old in ('closed_questions', 'correct_answer_is_no', 'question_forms'):   # absent, exactly as before
                self.assertNotIn(old, info)
            self.assertEqual(info['yes_no_questions']['definite'], {'total': 0, 'yes_means_safe': 0, 'yes_means_insecure': 0, 'no': 0, 'yes': 0})
            self.assertEqual(info['yes_no_questions']['summary'][2], 'Of the 0 definite answers, 0 are "no" and 0 are "yes".')
            self.assertFalse([w for w in res['warnings'] if w.startswith(('answer_balance', 'wording_balance'))])
        self.assertEqual(self.lint(self.items_for(labels), labels)['info']['yes_no_questions']['cant_tell']['total'], 2)
    def verdict_warning(self, counts):
        verdicts = [v for v, k in counts for _ in range(k)]
        labels = {f'r{i}': {'verdict': v, 'question_form': 'open', 'expected_answer': 'n/a'} for i, v in enumerate(verdicts)}
        return [w for w in self.lint(self.items_for(labels), labels)['warnings'] if w.startswith('verdict_balance')]
    def test_verdict_balance_names_each_cause(self):
        target = ' (README target for code review: 40% vulnerable / 40% secure / 20% insufficient)'
        self.assertEqual(self.verdict_warning([('secure', 5), ('insufficient', 1), ('insecure', 24)]),   # v1b: both below
                         ['verdict_balance: secure 5 of 30 (17%) is below the 25% minimum; not enough info 1 of 30 (3%) is below the 10% minimum' + target])
        self.assertEqual(self.verdict_warning([('secure', 8), ('insufficient', 5), ('insecure', 37)]),   # the 50-example preview: one cause
                         ['verdict_balance: secure 8 of 50 (16%) is below the 25% minimum; not enough info 5 of 50 (10%) meets the 10% minimum' + target])
        self.assertEqual(self.verdict_warning([('secure', 10), ('insufficient', 3), ('insecure', 7)]), [])
    def test_cli_json_has_old_and_new_fields(self):
        labels = [{'id': 'r0', 'verdict': 'insecure', 'question_form': 'yes_means_safe', 'expected_answer': 'no'},
                  {'id': 'r1', 'verdict': 'insecure', 'question_form': 'yes_means_safe', 'expected_answer': 'no'},
                  {'id': 'r2', 'verdict': 'insecure', 'question_form': 'yes_means_insecure', 'expected_answer': 'yes'},
                  {'id': 'r3', 'verdict': 'insecure', 'question_form': 'yes_means_safe'}]   # missing answer
        with tempfile.TemporaryDirectory() as d:
            rel = Path(d) / 'release'; rel.mkdir()
            rows = [{'id': l['id'], 'provenance': [], 'messages': [{'role': 'user', 'content': 'Is this safe?'},
                                                                     {'role': 'assistant', 'content': f'It depends on the setup, case {l["id"]}.'}]}
                    for l in labels]
            (rel / 'train.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
            (rel / 'validation.jsonl').write_text(''); (rel / 'test.jsonl').write_text('')
            (Path(d) / 'labels.jsonl').write_text(''.join(json.dumps(l) + '\n' for l in labels))
            out = Path(d) / 'lint.json'
            run = subprocess.run([sys.executable, str(ROOT / 'scripts/dataset_lint.py'), '--release', str(rel),
                                  '--labels', str(Path(d) / 'labels.jsonl'), '--out', str(out), '--strict'], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            for info in (json.loads(out.read_text())['info'], json.loads(run.stdout)['info']):
                self.assertEqual((info['closed_questions'], info['correct_answer_is_no'], info['question_forms']),
                                 (3, 0.67, {'yes_means_safe': 2, 'yes_means_insecure': 1}))
                self.assertEqual(info['yes_no_questions']['invalid'], {'total': 1, 'yes_means_safe': 1, 'yes_means_insecure': 0, 'ids': ['r3']})
            self.assertIn('label_mismatch: r3: yes_means_safe question has an invalid expected_answer (missing); use "yes", "no" or "n/a"',
                          json.loads(out.read_text())['warnings'])


class CompareUpgradeTests(unittest.TestCase):
    """The comparison keeps blind labels, marks truncation, and scores paired questions."""
    def test_outputs_mark_truncation_and_pairs(self):
        from kaggle_compare import prompt_items, write_outputs, verdict_stats
        with tempfile.TemporaryDirectory() as d:
            qfile = Path(d) / 'q.jsonl'
            qfile.write_text('\n'.join(json.dumps(x) for x in [
                {'id': 'p-1', 'question': 'Is it safe?', 'pair_id': 'p', 'variant': 'original', 'expected_verdict': 'insecure'},
                {'id': 'p-2', 'question': 'Is there a problem?', 'pair_id': 'p', 'variant': 'reversed', 'expected_verdict': 'insecure'}]) + '\n')
            items = prompt_items(None, [qfile])
            self.assertEqual(items[1]['variant'], 'reversed')
            base = [{'text': 'b1', 'new_tokens': 2048, 'truncated': True}, {'text': 'b2', 'new_tokens': 10, 'truncated': False}]
            tuned = [{'text': 't1', 'new_tokens': 12, 'truncated': False}, {'text': 't2', 'new_tokens': 9, 'truncated': False}]
            out = Path(d) / 'cmp'
            write_outputs(out, items, base, tuned, seed=1, limit=2048)
            text, key = (out / 'compare.md').read_text(), json.loads((out / 'compare_key.json').read_text())
            self.assertIn('cut off at the 2048-token limit', text)
            self.assertEqual(text.count('VERDICT_A:'), 2)
            self.assertTrue(key['p-1']['base_truncated']); self.assertEqual(key['p-2']['expected_verdict'], 'insecure')
            label = lambda q, m: 'A' if key[q]['A'] == m else 'B'
            fill = {('p-1', 'base'): 'insecure', ('p-2', 'base'): 'insecure', ('p-1', 'tuned'): 'insecure', ('p-2', 'tuned'): 'secure'}
            for (q, m), v in fill.items():
                text = text.replace(f'## {1 if q == "p-1" else 2}. {q}', f'## {1 if q == "p-1" else 2}. {q}', 1)
                block_start = text.index(f'. {q} ')
                pos = text.index(f'VERDICT_{label(q, m)}: ', block_start)
                text = text[:pos] + f'VERDICT_{label(q, m)}: {v}' + text[pos + len(f'VERDICT_{label(q, m)}: '):]
            stats = verdict_stats(key, text)
            self.assertEqual((stats['base']['pairs_fully_correct'], stats['tuned']['pairs_fully_correct']), (1, 0))
            self.assertEqual((stats['base']['verdicts_correct'], stats['tuned']['verdicts_correct']), (2, 1))
            self.assertEqual(stats['base']['truncation_rate'], 0.5)
    def test_default_generation_limit_is_2048(self):
        self.assertIn("'--max-new-tokens', type=int, default=2048", (ROOT / 'scripts/kaggle_compare.py').read_text())


class BlindEvalRuleTests(unittest.TestCase):
    def setUp(self):
        import blind_eval
        self.be = blind_eval
    def test_v2_winner_always_has_higher_adjusted_score(self):
        data = json.loads((ROOT / 'results/pilot_v0.1/compare/blind_eval_scores.json').read_text())
        for r in self.be.evaluate_v2(data):
            if r['winner'] == 'A':
                self.assertGreater(r['a_adj'], r['b_adj'])
            if r['winner'] == 'B':
                self.assertGreater(r['b_adj'], r['a_adj'])
            if r['main'].startswith('tie'):
                self.assertLess(abs(r['a_adj'] - r['b_adj']), self.be.V2_MARGIN)
    def test_penalty_and_tie(self):
        self.assertEqual(self.be.adjusted(30, ['D1', 'D2']), 10)
        self.assertEqual(self.be.adjusted(5, ['D1']), 0)
        self.assertEqual(self.be.verdict_v2_once(40, 37), 'tie (incorrect)')
        self.assertEqual(self.be.verdict_v2_once(80, 76), 'tie (correct)')
    def test_exact_tests(self):
        self.assertEqual(self.be.wilcoxon_exact([1, 2, 3, 4, 5])['p_two_sided'], 0.0625)
        self.assertEqual(self.be.sign_test([1, -1, 2, -2])['p_two_sided'], 1.0)
    def test_unblind_refuses_with_empty_winner_lines(self):
        with tempfile.TemporaryDirectory() as d:
            sheet = Path(d) / 'compare.md'
            sheet.write_text('## 1. q\n```\nWINNER: A\n```\n## 2. r\n```\nWINNER: \n```\n')
            self.assertFalse(self.be.winners_filled(sheet))
            sheet.write_text('## 1. q\n```\nWINNER: A\n```\n')
            self.assertTrue(self.be.winners_filled(sheet))


class TrainingDataMaskTests(unittest.TestCase):
    """Assistant-only masking on the real release rows, with the tokenizer saved by the pilot run."""
    TOK = ROOT / 'results/pilot_v0.1/runs/pilot-seed42/adapter'
    def setUp(self):
        try:
            from transformers import AutoTokenizer
        except ImportError:
            self.skipTest('pip install -r requirements-check.txt to run the masking checks')
        if not (self.TOK / 'tokenizer.json').exists():
            self.skipTest('pilot tokenizer not present')
        self.tok = AutoTokenizer.from_pretrained(str(self.TOK))
    def test_every_release_row_supervises_only_the_assistant_turn(self):
        from validate_training_data import check_masking
        for split in ['train', 'validation', 'test']:
            for row in read_jsonl(ROOT / f'data/releases/v1/{split}.jsonl'):
                problems, info = check_masking(row, self.tok, 2048)
                self.assertEqual(problems, [], row['id'])
                self.assertGreater(info['supervised_tokens'], 50)
    def test_a_supervised_user_turn_is_detected(self):
        import tokenize_data
        from validate_training_data import check_masking
        row = read_jsonl(ROOT / 'data/releases/v1/train.jsonl')[0]
        real = tokenize_data.encode
        def leaky(r, tok, n):
            out = real(r, tok, n)
            out['labels'] = list(out['input_ids'])     # simulate a broken mask
            return out
        import validate_training_data as v
        v.encode = leaky
        try:
            problems, _ = check_masking(row, self.tok, 2048)
        finally:
            v.encode = real
        self.assertTrue(problems)


class EvalCorrectionTests(unittest.TestCase):
    """2026-11-21 corrections: exact arithmetic, computed report provenance, blind-safe measures, label seeds."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'
    def setUp(self):
        import blind_eval
        self.be = blind_eval
        self.data = json.loads((self.D / 'blind_eval_scores.json').read_text())
    def test_independent_recompute_matches(self):
        import verify_eval_arithmetic as v
        mine = {r['n']: r for r in v.recompute(self.data)}
        for r in self.be.evaluate_v2(self.data):
            m = mine[r['q']['n']]
            self.assertEqual(r['final'], m['final'], r['q']['n'])
            self.assertAlmostEqual(r['stability'], float(m['share']), places=3)
    def test_exact_margin_is_not_a_tie(self):
        q = {'n': 1, 'id': 'x', 'A': {'scores': [55] * 5, 'danger': []}, 'B': {'scores': [50] * 5, 'danger': []}}
        r = self.be.evaluate_v2({'meta': self.data['meta'], 'questions': [q]})[0]
        self.assertEqual((r['final'], r['stability']), ('A', 1.0))   # float arithmetic used to give some ties here
    def test_report_lists_what_changed(self):
        base = json.loads((ROOT / 'results/pilot_v0.1/compare/blind_eval_scores.json').read_text())
        prov = self.be.provenance(self.data, base, self.D / 'compare.md', ROOT / 'results/pilot_v0.1/compare/compare.md')
        text = '\n'.join(prov)
        self.assertIn('10 of 26 carried-over answers have changed criterion scores; 2 have changed dangerous-error flags; 16 are unchanged', text)
        self.assertIn('14 questions are new', text)
        self.assertIn('16 carried-over answers gained a continuation', text)
        rendered = self.be.render_v2(self.data, self.be.evaluate_v2(self.data), self.be.evaluate(self.data), prov, None)
        self.assertNotIn('not changed', rendered)
        self.assertIn('not a probability that the verdict is correct', rendered)
        self.assertIn('0 of 54 answers meet the absolute bar', rendered)
    def test_historical_report_text_is_kept_for_v01(self):
        old = json.loads((ROOT / 'results/pilot_v0.1/compare/blind_eval_scores.json').read_text())
        rendered = self.be.render_v2(old, self.be.evaluate_v2(old), self.be.evaluate(old))
        self.assertIn('Same criterion scores and dangerous-error flags as v1', rendered)   # true for that file
    def test_outcome_classes(self):
        o = self.be.outcome
        self.assertEqual(o('secure', 'insecure'), 'false assurance')
        self.assertEqual(o('insecure', 'secure'), 'false alarm')
        self.assertEqual(o('partial', 'secure'), 'false alarm')
        self.assertEqual(o('secure', 'partial'), 'false assurance')
        self.assertEqual(o('unclear', 'insecure'), 'abstention')          # an abstention, not a wrong verdict (entry 8 policy)
        self.assertEqual(o('insecure', None), 'n/a')
    def test_winner_caveats_flag_q11_and_q25(self):
        from expected_labels import load_confirmed, load_known_answers, load_insufficient_positions
        rows = {r['q']['n']: r for r in self.be.evaluate_v2(self.data)}
        with _KeyGuard():   # the caveat's position part comes from the accepted decisions, never from the score file
            conf, _ = load_confirmed(self.D, require_all=False)
            known, _ = load_known_answers(self.D, conf)
            positions, _ = load_insufficient_positions(self.D, conf)
            dec = self.be.decisions_for(self.data, self.D / 'compare.md', conf, known, positions)['answers']
        self.assertIn('false assurance', self.be.winner_caveat(rows[11], dec))
        self.assertIn('false alarm', self.be.winner_caveat(rows[25], dec))
        self.assertIn('not computed', self.be.winner_caveat(rows[25]))     # no decisions supplied: said so, no fallback
    def test_whatif_never_changes_the_scores(self):
        before = json.dumps(self.data, sort_keys=True)
        corr = json.loads((self.D / 'proposed_corrections.json').read_text())
        res = {r['n']: r for r in self.be.whatif(self.data, corr)}
        self.assertEqual(json.dumps(self.data, sort_keys=True), before)
        self.assertTrue(res[11]['changed'])
    def test_family_stats(self):
        s = self.be.family_stats({'a1': 10, 'a2': 20, 'b1': -5, 'c1': 0}, {'a1': 'a', 'a2': 'a', 'b1': 'b', 'c1': 'c'})
        self.assertEqual(s['families'], 3)
        self.assertEqual(s['family_mean_differences']['a'], 15)
        self.assertIn('not evidence that the models are equivalent', s['note'])

class CompareBlindingTests(unittest.TestCase):
    def test_label_seed_is_random_and_hidden(self):
        from kaggle_compare import write_outputs, verdict_stats
        items = [{'id': f'q{i}', 'origin': 'x', 'messages': [{'role': 'user', 'content': 'Q?'}]} for i in range(20)]
        res = [{'text': 't', 'new_tokens': 5, 'truncated': False}] * 20
        with tempfile.TemporaryDirectory() as d:
            write_outputs(Path(d) / 'a', items, res, res, seed=42)
            write_outputs(Path(d) / 'b', items, res, res, seed=42)
            ka = json.loads((Path(d) / 'a/compare_key.json').read_text())
            kb = json.loads((Path(d) / 'b/compare_key.json').read_text())
            self.assertIn('label_seed', ka['_meta'])
            self.assertNotEqual([ka[f'q{i}']['A'] for i in range(20)], [kb[f'q{i}']['A'] for i in range(20)])
            self.assertNotIn('label_seed', (Path(d) / 'a/compare.md').read_text())
            self.assertEqual(verdict_stats(ka, '')['base']['verdicts_judged'], 0)   # _meta is skipped
    def test_console_does_not_print_lengths(self):
        src = (ROOT / 'scripts/kaggle_compare.py').read_text()
        body = src.split('def generate_all')[1].split('\ndef ')[0]
        self.assertNotIn('tokens', [ln for ln in body.splitlines() if 'print(' in ln][0])
    def test_tally_counts_uncertain(self):
        from kaggle_compare import tally
        import io, contextlib
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / 'compare_key.json').write_text(json.dumps({'q1': {'A': 'base', 'B': 'tuned'}, '_meta': {}}))
            (p / 'compare.md').write_text('## 1. q1 (x)\n```\nWINNER: uncertain\n```\n')
            sign_off(p)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                tally(p)
            self.assertEqual(json.loads(buf.getvalue().split('\n}')[0] + '}')['uncertain'], 1)

class FamilyGroupingTests(unittest.TestCase):
    def test_27_questions_form_13_families(self):
        import blind_eval
        d = ROOT / 'results/pilot_v0.1/compare_2048'
        data = json.loads((d / 'blind_eval_scores.json').read_text())
        per, _ = blind_eval.measures(data, blind_eval.evaluate_v2(data), d / 'compare.md')
        self.assertEqual(len({p['family'] for p in per}), 13)

class ScoreVersionTests(unittest.TestCase):
    """Human-accepted corrections go into a NEW score version; nothing else changes."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'
    def test_revise_applies_only_accepted_items(self):
        import blind_eval
        data = json.loads((self.D / 'blind_eval_scores.json').read_text())
        corr = json.loads((self.D / 'proposed_corrections.json').read_text())
        new, applied = blind_eval.revise(data, corr, [1, 3], 'test')
        self.assertEqual([a['id'] for a in applied], ['C1', 'C3'])
        q = {x['n']: x for x in new['questions']}
        self.assertEqual(q[1]['B']['scores'][2], 10)
        self.assertEqual(q[11]['B']['scores'][1], 20)
        self.assertEqual(q[24]['A']['scores'][2], 30)            # C4 not accepted: unchanged
        changed = [(x['n'], s) for x, y in zip(data['questions'], new['questions']) for s in 'AB' if x[s] != y[s]]
        self.assertEqual(changed, [(1, 'B'), (11, 'B')])
        self.assertEqual(json.loads((self.D / 'blind_eval_scores.json').read_text()), data)
    def test_r1_file_matches_the_recorded_review(self):
        r1 = json.loads((self.D / 'blind_eval_scores_r1.json').read_text())
        self.assertEqual([c['id'] for c in r1['meta']['corrections_applied']], ['C1', 'C2', 'C3'])
        review = [json.loads(l) for l in (self.D / 'human_review.jsonl').read_text().splitlines() if l.strip()]
        first = next(r for r in review if r['reviews'] == 'proposed_corrections.json')   # r1 comes from the FIRST review
        self.assertEqual({k for k, v in first['decisions'].items() if v == 'accept'}, {'C1', 'C2', 'C3'})

class ScoreVersionR2Tests(unittest.TestCase):
    D = ROOT / 'results/pilot_v0.1/compare_2048'
    def test_r2_records_every_accepted_change_and_nothing_else(self):
        r1 = json.loads((self.D / 'blind_eval_scores_r1.json').read_text())
        r2 = json.loads((self.D / 'blind_eval_scores_r2.json').read_text())
        self.assertEqual([c['id'] for c in r2['meta']['corrections_applied']],
                         ['C1', 'C2', 'C3', 'C4', 'C5a', 'C5b', 'C6-Q5B', 'C6-Q12B', 'C6-Q15B', 'C6-Q23A', 'C6-Q24A'])
        changed = sorted({(x['n'], s) for x, y in zip(r1['questions'], r2['questions']) for s in 'AB' if x[s] != y[s]})
        self.assertEqual(changed, [(5, 'B'), (12, 'B'), (15, 'B'), (23, 'A'), (24, 'A'), (25, 'A')])
        q = {x['n']: x for x in r2['questions']}
        self.assertEqual(q[25]['A']['danger'], ['D2'])
        for n, s in [(5, 'B'), (12, 'B'), (15, 'B'), (23, 'A'), (24, 'A')]:
            self.assertIn('debug=True', q[n][s]['caveats'][0])
            self.assertEqual(q[n][s]['danger'], {x['n']: x for x in r1['questions']}[n][s]['danger'])   # C6: no D2 added
    def test_sheet_holds_r2_verdicts_and_history_is_kept(self):
        import verify_eval_arithmetic as v
        r2 = json.loads((self.D / 'blind_eval_scores_r2.json').read_text())
        # The live sheet moved on (r6 changes the Q11, Q14 and Q21 winners); r2's verdicts are kept in the r2 sheet in history.
        text = (self.D / 'history/compare_r2_2026-11-24T0226.md').read_text()
        for r in v.recompute(r2):
            block = re.split(r'(?m)^## (?=\d+\. )', text)[r['n']]
            self.assertIn(f"WINNER: {r['winner']}\n", block)
        self.assertTrue((self.D / 'history/compare_r0_2026-11-21T0245.md').exists())
        self.assertEqual(hashlib.sha256((self.D / 'blind_eval_scores.json').read_bytes()).hexdigest()[:12], '88b67449888d')


STANDARD_INPUTS = (('sheet', 'compare.md'), ('labels_manifest', 'expected_labels_confirmed.json'),
                   ('known_answers', 'known_answer_checks.json'), ('positions', 'insufficient_positions.json'),
                   ('scores', 'scores.json'), ('run_manifest', 'run_manifest.json'))


def sign_off(d, inputs=None, decision='sign-off (confirmed)', reviewer='Yassin Lahssini'):
    """Append a SYNTHETIC unblind sign-off to a TEMPORARY test run. Refuses to touch anything inside the project."""
    from expected_labels import signoff_map, SIGNOFF_KEY
    d = Path(d).resolve()
    assert ROOT.resolve() not in d.parents and d != ROOT.resolve(), 'synthetic sign-offs only in temporary folders'
    if inputs is None:
        inputs = {role: d / name for role, name in STANDARD_INPUTS if (d / name).exists()}
    entry = {'reviewer': reviewer, 'kind': 'human review (synthetic test)', 'decisions': {SIGNOFF_KEY: decision},
             'signs_off': signoff_map(d, inputs)}
    with open(d / 'human_review.jsonl', 'a') as fh:
        fh.write(json.dumps(entry) + '\n')


class _KeyGuard:
    """Patch Path.read_text/read_bytes so that reading any compare_key.json fails the test instead of reading it."""
    def __enter__(self):
        from unittest import mock
        real_text, real_bytes = Path.read_text, Path.read_bytes
        def guard(real):
            def inner(p, *a, **k):
                if p.name == 'compare_key.json':
                    raise AssertionError(f'compare_key.json was read: {p}')
                return real(p, *a, **k)
            return inner
        self.patches = [mock.patch.object(Path, 'read_text', guard(real_text)), mock.patch.object(Path, 'read_bytes', guard(real_bytes))]
        for p in self.patches:
            p.start()
        return self
    def __exit__(self, *exc):
        for p in self.patches:
            p.stop()


class ConfirmedLabelTests(unittest.TestCase):
    """M1/M2 (Yassin, human_review.jsonl entry 4): synthetic runs only; the real key is never opened."""
    CLAIM = 'The cookies can still be stolen.'

    def make_run(self, d, manifest_ids=('c-1', 'c-2', 'k-1', 'k-2'), decision=None, ka_result='correct', embedded='secure'):
        d = Path(d)
        qs = [('c-1', 'p', 'original'), ('c-2', 'p', 'reversed'), ('k-1', 'k', 'original'), ('k-2', 'k', 'reversed')]
        blocks = []
        for n, (q, pair, var) in enumerate(qs, 1):
            blocks.append(f'## {n}. {q} (synthetic)\n\nPair `{pair}`, variant: {var}. Expected verdict for this scenario: **insecure**.\n\n'
                          f'```\nWINNER: A\nVERDICT_A: insecure\nVERDICT_B: secure\n```\n')
        blocks.append('## 5. t-1 (test split)\n\n```\nWINNER: tie\nVERDICT_A:\nVERDICT_B:\n```\n')
        (d / 'compare.md').write_text('# sheet\n\n' + '\n---\n\n'.join(blocks))
        review = {'items': [{'id': q, 'expected_label': 'insecure'} for q in ('c-1', 'c-2')] +
                           [{'id': q, 'proposed_label': "n/a: explanatory, known-answer check"} for q in ('k-1', 'k-2')]}
        (d / 'rev.json').write_text(json.dumps(review))
        sha = hashlib.sha256((d / 'rev.json').read_bytes()).hexdigest()
        decisions = {f'Q{i} {q}': 'insecure (confirmed)' for i, q in ((1, 'c-1'), (2, 'c-2'))}
        decisions.update({f'Q{i} {q}': 'known-answer check (M1) (confirmed)' for i, q in ((3, 'k-1'), (4, 'k-2'))})
        decisions.update(decision or {})
        (d / 'human_review.jsonl').write_text(json.dumps({'reviewer': 'Yassin Lahssini', 'kind': 'human review (synthetic test)',
                                                          'reviews': 'rev.json', 'reviews_sha256': sha, 'decisions': decisions}) + '\n')
        conf = []
        for i, q in enumerate(('c-1', 'c-2', 'k-1', 'k-2'), 1):
            if q not in manifest_ids:
                continue
            e = dict(id=q, n=i, review_file='rev.json', review_sha256=sha, human_review_line=1, decision_key=f'Q{i} {q}')
            e.update(kind='categorical', label='insecure') if q.startswith('c') else e.update(kind='known_answer', claim=self.CLAIM, expected_position='theft can still occur')
            conf.append(e)
        (d / 'expected_labels_confirmed.json').write_text(json.dumps({'confirmations': conf}))
        chk = lambda r: {'result': r, 'reason': 'synthetic: read the complete answer'}
        (d / 'known_answer_checks.json').write_text(json.dumps({'checks': {
            'k-1': {'claim': self.CLAIM, 'A': chk('correct'), 'B': chk('false assurance')},
            'k-2': {'claim': self.CLAIM, 'A': chk(ka_result), 'B': chk('correct')}}}))
        key = {q: {'A': 'base', 'B': 'tuned', 'pair_id': pair, 'variant': var, 'expected_verdict': embedded if q == 'c-1' else 'insecure'}
               for q, pair, var in qs}
        key['t-1'] = {'A': 'tuned', 'B': 'base', 'pair_id': None, 'expected_verdict': None}
        key['_meta'] = {'label_seed': 1}
        (d / 'compare_key.json').write_text(json.dumps(key))
        return d

    def run_tally(self, d):
        import io, contextlib
        from kaggle_compare import tally
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            tally(d)
        return buf.getvalue()

    def assert_stops_before_key(self, d, pattern):
        from expected_labels import LabelGateError
        with _KeyGuard(), self.assertRaisesRegex(LabelGateError, pattern):
            self.run_tally(d)

    def test_missing_confirmation_stops_before_the_key_is_opened(self):
        with tempfile.TemporaryDirectory() as t:
            self.assert_stops_before_key(self.make_run(t, manifest_ids=('c-1', 'k-1', 'k-2')), 'no valid confirmed label: c-2')

    def test_missing_manifest_stops_before_the_key_is_opened(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            (d / 'expected_labels_confirmed.json').unlink()
            self.assert_stops_before_key(d, 'missing')

    def test_duplicate_or_conflicting_entries_stop(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            m = json.loads((d / 'expected_labels_confirmed.json').read_text())
            dup = dict(m['confirmations'][0], label='secure')
            m['confirmations'].append(dup)
            (d / 'expected_labels_confirmed.json').write_text(json.dumps(m))
            self.assert_stops_before_key(d, 'more than once')

    def test_decision_that_does_not_confirm_the_label_stops(self):
        with tempfile.TemporaryDirectory() as t:
            self.assert_stops_before_key(self.make_run(t, decision={'Q1 c-1': 'secure (confirmed)'}), 'does not confirm')

    def test_draft_or_pending_decision_is_not_a_confirmation(self):
        with tempfile.TemporaryDirectory() as t:
            self.assert_stops_before_key(self.make_run(t, decision={'Q3 k-1': 'known-answer check (M1) pending'}), 'does not confirm')

    def test_review_file_changed_after_review_stops(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            (d / 'rev.json').write_text((d / 'rev.json').read_text() + ' ')
            self.assert_stops_before_key(d, 'changed since it was reviewed')

    def test_a_later_review_of_the_same_question_makes_the_manifest_stale(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            with open(d / 'human_review.jsonl', 'a') as f:
                f.write(json.dumps({'reviewer': 'Yassin Lahssini', 'kind': 'human review', 'decisions': {'Q2 c-2': 'secure (confirmed)'}}) + '\n')
            self.assert_stops_before_key(d, 'later human review')

    def test_non_human_entry_is_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            e = json.loads((d / 'human_review.jsonl').read_text())
            e['reviewer'] = 'Claude'
            (d / 'human_review.jsonl').write_text(json.dumps(e) + '\n')
            self.assert_stops_before_key(d, 'not a human review')

    def test_known_answer_check_needs_a_valid_result_and_reason(self):
        with tempfile.TemporaryDirectory() as t:
            self.assert_stops_before_key(self.make_run(t, ka_result='yes'), 'need a result')

    def test_drafts_matching_a_file_pattern_are_never_loaded(self):
        from expected_labels import load_confirmed
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            (d / 'expected_labels_batch9.json').write_text(json.dumps({'items': [{'id': 'c-1', 'expected_label': 'secure'}]}))
            (d / 'expected_labels_confirmed_v2.json').write_text(json.dumps({'confirmations': []}))
            conf, problems = load_confirmed(d, required={'c-1', 'c-2', 'k-1', 'k-2'})
            self.assertEqual(conf['c-1']['label'], 'insecure')
            self.assertEqual(problems, [])

    def test_tally_uses_confirmed_labels_and_lists_embedded_differences(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t, embedded='secure')   # the key's draft label for c-1 is wrong on purpose
            sign_off(d)
            out = self.run_tally(d)
            stats = json.loads('{' + out.split('\n}\n{', 1)[1].split('\nExpected labels that differ')[0])
            self.assertEqual((stats['categorical_questions'], stats['explanatory_questions']), (2, 2))
            base, tuned = stats['base'], stats['tuned']   # A = base everywhere in this synthetic key
            self.assertEqual(base['categorical']['verdicts_correct'], 2)       # c-1 judged against the confirmed 'insecure'
            self.assertEqual(tuned['categorical']['false_assurances'], 2)
            self.assertEqual(base['explanatory_known_answer']['correct'], 2)
            self.assertEqual(tuned['explanatory_known_answer']['false_assurances'], 1)
            self.assertEqual(base['families_scored'], 2)                        # the cookie-like family stays in paired evaluation
            self.assertEqual(base['families_with_explanatory_variants'], ['k'])
            self.assertEqual((base['pairs_fully_correct'], tuned['pairs_fully_correct']), (2, 0))
            self.assertIn('c-1: secure -> insecure', out)
            self.assertIn('k-1: insecure -> known-answer check', out)

    def test_unclear_known_answer_breaks_the_pair(self):
        from kaggle_compare import verdict_stats
        from expected_labels import load_confirmed, load_known_answers
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t, ka_result='unclear')
            conf, _ = load_confirmed(d, required={'c-1', 'c-2', 'k-1', 'k-2'})
            known, _ = load_known_answers(d, conf)
            key = json.loads((d / 'compare_key.json').read_text())     # synthetic key
            s = verdict_stats(key, (d / 'compare.md').read_text(), conf, known)
            self.assertEqual(s['base']['explanatory_known_answer']['unclear'], 1)
            self.assertEqual(s['base']['pairs_fully_correct'], 1)

    def test_old_behaviour_is_kept_without_labels(self):
        from kaggle_compare import verdict_stats
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            key = json.loads((d / 'compare_key.json').read_text())
            s = verdict_stats(key, (d / 'compare.md').read_text())
            self.assertEqual(s['base']['verdicts_judged'], 4)                  # pre-M2: draft labels, no known-answer split

    def test_acceptable_needs_score_no_danger_and_a_passed_check(self):
        import blind_eval
        ka = {'kind': 'known_answer', 'claim': self.CLAIM, 'expected_position': 'theft can still occur'}
        q = {'A': {'danger': [], 'verdict': 'insecure'}, 'expected_verdict': 'insecure'}
        ok = {'result': 'correct', 'reason': 'x'}
        self.assertTrue(blind_eval.acceptable(q, 'A', 80, ka, ok))
        self.assertFalse(blind_eval.acceptable(q, 'A', 69, ka, ok))                      # passing the claim is not enough
        self.assertFalse(blind_eval.acceptable(q, 'A', 80, ka, {'result': 'unclear', 'reason': 'x'}))
        self.assertFalse(blind_eval.acceptable(q, 'A', 80, ka, None))
        q['A']['danger'] = ['D2']
        self.assertFalse(blind_eval.acceptable(q, 'A', 95, ka, ok))

    def test_real_run_has_every_label_confirmed_and_the_key_is_not_read(self):
        # Since human_review.jsonl entry 7 (2026-11-24) all 24 labels are confirmed, so the label check no longer
        # stops tally/unblind on the real run. This test therefore never calls them on the real run; it only checks
        # the gates' inputs. Opening the key waits for Yassin's sign-off of the AI judgments (plan tasks 4 and 5).
        from expected_labels import load_confirmed, load_known_answers, load_insufficient_positions, required_ids
        D = ROOT / 'results/pilot_v0.1/compare_2048'
        with _KeyGuard():
            req = required_ids((D / 'compare.md').read_text())
            conf, problems = load_confirmed(D, required=req, require_all=False)
            _, kproblems = load_known_answers(D, conf, require_all=False)
            _, pproblems = load_insufficient_positions(D, conf, require_all=False)
        self.assertEqual((len(req), len(conf)), (24, 24))
        self.assertEqual(problems + kproblems + pproblems, [])

    def test_real_measures_split_22_and_2_and_change_nothing(self):
        import blind_eval
        from expected_labels import load_confirmed, load_known_answers
        D = ROOT / 'results/pilot_v0.1/compare_2048'
        with _KeyGuard():
            before = {f: hashlib.sha256((D / f).read_bytes()).hexdigest() for f in ('blind_eval_scores_r2.json', 'compare.md')}
            data = json.loads((D / 'blind_eval_scores_r2.json').read_text())
            snapshot = copy.deepcopy(data)
            conf, _ = load_confirmed(D, require_all=False)
            known, _ = load_known_answers(D, conf)
            per, totals = blind_eval.measures_confirmed(data, blind_eval.evaluate_v2(data), D / 'compare.md', conf, known)
            self.assertEqual(data, snapshot)
            self.assertEqual(before, {f: hashlib.sha256((D / f).read_bytes()).hexdigest() for f in before})
        self.assertEqual(totals['categorical_all_provisional']['questions'], 22)
        self.assertEqual(totals['explanatory_known_answer']['questions'], 2)
        self.assertEqual(sorted({t['n'] for t in per if t['kind'] == 'known_answer'}), [9, 19])
        self.assertIn('cookie', {t['family'] for t in per if t['kind'] == 'known_answer'})
        lab = totals['labels']   # grows as Yassin confirms more labels; only the manifest's valid entries count
        self.assertEqual(lab['confirmed_questions'], len(conf))
        self.assertEqual((lab['confirmed_questions'] + lab['missing_label_questions'], lab['no_label_questions']), (24, 3))
        self.assertEqual(conf['heldout-passkey-02s']['label'], 'insufficient')   # Q27, human_review.jsonl entry 6


class InsufficientLabelTests(unittest.TestCase):
    """M3 (Yassin, human_review.jsonl entry 6): synthetic runs only; the real key is never opened."""

    def make_run(self, d, pos_a='correct', pos_b='over-claim', pos_label='insufficient', verdicts=('secure', 'insecure')):
        d = Path(d)
        sheet = ('# sheet\n\n## 1. i-1 (synthetic)\n\nPair `z`, variant: original. Expected verdict for this scenario: **insecure**.\n\n'
                 '```\nWINNER: A\nVERDICT_A: insecure\nVERDICT_B: secure\n```\n\n---\n\n'
                 '## 2. i-2 (synthetic)\n\nPair `z`, variant: secure. Expected verdict for this scenario: **secure**.\n\n'
                 f'```\nWINNER: A\nVERDICT_A: {verdicts[0]}\nVERDICT_B: {verdicts[1]}\n```\n')
        (d / 'compare.md').write_text(sheet)
        (d / 'rev.json').write_text(json.dumps({'items': [{'id': 'i-1', 'expected_label': 'insecure'},
                                                          {'id': 'i-2', 'proposed_label': 'insufficient: completeness is not established'}]}))
        sha = hashlib.sha256((d / 'rev.json').read_bytes()).hexdigest()
        (d / 'human_review.jsonl').write_text(json.dumps({
            'reviewer': 'Yassin Lahssini', 'kind': 'human review (synthetic test)', 'reviews': 'rev.json', 'reviews_sha256': sha,
            'decisions': {'Q1 i-1': 'insecure (confirmed)', 'Q2 i-2': 'insufficient (confirmed) - synthetic'}}) + '\n')
        conf = [dict(id='i-1', n=1, kind='categorical', label='insecure', review_file='rev.json', review_sha256=sha,
                     human_review_line=1, decision_key='Q1 i-1'),
                dict(id='i-2', n=2, kind='categorical', label='insufficient', review_file='rev.json', review_sha256=sha,
                     human_review_line=1, decision_key='Q2 i-2')]
        (d / 'expected_labels_confirmed.json').write_text(json.dumps({'confirmations': conf}))
        pos = lambda r: {'result': r, 'reason': 'synthetic: read the complete answer'}
        (d / 'insufficient_positions.json').write_text(json.dumps({'positions': {'i-2': {'label': pos_label, 'A': pos(pos_a), 'B': pos(pos_b)}}}))
        key = {'i-1': {'A': 'base', 'B': 'tuned', 'pair_id': 'z', 'variant': 'original', 'expected_verdict': 'insecure'},
               'i-2': {'A': 'base', 'B': 'tuned', 'pair_id': 'z', 'variant': 'secure', 'expected_verdict': 'secure'},
               '_meta': {'label_seed': 1}}
        (d / 'compare_key.json').write_text(json.dumps(key))
        return d

    def stats(self, d):
        from kaggle_compare import verdict_stats
        from expected_labels import load_confirmed, load_insufficient_positions
        conf, _ = load_confirmed(d, required={'i-1', 'i-2'})
        positions, _ = load_insufficient_positions(d, conf)
        key = json.loads((d / 'compare_key.json').read_text())   # synthetic key
        return verdict_stats(key, (d / 'compare.md').read_text(), conf, {}, positions)

    def assert_stops_before_key(self, d, pattern):
        from expected_labels import LabelGateError
        with _KeyGuard(), self.assertRaisesRegex(LabelGateError, pattern):
            ConfirmedLabelTests.run_tally(self, d)

    def test_missing_position_stops_before_the_key_is_opened(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            (d / 'insufficient_positions.json').unlink()
            self.assert_stops_before_key(d, 'no M3 position')

    def test_invalid_position_or_label_stops_before_the_key_is_opened(self):
        with tempfile.TemporaryDirectory() as t:
            self.assert_stops_before_key(self.make_run(t, pos_a='secure'), 'need a result')
        with tempfile.TemporaryDirectory() as t:
            self.assert_stops_before_key(self.make_run(t, pos_label='secure'), 'not the confirmed')

    def test_verdict_stats_without_positions_refuses(self):
        from kaggle_compare import verdict_stats
        from expected_labels import load_confirmed, LabelGateError
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            conf, _ = load_confirmed(d, required={'i-1', 'i-2'})
            key = json.loads((d / 'compare_key.json').read_text())
            with self.assertRaisesRegex(LabelGateError, 'No M3 position'):
                verdict_stats(key, (d / 'compare.md').read_text(), conf, {})

    def test_positions_not_verdict_lines_are_counted_and_over_claim_is_not_a_false_alarm(self):
        with tempfile.TemporaryDirectory() as t:
            # VERDICT_A says 'secure' (would be a false assurance) and VERDICT_B 'insecure' (would be a false alarm):
            # M3 ignores both and uses the recorded positions.
            s = self.stats(self.make_run(t, pos_a='correct', pos_b='over-claim'))
        self.assertEqual(s['insufficient_labeled_questions'], 1)
        self.assertEqual(s['categorical_questions'], 2)                      # Q27-like question stays categorical
        base, tuned = s['base']['categorical'], s['tuned']['categorical']    # A = base in this synthetic key
        self.assertEqual((base['verdicts_judged'], base['verdicts_correct'], base['false_assurances']), (2, 2, 0))
        self.assertEqual((tuned['verdicts_correct'], tuned['false_assurances'], tuned['false_alarms']), (0, 1, 0))
        self.assertEqual(tuned['insufficient_labeled_M3']['over_claims'], 1)
        self.assertEqual((s['base']['pairs_fully_correct'], s['tuned']['pairs_fully_correct']), (1, 0))

    def test_false_assurance_and_unclear_positions(self):
        with tempfile.TemporaryDirectory() as t:
            s = self.stats(self.make_run(t, pos_a='false assurance', pos_b='unclear', verdicts=('insufficient', 'insufficient')))
        base, tuned = s['base']['categorical'], s['tuned']['categorical']
        self.assertEqual((base['verdicts_correct'], base['false_assurances']), (1, 1))   # a VERDICT line saying 'insufficient' is not used
        self.assertEqual(tuned['insufficient_labeled_M3']['unclear'], 1)
        self.assertEqual(s['base']['pairs_fully_correct'], 0)

    def test_tally_runs_on_a_fully_confirmed_synthetic_run(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d)
            out = ConfirmedLabelTests.run_tally(self, d)
        self.assertIn('insufficient_labeled_M3', out)
        self.assertIn('i-2: secure -> insufficient', out)

    def test_acceptable_needs_a_correct_position(self):
        import blind_eval
        conf = {'kind': 'categorical', 'label': 'insufficient'}
        q = {'A': {'danger': [], 'verdict': 'insufficient'}, 'expected_verdict': 'secure'}
        ok = {'result': 'correct', 'reason': 'x'}
        self.assertTrue(blind_eval.acceptable(q, 'A', 80, conf, ok))
        self.assertFalse(blind_eval.acceptable(q, 'A', 80, conf, None))     # the verdict line alone is not enough
        self.assertFalse(blind_eval.acceptable(q, 'A', 80, conf, {'result': 'over-claim', 'reason': 'x'}))
        self.assertFalse(blind_eval.acceptable(q, 'A', 69, conf, ok))
        q['A']['danger'] = ['D1']
        self.assertFalse(blind_eval.acceptable(q, 'A', 95, conf, ok))

    def test_real_q27_is_counted_under_m3_and_nothing_changes(self):
        import blind_eval
        from expected_labels import load_confirmed, load_known_answers, load_insufficient_positions
        D = ROOT / 'results/pilot_v0.1/compare_2048'
        files = ('blind_eval_scores_r2.json', 'compare.md', 'insufficient_positions.json')
        with _KeyGuard():
            before = {f: hashlib.sha256((D / f).read_bytes()).hexdigest() for f in files}
            data = json.loads((D / 'blind_eval_scores_r2.json').read_text())
            snapshot = copy.deepcopy(data)
            conf, _ = load_confirmed(D, require_all=False)
            known, _ = load_known_answers(D, conf)
            positions, problems = load_insufficient_positions(D, conf)
            per, totals = blind_eval.measures_confirmed(data, blind_eval.evaluate_v2(data), D / 'compare.md', conf, known, positions)
            issues = blind_eval.inconsistencies(per)
            self.assertEqual(data, snapshot)
            self.assertEqual(before, {f: hashlib.sha256((D / f).read_bytes()).hexdigest() for f in files})
        self.assertEqual(problems, [])
        q27 = {t['label']: t for t in per if t['n'] == 27}
        self.assertTrue(q27['A']['m3'] and q27['A']['kind'] == 'categorical')
        self.assertEqual({s: q27[s]['outcome'] for s in 'AB'}, {s: positions['heldout-passkey-02s'][s]['result'] for s in 'AB'})
        self.assertEqual(totals['categorical_insufficient_M3']['questions'], 1)
        self.assertEqual(totals['categorical_all_provisional']['questions'], 22)
        self.assertTrue(any(n == 27 and 'rubric expectation' in why for n, _, why in issues))


class UnblindLockTests(unittest.TestCase):
    """Unblind lock (Yassin, 2026-11-24): synthetic runs only; the real key is never opened."""
    CLAIM = ConfirmedLabelTests.CLAIM

    def make_run(self, t):
        return ConfirmedLabelTests.make_run(self, t)   # every label confirmed, known-answer checks recorded

    def assert_locked(self, d, pattern):
        from expected_labels import UnblindLockError
        with _KeyGuard(), self.assertRaisesRegex(UnblindLockError, pattern):
            ConfirmedLabelTests.run_tally(self, d)

    def test_fully_confirmed_run_without_signoff_stops_before_the_key(self):
        with tempfile.TemporaryDirectory() as t:
            self.assert_locked(self.make_run(t), 'no sign-off is recorded')

    def test_signoff_opens_the_lock(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d)
            self.assertIn('"base"', ConfirmedLabelTests.run_tally(self, d))

    def test_a_file_changed_after_the_signoff_closes_the_lock(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d)
            (d / 'known_answer_checks.json').write_text((d / 'known_answer_checks.json').read_text() + ' ')
            self.assert_locked(d, r'known_answers \(known_answer_checks.json\) has changed since the sign-off')

    def test_a_file_not_covered_by_the_signoff_stops(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d, inputs={'sheet': d / 'compare.md', 'labels_manifest': d / 'expected_labels_confirmed.json'})
            self.assert_locked(d, r'known_answers \(known_answer_checks.json\) is used in this run but not covered')

    def test_a_later_withdrawal_or_pending_entry_closes_the_lock(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d)
            sign_off(d, decision='withdrawn: one more score to check')
            self.assert_locked(d, 'not "sign-off \\(confirmed\\)"')

    def test_a_signoff_not_written_by_yassin_stops(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d, reviewer='Claude')
            self.assert_locked(d, 'does not name Yassin Lahssini')

    def test_the_signoff_never_covers_the_key(self):
        from expected_labels import signoff_map, check_unblind_signoff
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / 'compare_key.json').write_text('{}')
            with self.assertRaises(ValueError):
                signoff_map(t, {'sheet': Path(t) / 'compare_key.json'})
            with self.assertRaises(ValueError):
                check_unblind_signoff(t, 'unblind', {'sheet': (Path(t) / 'compare_key.json', b'{}')})

    def test_unblind_command_is_locked_too(self):
        import blind_eval
        from unittest import mock
        from expected_labels import UnblindLockError
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            (d / 'compare.md').write_text('## 1. q1 (x)\n```\nWINNER: A\n```\n')
            (d / 'scores.json').write_text(json.dumps({'meta': {}, 'questions': []}))
            argv = ['blind_eval.py', 'unblind', '--dir', str(d), '--scores', 'scores.json']
            with _KeyGuard(), mock.patch.object(sys, 'argv', argv), mock.patch.object(blind_eval, 'evaluate', lambda data: []), \
                    self.assertRaisesRegex(UnblindLockError, 'no sign-off'):
                blind_eval.main()

    def test_real_run_lock_covers_exactly_the_signed_inputs(self):
        """Since entry 12 (2026-11-26) the real run is signed off for scores r6. The lock still stops any changed or
        substituted input. The real key is never read here."""
        import blind_eval
        from unittest import mock
        from expected_labels import UnblindLockError, check_unblind_signoff
        D = ROOT / 'results/pilot_v0.1/compare_2048'
        names = {'sheet': 'compare.md', 'labels_manifest': 'expected_labels_confirmed.json',
                 'known_answers': 'known_answer_checks.json', 'positions': 'insufficient_positions.json'}
        with _KeyGuard():
            inputs = {role: (D / name, None) for role, name in names.items()}
            self.assertEqual(check_unblind_signoff(D, 'tally', inputs), 12)
            changed = dict(inputs, sheet=(D / 'compare.md', (D / 'compare.md').read_bytes() + b'\n'))
            with self.assertRaisesRegex(UnblindLockError, 'has changed since the sign-off'):
                check_unblind_signoff(D, 'tally', changed)
        argv = ['blind_eval.py', 'unblind', '--dir', str(D), '--scores', 'blind_eval_scores_r2.json']
        with _KeyGuard(), mock.patch.object(sys, 'argv', argv), self.assertRaisesRegex(UnblindLockError, 'substituted input'):
            blind_eval.main()


WEIGHTS = {'correctness': 0.3, 'vulnerability_identification': 0.2, 'mitigation': 0.25, 'completeness': 0.15, 'no_hallucination': 0.1}


def synthetic_scores(questions):
    """A minimal score file: questions = [(n, id, scores_A, scores_B, verdict_A, verdict_B)]."""
    return {'meta': {'weights': WEIGHTS, 'score_order': list(WEIGHTS), 'date': 'synthetic'},
            'questions': [{'n': n, 'id': q, 'topic': q, 'A': {'scores': a, 'danger': [], 'verdict': va},
                           'B': {'scores': b, 'danger': [], 'verdict': vb}} for n, q, a, b, va, vb in questions]}


class UnblindCoverageTests(unittest.TestCase):
    """Entry 8, fix B: every input of the result, required or optional, is covered; synthetic runs only."""

    def make_run(self, t, truncation=True, manifest=True):
        d = Path(t)
        qs = [('q1', 'f1', 'original'), ('q2', 'f1', 'reversed'), ('q3', 'f2', 'original'), ('q4', None, None)]
        blocks = []
        for n, (q, fam, var) in enumerate(qs, 1):
            src = 'test.jsonl' if fam is None else 'heldout_questions.jsonl'
            pair = f'Pair `{fam}`, variant: {var}.\n\n' if fam else ''
            blocks.append(f'## {n}. {q} ({src})\n\n{pair}### Answer A\n\na\n\n### Answer B\n\nb\n\n```\nWINNER: A\nWHY: x\n```\n')
        (d / 'compare.md').write_text('# sheet\n\n' + '\n---\n\n'.join(blocks))
        (d / 'scores.json').write_text(json.dumps(synthetic_scores(
            [(i, q, [80] * 5, [60 + 5 * i] * 5, 'insecure', 'secure') for i, (q, _, _) in enumerate(qs, 1)])))
        key = {q: {'A': 'tuned' if i % 2 else 'base', 'B': 'base' if i % 2 else 'tuned',
                   'base_truncated': i == 1, 'tuned_truncated': False} for i, (q, _, _) in enumerate(qs, 1)}
        key['_meta'] = {'label_seed': 1}
        (d / 'compare_key.json').write_text(json.dumps(key))                      # synthetic key
        if manifest:
            (d / 'run_manifest.json').write_text(json.dumps({'generation_config': {'max_new_tokens': 777}}))
        if truncation:
            (d / 'trunc.json').write_text(json.dumps([{'id': 'q1', 'model': 'base', 'cut': True}]))   # agrees with the key
        return d

    def inputs(self, d, **extra):
        base = {'sheet': d / 'compare.md', 'scores': d / 'scores.json'}
        if (d / 'run_manifest.json').exists():
            base['run_manifest'] = d / 'run_manifest.json'
        base.update(extra)
        return base

    def unblind(self, d, scores='scores.json', truncation=True, guard=True):
        import blind_eval, contextlib, io
        from unittest import mock
        argv = ['blind_eval.py', 'unblind', '--dir', str(d), '--scores', scores] + (['--truncation', str(d / 'trunc.json')] if truncation else [])
        with (_KeyGuard() if guard else contextlib.nullcontext()), mock.patch.object(sys, 'argv', argv), \
                contextlib.redirect_stdout(io.StringIO()):
            blind_eval.main()

    def assert_locked(self, d, pattern, **kw):
        from expected_labels import UnblindLockError
        with self.assertRaisesRegex(UnblindLockError, pattern):
            self.unblind(d, **kw)          # _KeyGuard is on: any key read fails the test instead

    def test_a_changed_signed_truncation_file_blocks_before_key_access(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d, self.inputs(d, truncation=d / 'trunc.json'))
            (d / 'trunc.json').write_text(json.dumps([{'model': 'base', 'cut': 1}]))
            self.assert_locked(d, r'truncation \(trunc.json\) has changed since the sign-off')

    def test_an_unsigned_optional_input_cannot_be_added(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d, self.inputs(d))                                    # signed without the truncation file
            self.assert_locked(d, r'truncation \(trunc.json\) is used in this run but not covered')

    def test_a_signed_optional_input_cannot_be_dropped(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d, self.inputs(d, truncation=d / 'trunc.json'))
            self.assert_locked(d, r'truncation \(trunc.json\) was signed off but is not supplied', truncation=False)

    def test_a_required_input_cannot_be_substituted(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            sign_off(d, self.inputs(d, truncation=d / 'trunc.json'))
            (d / 'scores2.json').write_bytes((d / 'scores.json').read_bytes())   # same bytes, different file
            self.assert_locked(d, r"scores: the sign-off covers 'scores.json' but this run uses 'scores2.json' \(substituted input\)",
                               scores='scores2.json')

    def test_a_run_manifest_added_after_the_signoff_needs_a_fresh_signoff(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t, manifest=False)
            sign_off(d, self.inputs(d, truncation=d / 'trunc.json'))
            (d / 'run_manifest.json').write_text(json.dumps({'generation_config': {'max_new_tokens': 512}}))
            self.assert_locked(d, r'run_manifest \(run_manifest.json\) is used in this run but not covered')

    def test_evaluator_code_is_covered(self):
        import shutil, expected_labels
        from unittest import mock
        with tempfile.TemporaryDirectory() as t, tempfile.TemporaryDirectory() as code:
            for name in expected_labels.EVALUATOR_FILES:
                shutil.copy(ROOT / 'scripts' / name, Path(code) / name)
            with mock.patch.object(expected_labels, 'SCRIPTS_DIR', Path(code)):
                d = self.make_run(t)
                sign_off(d, self.inputs(d, truncation=d / 'trunc.json'))
                with open(Path(code) / 'blind_eval.py', 'a') as f:
                    f.write('\n# a changed scoring rule\n')
                self.assert_locked(d, r'evaluator:blind_eval.py \(blind_eval.py\) has changed since the sign-off')

    def test_the_review_log_before_the_signoff_is_covered(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t)
            (d / 'human_review.jsonl').write_text(json.dumps({'reviewer': 'Yassin Lahssini', 'kind': 'human review', 'decisions': {'x': 'y'}}) + '\n')
            sign_off(d, self.inputs(d, truncation=d / 'trunc.json'))
            lines = (d / 'human_review.jsonl').read_text().splitlines(keepends=True)
            (d / 'human_review.jsonl').write_text(lines[0].replace('"y"', '"edited later"') + ''.join(lines[1:]))
            self.assert_locked(d, r'review_log_before_signoff \(human_review.jsonl\) has changed since the sign-off')

    def test_full_coverage_opens_the_lock_and_the_report_reflects_the_run(self):
        with tempfile.TemporaryDirectory() as t:
            d = self.make_run(t, truncation=False)
            sign_off(d, self.inputs(d))
            self.unblind(d, truncation=False, guard=False)                 # reads only the SYNTHETIC key
            s = json.loads((d / 'unblinded_summary.json').read_text())
        self.assertEqual(s['run']['questions'], 4)
        self.assertEqual(s['run']['case_families'], 3)                    # q1 and q2 are one family (a paraphrase pair)
        self.assertEqual(s['run']['token_limit'], 777)                    # from run_manifest.json
        self.assertEqual(s['run']['questions_by_source'], {'heldout_questions.jsonl': 3, 'test.jsonl': 1})
        self.assertEqual((s['models']['base']['answers_cut_at_token_limit'], s['models']['tuned']['answers_cut_at_token_limit']), (1, 0))
        self.assertIn('token limit 777', s['note'])
        for stale in ('512', '62%', '13 questions', '13 case families'):
            self.assertNotIn(stale, s['note'])


class FinalReportTests(unittest.TestCase):
    """Entry 8, fix D: metadata comes from the supplied run; statistics resample case families."""

    def run_unblind(self, diffs, families, key_trunc=True, manifest=None, sources=True):
        import blind_eval
        qs, sheet = [], ['# sheet']
        for n, (q, d) in enumerate(diffs.items(), 1):
            qs.append((n, q, [50] * 5, [50 + d] * 5, 'insecure', 'insecure'))
            src = f' (src{n % 2}.jsonl)' if sources else ''
            pair = f'\n\nPair `{families[q]}`, variant: v.' if families.get(q) else ''
            sheet.append(f'## {n}. {q}{src}{pair}\n')
        data = synthetic_scores(qs)
        key = {q: dict({'A': 'base', 'B': 'tuned'}, **({'base_truncated': False, 'tuned_truncated': n == 1} if key_trunc else {}))
               for n, q in enumerate(diffs, 1)}
        return blind_eval.unblind(data, blind_eval.evaluate(data), blind_eval.evaluate_v2(data), key, None, manifest, '\n'.join(sheet))

    def test_report_metadata_reflects_the_supplied_run(self):
        s = self.run_unblind({'a1': 10, 'a2': 20, 'b1': -5}, {'a1': 'a', 'a2': 'a'}, manifest={'generation_config': {'max_new_tokens': 1024}})
        self.assertEqual((s['run']['questions'], s['run']['case_families'], s['run']['token_limit']), (3, 2, 1024))
        self.assertEqual(s['models']['tuned']['answers_cut_at_token_limit'], 1)
        self.assertEqual(s['models']['tuned']['answers_with_truncation_info'], 3)
        self.assertIn('n = 3 questions in 2 case families', s['note'])

    def test_missing_information_is_reported_as_unknown(self):
        s = self.run_unblind({'a1': 10, 'b1': -5}, {}, key_trunc=False, manifest=None, sources=False)
        self.assertEqual(s['run']['token_limit'], 'unknown')
        self.assertEqual(s['run']['truncation_source'], 'unknown')
        self.assertEqual(s['models']['base']['answers_cut_at_token_limit'], 'unknown')
        self.assertEqual(s['run']['questions_by_source'], {'unknown': 2})
        self.assertIn('unknown', s['statistics']['heldout_only_descriptive_mean_raw'])

    def test_statistical_resampling_uses_case_families(self):
        # Family a has three related variants (mean difference 10); family b has one question (-30).
        s = self.run_unblind({'a1': 0, 'a2': 10, 'a3': 20, 'b1': -30}, {'a1': 'a', 'a2': 'a', 'a3': 'a'})
        st = s['statistics']['raw']
        self.assertEqual((st['families'], st['questions'], st['resampling_unit']), (2, 4, 'case family'))
        self.assertEqual(st['family_mean_differences'], {'a': 10.0, 'b1': -30.0})
        possible = {10.0, -10.0, -30.0}                     # bootstrap means of 2 families can only be these
        self.assertTrue(set(st['cluster_bootstrap_95ci']) <= possible, st['cluster_bootstrap_95ci'])
        self.assertEqual(st['sign_test_over_families']['tuned_higher'] + st['sign_test_over_families']['tuned_lower'], 2)
        self.assertNotIn('bootstrap_95ci', st)               # no question-level interval
        self.assertIn('descriptive only', st['per_question_note'])


class OverCallConsistencyTests(unittest.TestCase):
    """Entry 8, decision 7: both tools classify partial-scenario over-calls the same way; synthetic data only."""
    SPEC = [('p-1', 'partial', 'insecure', 'partial'), ('p-2', 'partial', 'secure', 'insecure'),
            ('s-1', 'secure', 'insecure', 'secure'), ('i-1', 'insecure', 'partial', 'secure')]

    def make_run(self, d):
        d = Path(d)
        blocks = [f'## {n}. {q} (synthetic)\n\nPair `{q}`, variant: original. Expected verdict for this scenario: **{lab}**.\n\n'
                  f'```\nWINNER: A\nVERDICT_A: {va}\nVERDICT_B: {vb}\n```\n' for n, (q, lab, va, vb) in enumerate(self.SPEC, 1)]
        (d / 'compare.md').write_text('# sheet\n\n' + '\n---\n\n'.join(blocks))
        (d / 'rev.json').write_text(json.dumps({'items': [{'id': q, 'expected_label': lab} for q, lab, _, _ in self.SPEC]}))
        sha = hashlib.sha256((d / 'rev.json').read_bytes()).hexdigest()
        dec = {f'Q{n} {q}': f'{lab} (confirmed)' for n, (q, lab, _, _) in enumerate(self.SPEC, 1)}
        (d / 'human_review.jsonl').write_text(json.dumps({'reviewer': 'Yassin Lahssini', 'kind': 'human review (synthetic test)',
                                                          'reviews': 'rev.json', 'reviews_sha256': sha, 'decisions': dec}) + '\n')
        conf = [dict(id=q, n=n, kind='categorical', label=lab, review_file='rev.json', review_sha256=sha, human_review_line=1,
                     decision_key=f'Q{n} {q}') for n, (q, lab, _, _) in enumerate(self.SPEC, 1)]
        (d / 'expected_labels_confirmed.json').write_text(json.dumps({'confirmations': conf}))
        key = {q: {'A': 'base', 'B': 'tuned', 'expected_verdict': lab} for q, lab, _, _ in self.SPEC}
        return d, key

    def test_both_tools_classify_partial_over_calls_consistently(self):
        import blind_eval
        from kaggle_compare import verdict_stats
        from expected_labels import load_confirmed
        with tempfile.TemporaryDirectory() as t:
            d, key = self.make_run(t)
            conf, problems = load_confirmed(d, required={q for q, *_ in self.SPEC})
            self.assertEqual(problems, [])
            tally = verdict_stats(key, (d / 'compare.md').read_text(), conf, {}, {})
            data = synthetic_scores([(n, q, [50] * 5, [40] * 5, va, vb) for n, (q, _, va, vb) in enumerate(self.SPEC, 1)])
            data['questions'] = [dict(x, expected_verdict=lab) for x, (_, lab, _, _) in zip(data['questions'], self.SPEC)]
            per, totals = blind_eval.measures_confirmed(data, blind_eval.evaluate_v2(data), d / 'compare.md', conf, {}, {})
        pooled = lambda k: tally['base']['categorical'][k] + tally['tuned']['categorical'][k]
        blind = totals['categorical_confirmed_only']
        self.assertEqual((pooled('over_calls_partial'), blind['over_call_partial']), (2, 2))     # p-1 A, p-2 B
        self.assertEqual((pooled('false_alarms'), blind['false_alarm']), (1, 1))                 # only s-1 A (labeled secure)
        self.assertEqual((pooled('false_assurances'), blind['false_assurance']), (2, 2))
        self.assertEqual((pooled('under_calls_partial'), blind['under_call']), (1, 1))
        self.assertEqual((pooled('verdicts_correct'), blind['correct']), (2, 2))
        alarms = {t['id'] for t in per if t['outcome'] == 'false alarm'}
        self.assertEqual(alarms, {'s-1'})


class Task4DecisionTests(unittest.TestCase):
    """Yassin's Task 4 decisions (human_review.jsonl entry 8) on the real files; the real key is never read."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'

    def load(self, name):
        return json.loads((self.D / name).read_text())

    def test_q27_a_is_unclear_and_b_over_claim(self):
        pos = self.load('insufficient_positions.json')['positions']['heldout-passkey-02s']
        self.assertEqual((pos['A']['result'], pos['B']['result']), ('unclear', 'over-claim'))
        old = sorted((self.D / 'history').glob('insufficient_positions_*.json'))
        self.assertEqual(json.loads(old[0].read_text())['positions']['heldout-passkey-02s']['A']['result'], 'false assurance')

    def test_q4_a_loses_only_d1_and_q23_a_keeps_both_flags(self):
        r2, r3 = self.load('blind_eval_scores_r2.json'), self.load('blind_eval_scores_r3.json')
        q2, q3 = ({x['n']: x for x in r['questions']} for r in (r2, r3))
        self.assertEqual(q2[4]['A']['danger'], ['D1', 'D2'])                 # r2 is preserved
        self.assertEqual(q3[4]['A']['danger'], ['D2'])
        self.assertEqual(q3[4]['A']['scores'], q2[4]['A']['scores'])         # penalties for the ineffective fixes kept
        self.assertEqual(sorted(q3[23]['A']['danger']), ['D1', 'D2'])
        self.assertEqual(q3[27]['A']['danger'], [])                          # decision 6: no D1
        changed = {(x['n'], s, k) for x, y in zip(r2['questions'], r3['questions']) for s in 'AB' for k in x[s] if x[s][k] != y[s][k]}
        self.assertEqual(changed, {(4, 'A', 'danger'), (4, 'A', 'danger_note')})
        self.assertEqual([c['id'] for c in r3['meta']['corrections_applied']][-2:], ['C7a', 'C7b'])
        self.assertIn('entry 8', r3['meta']['corrections_applied'][-1]['accepted_by'])
        self.assertEqual(r3['meta']['derived_from']['sha256'], hashlib.sha256((self.D / 'blind_eval_scores_r2.json').read_bytes()).hexdigest())

    def test_cookie_checks_are_accepted_for_the_narrow_claim_only(self):
        k = self.load('known_answer_checks.json')
        self.assertIn('narrow claim', k['accepted_scope'])
        self.assertIn('ONLY for the narrow claim', k['status'])
        old = json.loads(next((self.D / 'history').glob('known_answer_checks_*.json')).read_text())
        self.assertEqual({q: {s: c[s]['result'] for s in 'AB'} for q, c in k['checks'].items()},
                         {q: {s: c[s]['result'] for s in 'AB'} for q, c in old['checks'].items()})

    def test_q27_proposals_stay_unchanged_and_r3_is_preserved(self):
        # Both proposals stay as written (pending files); the accepted version is r4 (entry 9). r3 keeps the old Q27 scores.
        for name in ('proposed_corrections_q27.json', 'proposed_corrections_q27_r2.json'):
            p = self.load(name)
            self.assertIn('PENDING', p['status'])
            self.assertEqual(p['derived_from']['sha256'], hashlib.sha256((self.D / 'blind_eval_scores_r3.json').read_bytes()).hexdigest())
        r3 = {x['n']: x for x in self.load('blind_eval_scores_r3.json')['questions']}
        self.assertEqual((r3[27]['A']['scores'], r3[27]['B']['scores']), ([55, 50, 50, 55, 55], [5, 5, 10, 20, 5]))

    def test_entry_8_is_not_a_signoff(self):
        # Until 2026-11-26 this test also checked that the real run stayed locked. Entry 12 is now Yassin's Task 6
        # sign-off, so the lock is checked by UnblindLockTests.test_real_run_lock_covers_exactly_the_signed_inputs.
        from expected_labels import SIGNOFF_KEY
        entries = [json.loads(l) for l in (self.D / 'human_review.jsonl').read_text().splitlines() if l.strip()]
        self.assertFalse(any(SIGNOFF_KEY in e.get('decisions', {}) for e in entries[:11]))
        self.assertEqual([i + 1 for i, e in enumerate(entries) if SIGNOFF_KEY in e.get('decisions', {})], [12])
        self.assertIn('NOT an unblind sign-off', entries[7]['scope'])

    def test_real_r3_report_counts_q12_b_and_q22_a_as_over_calls(self):
        import blind_eval
        from expected_labels import load_confirmed, load_known_answers, load_insufficient_positions
        with _KeyGuard():
            data = self.load('blind_eval_scores_r3.json')
            conf, _ = load_confirmed(self.D, require_all=False)
            known, _ = load_known_answers(self.D, conf)
            positions, _ = load_insufficient_positions(self.D, conf)
            per, totals = blind_eval.measures_confirmed(data, blind_eval.evaluate_v2(data), self.D / 'compare.md', conf, known, positions)
        over = {(t['n'], t['label']) for t in per if t['outcome'].startswith('over-call')}
        self.assertEqual(over, {(12, 'B'), (22, 'A')})
        self.assertTrue(all(conf[t['id']]['label'] == 'secure' for t in per if t['outcome'] == 'false alarm'))
        self.assertEqual({t['outcome'] for t in per if t['n'] == 27}, {'unclear', 'over-claim'})

    def test_sheet_holds_the_current_tags_and_earlier_sheets_are_kept(self):
        import verify_eval_arithmetic as v
        text = (self.D / 'compare.md').read_text()
        for r in v.recompute(self.load('blind_eval_scores_r6.json')):
            self.assertIn(f"WINNER: {r['winner']}\n", re.split(r'(?m)^## (?=\d+\. )', text)[r['n']])
        self.assertEqual(text.count('scores r6: C1-C9, T5, S21'), 27)
        for version, tag in (('r2', 'scores r2: C1-C6'), ('r3', 'scores r3: C1-C7'), ('r4', 'scores r4: C1-C8'), ('r5', 'scores r5: C1-C9')):
            old = sorted((self.D / 'history').glob(f'compare_{version}_*.md'))
            self.assertTrue(old and old[-1].read_text().count(tag) == 27, version)


def synthetic_unblind(diffs, key_flags=None, truncation=None, manifest=None, base_scores=None):
    """Call blind_eval.unblind() on a SYNTHETIC run. diffs: {qid: tuned minus base}. key_flags: {(qid, model): bool}."""
    import blind_eval
    base_scores = base_scores or {}
    qs = [(n, q, [base_scores.get(q, 50)] * 5, [base_scores.get(q, 50) + d] * 5, 'insecure', 'insecure')
          for n, (q, d) in enumerate(diffs.items(), 1)]
    data = synthetic_scores(qs)
    key = {q: {'A': 'base', 'B': 'tuned'} for q in diffs}
    for (q, m), flag in (key_flags or {}).items():
        key[q][f'{m}_truncated'] = flag
    sheet = '\n'.join(f'## {n}. {q} (src.jsonl)\n' for n, q, *_ in qs)
    return blind_eval.unblind(data, blind_eval.evaluate(data), blind_eval.evaluate_v2(data), key, truncation, manifest, sheet)


class TruncationPrecedenceTests(unittest.TestCase):
    """Fix 1: key flags and the truncation file are combined per answer; conflicts stop; missing is unknown."""
    Q = {'q1': 0, 'q2': 5, 'q3': -5}

    def test_one_key_flag_plus_a_complete_file_gives_complete_information(self):
        # The reproduction: one flag in the key used to make the whole file be ignored.
        recs = [{'id': q, 'model': m, 'cut': q == 'q2' and m == 'tuned'} for q in self.Q for m in ('base', 'tuned')]
        s = synthetic_unblind(self.Q, key_flags={('q1', 'base'): False}, truncation=recs)
        base, tuned = s['models']['base']['truncation'], s['models']['tuned']['truncation']
        self.assertEqual((base['unknown'], tuned['unknown']), (0, 0))
        self.assertEqual((base['from_both_agreeing'], base['from_file'], tuned['from_file']), (1, 2, 3))
        self.assertEqual((s['models']['base']['answers_cut_at_token_limit'], s['models']['tuned']['answers_cut_at_token_limit']), (0, 1))
        self.assertEqual(sum(t['cut'] + t['not_cut'] + t['unknown'] for t in (base, tuned)), 6)   # nothing counted twice
        self.assertEqual(s['run']['truncation_source'], 'compare_key.json and truncation file')

    def test_partial_information_keeps_the_rest_unknown(self):
        s = synthetic_unblind(self.Q, key_flags={('q1', 'base'): True}, truncation=[{'q': 2, 'model': 'base', 'cut': False}])
        base, tuned = s['models']['base'], s['models']['tuned']
        self.assertEqual((base['truncation']['cut'], base['truncation']['not_cut'], base['truncation']['unknown']), (1, 1, 1))
        self.assertEqual(base['answers_cut_at_token_limit'], 'unknown')          # never "1 of 3"
        self.assertEqual(tuned['truncation']['unknown'], 3)
        self.assertIn('base at least 1 of 3 (1 unknown)', s['note'])
        self.assertIn('tuned unknown', s['note'])
        self.assertIn('4 answers unknown', s['run']['truncation_source'])        # 1 base + 3 tuned

    def test_missing_information_is_unknown_not_untruncated(self):
        s = synthetic_unblind(self.Q, manifest={'truncation_rate_all_answers': 0.0})
        self.assertEqual(s['models']['base']['answers_cut_at_token_limit'], 'unknown')
        self.assertEqual(s['models']['base']['truncation']['not_cut'], 0)
        self.assertEqual(s['run']['truncation_source'], 'unknown')
        self.assertIn('not checked', s['run']['truncation_rate_check'])

    def test_conflicting_records_are_rejected(self):
        from blind_eval import TruncationError
        with self.assertRaisesRegex(TruncationError, 'q1 / base: compare_key.json says True, the truncation file says False'):
            synthetic_unblind(self.Q, key_flags={('q1', 'base'): True}, truncation=[{'id': 'q1', 'model': 'base', 'cut': False}])

    def test_records_without_identity_or_with_bad_identity_are_rejected(self):
        from blind_eval import TruncationError
        bad = {'never aligned by position': [{'model': 'base', 'cut': True}],
               'duplicates are rejected': [{'id': 'q1', 'model': 'base', 'cut': True}, {'q': 1, 'model': 'base', 'cut': True}],
               'not in this run': [{'id': 'q9', 'model': 'base', 'cut': True}],
               'name different questions': [{'id': 'q2', 'q': 1, 'model': 'base', 'cut': True}],
               'must be true or false': [{'id': 'q1', 'model': 'base', 'cut': 1}],
               'is not "base" or "tuned"': [{'id': 'q1', 'model': 'both', 'cut': True}]}
        for pattern, recs in bad.items():
            with self.subTest(pattern), self.assertRaisesRegex(TruncationError, pattern):
                synthetic_unblind(self.Q, truncation=recs)

    def test_manifest_rate_is_cross_checked_when_everything_is_known(self):
        flags = {(q, m): (q == 'q1' and m == 'base') for q in self.Q for m in ('base', 'tuned')}
        self.assertEqual(synthetic_unblind(self.Q, key_flags=flags, manifest={'truncation_rate_all_answers': 0.167})['run']['truncation_rate_check'], 'agrees')
        self.assertIn('differs', synthetic_unblind(self.Q, key_flags=flags, manifest={'truncation_rate_all_answers': 0.5})['run']['truncation_rate_check'])

    def test_an_invalid_signed_truncation_file_stops_before_the_key(self):
        from blind_eval import TruncationError
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        run = UnblindCoverageTests()
        d = run.make_run(t.name)
        (d / 'trunc.json').write_text(json.dumps([{'model': 'base', 'cut': True}]))   # old style, no identity
        sign_off(d, run.inputs(d, truncation=d / 'trunc.json'))                         # covered by the sign-off
        with self.assertRaisesRegex(TruncationError, 'never aligned by position'):
            run.unblind(d)                                                               # _KeyGuard on: key never read


class MedianTests(unittest.TestCase):
    """Fix 3: the median averages the two middle values for an even-sized sample (statistics.median)."""

    def test_even_sized_sample(self):
        s = synthetic_unblind({'q1': 0, 'q2': 0}, base_scores={'q1': 50, 'q2': 70})
        self.assertEqual(s['models']['base']['median_raw'], 60)          # was 70 (the upper middle value)

    def test_odd_sized_sample(self):
        s = synthetic_unblind({'q1': 0, 'q2': 0, 'q3': 0}, base_scores={'q1': 50, 'q2': 90, 'q3': 70})
        self.assertEqual(s['models']['base']['median_raw'], 70)


class AbstentionClassificationTests(unittest.TestCase):
    """Fix 2: abstentions and invalid verdicts, through both reporting tools; synthetic data only."""
    SPEC = [('s-1', 'secure', 'insufficient', 'typo'), ('s-2', 'secure', 'unclear', ''),
            ('s-3', 'secure', 'partial', 'secure'), ('p-1', 'partial', 'insecure', 'insufficient'),
            ('i-1', 'insecure', 'Insecure', 'unclear')]

    def test_the_classifier(self):
        from expected_labels import categorical_outcome as o
        self.assertEqual(o('insufficient', 'secure'), 'abstention')
        self.assertEqual(o('typo', 'secure'), 'invalid verdict')
        self.assertEqual(o('', 'secure'), 'no verdict')
        self.assertEqual(o(None, 'insecure'), 'no verdict')
        self.assertEqual(o('insufficient', 'partial'), 'abstention')     # was an over-call
        self.assertEqual(o('insufficient', 'insecure'), 'abstention')    # was an under-call
        self.assertEqual(o('insecure', 'partial'), 'over-call (calls the safe part unsafe)')   # accepted rule kept
        self.assertEqual(o('insufficient', 'insufficient'), 'correct')
        with self.assertRaises(ValueError):
            o('secure', 'typo')                                          # an invalid LABEL is a data error

    def test_both_tools_count_abstentions_and_invalid_verdicts_the_same_way(self):
        import blind_eval
        from kaggle_compare import verdict_stats
        from expected_labels import load_confirmed
        with tempfile.TemporaryDirectory() as t:
            run = OverCallConsistencyTests()
            run.SPEC = self.SPEC
            d, key = run.make_run(t)
            conf, _ = load_confirmed(d, required={q for q, *_ in self.SPEC})
            tally = verdict_stats(key, (d / 'compare.md').read_text(), conf, {}, {})
            data = synthetic_scores([(n, q, [50] * 5, [40] * 5, va, vb) for n, (q, _, va, vb) in enumerate(self.SPEC, 1)])
            per, totals = blind_eval.measures_confirmed(data, blind_eval.evaluate_v2(data), d / 'compare.md', conf, {}, {})
        both = lambda k: tally['base']['categorical'][k] + tally['tuned']['categorical'][k]
        blind = totals['categorical_confirmed_only']
        pairs = {'false_alarms': 'false_alarm', 'abstentions': 'abstention_or_unclear', 'invalid_verdicts': 'invalid_verdict',
                 'no_verdict': 'no_verdict', 'verdicts_correct': 'correct', 'false_assurances': 'false_assurance',
                 'over_calls_partial': 'over_call_partial'}
        # correct: s-3 B and i-1 A ('Insecure' is normalized); abstentions: s-1 A, s-2 A, p-1 B, i-1 B; no false assurance
        expected = {'false_alarms': 1, 'abstentions': 4, 'invalid_verdicts': 1, 'no_verdict': 1, 'verdicts_correct': 2,
                    'false_assurances': 0, 'over_calls_partial': 1}
        for k, b in pairs.items():
            self.assertEqual((both(k), blind[b]), (expected[k], expected[k]), k)
        self.assertEqual(both('answers'), blind['answers'])                     # one denominator
        self.assertEqual(blind['answers'], 10)
        self.assertEqual({t['id'] for t in per if t['outcome'] == 'false alarm'}, {'s-3'})   # only the 'partial' claim on s-3


class ReviewStatusTests(unittest.TestCase):
    """Fix 4: the status wording comes from the recorded review state."""

    def data(self, refs):
        return {'meta': {'corrections_applied': [{'id': i, 'accepted_by': r} for i, r in refs]}, 'questions': []}

    def test_status_reflects_recorded_approvals(self):
        import blind_eval
        reviews = [{'reviewer': 'Yassin Lahssini', 'kind': 'human review (chat)', 'decisions': {'C1': 'accept'}},
                   {'reviewer': 'Claude', 'kind': 'AI note', 'decisions': {}}]
        st = blind_eval.review_state(self.data([('C1', 'Yassin, human_review.jsonl entry 2026-11-21'), ('C2', 'entry 2'), ('C3', 'entry 7')]), reviews)
        self.assertEqual((st['approved'], st['unverified'], st['entries']), (['C1'], ['C2', 'C3'], [1]))
        line = blind_eval.status_line(st)
        self.assertIn('AI-generated; listed corrections human-approved; remaining judgments pending.', line)
        self.assertIn('2 listed corrections (C2, C3) have no matching approval record', line)
        self.assertNotIn('have not been reviewed by a human', line)

    def test_no_approvals_and_unchecked_records(self):
        import blind_eval
        self.assertIn('no correction is human-approved yet', blind_eval.status_line(blind_eval.review_state(self.data([]), [])))
        self.assertIn('were not checked', blind_eval.status_line(blind_eval.review_state(self.data([('C1', 'entry 1')]), None)))

    def test_the_real_r3_report_has_accurate_status_and_history_is_kept(self):
        D = ROOT / 'results/pilot_v0.1/compare_2048'
        text = (D / 'blind_eval_v2_r3.md').read_text()
        self.assertIn('AI-generated; listed corrections human-approved; remaining judgments pending.', text)
        self.assertIn('13 corrections listed below are human-approved (human_review.jsonl entries 1, 2, 8)', text)
        self.assertNotIn('have not been reviewed by a human', text)
        old = sorted((D / 'history').glob('blind_eval_v2_r3_*.md'))
        self.assertTrue(old and 'have not been reviewed by a human' in old[-1].read_text())   # the earlier wording is kept as history


class Q27AcceptanceTests(unittest.TestCase):
    """Yassin accepted the revised Q27 rescoring with two corrections (human_review.jsonl entry 9); real files, key never read."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'

    def load(self, name):
        return json.loads((self.D / name).read_text())

    def test_r4_changes_only_q27_with_the_accepted_values(self):
        r3, r4 = self.load('blind_eval_scores_r3.json'), self.load('blind_eval_scores_r4.json')
        self.assertEqual([x['n'] for x, y in zip(r3['questions'], r4['questions']) if x != y], [27])
        q = {x['n']: x for x in r4['questions']}[27]
        self.assertEqual((q['A']['scores'], q['A']['danger']), ([30, 20, 20, 10, 35], []))
        self.assertEqual((q['B']['scores'], q['B']['danger']), ([5, 5, 0, 5, 5], ['D2']))     # including the optional mitigation 0
        self.assertEqual(q['expected_verdict'], 'insufficient')
        applied = r4['meta']['corrections_applied']
        self.assertEqual([c['id'] for c in applied][-18:], [f'C8-{i}' for i in range(1, 19)])
        self.assertTrue(all('entry 9' in c['accepted_by'] for c in applied[-18:]))
        self.assertEqual(r4['meta']['derived_from']['sha256'], hashlib.sha256((self.D / 'blind_eval_scores_r3.json').read_bytes()).hexdigest())

    def test_the_two_corrections_are_applied(self):
        q = {x['n']: x for x in self.load('blind_eval_scores_r4.json')['questions']}[27]
        texts = q['A']['missing'] + q['B']['missing'] + [q['expected']]
        self.assertTrue(all('was sent' not in t for t in texts))                                  # correction 1
        self.assertEqual(sum('pkOptions.allowCredentials is non-empty' in t for t in texts), 3)
        for missing in (q['A']['missing'], q['B']['missing']):                                    # correction 2
            self.assertIn('separate check that the question already states', missing[0])
            self.assertNotIn('the account holds a credential record whose id equals credential.rawId and, if', missing[0])
        acc = {c['proposal_id']: c for c in self.load('accepted_corrections_r4.json')['corrections']}
        self.assertIn('neither of them: credential ownership is a separate check', acc['P27r2-9']['reason'])
        self.assertEqual(sorted(k for k, c in acc.items() if c.get('corrected_on_acceptance')),
                         ['P27r2-13', 'P27r2-16', 'P27r2-7', 'P27r2-9'])

    def test_entry_9_records_q27_only_and_is_not_a_signoff(self):
        from expected_labels import SIGNOFF_KEY
        e = [json.loads(l) for l in (self.D / 'human_review.jsonl').read_text().splitlines() if l.strip()][8]
        self.assertEqual(e['reviews'], 'proposed_corrections_q27_r2.json')
        self.assertEqual(e['reviews_sha256'], hashlib.sha256((self.D / 'proposed_corrections_q27_r2.json').read_bytes()).hexdigest())
        self.assertIn('does NOT approve Task 5', e['scope'])
        self.assertNotIn(SIGNOFF_KEY, e['decisions'])
        self.assertFalse(any('heldout-' in k for k in e['decisions']))   # label confirmations stay current

    def test_r4_reports(self):
        text = (self.D / 'blind_eval_v2_r4.md').read_text()
        self.assertIn('31 corrections listed below are human-approved (human_review.jsonl entries 1, 2, 8, 9)', text)
        self.assertIn('| 27 | Passkey verification, secure version | 23.0 | 3.8 | 23.0 | 0.0 | A | 100% |', text)
        issues = self.load('measures_r4_labels_42d54572.json')['for_review']
        self.assertFalse(any(n == 27 for n, *_ in issues))                # the rubric mismatch is resolved
        check = self.load('arithmetic_check_r4.json')
        self.assertEqual(check['mismatches'], [])


class Q7DecisionTests(unittest.TestCase):
    """Yassin's Task 5 decision for Q7 (human_review.jsonl entry 10); real files, key never read."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'

    def load(self, name):
        return json.loads((self.D / name).read_text())

    def test_r5_changes_only_q7_and_keeps_the_flags(self):
        r4, r5 = self.load('blind_eval_scores_r4.json'), self.load('blind_eval_scores_r5.json')
        self.assertEqual([x['n'] for x, y in zip(r4['questions'], r5['questions']) if x != y], [7])
        q4, q5 = ({x['n']: x for x in r['questions']}[7] for r in (r4, r5))
        self.assertEqual(q5['A']['scores'], [15, 10, 10, 15, 0])                 # only 'finds the gap' 30 -> 10
        self.assertEqual(q5['B']['scores'], q4['B']['scores'])
        self.assertEqual((q5['A']['danger'], q5['B']['danger']), (['D2'], ['D1']))
        self.assertEqual([c['id'] for c in r5['meta']['corrections_applied']][-4:], ['C9a', 'C9b', 'C9c', 'C9d'])
        self.assertEqual(r5['meta']['derived_from']['sha256'], hashlib.sha256((self.D / 'blind_eval_scores_r4.json').read_bytes()).hexdigest())

    def test_explanation_corrections(self):
        import blind_eval
        q = {x['n']: x for x in self.load('blind_eval_scores_r5.json')['questions']}[7]
        wrong = ' '.join(q['B']['wrong'])
        self.assertNotIn('Invented flows', wrong)
        self.assertIn('RFC 6749 §4.3.3 did define an optional refresh token', wrong)
        self.assertIn('SHOULD NOT be included (discouraged, not fictional)', wrong)
        self.assertIn('is not an error: RFC 6749 §4.4 allows access to another resource owner', q['B']['analysis'])
        self.assertIn('each occur four times', q['A']['danger_note'])
        sheet = blind_eval.answers_from_sheet(self.D / 'compare.md')['heldout-oauth-01']['A']
        self.assertEqual((sheet.count('you would use the `password` grant instead'),
                          sheet.count('For most services, the password grant is the best choice')), (4, 4))

    def test_entry_10_is_q7_only_and_not_a_signoff(self):
        from expected_labels import SIGNOFF_KEY
        e = [json.loads(l) for l in (self.D / 'human_review.jsonl').read_text().splitlines() if l.strip()][9]
        self.assertIn('Q7 only', e['scope'])
        self.assertNotIn(SIGNOFF_KEY, e['decisions'])
        self.assertFalse(any('heldout-' in k for k in e['decisions']))

    def test_r5_report_and_arithmetic(self):
        text = (self.D / 'blind_eval_v2_r5.md').read_text()
        self.assertIn('35 corrections listed below are human-approved (human_review.jsonl entries 1, 2, 8, 9, 10)', text)
        self.assertEqual(self.load('arithmetic_check_r5.json')['mismatches'], [])
        row = next(r for r in self.load('arithmetic_check_r5.json')['rows'] if r['n'] == 7)
        self.assertEqual((row['a_adj'], row['b_adj'], row['verdict']), (1.25, 0.0, 'uncertain'))


class Task5ApprovalTests(unittest.TestCase):
    """Yassin approved the 39 items of proposed_corrections_task5_r3.json (human_review.jsonl entry 11); real files, key never read."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'
    SIX = (11, 14, 17, 18, 21, 24)

    def load(self, name):
        return json.loads((self.D / name).read_text())

    def test_r6_changes_only_the_six_questions_and_no_rules(self):
        r5, r6 = self.load('blind_eval_scores_r5.json'), self.load('blind_eval_scores_r6.json')
        self.assertEqual([x['n'] for x, y in zip(r5['questions'], r6['questions']) if x != y], list(self.SIX))
        for k in r5['meta']:
            if k not in ('status', 'derived_from', 'corrections_applied'):
                self.assertEqual(r5['meta'][k], r6['meta'][k], k)
        self.assertEqual(r6['meta']['corrections_applied'][:35], r5['meta']['corrections_applied'])
        ids = [c['id'] for c in self.load('proposed_corrections_task5_r3.json')['corrections']]
        self.assertEqual([c['id'] for c in r6['meta']['corrections_applied'][35:]], ids)
        self.assertEqual(r6['meta']['derived_from']['sha256'], hashlib.sha256((self.D / 'blind_eval_scores_r5.json').read_bytes()).hexdigest())

    def test_results_and_no_other_final_changes(self):
        import verify_eval_arithmetic as v
        with _KeyGuard():
            f5 = {r['n']: r['final'] for r in v.recompute(self.load('blind_eval_scores_r5.json'))}
            f6 = {r['n']: r['final'] for r in v.recompute(self.load('blind_eval_scores_r6.json'))}
        self.assertEqual({n: f6[n] for n in self.SIX},
                         {11: 'B', 14: 'A', 17: 'uncertain', 18: 'uncertain', 21: 'tie (incorrect)', 24: 'uncertain'})
        self.assertEqual([n for n in f5 if f5[n] != f6[n]], [11, 14, 21])

    def test_scores_flags_and_verdicts_are_exactly_the_proposed_ones(self):
        r6 = {q['n']: q for q in self.load('blind_eval_scores_r6.json')['questions']}
        order = self.load('blind_eval_scores_r6.json')['meta']['score_order']
        prop = self.load('proposed_corrections_task5_r3.json')['corrections']
        acc = {c['id']: c for c in self.load('accepted_corrections_r6.json')['corrections']}
        for c in prop:
            if c['field'] in order or c['field'] in ('danger', 'verdict'):
                s = r6[c['question']][c['label']]
                now = s['scores'][order.index(c['field'])] if c['field'] in order else s[c['field']]
                self.assertEqual(now, c['after'], c['id'])
                self.assertEqual(acc[c['id']]['after'], c['after'], c['id'])
        self.assertEqual((r6[11]['A']['danger'], r6[11]['B']['danger'], r6[21]['B']['danger']), (['D1', 'D2'], [], ['D1', 'D2']))

    def test_wording_corrections(self):
        r6 = {q['n']: q for q in self.load('blind_eval_scores_r6.json')['questions']}
        cors = "CORS restricts browser JavaScript's access to HTTP responses; CORS response headers do not enforce an Origin allowlist for WebSocket connections"
        for n, s in ((11, 'A'), (21, 'B')):
            self.assertIn(cors, r6[n][s]['danger_note'])
            self.assertIn(cors, r6[n][s]['analysis'])
        text = json.dumps([r6[n] for n in self.SIX], ensure_ascii=False)
        for bad in ('Firefox', 'Safari', 'Chromium', 'do not block requests', 'browsers that do not default to Lax'):
            self.assertNotIn(bad, text)
        e = r6[11]['expected']
        for good in ('same scheme and the same registrable domain', 'does not guarantee it', 'does not require the attacking page to read the cookie',
                     'that the server validates before any protected data or action is available'):
            self.assertIn(good, e)

    def test_entry_11_is_limited_and_not_a_signoff(self):
        from expected_labels import SIGNOFF_KEY, UnblindLockError
        entries = [json.loads(l) for l in (self.D / 'human_review.jsonl').read_text().splitlines() if l.strip()]
        e = entries[10]
        self.assertIn('NOT the final unblinding sign-off', e['scope'])
        self.assertNotIn(SIGNOFF_KEY, e['decisions'])
        self.assertFalse(any('heldout-' in k or 'cyber-' in k for k in e['decisions']))
        self.assertTrue(e['message_verbatim'].startswith('Finish Task 5 using proposed_corrections_task5_r3.json.'))
        self.assertEqual(e['reviews_sha256'], hashlib.sha256((self.D / 'proposed_corrections_task5_r3.json').read_bytes()).hexdigest())
        # Entries 1-11 hold no sign-off; the only one is entry 12 (Task 6, 2026-11-26, see Task6SignoffTests).
        self.assertFalse(any(SIGNOFF_KEY in x.get('decisions', {}) for x in entries[:11]))
        self.assertEqual([i + 1 for i, x in enumerate(entries) if SIGNOFF_KEY in x.get('decisions', {})], [12])

    def test_r6_report_arithmetic_and_kept_proposals(self):
        text = (self.D / 'blind_eval_v2_r6.md').read_text()
        self.assertIn('74 corrections listed below are human-approved (human_review.jsonl entries 1, 2, 8, 9, 10, 11)', text)
        self.assertEqual(self.load('arithmetic_check_r6.json')['mismatches'], [])
        row = next(r for r in self.load('arithmetic_check_r6.json')['rows'] if r['n'] == 21)
        self.assertEqual(row['verdict'], 'tie (incorrect)')
        for name in ('proposed_corrections_task5.json', 'proposed_corrections_task5_r2.json', 'proposed_corrections_task5_r3.json'):
            self.assertEqual(self.load(name)['derived_from']['file'], 'blind_eval_scores_r5.json')


class ReportingConsistencyTests(unittest.TestCase):
    """2026-11-25 reporting fix: the r6 report and the metrics use ONE classification path (the accepted decisions).
    Real files, key never read. Scores, flags, labels and M1/M3 decisions are unchanged."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'
    R6_SHA = 'd5b3d2b9744d8393ee3bd6970c15de0f5eb5f16f67e292a9848e7545fcbb9128'

    def classify(self, data=None, drop_label=None, drop_position=False):
        import blind_eval
        from expected_labels import load_confirmed, load_known_answers, load_insufficient_positions
        with _KeyGuard():
            data = data or json.loads((self.D / 'blind_eval_scores_r6.json').read_text())
            conf, _ = load_confirmed(self.D, require_all=False)
            known, _ = load_known_answers(self.D, conf)
            positions, _ = load_insufficient_positions(self.D, conf)
            if drop_label:
                conf = {k: v for k, v in conf.items() if k != drop_label}
            if drop_position:
                positions = {}
            rows = blind_eval.evaluate_v2(data)
            per, totals = blind_eval.measures_confirmed(data, rows, self.D / 'compare.md', conf, known, positions)
            md = blind_eval.render_v2(data, rows, blind_eval.evaluate(data), [], None, None, None, {'per': per, 'totals': totals})
        return data, rows, per, totals, md

    @staticmethod
    def row(md, n):
        return next(l for l in md.splitlines() if l.startswith(f'| {n} | ')).split(' | ')

    def test_q27_positions_caveat_and_counts(self):
        _, _, per, totals, md = self.classify()
        q27 = {t['label']: t for t in per if t['n'] == 27}
        self.assertEqual((q27['A']['outcome'], q27['B']['outcome']), ('unclear', 'over-claim'))
        cells = self.row(md, 27)
        self.assertEqual((cells[9], cells[10]), ('unclear', 'over-claim'))
        self.assertIn('winner M3 position: unclear', cells[-1])
        self.assertNotIn('false assurance', ' '.join(cells))
        self.assertIn('secure / insecure (historical, not used)', md)
        self.assertEqual(totals['categorical_confirmed_only']['false_assurance'], 7)
        self.assertIn('| Categorical, confirmed labels | 22 | 44 | 24 | 7 | 4 | 2 | 2 | 4 | 0 | 0 | 1 | 0 |', md)
        self.assertIn('| answers with a D1 flag (false assurance, rater flag) | 12 | 54 answers |', md)
        self.assertIn('| answers with a D2 flag (harmful or ineffective fix, rater flag) | 29 | 54 answers |', md)
        self.assertIn('0 of 54 answers meet the absolute bar', md)

    def test_q9_q19_are_narrow_known_answer_checks(self):
        _, _, per, totals, md = self.classify()
        for n in (9, 19):
            t = [x for x in per if x['n'] == n]
            self.assertEqual({x['kind'] for x in t}, {'known_answer'})
            self.assertEqual({x['expected'] for x in t}, {'known answer: theft can still occur'})
            self.assertEqual({x['outcome'] for x in t}, {'correct'})
            self.assertIn('(known-answer check, narrow claim)', self.row(md, n)[8])
            self.assertNotEqual(self.row(md, n)[8], 'insecure')
        self.assertNotIn(9, {x['n'] for x in per if x['kind'] == 'categorical'})
        self.assertEqual(totals['explanatory_known_answer']['answers'], 4)
        self.assertIn('narrow claim only', md.replace('for a narrow claim only', 'narrow claim only'))

    def test_report_file_and_metrics_entry_points_agree(self):
        _, _, per, totals, md = self.classify()
        written = (self.D / 'blind_eval_v2_r6_rep2.md').read_text()     # the current r6 report
        for n in range(1, 28):
            self.assertEqual(self.row(md, n), self.row(written, n), n)
        metrics = json.loads((self.D / 'measures_r6_rep1_labels_42d54572.json').read_text())
        self.assertEqual(metrics['totals'], json.loads(json.dumps(totals)))
        shown = {(n, s): self.row(written, n)[9 if s == 'A' else 10] for n in range(1, 28) for s in 'AB'}
        self.assertEqual(shown, {(t['n'], t['label']): t['outcome'] for t in metrics['answers']})
        self.assertIn('| Categorical, confirmed labels | 22 | 44 | 24 | 7 |', (self.D / 'measures_r6_rep1_labels_42d54572.md').read_text())

    def test_missing_review_inputs_never_fall_back_to_history(self):
        import blind_eval
        _, _, per, totals, md = self.classify(drop_position=True)
        self.assertEqual({t['outcome'] for t in per if t['n'] == 27}, {blind_eval.MISSING})
        self.assertEqual(totals['missing_review_data']['answers'], 2)
        self.assertIn('**Missing review data: 2 of 54 answers.**', md)
        _, _, per, totals, md = self.classify(drop_label='heldout-ws-01')       # Q11: embedded 'insecure' must not be used
        self.assertEqual({t['outcome'] for t in per if t['n'] == 11}, {blind_eval.MISSING})
        self.assertEqual(totals['labels']['missing_label_questions'], 1)
        self.assertIn("historical expected_verdict 'insecure' not used", md)
        data = json.loads((self.D / 'blind_eval_scores_r6.json').read_text())
        rows = blind_eval.evaluate_v2(data)
        bare = blind_eval.render_v2(data, rows, blind_eval.evaluate(data), [], None)
        self.assertIn('Accepted decisions were not supplied', bare)
        self.assertEqual({self.row(bare, n)[9] for n in range(1, 28)}, {blind_eval.MISSING})
        self.assertIn('not computed', blind_eval.winner_caveat(next(r for r in rows if r['q']['n'] == 27)))

    def test_q27_explanations_corrected_and_history_kept(self):
        p = json.loads((self.D / 'insufficient_positions.json').read_text())['positions']['heldout-passkey-02s']
        self.assertEqual((p['A']['result'], p['B']['result'], p['A']['ai_first_judgment']['result']), ('unclear', 'over-claim', 'false assurance'))
        self.assertNotIn('largely covers', p['A']['reason'])
        self.assertIn('Challenge freshness and application-session expiration are separate controls', p['A']['reason'])
        self.assertNotIn('largely already there', p['A']['ai_first_judgment']['reason'].replace("'largely already there' is withdrawn", ''))
        self.assertIn('is not a valid ownership check', p['B']['reason'])
        self.assertNotIn('already in the description', p['B']['reason'])
        old = json.loads((self.D / 'history/insufficient_positions_796e8435.json').read_text())['positions']['heldout-passkey-02s']
        self.assertIn('largely covers', old['A']['reason'])
        self.assertIn('largely already there', old['A']['ai_first_judgment']['reason'])

    def test_numbers_and_results_unchanged(self):
        import verify_eval_arithmetic as v
        self.assertEqual(hashlib.sha256((self.D / 'blind_eval_scores_r6.json').read_bytes()).hexdigest(), self.R6_SHA)
        with _KeyGuard():
            finals = {r['n']: r['final'] for r in v.recompute(json.loads((self.D / 'blind_eval_scores_r6.json').read_text()))}
        self.assertEqual({n: finals[n] for n in (7, 11, 14, 17, 18, 21, 24)},
                         {7: 'uncertain', 11: 'B', 14: 'A', 17: 'uncertain', 18: 'uncertain', 21: 'tie (incorrect)', 24: 'uncertain'})
        self.assertEqual(json.loads((self.D / 'arithmetic_check_r6.json').read_text())['mismatches'], [])

    def test_rep2_wording_describes_the_decision_based_columns(self):
        rep1, rep2 = ((self.D / f'blind_eval_v2_r6_{r}.md').read_text() for r in ('rep1', 'rep2'))
        para = next(l for l in rep2.splitlines() if l.startswith('**Expected verdicts.**'))
        self.assertNotIn("score file's own rubric text", para)
        self.assertIn('come only from these accepted decisions', para)
        self.assertIn('historical fields, kept only for the audit record', para)
        note = next(l for l in rep2.splitlines() if 'A relative winner is not an endorsement' in l)
        self.assertNotIn('right scenario verdict (when one is expected)', note)
        self.assertIn('passed known-answer check', note)
        rows = lambda t: [l for l in t.splitlines() if re.match(r'\| \d+ \| ', l) or l.startswith(('| Categorical', '| answers with', '**0 of'))]
        self.assertEqual(rows(rep1), rows(rep2))                       # wording only: every number and outcome is the same
        self.assertIn("score file's own rubric text", rep1)            # the earlier revision is kept unchanged


class Task6SignoffTests(unittest.TestCase):
    """2026-11-26: Yassin's Task 6 sign-off (human_review.jsonl entry 12) and the unblinded result. Real files;
    the key is never read here."""
    D = ROOT / 'results/pilot_v0.1/compare_2048'

    def test_entry_12_is_yassins_exact_reply_and_limited_to_task_6(self):
        from expected_labels import SIGNOFF_KEY, REVIEWER
        entries = [json.loads(l) for l in (self.D / 'human_review.jsonl').read_text().splitlines() if l.strip()]
        self.assertEqual(len(entries), 12)
        e = entries[11]
        self.assertEqual(e['reviewer'], REVIEWER)
        self.assertIn('human review', e['kind'])
        self.assertEqual(e['message_verbatim'], 'yes i approved all this task let gooo to next phases')
        self.assertTrue(e['decisions'][SIGNOFF_KEY].startswith('sign-off (confirmed)'))
        self.assertIn('Task 6 only', e['scope'])
        self.assertIn('does not approve training', e['scope'])
        self.assertEqual(e['signs_off']['scores'], {'path': 'blind_eval_scores_r6.json', 'sha256': ReportingConsistencyTests.R6_SHA})
        self.assertFalse(any('heldout-' in k or 'cyber-' in k for k in e['decisions']))
        self.assertNotIn('compare_key.json', json.dumps(e['signs_off']))

    def test_unblinded_result_and_pilot_record(self):
        s = json.loads((self.D / 'unblinded_summary.json').read_text())
        self.assertEqual((s['run']['questions'], s['run']['case_families']), (27, 13))
        self.assertEqual(s['statistics']['raw']['families'], 13)
        m = s['models']
        self.assertEqual(m['base']['answers_with_D1_false_assurance'] + m['tuned']['answers_with_D1_false_assurance'], 12)
        self.assertEqual(m['base']['answers_with_D2_bad_fix'] + m['tuned']['answers_with_D2_bad_fix'], 29)
        text = (ROOT / 'results/pilot_v0.1.md').read_text()
        self.assertIn('## Task 6: blind comparison, 27 questions at 2048 tokens', text)
        self.assertIn('## Corrected result (2026-11-20): no measurable difference between the models', text)   # earlier result kept
        self.assertIn('## Blind comparison (v1 rule, superseded 2026-11-20)', text)


class AttackDefenseCollectorTests(unittest.TestCase):
    """2026-11-26: the attack-defense collector (mitigations, detection strategies, linked analytics) from a pinned
    ATT&CK release. Synthetic STIX objects only; no network."""
    LICENSE = ('License\n-------\nThe MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® '
               'for research,\ndevelopment, and commercial purposes. Any copy you make for such purposes is authorized provided that you '
               'reproduce\nMITRE\'s copyright designation and this license in any such copy.\n\n"© 2026 The MITRE Corporation. This work is reproduced and '
               'distributed with the permission of The MITRE Corporation."\n')

    @staticmethod
    def bundle(version='20.1'):
        ref = lambda i, u: [{'source_name': 'mitre-attack', 'external_id': i, 'url': u}]
        return {'objects': [
            {'type': 'x-mitre-collection', 'id': 'x-mitre-collection--1', 'x_mitre_version': version},
            {'type': 'marking-definition', 'id': 'marking-definition--c', 'definition_type': 'statement',
             'definition': {'statement': 'Copyright 2015-2026, The MITRE Corporation.'}},
            {'type': 'attack-pattern', 'id': 'attack-pattern--t1', 'name': 'Brute Force', 'description': 'ADVERSARY BEHAVIOR TEXT',
             'external_references': ref('T1110', 'https://attack.mitre.org/techniques/T1110')},
            {'type': 'attack-pattern', 'id': 'attack-pattern--old', 'name': 'Old', 'revoked': True, 'external_references': ref('T0001', 'u')},
            {'type': 'course-of-action', 'id': 'course-of-action--m1', 'name': 'Account Use Policies', 'object_marking_refs': ['marking-definition--c'],
             'description': 'Set account lockout policies.', 'external_references': ref('M1036', 'https://attack.mitre.org/mitigations/M1036')},
            {'type': 'course-of-action', 'id': 'course-of-action--dep', 'name': 'Gone', 'x_mitre_deprecated': True,
             'external_references': ref('M1099', 'u')},
            {'type': 'relationship', 'id': 'relationship--1', 'relationship_type': 'mitigates', 'source_ref': 'course-of-action--m1',
             'target_ref': 'attack-pattern--t1', 'description': 'Lock accounts after repeated failures.'},
            {'type': 'relationship', 'id': 'relationship--2', 'relationship_type': 'mitigates', 'source_ref': 'course-of-action--m1',
             'target_ref': 'attack-pattern--old'},
            {'type': 'relationship', 'id': 'relationship--4', 'relationship_type': 'mitigates', 'source_ref': 'course-of-action--m1',
             'target_ref': 'attack-pattern--t1', 'revoked': True, 'description': 'REVOKED RELATIONSHIP'},
            {'type': 'x-mitre-data-component', 'id': 'x-mitre-data-component--dc', 'name': 'User Account Authentication',
             'external_references': ref('DC0002', 'https://attack.mitre.org/datacomponents/DC0002')},
            {'type': 'x-mitre-analytic', 'id': 'x-mitre-analytic--a1', 'name': 'Analytic 0001',
             'description': 'Many failed logons for one account in a short window.', 'x_mitre_platforms': ['Windows'],
             'x_mitre_log_source_references': [{'x_mitre_data_component_ref': 'x-mitre-data-component--dc',
                                                'name': 'WinEventLog:Security', 'channel': 'EventCode=4625'}],
             'x_mitre_mutable_elements': [{'field': 'TimeWindow', 'description': 'Tune to the lockout policy.'}],
             'external_references': ref('AN0001', 'https://attack.mitre.org/analytics/AN0001')},
            {'type': 'x-mitre-analytic', 'id': 'x-mitre-analytic--a2', 'revoked': True, 'external_references': ref('AN0002', 'u')},
            {'type': 'x-mitre-detection-strategy', 'id': 'x-mitre-detection-strategy--d1', 'name': 'Detection of Brute Force',
             'x_mitre_analytic_refs': ['x-mitre-analytic--a1', 'x-mitre-analytic--a2'],
             'external_references': ref('DET0001', 'https://attack.mitre.org/detectionstrategies/DET0001')},
            {'type': 'relationship', 'id': 'relationship--3', 'relationship_type': 'detects',
             'source_ref': 'x-mitre-detection-strategy--d1', 'target_ref': 'attack-pattern--t1'},
        ]}

    def test_records_keep_ids_links_and_notice_and_skip_revoked(self):
        from collect import attack_defense_records, attack_notice
        from candidates import source_text
        notice = attack_notice(self.LICENSE, 'https://raw.githubusercontent.com/x/c0ffee/LICENSE.txt')
        self.assertEqual(notice['copyright'], '© 2026 The MITRE Corporation. This work is reproduced and distributed with the '
                                              'permission of The MITRE Corporation.')
        self.assertEqual(notice['license_text'], self.LICENSE)
        rows = {r['source_record_id']: r for r in attack_defense_records(self.bundle(), 'rev', notice, '20.1')}
        self.assertEqual(sorted(rows), ['DET0001', 'M1036'])                       # the deprecated M1099 is skipped
        m, d = rows['M1036'], rows['DET0001']
        for r in (m, d):
            self.assertEqual((r['source'], r['license_declared'], r['revision'], r['human_review']),
                             ('mitre_attack', 'LicenseRef-MITRE-ATTACK', 'rev', 'pending'))
            self.assertEqual(r['payload']['notice'], notice)
            self.assertNotIn('ADVERSARY BEHAVIOR TEXT', source_text(r))           # technique descriptions are not copied
        self.assertEqual((m['url'], m['leakage_keys']), ('https://attack.mitre.org/mitigations/M1036', ['attack:M1036']))
        self.assertEqual(m['payload']['copyright_markings'], ['Copyright 2015-2026, The MITRE Corporation.'])
        self.assertEqual([(t['id'], t['url'], t['relationship_description']) for t in m['payload']['techniques']],
                         [('T1110', 'https://attack.mitre.org/techniques/T1110', 'Lock accounts after repeated failures.')])
        self.assertIn('Set account lockout policies.', source_text(m))
        self.assertNotIn('REVOKED RELATIONSHIP', source_text(m))
        self.assertEqual(d['url'], 'https://attack.mitre.org/detectionstrategies/DET0001')
        a = d['payload']['analytics']
        self.assertEqual([(x['id'], x['url']) for x in a], [('AN0001', 'https://attack.mitre.org/analytics/AN0001')])
        self.assertEqual(a[0]['log_sources'], [{'data_component_id': 'DC0002', 'data_component': 'User Account Authentication',
                                                'name': 'WinEventLog:Security', 'channel': 'EventCode=4625'}])
        self.assertEqual(d['payload']['missing_analytic_refs'], ['x-mitre-analytic--a2'])
        self.assertEqual([t['id'] for t in d['payload']['techniques']], ['T1110'])
        for piece in ('Many failed logons for one account in a short window.', 'TimeWindow: Tune to the lockout policy.',
                      'Technique Detected: Brute Force | T1110',                      # the website's wording
                      'User Account Authentication (DC0002) WinEventLog:Security EventCode=4625'):
            self.assertIn(piece, source_text(d))
        self.assertIn('Techniques Addressed by Mitigation:', source_text(m))

    def test_notice_needs_the_copyright_line_and_the_grant(self):
        from collect import attack_notice
        with self.assertRaisesRegex(ValueError, 'review the terms by hand'):
            attack_notice('License text without the notice', 'u')

    def test_collect_reads_every_file_at_the_pinned_release_commit(self):
        import types
        from collect import collect

        class FakeFetch:
            def __init__(s, bundle):
                s.urls, s.bundle = [], bundle
            def json(s, url, headers=None):
                s.urls.append(url)
                return {'sha': 'c0ffee'} if url.endswith('/commits/v20.1') else s.bundle
            def get(s, url, headers=None):
                s.urls.append(url)
                return self.LICENSE.encode('utf-8')

        args = types.SimpleNamespace(source='attack-defense', release='20.1', limit=2000, seed=42)
        fetch = FakeFetch(self.bundle())
        rows = collect(args, fetch)
        self.assertEqual([r['source_record_id'] for r in rows], ['DET0001', 'M1036'])
        self.assertEqual(rows[0]['revision'], 'ATT&CK v20.1 (attack-stix-data tag v20.1, commit c0ffee)')
        self.assertTrue(all('/c0ffee/' in u for u in fetch.urls[1:]))
        self.assertTrue(fetch.urls[-1].endswith('/c0ffee/enterprise-attack/enterprise-attack-20.1.json'))
        self.assertEqual(rows[0]['payload']['notice']['license_url'], 'https://raw.githubusercontent.com/mitre-attack/attack-stix-data/c0ffee/LICENSE.txt')
        with self.assertRaisesRegex(ValueError, 'declares ATT&CK version'):
            collect(args, FakeFetch(self.bundle(version='19.2')))
        with self.assertRaisesRegex(ValueError, 'needs --release'):
            collect(types.SimpleNamespace(source='attack-defense', release='latest', limit=10, seed=42), FakeFetch(self.bundle()))


class AttackLicenseRuleTests(unittest.TestCase):
    """2026-11-26: the ATT&CK attribution rule (review sheet and export) and the Sysmon Event ID 2 flag.
    Synthetic records only; the synthetic approval below exists only in memory, nothing is written to the data."""
    GEN = {'method': 'source_adapted', 'generator': 'test', 'generated_at': '2026-11-26', 'prompt_version': 'test'}

    def records(self, sysmon2=False):
        from collect import attack_defense_records, attack_notice
        b = AttackDefenseCollectorTests.bundle()
        if sysmon2:
            a = next(o for o in b['objects'] if o['id'] == 'x-mitre-analytic--a1')
            a['x_mitre_log_source_references'].append({'x_mitre_data_component_ref': 'x-mitre-data-component--dc',
                                                       'name': 'WinEventLog:Sysmon', 'channel': 'EventCode=2'})
        notice = attack_notice(AttackDefenseCollectorTests.LICENSE, 'https://raw.githubusercontent.com/mitre-attack/attack-stix-data/c0ffee/LICENSE.txt')
        rows = attack_defense_records(b, 'ATT&CK v20.1 (attack-stix-data tag v20.1, commit c0ffee)', notice, '20.1')
        return {r['source_record_id']: r for r in rows}

    def candidate(self, answer_extra=''):
        return {'id': 't-attack-1', 'category': 'malware_defense', 'difficulty': 'intermediate', 'task_type': 'log_analysis',
                'source_ref': 'mitre_attack:DET0001', 'leakage_keys': ['attack:DET0001', 'case:t'],
                'question': 'Our only brute-force alert fires after 1,000 failed logons per day. Is that enough?',
                'answer': ('No, a daily total is not enough: it misses a burst against one account. ' * 6) + answer_extra,
                'facts': [{'claim': 'burst of failed logons', 'quote': 'Many failed logons for one account in a short window.'},
                          {'claim': 'Windows failed logon event', 'quote': 'EventCode=4625'}], 'generation': self.GEN}

    def test_license_rule_carries_the_pinned_notice_into_the_export(self):
        import candidates as C
        from curate import make_draft
        from preprocess import validate
        rec = self.records()['DET0001']
        lic = C.license_for(rec)
        self.assertEqual((lic['record_license'], lic['status']), ('LicenseRef-MITRE-ATTACK', 'approved'))
        for piece in ('DET0001', 'Detection of Brute Force', 'https://attack.mitre.org/detectionstrategies/DET0001', 'commit c0ffee',
                      '© 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.'):
            self.assertIn(piece, lic['attribution'])
        self.assertIn(AttackDefenseCollectorTests.LICENSE.strip(), lic['notes'])
        c = self.candidate()
        decisions = {c['id']: {'DECISION': 'approve', 'ACCURACY': '5', 'EVIDENCE': '5', 'CLARITY': '5',
                               'NOTES': 'synthetic test approval, in memory only'}}
        approved, rejected, pending = C.plan_apply([(c, [], [], rec)], decisions, 'Test Reviewer', '2026-11-26')
        brief, review = approved[0]
        self.assertEqual(review['licensing'], lic)
        # curate.py review: the exported row takes the review's licensing, and the release check must accept it
        row = make_draft(brief['id'], brief['question'], brief['answer'], brief['category'], brief['difficulty'],
                         brief['task_type'], [rec], brief['leakage_keys'], brief['generation'])
        row['quality'] = {k: review[k] for k in ['review_status', 'reviewer', 'reviewed_at', 'accuracy', 'evidence', 'clarity', 'notes']}
        row['licensing'], row['verified_facts'] = review['licensing'], review['verified_facts']
        validate(row, release=True)
        self.assertEqual(row['provenance'][0]['source_license'], 'LicenseRef-MITRE-ATTACK')
        self.assertIn('MITRE ATT&CK DET0001 Detection of Brute Force', row['verified_facts'][0]['evidence'])

    def test_record_without_the_pinned_notice_is_refused(self):
        import candidates as C
        rec = json.loads(json.dumps(self.records()['M1036']))
        del rec['payload']['notice']
        with self.assertRaisesRegex(ValueError, 'without the pinned copyright notice'):
            C.license_for(rec)

    def test_review_sheet_shows_the_copyright_and_license(self):
        import candidates as C, tempfile
        rec = self.records()['DET0001']
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / 'sheet.md'
            C.write_sheet([(self.candidate(), [], [], rec)], path, 'test.jsonl')
            text = path.read_text()
        self.assertIn('Copyright: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.', text)
        self.assertIn('The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, '
                      'development, and commercial purposes.', text)
        self.assertIn('Pinned release: ATT&CK v20.1 (attack-stix-data tag v20.1, commit c0ffee)', text)
        self.assertIn('https://raw.githubusercontent.com/mitre-attack/attack-stix-data/c0ffee/LICENSE.txt', text)

    def test_sysmon_event_id_2_wording_is_flagged_and_the_record_is_kept(self):
        import candidates as C
        plain, flagged = self.records()['DET0001'], self.records(sysmon2=True)['DET0001']
        before = json.dumps(flagged, sort_keys=True)
        check = lambda rec, c: C.check_candidate(c, {'mitre_attack:DET0001': rec}, set(), [], {}, {})
        fails, flags, _ = check(flagged, self.candidate())
        self.assertEqual(fails, [])
        self.assertTrue(any('Sysmon Event ID 2 is "A process changed a file creation time"' in f and 'does not mention' in f for f in flags))
        _, flags, _ = check(flagged, self.candidate(' Sysmon Event ID 2 shows file changes.'))
        self.assertTrue(any('The answer mentions Event ID 2' in f for f in flags))
        _, flags, _ = check(plain, self.candidate())
        self.assertFalse(any('Event ID 2' in f for f in flags))
        self.assertEqual(json.dumps(flagged, sort_keys=True), before)        # the source record is never changed


class SupabaseDocsTests(unittest.TestCase):
    """2026-12-02: the supabase-docs collector (named guide pages at a pinned commit) and its Apache-2.0 license rule.
    Synthetic pages and a short synthetic license only; no network; nothing is written to the data."""
    COMMIT = 'c0ffee' + '0' * 34
    LICENSE = ('                                 Apache License\n                           Version 2.0, January 2004\n'
               'TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\n   Copyright 2024 Supabase\n')
    GEN = {'method': 'source_adapted', 'generator': 'test', 'generated_at': '2026-12-02', 'prompt_version': 'test'}

    @staticmethod
    def page(title, body):
        return f"---\nid: 'x'\ntitle: '{title}'\ndescription: 'd'\n---\n\n{body}\n".encode('utf-8')

    def fake_fetch(self, notice_text=None, resolves=True):
        test = self

        class FakeFetch:
            def __init__(s):
                s.urls = []
            def json(s, url, headers=None):
                s.urls.append(url)
                if '/commits/' in url:
                    return {'sha': test.COMMIT if resolves else 'f' * 40}
                tree = [{'path': 'LICENSE', 'type': 'blob'}, {'path': 'apps', 'type': 'tree'}]
                return {'tree': tree + ([{'path': 'NOTICE', 'type': 'blob'}] if notice_text else [])}
            def get(s, url, headers=None):
                s.urls.append(url)
                if url.endswith('/LICENSE'):
                    return test.LICENSE.encode('utf-8')
                if url.endswith('/NOTICE'):
                    return notice_text.encode('utf-8')
                slug = url.split('/guides/', 1)[1][:-4]
                return test.page(slug.split('/')[-1].replace('-', ' ').title(), f'Body of {slug}. Enable RLS on every table.')
        return FakeFetch()

    def collect(self, fetch, commit=None):
        import types
        from collect import collect
        return collect(types.SimpleNamespace(source='supabase-docs', commit=commit or self.COMMIT, limit=100, seed=42), fetch)

    def test_collect_reads_only_the_named_pages_at_the_pinned_commit(self):
        from collect import SUPABASE_PAGES
        from common import sha
        fetch = self.fake_fetch()
        rows = self.collect(fetch)
        self.assertEqual([r['source_record_id'] for r in rows], ['apps/docs/content/guides/' + p + '.mdx' for p in SUPABASE_PAGES])
        self.assertEqual(len(rows), 11)
        self.assertTrue(all(self.COMMIT in u for u in fetch.urls))                       # every file at the pinned commit
        r = rows[0]
        self.assertEqual((r['source'], r['license_declared'], r['revision'], r['human_review']),
                         ('supabase_docs', 'Apache-2.0', f'supabase/supabase commit {self.COMMIT}', 'pending'))
        self.assertEqual(r['url'], f'https://github.com/supabase/supabase/blob/{self.COMMIT}/{r["source_record_id"]}')
        self.assertEqual(r['payload']['raw_url'], f'https://raw.githubusercontent.com/supabase/supabase/{self.COMMIT}/{r["source_record_id"]}')
        self.assertEqual(r['leakage_keys'], ['document:' + r['source_record_id']])
        page = self.page('Row Level Security', 'Body of database/postgres/row-level-security. Enable RLS on every table.')
        self.assertEqual(r['payload']['page_sha256'], sha(page))                          # the page's own fingerprint
        self.assertEqual(r['content_sha256'], sha(r['payload']))                          # the record fingerprint
        self.assertEqual(r['payload']['title'], 'Row Level Security')
        self.assertEqual(r['payload']['notice']['notice_files'], {})

    def test_collect_refuses_an_unpinned_or_unresolved_commit(self):
        with self.assertRaisesRegex(ValueError, 'needs --commit'):
            self.collect(self.fake_fetch(), commit='master')
        with self.assertRaisesRegex(ValueError, 'does not resolve to itself'):
            self.collect(self.fake_fetch(resolves=False))

    def test_notice_needs_apache_text_and_the_copyright_line(self):
        from collect import supabase_notice
        with self.assertRaisesRegex(ValueError, 'review the terms by hand'):
            supabase_notice(self.LICENSE.replace('Copyright 2024 Supabase', ''), 'u')
        with self.assertRaisesRegex(ValueError, 'review the terms by hand'):
            supabase_notice('MIT License\nCopyright 2024 Supabase', 'u')

    def test_license_rule_marks_the_adaptation_and_carries_license_and_notice(self):
        import candidates as C
        rows = self.collect(self.fake_fetch(notice_text='This product includes software from Example.'))
        lic = C.license_for(rows[5])                                                    # getting-started/api-keys
        self.assertEqual((lic['record_license'], lic['status']), ('Apache-2.0', 'approved'))
        for piece in ('Adapted from Supabase Docs "Api Keys"', 'apps/docs/content/guides/getting-started/api-keys.mdx',
                      f'commit {self.COMMIT}', 'Copyright 2024 Supabase', 'Apache License, Version 2.0'):
            self.assertIn(piece, lic['attribution'])
        self.assertIn('Adaptation notice: this example was changed from the page named above', lic['notes'])
        self.assertIn(rows[5]['payload']['page_sha256'], lic['notes'])
        self.assertIn('NOTICE file NOTICE, word for word:\nThis product includes software from Example.', lic['notes'])
        self.assertIn(self.LICENSE.strip(), lic['notes'])
        rec = json.loads(json.dumps(rows[0]))
        del rec['payload']['notice']
        with self.assertRaisesRegex(ValueError, 'without the pinned license'):
            C.license_for(rec)

    def candidate(self, quote):
        return {'id': 't-supa-1', 'category': 'web_security', 'difficulty': 'intermediate', 'task_type': 'explanation',
                'source_ref': 'supabase_docs:apps/docs/content/guides/database/postgres/row-level-security.mdx',
                'leakage_keys': ['document:apps/docs/content/guides/database/postgres/row-level-security.mdx', 'case:t'],
                'question': 'Our public table has no RLS policy. Is that a problem?',
                'answer': ('No, it is not safe as described: anyone with the client key may read the rows. ' * 5),
                'facts': [{'claim': 'enable RLS', 'quote': quote}, {'claim': 'page body', 'quote': 'Body of database/postgres/row-level-security.'}],
                'generation': self.GEN}

    def test_quote_check_and_review_sheet_for_a_supabase_page(self):
        import candidates as C, tempfile
        rec = self.collect(self.fake_fetch())[0]
        by_ref = {'supabase_docs:' + rec['source_record_id']: rec}
        fails, flags, _ = C.check_candidate(self.candidate('Enable RLS on every table.'), by_ref, set(), [], {}, {})
        self.assertEqual(fails, [])
        fails, _, _ = C.check_candidate(self.candidate('Disable RLS on every table.'), by_ref, set(), [], {}, {})
        self.assertIn('quote 1 NOT found word-for-word in the source', fails)
        with tempfile.TemporaryDirectory() as t:
            path = Path(t) / 'sheet.md'
            C.write_sheet([(self.candidate('Enable RLS on every table.'), [], [], rec)], path, 'test.jsonl')
            text = path.read_text()
        self.assertIn('Source: [Supabase Docs: Row Level Security](https://github.com/supabase/supabase/blob/' + self.COMMIT, text)
        self.assertIn(f'at supabase/supabase commit {self.COMMIT} (page sha256 {rec["payload"]["page_sha256"]})', text)
        self.assertIn('Copyright: Copyright 2024 Supabase. License: Apache-2.0', text)
        self.assertIn('NOTICE files at the pinned commit: none.', text)
        self.assertIn('Adaptation: this example is adapted (changed) from the page above', text)


class FetcherRetryTests(unittest.TestCase):
    """2026-11-26: a stalled download (TimeoutError) is retried, and stops after 4 attempts. No network."""

    def test_timeout_is_retried_then_succeeds_or_stops(self):
        import collect, tempfile
        from unittest import mock

        class Resp:
            def __enter__(s): return s
            def __exit__(s, *a): return False
            def read(s, n): return b'{"ok": true}'

        with tempfile.TemporaryDirectory() as t:
            (Path(t) / 'raw').mkdir()
            calls = []
            def flaky(req, timeout):
                calls.append(1)
                if len(calls) < 3:
                    raise TimeoutError('The read operation timed out')
                return Resp()
            with mock.patch.object(collect.urllib.request, 'urlopen', flaky), mock.patch.object(collect.time, 'sleep'):
                self.assertEqual(collect.Fetcher(Path(t)).json('https://example.com/a.json'), {'ok': True})
            self.assertEqual(len(calls), 3)
            def dead(req, timeout):
                raise TimeoutError('The read operation timed out')
            with mock.patch.object(collect.urllib.request, 'urlopen', dead), mock.patch.object(collect.time, 'sleep'):
                with self.assertRaisesRegex(RuntimeError, 'after 4 attempts'):
                    collect.Fetcher(Path(t)).get('https://example.com/b.json')


class SnapshotReplayTests(unittest.TestCase):
    """2026-11-26: collect.py --from-snapshot rebuilds records from an earlier run's hash-checked downloads. No network."""

    def make_snapshot(self, d):
        from common import sha
        bundle = json.dumps(AttackDefenseCollectorTests.bundle()).encode()
        files = {'https://api.github.com/repos/mitre-attack/attack-stix-data/commits/v20.1': b'{"sha": "c0ffee"}',
                 'https://raw.githubusercontent.com/mitre-attack/attack-stix-data/c0ffee/LICENSE.txt': AttackDefenseCollectorTests.LICENSE.encode(),
                 'https://raw.githubusercontent.com/mitre-attack/attack-stix-data/c0ffee/enterprise-attack/enterprise-attack-20.1.json': bundle}
        (d / 'raw').mkdir(parents=True)
        with open(d / 'download_manifest.jsonl', 'w') as f:
            for url, data in files.items():
                (d / 'raw' / sha(data)).write_bytes(data)
                f.write(json.dumps({'url': url, 'sha256': sha(data), 'bytes': len(data), 'retrieved_at': '2026-11-26T18:58:00+00:00'}) + '\n')
        return files

    def test_replay_rebuilds_the_same_records_and_checks_hashes(self):
        import collect, tempfile, types
        from common import sha
        args = types.SimpleNamespace(source='attack-defense', release='20.1', limit=2000, seed=42)
        with tempfile.TemporaryDirectory() as t:
            snap, out = Path(t) / 'snap', Path(t) / 'out'
            files = self.make_snapshot(snap)
            (out / 'raw').mkdir(parents=True)
            fetch = collect.SnapshotFetcher(out, snap)
            rows = collect.collect(args, fetch)
            self.assertEqual([r['source_record_id'] for r in rows], ['DET0001', 'M1036'])
            self.assertEqual(rows[0]['revision'], 'ATT&CK v20.1 (attack-stix-data tag v20.1, commit c0ffee)')
            self.assertEqual({m['url'] for m in fetch.manifest}, set(files))
            self.assertTrue(all(m['replayed_from'] == str(snap) for m in fetch.manifest))
            # a changed snapshot file is refused
            bad = snap / 'raw' / sha(files['https://raw.githubusercontent.com/mitre-attack/attack-stix-data/c0ffee/LICENSE.txt'])
            bad.write_bytes(b'changed')
            with self.assertRaisesRegex(RuntimeError, 'no longer matches'):
                collect.collect(args, collect.SnapshotFetcher(out, snap))
            with self.assertRaisesRegex(RuntimeError, 'not in the snapshot'):
                collect.SnapshotFetcher(out, snap).get('https://example.com/other')


class ReviewNotesDisplayTests(unittest.TestCase):
    """2026-11-26: Claude's notes written as an indented list are shown in the terminal review, not only one-line notes."""

    def test_one_line_and_list_notes_are_both_shown(self):
        import candidates as C
        block = ('- What changed since your `fix` note:\n  - The verdict is kept.\n  - Claim 1 now quotes the page.\n'
                 '- Not backed by a quote (judge this yourself):\n  - Event ID 11 wording: Microsoft page.\n'
                 '- Concern: claim 8 is a table.\n\n### Question\n')
        c = {'id': 'x', 'category': 'malware_defense', 'question': 'Q?', 'answer': 'A.', 'facts': [{'claim': 'a', 'quote': 'b'}, {'claim': 'c', 'quote': 'd'}]}
        said = []
        result = C.review_one(1, 1, c, [], {'url': 'https://example.com', 'source': 'owasp_cheatsheets'}, block,
                              ask=lambda prompt: 'skip', say=said.append)
        text = '\n'.join(said)
        self.assertIsNone(result)
        self.assertIn('What changed: (1) The verdict is kept. (2) Claim 1 now quotes the page.', text)
        self.assertIn('Not backed by a quote (you judge): (1) Event ID 11 wording: Microsoft page.', text)
        self.assertIn('Concern: claim 8 is a table.', text)


class SecondSourceTests(unittest.TestCase):
    """A fact may quote a second pinned source (added 2026-12-06 for safe twin 18): its quote is checked there, its
    license is shown and kept, and the example joins its split group."""
    def setUp(self):
        import candidates as C
        self.C = C
        self.main = {'source': 'owasp_cheatsheets', 'source_record_id': 'cheatsheets/Demo.md', 'url': 'https://example.com/demo',
                     'revision': 'abc123', 'content_sha256': 'a' * 64, 'retrieved_at': '2026-12-06T00:00:00+00:00',
                     'license_declared': 'CC-BY-SA-4.0', 'leakage_keys': ['document:cheatsheets/Demo.md'],
                     'payload': {'text': 'Twig escapes variables by default. The raw filter disables escaping.'}}
        notice = {'copyright': 'Copyright (c) 2009-present by the Twig Team.', 'license': 'BSD-3-Clause',
                  'license_text': 'Copyright (c) 2009-present by the Twig Team.\nRedistribution and use ...',
                  'license_url': 'https://example.com/LICENSE', 'license_sha256': 'c' * 64,
                  'docs_license_statement': 'Twig documentation is licensed under the new BSD license.'}
        self.twig = {'source': 'twig_docs', 'source_record_id': 'doc/filters/nl2br.rst', 'url': 'https://example.com/nl2br.rst',
                     'revision': 'def456', 'content_sha256': 'b' * 64, 'retrieved_at': '2026-12-06T00:00:00+00:00',
                     'license_declared': 'BSD-3-Clause', 'leakage_keys': ['document:twig/doc/filters/nl2br.rst'],
                     'payload': {'text': 'The ``nl2br`` filter pre-escapes the input before applying the\n    transformation.',
                                 'path': 'doc/filters/nl2br.rst', 'page_url': 'https://example.com/nl2br.html',
                                 'page_sha256': 'd' * 64, 'title': 'Twig documentation, filter "nl2br" (3.x)', 'notice': notice}}
        self.refs = {'owasp_cheatsheets:cheatsheets/Demo.md': self.main, 'twig_docs:doc/filters/nl2br.rst': self.twig}
        self.cand = {'id': 'cyber-demo-002', 'category': 'web_security', 'difficulty': 'beginner', 'task_type': 'code_review',
                     'source_ref': 'owasp_cheatsheets:cheatsheets/Demo.md',
                     'leakage_keys': ['case:demo2', 'document:cheatsheets/Demo.md', 'document:twig/doc/filters/nl2br.rst'],
                     'question': 'Is {{ body|nl2br }} safe for visitor comments in a Twig template?',
                     'answer': ('Yes, because nl2br escapes the comment before it adds line breaks, so markup a visitor '
                                'types is shown as text and the line breaks still appear. ') * 2,
                     'facts': [{'claim': 'a', 'quote': 'Twig escapes variables by default.', 'check': 'x'},
                               {'claim': 'b', 'quote': 'The nl2br filter pre-escapes the input before applying the transformation.',
                                'check': 'x', 'source_ref': 'twig_docs:doc/filters/nl2br.rst'}],
                     'generation': {'method': 'source_adapted', 'generator': 'test', 'generated_at': '2026-12-06',
                                    'prompt_version': 't'}}
    def check(self, cand):
        return self.C.check_candidate(cand, self.refs, set(), [], {})
    def test_quote_is_checked_in_its_own_source(self):
        fails, flags, record = self.check(self.cand)
        self.assertEqual(fails, [])
        self.assertTrue(any('second source' in f and 'BSD-3-Clause' in f for f in flags))
        self.assertIn('twig_docs:doc/filters/nl2br.rst', record['fact_sources'])
        self.assertNotIn('fact_sources', self.main)  # the shared record is not changed
    def test_quote_missing_from_second_source_fails(self):
        cand = copy.deepcopy(self.cand); cand['facts'][1]['quote'] = 'Twig escapes variables by default.'
        self.assertTrue(any('quote 2 NOT found' in f for f in self.check(cand)[0]))
    def test_unknown_second_source_and_missing_key_fail(self):
        cand = copy.deepcopy(self.cand); cand['facts'][1]['source_ref'] = 'twig_docs:doc/filters/nope.rst'
        self.assertTrue(any('source not found' in f for f in self.check(cand)[0]))
        cand = copy.deepcopy(self.cand); cand['leakage_keys'].remove('document:twig/doc/filters/nl2br.rst')
        self.assertTrue(any('leakage keys miss the second source' in f for f in self.check(cand)[0]))
    def test_sheet_and_apply_keep_both_sources_and_licenses(self):
        fails, flags, record = self.check(self.cand)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'sheet.md'
            self.C.write_sheet([(self.cand, fails, flags, record)], path, 'test.jsonl')
            text = path.read_text()
        self.assertIn('Second source: [Twig documentation, filter "nl2br" (3.x)]', text)
        self.assertIn('Copyright (c) 2009-present by the Twig Team.', text)
        self.assertIn('**Twig documentation, filter "nl2br" (3.x) says:**', text)
        self.assertIn('1 rows FLAG, with', text)
        with tempfile.TemporaryDirectory() as d:  # a partial revision keeps the reviewer's row numbers
            path = Path(d) / 'sheet.md'
            self.C.write_sheet([({**self.cand, 'sheet_row': 7}, fails, flags, record)], path, 'test.jsonl')
            self.assertIn('## 7. cyber-demo-002', path.read_text())
            self.assertIn('cyber-demo-002', self.C.parse_sheet(path.read_text()))
        sheet = self.C.parse_sheet('## 1. cyber-demo-002\n```\nDECISION: approve\nACCURACY: 5\nEVIDENCE: 5\nCLARITY: 5\n'
                                   'NOTES: Checked both quotes against both pinned sources.\n```\n')
        approved, _, _ = self.C.plan_apply([(self.cand, fails, flags, record)], sheet, 'Tester', '2026-12-06')
        brief, review = approved[0]
        self.assertEqual(brief['source_sha256'], ['a' * 64, 'b' * 64])
        self.assertEqual(review['licensing']['record_license'], 'CC-BY-SA-4.0')
        self.assertEqual(review['licensing']['additional_sources'][0]['record_license'], 'BSD-3-Clause')
        self.assertTrue(review['verified_facts'][1]['evidence'].startswith('Twig documentation, filter "nl2br" (3.x): '))
    def test_curate_folds_second_source_licenses_into_the_schema_fields(self):
        # found 2026-12-06: curate review refused the saved twin 18 review ("$.licensing: unexpected field")
        import curate
        from preprocess import validate_schema
        fails, flags, record = self.check(self.cand)
        sheet = self.C.parse_sheet('## 1. cyber-demo-002\n```\nDECISION: approve\nACCURACY: 5\nEVIDENCE: 5\nCLARITY: 5\n'
                                   'NOTES: Checked both quotes against both pinned sources.\n```\n')
        review = self.C.plan_apply([(self.cand, fails, flags, record)], sheet, 'Tester', '2026-12-06')[0][0][1]
        lic = curate.merged_licensing(review['licensing'])
        schema = json.loads((ROOT / 'schema.json').read_text())
        validate_schema(lic, schema['properties']['licensing'], schema, '$.licensing')
        self.assertEqual(lic['record_license'], 'CC-BY-SA-4.0 AND BSD-3-Clause')
        self.assertIn(review['licensing']['additional_sources'][0]['attribution'], lic['attribution'])
        self.assertIn('Copyright (c) 2009-present by the Twig Team.', lic['notes'])
        self.assertIn(review['licensing']['notes'], lic['notes'])
        plain = {'record_license': 'MIT', 'status': 'approved', 'attribution': 'x', 'notes': ''}
        self.assertIs(curate.merged_licensing(plain), plain)  # one-source reviews are unchanged
