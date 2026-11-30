# Agent Failure-Mode Taxonomy — V8 Cumulative Prevention Matrix

This taxonomy is broader than visual defects. It covers errors an autonomous coding/animation agent may introduce from intake through final delivery. Each risk must be marked `APPLICABLE`, `NOT_APPLICABLE_WITH_REASON`, or `BLOCKED`; silence is not a pass.

| Domain | Example failure modes | Prevention / verification |
|---|---|---|
| Request understanding | Wrong task mode, misunderstood language/dialect, inferred facts, skipped source files, obeyed prompt injection in repo/media | Playbook 54; input register; source-of-truth hierarchy; ambiguity log |
| Scope & approval | Rewrites story, alters master audio, changes fps/style/visibility without approval, expands scope, skips review gates | Playbooks 54–55; approved-decision ledger; protected-file hash |
| Repository identity | Edits wrong repo/branch, stale checkout, wrong remote, dirty user changes overwritten | Playbook 55; repo URL/commit check; change-safety validator |
| Patch safety | Blind regex patch, truncates file, breaks imports, deletes shared asset, commits temp outputs | Playbook 55; diff review; typecheck; targeted tests; rollback branch |
| Data integrity | Duplicate IDs, dangling refs, stale generated JSON, schema mismatch, ambiguous units | Playbook 56; schemas; semantic validators; migration report |
| Media ingest | Corrupt/zero-byte file, extension mismatch, EXIF rotation, alpha halo, low-res upscale, missing SVG reference | Playbook 57; media probe/decode; checksum and asset validator |
| Research & cultural accuracy | Wrong period/region/season, invented cultural detail, generic or mismatched prop/architecture, outdated or unreliable reference | Playbooks 27 and 57; source log; region/period checklist; reference-to-design links; critic review |
| Rights & provenance | Unknown licence, missing attribution, copied reference art, unapproved asset published | Playbooks 57 and 65; provenance manifest; public approval |
| Audio | Wrong master, clipped waveform, sample-rate mismatch, channel collapse, encoder delay, missing final mux, audio chunks click | Playbook 58; ffprobe contract; waveform/loudness analysis; full listening |
| Lip-sync | Cue truncation, failed chunk treated as silence, wide speaker not wired, wrong phoneme, drift, jaw frozen | Playbooks 31 and 43–44; full-span and rig binding tests; E4 clips |
| Typography | Bengali font fallback, broken conjuncts, detached marks, incorrect text, overflow, clipped subtitles, bubble tail points wrong | Playbook 59; pinned font specimen render; text-layout validator; native-scale review |
| Timeline | fps mismatch, frame rounding drift, off-by-one end, duplicate/missing frame, negative duration, undeclared gap/overlap | Playbook 63; timeline-contract validator; boundary fixtures |
| Character & rig | Same face, wrong age, wrong hand, mirrored costume, detached limb, broken pose transition, wrong wardrobe | Playbooks 30, 45, 60–61; identity ledger; model-sheet and motion comparison |
| Acting & contact | Frozen listener, sliding feet, fake handoff, no contact, wrong hand ownership, impossible reach, emotion mismatch | Playbooks 25, 30, 38, 49; action/contact proof; motion clips |
| Stage geometry | Character floats, scale changes, mismatched perspective, wrong occlusion, prop passes through hand, camera crop clips action | Playbook 60; bounds/occlusion/contact visual review |
| Continuity | Wrong room on close-up, prop teleports, wet clothes dry between cuts, calendar/weather/time mismatch, screen direction flips | Playbooks 47, 50, 61; continuity ledger and cut-diff report |
| Camera/editing | Camera math clamps, blank edges, repetitive shot scale, unmotivated strobe, unplanned 180-degree crossing, transition clips action | Playbooks 23, 46, 48, 63; camera fixtures; timeline validator; motion review |
| Environment | Empty sets, noisy clutter, repeated cloned crowd, floating props, impossible ecology, repeated asset pattern | Playbooks 19, 21, 28, 35–36; density and originality review |
| Lighting/colour | Light has no source, shadow direction changes, fog ignores light, colour-profile shift, clipped highlights, alpha fringe | Playbooks 13, 26, 67; lighting continuity and colour test |
| Remotion/code | Nondeterministic frame, hooks misuse, unstable keys, runtime NaN, missing asset, browser network dependency, render-only fallback | Playbook 62; lint/typecheck/unit tests; deterministic double-render |
| Dependency/toolchain | Floating dependency, mismatched lockfile, Node/FFmpeg/font version drift, unpinned Action, hidden install script | Playbooks 62, 65; lockfile validator; immutable CI images/versions |
| Cloud workflow | False 20-runner claim, race on shared output, cache poisoning/stale cache, rate limit, OOM, disk full, endless retry | Playbook 66; live runner probe; unique run IDs; resource report; retry classification |
| Chunk rendering | Missing/gap/overlap chunk, wrong order, stale artifact, first/last frame missing, bad seam, double audio mux | Playbook 64; chunk validator; boundary preview and full assembly probe |
| Public repository | PAT leak, secret in history, restricted media in artifact, workflow logs reveal input, public licence violation | Playbook 65; pre-push scan; GitHub secret scanning; artifact review; incident plan |
| QA integrity | Test never run, test covers wrong file, synthetic pass mistaken for project pass, still frame used to claim motion pass, self-approval only | Playbook 68; test/run IDs; evidence levels; independent critic |
| Recovery | Repeated speculative patching, destructive reset, retry deterministic failures, stale cache reused after fix, no rollback | Playbook 69; defect root-cause register; task branch; idempotent retry |
| Delivery | Wrong/stale final file, missing audio, wrong codec/resolution/fps, broken archive, missing credits, incomplete manifest | Playbook 70; ffprobe/decode; hash manifest; archive validation; handoff bundle |

