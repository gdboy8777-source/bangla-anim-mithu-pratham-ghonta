#!/usr/bin/env python3
"""Flag duplicate literal SVG/JSX id attributes as potential rendered-DOM collisions.
Dynamic IDs/useId are not resolved here; run a browser DOM uniqueness test as well.
"""
import argparse, json, re, sys
from collections import defaultdict
from pathlib import Path
PATTERN=re.compile(r"""\bid\s*=\s*["']([^"']+)["']""")

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--root',default='src'); ap.add_argument('--strict',action='store_true'); ap.add_argument('--json-out'); args=ap.parse_args()
    root=Path(args.root); files=[]
    if root.is_file(): files=[root]
    elif root.exists(): files=[p for p in root.rglob('*') if p.suffix.lower() in {'.tsx','.ts','.jsx','.js','.svg'}]
    occurrences=defaultdict(list)
    for p in files:
        try: text=p.read_text(encoding='utf-8')
        except UnicodeDecodeError: continue
        for m in PATTERN.finditer(text): occurrences[m.group(1)].append({'file':str(p),'line':text.count('\n',0,m.start())+1})
    duplicates={k:v for k,v in occurrences.items() if len(v)>1}
    report={'status':'FAIL' if duplicates and args.strict else ('REVIEW' if duplicates else 'PASS'),'filesScanned':len(files),'literalIds':sum(map(len,occurrences.values())),'duplicateIds':duplicates,'note':'Static scan flags possible collisions. Validate actual rendered DOM because independent components may or may not coexist, and dynamic IDs are not resolved.'}
    out=json.dumps(report,ensure_ascii=False,indent=2); print(out)
    if args.json_out: Path(args.json_out).write_text(out+'\n',encoding='utf-8')
    return 1 if duplicates and args.strict else 0
if __name__=='__main__': sys.exit(main())
