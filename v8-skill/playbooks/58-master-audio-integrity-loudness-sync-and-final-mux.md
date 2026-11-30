# Playbook 58 — Master Audio Integrity, Loudness, Sync & Final Mux

## Master preservation
Hash the supplied master audio before processing. Never destructively normalize, trim, denoise, time-stretch, resample or replace it. Derived proxies/stems are separate files with provenance and must not overwrite the master.

## Metadata and integrity checks
Probe codec, sample rate, channels/layout, bit depth when available, duration, start time, bitrate and decode errors. Detect truncated files, leading/trailing unintended silence, unexpected channel collapse, clipping, DC offset, discontinuity and unexpected sample-rate conversion. Record tool versions and exact commands.

## Sync rules
- Preserve the audio as the master clock. Align dialogue spans and cue times against the actual audio, not an estimated video duration.
- Check sample-to-frame conversion, fps, audio start offset, any encoder delay/padding, final frame, last cue and last voiced event.
- For every render chunk, define whether it contains audio. Preferred architecture: render visuals as silent chunks and mux the master audio once during final assembly, unless a documented per-chunk audio method proves sample-accurate seams.
- Never concatenate independently encoded audio chunks without checking sample continuity and cross-boundary clicks/gaps.
- Confirm final video duration differs from master only by documented frame quantization, and audio begins at the intended zero/offset.

## Mix and delivery
Dialogue/narration must remain intelligible. SFX/music are subordinate. Measure integrated loudness, true peak, channel peaks and clipping using the project's chosen delivery target; do not invent a universal target without the user's platform/specification. Check mono compatibility and stereo phase where relevant. Listen to beginning, middle, end, quiet sections, loud peaks and every suspected defect region.

## Release blockers
Missing/corrupt audio, wrong master, unexplained offset, audible click/dropout, missing dialogue, clipping, channel loss, unapproved speed change or incomplete final audio coverage.
