#!/usr/bin/env python3
"""Validate narration/action-to-sound coverage without imposing a fixed cue quota."""
import argparse,json,sys
from pathlib import Path

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try: d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL: invalid JSON:',e); return 2
 errors=[]; cues={}; ids=set()
 if not isinstance(d.get('fps'),(int,float)) or d['fps']<=0: errors.append('fps must be positive')
 if not isinstance(d.get('durationFrames'),int) or d['durationFrames']<=0: errors.append('durationFrames must be positive integer')
 for c in d.get('cues',[]):
  cid=c.get('id')
  if not cid or cid in ids: errors.append(f'duplicate/missing cue id: {cid}')
  ids.add(cid); cues[cid]=c
  st=c.get('startFrame'); en=c.get('endFrame')
  if not isinstance(st,int) or not isinstance(en,int) or st<0 or en<=st or en>d.get('durationFrames',0): errors.append(f'{cid}: invalid half-open frame range')
  if c.get('kind') not in {'FOLEY','AMBIENCE','SCORE','DIALOGUE','SILENCE'}: errors.append(f'{cid}: invalid kind')
  if c.get('kind')!='SILENCE':
   p=c.get('assetPath')
   if not p: errors.append(f'{cid}: audio assetPath missing')
   elif not (root/p).is_file(): errors.append(f'{cid}: audio asset missing: {p}')
   if c.get('status') not in {'APPROVED','RENDERED'}: errors.append(f'{cid}: cue not approved/rendered')
  if c.get('kind')=='SILENCE' and not c.get('intentionalSilenceReason'): errors.append(f'{cid}: silence cue needs reason')
 for e in d.get('requiredEvents',[]):
  eid=e.get('id'); cue_ids=e.get('cueIds',[])
  if not eid: errors.append('required event missing id'); continue
  if e.get('mustHear'):
   mapped=[cues[x] for x in cue_ids if x in cues]
   if not mapped:
    if not (e.get('intentionalSilenceApproved') and e.get('intentionalSilenceReason') and e.get('reviewEvidence')): errors.append(f'{eid}: mustHear event has no mapped cue or approved intentional silence')
    elif not (root/e.get('reviewEvidence')).is_file(): errors.append(f'{eid}: intentional-silence review evidence file missing')
   else:
    es=int(e.get('startFrame',0)); ee=int(e.get('endFrame',0))
    if not any(c.get('startFrame',-1)<=es and c.get('endFrame',-1)>=ee for c in mapped): errors.append(f'{eid}: mapped cue does not cover the full required event range')
    if e.get('audibleReviewPassed') is not True: errors.append(f'{eid}: mustHear cue lacks successful actual audibility review')
    if not e.get('audibleReviewEvidence') or not (root/e.get('audibleReviewEvidence')).is_file(): errors.append(f'{eid}: mustHear event audibility evidence file missing')
  for cid in cue_ids:
   if cid not in cues: errors.append(f'{eid}: references missing cue {cid}')
 score_plan=d.get('scorePlan',{})
 if not isinstance(score_plan,dict) or not score_plan:
  errors.append('scorePlan required: plan a score arc or document why no score is appropriate')
 elif score_plan.get('planned') is True:
  score_ids=score_plan.get('cueIds',[])
  if not score_ids or not any(cid in cues and cues[cid].get('kind')=='SCORE' for cid in score_ids): errors.append('planned score arc has no mapped SCORE cue')
  for cid in score_ids:
   if cid not in cues: errors.append(f'scorePlan references missing cue {cid}')
 elif score_plan.get('planned') is False:
  if not score_plan.get('intentionalNoScoreReason') or not score_plan.get('reviewEvidence'): errors.append('intentional no-score decision needs reason and reviewEvidence')
  elif not (root/score_plan.get('reviewEvidence')).is_file(): errors.append('intentional no-score evidence file missing')
 else: errors.append('scorePlan.planned must be boolean')
 mix=d.get('mix',{})
 if not isinstance(mix,dict) or not mix: errors.append('mix report is required')
 else:
  tp=mix.get('truePeakDbtp')
  if tp is not None and tp>float(mix.get('maxTruePeakDbtp',-1.0)): errors.append(f'true peak {tp} dBTP exceeds target')
  if mix.get('listeningReview') is not True: errors.append('actual muxed audio listeningReview must be true')
  if not mix.get('reviewEvidence'): errors.append('mix listening review evidence missing')
  elif not (root/mix.get('reviewEvidence')).is_file(): errors.append('mix listening review evidence file missing')
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; return 1
 print(f"PASS: {len(cues)} sound cues, {len(d.get('requiredEvents',[]))} required events; no fixed cue-count quota used")
 return 0
if __name__=='__main__': raise SystemExit(main())
