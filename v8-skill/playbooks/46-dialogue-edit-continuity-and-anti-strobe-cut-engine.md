# Playbook 46 — Dialogue Edit Continuity & Anti-Strobe Cut Engine

## Purpose
Prevent one-frame or sub-second wide/close-up ping-pong between dialogue sentences, repetitive passport-portrait editing and broken conversational geography.

## Dialogue continuity rules
- Dialogue-line activity must not directly toggle a camera composition on/off. A speaker's portrait shot is a shot-level editorial decision, not a boolean render branch that disappears during punctuation gaps.
- Merge adjacent lines from the same speaker into a continuous dialogue block when the pause is short and the dramatic context is unchanged. Default review window: gaps under 2.5 seconds. This is a review threshold, not a universal requirement to hold one angle.
- During a short pause, keep the current shot, use the listener/reaction, show a motivated insert, or cut intentionally. Never flash to the default wide/master for one frame and snap back to the same portrait.
- A return to a previous composition needs a declared edit reason, transition and frame range. A shot cannot be implicitly replaced by a fallback composition when `activeDialogue` is false.

## Anti-strobe constraints
- Any unmotivated 1-frame shot is a hard failure.
- Any shot shorter than 0.5 seconds is automatically flagged for editorial review unless marked as an intentional flash/impact insert with reason and approved context.
- Repeated A→B→A ping-pong where A is the same speaker/scale/framing and B is an unrelated default wide is a high-priority defect, especially when B lasts under 2.5 seconds.
- Detect cuts at dialogue boundaries and review adjacent frame pairs for unintended one-frame exposure, flash, duplicate frame, black frame and strobe-like composition jumps.
- Do not impose a universal maximum shot duration. Long takes are allowed when performance, camera, environment and dramatic purpose sustain them.

## Coverage vocabulary and staging
- Dialogue scenes may use master, medium two-shot, MCU, single, OTS with recognizable foreground head/neck/shoulder silhouette, listener reaction, POV and motivated insert.
- Every extended two-person exchange must have a deliberate coverage plan or a documented continuous-shot rationale. Avoid 1-character-only passport framing for every line.
- OTS is not an abstract blob: foreground character must have recognizable anatomy, hair/ghomta/ear/shoulder where visible, depth placement and correct occlusion.
- Plan 180-degree axis, screen direction, eyelines, shot/reverse-shot geography and listener response before implementation.

## Transition grammar
Use hard cuts when motivated. Use match cuts, J/L cuts, dissolves, fades or dip-to-black when the story calls for memory, time passage, emotional breath or scene transition. Do not add transitions mechanically; the approved storyboard/animatic defines intent.

## Acceptance tests
- Render every dialogue scene as a continuous motion proxy and inspect all line gaps.
- Run a timeline detector for sub-0.5-second shots and A→B→A patterns.
- Confirm no one-frame fallback shot appears at punctuation or between consecutive same-speaker utterances.
- Check coverage diversity per scene, but do not chase arbitrary shot-count quotas.
