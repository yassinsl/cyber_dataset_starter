"""Local Ollama classification harness plus metrics; never executes model tool calls."""
import argparse
import collections
import json
import math
from pathlib import Path
import urllib.request
from common import read_jsonl, write_jsonl, sha

VERDICTS = ['vulnerable', 'secure', 'insufficient_evidence']
OUTPUT = {'type':'object','properties':{
    'verdict':{'type':'string','enum':VERDICTS},
    'probability_vulnerable':{'type':'number','minimum':0,'maximum':1},
    'evidence':{'type':'array','items':{'type':'string'}},
    'explanation':{'type':'string'}},
    'required':['verdict','probability_vulnerable','evidence','explanation'], 'additionalProperties':False}

def divide(a,b):
    return a/b if b else None

def metrics(gold, predictions):
    if len({r['id'] for r in gold}) != len(gold) or len({r['id'] for r in predictions}) != len(predictions):
        raise ValueError('Duplicate evaluation ids')
    pred = {r['id']:r for r in predictions}
    if set(pred) - {r['id'] for r in gold}:
        raise ValueError('Predictions contain unknown ids')
    c=collections.Counter()
    probabilities=[]
    groups=collections.defaultdict(list)
    for row in gold:
        target=row['expected']['verdict']
        if target not in VERDICTS:
            raise ValueError('Unknown gold verdict')
        p=pred.get(row['id'],{}).get('parsed',{}) or {}
        if not isinstance(p,dict):
            p={}
        verdict=p.get('verdict')
        c['total']+=1
        c['strict_correct']+=verdict==target
        c['invalid_or_missing']+=verdict not in VERDICTS
        groups[row['case_group']].append((target,verdict))
        if target=='insufficient_evidence':
            c['uncertain_gold']+=1
            c['uncertain_correct']+=verdict==target
            continue
        y=int(target=='vulnerable')
        c['positives' if y else 'negatives']+=1
        if verdict=='vulnerable': c['tp' if y else 'fp']+=1
        elif verdict=='secure': c['fn' if y else 'tn']+=1
        else: c['abstain_positive' if y else 'abstain_negative']+=1
        probability=p.get('probability_vulnerable')
        if type(probability) in (float,int) and math.isfinite(probability) and 0<=probability<=1:
            probabilities.append((probability,y))
    brier=divide(sum((p-y)**2 for p,y in probabilities),len(probabilities))
    ece=0.0
    for bucket in range(10):
        values=[(p,y) for p,y in probabilities if min(9,int(p*10))==bucket]
        if values:
            ece+=len(values)*abs(sum(p for p,y in values)/len(values)-sum(y for p,y in values)/len(values))
    variants=[v for v in groups.values() if len(v)>1]
    return {'counts':dict(c), 'strict_accuracy':divide(c['strict_correct'],c['total']),
      'precision':divide(c['tp'],c['tp']+c['fp']),
      'end_to_end_recall':divide(c['tp'],c['positives']),
      'recall_on_binary_decisions':divide(c['tp'],c['tp']+c['fn']),
      'false_negative_rate_on_binary_decisions':divide(c['fn'],c['tp']+c['fn']),
      'binary_decision_coverage':divide(c['tp']+c['tn']+c['fp']+c['fn'],c['positives']+c['negatives']),
      'false_positive_rate':divide(c['fp'],c['negatives']),
      'miss_rate_including_abstentions':divide(c['fn']+c['abstain_positive'],c['positives']),
      'insufficient_evidence_accuracy':divide(c['uncertain_correct'],c['uncertain_gold']),
      'brier_on_valid_probabilities':brier, 'probability_coverage':divide(len(probabilities),c['positives']+c['negatives']),
      'ece_10_bins':divide(ece,len(probabilities)),
      'paraphrase_groups':len(variants),
      'paraphrase_all_correct_rate':divide(sum(all(t==v for t,v in group) for group in variants),len(variants)),
      'paraphrase_consistency_rate':divide(sum(all(v in VERDICTS for t,v in group) and len({v for t,v in group})==1 for group in variants),len(variants))}

def run(args):
    cases=read_jsonl(args.cases)
    if args.out.exists():
        raise SystemExit('Use a fresh prediction file')
    rows=[]
    for case in cases:
        # Gold annotations never enter the inference request.
        request={'model':args.model,'messages':case['messages'],'stream':False,'format':OUTPUT,
                 'options':{'temperature':0,'seed':42,'num_ctx':2048,'num_predict':512}}
        req=urllib.request.Request('http://127.0.0.1:11434/api/chat',data=json.dumps(request).encode(),headers={'Content-Type':'application/json'})
        try:
            with urllib.request.urlopen(req,timeout=180) as response:
                result=json.load(response)
            raw=result['message']['content']
            try:
                parsed=json.loads(raw)
                from preprocess import validate_schema
                validate_schema(parsed,OUTPUT)
                error=None
            except (ValueError,TypeError):
                parsed=None
                error='invalid_output'
            rows.append({'id':case['id'],'model':args.model,'raw':raw,'parsed':parsed,'error':error,
                         'done_reason':result.get('done_reason'),'eval_count':result.get('eval_count')})
        except Exception as exc:
            rows.append({'id':case['id'],'model':args.model,'parsed':None,'error':type(exc).__name__})
        write_jsonl(args.out,rows)
    (args.out.with_suffix('.manifest.json')).write_text(json.dumps({'cases_sha256':sha(args.cases.read_bytes()),
        'model':args.model,'inference':{'temperature':0,'seed':42,'num_ctx':2048,'num_predict':512},
        'note':'Record Ollama model digest/version separately; a model name is mutable.'},indent=2)+'\n')

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest='mode',required=True)
    r=sub.add_parser('run'); r.add_argument('--cases',required=True,type=Path); r.add_argument('--model',required=True); r.add_argument('--out',required=True,type=Path)
    s=sub.add_parser('score'); s.add_argument('--cases',required=True,type=Path); s.add_argument('--predictions',required=True,type=Path)
    args=p.parse_args()
    if args.mode=='run': run(args)
    else: print(json.dumps(metrics(read_jsonl(args.cases),read_jsonl(args.predictions)),indent=2))

if __name__=='__main__':
    main()
