#!/usr/bin/env python3
"""Validate that narrated action verbs, not merely nearby props/portraits, appear in rendered evidence."""
import argparse,json,sys
from pathlib import Path
from v8_validation_common import safe_existing_file
def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL: invalid JSON:',e); return 2
 errors=[]; events=d.get('events',[])
 for e in events:
  eid=e.get('id','?'); priority=e.get('priority')
  if priority=='MUST_SHOW':
   for k in ('actor','verb','target','visibleResult'):
    if not e.get(k,'').strip(): errors.append(f'{eid}: MUST_SHOW event missing concrete {k}')
   if not e.get('shotIds'): errors.append(f'{eid}: MUST_SHOW event has no shot IDs')
   if e.get('renderedActionVerified') is not True: errors.append(f'{eid}: rendered action is not verified')
   if not e.get('frameEvidence'): errors.append(f'{eid}: no frame evidence')
   for path in e.get('frameEvidence',[]):
    if not safe_existing_file(root, path): errors.append(f'{eid}: frame evidence missing: {path}')
   if e.get('requiresMotion',True):
    path=e.get('motionEvidence')
    if not path or not safe_existing_file(root, path): errors.append(f'{eid}: motion evidence missing')
   if e.get('reviewStatus')!='PASS' or not e.get('reviewer'): errors.append(f'{eid}: independent reviewer PASS required')
  if e.get('approvedMetaphorReason') and not e.get('reviewer'): errors.append(f'{eid}: approved metaphor has no reviewer')
 if not events: errors.append('no visual action events declared')
 print(json.dumps({'status':'FAIL' if errors else 'PASS','eventCount':len(events),'errors':errors},ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
