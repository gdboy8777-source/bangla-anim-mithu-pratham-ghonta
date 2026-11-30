#!/usr/bin/env python3
"""Validate fact-to-shot references and mandatory per-shot location continuity."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True); args=ap.parse_args()
    d=json.loads(Path(args.input).read_text(encoding='utf-8')); errors=[]; warnings=[]
    facts={f.get('factId'):f for f in d.get('facts',[]) if f.get('factId')}
    shots={s.get('shotId'):s for s in d.get('shots',[]) if s.get('shotId')}
    for fid,f in facts.items():
        refs=f.get('shotIds',[])
        if f.get('required') and not refs: errors.append(f'{fid}: required fact has no shot references')
        for sid in refs:
            if sid not in shots: errors.append(f'{fid}: references unknown shot {sid}')
            elif fid not in shots[sid].get('factIds',[]): errors.append(f'{fid}: shot {sid} does not reference fact back')
    for sid,s in shots.items():
        if not s.get('locationId'): errors.append(f'{sid}: missing locationId')
        for key in ('timeOfDayId','weatherStateId','seasonStateId','calendarStateId'):
            if not s.get(key): errors.append(f'{sid}: missing {key}; use an explicit state or NOT_APPLICABLE')
        for fid in s.get('factIds',[]):
            if fid not in facts: errors.append(f'{sid}: unknown factId {fid}')
    report={'status':'FAIL' if errors else ('REVIEW' if warnings else 'PASS'),'factCount':len(facts),'shotCount':len(shots),'errors':errors,'warnings':warnings}
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': sys.exit(main())
