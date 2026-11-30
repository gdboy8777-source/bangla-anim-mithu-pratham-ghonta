#!/usr/bin/env python3
"""Ensure every visible speaker with active dialogue is bound to the canonical lip-sync cue source."""
import argparse, json, sys
from pathlib import Path

def overlaps(a0,a1,b0,b1): return a0 < b1 and b0 < a1

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True); args=ap.parse_args()
    d=json.loads(Path(args.input).read_text(encoding='utf-8')); errors=[]; warnings=[]
    shots={s.get('id'):s for s in d.get('shots',[]) if s.get('id')}
    for span in d.get('dialogueSpans',[]):
        if not span.get('requiresLipSync',False): continue
        sid=span.get('speakerId'); did=span.get('id','?')
        for shot_id in span.get('visibleShotIds',[]):
            sh=shots.get(shot_id)
            if not sh: errors.append(f'{did}: unknown visibleShotId {shot_id}'); continue
            if not overlaps(int(span.get('startFrame',0)),int(span.get('endFrame',0)),int(sh.get('startFrame',0)),int(sh.get('endFrame',0))):
                warnings.append(f'{did}/{shot_id}: declared visible shot does not overlap dialogue frames')
            if sid not in sh.get('visibleSpeakers',[]): errors.append(f'{did}/{shot_id}: speaker {sid} not declared visible in shot')
            matches=[b for b in sh.get('rigBindings',[]) if b.get('speakerId')==sid]
            if len(matches)!=1: errors.append(f'{did}/{shot_id}: expected exactly one rig binding for speaker {sid}, found {len(matches)}'); continue
            binding=matches[0]
            if not binding.get('hasMouthShapeProp'): errors.append(f'{did}/{shot_id}: rig {binding.get("rigComponent")} has no mouthShape prop binding')
            if binding.get('mouthCueSource')!='canonical': errors.append(f'{did}/{shot_id}: rig is not connected to canonical lip-sync cue source')
            if not binding.get('enabled',False): errors.append(f'{did}/{shot_id}: speaker mouth animation is disabled')
    report={'status':'FAIL' if errors else ('REVIEW' if warnings else 'PASS'),'shotCount':len(shots),'dialogueSpanCount':len(d.get('dialogueSpans',[])),'errors':errors,'warnings':warnings}
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': sys.exit(main())
