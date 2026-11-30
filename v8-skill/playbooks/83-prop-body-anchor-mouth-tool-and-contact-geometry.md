# Playbook 83 — Prop-to-Body Anchors, Mouth/Tool Alignment & Contact Geometry

## Purpose
Prevent inhalers touching the throat instead of lips, torches pointing away from what the character looks at, floating cups, food/ladles with no source, props sliding through hands, and visible objects that detach during camera/character motion.

## Anchor model
Every story-critical interaction declares named actor and prop anchors in one coordinate space, with transforms explicitly converted to world/stage space. Examples:
- `mouth_center` ↔ `inhaler_mouthpiece`;
- `hand_grip_left/right` ↔ `jar_handle/body`, `torch_grip`, `bundle_grip`, `money_edge`;
- `palm_surface` ↔ `note_surface` for a handoff;
- `prop_base` ↔ `table/bench/floor/ground`;
- `torch_emitter` ↔ `beam_target_region`;
- `ladle_bowl` ↔ `food_source` and `receiving_plate`.

## Required interaction data
For each anchor relationship record: actor/prop IDs, anchor names, world positions, coordinate space, start/contact/end frames, maximum allowed gap, measured gap, relative drift during attachment, overlap/intersection state, force/response, ownership state, light/particle source if relevant, and evidence paths.

## Geometry and continuity rules
1. Mouthpiece must meet the actual mouth opening at the speaking character's current head/jaw pose. Recompute the anchor as jaw/head animates; never use a stale static coordinate.
2. A handheld prop follows its gripping hand through wrist/elbow/shoulder motion. If the hand releases it, ownership changes at a specific frame and the prop follows gravity or the new holder.
3. A torch beam originates at the visible emitter, follows torch orientation, intersects the intended target and illuminates that target; the character's gaze and head direction must also track the target.
4. Pouring liquids/food requires a visible physical source, a tool/container, gravity-consistent path and receiving vessel. Avoid floating straight laser streams or detached droplets.
5. Props touching surfaces require correct contact plane, perspective, scale and contact shadow/material response. A held prop must not hover outside finger contact.
6. Contact must survive camera motion, rig scale, perspective layer changes and shot transitions. Use transform parenting/constraints or deterministic per-frame world transforms.
7. Define whether the object is `ON_SURFACE`, `HELD`, `TRANSFER_IN_PROGRESS`, `DROPPED`, `STORED` or another explicit state; never teleport ownership.
8. If the shot uses an intentional stylized offset, document it as an art-direction choice and prove it remains readable; don't mislabel a geometry bug as style.

## Tests
Use `schemas/prop-anchor.schema.json`, `templates/prop-anchor.template.json` and `tools/validate_prop_anchors.py`. Render pre-contact, contact, peak and release frames plus a motion clip. For mouth/tool/light interactions render a native-resolution anchor overlay or debug crop in QA builds; do not show debug overlays in the final film.

## Release blockers
A critical prop/body interaction fails if anchor error exceeds declared tolerance, relative drift breaks attachment, a mouth/tool/light source is physically misplaced, the object penetrates the body/prop unintentionally, or the required action is not visible in the final composition.
