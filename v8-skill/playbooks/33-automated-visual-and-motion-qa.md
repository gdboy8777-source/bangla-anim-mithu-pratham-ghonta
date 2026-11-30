# Playbook 33 — Automated Visual & Motion QA

## Purpose
Use repeatable cloud-generated evidence to catch defects early. Automation flags candidates; it does not replace human aesthetic judgement.

## 1. Automated technical checks
Run in GitHub Actions:
- Verify composition renders, expected frame ranges, fps, dimensions, codec, pixel format and duration.
- Check for missing assets, broken imports, font fallbacks, console errors, unhandled exceptions and failed network dependencies.
- Use `ffprobe` to validate video/audio streams, duration, frame rate, frame count and audio presence.
- Detect black/empty frames, truncated output, corrupted frames and abrupt chunk-boundary changes.
- Check audio peak/clipping, accidental silence and channel count without modifying the immutable master audio.
- Validate shot/asset/speaker IDs against schemas and project registries.

## 2. Motion heuristics
- Sample consecutive frames and calculate perceptual hashes / image differences to flag long visually unchanged intervals.
- Flag repeated compositions, identical contact-sheet panels and suspiciously long unchanged principal-character regions.
- Distinguish intentional stillness (e.g. emotional pause) from frozen output by checking approved hold rationale, character/secondary-environment activity and adjacent motion.
- Use thresholds as review triggers, not automatic proof of failure. Camera motion can occur with frozen characters; character motion can occur in a fixed camera shot.
- Flag abrupt object position changes, inconsistent prop ownership, camera clipping and missing expected layers when data/geometry permits.

## 3. Evidence package
Each QA job outputs a compact report containing: source commit hash, composition/shot IDs, tested frame ranges, tool versions, pass/fail/warn, numeric diagnostics, selected contact sheets and short review proxies. Do not expose private dialogue, scripts, signed URLs or sensitive filenames in public logs/artifacts.

## 4. Severity and triage
- P0: broken/corrupt deliverable, missing audio/video, exposed restricted data or dangerous secret exposure.
- P1: wrong speaker/lip-sync ownership, critical continuity/animation failure, missing major action, invalid framing, incomplete frame coverage or systematic frozen performance.
- P2: repetitive shot patterns, under-detailed design, weak background life, visible style drift or minor motion issues repeated across shots.
- P3: isolated optional polish.

Automation may block on deterministic technical failures. A human/agent review must resolve aesthetic flags and document justified exceptions.

## 5. Regression policy
- Use targeted tests after local component changes.
- Run all affected animation/audio/visual regressions after systemic rig, camera, environment, lipsync or render-pipeline changes.
- Run full-film regression before delivery.
- Preserve successful renders only if source commit, all asset hashes, timeline, fonts, renderer version and render settings match exactly.

## Required artifact
Machine-readable `qa-report.json`, selected review media and issue records; all generated on GitHub Actions.
