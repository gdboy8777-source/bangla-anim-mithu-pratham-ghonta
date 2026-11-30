# 10 — Dialogue, Bengali Lip-sync & Speech Bubbles

## Dialogue event
Every event needs a stable dialogue ID, speaker ID, exact audio interval, text, language, delivery, emotion, shot, on-screen/off-screen/voice-over status, lip-sync track, and bubble policy.

## Ownership
Only the identified visible speaker receives speech mouth shapes. Listeners remain in listening performance. Narration, phone speech, and off-screen dialogue must not accidentally animate a visible character's mouth. Validate speaker-to-mouth ownership for every event.

## Bengali visemes
Use pronunciation-aware phoneme/viseme grouping, not one pose per Bengali character or conjunct. Support closed bilabial, open/mid-open, spread, rounded, teeth/lip contact, and neutral shapes with coarticulation. Use actual alignment when available; otherwise mark approximate word/syllable timing and manually review important close-ups. Never invent precise phoneme timestamps.

## Performance
Match mouth range and facial tension to whispering, shouting, crying, smiling speech, or neutral delivery. Avoid mouth movement during silence unless intentionally performed.

## Bubble solver
Bubble is attached to speaker identity and a head/upper-torso anchor. Recompute after camera and pose transforms. Test candidate positions; reject overlaps with face, eyes, mouth, key hands, action props, subtitles, other bubbles, and frame edges. Score remaining positions for speaker association, reading order, and clear negative space. Tail points to the correct speaker.

Measure Bengali text with the actual font. Preserve conjuncts, wrap at word boundaries, avoid overflow, maintain mobile readability, and keep bubble inside safe area. If no placement works, resize/reflow, move to alternate side, stack in reading order, or suppress according to scene policy—never cover the face as fallback.

Bubble visibility is independent of lip-sync. Support the existing global default ON and explicit global/scene OFF.
