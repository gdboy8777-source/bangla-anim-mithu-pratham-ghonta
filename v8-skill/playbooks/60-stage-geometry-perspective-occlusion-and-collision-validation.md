# Playbook 60 — Stage Geometry, Perspective, Occlusion & Collision Validation

## Coordinate contract
Document world coordinates, stage coordinates, camera coordinates, character anchors, ground plane, local rig origin, scale units and camera transform order. Convert between spaces through named functions; do not mix raw pixels and normalized coordinates silently.

## Spatial checks
- Character feet contact the ground plane; scale follows scene perspective and depth placement.
- Doorways, windows, furniture, table heights, steps, tools and hand-reach distances are physically plausible for the chosen art perspective.
- Track left/right screen direction, eyelines, walking direction, entrance/exit side, hand dominance and prop-hand ownership.
- Define z-order/occlusion explicitly. Hands must pass in front/behind the correct object; characters must not disappear behind the wrong layer; no limb may clip through clothing or props unintentionally.
- Use collision/clearance zones for speech bubbles, title cards, props, bodies and camera crop.
- Validate off-screen objects that are expected to enter the frame. Do not teleport an asset into view without an animated entrance or motivated cut.

## Camera and perspective
Maintain a location-specific perspective guide. Do not mix incompatible vanishing points, horizon heights, orthographic/perspective conventions or character scale across cuts. Close-up backgrounds must represent the same physical set and camera side. Use explicit reverse angles and screen geography.

## Rendered checks
Use overlap maps, bounding boxes, stage guides, floor contacts and crop-safe overlays. Automated bounds tests are advisory; final approval requires inspection of the rendered frame/motion.
