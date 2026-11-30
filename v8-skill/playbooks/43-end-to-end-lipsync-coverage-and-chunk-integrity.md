# Playbook 43 — End-to-End Lip-sync Coverage & Chunk Integrity

## Purpose
Prevent lip-sync from silently stopping at a chunk boundary, halfway through a film, on one character rig, or at one shot scale.

## Canonical duration contract
- The approved master audio is the timing authority. Record exact duration, sample rate, channel count, frame rate, expected total frames, and the half-open master interval `[0, durationFrames)`.
- `lipsync.json` (or its canonical replacement) must declare the same project ID, audio hash, fps, expected duration frames and source duration. The cue file must cover the whole project timeline as a data product even though cues exist only over voiced intervals.
- Do not assume a header field proves complete output. Compare the **last cue**, all chunks, every required dialogue interval and the expected final frame independently.
- Convert time to frames once from absolute source timestamps. Do not repeatedly round chunk lengths and add them, which causes drift.

## Chunked alignment rules
- Partition the audio into explicit half-open ownership ranges. If an aligner needs context overlap, distinguish `processingRange` from non-overlapping `ownershipRange`; merge cues only from the ownership range.
- Each chunk records ID, input hash, start/end frame, expected speech span count, tool/model version, status, output cue count, output hash and stderr/error summary safe for public logs.
- A chunk that contains required visible dialogue but returns zero cues is a hard failure. A failed chunk cannot be silently interpreted as silence.
- Fail the entire lip-sync merge if any expected speech chunk is missing, failed, empty despite speech, duplicated, out of range or based on a different audio/script hash.
- After merge, sort cues, validate speaker IDs, ensure all frame intervals are valid, reject conflicting overlapping cues for the same speaker, and check cue-to-utterance coverage.
- Retry only failed chunks in GitHub Actions. Keep successful outputs only when input hash, aligner/model version, fps and merge code are identical.

## Visible speaker ownership
- Every visible speaking character receives the active viseme/jaw/expression state in wide, medium, MCU, close-up, two-shot and OTS compositions. Shot size does not exempt a rig from lip-sync.
- Each shot declares `visibleSpeakers`, `offscreenSpeakers`, `voiceOverSpeakers` and `dialogueSpanIds`. Only the visible on-screen speaker animates speech mouth motion; listeners use reaction performance; voice-over/off-screen dialogue does not animate an unrelated visible mouth.
- Centralize cue lookup in a shared hook/function or typed adapter. Do not hand-wire only the portrait component while full-body rigs default to a closed-mouth prop.
- When the speaker is visible in a shared two-shot, both character rigs read the same canonical cue clock but only the speaking character gets speech articulation.

## Coverage calculation and gates
- Build a list of voiced intervals for each required visible dialogue span. If reliable voiced sub-intervals are unavailable, use the whole aligned utterance interval and flag uncertainty.
- Compute the union of matching-speaker cue intervals that overlap each voiced interval. Report coverage percentage and uncovered frame ranges per `utteranceId` and `speakerId`.
- Default hard gate: 100% interval coverage for every required voiced interval in each visible dialogue span, with zero uncovered frames. Pauses must be represented as non-voiced intervals in the approved alignment data, not hidden as missing cues. Any incomplete span is a hard failure; no global average can compensate.
- Global aggregate coverage cannot hide one missing scene. Every required span must pass individually.
- Verify the start, middle, end and every chunk boundary, including the final dialogue span. Confirm `cueEndMax` approaches the end of the last voiced span, not merely a plausible percentage of film duration.

## Rendered verification
- Render a test clip for each speaker/rig combination and each shot scale used in the film. Include at least one non-close-up dialogue example per rig family.
- Inspect actual frames and playback for mouth articulation, jaw/chin movement, coarticulation, natural closure, correct speaker, emotion compatibility and mouth rest during silence.
- Use automated coverage as a data gate; use visual review to validate whether phonetic shapes look correct. Never claim perfect lip-sync solely because JSON cues exist.

## Required outputs
`lipsync.json`, `lipsync-chunk-report.json`, `lipsync-coverage-report.json`, `speaker-rig-binding-report.json`, and rendered speaker/scale regression clips.
