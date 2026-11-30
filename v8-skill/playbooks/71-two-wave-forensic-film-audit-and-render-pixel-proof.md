# Playbook 71 — Two-Wave Forensic Film Audit & Render-Pixel Proof

## Purpose
A source-code audit is not a film audit. A project can compile, pass unit tests and still render broken anatomy, missing events, dead motion, exposure flashes, clipped text, or nearly inaudible sound. Every release candidate therefore receives two independent waves.

## Wave 1 — Source, data and timeline forensics
1. Freeze the exact candidate commit, master audio hash, approved narration/script hash, frame rate, duration and composition settings.
2. Inventory every scene, shot, visual beat, narration line, dialogue span, speaker, rig, asset, prop, location, sound cue, camera move and transition.
3. Cross-check source code and canonical ledgers: full-duration cue coverage; all visible speaker bindings; mouth/face geometry; unique SVG IDs; model sheets; age/costume/accessory states; location; time/weather/calendar/quantities; object ownership; stage coordinates; camera transform math; cut boundaries; UI bounds; sound-cue coverage; output settings.
4. Create `defect-register.json`. Every defect receives a stable ID, category, severity, affected frames/shots, root-cause hypothesis, reproduction steps, evidence pointer and regression test. Do not mix confirmed defects with speculative risks.
5. Never infer a fix from a changed source line. Build a minimal regression fixture for each root cause before applying the repair where feasible.

## Wave 2 — Actual rendered master inspection
1. Render an identified candidate on GitHub Actions. Record run ID, source commit, renderer/browser/FFmpeg versions, master-video SHA-256, frame count, dimensions and fps.
2. Decode the actual MP4 from beginning to end. A successful render job or contact sheet alone is insufficient.
3. Run pixel-level scan for cut candidates, very short inserts, exposure jumps, within-shot luminance swings, near-static windows, black/white clipping, decode failures and frame-count mismatch.
4. Generate native-resolution contact sheets from every shot and anomaly frames. Generate targeted evidence sheets: B/C/D/E mouth variants; child/adult/elderly/Imam portraits; beard/tupi/hair/hand/feet anatomy; prop scale/readability; opening; climax; ending; speech-bubble geometry; dark/night/bright inserts.
5. Review motion clips, not only stills: opening 90 seconds; every dialogue scene; all P0/P1 scenes; all transitions; each render-chunk seam; middle and ending; all flagged anomaly windows.
6. Listen to the full soundtrack or approved representative sections plus every required Foley event. Compare sound-cue ledger against audible rendered output.
7. Complete the independent critic's sign-off. The implementation agent must not be sole approver.

## Evidence levels
- `SOURCE_ONLY`: code/ledger inspected, render unverified.
- `AUTOMATED_RENDER_SCAN`: actual MP4 decoded and numerical scan completed.
- `PIXEL_VISUAL_REVIEW`: native-resolution images inspected by a human/independent reviewer.
- `MOTION_REVIEW`: actual moving clips played at speed.
- `AUDIO_REVIEW`: actual audio listened to and technical report checked.
- `FULL_FILM_REVIEW`: entire final runtime watched/listened to or an explicitly approved complete review method completed.

Never describe a lower evidence level as a higher one.

## Mandatory closure record
`defectId -> rootCause -> sourceCommit -> regressionTest -> renderRun -> affectedFrameRange -> beforeEvidence -> afterEvidence -> reviewer -> status`.

## Fail-closed rules
- Any required speech with missing/frozen mouth coverage: P0/P1 release blocker.
- Any unapproved 1–24-frame flash/insert, exposure flashbang, unintended near-frozen required-motion shot, wrong story fact, wrong location, clipped important text, or missing MUST_SHOW event: release blocker at severity assigned by impact.
- Any cue/audio corruption, unapproved source/story change, secret leak or invalid final deliverable: release blocker.
- Intentional stillness, silence, flashback, match cut, or exposure change is allowed only with an explicit creative reason, shot ID/frame range and review evidence. Do not punish purposeful cinematic choices with blind thresholds.
