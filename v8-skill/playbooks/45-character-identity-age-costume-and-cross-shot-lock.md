# Playbook 45 — Character Identity, Age, Costume & Cross-Shot Lock

## Purpose
Prevent same-face clones, adult-looking children, scale errors, costume teleportation, ghomta/bindi/moustache changes and wide-to-close identity mismatch.

## Canonical character identity
Each recurring character has one authoritative `characterId` and a model-sheet record containing: age range, body type, height/head-to-body ratio, skull/face silhouette, jaw, nose, eyes, brows, ears, neck, shoulder shape, hair, facial hair, skin palette, asymmetry, costume layers, accessories, cultural/context notes and approved expression/pose sheets.

- Character-specific features must differ where the story/design requires them; changing only colour is not a distinct character design.
- Every view and shot scale derives from the same canonical identity data. Wide, medium and portrait components must not independently redraw the face/body from generic defaults.
- Age is visual structure, not merely a smaller transform: child skull/face/eye proportions, shorter neck, smaller shoulders, child gait and age-appropriate clothing must be intentionally designed. Do not shrink an adult torso/head while leaving an adult neck or collar unscaled.
- Distinct body types remain distinct: frail elder, young adult, heavy-set adult, child, etc. Share reusable parts only when proportions remain character-specific.

## Cross-shot continuity lock
- Define canonical costume states and transitions with IDs and frame ranges. A character cannot silently change shirt, panjabi, sari, ghomta, bindi, jewellery, moustache, hair or age variant between a wide shot and a close-up.
- PortraitCloseUp is a camera/framing adaptation of the same identity, not a second character model. Shared geometry/data or a tested synchronization contract is mandatory.
- Character-specific accessories (ghomta, bindi, cap, glasses, jewellery) are stateful props attached to the canonical rig. Their visibility changes only at an approved action/cut/state transition.
- Aging, flashbacks and different years use explicit age variants linked to the same identity lineage. Record variant IDs and the story time interval.
- Avoid mirrored artwork when the face, hair parting, jewellery, hand dominance or clothing is asymmetric.

## Automated and visual checks
- Registry checks enforce unique character IDs, canonical modelSheet IDs, required camera-view variants, asset hashes and wardrobe-state references.
- For every character that appears in close-up and wide/medium shots, render a same-pose cross-scale comparison sheet. Review silhouette, face landmarks, head-to-body proportions, neck, shoulders, costume and accessories.
- For child and elderly characters, include dedicated proportion review and rig movement tests.
- Compare face landmarks or feature signatures as a regression aid, not as the only aesthetic acceptance criterion. Human/agent review must confirm recognizably distinct designs.
- Hard fail if an identity variant lacks a canonical source, a costume changes without a state event, or a close-up contradicts the wide-shot identity.

## Required artifact
`docs/character-identity-ledger.json` with canonical identity, age/era variants, model-sheet references, rig adapters, costume states and cross-scale evidence.
