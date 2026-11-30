#!/usr/bin/env python3
"""Scan current repository files for common secret patterns and prohibited public paths.
Reports locations only; never prints matched secret values. For Git history use a dedicated
history scanner/secret-scanning service as well; this tool only scans the working tree.
"""
import argparse, json, os, re, sys
from pathlib import Path
PATTERNS=[
 ('GitHub token',re.compile(r'\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|gho_[A-Za-z0-9]{20,}|ghs_[A-Za-z0-9]{20,})\b')),
 ('AWS access key',re.compile(r'\bAKIA[0-9A-Z]{16}\b')),
 ('private key header',re.compile(r'-----BEGIN (?:OPENSSH|RSA|EC|DSA) PRIVATE KEY-----')),
 ('generic high-confidence secret assignment',re.compile(r'(?i)\b(?:api[_-]?key|client[_-]?secret|access[_-]?token)\s*[:=]\s*["\'][A-Za-z0-9_\-/+=]{24,}["\']')),
]
SKIP_DIRS={'.git','node_modules','.next','dist','build','.cache','.venv','venv','__pycache__'}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--root',default='.',type=Path); ap.add_argument('--policy',type=Path); a=ap.parse_args(); root=a.root.resolve(); errors=[]; warnings=[]
    restricted=[]
    if a.policy:
        pol=json.loads(a.policy.read_text(encoding='utf-8')); restricted=pol.get('restrictedPathPrefixes',[])
    for base,dirs,files in os.walk(root):
        dirs[:]=[d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            p=Path(base)/name; rel=p.relative_to(root).as_posix()
            if name=='.env' or (name.endswith(('.pem','.p12','.pfx')) and not name.endswith('.pub')): errors.append(f'{rel}: sensitive file type/path in public working tree')
            if any(rel==x or rel.startswith(x.rstrip('/')+'/') for x in restricted): errors.append(f'{rel}: path prohibited by public content policy')
            try:
                if p.stat().st_size>8*1024*1024: continue
                raw=p.read_bytes()
                if b'\x00' in raw[:8192]: continue
                txt=raw.decode('utf-8',errors='ignore')
            except OSError: continue
            for label,pat in PATTERNS:
                if pat.search(txt): errors.append(f'{rel}: possible {label} detected (value redacted)')
    if errors:
        print('FAIL'); [print(' - '+e) for e in sorted(set(errors))]; return 1
    print('PASS: working tree scan found no configured secret/path violations')
    print('NOTE: this is not a Git-history scan and does not replace GitHub secret scanning/push protection.')
    return 0
if __name__=='__main__': sys.exit(main())
