# Playbook 80 — Visual Regression Proof Pack & Independent Release Approval

## Required evidence pack
For every release candidate generate:
1. Actual MP4 full-decode report and SHA-256.
2. All-shot contact sheets at native 1920x1080 source quality (thumbnails are for navigation, not final quality proof).
3. Pixel-anomaly sheet: cut candidates, short segments, exposure jumps, freeze windows, clipped/black/white frames.
4. Viseme sheet and audio-synced clips for every character/viseme/emotion class.
5. Character sheet: children, adults, elderly, supporting cast, beard/tupi/hair/accessories, cross-scale rig comparison.
6. Important prop sheets: scale anchor, hand anatomy/contact, material, text/number readability, native-scale recognition.
7. Dialogue UI sheet: box bounds, tails, Bengali shaping and mobile-safe preview.
8. Scene-specific MUST_SHOW event evidence and before/after frames for each P0/P1 defect.
9. Soundscape event coverage report, audio waveform/loudness/true-peak report and listening checklist.
10. Opening, climax and ending motion/audio clips; chunk-boundary clips; first/middle/last full decode samples.

## Independent approval
The implementation agent prepares the evidence but a separate critic/reviewer signs off. Each finding is marked `FIXED`, `INTENTIONAL_WITH_REASON`, `NOT_APPLICABLE_WITH_REASON` or `OPEN`. P0/P1 cannot remain OPEN at release. An intentional hold/transition must be visible in the approved storyboard/shot contract and be independently reviewed.

## Regression discipline
- Run the same evidence generation for every final candidate.
- Compare key sheets and numeric reports against the previously approved baseline.
- Any material change in character design, palette, timing, audio, font, assets, render toolchain or shot order invalidates the relevant baseline and requires re-review.
- Record source commit, GitHub Actions run ID, tool versions, video/audio hashes, reviewer and timestamp.
- Never use a contact sheet alone to certify motion or sound. Never use a source-code test alone to certify final visual quality.


## Native-resolution evidence generation
Do not rely on manually resized screenshots or contact-sheet thumbnails for tiny defects such as lip edge clipping, beard silhouettes, finger contact, subtitle clipping or props. Use `tools/generate_forensic_evidence.py` with `visual-evidence-plan.json` to extract original-pixel crops at exact frames and short, actual-FPS motion clips around temporal defects. Keep the whole source frame alongside ROI crops when context matters. The generated `forensic-evidence-manifest.json` binds outputs to the source MP4 SHA-256; verify it with `tools/validate_forensic_evidence_manifest.py`. Review both native crops and motion clips. A generator pass does not equal a human visual sign-off.
