# Playbook 32 — Storyboard, Animatic & Previsualization

## Purpose
Catch flat staging, weak coverage, slow pacing and unclear action before expensive final animation.

## 1. Storyboard panels
- Divide each scene into visual beats without changing the user-authored story or dialogue.
- For every panel record: `panel_id`, `scene_id`, `shot_id`, dialogue/audio anchor, start/end frame estimate, shot size, angle, camera position/move, character positions, eyelines, action pose, prop placement, background layers, intended emotion and transition.
- Draw/compose distinct camera views rather than stretching one wide frame to cover the whole scene.
- Use close-ups, inserts, reaction shots, OTS, POV, two-shots and establishing views only where they improve comprehension/emotion.
- Maintain axis, screen direction, eyeline and spatial geography unless a motivated transition re-establishes the scene.
- Include important off-screen actions and sound cues in panel notes.

## 2. Animatic construction
- Assemble storyboard panels to the approved audio/timing and add rough camera moves, basic character blocking and placeholder motion.
- Time panels from absolute audio anchors; do not accumulate rounded durations.
- Use rough cut/transition timing that reflects the intended edit. The animatic is a timing/staging test, not a set of final stills.
- Render animatics in GitHub Actions. Locally, the agent may inspect only compact contact sheets or short low-resolution review proxies.

## 3. Review questions
- Can a viewer understand who is present, where they are, what each person wants and what changed in the beat?
- Does each cut add information, emotion, reaction, scale or emphasis?
- Is there a reason to remain in a continuous shot? If not, create meaningful coverage.
- Does any shot hold because the scene is unfinished rather than because stillness is dramatically useful?
- Are there enough close/medium views to reveal expressions, props and action details?
- Does camera movement clarify rather than distract?

## 4. Lock and change control
- Lock an approved animatic before final polish. Changes after lock require a change note that identifies affected shots, timing and regression cases.
- Keep source story unchanged. A storyboard can clarify staging but cannot add events, change intent or invent dialogue.
- Rebuild only affected animatic panels after a localised revision; run full review after systemic changes.

## Required artifact
`docs/storyboard/` or equivalent panel set, `docs/animatic-review.md`, timing manifest and cloud-rendered animatic preview. Storyboard images containing unreleased story content stay out of public commits/artifacts; keep them in the restricted draft-release path.
