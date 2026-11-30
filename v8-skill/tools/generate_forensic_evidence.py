#!/usr/bin/env python3
"""Generate native-resolution forensic crops, category contact sheets and optional motion clips from a rendered film."""
import argparse, hashlib, json, re, sys
from pathlib import Path

try:
    import cv2
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    print(f"ERROR: install tools/requirements-video-audit.txt: {exc}", file=sys.stderr)
    raise SystemExit(2)

SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,79}$")

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def frame_at(cap, index, total):
    if index < 0 or index >= total:
        raise ValueError(f"frame {index} is outside decoded frame range 0..{total-1}")
    cap.set(cv2.CAP_PROP_POS_FRAMES, index)
    ok, frame = cap.read()
    if not ok or frame is None:
        raise ValueError(f"could not decode requested frame {index}")
    return frame

def roi_bounds(roi, width, height):
    if not roi:
        return (0, 0, width, height)
    mode = roi.get("coordinateSpace", "normalized")
    x, y, w, h = (float(roi[k]) for k in ("x", "y", "width", "height"))
    if mode == "normalized":
        if any(v < 0 or v > 1 for v in (x, y, w, h)):
            raise ValueError("normalized ROI values must be within 0..1")
        x0, y0, x1, y1 = round(x*width), round(y*height), round((x+w)*width), round((y+h)*height)
    elif mode == "pixels":
        x0, y0, x1, y1 = round(x), round(y), round(x+w), round(y+h)
    else:
        raise ValueError("ROI coordinateSpace must be normalized or pixels")
    if x0 < 0 or y0 < 0 or x1 > width or y1 > height or x1 <= x0 or y1 <= y0:
        raise ValueError(f"ROI is outside frame bounds or empty: {(x0,y0,x1,y1)}")
    return x0, y0, x1, y1

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--video", required=True, type=Path)
    ap.add_argument("--plan", required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    args = ap.parse_args()
    if not args.video.is_file() or not args.plan.is_file():
        print("ERROR: video or evidence plan not found", file=sys.stderr); return 2
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        items = plan.get("items", [])
        if not items: raise ValueError("plan.items must contain at least one evidence item")
        required_categories = sorted(set(str(x) for x in plan.get('requiredCategories', [])))
        if not required_categories: raise ValueError("plan.requiredCategories must list every review category this plan promises to generate")
        actual_video_sha = sha256(args.video)
        expected_video_sha = plan.get('expectedVideoSha256')
        if expected_video_sha and expected_video_sha != actual_video_sha: raise ValueError('input video SHA-256 does not match plan.expectedVideoSha256')
        cap = cv2.VideoCapture(str(args.video))
        if not cap.isOpened(): raise ValueError("OpenCV cannot open the supplied video")
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)); fps = float(cap.get(cv2.CAP_PROP_FPS))
        if total <= 0 or width <= 0 or height <= 0 or fps <= 0: raise ValueError("invalid video metadata")
        out = args.output_dir.resolve(); native = out / "native"; clips = out / "motion_clips"; native.mkdir(parents=True, exist_ok=True)
        by_category = {}; manifest_items = []; seen = set()
        for item in items:
            item_id = str(item.get("id", "")); category = str(item.get("category", ""))
            if not SAFE_ID.fullmatch(item_id): raise ValueError(f"invalid or unsafe item id: {item_id!r}")
            if item_id in seen: raise ValueError(f"duplicate item id: {item_id}")
            if not SAFE_ID.fullmatch(category): raise ValueError(f"invalid category for {item_id}: {category!r}")
            seen.add(item_id)
            if "frames" in item:
                sample_frames = sorted(set(int(x) for x in item["frames"]))
                start = min(sample_frames) if sample_frames else -1; end = max(sample_frames) if sample_frames else -1
            else:
                start, end = int(item["startFrame"]), int(item["endFrame"])
                if end < start: raise ValueError(f"{item_id}: endFrame must be >= startFrame")
                middle = (start + end) // 2
                sample_frames = sorted(set([start, middle, end]))
            if not sample_frames: raise ValueError(f"{item_id}: no sample frames provided")
            bounds = roi_bounds(item.get("roi"), width, height)
            x0,y0,x1,y1 = bounds
            native_files = []
            for index in sample_frames:
                frame = frame_at(cap, index, total)
                crop = frame[y0:y1, x0:x1]
                crop_path = native / f"{item_id}_f{index:08d}.png"
                if not cv2.imwrite(str(crop_path), crop): raise ValueError(f"failed to write crop: {crop_path}")
                full_ref = None
                if item.get("saveFullFrame", True) and item.get("roi"):
                    full_path = native / f"{item_id}_full_f{index:08d}.png"
                    if not cv2.imwrite(str(full_path), frame): raise ValueError(f"failed to write full frame: {full_path}")
                    full_ref = full_path.relative_to(out).as_posix()
                native_files.append({'frame':index,'cropPath':crop_path.relative_to(out).as_posix(),'cropSha256':sha256(crop_path),'cropWidth':x1-x0,'cropHeight':y1-y0,'fullFramePath':full_ref,'fullFrameSha256':sha256(full_path) if full_ref else None})
                rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
                by_category.setdefault(category, []).append((item_id,index,Image.fromarray(rgb)))
            clip_ref = None
            if item.get("motionClip"):
                if "startFrame" not in item or "endFrame" not in item: raise ValueError(f"{item_id}: motionClip needs startFrame/endFrame")
                clips.mkdir(parents=True, exist_ok=True)
                clip_path = clips / f"{item_id}.mp4"
                writer = cv2.VideoWriter(str(clip_path), cv2.VideoWriter_fourcc(*"mp4v"), fps, (x1-x0,y1-y0))
                if not writer.isOpened(): raise ValueError(f"could not open motion clip writer for {item_id}")
                try:
                    for index in range(start, end+1):
                        frame = frame_at(cap, index, total)
                        writer.write(frame[y0:y1, x0:x1])
                finally:
                    writer.release()
                if not clip_path.is_file() or clip_path.stat().st_size == 0: raise ValueError(f"motion clip is empty for {item_id}")
                clip_ref = {'path':clip_path.relative_to(out).as_posix(),'sha256':sha256(clip_path),'fps':fps,'startFrame':start,'endFrame':end}
            manifest_items.append({'id':item_id,'category':category,'description':item.get('description',''),'roiPixels':{'x0':x0,'y0':y0,'x1':x1,'y1':y1},'frames':native_files,'motionClip':clip_ref})
        cap.release()
        missing_categories = sorted(set(required_categories) - set(by_category))
        if missing_categories: raise ValueError('required evidence categories have no planned items: ' + ', '.join(missing_categories))
        category_sheets = []
        for category, entries in sorted(by_category.items()):
            cols = min(3, max(1, len(entries))); cell_w, cell_h, label_h = 480, 300, 30; rows = (len(entries)+cols-1)//cols
            sheet = Image.new('RGB',(cols*cell_w,rows*(cell_h+label_h)),(28,28,32)); draw=ImageDraw.Draw(sheet)
            for i,(item_id,frame_idx,img) in enumerate(entries):
                thumb=img.copy(); thumb.thumbnail((cell_w-12,cell_h-12))
                x=(i%cols)*cell_w+(cell_w-thumb.width)//2; y=(i//cols)*(cell_h+label_h)+6+(cell_h-thumb.height)//2
                sheet.paste(thumb,(x,y)); draw.text(((i%cols)*cell_w+8,(i//cols)*(cell_h+label_h)+cell_h+2),f"{item_id} · frame {frame_idx}",fill=(245,245,245))
            sheet_path=out/f"contact_{category}.jpg"; sheet.save(sheet_path,quality=92)
            category_sheets.append({'category':category,'path':sheet_path.relative_to(out).as_posix(),'sha256':sha256(sheet_path),'itemCount':len(entries),'nativeSourceCropsPreserved':True})
        cap.release()
        report={'schemaVersion':'1.0.0','sourceVideo':{'pathLabel':args.video.name,'sha256':actual_video_sha,'width':width,'height':height,'fps':fps,'decodedFrameCount':total},'planPathLabel':args.plan.name,'requiredCategories':required_categories,'categories':sorted(by_category),'categorySheets':category_sheets,'items':manifest_items}
        out.mkdir(parents=True,exist_ok=True); report_path=out/'forensic-evidence-manifest.json'; report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps({'manifest':str(report_path),'sourceSha256':report['sourceVideo']['sha256'],'items':len(manifest_items),'categories':len(category_sheets),'nativeCrops':sum(len(x['frames']) for x in manifest_items),'motionClips':sum(bool(x['motionClip']) for x in manifest_items)},indent=2))
        return 0
    except Exception as exc:
        try: cap.release()
        except Exception: pass
        print(f"ERROR: {exc}", file=sys.stderr); return 2

if __name__ == '__main__': raise SystemExit(main())
