#!/usr/bin/env python3
"""Full-file pixel scan for a rendered MP4. Requires opencv-python-headless and numpy.

This produces review candidates, not an aesthetic verdict. Intentional cuts, holds,
flashbacks and exposure changes must be reconciled with an approved shot contract.
"""
import argparse, json, math, sys, hashlib
from pathlib import Path

try:
    import cv2
    import numpy as np
except ImportError as exc:
    print('ERROR: install tools/requirements-video-audit.txt in the GitHub Actions worker:', exc, file=sys.stderr)
    raise SystemExit(2)


def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''): h.update(block)
    return h.hexdigest()


def load_shots(path):
    if not path: return []
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    shots=data.get('segments', data.get('shots', []))
    norm=[]
    for s in shots:
        a=int(s.get('startFrame',s.get('start_frame',-1))); b=int(s.get('endFrame',s.get('end_frame',-1)))
        if a>=0 and b>a: norm.append({'id':str(s.get('id',s.get('shotId',f'shot_{len(norm)+1}'))),'startFrame':a,'endFrame':b,'motionROI':s.get('motionROI'),'evidenceFrames':s.get('evidenceFrames',[])})
    return norm


def shot_for(frame, shots):
    # Shot lists are generally small; keep this simple and transparent.
    for s in shots:
        if s['startFrame'] <= frame < s['endFrame']: return s['id']
    return None


