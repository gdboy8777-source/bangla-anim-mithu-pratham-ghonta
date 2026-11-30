#!/usr/bin/env python3
"""Validate prop-to-body anchor gaps, drift, penetration and actual render evidence."""
import argparse,json,sys
from pathlib import Path
from v8_validation_common import safe_existing_file
def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL: invalid JSON:',e); return 2
 errors=[]; anchors=d.get('anchors',[])
 for x in anchors:
  aid=x.get('id','?'); aa=x.get('actorAnchor',{}); pa=x.get('propAnchor',{})
  if aa.get('coordinateSpace')!=pa.get('coordinateSpace'): errors.append(f'{aid}: actor and prop anchors use different coordinate spaces')
  coords=[aa.get('x'),aa.get('y'),pa.get('x'),pa.get('y')]
  if all(isinstance(v,(int,float)) for v in coords):
   geometric_gap=((aa['x']-pa['x'])**2+(aa['y']-pa['y'])**2)**0.5
   if abs(geometric_gap-x.get('measuredGapPx',0))>2.0: errors.append(f'{aid}: measured gap does not agree with declared anchor coordinates')
  if x.get('measuredGapPx',1e9)>x.get('maxGapPx',0): errors.append(f'{aid}: actor/prop gap exceeds tolerance')
  if x.get('relativeDriftPx',1e9)>x.get('maxRelativeDriftPx',0): errors.append(f'{aid}: relative drift exceeds attachment tolerance')
  if x.get('interpenetration') is True: errors.append(f'{aid}: unintended body/prop interpenetration')
  if x.get('anchorType')=='mouth' and ('mouth' not in aa.get('name','').lower() or 'mouthpiece' not in pa.get('name','').lower()): errors.append(f'{aid}: mouth interaction must bind mouth anchor to mouthpiece tip')
  if x.get('anchorType')=='torch_source' and not x.get('targetRegion'): errors.append(f'{aid}: torch source has no illuminated target region')
  for key in ('nativeEvidence','motionEvidence'):
   v=x.get(key)
   if not v or not safe_existing_file(root, v): errors.append(f'{aid}: missing {key}')
  if x.get('reviewStatus')!='REVIEWED_PASS': errors.append(f'{aid}: anchor review is not REVIEWED_PASS')
 if not anchors: errors.append('no prop anchors declared')
 print(json.dumps({'status':'FAIL' if errors else 'PASS','anchorCount':len(anchors),'errors':errors},ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
