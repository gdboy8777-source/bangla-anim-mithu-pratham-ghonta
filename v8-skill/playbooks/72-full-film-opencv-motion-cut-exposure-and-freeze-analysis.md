# Playbook 72 — Full-Film OpenCV Motion, Cut, Exposure & Freeze Analysis

## Why
The source timeline does not reveal all rendered defects. A six-frame strobe may be created by conditional React rendering, a brief fallback frame, an overlay, or an assembly error that is invisible in the TSX review. Scan the actual final MP4 frame-by-frame.

## Required analysis
- Probe actual width, height, fps/timebase, decoded frame count, duration, pixel format and decode errors.
- Calculate per-frame luminance mean/percentiles and clipped-dark/clipped-highlight fractions.
- Calculate normalized frame-to-frame difference, candidate cut points, short contiguous visual segments, and possible flash inserts.
- Calculate local luminance before/after cuts and within each shot; flag sudden jumps for intentionality review.
- Calculate short-window temporal difference (default 6 frames / 0.25s at 24fps) and per-shot median motion. Compare against declared motion contracts.
- Produce full-shot contact sheets and anomaly sheets; store exact frame/time labels.
- Compare first/middle/last frames, opening hook and ending image; both may contain intentional stillness but must match their declared motion/hold design.

## Default review thresholds (not universal aesthetic laws)
- Any segment of 24 frames or fewer is a flash/strobe candidate and must be reviewed.
- A cut/shot under 36 frames is a review candidate unless explicitly storyboarded as a purposeful insert/flash.
- Adjacent-shot mean-luma delta above 45/255 is an exposure-whiplash candidate.
- Within-shot luma swing above 45/255 is an internal exposure candidate.
- Median frame difference below 0.55/255 over a 0.25s window is a near-static candidate.
These are defaults. Calibrate per frame rate, image size, compression, scene style and motion masks. Never auto-fail purposeful blackouts, hard cuts, bright inserts, stillness, or slow animation without checking the shot contract. Conversely, never mark an artifact intentional merely to pass QA.

## Interpretation safeguards
- A high frame difference can be a valid cut or fast action; compare shot boundaries, transition metadata and surrounding frames.
- Exposure difference can be motivated by a door opening, lamp being extinguished, flashback or day/night transition; require evidence and motivated transition design.
- A static macro can be intentional; a scene that promises breathing, shivering, hand movement or environmental activity cannot be accepted as a still JPEG.
- Averages hide small important subjects. Review region-of-interest motion (face, mouth, hand, prop, flame, water) and full-frame metrics together.
- A metric is a flag, not proof of quality. Human pixel review and motion playback remain mandatory for flagged shots.

## Deliverables
`rendered-film-analysis.json`, contact sheets, anomaly clips, scan command/tool version, SHA-256 of source MP4, reviewer dispositions and linked defect IDs.
