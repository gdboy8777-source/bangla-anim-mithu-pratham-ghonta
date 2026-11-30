# Playbook 44 — SVG Mouth Anatomy & Multi-Scale Rig Validation

## Purpose
Prevent teeth outside lips, unclipped tongue, detached lower lip, crossed/double lip strokes, frozen jaw, duplicate SVG IDs and age/character-inappropriate mouths.

## Mouth construction contract
- Define a single mouth-opening contour per viseme state. Use an SVG `clipPath` or an equivalent mask with a stable unique ID to constrain cavity, teeth, tongue and interior highlights to the actual mouth opening.
- Teeth must remain inside the mouth cavity at all tested scales and poses. Prefer tooth masses with a controlled incisor silhouette over one thick white stroke that protrudes past the lip contour.
- Tongue remains inside the cavity and appears only for shapes/poses where it is visible. Never render it as a detached external shape.
- Upper/lower lip fills and vermilion borders must form one coherent contour. Closed-mouth states must not combine intersecting upper-bow, primary lip-line and floating lower-lip strokes into a double-lip artifact.
- Every open-mouth state must have a plausible connection between lip rim and cavity; no unintentional skin-coloured gap that makes the lower lip float.
- Jaw/chin response is coupled to mouth aperture and speech emphasis. Mouth ellipses pasted onto a frozen jaw are not accepted as finished speech animation.
- Build shape-specific mouth geometry for closed, bilabial, open-vowel, rounded and transitional states. Coarticulation interpolates deliberately; do not abruptly snap between unrelated silhouettes.

## Anatomy and scale checks
- Review mouth shapes at full-body, medium, MCU and close-up scales. The same geometry must not become a 5-pixel-wide intrusive white stroke in close-up or disappear at medium scale.
- Maintain a minimum readable feature size and a style-consistent stroke/outline weight; do not scale teeth strokes independently of the face without testing.
- Character-specific overrides are explicit: toothless/aged characters, missing teeth, dentures, child teeth, facial hair, lip shape, asymmetry and scars are part of the canonical design.
- A toothless smile must not produce white teeth. The `toothless`/dental profile belongs to the character identity record, not an ad-hoc scene prop.
- Mouth opening must not change head/neck scale, face identity or lip placement unexpectedly. Test jaw movement with head turns and emotion poses.

## SVG ID and clipping safety
- Every generated SVG definition ID must be globally unique in the rendered document. Use React `useId`, stable per-instance prefixes or deterministic IDs derived from an instance/asset key; never repeat a hard-coded clipPath/filter/mask ID across duplicated component instances.
- Static source scans flag repeated literal IDs; rendered DOM inspection is the final authority because dynamic IDs and component reuse can create collisions invisible to a regex scan.
- Do not reuse one clipPath ID for different mouth geometries unless the geometry is truly shared and the definition appears only once in the rendered document.

## Acceptance tests
- Render a mouth-shape contact sheet for every viseme and every special dental profile.
- Render extreme open, extreme closed, rounded, bilabial, sad, smiling, shouting and crying mouth poses with head/jaw movement.
- Inspect at 100%, 200% and final output resolution.
- Assert all teeth/tongue pixels remain inside the mouth aperture (where a pixel/mask test is available) and no duplicate SVG IDs appear in a full scene with multiple characters.
- Test all character rigs that can be visible speakers, not only the portrait close-up component.
