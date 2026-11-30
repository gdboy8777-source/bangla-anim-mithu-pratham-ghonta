#!/usr/bin/env python3
"""Validate source-utterance -> required-event -> shot -> evidence traceability."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input',required=True); ap.add_argument('--require-evidence',action='store_true'); ap.add_argument('--root',default='.')
    args=ap.parse_args(); data=json.loads(Path(args.input).read_text(encoding='utf-8')); errors=[]; warnings=[]
    shots={s.get('id'):s for s in data.get('shots',[]) if s.get('id')}
    event_owner={}
    for u in data.get('utterances',[]):
        uid=u.get('id','?'); events=u.get('requiredEvents',[])
        hold=u.get('intentionalHold')
        if not events and not (hold and hold.get('reason')):
            errors.append(f'{uid}: no required visual events and no justified intentional hold')
        for ev in events:
            eid=ev.get('id','?'); priority=ev.get('priority','MUST_SHOW'); assigned=ev.get('shotIds',[])
            if not ev.get('action'):
                errors.append(f'{uid}/{eid}: action is empty')
            if 'plannedStartFrame' in ev and int(ev['plannedStartFrame']) < int(u.get('startFrame', 0)) and not ev.get('allowAnticipation', False):
                errors.append(f'{uid}/{eid}: event is placed before its narration anchor without approved anticipation')
            if args.require_evidence and priority=='MUST_SHOW' and not ev.get('evidenceIds'):
                errors.append(f'{uid}/{eid}: MUST_SHOW event has no event-specific evidenceIds')
            if priority=='MUST_SHOW' and not assigned:
                errors.append(f'{uid}/{eid}: MUST_SHOW event has no shot assignment')
            resolved=[]
            for sid in assigned:
                if sid not in shots: errors.append(f'{uid}/{eid}: unknown shotId {sid}'); continue
                resolved.append(shots[sid])
                if eid not in shots[sid].get('implementedEventIds',[]): errors.append(f'{uid}/{eid}: shot {sid} does not declare implementedEventId')
            if priority=='MUST_SHOW' and not resolved:
                errors.append(f'{uid}/{eid}: no resolvable shot')
            if eid in event_owner: warnings.append(f'{eid}: appears in multiple utterance records ({event_owner[eid]}, {uid})')
            event_owner[eid]=uid
    for sid,shot in shots.items():
        if not shot.get('locationId'): errors.append(f'{sid}: missing locationId (generic location fallback forbidden)')
        evs=shot.get('implementedEventIds',[])
        for eid in evs:
            if eid not in event_owner: errors.append(f'{sid}: references unowned/unknown event {eid}')
        if args.require_evidence:
            evidence=shot.get('evidence') or {}; files=evidence.get('frameFiles',[])
            if not files: errors.append(f'{sid}: no frame evidence files')
            for f in files:
                p=Path(args.root)/f
                if not p.exists(): errors.append(f'{sid}: evidence file missing: {f}')
            if not evidence.get('reviewStatus') or evidence.get('reviewStatus')=='NOT_REVIEWED':
                errors.append(f'{sid}: evidence is not reviewed')
    report={'status':'FAIL' if errors else 'PASS','utteranceCount':len(data.get('utterances',[])),'shotCount':len(shots),'eventCount':len(event_owner),'errors':errors,'warnings':warnings}
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=='__main__': sys.exit(main())
