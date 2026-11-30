# Playbook 31 — Bengali Lip-sync Engineering & Verification

## Purpose
Make Bengali dialogue lip-sync audio-led, speaker-correct and frame-accurate. The visual mouth system must represent speech naturally, not animate one generic open/close shape.

## 1. Source authority
- The supplied master audio remains the timing authority. Never rewrite, paraphrase or normalize away source speech.
- Keep word text, speaker ID, audio interval, source sample positions (when available), emotion, delivery style and visible/off-screen status in a structured cue file.
- Distinguish narration, voice-over, off-screen dialogue and on-screen dialogue. Only the visible on-screen speaker gets speaking mouth animation.
- Resolve script/audio discrepancies at the established input approval gate; never silently realign by changing the words.

## 2. Bengali-aware analysis
- Analyse spoken Bengali phonemes/syllables, not raw Unicode character count. Bengali grapheme clusters, vowel signs, conjunct consonants, aspirated consonants and pronunciation context make character-by-character mouth mapping unreliable.
- Build a phoneme-to-viseme mapping that groups visually similar mouth configurations while retaining timing for important visible transitions.
- Include neutral/rest, closed lips, bilabial closure, open vowels at multiple aperture levels, rounded vowels, teeth/lip contact and transitional shapes. Add style-appropriate jaw, cheek and tongue hints only when visible and useful.
- Use coarticulation: mouth shapes anticipate and blend into neighbouring phonemes. Do not create a mechanical one-frame shape per letter.
- Preserve natural pauses, breaths, emphasis, emotion and speech rhythm. Do not move the mouth continuously through silence.

## 3. Cue generation and correction
- Generate draft alignments in GitHub Actions using an approved, pinned alignment tool/model. Record exact tool/version and confidence; do not assume ASR/forced alignment is always correct for Bengali.
- Low-confidence words, fast speech, overlapping speech, code-switching, names and unusual pronunciation require a review/correction queue.
- Convert absolute audio times to frame intervals once using the project fps and canonical frame-rounding rule. Use half-open `[startFrame, endFrame)` intervals.
- Keep viseme cue data separate from dialogue-bubble data. Turning bubbles off must not disable lip-sync.
- Support manual per-word overrides and speaker-specific mouth profiles without editing the master audio.

## 4. Animation integration
- Bind lip-sync cues to the correct character and face rig. The cue must drive mouth shape, jaw and related facial expression without overriding emotion or head acting.
- Use anticipation/coarticulation across adjacent cues; avoid abrupt mouth pops and excessive open-mouth hold.
- The character continues appropriate eye, brow, head and body acting while speaking. Listeners use non-speaking reaction performance.
- Camera cuts, off-screen speech and shot changes must not transfer speech to the wrong visible character.

## 5. Acceptance tests
- Include Bengali samples with varied vowels, bilabial sounds, aspirated sounds, consonant clusters, long words, fast speech, pauses, emotional delivery and overlapping dialogue.
- Compare audio against rendered mouth video at normal speed and frame-by-frame. Record wrong-speaker, early/late onset, late closure, wrong viseme, over-articulation and frozen-face defects.
- Verify frame-boundary conversion and final mux preserve exact master-audio sync.
- A generated alignment file or waveform view alone is not proof: inspect actual rendered dialogue clips.

## Required artifacts
`docs/bengali-lipsync-spec.md`, canonical `lipsync.json` (or project equivalent), confidence/correction report and rendered lip-sync regression clips.
