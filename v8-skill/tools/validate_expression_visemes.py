#!/usr/bin/env python3
"""Check emotion/viseme compatibility and per-character mouth evidence."""
import argparse,json,sys
from pathlib import Path

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL:',e); return 2
 errors=[]; matrix=d.get('compatibilityMatrix',{})
 for s in d.get('samples',[]):
  sid=s.get('id'); emo=s.get('emotion'); vis=s.get('viseme'); mouth=s.get('mouthShape')
  allowed=matrix.get(emo,{}).get(vis)
  if allowed is None: errors.append(f'{sid}: no compatibility rule for emotion={emo} viseme={vis}')
  elif mouth not in allowed: errors.append(f'{sid}: mouthShape {mouth} incompatible with {emo}/{vis}')
  if not isinstance(s.get('toothless'),bool) or not isinstance(s.get('teethVisible'),bool): errors.append(f'{sid}: explicit toothless/teethVisible state required')
  if s.get('toothless') is True and s.get('teethVisible') is True: errors.append(f'{sid}: toothless character exposes teeth')
  if s.get('jawMotionRequired') is True and s.get('jawMotionVerified') is not True: errors.append(f'{sid}: required jaw motion not verified')
  if s.get('dialogueVisible') is True and s.get('mouthCoverageVerified') is not True: errors.append(f'{sid}: visible dialogue lacks mouth coverage')
  if not s.get('nativeScaleEvidence'): errors.append(f'{sid}: native-scale render evidence missing')
  elif not (root/s.get('nativeScaleEvidence')).is_file(): errors.append(f'{sid}: native-scale evidence file missing')
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; return 1
 print(f"PASS: {len(d.get('samples',[]))} expression/viseme samples")
 return 0
if __name__=='__main__': raise SystemExit(main())