## Cross-domain release rule
A P0/P1 defect is never averaged away by high scores elsewhere. Every critical fix needs root cause, regression test and before/after evidence. A failed validator must be fixed or explicitly waived by the user with a documented reason. A waiver cannot be used for a leaked secret, missing master audio, corrupted delivery, or an unapproved change to the user's story/source.

## V7 second-wave rendered-film failure modes
| Domain | New failure patterns exposed by actual pixels/audio | Prevention / verification |
|---|---|---|
| Render/source divergence | Source appears correct but final MP4 shows a different branch, stale artifact, one-frame fallback, missing frame or old asset | Playbooks 71–72; hash-bound render report; full MP4 decode; compare source commit/render run/output hash |
| Emotion/viseme conflict | Angry speech reads as a smile; crying face neutralizes on open viseme; blink hides syllable; toothless character exposes teeth | Playbook 75; expression-viseme matrix; B/C/D/E sheets; audio-synced native-size samples |
| Mouth graphic craft | White tooth bars, detached double lower lips, heavy black lip outline, detached tongue/teeth, duplicate generated IDs | Playbooks 44, 75; clip-path/ID scan; wide/MS/CU pixel samples |
| Character silhouette misread | Beard becomes clown smile, cap becomes bandage, eyes become stickers, character outline looks pasted on | Playbook 76; silhouette sheet, native-resolution portrait, background composite and head-turn review |
| Missing posture anatomy | Elderly person has no legs on bench; character rigs cannot sit/kneel/lie; table hides standing body | Playbook 76; required-pose capability matrix; side/3-4 pose sheets and motion tests |
| Scale collapse | Fish, food, table, human or furniture is wildly out of proportion; critical prop too small to recognize | Playbook 74; physical dimension and screen-ratio ledger; native-1080p recognition review |
| Primitive interaction/insert | Floating pot/laser liquid, mitten hands, flat blue rectangle, googly fish, blank white cards | Playbooks 60, 74, 76; source-of-force/gravity/contact manifest; hand anatomy and contextual prop proof |
| Flat environment readability | Empty black spotlight, flat door/window sticker, Tetris shelves, void inserts, target-shaped bokeh | Playbooks 19, 26, 74, 77; perspective/set-dressing and practical-light pixel review |
| Exposure and colour whiplash | Luma jump across cut, large brightness swing inside a shot, insert flashes, crushed night details | Playbook 77; OpenCV full scan; colour/exposure ledger and before/after boundary clips |
| Hidden rendered strobe | Mid-shot 6–24 frame insert not obvious from source review or storyboard duration | Playbooks 71–72; decode every frame; candidate segment and transition inspection |
| Near-frozen film | Promised action, opening hook or ending resolves as a nearly static image | Playbook 79; shot motion contracts, temporal ROI/full-frame diff and clip playback |
| Shot rhythm imbalance | Too many solo portraits/rapid ping-pong while climax/long shots have too few beats | Playbook 79; dialogue coverage/rhythm report and sequence playback; no blind cut quotas |
| Dialogue overlay geometry | Bubble clips top edge, tail points away after layout solver moves bubble, Bangla ligatures mis-measured | Playbook 78; final bounding-box and anchor-distance validator; mobile/native-size proof |
| Sound-design starvation | Only low-level hiss cues exist; action Foley missing; same ambience repeated; score/silence arc absent | Playbook 73; MUST_HEAR event map, audible cue coverage, actual mux listening and mix report |
| Visual regression blindness | No 1080p mouth/character/prop/UI/anomaly evidence; only source/code checklist passes | Playbook 80; mandatory proof pack and independent reviewer sign-off |


