#!/usr/bin/env python3
"""Require render-grounded evidence categories and reviewer sign-off."""
import argparse,json,sys,hashlib
from pathlib import Path
REQUIRED={'all_shot_contact_sheets','pixel_anomaly_sheets','viseme_motion_samples','character_identity_sheets','story_critical_prop_sheets','dialogue_ui_sheets','must_show_event_reel','soundscape_review','opening_climax_ending_clips','chunk_seam_clips'}
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL:',e); return 2
 errors=[]; present=set(); seen=set()
 if not d.get('sourceVideoSha256') or not d.get('renderRunId') or not d.get('sourceCommit'): errors.append('sourceVideoSha256, renderRunId and sourceCommit are required')
 for e in d.get('evidence',[]):
  cat=e.get('category')
  if cat in seen: errors.append(f'duplicate evidence category: {cat}')
  seen.add(cat); present.add(cat)
  p=e.get('path')
  if not p or not (root/p).is_file(): errors.append(f"{e.get('category')}: evidence file missing: {p}")
  if e.get('reviewStatus') not in {'PASS','REVIEWED'}: errors.append(f"{e.get('category')}: reviewStatus must be PASS or REVIEWED, got {e.get('reviewStatus')}")
 for c in sorted(REQUIRED-present): errors.append(f'missing evidence category: {c}')
 if not d.get('independentReviewer'): errors.append('independentReviewer required')
 if d.get('implementationAgentApprovedAlone') is True: errors.append('implementation agent cannot be sole approver')
 for x in d.get('defectClosures',[]):
  for f in ['defectId','rootCause','sourceCommit','regressionTestId','beforeEvidencePath','afterEvidencePath','reviewer','status']:
   if not x.get(f): errors.append(f"defect closure missing {f}: {x.get('defectId')}")
  for f in ['beforeEvidencePath','afterEvidencePath']:
   p=x.get(f)
   if p and not (root/p).is_file(): errors.append(f"{x.get('defectId')}: {f} missing: {p}")
  if x.get('status')=='OPEN' and x.get('severity') in {'P0','P1'}: errors.append(f"unresolved {x.get('severity')} defect: {x.get('defectId')}")
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; return 1
 print(f"PASS: visual proof pack contains {len(present)} required evidence categories")
 return 0
if __name__=='__main__': raise SystemExit(main())
