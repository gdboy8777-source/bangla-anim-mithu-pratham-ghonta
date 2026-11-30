#!/usr/bin/env python3
"""Conservative static scan for nondeterministic browser/runtime APIs and forbidden 3D imports.
This is a review gate, not a full JavaScript parser. Use a narrow reasoned allowlist only.
"""
import argparse, json, re, sys
from pathlib import Path
EXT={'.js','.jsx','.ts','.tsx'}
RULES=[
 ('unseeded random','\\bMath\\.random\\s*\\('),
 ('wall-clock dependency','\\bDate\\.now\\s*\\('),
 ('timer-based animation','\\b(?:setTimeout|setInterval|requestAnimationFrame)\\s*\\('),
 ('render-time network dependency','\\b(?:fetch|XMLHttpRequest|WebSocket)\\b'),
 ('3D dependency','(?:@remotion/three|from\\s+[\"\\\']three[\"\\\']|require\\s*\\(\\s*[\"\\\']three[\"\\\'])'),
 ('WebGL pipeline','(?:WebGLRenderer|getContext\\s*\\(\\s*[\"\\\']webgl)'),
]
SKIP={'.git','node_modules','dist','build','.next','coverage','__pycache__','tests','fixtures'}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.',type=Path); ap.add_argument('--allowlist',type=Path); ap.add_argument('--paths',nargs='*',default=['src']); a=ap.parse_args()
    root=a.root.resolve(); allowed={}
    if a.allowlist:
        obj=json.loads(a.allowlist.read_text(encoding='utf-8'))
        for item in obj.get('exceptions',[]):
            if not str(item.get('reason','')).strip():
                print('FAIL: allowlist exception missing reason'); return 1
            allowed.setdefault(item.get('path'),set()).add(item.get('rule'))
    errors=[]; scanned=0
    for base in a.paths:
        bp=(root/base).resolve()
        if not bp.exists(): continue
        for f in bp.rglob('*'):
            if not f.is_file() or f.suffix.lower() not in EXT or any(x in SKIP for x in f.parts): continue
            scanned+=1; rel=f.relative_to(root).as_posix()
            try: lines=f.read_text(encoding='utf-8').splitlines()
            except UnicodeDecodeError: errors.append(f'{rel}: source is not valid UTF-8'); continue
            for no,line in enumerate(lines,1):
                # Drop simple full-line comments to reduce obvious false positives; complex template strings still need human review.
                stripped=line.lstrip()
                if stripped.startswith('//') or stripped.startswith('*'): continue
                for label,pat in RULES:
                    if re.search(pat,line):
                        key=label
                        if key not in allowed.get(rel,set()): errors.append(f'{rel}:{no}: {label} (review or add a reasoned narrow exception)')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f'PASS: scanned {scanned} source files; no unapproved nondeterministic/browser/3D patterns')
    print('NOTE: conservative static scan; combine with ESLint, typecheck and rendered deterministic-frame tests.')
    return 0
if __name__=='__main__': sys.exit(main())
