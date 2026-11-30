#!/usr/bin/env python3
"""Validate hand topology, digit visibility/occlusion, wrist continuity and grip proof."""
import argparse,json,sys
from pathlib import Path
from v8_validation_common import safe_existing_file
DIGITS={'thumb','index','middle','ring','little'}
def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL: invalid JSON:',e); return 2
 errors=[]; hands=d.get('hands',[])
 for h in hands:
  hid=h.get('id','?'); ds=h.get('digits',[]); ids=[x.get('id') for x in ds]
  missing=DIGITS-set(ids); duplicate={x for x in ids if ids.count(x)>1}
  if missing: errors.append(f'{hid}: missing anatomical digits {sorted(missing)}')
  if duplicate: errors.append(f'{hid}: duplicate digit records {sorted(duplicate)}')
  if h.get('forearmConnected') is not True: errors.append(f'{hid}: forearm is disconnected from wrist')
  if h.get('forearmWristOverlapPx',0)<=0: errors.append(f'{hid}: no positive forearm/wrist continuity overlap')
  if h.get('palmDefined') is not True: errors.append(f'{hid}: palm anatomy is not defined')
  for digit in ds:
   name=digit.get('id','?'); vis=digit.get('visibility')
   if vis=='visible' and digit.get('jointCount',0)<2: errors.append(f'{hid}/{name}: visible digit has insufficient joint articulation')
   if vis in {'occluded','partly_occluded'} and not digit.get('occludedBy'): errors.append(f'{hid}/{name}: occlusion has no physical occluder explanation')
  grip=h.get('grip')
  if grip:
   if not grip.get('objectId'): errors.append(f'{hid}: grip has no target object')
   if grip.get('thumbOpposition') is not True: errors.append(f'{hid}: grip lacks thumb opposition')
   contacts=set(grip.get('contactDigitIds',[]))
   if not contacts <= DIGITS: errors.append(f'{hid}: grip references unknown digit IDs')
   if len(contacts)<2 or not (contacts & {'thumb'}) or not (contacts & {'index','middle','ring','little'}): errors.append(f'{hid}: grip needs thumb plus at least one opposing finger contact')
   if grip.get('gripResponseVerified') is not True: errors.append(f'{hid}: object/hand grip response is unverified')
  for key in ('nativeEvidence','motionEvidence'):
   v=h.get(key)
   if not v or not safe_existing_file(root, v): errors.append(f'{hid}: missing {key}')
  if h.get('reviewStatus')!='REVIEWED_PASS': errors.append(f'{hid}: hand review is not REVIEWED_PASS')
 if not hands: errors.append('no hands declared')
 print(json.dumps({'status':'FAIL' if errors else 'PASS','handCount':len(hands),'errors':errors},ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