def write_contact_sheets(video_path, frame_indices, output_dir, width=384, cols=5, rows=4, save_native=True):
    from PIL import Image, ImageDraw, ImageFont
    cap=cv2.VideoCapture(str(video_path)); thumbs=[]; native_paths=[]
    native_dir=output_dir/'native_frames'
    if save_native: native_dir.mkdir(parents=True,exist_ok=True)
    for idx in sorted(set(int(x) for x in frame_indices if int(x)>=0)):
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx); ok, frame=cap.read()
        if not ok: continue
        h,w=frame.shape[:2]; th=int(width*h/w)
        rgb=cv2.cvtColor(cv2.resize(frame,(width,th)),cv2.COLOR_BGR2RGB)
        im=Image.fromarray(rgb)
        if save_native:
            native_path=native_dir/f'frame_{idx:08d}.jpg'
            cv2.imwrite(str(native_path),frame,[int(cv2.IMWRITE_JPEG_QUALITY),95])
            native_paths.append(native_path.relative_to(output_dir).as_posix())
        canvas=Image.new('RGB',(width,th+30),(20,20,20)); canvas.paste(im,(0,30))
        d=ImageDraw.Draw(canvas); d.text((7,7),f'frame {idx}  |  {idx/max(1.0,cap.get(cv2.CAP_PROP_FPS)):.2f}s',fill='white')
        thumbs.append(canvas)
    cap.release()
    per=cols*rows; outputs=[]
    for page in range(math.ceil(len(thumbs)/per)):
        batch=thumbs[page*per:(page+1)*per]
        if not batch: continue
        cw,ch=batch[0].size
        sheet=Image.new('RGB',(cols*cw,rows*ch),(38,38,38))
        for i,im in enumerate(batch): sheet.paste(im,((i%cols)*cw,(i//cols)*ch))
        dest=output_dir/f'contact_sheet_{page+1:03d}.jpg'; sheet.save(dest,quality=92); outputs.append(dest.name)
    return outputs, native_paths


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--video',required=True,type=Path)
    ap.add_argument('--output-dir',required=True,type=Path)
    ap.add_argument('--shots',type=Path,help='Canonical timeline JSON containing segments with half-open frame ranges')
    ap.add_argument('--cut-threshold',type=float,default=18.0,help='Mean abs luma difference at 320x180; candidate only')
    ap.add_argument('--exposure-delta',type=float,default=45.0,help='Luma mean delta /255 to flag')
    ap.add_argument('--near-still-threshold',type=float,default=0.55,help='Median frame difference /255 within each window')
    ap.add_argument('--window-frames',type=int,default=6,help='Default 6 frames = 0.25s at 24fps')
    ap.add_argument('--short-segment-frames',type=int,default=36,help='Short-shot review threshold; not automatic failure')
    ap.add_argument('--contact-sheet-cols',type=int,default=5)
    ap.add_argument('--contact-sheet-rows',type=int,default=4)
    ap.add_argument('--skip-native-frames',action='store_true',help='Only create contact sheets; omit full-resolution selected frames')
    args=ap.parse_args()
    if not args.video.is_file(): print(f'ERROR: video not found: {args.video}',file=sys.stderr); return 2
    if args.window_frames<2 or args.short_segment_frames<1: print('ERROR: invalid frame thresholds',file=sys.stderr); return 2
    args.output_dir.mkdir(parents=True,exist_ok=True)
    shots=load_shots(args.shots)
    cap=cv2.VideoCapture(str(args.video))
    if not cap.isOpened(): print('ERROR: cannot open video',file=sys.stderr); return 2
    reported_frames=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); fps=float(cap.get(cv2.CAP_PROP_FPS) or 0)
    width=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); height=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    if fps<=0 or width<=0 or height<=0: print('ERROR: invalid video metadata',file=sys.stderr); return 2
    lumas=[]; diffs=[]; clipped_dark=[]; clipped_bright=[]; decode_errors=[]; prev=None; decoded=0; shot_roi_diffs={}; shot_index=0
    while True:
        ok,frame=cap.read()
        if not ok: break
        small=cv2.resize(frame,(320,180),interpolation=cv2.INTER_AREA)
        y=cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)
        arr=y.astype('float32')
        lumas.append(float(arr.mean()))
        clipped_dark.append(float((arr<16).mean()))
        clipped_bright.append(float((arr>239).mean()))
        frame_diff=float(cv2.absdiff(y,prev).mean()) if prev is not None else 0.0
        diffs.append(frame_diff)
        # Optional subject ROI motion: normalized x/y/w/h in the shot ledger.
        if shots and prev is not None:
            while shot_index < len(shots) and shots[shot_index]['endFrame'] <= decoded: shot_index += 1
            if shot_index < len(shots):
                sh=shots[shot_index]; roi=sh.get('motionROI')
                if isinstance(roi,dict):
                    rx=max(0,min(319,int(float(roi.get('x',0))*320))); ry=max(0,min(179,int(float(roi.get('y',0))*180)))
                    rw=max(1,min(320-rx,int(float(roi.get('width',1))*320))); rh=max(1,min(180-ry,int(float(roi.get('height',1))*180)))
                    shot_roi_diffs.setdefault(sh['id'],[]).append(float(cv2.absdiff(y[ry:ry+rh,rx:rx+rw],prev[ry:ry+rh,rx:rx+rw]).mean()))
        prev=y; decoded+=1
    cap.release()
    if decoded==0: print('ERROR: no decodable frames',file=sys.stderr); return 2
    cut_frames=[i for i,d in enumerate(diffs) if i>0 and d>=args.cut_threshold]
    cut_candidates=[]
    for f in cut_frames:
        lo=max(0,f-args.window_frames); hi=min(decoded,f+args.window_frames)
        before=float(np.mean(lumas[lo:f])) if f>lo else lumas[f]
        after=float(np.mean(lumas[f:hi])) if hi>f else lumas[f]
        cut_candidates.append({'frame':f,'timeSeconds':round(f/fps,4),'meanAbsFrameDiff':round(diffs[f],4),'lumaBefore':round(before,3),'lumaAfter':round(after,3),'shotId':shot_for(f,shots)})
    # Prefer authored shot ranges for shot-duration checks. Without a shot ledger,
    # inferred visual segments are explicitly marked as heuristic candidates.
    short_segments=[]
    if shots:
        for sh in shots:
            n=sh['endFrame']-sh['startFrame']
            if n<=args.short_segment_frames:
                short_segments.append({'startFrame':sh['startFrame'],'endFrame':sh['endFrame'],'frameCount':n,'startSeconds':round(sh['startFrame']/fps,4),'endSeconds':round(sh['endFrame']/fps,4),'shotId':sh['id'],'inferredFromPixels':False})
    else:
        boundaries=[0]+cut_frames+[decoded]
        for a,b in zip(boundaries,boundaries[1:]):
            n=b-a
            if n<=args.short_segment_frames:
                short_segments.append({'startFrame':a,'endFrame':b,'frameCount':n,'startSeconds':round(a/fps,4),'endSeconds':round(b/fps,4),'shotId':None,'inferredFromPixels':True})
    # A pair of discontinuities <=24 frames apart may indicate a brief flash insert.
    flash_segments=[]
    for f0,f1 in zip(cut_frames,cut_frames[1:]):
        n=f1-f0
        if n<=24:
            flash_segments.append({'startFrame':f0,'endFrame':f1,'frameCount':n,'startSeconds':round(f0/fps,4),'endSeconds':round(f1/fps,4),'shotId':shot_for(f0,shots)})
    exposure_jumps=[]
    for c in cut_candidates:
        if abs(c['lumaAfter']-c['lumaBefore'])>=args.exposure_delta:
            exposure_jumps.append({'frame':c['frame'],'timeSeconds':c['timeSeconds'],'delta':round(c['lumaAfter']-c['lumaBefore'],3),'absoluteDelta':round(abs(c['lumaAfter']-c['lumaBefore']),3),'shotId':c['shotId']})
    freeze_windows=[]; w=args.window_frames
    for a in range(0,decoded,w):
        b=min(decoded,a+w)
        if b-a<2: continue
        med=float(np.median(diffs[a+1:b]))
        if med<args.near_still_threshold:
            freeze_windows.append({'startFrame':a,'endFrame':b,'frameCount':b-a,'medianDiff':round(med,5),'shotId':shot_for(a,shots)})
    shot_metrics=[]
    if shots:
        for s in shots:
            a=max(0,min(decoded,s['startFrame'])); b=max(a,min(decoded,s['endFrame']))
            if b<=a: continue
            ds=diffs[a+1:b] if b-a>1 else [0.0]; ls=lumas[a:b]
            metric={'shotId':s['id'],'startFrame':a,'endFrame':b,'frameCount':b-a,'medianDiff':round(float(np.median(ds)),5),'p95Diff':round(float(np.percentile(ds,95)),5),'lumaMean':round(float(np.mean(ls)),3),'lumaMin':round(float(np.min(ls)),3),'lumaMax':round(float(np.max(ls)),3),'lumaRange':round(float(np.max(ls)-np.min(ls)),3)}
            if s['id'] in shot_roi_diffs and shot_roi_diffs[s['id']]: metric['roiMedianDiff']=round(float(np.median(shot_roi_diffs[s['id']])),5)
            shot_metrics.append(metric)
    else:
        # Fixed 5-second windows provide useful diagnostics when a shot ledger is not supplied.
        win=max(1,int(round(fps*5)))
        for a in range(0,decoded,win):
            b=min(decoded,a+win); ds=diffs[a+1:b] if b-a>1 else [0.0]; ls=lumas[a:b]
            shot_metrics.append({'shotId':f'window_{a:08d}','startFrame':a,'endFrame':b,'frameCount':b-a,'medianDiff':round(float(np.median(ds)),5),'p95Diff':round(float(np.percentile(ds,95)),5),'lumaMean':round(float(np.mean(ls)),3),'lumaMin':round(float(np.min(ls)),3),'lumaMax':round(float(np.max(ls)),3),'lumaRange':round(float(np.max(ls)-np.min(ls)),3)})
    within_shot_exposure=[]
    for sm in shot_metrics:
        if sm.get('lumaRange',0)>=args.exposure_delta:
            within_shot_exposure.append({'shotId':sm['shotId'],'startFrame':sm['startFrame'],'endFrame':sm['endFrame'],'lumaRange':sm['lumaRange']})
    # Sample each shot midpoint plus a regular temporal grid and anomaly neighborhoods.
    sample=set()
    if shots:
        for s in shots:
            sample.update([s['startFrame'], (s['startFrame']+s['endFrame'])//2, max(s['startFrame'],s['endFrame']-1)])
            for f in s.get('evidenceFrames',[]): sample.add(int(f))
    else:
        for x in np.linspace(0,max(0,decoded-1),min(36,decoded)): sample.add(int(x))
    for f in cut_frames:
        sample.update([max(0,f-1),f,min(decoded-1,f+1)])
    for item in freeze_windows: sample.add((item['startFrame']+item['endFrame'])//2)
    for item in exposure_jumps: sample.update([max(0,item['frame']-1),item['frame'],min(decoded-1,item['frame']+1)])
    sheets,native_frames=write_contact_sheets(args.video,sample,args.output_dir,args.contact_sheet_cols,args.contact_sheet_rows,save_native=not args.skip_native_frames)
    report={
      'schemaVersion':'1.0.0','video':{'path':str(args.video),'sha256':sha256(args.video),'width':width,'height':height,'fps':fps,'reportedFrameCount':reported_frames,'decodedFrameCount':decoded,'decodedDurationSeconds':round(decoded/fps,6)},
      'scan':{'decodeComplete':decoded==reported_frames if reported_frames>0 else None,'decodeErrors':decode_errors,'meanLuma':round(float(np.mean(lumas)),3),'minLuma':round(float(np.min(lumas)),3),'maxLuma':round(float(np.max(lumas)),3),'meanClippedDarkFraction':round(float(np.mean(clipped_dark)),6),'meanClippedBrightFraction':round(float(np.mean(clipped_bright)),6)},
      'settings':{'cutThreshold':args.cut_threshold,'exposureDelta':args.exposure_delta,'nearStillThreshold':args.near_still_threshold,'windowFrames':w,'shortSegmentFrames':args.short_segment_frames},
      'cutCandidates':cut_candidates,'shortSegments':short_segments,'flashSegments':flash_segments,'exposureJumps':exposure_jumps,'withinShotExposureAlerts':within_shot_exposure,'freezeWindows':freeze_windows,'shotMetrics':shot_metrics,'contactSheets':sheets,'nativeFrames':native_frames
    }
    dest=args.output_dir/'rendered-film-analysis.json'; dest.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'report':str(dest),'decodedFrames':decoded,'reportedFrames':reported_frames,'cutCandidates':len(cut_candidates),'shortSegments':len(short_segments),'flashSegments':len(flash_segments),'exposureJumps':len(exposure_jumps),'withinShotExposureAlerts':len(within_shot_exposure),'freezeWindows':len(freeze_windows),'contactSheets':len(sheets),'nativeFrames':len(native_frames)},indent=2))
    return 0 if decoded>0 else 2
if __name__=='__main__': raise SystemExit(main())
