#!/usr/bin/env python3
"""Validate declared scale and recognition evidence for story-critical props."""
import argparse,json,sys
from pathlib import Path

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL:',e); return 2
 errors=[]
 for p in d.get('props',[]):
  pid=p.get('id'); critical=p.get('storyCritical',False)
  actual=p.get('renderedRatio'); lo=p.get('expectedRatioMin'); hi=p.get('expectedRatioMax')
  if not all(isinstance(v,(int,float)) for v in [actual,lo,hi]) or lo>hi: errors.append(f'{pid}: invalid scale ratio contract')
  elif actual<lo or actual>hi: errors.append(f'{pid}: rendered scale ratio {actual} outside [{lo},{hi}]')
  if critical:
   for field in ['recognitionTestPassed','native1080pReadable','materialReviewPassed']:
    if p.get(field) is not True: errors.append(f'{pid}: {field} not passed')
   for field in ['nativeEvidencePath','scaleEvidencePath']:
    path=p.get(field)
    if not path or not (root/path).is_file(): errors.append(f'{pid}: missing {field}')
  if p.get('handInteractionRequired') and p.get('contactGeometryPassed') is not True: errors.append(f'{pid}: hand/prop contact geometry not passed')
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; return 1
 print(f"PASS: {len(d.get('props',[]))} prop scale/readability contracts")
 return 0
if __name__=='__main__': raise SystemExit(main())
