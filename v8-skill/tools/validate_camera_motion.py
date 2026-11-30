#!/usr/bin/env python3
"""Validate measured camera movement, overscan safety and depth parallax evidence."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True); ap.add_argument('--tolerance',type=float,default=0.25); args=ap.parse_args()
    d=json.loads(Path(args.input).read_text(encoding='utf-8')); errors=[]; warnings=[]
    tests=d.get('zoomTests',[])
    if not tests: errors.append('no zoomTests supplied')
    for i,t in enumerate(tests):
        z=float(t.get('zoom',-1)); ox=float(t.get('requestedPanX',0)); oy=float(t.get('requestedPanY',0)); ax=float(t.get('actualPanX',0)); ay=float(t.get('actualPanY',0))
        if z<=0: errors.append(f'zoomTest[{i}]: invalid zoom')
        if abs(ox)>args.tolerance and abs(ax-ox)>args.tolerance: errors.append(f'zoomTest[{i}]: requested X pan was clamped/altered ({ox} -> {ax})')
        if abs(oy)>args.tolerance and abs(ay-oy)>args.tolerance: errors.append(f'zoomTest[{i}]: requested Y pan was clamped/altered ({oy} -> {ay})')
        if abs(z-1.0)<1e-6 and (abs(ox)>args.tolerance or abs(oy)>args.tolerance) and not t.get('overscanEnabled'):
            warnings.append(f'zoomTest[{i}]: zoom=1 pan needs verified overscan or equivalent safe world bounds')
        if int(t.get('blankEdgePixels',0))>0: errors.append(f'zoomTest[{i}]: camera motion exposes blank edge pixels')
    parallax=d.get('parallaxTests',[])
    if len(parallax)>=3:
        ordered=sorted((abs(float(x.get('actualDisplacement',0))),x.get('layer','?')) for x in parallax)
        vals=[x[0] for x in ordered]
        if max(vals)-min(vals)<=args.tolerance: errors.append('parallax layers have indistinguishable displacement; scene behaves as a flat plane')
        # Expected relative order is foreground > midground > background where all three are declared.
        by={x.get('layer'):abs(float(x.get('actualDisplacement',0))) for x in parallax}
        if all(k in by for k in ('foreground','midground','background')) and not (by['foreground']>by['midground']>by['background']):
            errors.append('parallax displacement order must be foreground > midground > background')
    elif d.get('parallaxExpected',False): errors.append('parallax expected but fewer than three depth-plane tests supplied')
    report={'status':'FAIL' if errors else ('REVIEW' if warnings else 'PASS'),'zoomTestCount':len(tests),'parallaxLayerCount':len(parallax),'errors':errors,'warnings':warnings}
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': sys.exit(main())
