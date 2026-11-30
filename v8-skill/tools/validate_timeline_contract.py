#!/usr/bin/env python3
"""Validate frame ranges, gaps, overlaps, transitions and composition bounds."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); args=ap.parse_args()
    d=json.loads(args.input.read_text(encoding='utf-8')); errors=[]; fps=d.get('fps'); total=d.get('durationFrames')
    if not isinstance(fps,(int,float)) or fps<=0: errors.append('fps must be positive')
    if not isinstance(total,int) or total<=0: errors.append('durationFrames must be positive integer')
    segments=d.get('segments',d.get('shots',[])); seen=set(); valid=[]
    for i,s in enumerate(segments):
        sid=s.get('id',s.get('shotId',f'index-{i}'))
        if sid in seen: errors.append(f'duplicate segment id: {sid}')
        seen.add(sid)
        a,b=s.get('startFrame'),s.get('endFrame')
        if not isinstance(a,int) or not isinstance(b,int) or b<=a: errors.append(f'{sid}: invalid half-open frame range'); continue
        if isinstance(total,int) and (a<0 or b>total): errors.append(f'{sid}: range outside composition')
        valid.append((a,b,sid,s))
    valid.sort()
    gaps=d.get('intentionalGaps',[])
    def gap_covered(a,b):
        return any(isinstance(g.get('startFrame'),int) and isinstance(g.get('endFrame'),int) and g['startFrame']<=a and g['endFrame']>=b and str(g.get('reason','')).strip() for g in gaps)
    for i,(a,b,sid,s) in enumerate(valid):
        if i==0 and a>0 and not gap_covered(0,a): errors.append(f'undeclared gap before {sid}: [0,{a})')
        if i:
            pa,pb,pid,ps=valid[i-1]
            if a>pb and not gap_covered(pb,a): errors.append(f'undeclared gap between {pid} and {sid}: [{pb},{a})')
        # Compare every overlapping pair; checking only adjacent sorted segments misses nested overlaps.
        for pa,pb,pid,ps in valid[:i]:
            if a < pb and pa < b:
                t1=s.get('transitionId'); t0=ps.get('transitionId')
                k1=s.get('transitionKind'); k0=ps.get('transitionKind')
                allowed={'DISSOLVE','WIPE','COMPOSITE','MATCH_COMPOSITE'}
                if not (t1 and t1==t0 and k1==k0 and k1 in allowed): errors.append(f'unapproved overlap between {pid} and {sid}')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f'PASS: {len(valid)} segments; frame ranges and declared gaps/overlaps valid'); return 0
if __name__=='__main__': sys.exit(main())
