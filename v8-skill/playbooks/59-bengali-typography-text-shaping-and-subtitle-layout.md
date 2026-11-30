# Playbook 59 — Bengali Typography, Text Shaping & Subtitle Layout

## Source-text fidelity
- Preserve the exact approved Bengali string, dialect, spelling, punctuation and numeral style. Do not silently normalize, translate, paraphrase or autocorrect the user's words.
- Store a SHA-256 of the approved source string and the final text string. Require exact hash equality unless a user-approved revision is recorded. Keep the actual private/restricted script out of public CI logs; reports need only stable IDs and hashes.
- Distinguish transcript text from visual shaping. A correct font cannot compensate for incorrect words.

## Font and shaping
- Use a font with verified Bengali glyph coverage and correct conjunct/ligature shaping. Do not assume a font filename or installed family proves glyph coverage.
- Pin and bundle/licence the exact font used in CI so local and cloud renders match.
- Test conjuncts, kar signs, reph, hasanta, nukta where used, punctuation, numerals, Bengali digits, Latin/Bengali mixing and line breaks with a project-specific specimen sheet.
- Inspect complex words at native 1920×1080 and at final playback scale. Detect tofu boxes, fallback glyphs, detached vowel signs, clipped matras, incorrect shaping, baseline drift and inconsistent weight.
- Never normalize or rewrite the user's dialect/spelling. Keep approved source text unchanged; request clarification for genuinely ambiguous text.

## Layout
- Define safe margins for dialogue bubbles, subtitles, titles, credits and platform UI overlays.
- Measure actual shaped text using the same browser/font/render environment as final Remotion. Character count alone is not a width estimate.
- Check overflow, clipping, line-break quality, widow/orphan words, overlap with faces/props, bubble tails pointing to the wrong speaker, insufficient contrast and duration too short to read.
- Speech bubbles must be tied to the speaker and dialogue event. Do not float speech bubbles over flashbacks or empty backgrounds without intentional narration design.
- Maintain separate modes for speech bubble, subtitle, narration caption and diegetic text; do not conflate their semantics.

## Visual proof
Render a Bengali specimen sheet and inspect every actual font/weight/size in CI. Capture long line, short line, two-line bubble, conjunct-heavy words, numerals, punctuation, mixed script and small-size examples.
