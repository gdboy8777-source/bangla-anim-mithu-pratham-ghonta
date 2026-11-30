#!/usr/bin/env python3
"""Validate measured text layout, Bengali glyph coverage and safe-area evidence."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); a=ap.parse_args()
    d=json.loads(a.input.read_text(encoding='utf-8')); errors=[]; items=d.get('textBlocks',[]); seen=set()
    for x in items:
        tid=x.get('id')
        if not tid or tid in seen: errors.append(f'missing/duplicate text block id: {tid}')
        seen.add(tid)
        for k in ('fontFamily','fontFile','renderedEvidence','sourceTextSha256','renderedTextSha256'):
            if not str(x.get(k,'')).strip(): errors.append(f'{tid}: {k} missing')
        for k in ('fontResolved','glyphCoverageChecked','insideSafeArea'):
            if x.get(k) is not True: errors.append(f'{tid}: {k} must be true')
        if x.get('sourceTextSha256') and x.get('renderedTextSha256') and str(x['sourceTextSha256']).lower()!=str(x['renderedTextSha256']).lower(): errors.append(f'{tid}: rendered text differs from approved source text')
        if x.get('overflowX') is True or x.get('overflowY') is True or x.get('clipped') is True: errors.append(f'{tid}: text overflow/clipping')
        w=x.get('measuredWidth'); mw=x.get('maxWidth'); h=x.get('measuredHeight'); mh=x.get('maxHeight')
        if all(isinstance(v,(int,float)) for v in (w,mw)) and w>mw: errors.append(f'{tid}: measured width exceeds text box')
        if all(isinstance(v,(int,float)) for v in (h,mh)) and h>mh: errors.append(f'{tid}: measured height exceeds text box')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f'PASS: {len(items)} text blocks report resolved font, glyph coverage and safe layout'); return 0
if __name__=='__main__': sys.exit(main())
