# Playbook 78 — Dialogue Bubble Geometry, Tail, Safe Area & Mobile Render

## Layout contract
Dialogue bubbles are optional presentation, not a substitute for acting or lip-sync. Prefer cinematic subtitles when a bubble harms visual tone. If bubbles are used, compute their final geometry after text shaping, safe-area placement and collision avoidance.

## Required geometry
- Measure actual Bengali shaped text using the exact pinned font/browser/render engine; include conjuncts, vowel signs, punctuation and multi-line text.
- Compute final box position and dimensions before calculating tail geometry. If the box is moved to avoid an obstacle, recompute its tail endpoint toward the actual speaker mouth/face anchor.
- Constrain the complete rendered box (including border, shadow and tail) inside safe margins. Default minimum top inset is 28px at 1920x1080 unless the approved platform layout requires more.
- Verify no bubble clips at top/bottom/left/right, no line is cut, no collision covers eyes/props, and tail does not point into empty air or another character.
- Use responsive typography and safe areas for mobile previews; inspect both 1080p and scaled mobile presentation.
- Keep bubbles stable through speaker movement; use controlled interpolation rather than frame-to-frame jumping.

## Validator contract
Use `dialogue-ui-geometry.json` with frame dimensions, safe margin, measured box bounds, speaker mouth point, tail tip, visible speaker ID and evidence path. Missing speaker anchor, out-of-bounds box or tail-distance above policy fails. A deliberately tailless subtitle must declare that mode.
