# Playbook 73 — Soundscape Foley Coverage & Mix Dynamics

## Core contract
Do not equate the presence of a low-level ambience bed with sound design being complete. Every narration/visual event that implies a meaningful sound must be considered for Foley, ambience, score, silence or deliberate sound omission.

## Event-to-sound map
Create one `soundscape-coverage.json` with:
- `requiredEvents`: event ID, linked story/narration/shot IDs, expected sound class, start/end frame, priority, `mustHear`, and whether intentional silence is permitted.
- `cues`: stable cue ID, asset path/hash/provenance, kind (`FOLEY`, `AMBIENCE`, `SCORE`, `DIALOGUE`, `SILENCE`), frame range, position/perspective, gain/automation/fades, audible evidence and approval status.
- `mix`: loudness/true-peak report, channels/layout, sample rate, ducking policy, headroom and master-audio hash.

## Coverage rules
- Map every `mustHear` physical event to an audible cue (e.g. impact, cloth/prop handling, footsteps, water, door/bolt, breathing/cough, crowd, paper, rain, object movement) or a documented creative choice approved for silence.
- Do not use a fixed Foley quota such as “50 cues per film”. The correct count follows the story. Ten purposeful cues can be stronger than fifty random ones.
- Distinguish ambience from action Foley. A near-silent wind/room-tone bed does not satisfy a missing action sound.
- Give environments distinct acoustic identities; do not reuse the same ambience gain/EQ/spatial position for every interior, bazaar, courtyard and night exterior.
- Automate cue gain, pan, distance, occlusion and fades from the physical staging. Keep dialogue/narration intelligible; duck score/ambience when needed.
- Plan dynamic silence deliberately. A death discovery may drop ambience/music to near silence; this must be marked as an intentional dramatic event, not mistaken for missing audio.

## Rendered-audio forensic pass
After the final mux, run `tools/analyze_rendered_audio.py` on the exact MP4, not only the raw stem. Record the container SHA-256, audio codec, sample rate, channels/layout, audio-stream duration, container duration and A/V drift, audio start offset, EBU R128 integrated loudness/LRA/true peak, and silence-detection intervals. Bind the report to a `rendered-audio-review.json` review contract.

- Confirm the soundtrack duration matches the frame-accurate film duration within the approved tolerance; check start offset, end tail, sample-rate conversion and channel layout.
- Every detected silence interval must be covered by an intentional-silence entry with reason and audible-review evidence, or it remains unresolved. A silence interval overlapping a `mustHear` action event is a release blocker unless the canonical event map is corrected with approval.
- Run a human listening review on the actual MP4, not just a waveform or loudness report. Check representative quiet/loud sections and every high-priority action cue.
- Check that dialogue/narration, Foley, ambience and score survive final encoding; pre-mux stem checks do not prove the encoded MP4 contains them.
- Do not use global loudness or peak thresholds as universal creative standards. Configure platform/user targets and document intentional deviations.

## Technical and perceptual checks
- Preserve the approved master narration/dialogue. No unapproved time-stretch, replacement, trimming or destructive processing.
- Check sample rate, channels, duration, sync, clipping, true peak, integrated loudness and loudness variation against the delivery target supplied by the user/platform.
- Listen to the actual muxed MP4. A correct JSON cue map does not prove that cues are audible, well mixed or synchronized.
- Check clicks at cue boundaries, duplicated master audio, phase cancellation, mono compatibility, abrupt ambience changes and sound perspective across cuts.

## Gate
All required events have cues or approved intentional silence; cue assets have provenance; the exact muxed MP4 has a valid media-bound analysis; no unexplained silence, duration drift, clipping or failed decode remains; actual audio review evidence exists; the final file contains exactly the intended master audio mix.
