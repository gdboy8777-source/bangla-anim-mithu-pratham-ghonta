# Playbook 74 — Prop Scale, Semantic Recognition, Hand & Insert Craft

## Prop readability contract
A prop is not complete because an SVG exists. At native delivery resolution and intended shot size, an uninformed reviewer should be able to identify the object, its material, orientation, state and story role without relying only on narration.

## Design requirements
- Establish real-world dimensions and a scale anchor (character height, hand, table, door, vessel, etc.). Record expected projection range for each shot and camera perspective.
- Preserve believable proportions. Check fish, food, furniture, tools, clothing, jewelry, currency, books, medicine containers and architecture against a human or known object.
- Define the prop silhouette and distinguishing features before decorative detail. Avoid tiny confetti, generic rectangles, blank cards, Lego shelves, flat sweater blocks or unrecognizable icons for story-critical objects.
- Materialize the correct physical properties: woven cloth, knitted wool, fish anatomy/scales/fins, metal wear/reflections, paper folds/print, glass transparency, steam, food texture and dampness.
- Design hands anatomically: palm, knuckles, thumb opposition, finger joints, grip pose, nail/skin variation, contact shadow and wrist/forearm continuity. Avoid mitten/hot-dog hands for close inserts.
- For a transfer/grab/hold, show approach, contact, grip, load/weight response, transfer and release. A hand merely nearby is not physical contact.
- Inserts must retain physical context unless deliberately abstract: surface, environment, light source, depth and motivated match cut.

## Automated/data checks
Use `prop-scale.json`: physical size, reference scale, projected pixel size, allowed ratio range, screen occupancy, recognition test, hand-contact proof, native 1080p proof path, asset hash and reviewer disposition. Out-of-range scale, missing proof or failed recognition blocks release for story-critical props.

## Do not overcorrect
Not every background cup needs macro detail. Allocate effort by narrative importance and shot scale. The smallest critical clue must be readable; incidental props should support rather than compete with the action.
