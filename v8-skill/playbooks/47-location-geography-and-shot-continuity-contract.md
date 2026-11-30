# Playbook 47 — Location Geography & Shot Continuity Contract

## Purpose
Stop close-ups and inserts from teleporting a character to a generic default background, losing the scene's location, or breaking spatial direction.

## Mandatory shot context
Every shot declares `locationId`, `setVariantId`, `timeOfDayId`, `weatherStateId`, `seasonStateId`, `cameraPosition`, `cameraAxis`, `castIds`, `propIds`, screen direction, entry/exit states and continuity predecessor/successor.
- There is no silent fallback to a generic verandah, old-hut, blurred wall or default location when a shot's location is missing.
- A close-up is still inside the declared location. It may show a different background crop, foreground occluder, depth plane or camera angle, but the environment must be consistent with that location.
- If a cut changes location/time, that change must be explicit in the timeline and visually motivated.

## Spatial set grammar
- Each reusable location has canonical landmarks: doors/windows, pillars, paths, trees, furniture, table/bed/bench, light sources, horizon and principal prop positions.
- Build wide, medium, close, reverse, high/low and 3/4 camera variants that agree on those landmarks.
- Character entrances, exits and prop transfers preserve stage geography. A character cannot stand in the yard in one shot then appear inside the verandah in the next close-up unless the transition says they moved or the camera is intentionally cutting to another time/place.
- OTS foregrounds, window bars, doors and pillars must be actual location props, not generic floating shapes.

## Continuity at every cut
Compare previous shot's final frame with next shot's first frame for: location, cast, costume, prop ownership, hand pose, facing direction, screen position, scale, light direction, weather, calendar/clock state and emotional state.
- Use explicit transition contracts: `CONTINUOUS_ACTION`, `NEW_ANGLE`, `TIME_JUMP`, `LOCATION_CHANGE`, `FLASHBACK`, `MATCH_CUT`, `DISSOLVE`, `FADE`, `DIP_TO_BLACK` or project-defined equivalent.
- Require reason and source/target state when a continuity dimension intentionally changes.
- Shot components must receive their location context through typed props/data. Do not bury location choice in hard-coded portrait component defaults.

## Acceptance tests
- Render one location contact sheet covering wide, medium, CU, reverse, OTS and POV; confirm identifiable shared landmarks.
- Run static data validation: `locationId` must be non-empty and resolve to the location registry for every shot.
- Run cut-pair contact sheets at every cut; inspect all flagged geography jumps in motion.
