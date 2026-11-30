#!/usr/bin/env python3
"""Parallel 20-way Remotion 2D Cloud Render Worker (exact half-open [startFrame, endFrame) ownership)."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import tarfile
import time
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def run_cmd(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=str(cwd) if cwd else None, capture_output=True, text=True, check=False)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--work-release-id", required=True, type=int)
    ap.add_argument("--chunk-index", required=True, type=int)
    ap.add_argument("--num-chunks", type=int, default=20)
    ap.add_argument("--total-frames", type=int, default=21288)
    ap.add_argument("--fps", type=int, default=24)
    args = ap.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    io_script = repo_root / "scripts" / "cloud_release_io.py"

    idx = args.chunk_index
    n = args.num_chunks
    total = args.total_frames
    start_frame = int(round(total * idx / n))
    end_frame = int(round(total * (idx + 1) / n))
    expected_count = end_frame - start_frame
    assert expected_count > 0, f"Invalid frame span: {start_frame}..{end_frame}"

    work_dir = Path(f"/tmp/render_work_{idx:02d}")
    work_dir.mkdir(parents=True, exist_ok=True)
    bundle_tar = work_dir / "aligned-production-bundle.tar.gz"

    # Download protected runtime text bundle into /tmp (never into git working tree)
    dl = run_cmd(
        [
            "python3",
            str(io_script),
            "--repo",
            args.repo,
            "download",
            "--release-id",
            str(args.work_release_id),
            "--asset-name",
            "aligned-production-bundle.tar.gz",
            "--output",
            str(bundle_tar),
        ],
        cwd=repo_root,
    )
    if dl.returncode != 0:
        raise RuntimeError(f"Failed downloading aligned-production-bundle.tar.gz: {dl.stderr}")

    props_path = work_dir / "protected-runtime-text.json"
    with tarfile.open(bundle_tar, "r:gz") as tf:
        member = next((m for m in tf.getmembers() if Path(m.name).name == "protected-runtime-text.json"), None)
        if member is None:
            raise RuntimeError(f"protected-runtime-text.json missing from { [m.name for m in tf.getmembers()] }")
        fobj = tf.extractfile(member)
        assert fobj is not None
        props_path.write_bytes(fobj.read())
    assert props_path.is_file(), "protected-runtime-text.json missing after extraction"

    chunk_id = f"chunk_{idx:02d}"
    out_mp4 = work_dir / f"render-chunk-{idx:02d}.mp4"
    out_meta = work_dir / f"render-chunk-{idx:02d}.meta.json"

    t0 = time.time()
    # Remotion --frames=A-B is inclusive on both ends -> start_frame .. (end_frame - 1)
    render_cmd = [
        "npx",
        "remotion",
        "render",
        "src/index.ts",
        "MainFilm",
        str(out_mp4),
        f"--frames={start_frame}-{end_frame - 1}",
        f"--props={props_path}",
        "--codec=h264",
        "--pixel-format=yuv420p",
        "--crf=18",
        "--muted",
        "--concurrency=4",
        "--log=error",
    ]
    res = run_cmd(render_cmd, cwd=repo_root)
    elapsed = round(time.time() - t0, 2)
    if res.returncode != 0 or not out_mp4.is_file():
        raise RuntimeError(
            f"Remotion render failed for {chunk_id} [{start_frame}..{end_frame}):\nSTDOUT:\n{res.stdout[-2000:]}\nSTDERR:\n{res.stderr[-2000:]}"
        )

    # Probe exact frame count, dimensions, pixel format & codec
    probe = run_cmd(
        [
            "ffprobe",
            "-v",
            "error",
            "-count_frames",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=codec_name,width,height,pix_fmt,nb_read_frames,r_frame_rate,duration",
            "-of",
            "json",
            str(out_mp4),
        ]
    )
    if probe.returncode != 0:
        raise RuntimeError(f"ffprobe failed on {out_mp4}: {probe.stderr}")
    st = json.loads(probe.stdout)["streams"][0]
    read_frames = int(st.get("nb_read_frames") or 0)
    width = int(st.get("width") or 0)
    height = int(st.get("height") or 0)
    if read_frames != expected_count:
        raise RuntimeError(f"{chunk_id}: decoded frames {read_frames} != expected {expected_count}")
    if (width, height) != (1920, 1080):
        raise RuntimeError(f"{chunk_id}: dimensions {(width, height)} != (1920, 1080)")

    digest = sha256_file(out_mp4)
    meta = {
        "id": chunk_id,
        "chunkIndex": idx,
        "status": "SUCCEEDED",
        "exitCode": 0,
        "startFrame": start_frame,
        "endFrame": end_frame,
        "frameCount": expected_count,
        "fps": args.fps,
        "durationSeconds": round(expected_count / float(args.fps), 6),
        "width": width,
        "height": height,
        "codec": st.get("codec_name"),
        "pixFmt": st.get("pix_fmt"),
        "sha256": digest,
        "sizeBytes": out_mp4.stat().st_size,
        "renderSeconds": elapsed,
        "outputPath": f"chunks/render-chunk-{idx:02d}.mp4",
    }
    out_meta.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    # Upload both MP4 and metadata JSON to Draft Release work-v8-001
    for path_to_up in (out_mp4, out_meta):
        up = run_cmd(
            [
                "python3",
                str(io_script),
                "--repo",
                args.repo,
                "upload",
                "--release-id",
                str(args.work_release_id),
                "--asset-name",
                path_to_up.name,
                "--file",
                str(path_to_up),
            ],
            cwd=repo_root,
        )
        if up.returncode != 0:
            raise RuntimeError(f"Upload failed for {path_to_up.name}: {up.stderr}")

    print(json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
