#!/usr/bin/env python3
"""Validate asset existence, paths, hashes, IDs and rights for a public repository."""
import argparse, hashlib, json, sys
from pathlib import Path

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args()
    d=json.loads(a.input.read_text(encoding='utf-8')); root=a.root.resolve(); errors=[]; seen=set(); assets=d.get('assets',[])
    allowed={'ORIGINAL','LICENSED','PUBLIC_DOMAIN','CC0','CC_BY','CC_BY_SA','NOT_USED'}
    for x in assets:
        aid=x.get('id')
        if not aid or aid in seen: errors.append(f'missing/duplicate asset id: {aid}')
        seen.add(aid)
        if not x.get('used',True): continue
        status=str(x.get('licenseStatus','UNKNOWN')).upper()
        if status not in allowed or status=='NOT_USED': errors.append(f'{aid}: used asset has unknown/invalid rights status')
        if status in {'LICENSED','PUBLIC_DOMAIN','CC_BY','CC_BY_SA'} and not str(x.get('source','')).strip(): errors.append(f'{aid}: source/provenance missing')
        if status in {'CC_BY','CC_BY_SA'} and not str(x.get('attribution','')).strip(): errors.append(f'{aid}: required attribution missing')
        if x.get('repoIncluded',True) and x.get('publicApproved') is not True: errors.append(f'{aid}: asset not approved for public repository')
        raw=x.get('path')
        if not raw: errors.append(f'{aid}: path missing'); continue
        rel=Path(raw)
        if rel.is_absolute() or '..' in rel.parts: errors.append(f'{aid}: unsafe path'); continue
        p=(root/rel).resolve()
        try: p.relative_to(root)
        except ValueError: errors.append(f'{aid}: path escapes asset root'); continue
        if not p.is_file(): errors.append(f'{aid}: file missing: {raw}'); continue
        expected=x.get('sha256')
        if expected and sha(p).lower()!=str(expected).lower(): errors.append(f'{aid}: SHA-256 mismatch')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f'PASS: {len(assets)} assets; used assets have safe paths, rights and public approval'); return 0
if __name__=='__main__': sys.exit(main())
