# Playbook 63 — Timeline, Timecode, Frame Boundaries & Transition Integrity

## One timebase
Declare master fps, audio sample rate, time origin, frame rounding policy, timecode convention and whether frame ranges are half-open. Do not mix seconds, milliseconds, samples and frames without explicit conversion functions and units.

## Boundary rules
- Use one canonical timeline and stable IDs. Derive boundaries from absolute source timestamps rather than accumulating rounded shot durations.
- Test frame 0, every shot start/end, every dialogue start/end, every chunk seam and final frame.
- Convert `[startFrame,endFrame)` to CLI inclusive end only at the CLI boundary. Unit-test the conversion.
- Declare intentional gaps/black holds, overlaps, dissolves and flash frames. Unintentional gaps/overlaps, double-rendered frames and missing last frames fail.
- Transition lengths must fit both adjacent shots; no negative duration or transition extending outside composition.
- Use consistent timecode handling for drop/non-drop frame rates where applicable; never treat `HH:MM:SS:FF` as decimal time.

## Audio relationship
Compare timeline duration with audio samples and video frames. If audio duration does not land on an exact frame boundary, use the documented end-frame quantization and preserve the original audio duration; do not stretch it to fill video frames.
