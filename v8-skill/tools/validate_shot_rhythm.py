#!/usr/bin/env python3
"""Validate shot rhythm and require rationale/evidence for short cuts and long holds."""
import argparse,json,sys
from pathlib import Path

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); ap.add_argument('--min-shot-frames',type=int,default=36); ap.add_argument('--long-shot-review-frames',type=int,default=14*24); a=ap.parse_args(); root=a.root.resolve()
 try: d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL:',e); return 2
 errors=[]; shots=d.get('shots',[]); ids=set()
 for i,s in enumerate(shots):
  sid=s.get('id')
  if not sid or sid in ids: errors.append(f'duplicate/missing shot id: {sid}')
  ids.add(sid); st=s.get('startFrame'); en=s.get('endFrame'); n=en-st if isinstance(st,int) and isinstance(en,int) else -1
  if n<=0: errors.append(f'{sid}: invalid frame range'); continue
  if n<a.min_shot_frames:
   if not (s.get('intentionalShortCutReason') and s.get('evidencePath')): errors.append(f'{sid}: short shot {n}f needs storyboard reason and review evidence')
   elif not (root/s.get('evidencePath')).is_file(): errors.append(f'{sid}: short-shot evidence file missing')
  if n>=a.long_shot_review_frames:
   beats=s.get('visualBeatIds',[]); mode=s.get('motionMode')
   if len(beats)<2 and not s.get('intentionalHoldReason'): errors.append(f'{sid}: long shot needs >=2 visual beats or intentionalHoldReason')
   if mode=='ACTIVE':
    if not s.get('motionEvidencePath'): errors.append(f'{sid}: active long shot missing motion evidence')
    elif not (root/s.get('motionEvidencePath')).is_file(): errors.append(f'{sid}: active long-shot evidence file missing')
   if mode=='INTENTIONAL_STILLNESS':
    if not (s.get('intentionalHoldReason') and s.get('reviewEvidencePath')): errors.append(f'{sid}: intentional stillness lacks reason/evidence')
    elif not (root/s.get('reviewEvidencePath')).is_file(): errors.append(f'{sid}: intentional-hold evidence file missing')
  if s.get('motionRequired') is True and s.get('measuredMedianDiff') is not None and s['measuredMedianDiff']<float(d.get('nearStillThreshold',.55)):
   errors.append(f'{sid}: motionRequired shot is near-static ({s["measuredMedianDiff"]})')
 # Dialogue coverage is a review target, not a mandatory formula for every film.
 dialogue=[s for s in shots if s.get('dialogue')]
 if dialogue:
  solo=sum(1 for s in dialogue if s.get('scale')=='CU_SOLO')/len(dialogue)
  two=sum(1 for s in dialogue if s.get('scale') in {'TWO_SHOT','OTS','MS_TWO_SHOT'})/len(dialogue)
  thresholds=d.get('coverageReviewThresholds',{})
  if solo>float(thresholds.get('maxSoloCloseUpRatio',.70)): errors.append(f'dialogue solo-CU ratio {solo:.3f} exceeds review threshold')
  if two<float(thresholds.get('minSharedFrameRatio',.15)): errors.append(f'dialogue shared-frame ratio {two:.3f} below review target')
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; return 1
 print(f'PASS: {len(shots)} shots; rhythm contracts reviewed')
 return 0
if __name__=='__main__': raise SystemExit(main())
