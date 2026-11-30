#!/usr/bin/env python3
"""Verify native forensic crops, category contact sheets and motion clips against their generated manifest."""
import argparse, hashlib, json, sys
from pathlib import Path
try:
    from PIL import Image
    import cv2
except ImportError as exc:
    print(f"ERROR: install tools/requirements-video-audit.txt: {exc}", file=sys.stderr); raise SystemExit(2)

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--input',required=True,type=Path); ap.add_argument('--video',type=Path); a=ap.parse_args(); errors=[]
    try: m=json.loads(a.input.read_text(encoding='utf-8'))
    except Exception as exc: print('FAIL: cannot read manifest:',exc); return 2
    sv=m.get('sourceVideo',{}); sha=sv.get('sha256','')
    if len(sha)!=64 or any(c not in '0123456789abcdef' for c in sha): errors.append('sourceVideo.sha256 must be a lowercase SHA-256')
    if a.video:
        if not a.video.is_file(): errors.append('source video supplied for comparison does not exist')
        elif digest(a.video)!=sha: errors.append('manifest source video SHA-256 does not match supplied video')
    if int(sv.get('decodedFrameCount',0))<=0 or int(sv.get('width',0))<=0 or int(sv.get('height',0))<=0 or float(sv.get('fps',0))<=0: errors.append('source video dimensions/fps/frame count are invalid')
    required=set(m.get('requiredCategories',[])); categories=set(m.get('categories',[]))
    if not required: errors.append('requiredCategories must not be empty')
    if required-categories: errors.append('missing required categories: '+', '.join(sorted(required-categories)))
    item_ids=set(); item_categories=set()
    for item in m.get('items',[]):
        item_id=item.get('id'); cat=item.get('category')
        if not item_id or item_id in item_ids: errors.append(f'duplicate or missing item id: {item_id}')
        item_ids.add(item_id); item_categories.add(cat)
        frames=item.get('frames',[])
        if not frames: errors.append(f'{item_id}: no native frame crops listed')
        for frame in frames:
            rel=frame.get('cropPath',''); path=(a.input.parent/rel).resolve()
            try: path.relative_to(a.input.parent.resolve())
            except ValueError: errors.append(f'{item_id}: unsafe crop path {rel}'); continue
            if not path.is_file(): errors.append(f'{item_id}: crop file missing {rel}'); continue
            if digest(path)!=frame.get('cropSha256'): errors.append(f'{item_id}: crop hash mismatch {rel}')
            try:
                with Image.open(path) as im:
                    if list(im.size)!=[int(frame.get('cropWidth',0)),int(frame.get('cropHeight',0))]: errors.append(f'{item_id}: crop dimensions mismatch {rel}')
            except Exception as exc: errors.append(f'{item_id}: crop cannot be decoded {rel}: {exc}')
            full=frame.get('fullFramePath')
            if full:
                fp=(a.input.parent/full).resolve()
                try: fp.relative_to(a.input.parent.resolve())
                except ValueError: errors.append(f'{item_id}: unsafe full-frame path {full}'); continue
                if not fp.is_file(): errors.append(f'{item_id}: full frame missing {full}')
                elif frame.get('fullFrameSha256') and digest(fp)!=frame.get('fullFrameSha256'): errors.append(f'{item_id}: full-frame hash mismatch {full}')
        clip=item.get('motionClip')
        if clip:
            cp=(a.input.parent/clip.get('path','')).resolve()
            try: cp.relative_to(a.input.parent.resolve())
            except ValueError: errors.append(f'{item_id}: unsafe motion clip path'); continue
            if not cp.is_file(): errors.append(f'{item_id}: motion clip missing'); continue
            if digest(cp)!=clip.get('sha256'): errors.append(f'{item_id}: motion clip hash mismatch')
            cap=cv2.VideoCapture(str(cp)); count=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); clip_fps=float(cap.get(cv2.CAP_PROP_FPS)); clip_w=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); clip_h=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)); decoded=0
            while True:
                ok,_=cap.read()
                if not ok: break
                decoded+=1
            cap.release()
            expected_count=int(clip.get('endFrame',-1))-int(clip.get('startFrame',0))+1
            if count<=0 or decoded<=0: errors.append(f'{item_id}: motion clip has no decodable frames')
            if expected_count>0 and decoded!=expected_count: errors.append(f'{item_id}: motion clip frame count {decoded} != expected {expected_count}')
            if clip_fps<=0 or abs(clip_fps-float(clip.get('fps',clip_fps)))>0.1: errors.append(f'{item_id}: motion clip fps mismatch')
            if [clip_w,clip_h]!=[int(item['roiPixels']['x1'])-int(item['roiPixels']['x0']),int(item['roiPixels']['y1'])-int(item['roiPixels']['y0'])]: errors.append(f'{item_id}: motion clip ROI dimensions mismatch')
    for sheet in m.get('categorySheets',[]):
        rel=sheet.get('path',''); path=(a.input.parent/rel).resolve()
        try: path.relative_to(a.input.parent.resolve())
        except ValueError: errors.append(f"unsafe category sheet path: {rel}"); continue
        if not path.is_file(): errors.append(f"category sheet missing: {rel}")
        elif digest(path)!=sheet.get('sha256'): errors.append(f"category sheet hash mismatch: {rel}")
        else:
            try:
                with Image.open(path) as im: im.verify()
            except Exception as exc: errors.append(f"category sheet cannot be decoded {rel}: {exc}")
            expected_rows=sum(len(i.get('frames',[])) for i in m.get('items',[]) if i.get('category')==sheet.get('category'))
            if int(sheet.get('itemCount',0))!=expected_rows or expected_rows<=0: errors.append(f"category sheet item count mismatch: {rel}")
    if item_categories!=categories: errors.append('top-level categories do not match item categories')
    sheet_categories={x.get('category') for x in m.get('categorySheets',[])}
    if sheet_categories!=categories: errors.append('category sheet coverage does not match item categories')
    if errors:
        print('FAIL'); [print(' - '+e) for e in errors]; return 1
    print(f"PASS: {len(item_ids)} forensic evidence items, {len(categories)} categories, native crops, contact sheets and motion clips verified")
    return 0
if __name__=='__main__': raise SystemExit(main())
