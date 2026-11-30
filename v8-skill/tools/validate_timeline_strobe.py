#!/usr/bin/env python3
"""Flag accidental micro-shots and dialogue A->default-wide->same-close-up ping-pong."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',required=True); ap.add_argument('--fps',type=float,default=None)
    ap.add_argument('--review-under-seconds',type=float,default=0.5); ap.add_argument('--pingpong-window-seconds',type=float,default=2.5)
    args=ap.parse_args(); d=json.loads(Path(args.input).read_text(encoding='utf-8')); fps=args.fps or d.get('fps',24)
    if not isinstance(fps,(int,float)) or fps<=0: print('FAIL: invalid fps'); return 1
    shots=sorted(d.get('shots',[]),key=lambda s:s.get('startFrame',-1)); errors=[]; warnings=[]; seen=set()
    for s in shots:
        sid=s.get('id','?')
        if sid in seen: errors.append(f'{sid}: duplicate shot ID')
        seen.add(sid)
        try: start,end=int(s['startFrame']),int(s['endFrame'])
        except Exception: errors.append(f'{sid}: missing frame bounds'); continue
        dur=end-start
        if start<0 or dur<=0: errors.append(f'{sid}: invalid interval [{start},{end})'); continue
        sec=dur/fps
        if dur==1 and not (s.get('intentionalFlash') and s.get('editRationale')):
            errors.append(f'{sid}: unmotivated 1-frame shot')
        elif sec<args.review_under_seconds and not (s.get('intentionalFlash') and s.get('editRationale')):
            warnings.append(f'{sid}: short shot {sec:.3f}s needs editorial review/rationale')
        if not s.get('locationId'): errors.append(f'{sid}: missing locationId')
    # A -> short default wide/master -> A with same speaker and composition is suspicious ping-pong.
    for i in range(len(shots)-2):
        a,b,c=shots[i:i+3]
        same_speaker=a.get('speakerId') and a.get('speakerId')==c.get('speakerId')
        same_comp=a.get('compositionKey') and a.get('compositionKey')==c.get('compositionKey')
        mid_type=str(b.get('shotType','')).upper()
        mid_sec=(int(b.get('endFrame',0))-int(b.get('startFrame',0)))/fps
        default_mid=mid_type in {'WIDE','MASTER','ESTABLISHING','DEFAULT_WIDE'}
        if same_speaker and same_comp and default_mid and mid_sec<args.pingpong_window_seconds and not b.get('editRationale'):
            errors.append(f"{a.get('id')}->{b.get('id')}->{c.get('id')}: suspected dialogue A-wide-A ping-pong ({mid_sec:.3f}s)")
    # Check chronological overlap; intentional overlap needs explicit transition metadata.
    for a,b in zip(shots,shots[1:]):
        if int(b.get('startFrame',0)) < int(a.get('endFrame',0)) and not b.get('overlapRationale'):
            errors.append(f"{a.get('id')}->{b.get('id')}: overlapping shot ranges without overlapRationale")
    report={'status':'FAIL' if errors else ('REVIEW' if warnings else 'PASS'),'shotCount':len(shots),'errors':errors,'warnings':warnings,'fps':fps}
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': sys.exit(main())
