#!/usr/bin/env python3
"""Validate complete body topology, pose-specific supports, seams and render evidence."""
import argparse, json, sys
from pathlib import Path
from v8_validation_common import safe_existing_file

POSE_PARTS = {
    'seated_floor': {'torso','pelvis','leftThigh','rightThigh','leftKnee','rightKnee','leftShin','rightShin','leftFoot','rightFoot'},
    'seated_chair': {'torso','pelvis','leftThigh','rightThigh','leftKnee','rightKnee','leftShin','rightShin','leftFoot','rightFoot'},
    'seated_bench': {'torso','pelvis','leftThigh','rightThigh','leftKnee','rightKnee','leftShin','rightShin','leftFoot','rightFoot'},
    'kneeling': {'torso','pelvis','leftKnee','rightKnee','leftShin','rightShin'},
    'crouching': {'torso','pelvis','leftThigh','rightThigh','leftKnee','rightKnee','leftFoot','rightFoot'},
    'lying': {'head','torso','pelvis'},
    'curled': {'head','torso','pelvis'},
    'standing': {'torso','pelvis','leftLeg','rightLeg','leftFoot','rightFoot'}
}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--root',default='.',type=Path); a=ap.parse_args(); root=a.root.resolve()
    try: data=json.loads(a.input.read_text(encoding='utf-8'))
    except Exception as e: print('FAIL: invalid JSON:',e); return 2
    errors=[]; warnings=[]; poses=data.get('poses',[])
    for p in poses:
        pid=p.get('id','?'); typ=p.get('poseType','?'); present=set(p.get('presentParts',[])); declared=set(p.get('requiredParts',[])); required=POSE_PARTS.get(typ,set()) | declared
        missing=required-present
        if missing: errors.append(f'{pid}: missing required anatomical parts {sorted(missing)}')
        if typ in {'seated_floor','seated_chair','seated_bench'}:
            if not {'torso','pelvis','leftThigh','rightThigh'} <= present: errors.append(f'{pid}: seated pose is missing torso/pelvis/thigh continuity')
        seams=p.get('seams',[])
        if not seams: errors.append(f'{pid}: no anatomical seam measurements')
        for s in seams:
            sid=s.get('id','?')
            if s.get('gapPx',1e9)>s.get('maxGapPx',0): errors.append(f'{pid}/{sid}: seam gap exceeds tolerance')
            if s.get('overlapPx',-1)<s.get('minOverlapPx',0): errors.append(f'{pid}/{sid}: seam overlap below minimum')
        contacts=p.get('contacts',[]); targets={c.get('targetType') for c in contacts}
        if typ=='seated_floor' and not any(c.get('bodyPart') in {'pelvis','leftKnee','rightKnee','leftShin','rightShin'} and c.get('targetType') in {'ground','floor','mat'} for c in contacts): errors.append(f'{pid}: floor-seated pose has no pelvis/knee/shin support contact')
        if typ=='seated_chair':
            if 'chair_seat' not in targets: errors.append(f'{pid}: chair pose needs seat contact')
            if not any(c.get('bodyPart') in {'leftFoot','rightFoot','feet'} and c.get('targetType') in {'ground','floor'} for c in contacts): errors.append(f'{pid}: chair pose needs a foot-to-ground contact')
            if not any(c.get('bodyPart') in {'pelvis','leftThigh','rightThigh'} and c.get('targetType')=='chair_seat' for c in contacts): errors.append(f'{pid}: pelvis/thighs must contact chair seat')
        if typ=='seated_bench' and not any(c.get('bodyPart') in {'pelvis','leftThigh','rightThigh'} and c.get('targetType')=='bench' for c in contacts): errors.append(f'{pid}: pelvis/thighs have no bench contact')
        if typ=='standing' and not ({'leftFoot','rightFoot'} <= {c.get('bodyPart') for c in contacts}): errors.append(f'{pid}: standing pose needs both foot contacts or an explicitly modelled support')
        for c in contacts:
            cid=c.get('id','?')
            if c.get('gapPx',1e9)>c.get('maxGapPx',0): errors.append(f'{pid}/{cid}: body-to-support gap exceeds tolerance')
            if c.get('weightBearing') and not c.get('contactCue'): errors.append(f'{pid}/{cid}: weight-bearing contact lacks a contact cue')
        for key in ('nativeFrameEvidence','motionEvidence'):
            v=p.get(key)
            if not v or not safe_existing_file(root, v): errors.append(f'{pid}: missing {key} file')
        if p.get('reviewStatus')!='REVIEWED_PASS': errors.append(f'{pid}: pose is not independently marked REVIEWED_PASS')
    if not poses: errors.append('no poses declared')
    print(json.dumps({'status':'FAIL' if errors else 'PASS','poseCount':len(poses),'errors':errors,'warnings':warnings},ensure_ascii=False,indent=2))
    return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
