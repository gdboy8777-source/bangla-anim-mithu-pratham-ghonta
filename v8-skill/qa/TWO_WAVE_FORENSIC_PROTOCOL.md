# Two-Wave Forensic Protocol — Release Candidate Standard

## Wave 1: Source and timeline
- [ ] Lock source commit, master audio hash, approved narration hash, fps, duration and render configuration.
- [ ] Compare all canonical narration/dialogue lines to timeline spans, cue data and visible speakers.
- [ ] Verify every character/rig/viseme/emotion/age/costume/accessory across wide/medium/CU.
- [ ] Inspect mouth clip paths, teeth/tongue containment, lip outlines, jaw motion, eyes, beard, hair, hats, hands and required body poses.
- [ ] Verify shot/location/prop ownership/light/weather/calendar/time/fact continuity.
- [ ] Verify scene coverage, opening hook, emotional climax, ending bookend and dialogue shot grammar.
- [ ] Verify camera math at zoom=1 and extremes; parallax layers and overscan; deterministic frames.
- [ ] Verify sound cue map for narration-described action, ambience, silence and score.
- [ ] Register every defect with exact source path, shot/frame, root-cause hypothesis and regression ID.

## Wave 2: Rendered master
- [ ] Decode the actual MP4 completely and verify metadata/hash/frame count.
- [ ] Run OpenCV scan at full duration; inspect cut candidates, segments <=24f, segments <36f, exposure jumps, within-shot luma swings and near-still windows.
- [ ] Generate all-shot contact sheets and use `visual-evidence-plan.json` to extract native-resolution mouth/viseme, child/adult/elderly/Imam, beard/headwear, pose, hand/prop and dialogue-UI ROIs plus short motion clips. Verify the generated manifest against the exact MP4 SHA-256.
- [ ] Review motion clips at 1x speed; contact sheets do not prove motion.
- [ ] Inspect actual rendered pixels for scale, shape recognition, hand contact, text legibility, exposure, colour, shadows, alpha edges and compositing.
- [ ] Verify speech bubbles after collision layout, including the final tail endpoint.
- [ ] Run `analyze_rendered_audio.py` on the exact final MP4; verify metadata, duration, EBU R128 loudness/LRA/true peak and detected silence intervals.
- [ ] Validate `rendered-audio-review.json` against the MP4 SHA-256; every silence range needs a reason/evidence, and no `mustHear` event may overlap unapproved silence.
- [ ] Listen to the actual muxed film and confirm required Foley, ambience, score and intentional silence; a technical report alone cannot pass sound review.
- [ ] Record all findings and independent review dispositions.

## Standard sample plan
Inspect every shot's midpoint in the full contact sheet. For critical shots inspect first/action/peak/release/last frames. For every transition inspect at least 12 frames before and after. For every lip-sync/physical interaction inspect a motion sample spanning before, during and after the event. For long films, split review into fixed segments and record exact covered time ranges; do not claim full-film review if any section was skipped.

## Sign-off
- Implementation agent: prepares artifacts, cannot self-approve.
- Independent director/critic: checks story meaning, pace, blocking and emotion.
- Animation/character reviewer: checks anatomy, acting, visemes and motion.
- DP/colour reviewer: checks composition, depth, camera, exposure and colour.
- Sound reviewer: checks cue coverage, levels, sync and dynamics.
- Technical reviewer: checks decode, frame count, codecs, hashes, chunk seams and security.

A person may hold more than one reviewer role, but the implementation agent must not be the only approver. Any P0/P1 OPEN finding blocks release. An intentional creative exception requires explicit rationale and visual/audio evidence.


## V8 extension — pose / hands / set / hook evidence
After the V7 two-wave review, add targeted review for: distinct seated pose variants and world-space support contacts; torso/pelvis/limb seams; native-size forearm/palm/five-digit grip samples; inhaler/torch/tool/food anchor motion; set inventory variation and reference-backed location angle sheets; first-minute opening hook playback; and actor/verb/target/result proof for every required narrated action. Run the six V8 validators and bind all evidence to the exact source commit and rendered-media hash. Numeric coordinates in an old audit are not copied as universal constants; recompute them from current transforms.
