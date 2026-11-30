# V8 Rebuild Blueprint — Pose, Hand, Prop, Set & Opening-Hook Forensics

## Scope and evidence boundary
This file generalizes the latest supplied `FULL FILM CREW AUDIT & v7 CINEMA REDESIGN BLUEPRINT`. That audit describes a particular `full-v6-master` build and its screenshots/source locations. Its exact coordinates, dimensions, line numbers and shot observations are build-specific evidence; they are not automatically true for a later source tree. Re-open the current source, rerun transforms and inspect the current rendered output before applying any numeric repair.

## Defect families mapped to prevention

| Audit failure family | General prevention | Playbooks | Required validator/evidence |
|---|---|---|---|
| Floating torso, disconnected lap, missing legs, floating Ma on bench | Distinct pose variants, body topology graph, local/world transform audit, seat/ground contacts, full-body visible anatomy | 38, 60, 81 | `validate_pose_contacts.py`; native pose sheet + motion clips |
| Chair-sit incorrectly reused as floor-sit | Separate `seated_floor`, `seated_chair`, `seated_bench`, plus kneel/curl/lie | 81 | Pose contact contract with required parts and support surfaces |
| Inhaler in throat; arm wire; torch aimed away | Dynamic mouth/hand/tool anchors, articulated limbs, target/gaze/beam linkage | 49, 82, 83, 85 | `validate_prop_anchors.py`; mouth/tool native crops + motion |
| Banana/mitten/lobster-claw hands | Palm/forearm topology, thumb opposition, five-digit model, articulated joints, justified occlusion | 82 | `validate_hand_anatomy.py`; native hand crops and movement proof |
| Giant sweater/fish, tiny/meaningless hero prop | Physical scale anchors, screen occupancy, silhouette recognition, perspective checks | 74, 88 | Existing `validate_prop_scale.py` + native object/character comparison |
| Copy-pasted shop goods / Lego/Tetris shelves / blank set | Semantic item inventory, reference-backed set design, variation groups, negative-space intent | 19, 84, 89 | `validate_set_inventory.py`; full set sheet and duplicate audit |
| Inaccurate/generic Bangladeshi shops/offices/mess/dhekighor | Region/period research, set geometry bible, angle sheets, source notes, sign-text review | 27, 84, 89 | Reference ledger + location native sheets and reverse-angle review |
| FlipX snap turn, stare-at-camera mismatch, moonwalk | Turn choreography, screen direction, gaze-target and locomotion contracts | 38, 49, 85 | Source scan + motion clip around every turn/action |
| Weak first minute and long static image holds | Opening hook beat map, narration-to-image escalation, motivated cadence, full 60s animatic | 22, 24, 79, 86 | `validate_opening_hook.py`; actual opening segment review |
| Prop/character appears but narrated action absent | Actor/verb/target/result event mapping; distinguish presence from performed action | 51, 87 | `validate_visual_action_proof.py`; action-specific frames and motion |
| Project changes use guessed offsets from an old audit | Reproduce on current build, coordinate-space proof, small patches, dependent-variant regression | 54, 55, 69, 90 | Change-safety record + before/after evidence |

## Five-wave implementation order
1. Baseline/source-of-truth and capture current failing states.
2. Character body topology, pose variants and support contacts.
3. Shared hand system and prop/body/tool anchors.
4. Reference-led location/set redesign, scale and duplication control.
5. Opening-hook/story-event reconciliation, targeted proof renders, then full render and independent review.

## Targeted proof pack for this class of audit
- All required seated variants: floor, chair and bench; also kneeling, crouching, lying/curled where used.
- Full-body side/three-quarter frames showing body continuity, legs, seat/chair and floor contact.
- Hand samples: open palm, pinch, power grip, wrist grab, money handoff, fabric grip, ink/thumb press and prop release.
- Mouth/tool interaction: inhaler at lips with jaw movement; torch at correct angle with beam landing on target and character gaze following.
- Set sheets: mudir dokan, winter cloth shop, sub-registry office, student mess and dhekighor only when the story uses those locations.
- Hero prop scale: sweater against human torso/hanger, fish against plate/person, jars against counter/hand, chair/bench against body.
- Opening 0–60 seconds rendered at delivery resolution with full audio/narration and normal-speed playback.
- Every MUST_SHOW line event has actor, exact verb, target, visible result and actual render evidence.

## Stop conditions
Do not start a full-film render while a story-critical pose floats, a key grip cannot be read, a required prop anchor fails, a location has unverified essential design, an opening shot is a known dead hold, or a narrated MUST_SHOW action has no actual proof. Render only targeted proof scenes first.


## Specific audit-code coverage
- **C-01 / C-02:** floor/chair/bench sitting and Ma bench contact → Playbook 81 + pose-contact validator.
- **C-03 / C-04 / C-05 / C-06:** inhaler anchor, arm construction, collar/neck shape, articulated standing/curled/torch action → Playbooks 82, 83, 85.
- **Hand insert inventory:** money-to-jar pinch, wrist-grab, stamp thumbprint, cloth grip, fingernail/ash details, jewelry and calendar finger trace → Playbook 82; use unique shot-specific grip poses, not one reused mitten.
- **P-01 / P-02 / P-03:** grocery shop, winter cloth shop and registry office → Playbooks 84 and 89; design each with researched architecture, counter/customer blocking, human scale, item variation and consistent reverse angles.
- **P-04 / P-05:** four belongings, Dhaka student room and dhekighor → Playbooks 84, 88 and 89; show real support surfaces and story-specific props.
- **Opening hook:** line-by-line 0–60s re-direction → Playbook 86; full audio-synced opening review, without treating 16 cuts or a fixed shot count as universal.
- **Shot-specific action mismatches:** pillar grip, study writing, paddy work, fish wrist-grab, inhaler use, sweater gaze/head-shake, torch reveal, brothers floor-seated with inhaler/food → Playbook 87; actor/verb/target/result evidence is mandatory.
