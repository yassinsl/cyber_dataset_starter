"""Merge adapter into the SAME unquantized base revision; do not merge into a GGUF."""
import argparse
import json
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--run',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM
    from peft import PeftModel
    cfg=json.loads((args.run/'resolved_config.json').read_text())
    if json.loads((args.run/'manifest.json').read_text())['smoke_only']:
        raise SystemExit('A two-step smoke adapter is not a release model')
    if args.out.exists() and any(args.out.iterdir()):
        raise SystemExit('Use a fresh merged output directory')
    base=AutoModelForCausalLM.from_pretrained(cfg['model'],revision=cfg['revision'],torch_dtype=torch.float32,device_map='cpu')
    merged=PeftModel.from_pretrained(base,str(args.run/'adapter')).merge_and_unload()
    merged=merged.to(dtype=torch.float16)
    merged.save_pretrained(args.out,safe_serialization=True)
    AutoTokenizer.from_pretrained(str(args.run/'adapter')).save_pretrained(args.out)

if __name__=='__main__':
    main()
