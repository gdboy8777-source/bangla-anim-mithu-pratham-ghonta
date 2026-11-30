# Playbook 82 — Anatomical Hand, Forearm, Finger & Grip System

## Purpose
Prevent banana/boomerang arms, mitten hands, lobster claws, floating fingers, disconnected wrists, impossible thumb placement, flat prop-grabbing icons and repeated hand macros that fail at native 1080p.

## Shared hand-rig requirements
Build reusable but character/style-aware hands with a coherent chain: upper arm → elbow → forearm → wrist → palm → thumb and four fingers. A hand is not five decorative strokes attached to a circle.
- Define palm silhouette, wrist taper, thenar/thumb mound, knuckle arc, finger lengths, finger-joint bends, fingertips and nail shapes appropriate to age, body type and art style.
- The thumb must oppose the palm and participate in the grip; it must not appear as a sixth finger or emerge from the wrong side.
- Index, middle, ring and little fingers have distinct lengths and spacing. Use foreshortening and occlusion honestly; do not force all five digits to be equally visible in every view.
- Every hidden digit needs an explicit `occludedBy` explanation. Do not silently omit a digit or replace the hand with a mitten when the shot is a hand macro.
- Maintain wrist/forearm continuity through rotation, reach and prop contact. No raw centerline wire arms, duplicated overlay hands or abrupt sleeve-to-skin gaps.
- Use age/character variation: elderly hands may be bony/veined/wrinkled; adult hands may differ in width, skin tone and costume cuff; bangles, rings and sleeve edges remain attached across shots.

## Grip and interaction design
For a grasp, specify grasp type (`pinch`, `power_grip`, `wrap`, `support`, `press`, `point`, `open_palm`, `two_hand_hold`), object surface, thumb opposition, contact fingers, wrist angle, grip force and prop response. A hand merely overlapping an object silhouette is not a grip.
- Currency: pinched by plausible thumb/index or held in palm; note has fold and edge detail, but avoid rendering real financial identifiers as usable payment instruments if irrelevant.
- Jar: fingers wrap the glass body or lid; hand and jar share the same perspective and contact.
- Wrist-grab: the gripping hand wraps the other character's wrist with thumb/fingers on the correct sides and a visible compression/response.
- Inhaler: finger presses the canister/button while mouthpiece aligns to the lips; don't insert the canister into the throat.
- Sweater/bundle: fingers gather cloth folds; fabric compresses around the grip and the prop follows the hand anchor.
- Stamp/ink: thumb pad contacts the ink pad/paper with a readable press-and-release action.

## Visual quality and style
Use the project's art direction; anatomical does not mean photorealistic. The silhouette, finger count, joint logic, grip and contact must be legible. Avoid black noodle outlines, sausage fingers, identical rounded tips, disconnected lower-hand pads and over-rendered wrinkles that conflict with the character design.

## Required proof
At least one native-resolution sample for front, side/three-quarter, open hand, pinch, power grip and key story-specific grips; plus motion clips for moving/grabbing/handing objects. Evidence must come from the rendered project and be tied to the exact commit/render hash.

Use `schemas/hand-anatomy.schema.json`, `templates/hand-anatomy.template.json` and `tools/validate_hand_anatomy.py`.

## Release blockers
Critical hand macros fail if palm/forearm continuity is missing, a required digit is neither drawn nor demonstrably occluded, the thumb cannot oppose the grip, the object is not actually held, or the native-size result reads as a mitten/banana/claw rather than the intended action.
