"""Turn collected material into draft conversations, then apply HUMAN review records."""
import argparse
import copy
from datetime import datetime, timezone
import json
from pathlib import Path
from common import SYSTEM, CATEGORIES, sha, read_jsonl, write_jsonl
from preprocess import validate

def make_draft(identifier, question, answer, category, difficulty, task, sources, keys, generation):
    if category not in CATEGORIES:
        raise ValueError('Choose a documented category')
    msgs=[{'role':'system','content':SYSTEM},{'role':'user','content':question},{'role':'assistant','content':answer}]
    provenance=[{'source_id':r['source'],'url':r['url'],'revision':r['revision'],
        'content_sha256':r['content_sha256'],'accessed_at':r['retrieved_at'],
        'source_license':r['license_declared'],'purpose':'training' if r['source']=='trendyol' else 'reference',
        'transformation':'Draft adaptation: human must check claims and rights.'} for r in sources]
    if not provenance:
        provenance=[{'source_id':'original_authored','url':'urn:cyber-starter:'+identifier,
            'revision':'draft-v1','content_sha256':sha(msgs),'accessed_at':datetime.now(timezone.utc).isoformat(),
            'source_license':'LicenseRef-Original-Content','purpose':'training','transformation':'Original draft.'}]
    row={'schema_version':'1.0','id':identifier,'messages':msgs,'category':category,'difficulty':difficulty,
        'task_type':task,'language':'en','leakage_keys':sorted(set(keys+[k for r in sources for k in r['leakage_keys']])),
        'provenance':provenance,'licensing':{'record_license':None,'status':'pending_review','attribution':'See provenance.','notes':''},
        'quality':{'review_status':'pending','reviewer':None,'reviewed_at':None,'accuracy':None,'evidence':None,'clarity':None,'notes':''},
        'generation':copy.deepcopy(generation),
        'lab':{'authorized':False,'environment':'conceptual','executed':False,'fixture_id':None},
        'verified_facts':[],'tools':[]}
    validate(row)
    return row

def merged_licensing(lic):
    """A review may list extra quoted sources in licensing['additional_sources'] (candidates.py, second-source facts).
    The dataset schema allows only record_license, status, attribution and notes, so fold the extra sources into those:
    an SPDX "AND" expression, every attribution and every license text, word for word. Approved only if all are."""
    extra = lic.get('additional_sources') or []
    if not extra:
        return lic
    parts = [lic] + extra
    return {'record_license': ' AND '.join(dict.fromkeys(x['record_license'] for x in parts if x.get('record_license'))),
            'status': 'approved' if all(x.get('status') == 'approved' for x in parts) else 'pending_review',
            'attribution': ' '.join(x['attribution'] for x in parts),
            'notes': '\n\n'.join(x['notes'] for x in parts if x.get('notes'))}

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest='mode',required=True)
    b=sub.add_parser('from-briefs'); b.add_argument('--briefs',required=True,type=Path)
    b.add_argument('--records',nargs='*',default=[],type=Path)
    b.add_argument('--out',required=True,type=Path)
    r=sub.add_parser('review'); r.add_argument('--drafts',required=True,type=Path)
    r.add_argument('--reviews',required=True,type=Path); r.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    if args.out.exists(): raise SystemExit('Use a new output file to retain previous versions')
    if args.mode=='from-briefs':
        records={row['content_sha256']:row for file in args.records for row in read_jsonl(file)}
        rows=[]
        for b in read_jsonl(args.briefs):
            refs=[records[digest] for digest in b['source_sha256']]
            rows.append(make_draft(b['id'],b['question'],b['answer'],b['category'],b['difficulty'],
                                  b['task_type'],refs,b['leakage_keys'],b['generation']))
    else:
        reviews={r['id']:r for r in read_jsonl(args.reviews)}
        rows=read_jsonl(args.drafts)
        if set(reviews)-{r['id'] for r in rows}: raise ValueError('Unknown review id')
        for row in rows:
            if row['id'] not in reviews: continue
            review=reviews[row['id']]
            if not review.get('reviewer') or not review.get('reviewed_at') or not review.get('notes'):
                raise ValueError('Review requires a real reviewer, date, and substantive notes')
            row['quality']={k:review[k] for k in ['review_status','reviewer','reviewed_at','accuracy','evidence','clarity','notes']}
            row['licensing']=merged_licensing(review['licensing'])
            row['verified_facts']=review['verified_facts']
            if 'provenance' in review: row['provenance']=review['provenance']
            if 'lab' in review: row['lab']=review['lab']
            row['leakage_keys']=sorted(set(row['leakage_keys']+review.get('leakage_keys_add',[])))
            validate(row,release=row['quality']['review_status']=='approved')
    write_jsonl(args.out,rows)
    print(json.dumps({'records_written':len(rows),'mode':args.mode}))

if __name__=='__main__': main()
