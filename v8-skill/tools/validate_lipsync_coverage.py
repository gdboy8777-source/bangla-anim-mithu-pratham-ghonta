#!/usr/bin/env python3
"""Validate complete project-duration lip-sync cue coverage (stdlib only).

Timeline contract: {fps, durationFrames, dialogueSpans:[{id,speakerId,startFrame,endFrame,requiresLipSync,voicedIntervals?}]}
Lip-sync contract: {fps,durationFrames,audioDurationSeconds,cues:[{id,speakerId,startFrame,endFrame,shape}],chunks:[{id,startFrame,endFrame,containsSpeech,status,cueCount}]}
Intervals are half-open [startFrame,endFrame). Logs contain IDs/counts only, never dialogue text.
"""
import argparse, json, sys
from pathlib import Path

def load(p):
    with open(p, encoding='utf-8') as f: return json.load(f)

def valid_interval(obj, label, duration, errors):
    try: s, e = int(obj['startFrame']), int(obj['endFrame'])
    except Exception:
        errors.append(f'{label}: missing/invalid startFrame/endFrame'); return None
    if s < 0 or e <= s or e > duration:
        errors.append(f'{label}: invalid half-open interval [{s},{e}) for duration {duration}'); return None
    return (s,e)

def union_coverage(target, intervals):
    s,e=target
    clipped=sorted((max(s,a),min(e,b)) for a,b in intervals if b>s and a<e)
    cursor=s; covered=0; gaps=[]
    for a,b in clipped:
        if b<=cursor: continue
        if a>cursor: gaps.append((cursor,a))
        start=max(cursor,a); covered += max(0,b-start); cursor=max(cursor,b)
    if cursor<e: gaps.append((cursor,e))
    return covered/(e-s), gaps

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--timeline',required=True); ap.add_argument('--lipsync',required=True)
    ap.add_argument('--min-coverage',type=float,default=1.0)
    ap.add_argument('--max-gap-frames',type=int,default=0)
    ap.add_argument('--json-out')
    args=ap.parse_args(); errors=[]; warnings=[]; rows=[]
    tl=load(args.timeline); ls=load(args.lipsync)
    fps=tl.get('fps'); duration=tl.get('durationFrames')
    if not isinstance(fps,(int,float)) or fps<=0: errors.append('timeline: invalid fps')
    if not isinstance(duration,int) or duration<=0: errors.append('timeline: invalid durationFrames')
    if errors: return finish(args,errors,warnings,rows)
    if abs(float(ls.get('fps',-1))-float(fps))>1e-9: errors.append('lip-sync fps does not match timeline')
    if ls.get('durationFrames') != duration: errors.append(f"lip-sync durationFrames {ls.get('durationFrames')} != timeline {duration}")
    if 'audioDurationSeconds' in ls and abs(float(ls['audioDurationSeconds'])*fps-duration)>1.01:
        errors.append('audioDurationSeconds and durationFrames differ by more than one frame')
    cues=[]; seen=set()
    for i,c in enumerate(ls.get('cues',[])):
        label=f"cue[{i}]/{c.get('id','?')}"; iv=valid_interval(c,label,duration,errors)
        speaker=c.get('speakerId')
        if not speaker: errors.append(label+': missing speakerId')
        key=(speaker,c.get('startFrame'),c.get('endFrame'),c.get('shape'))
        if key in seen: warnings.append(label+': duplicate cue signature')
        seen.add(key)
        if iv: cues.append((speaker,iv,c.get('shape')))
    required_count=0; failed_spans=0
    for i,sp in enumerate(tl.get('dialogueSpans',[])):
        if not sp.get('requiresLipSync',False): continue
        required_count+=1; sid=sp.get('id',f'dialogue[{i}]'); speaker=sp.get('speakerId')
        if not speaker: errors.append(f'{sid}: missing speakerId'); failed_spans+=1; continue
        raw=sp.get('voicedIntervals') or [{'startFrame':sp.get('startFrame'),'endFrame':sp.get('endFrame')}]
        intervals=[]
        for j,r in enumerate(raw):
            iv=valid_interval(r,f'{sid}/voiced[{j}]',duration,errors)
            if iv: intervals.append(iv)
        span_cov=1.0; span_gaps=[]
        matching=[iv for spk,iv,shape in cues if spk==speaker]
        for target in intervals:
            cov,gaps=union_coverage(target,matching)
            span_cov=min(span_cov,cov); span_gaps.extend(gaps)
        bad_gaps=[g for g in span_gaps if g[1]-g[0]>args.max_gap_frames]
        if span_cov < args.min_coverage or bad_gaps:
            failed_spans+=1
            errors.append(f'{sid}/{speaker}: coverage={span_cov:.4%}, uncoveredRanges={len(span_gaps)}, longGaps={len(bad_gaps)}')
        rows.append({'dialogueSpanId':sid,'speakerId':speaker,'coverage':round(span_cov,6),'uncoveredRanges':span_gaps})
    if required_count==0: warnings.append('No dialogue spans marked requiresLipSync=true; confirm this is intentional.')
    # Chunk ranges are ownership ranges and must tile the complete timeline exactly once.
    chunks=ls.get('chunks')
    if not isinstance(chunks,list) or not chunks:
        errors.append('lip-sync file must include a complete non-empty chunks manifest')
        chunks=[]
    ordered=[]
    for i,ch in enumerate(chunks):
        iv=valid_interval(ch,f"chunk[{i}]/{ch.get('id','?')}",duration,errors)
        if iv: ordered.append((iv[0],iv[1],ch))
        actual_count=sum(1 for spk,civ,shape in cues if iv and civ[0]>=iv[0] and civ[0]<iv[1])
        declared=int(ch.get('cueCount',0))
        if declared != actual_count:
            errors.append(f"{ch.get('id','chunk')}: declared cueCount {declared} != actual owned cues {actual_count}")
        has_required_speech=False
        if iv:
            for sp in tl.get('dialogueSpans',[]):
                if not sp.get('requiresLipSync',False): continue
                spans=sp.get('voicedIntervals') or [{'startFrame':sp.get('startFrame'),'endFrame':sp.get('endFrame')}]
                if any(int(r.get('startFrame',0)) < iv[1] and int(r.get('endFrame',0)) > iv[0] for r in spans):
                    has_required_speech=True
        if has_required_speech and not ch.get('containsSpeech'):
            errors.append(f"{ch.get('id','chunk')}: timeline has required dialogue but chunk is marked containsSpeech=false")
        if (ch.get('containsSpeech') or has_required_speech) and (ch.get('status')!='SUCCEEDED' or actual_count==0):
            errors.append(f"{ch.get('id','chunk')}: speech-bearing chunk failed or returned zero actual cues")
        if iv and any(civ[0] >= iv[0] and civ[0] < iv[1] and (civ[0] < iv[0] or civ[1] > iv[1]) for spk,civ,shape in cues):
            errors.append(f"{ch.get('id','chunk')}: a cue crosses the chunk ownership boundary")
    ordered.sort(key=lambda x:x[0]); cursor=0
    for start,end,ch in ordered:
        if start!=cursor: errors.append(f"chunk ownership gap/overlap at frame {cursor}: next starts {start}")
        cursor=end
    if cursor!=duration: errors.append(f'chunk ownership ends at {cursor}, expected {duration}')
    report={'status':'FAIL' if errors else 'PASS','timelineDurationFrames':duration,'fps':fps,'requiredVisibleDialogueSpans':required_count,'failedSpans':failed_spans,'cueCount':len(cues),'errors':errors,'warnings':warnings,'spanCoverage':rows}
    return finish(args,errors,warnings,rows,report)

def finish(args,errors,warnings,rows,report=None):
    if report is None: report={'status':'FAIL' if errors else 'PASS','errors':errors,'warnings':warnings,'spanCoverage':rows}
    out=json.dumps(report,ensure_ascii=False,indent=2)
    print(out)
    if args.json_out: Path(args.json_out).write_text(out+'\n',encoding='utf-8')
    return 1 if errors else 0

if __name__=='__main__': sys.exit(main())
