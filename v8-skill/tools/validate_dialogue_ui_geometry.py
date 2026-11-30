#!/usr/bin/env python3
"""Check final bubble/subtitle geometry after text shaping and collision placement."""
import argparse,json,sys
from pathlib import Path

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
 try:d=json.loads(a.input.read_text(encoding='utf-8'))
 except Exception as e: print('FAIL:',e); return 2
 W=int(d.get('frameWidth',0)); H=int(d.get('frameHeight',0)); m=int(d.get('safeMargin',28)); errors=[]
 if W<=0 or H<=0: errors.append('frameWidth/frameHeight required')
 for b in d.get('blocks',[]):
  bid=b.get('id'); mode=b.get('mode','BUBBLE'); x=b.get('x'); y=b.get('y'); w=b.get('width'); h=b.get('height')
  if not all(isinstance(v,(int,float)) for v in [x,y,w,h]): errors.append(f'{bid}: missing numeric final geometry'); continue
  if x<m or y<m or x+w>W-m or y+h>H-m: errors.append(f'{bid}: box outside safe frame margins')
  if not b.get('textMeasuredWithFinalFont'): errors.append(f'{bid}: final font shaping/measurement unverified')
  if b.get('clipped') is True or b.get('overflow') is True: errors.append(f'{bid}: text clipping/overflow')
  if mode=='BUBBLE':
   if not b.get('visibleSpeakerId'): errors.append(f'{bid}: bubble has no visible speaker anchor')
   tail=b.get('tailTip'); mouth=b.get('speakerMouth')
   if not isinstance(tail,dict) or not isinstance(mouth,dict): errors.append(f'{bid}: tail and speakerMouth points required')
   else:
    tx=tail.get('x',-1); ty=tail.get('y',-1)
    if not (m<=tx<=W-m and m<=ty<=H-m): errors.append(f'{bid}: tail tip falls outside safe frame')
    dist=((tx-mouth.get('x',0))**2+(ty-mouth.get('y',0))**2)**.5
    if dist>float(b.get('maxTailDistance',180)): errors.append(f'{bid}: tail points too far from speaker mouth ({dist:.1f}px)')
    if b.get('tailRecomputedAfterPlacement') is not True: errors.append(f'{bid}: tail not recomputed after collision placement')
  if not b.get('native1080pEvidence'): errors.append(f'{bid}: native-scale evidence missing')
  elif not (root/b.get('native1080pEvidence')).is_file(): errors.append(f'{bid}: native-scale evidence file missing')
 if errors:
  print('FAIL'); [print(' - '+x) for x in errors]; return 1
 print(f"PASS: {len(d.get('blocks',[]))} dialogue UI blocks within geometry contract")
 return 0
if __name__=='__main__': raise SystemExit(main())
