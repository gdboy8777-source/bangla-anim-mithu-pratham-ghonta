#!/usr/bin/env python3
"""Validate set depth, research, item variation, scale evidence and intentional negative space."""
import argparse,json,sys
from pathlib import Path
from v8_validation_common import safe_existing_file
LAYERS={'foreground','midground','background'}
def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL: invalid JSON:',e); return 2
 errors=[]; sets=d.get('sets',[])
 for s in sets:
  sid=s.get('id','?'); scale=s.get('shotScale'); layers=set(s.get('depthLayers',[]))
  if scale in {'ESTABLISHING','WIDE','MEDIUM'} and not LAYERS<=layers: errors.append(f'{sid}: establishing/wide/medium set lacks one or more depth layers')
  if s.get('visualHierarchyReviewed') is not True: errors.append(f'{sid}: visual hierarchy not reviewed')
  if s.get('negativeSpaceIntentional') and not s.get('negativeSpaceReason'): errors.append(f'{sid}: intentional negative space has no reason')
  if s.get('referenceResearchStatus')=='UNVERIFIED': errors.append(f'{sid}: required location reference research remains unverified')
  inv=s.get('items',[]); ids=[i.get('id') for i in inv]
  if len(ids)!=len(set(ids)): errors.append(f'{sid}: duplicate inventory item IDs')
  for it in inv:
   iid=it.get('id','?'); dup=it.get('exactDuplicateCount',1); variants=it.get('uniqueVariants',1)
   if dup>4 and variants<2 and not it.get('approvedRepeatReason'): errors.append(f'{sid}/{iid}: excessive exact duplication without variation/approval')
   if dup>=10 and variants<3 and not it.get('approvedRepeatReason'): errors.append(f'{sid}/{iid}: mass repetition needs at least 3 visual variants or approved reason')
   if it.get('storyCritical'):
    if it.get('recognitionPassed') is not True: errors.append(f'{sid}/{iid}: story-critical item is not recognizable at delivery size')
    if it.get('physicalScaleReviewed') is not True: errors.append(f'{sid}/{iid}: story-critical item scale is not reviewed')
    ep=it.get('nativeEvidence')
    if not ep or not (root/ep).is_file(): errors.append(f'{sid}/{iid}: missing native item evidence')
  ep=s.get('nativeEvidence')
  if not ep or not (root/ep).is_file(): errors.append(f'{sid}: missing native set evidence')
 if not sets: errors.append('no sets declared')
 print(json.dumps({'status':'FAIL' if errors else 'PASS','setCount':len(sets),'errors':errors},ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
