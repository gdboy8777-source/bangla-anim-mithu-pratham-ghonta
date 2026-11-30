#!/usr/bin/env python3
"""Validate a structured pre/post edit report for protected file and destructive changes."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True,type=Path); a=ap.parse_args(); d=json.loads(a.input.read_text(encoding='utf-8')); errors=[]
    if not str(d.get('repositoryUrl','')).startswith('https://github.com/'): errors.append('repositoryUrl must identify the intended GitHub repository')
    if not str(d.get('baseCommit','')).strip(): errors.append('baseCommit missing')
    if d.get('preexistingChangesPreserved') is not True: errors.append('pre-existing changes not confirmed preserved')
    if d.get('dedicatedBranch') is not True: errors.append('dedicated task branch not confirmed')
    for x in d.get('protectedFileChanges',[]):
        if x.get('changed') and x.get('approved') is not True: errors.append(f'{x.get("path")}: protected file changed without approval')
    for x in d.get('destructiveOperations',[]):
        if x.get('performed') and x.get('approved') is not True: errors.append(f'{x.get("operation")}: destructive operation without approval')
    if d.get('diffReviewed') is not True: errors.append('diff review not confirmed')
    if d.get('testsPassed') is not True: errors.append('targeted tests not passed')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print('PASS: repository change transaction meets safety contract'); return 0
if __name__=='__main__': sys.exit(main())
