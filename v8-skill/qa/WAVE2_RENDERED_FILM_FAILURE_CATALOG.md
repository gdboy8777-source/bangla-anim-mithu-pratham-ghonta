# Wave 2 — Rendered-Pixel, Motion, Typography & Sound Failure Catalog

This catalog generalizes the 34 additional findings (#119–#152) from the supplied second-wave audit. Each one is a failure pattern to prevent in future productions. The film-specific frame/shot examples belong in that project's private defect ledger; these reusable rules belong in the skill.

| Finding | General failure pattern | Prevention contract | Required proof |
|---|---|---|---|
| #119 | Angry/confrontational line reads as a smile because viseme ignores emotion | Emotion-conditioned viseme compatibility matrix; Playbook 75 | Angry/pleading/sad dialogue motion clips at native size |
| #120 | Mouth outline becomes heavy black lipstick at close-up scale | Scale-aware stroke weights and face-integrated lip shading; Playbook 75 | 1080p mouth crops at wide/medium/CU scales |
| #121 | Blink obscures key syllable/reaction; tears look rigid | Blink priority and tear path/lighting tied to facial pose; Playbook 75 | Crying dialogue motion clip |
| #122 | Opening's story object is too small to read | Hook-object screen-occupancy/readability contract; Playbook 79 | Opening hook frame and 5–10s clip |
| #123 | Facial emotion contradicts narrated event | Narration-to-emotion ledger; Playbooks 51, 75 | Event-aligned facial acting clip |
| #124 | Prop scale becomes absurd relative to humans | Real-world dimension and projected-ratio ledger; Playbook 74 | Scale comparison sheet with character anchor |
| #125 | Story-critical insert becomes tiny geometric confetti in empty void | Semantic silhouette, material detail, readable size and contextual staging; Playbook 74 | Native 1080p prop sheet plus shot context |
| #126 | Food/liquid appears as laser beam from floating container | Hand-held source, fluid arc, gravity, receiving surface and contact shadows; Playbooks 60, 74 | Pouring action clip with start/contact/end |
| #127 | Night scene collapses to empty bench/black spotlight | MUST_SHOW event staging, motivated practical light and environment readability; Playbooks 19, 26, 51 | Full frame and moving scene clip |
| #128 | Bright blank insert causes exposure flashbang | Scene-matched insert grading and pixel boundary scan; Playbook 77 | Before/after cut luma report and playback |
| #129 | Beard/tupi silhouette reads as unrelated object | Cultural object silhouette review, value/colour separation and 3/4/profile checks; Playbook 76 | Native-size head-turn sheet |
| #130 | Seated elder becomes a legless pawn | Real seated pelvis/legs/feet/bench-contact pose; Playbook 76 | Side/3-4 sitting pose and motion clip |
| #131 | Cast cannot genuinely sit; tabletop hides standing rig | Required pose capability per character and shot; Playbook 76 | Seated pose sheet for every character used seated |
| #132 | Eyes read as floating white sticker pupils | Lid depth, iris/sclera balance, gaze and facial integration; Playbook 76 | Portrait sheet at 1080p and playback |
| #133 | Heavy black outlines paste character onto blurred background | Art-direction line-weight, edge integration and shared light/texture; Playbooks 35, 76 | Character-on-background composite review |
| #134 | Adjacent shots jump radically in exposure | Pixel-level boundary scan, colour/exposure ledger, motivated exceptions; Playbook 77 | Pre/post cut scan and transition playback |
| #135 | Brightness whiplash occurs inside a single shot | Per-shot luminance range and insert-boundary scan; Playbook 77 | Entire shot luma trace and clip |
| #136 | Opening/ending/other shots are near-still slides despite promised motion | Motion contract and temporal pixel scan; Playbooks 72, 79 | 0.25s motion metrics plus full shot playback |
| #137 | Lamp/bokeh reads as a flat target or symbol | Practical-light shape and material plausibility review; Playbook 77 | Native-resolution lighting crop |
| #138 | Six-frame or other mid-shot flash appears although code timeline looks valid | Scan actual MP4 frames, classify all short segments and verify transitions; Playbooks 71–72 | Exact frame/time anomaly clip and disposition |
| #139 | Door/window are stickers on a flat wall | Architectural recess, threshold, jamb, cast shadow and perspective layers; Playbooks 19, 60 | Wide/medium/close location angle sheet |
| #140 | Market shelving looks like Tetris/Lego blocks | Real set dressing, folded/hanging material, varied scale and object silhouette; Playbooks 19, 20, 74 | Native market sheet and camera move |
| #141 | Graphic marks obscure calendar numerals | Text/graphic layer order, contrast and OCR-independent visual proof; Playbooks 59, 78 | Native-size text crop with every numeral legible |
| #142 | Sacred/important cloth prop becomes a plain rectangle | Fabric fold, knit texture, thickness, silhouette, hand grip and scale; Playbook 74 | Prop macro + handoff/hold clip |
| #143 | Fish/food/hands look like googly clip-art | Anatomy/material and hand-geometry review; Playbooks 74, 76 | Macro and interaction motion clip |
| #144 | Multi-line bubble clips beyond top safe area | Shape text first, place box, include border/shadow, validate full bounds; Playbook 78 | Bounding-box report and 1080p overlay |
| #145 | Collision solver moves bubble but tail points to old position | Recompute tail after final box placement toward actual speaker mouth; Playbook 78 | Final UI geometry JSON and rendered crop |
| #146 | Film has very few action Foley cues; ambience counted as sound design | Event-to-sound map distinguishes action Foley/ambience/score; Playbook 73 | Required-event coverage report |
| #147 | Narrated physical events have no audible sound | Every `mustHear` event maps to audible cue or approved intentional silence; Playbook 73 | Audio event reel and full mix review |
| #148 | Same almost-inaudible ambience repeated everywhere | Location-specific perspective, gain automation and audible mix review; Playbook 73 | A/B scene ambience playback and mix report |
| #149 | No emotional score arc or deliberate silence | Plan restrained score dynamics and purposeful drop-outs; Playbook 73 | Music/ambience arc sheet and audio playback |
| #150 | Opening and final image both fail as frozen bookends | Hook and final-image shot contracts; motion/hold reason and review; Playbook 79 | Opening and ending clips plus motion scan |
| #151 | Cuts cluster into frantic ping-pong while climax becomes static | Distribution-aware shot rhythm, dialogue shared-frame/reaction coverage, long-shot beat maps; Playbook 79 | Sequence edit map and full sequence playback |
| #152 | No rendered evidence gate for face, bubbles, pixels and cuts | Mandatory proof-pack categories and independent sign-off; Playbook 80 | Complete proof pack and release report |

## Threshold safeguards
Metrics are review alarms, not aesthetic laws. The default 24-frame short-insert alert, 36-frame unmotivated-cut target, 45/255 luma-jump alert and 0.55/255 near-still alert must be interpreted using frame rate, scale, compression, action masks, storyboard intent and reviewer evidence. No threshold may be bypassed with a bare checkbox. Every exception has a reason, shot/frame ID and review artifact.

## Required defect mapping
For each finding: `findingId -> generalizedPattern -> projectInstance -> rootCause -> sourceCommit -> regressionTest -> renderRun -> exactFrames -> beforeEvidence -> afterEvidence -> independentReviewer`.


## V7 second-wave audio regression controls
The Wave 2 sound findings must be checked against the actual encoded audio stream, not just `sound_cues.json` or isolated WAV stems. V7 therefore runs `analyze_rendered_audio.py` on the final muxed MP4, records its SHA-256, FFprobe stream metadata, EBU R128 metrics and silence intervals, then validates a media-bound review contract. Every `mustHear` event needs event-specific listening evidence; intentional silence must be range-specific, reasoned and evidenced. A silence interval overlapping a `mustHear` event remains a blocker. Do not prescribe a fixed cue count or universal LUFS target: use event coverage and the user's/platform's delivery specification.
