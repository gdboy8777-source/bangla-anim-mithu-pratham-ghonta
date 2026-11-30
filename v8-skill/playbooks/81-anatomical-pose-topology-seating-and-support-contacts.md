# Playbook 81 — Anatomical Pose Topology, Seating & Support Contacts

## Purpose
Prevent floating hips, disconnected torsos, legless bench poses, chair poses built from floor-sitting blobs, clipped bodies, and body parts that do not connect to a real support surface.

## Non-negotiable pose taxonomy
Do not use one generic `sitting` pose for every seat and floor situation. Declare a distinct pose variant and draw/rig the complete visible anatomy:
- `seated_floor`: pelvis/torso transition, thighs, knees, shins/ankles and feet arranged for the chosen cross-legged, folded-leg or side-sit pose; fabric must bridge the anatomy naturally.
- `seated_chair`: pelvis/thighs supported by a seat plane, knees bent, lower legs descending in front of/under the seat, feet grounded; chair back/seat/legs exist in correct z-order.
- `seated_bench`: pelvis and thighs contact the bench surface; lower legs hang, rest on the ground, or tuck onto the bench as explicitly staged; a full leg/feet solution is required where visible.
- `kneeling`, `crouching`, `lying`, `curled/fetal`, `standing`, `leaning` and `supported_by_prop`: each needs its own body-part arrangement and support/contact graph.

## Rig topology and geometry rules
1. Define named local origins and coordinate spaces for head, neck, torso, pelvis, upper/lower limbs, hands and feet. Never patch a coordinate using intuition without tracing local-to-world transforms, scale, camera transform and seat/ground plane.
2. A visible body part must connect to its parent through a plausible joint/overlap. Verify torso-to-pelvis, pelvis-to-thigh, upper-arm-to-forearm, forearm-to-wrist and leg-to-foot seams. No air gaps, detached floating pieces, accidental double limbs or visible cut edges.
3. For each pose, declare required body parts and their bounding boxes/landmarks. Missing legs cannot be hidden behind a posture label. A part may be occluded only when the occluder is real, correctly layered and recorded.
4. Seat/ground contact is measured in world space after all transforms. Hips must rest on the seat plane; feet/knees/shins must have intended support. Use contact shadows, compression, cloth folds or other style-appropriate contact cues. Do not rely on a shadow to disguise a geometric gap.
5. Chair-seated characters need a chair behind/beneath the body, thighs aligned with the seat, lower legs and feet placed coherently, and arms able to reach the desk/table/book. Do not clip a standing torso behind a tabletop to fake sitting.
6. Floor-seated characters need a coherent hip/pelvis mass, tucked/folded knees, overlapping shins/ankles and natural trouser/lungi/sari drapery. Do not reuse a floating lap dome disconnected from the torso.
7. Bench-seated characters need seat-surface contact and a plausible transition to hanging/tucked lower limbs. A character must not float above the bench or sink through it.
8. Curled/lying characters must have a continuous head-neck-spine-hip silhouette, plausible limb folding, weight distribution and actual ground contact.
9. Inspect at final camera scale and at enlarged rig scale. Check three-quarter and side views, not only front view.

## Contact graph contract
Each pose record must include:
- `poseType`, `characterId`, `frameRange`, `coordinateSpace`, `localOrigin` and stage/seat/ground reference IDs;
- `presentParts`, `requiredParts`, `seams` and `contacts`;
- seam gap/overlap measurements and maximum tolerances;
- weight-bearing points and their target surfaces;
- native-resolution still plus a short motion clip for entering/holding/leaving the pose.

Use `schemas/pose-contact.schema.json`, `templates/pose-contact.template.json` and `tools/validate_pose_contacts.py`.

## Animation checks
- Sit/stand transitions have preparation, lowering/rising, weight transfer, contact and recovery. No instantaneous y-offset swaps.
- Weight shifts compress the supported hip/cloth and change limb angles. The feet do not skate when the character settles.
- For a bench or chair, the support object remains stable and is not animated independently from the contact point.
- The pose remains valid during breathing, speaking, reaching, shivering and camera movement.

## Release blockers
Any visible floating gap, missing required leg/foot, torso/pelvis separation, impossible joint, chair/bench intersection or unsupported weight-bearing pose is P0/P1 according to story prominence and blocks the shot until corrected and re-rendered.
