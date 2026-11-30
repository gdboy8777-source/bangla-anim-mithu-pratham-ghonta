# Playbook 75 — Expression-Aware Viseme, Mouth, Eye & Tear Performance

## Core requirement
A phoneme-to-mouth map alone is insufficient. Every open-mouth viseme must be shaped by character anatomy, current emotion, age, speaking effort and shot scale. Angry dialogue must not read as smiling; grief must not turn into a neutral open oval; toothless characters must not reveal teeth or a fake lower-lip cushion.

## Required rig system
- Store canonical per-character mouth geometry and `idPrefix`; all generated SVG IDs must be unique and deterministic.
- Use a true mouth-cavity clip path for teeth/tongue; validate teeth never escape the lip boundary and tongue never escapes the cavity.
- Use integrated upper/lower vermilion shapes and natural lip contour. Avoid detached lower-lip strokes, crossed/double lips, thick black lipstick outlines and flat white tooth bars.
- Support per-character dental states: toothless, partial teeth, age wear, facial hair/moustache offsets and jaw/chin geometry.
- Animate jaw drop and chin response with viseme transitions; prevent hard ellipse snapping and coarticulation gaps.
- Add emotion-conditioned shape variants for anger, fear, sorrow, pleading, laughter, whispering, gasping and neutral speech.
- Eye system must include eyelid depth, iris/pupil placement, gaze target, blink logic and tear behavior. Do not blink during a critical syllable or key reaction if it obscures the intended expression; do not freeze blinking unnaturally otherwise.
- Tears must follow cheek contours and gravity, vary in scale, catch light subtly and avoid white war-paint stripes or mechanical looping.

## Validation matrix
Render B/C/D/E and all project viseme classes at native 1080p for every character family and emotion class. Include angry, crying, pleading and neutral samples. Inspect motion transitions, not only static mouth sheets. Compare wide/medium/close rigs to ensure the same character anatomy and mouth behavior.

## Hard failures
Detached teeth/tongue, double lip, missing jaw motion, toothless character with teeth, expression-viseme contradiction, duplicate SVG IDs or visible dialogue with sealed mouth are release blockers.
