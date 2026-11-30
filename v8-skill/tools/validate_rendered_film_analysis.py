#!/usr/bin/env python3
"""Require every high-risk pixel-scan finding to be fixed or explicitly reviewed."""
import argparse,json,sys
from pathlib import Path

def load(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def key_range(x): return (int(x.get('startFrame',-1)),int(x.get('endFrame',-1)))
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--analysis',required=True,type=Path); ap.add_argument('--review',required=True,type=Path); ap.add_argument('--min-shot-frames',type=int,default=36); ap.add_argument('--max-exposure-delta',type=float,default=45.0); ap.add_argument('--still-threshold',type=float,default=.55); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try: r=load(a.analysis); v=load(a.review)
 except Exception as e: print('FAIL: cannot read input:',e); return 2
 errors=[]; warnings=[]
 if not v.get('reviewer') or not v.get('reviewedAt'): errors.append('reviewer and reviewedAt are required')
 if v.get('sourceVideoSha256')!=r.get('video',{}).get('sha256'): errors.append('review sourceVideoSha256 does not match analyzed MP4')
 approvals=v.get('approvedShortSegments',[]); approved_ranges={key_range(x):x for x in approvals}
 for s in r.get('shortSegments',[]):
  if s.get('frameCount',999999)<a.min_shot_frames and key_range(s) not in approved_ranges: errors.append(f"unreviewed short segment {s.get('startFrame')}..{s.get('endFrame')} ({s.get('frameCount')}f)")
  elif key_range(s) in approved_ranges and (not approved_ranges[key_range(s)].get('reason') or not approved_ranges[key_range(s)].get('evidencePath')): errors.append(f"short segment approval lacks reason/evidence: {key_range(s)}")
  elif key_range(s) in approved_ranges and not (root/approved_ranges[key_range(s)]['evidencePath']).is_file(): errors.append(f"short segment evidence file missing: {key_range(s)}")
 flash_approved={key_range(x):x for x in v.get('approvedFlashSegments',[])}
 for s in r.get('flashSegments',[]):
  if key_range(s) not in flash_approved: errors.append(f"unreviewed possible flash segment {s.get('startFrame')}..{s.get('endFrame')} ({s.get('frameCount')}f)")
  elif not flash_approved[key_range(s)].get('reason') or not flash_approved[key_range(s)].get('evidencePath'): errors.append(f"flash-segment review lacks reason/evidence: {key_range(s)}")
  elif not (root/flash_approved[key_range(s)]['evidencePath']).is_file(): errors.append(f"flash-segment evidence file missing: {key_range(s)}")
 exp_approved={int(x.get('frame',-1)):x for x in v.get('approvedExposureJumps',[])}
 for x in r.get('exposureJumps',[]):
  if x.get('absoluteDelta',0)>a.max_exposure_delta:
   apv=exp_approved.get(int(x['frame']))
   if not apv: errors.append(f"unreviewed exposure jump at frame {x['frame']} delta={x['delta']}")
   elif not apv.get('reason') or not apv.get('evidencePath'): errors.append(f"exposure approval lacks reason/evidence at frame {x['frame']}")
   elif not (root/apv['evidencePath']).is_file(): errors.append(f"exposure evidence file missing at frame {x['frame']}")
 within_approved={x.get('shotId'):x for x in v.get('approvedWithinShotExposure',[]) if x.get('shotId')}
 for x in r.get('withinShotExposureAlerts',[]):
  apv=within_approved.get(x.get('shotId'))
  if not apv: errors.append(f"unreviewed within-shot exposure swing: {x.get('shotId')} range={x.get('lumaRange')}")
  elif not apv.get('reason') or not apv.get('evidencePath'): errors.append(f"within-shot exposure review lacks reason/evidence: {x.get('shotId')}")
  elif not (root/apv['evidencePath']).is_file(): errors.append(f"within-shot exposure evidence file missing: {x.get('shotId')}")
 contracts={x.get('shotId'):x for x in v.get('motionContracts',[]) if x.get('shotId')}
 approved_static={x.get('shotId'):x for x in v.get('approvedStaticShots',[]) if x.get('shotId')}
 for s in r.get('shotMetrics',[]):
  motion_value=s.get('roiMedianDiff',s.get('medianDiff',1))
  if motion_value>=a.still_threshold: continue
  sid=s.get('shotId'); contract=contracts.get(sid)
  if contract and contract.get('motionRequired') is True: errors.append(f"required-motion shot is near-static: {sid} motionDiff={motion_value}")
  elif contract and contract.get('motionRequired') is False:
   if not contract.get('intentionalHoldReason') or not contract.get('reviewEvidencePath'): errors.append(f"intentional static shot lacks rationale/evidence: {sid}")
   elif not (root/contract['reviewEvidencePath']).is_file(): errors.append(f"intentional static shot evidence file missing: {sid}")
  elif sid in approved_static:
   if not approved_static[sid].get('reason') or not approved_static[sid].get('evidencePath'): errors.append(f"static shot approval lacks reason/evidence: {sid}")
   elif not (root/approved_static[sid]['evidencePath']).is_file(): errors.append(f"static shot evidence file missing: {sid}")
  else: warnings.append(f"near-static metric needs shot contract/review: {sid}")
 scan=r.get('scan',{})
 if scan.get('decodeComplete') is False: errors.append('decoded frame count differs from container-reported frame count')
 if scan.get('decodeErrors'): errors.append('decoder reported errors')
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; [print(' REVIEW - '+x) for x in warnings]; return 1
 print(f"PASS: pixel findings reconciled; warnings={len(warnings)}")
 for x in warnings: print('REVIEW:',x)
 return 0
if __name__=='__main__': raise SystemExit(main())
