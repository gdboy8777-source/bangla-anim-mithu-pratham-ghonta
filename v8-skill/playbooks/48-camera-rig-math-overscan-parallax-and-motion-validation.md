# Playbook 48 — Camera Rig Math, Overscan, Parallax & Motion Validation

## Purpose
Prevent mathematically clamped pans/handheld movement, camera motion that does nothing at zoom 1, flat PowerPoint-like scene transforms and static practical-light effects.

## Camera geometry contract
- Define viewport, world/stage bounds, camera transform order, anchor/focus coordinate system, zoom range, overscan margins and clamp policy explicitly.
- Test camera translation and pan at zoom values including exactly 1.0, just above 1.0, normal working zoom, maximum zoom, and near each boundary. A valid pan/handheld request must not be silently clamped to zero because min/max translation collapse at zoom 1.
- If the scene requires movement at zoom 1, create authored overscan/world bounds beyond the visible viewport or use a camera model that allows the requested translation without exposing empty pixels. Do not fake the movement with a transform that reveals blank canvas.
- Camera motion values are deterministic functions of frame and shot props. No runtime random/timer state.
- Transform order (anchor → scale/rotate → translation or equivalent) must be documented and unit-tested; avoid unintended pivot movement or clipping.

## Camera vocabulary
Use the shot's dramatic job to choose extreme wide, wide, medium, medium two-shot, MCU, CU, ECU, OTS, POV, profile, reverse, high-angle isolation, low-angle power, tracking side-scroll, pan reveal, dolly/push, pull-back reveal, rack-focus simulation via layered blur, handheld, Dutch angle and static frame. Variety is purposeful, not a mandatory checklist per scene.

## Parallax contract
- Environments that support depth use independently authored foreground, midground and background layers with distinct parallax factors and stable anchors.
- Camera translation must produce different measured displacement per depth plane. If every layer moves by exactly the same transform, the effect is a flat pan, not parallax.
- Foreground objects may occlude characters/background where composition calls for it; layer ordering and masks remain stable during motion.
- Prevent exposed edges by designing overscan/bleed on every side needed by the camera path.

## Dynamic practical light
Lamp flame, bulb flicker, flashlight beam, fog shafts, water reflection and moving shadows respond to a visible source and deterministic frame timeline. A flashlight sweep must illuminate the areas it passes over; no invisible torch or unmotivated beam.

## Automated and visual tests
- Unit test camera transform outputs for non-zero requested movement at zoom 1 when overscan mode is enabled, and for safe clamping at all bounds.
- Test extreme camera path frames for blank-edge exposure and viewport clipping.
- Measure foreground/mid/background displacement ratios on a calibration scene.
- Render pan, tilt, handheld, tracking, push and pull examples; compare before/after frame positions.
- Inspect actual motion because numerical transform tests cannot establish cinematic quality.
