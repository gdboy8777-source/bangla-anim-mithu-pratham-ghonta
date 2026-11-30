#!/usr/bin/env python3
"""Check Node project has one lockfile and no obvious floating direct dependency refs."""
import argparse, json, sys
from pathlib import Path
FLOAT={'*','latest','next','dev',''}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve(); errors=[]
    pkg=root/'package.json'
    if not pkg.is_file(): print('FAIL: package.json not found'); return 1
    d=json.loads(pkg.read_text(encoding='utf-8'))
    locks=[x for x in ('package-lock.json','npm-shrinkwrap.json','pnpm-lock.yaml','yarn.lock') if (root/x).is_file()]
    if len(locks)!=1: errors.append(f'expected exactly one authoritative lockfile, found {locks}')
    manager=str(d.get('packageManager',''))
    if manager and not any((manager.startswith('npm@') and x in locks for x in ('package-lock.json','npm-shrinkwrap.json')) or (manager.startswith('pnpm@') and 'pnpm-lock.yaml' in locks) or (manager.startswith('yarn@') and 'yarn.lock' in locks) for _ in [0]): errors.append(f'packageManager does not match lockfile: {manager} / {locks}')
    deps={}
    for section in ('dependencies','devDependencies','optionalDependencies'):
        deps.update(d.get(section,{}))
    for name,spec in deps.items():
        spec=str(spec).strip()
        if spec in FLOAT or spec.lower()=='latest': errors.append(f'{name}: floating dependency spec {spec!r}')
        if spec.startswith('git+') and not __import__('re').search(r'#[0-9a-fA-F]{40}$',spec): errors.append(f'{name}: git dependency must pin a full commit SHA')
        if spec.startswith('http://'): errors.append(f'{name}: insecure http dependency URL')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f'PASS: one lockfile present; {len(deps)} direct dependencies checked'); return 0
if __name__=='__main__': sys.exit(main())
