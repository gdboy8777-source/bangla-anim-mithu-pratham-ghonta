# Playbook 64 — Chunk Rendering, Assembly, Codecs & Output Delivery

## Chunk manifest
Each chunk has stable ID, exact `[startFrame,endFrame)` range, composition ID, props/data hash, source commit, worker image, runtime versions, output path, byte size, SHA-256, status, exit code, duration metadata and seam-review evidence.

## Assembly invariants
- Chunks cover the complete film exactly once: no gaps, overlaps, duplicates, missing first/last frame or stale output from a previous run.
- Failed chunks are not silently omitted or replaced with cached files from another commit.
- Retries are idempotent and only rerun failed/transient jobs. Permanent input/code failures should fail fast.
- Verify exact chunk order, frame count, dimensions, fps, pixel format, colour tags, audio policy and hashes before assembly.
- Render chunks as silent video unless a tested design needs otherwise; mux the untouched master audio once at final assembly.
- Inspect seams at every boundary with frame grabs and short playback; detect flashes, repeated frames, colour/scale jumps, missing transition frames and audio clicks.

## Delivery metadata
Verify final output with ffprobe and full decode: container, video codec, profile, dimensions, fps/time base, frame count, pixel format, colour primaries/transfer/matrix, rotation, audio codec/sample rate/channels/duration, subtitle streams if any and file hash. Confirm playback in at least one independent decoder/player. Never infer output specs from the render command alone.

## Safe naming
Use immutable run IDs and commit SHAs in artifact names. Do not reuse the same `final.mp4` output path across concurrent jobs. Publish only after validation.
