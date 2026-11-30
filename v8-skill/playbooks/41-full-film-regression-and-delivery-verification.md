# Playbook 41 — Full-Film Regression & Delivery Verification

## Purpose
Ensure the final film is complete, technically valid, visually approved and delivered without accidental public release of restricted content.

## 1. Pre-delivery integrity
- Confirm exact project/source commit, approved script/audio/timeline versions and final render plan hash.
- Verify all frame chunks exist exactly once, with no gaps, overlaps, corrupt frames or mismatched fps/dimensions/codec/timebase.
- Confirm master audio is present exactly once, sync is maintained, track/channel layout is correct and duration matches the approved master timeline.
- Run `ffprobe` plus representative decode checks at start, middle, end and chunk boundaries. Confirm no black/frozen/corrupt output outside intentional story holds.
- Verify expected duration, aspect ratio, resolution, frame rate, codec, pixel format and colour metadata. Use the user's approved master specification.

## 2. Visual and audio review
- Generate a cloud contact sheet, selected frame samples and short review proxies; never treat a contact sheet as motion proof.
- Review actual motion clips for acting, camera, transitions, lip-sync, blocking, asset/material detail and environment continuity.
- Listen to the complete final audio/video stream when feasible; at minimum inspect full-length audio diagnostics and targeted listening samples. Clearly state whether full playback was actually completed.
- Check beginning/end fades, abrupt cuts, accidental silence, clipping, audio masking and sync drift.
- Compare against approved storyboard/animatic and visual bible. Record any intentionally changed shot and its approval.

## 3. Restricted delivery
- Upload input data, previews, chunks and final film only to a draft release. Draft releases can be seen by people with write access; never call them private from collaborators.
- Never upload restricted media as Actions artifacts or commit it to the public repository.
- Published releases are public. Publish a final film or story asset only on explicit user instruction after confirming the exact files and release notes.
- Keep credentials, signed URLs and access tokens out of logs and release notes.

## 4. Final report
Include: source commit, plan hash, render settings, runner profile, requested and observed peak concurrency, chunk totals, failed/retried chunks, QA coverage, unresolved defects, whether full playback/listening occurred, final draft-release ID/link and publication status. Do not overstate what was inspected.

## Required artifact
`docs/delivery-verification.json` plus human-readable `docs/final-delivery-report.md` and the restricted draft-release asset manifest.
