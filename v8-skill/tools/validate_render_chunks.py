#!/usr/bin/env python3
"""Validate exact chunk coverage, statuses, output files, hashes and duration metadata."""
import argparse, hashlib, json, sys
from pathlib import Path

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args()
    d=json.loads(a.input.read_text(encoding='utf-8')); errors=[]; fps=d.get('fps'); total=d.get('totalFrames'); root=a.root.resolve(); chunks=d.get('chunks',[])
    if not isinstance(fps,(int,float)) or fps<=0: errors.append('fps must be positive')
    if not isinstance(total,int) or total<=0: errors.append('totalFrames must be a positive integer')
    seen=set(); valid=[]
    for c in chunks:
        cid=c.get('id')
        if not cid or cid in seen: errors.append(f'missing/duplicate chunk id: {cid}')
        seen.add(cid)
        if c.get('status')!='SUCCEEDED' or c.get('exitCode') not in (0,None): errors.append(f'{cid}: chunk not successful')
        s,e=c.get('startFrame'),c.get('endFrame')
        if not isinstance(s,int) or not isinstance(e,int) or e<=s: errors.append(f'{cid}: invalid frame range'); continue
        valid.append((s,e,cid,c))
        op=c.get('outputPath')
        if not op: errors.append(f'{cid}: outputPath missing'); continue
        rel=Path(op)
        if rel.is_absolute() or '..' in rel.parts: errors.append(f'{cid}: unsafe output path'); continue
        p=(root/rel).resolve()
        try: p.relative_to(root)
        except ValueError: errors.append(f'{cid}: output escapes root'); continue
        if not p.is_file(): errors.append(f'{cid}: output file missing'); continue
        if p.stat().st_size==0: errors.append(f'{cid}: output file is empty')
        if c.get('sha256') and digest(p).lower()!=str(c['sha256']).lower(): errors.append(f'{cid}: output hash mismatch')
    valid.sort()
    if valid and valid[0][0]!=0: errors.append('chunk coverage does not start at frame 0')
    for i,(s,e,cid,c) in enumerate(valid):
        if i and s!=valid[i-1][1]: errors.append(f'chunk boundary gap/overlap between {valid[i-1][2]} and {cid}: {valid[i-1][1]} vs {s}')
        duration=c.get('durationSeconds')
        if isinstance(duration,(int,float)) and isinstance(fps,(int,float)) and abs(duration-(e-s)/fps)>1/fps: errors.append(f'{cid}: duration metadata differs from frame range')
    if isinstance(total,int) and valid and valid[-1][1]!=total: errors.append('chunk coverage does not end at totalFrames')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f'PASS: {len(chunks)} chunks cover [0,{total}) exactly'); return 0
if __name__=='__main__': sys.exit(main())