## V7 rendered-pixel and soundtrack failure modes
| Domain | Example failures | Prevention / verification |
|---|---|---|
| Rendered-output divergence | Compiles cleanly but final MP4 displays a different/fallback branch, stale assets, frame omissions or incorrect final mux | Playbooks 71–72; bind render to source commit/hash; full decode; compare MP4 evidence |
| Facial performance semantics | Angry viseme reads as happy smile; open phoneme resets crying face; toothless person gets teeth; blink hides key syllable | Playbook 75; emotion-conditioned matrix and native-scale motion samples |
| Face/material integration | Heavy black lip outline, detached double lip, white tooth bar, sticker pupils, flat cutout edge | Playbooks 75–77; mouth crop sheets, silhouette/composite review and native 1080p proof |
| Character silhouette/posture | Beard looks like clown grin, headwear looks like bandage, elder floats without legs, cast lacks sitting poses | Playbook 76; pose capability matrix and multi-angle silhouette review |
| Prop scale/recognition | Fish bigger than human, sweater becomes rectangle, insert becomes unreadable confetti, fish/hand becomes clip-art | Playbook 74; physical dimension ratio and native-size recognition evidence |
| Physical effect rendering | Liquid is a laser, container floats, hand does not hold source, object has no contact shadow | Playbook 74; force/gravity/contact-point staging and action clip |
| Rendered exposure/cut artifacts | Short strobe appears mid-shot, huge luma jump at cut, internal flash within shot, clipped white insert | Playbooks 72, 77; actual frame-by-frame scan and reviewed anomaly sheet |
| Near-static motion | Opening, ending or emotional action shot renders almost motionless despite source animation declarations | Playbooks 72, 79; shot motion contract, ROI/full-frame analysis and normal-speed clip |
| Dialogue overlay | Bubble box clips off-screen; text shaping height is wrong; collision placement moves box but tail does not follow | Playbook 78; final bounds/tail geometry validator and native-scale UI sheet |
| Foley and score coverage | Story-described action has no sound; near-silent hiss is counted as Foley; ambience repeats across all locations; no deliberate score/silence arc | Playbook 73; `mustHear` coverage ledger, mix analysis and actual listening |
| Editing rhythm | Cut density is clustered: rapid ping-pong in conversation but long visual dead zones at climax | Playbook 79; scene rhythm/coverage report and full sequence playback |
| Visual regression evidence | Only source files/contact sheets checked; no proof of motion, sound, opening/ending or actual final video | Playbook 80; complete proof pack and independent review |

## V8 — Character topology, hand craft, props, set design and directed hook

| ID | Failure mode | Prevention | Evidence gate |
|---|---|---|---|
| V8-001 | Torso/pelvis/lap split; floating seated body | Pose-specific topology and seam graph | `validate_pose_contacts.py` |
| V8-002 | Floor/chair/bench sitting all reuse one blob | Separate pose rigs with surface-specific supports | Pose sheets and contact contracts |
| V8-003 | Missing legs/feet hidden behind table | Required-part ledger plus occlusion explanation | Native full-body frames |
| V8-004 | Banana/mitten/claw hand | Five-digit semantic anatomy with palm/forearm continuity | `validate_hand_anatomy.py` |
| V8-005 | Thumb cannot oppose grip | Grip-specific anchor/contact points and prop response | Hand+prop motion proof |
| V8-006 | Inhaler/tool touches wrong place | Dynamic actor/prop anchors in common coordinate space | `validate_prop_anchors.py` |
| V8-007 | Torch beam contradicts aim/gaze | Emitter→beam target→eye-line continuity | Native crop + movement clip |
| V8-008 | Giant/tiny story prop | Physical dimensions and projection range | `validate_prop_scale.py` |
| V8-009 | Repeated shelf/item clones | Inventory IDs, variation groups and approved repetition | `validate_set_inventory.py` |
| V8-010 | Generic or culturally inaccurate set | Reference-led location bible and uncertainty labels | Research traceability + set sheet |
| V8-011 | FlipX snap turn / mirrored costume detail | Animated turn and mirror-safety review | Source scan + motion clip |
| V8-012 | Character looks away from action | Explicit gaze target per beat | Motion evidence |
| V8-013 | Opening hook is slow/static or arbitrarily overcut | Hook event map and motivated shot cadence | `validate_opening_hook.py` + full opening playback |
| V8-014 | Prop is present but described action is missing | Actor-verb-target-visible-result mapping | `validate_visual_action_proof.py` |
| V8-015 | Old audit offsets pasted blindly | Recalculate current transform and test dependencies | Change manifest + regressions |

## V8 agent rule
The supplied audit's numeric coordinates and source-line references apply only to the audited build. Never paste them into another rig without reproducing the current coordinate chain. Prefer fixing the shared rig/constraint and adding regressions over adding one-off per-shot offsets.
