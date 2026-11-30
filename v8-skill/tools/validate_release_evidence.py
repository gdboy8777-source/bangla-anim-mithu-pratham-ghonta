#!/usr/bin/env python3
"""Fail release for unresolved critical defects or unsupported completion claims."""
import argparse, json, sys
from pathlib import Path
LEVEL={'E0':0,'E1':1,'E2':2,'E3':3,'E4':4,'E5':5}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args()
    d=json.loads(a.input.read_text(encoding='utf-8')); root=a.root.resolve(); errors=[]
    for x in d.get('defects',[]):
        did=x.get('id','?'); sev=x.get('severity'); status=x.get('status')
        if sev in {'P0','P1'} and status not in {'FIXED','WAIVED_WITH_APPROVAL'}: errors.append(f'{did}: unresolved {sev} defect')
        if sev in {'P0','P1'} and status=='FIXED':
            for k in ('rootCause','regressionTestId','beforeEvidence','afterEvidence'):
                if not str(x.get(k,'')).strip(): errors.append(f'{did}: fixed critical defect missing {k}')
            for k in ('beforeEvidence','afterEvidence'):
                raw=x.get(k); rel=Path(raw) if raw else None
                if rel and (rel.is_absolute() or '..' in rel.parts): errors.append(f'{did}: unsafe {k} path')
                elif rel and not (root/rel).is_file(): errors.append(f'{did}: {k} file missing')
        if sev in {'P0','P1'} and status=='WAIVED_WITH_APPROVAL':
            if not str(x.get('waiverApprovedBy','')).strip(): errors.append(f'{did}: waiver approval missing')
            if not str(x.get('waiverReason','')).strip(): errors.append(f'{did}: waiver reason missing')
    for x in d.get('claims',[]):
        cid=x.get('id','?'); actual=LEVEL.get(x.get('evidenceLevel'),-1); required=LEVEL.get(x.get('requiredEvidenceLevel'),99)
        if actual<required: errors.append(f'{cid}: evidence level {x.get("evidenceLevel")} below required {x.get("requiredEvidenceLevel")}')
        p=x.get('evidencePath')
        if p:
            rel=Path(p)
            if rel.is_absolute() or '..' in rel.parts: errors.append(f'{cid}: unsafe evidence path')
            elif not (root/rel).is_file(): errors.append(f'{cid}: evidence file missing')
        elif required>0: errors.append(f'{cid}: evidence path missing')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print('PASS: no unresolved P0/P1 defects and claims meet evidence requirements'); return 0
if __name__=='__main__': sys.exit(main())
