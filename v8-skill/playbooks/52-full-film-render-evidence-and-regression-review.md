# Playbook 52 — Full-Film Render Evidence & Regression Review

## Purpose
Replace impression-based approval with evidence from the actual rendered film while keeping human review focused and reproducible.

## Evidence levels
- **E0 — Source only:** code/data reviewed; no rendered proof.
- **E1 — Still frame:** one or more exact rendered frames inspected; proves appearance only.
- **E2 — Contact sheet:** multiple stills inspected; helps continuity/layout but does not prove motion.
- **E3 — Motion proxy:** rendered clip played at intended speed; proves motion/cuts in that interval.
- **E4 — Audio-synced sequence:** clip played with master/dialogue audio; supports lip-sync/edit/sound review.
- **E5 — Full-film playback:** complete encoded film played from beginning to end with audio; report duration and completion honestly.

## Required evidence sampling
- Inspect every shot at minimum: first frame, representative action frame(s), last frame, and both sides of each cut boundary.
- For dialogue, inspect onset, phonetic transitions, pause/closure and end of every visible speaker span; sample each speaker-rig and shot-scale combination.
- For physical interactions, inspect approach/contact/peak/release; for transitions, inspect outgoing/incoming boundary frames; for props/facts, inspect the frame where text/state is visible.
- Generate motion proxies for every high-risk category and every P1 finding. Contact sheets alone never clear a motion defect.
- For long films, split the evidence into cloud-generated review reels by scene/act, but preserve a final full-film playback gate when feasible.

## Native output verification
- Inspect the final encoded output at its actual delivery resolution, not only low-resolution previews. If the required output is 1920×1080, inspect 1920×1080 frames/clips.
- Check codec, dimensions, fps, audio stream, frame count, duration, timebase, black frames, frozen intervals, decode errors, chunk boundaries and master-audio sync.
- Frame evidence must record source commit, render-plan hash, frame number/time, composition/shot ID and tool version.

## Human/agent review checklist
Review character identity, mouth anatomy, actual lip-sync, acting, prop contact, set/location, camera math, parallax, motion, weather/light, text/fact accuracy, story event order, repeated compositions, audio and emotional effect.

## Required outputs
`evidence-index.json`, contact sheets, motion proxies, sampled stills, audio-synced review clips and `full-film-review.md`. State exactly which evidence level was achieved for each category.
