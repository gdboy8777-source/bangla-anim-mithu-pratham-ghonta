#!/usr/bin/env python3
"""Validate first-minute hook coverage, contiguous timing, cut cadence and no snap-facing flips."""
import argparse,json,sys
from pathlib import Path
from v8_validation_common import safe_existing_file
def main():
 ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); ap.add_argument('--max-hold-seconds',type=float,default=4.5); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL: invalid JSON:',e); return 2
 errors=[]; fps=float(d.get('fps',0)); total=int(d.get('hookDurationFrames',0)); shots=sorted(d.get('shots',[]),key=lambda x:x.get('startFrame',-1))
 if fps<=0 or total<=0: errors.append('invalid fps or hookDurationFrames')
 if not shots: errors.append('no opening shots declared')
 cursor=0; covered=set(); comp_run=0; last_comp=None
 for s in shots:
  sid=s.get('id','?'); start=s.get('startFrame',-1); end=s.get('endFrame',-1); dur=end-start
  if start!=cursor: errors.append(f'{sid}: gap/overlap in hook timeline at frame {cursor}; next starts {start}')
  if end<=start: errors.append(f'{sid}: invalid frame range')
  cursor=end
  covered.update(s.get('eventIds',[]))
  if s.get('flipXSnapTurn') is True: errors.append(f'{sid}: visible flipX snap-turn is forbidden')
  if not s.get('visualAction','').strip(): errors.append(f'{sid}: no concrete visual action')
  if s.get('motionMode')=='ACTIVE' and not s.get('cameraPlan','').strip(): errors.append(f'{sid}: ACTIVE shot has no camera plan')
  if fps>0 and dur>a.max_hold_seconds*fps and not s.get('approvedHoldReason'): errors.append(f'{sid}: opening hold exceeds {a.max_hold_seconds:.2f}s without a reason')
  comp=s.get('compositionFingerprint')
  if comp and comp==last_comp: comp_run+=1
  else: comp_run=1
  if comp_run>=3: errors.append(f'{sid}: same composition repeated for 3 consecutive shots')
  last_comp=comp
 missing=set(d.get('requiredEventIds',[]))-covered
 if missing: errors.append(f'missing required hook events: {sorted(missing)}')
 if total and cursor!=total: errors.append(f'hook shots cover {cursor} frames, expected {total}')
 review=d.get('reviewEvidence')
 if not review or not safe_existing_file(root, review): errors.append('missing rendered opening-hook review evidence')
 print(json.dumps({'status':'FAIL' if errors else 'PASS','shotCount':len(shots),'averageShotSeconds':round((total/fps/len(shots)),3) if fps>0 and shots else None,'coveredEvents':sorted(covered),'errors':errors},ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
