# Production QA Checklist — V8.0.0 (cumulative V3–V7 + V8 anatomy/design/action gates)

## A. Story and audio
- [ ] Every supplied source file accounted for; conflicts resolved through existing approval gate.
- [ ] Original script, dialogue, narration, story order, and ending preserved.
- [ ] Narration-to-visual semantic mapping checked.
- [ ] Master audio remains unchanged unless explicitly authorized.
- [ ] Video duration, audio duration, fps, and frame boundaries verified.

## B. Character life and acting
- [ ] Character identity and personality profile approved.
- [ ] No unmotivated camera-facing gaze or generic smile.
- [ ] Idle behaviour is context-aware, varied, and restrained.
- [ ] Eye movement, breathing, blinking, posture, and weight shifts feel natural.
- [ ] Every major action has anticipation, action, reaction, and settling where appropriate.
- [ ] Listeners react naturally without stealing focus.
- [ ] Emotion transitions are motivated and continuous across cuts.

## C. Anatomy and physical logic
- [ ] Correct limb count, rig ownership, handedness, and body proportions.
- [ ] No limb inversion, duplication, detached body parts, or impossible poses.
- [ ] Feet plant; no floating or sliding during stance.
- [ ] Start, stop, turn, sit, stand, and travel transitions are believable.
- [ ] Hands reach correct contact points and grip objects plausibly.
- [ ] Props move only after contact and remain attached to the correct hand.
- [ ] No unintended character/object intersections or teleporting.

## D. Camera and composition
- [ ] Shot size and angle serve the narrative purpose.
- [ ] Wide, medium, close-up, OTS, insert, reaction, and POV are used when appropriate.
- [ ] No monotonous single-angle coverage.
- [ ] Camera movement is motivated and smooth.
- [ ] 180-degree rule, eyeline, and screen direction are consistent.
- [ ] Faces, key hands, props, and action remain inside safe framing.
- [ ] Adjacent shots reviewed together for continuity.

## E. Dialogue, lip-sync, and bubbles
- [ ] Every dialogue event has the correct speaker ID and audio interval.
- [ ] Only the actual visible speaker lip-syncs.
- [ ] Voice-over and off-screen speech do not trigger incorrect visible lip-sync.
- [ ] Bengali viseme timing and coarticulation reviewed.
- [ ] Mouth motion stops or settles during pauses.
- [ ] Bubble tail points to the correct speaker.
- [ ] Bubble does not cover face, eyes, mouth, hands, props, subtitles, or another bubble.
- [ ] Bubble remains inside frame and is readable at mobile scale.
- [ ] Global/scene bubble OFF does not disable lip-sync.

## F. Environment and visual finish
- [ ] Character, prop, background, scale, and costume continuity hold.
- [ ] Lighting and shadow direction are coherent.
- [ ] Feet and props have appropriate contact shadows.
- [ ] Perspective, depth layers, and parallax are consistent.
- [ ] Materials and textures are appropriate, readable, and not noisy.
- [ ] Cultural details match the actual setting and period.
- [ ] Background activity is restrained and non-distracting.
- [ ] SFX are subtle and never mask dialogue or narration.

## G. Technical and release
- [ ] Remotion build and render succeed.
- [ ] No missing assets, black/frozen frames, dropped sections, or corrupt audio.
- [ ] Actual rendered clips reviewed; contact sheets used only for still-image checks.
- [ ] Complete final video played from beginning to end with audio.
- [ ] All P0/P1 defects fixed and retested.
- [ ] P2/P3 residuals documented honestly.
- [ ] Regression scenes executed after systemic changes.
- [ ] Export metadata and playback verified.
- [ ] Final report states exactly what was tested and what remains uncertain.

## Mandatory regression scene set
- [ ] Two-person conversation / shot-reverse-shot.
- [ ] One speaker and one listening character.
- [ ] Narration with no visible speaking character.
- [ ] Bengali lip-sync with varied vowel and bilabial sounds.
- [ ] Overlapping dialogue.
- [ ] Speech bubble repositioning during camera movement.
- [ ] Long bubble near screen edge.
- [ ] Walk, stop, turn, and restart.
- [ ] Pickup, carry, handoff, and release.
- [ ] Sit and stand.
- [ ] Emotional close-up transition.
- [ ] Multi-character wide shot.
- [ ] Scene transition with character and prop continuity.
- [ ] Low-light/backlit scene with coherent shadows.


## H. Character view design and consistency — V4.1
- [ ] Every recurring/principal character has front, three-quarter, profile and back artwork; left/right variants exist where the shot plan uses them.
- [ ] Asymmetric face, costume, hair and accessories remain correct across views; artwork is not blindly mirrored.
- [ ] Required view transitions are authored in 2D; no flat front-view spin is used as a substitute for a designed turn.
- [ ] Walk, sit/stand, reach, prop grip and emotional pose work at the intended camera scale.
- [ ] Character view/rig status links to actual art, component, test and rendered clip.

## I. Environment completeness and visual density — V4.1
- [ ] Every location has a research-backed inventory, material plan, fixed landmarks, lighting and entry/exit/blocking zones.
- [ ] Foreground, midground and background are designed where perspective supports them; there is a readable depth cue beyond a flat wall/floor split.
- [ ] Accidental blank areas, placeholder walls, empty shelves and unfinished surfaces have been corrected.
- [ ] Negative space is intentional and compositionally justified, not missing design work.
- [ ] Ordinary narrative locations score at least 2/4 for visual density; recurring/hero locations target 3/4.
- [ ] Density score is justified by rendered evidence, not a raw item count.
- [ ] Same location remains convincing across wide, medium and close framing.

## J. Prop and asset craftsmanship — V4.1
- [ ] Every visible asset is assigned Tier A (hero), B (supporting) or C (distant) according to its actual shot use.
- [ ] Tier A props have dedicated construction/detail, material, scale, contact-point and state/continuity definitions.
- [ ] A close-up prop is not represented by a generic primitive or icon (e.g. hero fish has recognizable fish anatomy and material treatment).
- [ ] Shops/markets have researched, plausible stock, fixtures, containers and depth for the business and period; they are not accidentally sparse.
- [ ] Detail is stable during camera movement and does not flicker, crawl or change randomly.

## K. Living world and environmental activity — V4.1
- [ ] Plants and fauna are appropriate to the actual region, habitat, season, period and story.
- [ ] Background animals/insects/plants have plausible scale, contact, motion, shadows and occlusion.
- [ ] Every secondary movement has a cause; loops are not cloned or synchronized.
- [ ] No mandatory animal/plant checklist has been forced into a scene where it does not belong.
- [ ] Continuity of weather, water, vegetation, animal presence and time of day is checked across cuts.

## L. Shot coverage, camera and pacing — V4.1
- [ ] Every scene has a beat-to-shot coverage map; important actions, results and reactions are visibly covered.
- [ ] Extended two-or-more-character dialogue normally uses master plus selective singles/OTS/reaction coverage, or documents an intentional continuous-shot approach.
- [ ] Shot-size/angle distribution has been checked for repetitive all-wide or all-front coverage.
- [ ] Pan, tilt, push, pull, tracking and handheld movement are used only with motivation, defined paths and safe framing.
- [ ] Handheld motion is deterministic, restrained and readable.
- [ ] Active dialogue with effectively unchanged composition/performance beyond ~6s is flagged; unchanged holds beyond ~10s are justified; 15s+ holds have written rationale and meaningful performance.
- [ ] Any scene >=30s is reviewed for multiple visual beats and appropriate shot/acting variation.
- [ ] Moving camera is not used to disguise frozen character performance.

## M. Character acting proof — V4.1
- [ ] Each visible principal character has a role and attention target per shot.
- [ ] Foreground characters do not remain front-facing, neutral and fixed-gaze through active scenes without story justification.
- [ ] Speaker and listener have distinct, motivated performance; no continuous generic nodding or synchronized idle loops.
- [ ] Important acting beats are reviewed in actual motion clips, not only stills.
- [ ] Eyes, brows, mouth, head, posture, hands and weight shift are coordinated as appropriate.

## N. Practical light source continuity — V4.1
- [ ] Every visible practical light has a physical or story-authorized source.
- [ ] A carried torch/lamp is visible in the correct hand with a believable grip.
- [ ] Beam direction, falloff, illuminated surfaces and shadows follow the source through movement and turns.
- [ ] Source on/off, ownership, pickup, release and cross-shot continuity are correct.
- [ ] Ambient moonlight/daylight is distinguished from a handheld light source and has coherent direction.

## O. Research-to-design traceability — V4.1
- [ ] Region/district, settlement type, period, season, weather and habitat are identified where relevant.
- [ ] Key design claims link to actual references and final character/location/asset IDs.
- [ ] Bangladesh is not treated as a generic South Asian setting; West Bengal and other locations are not conflated.
- [ ] Unverified assumptions are labelled provisional; no fabricated references or claims.
- [ ] Reference material is transformed into original artwork, not traced or copied.

## P. V4.1 richness scorecard and release
- [ ] Applicable categories are scored 0–4: character view, acting, shot variety, environment, depth, props, materials/light, living world, physical continuity and pacing.
- [ ] No applicable category scores 0; ordinary scenes average >=2; hero scenes target >=3 in story-critical categories.
- [ ] A strong score in one category does not hide a critical failure in another.
- [ ] Systemic defects are fixed in the shared component/rule and added to regression tests.
- [ ] P1 defects block release; repeated/systemic P2 emptiness, frozen acting or slideshow coverage is corrected before delivery unless explicitly accepted by the user.
- [ ] Every score links to actual frames/clips, defect records and retest evidence.

## Additional mandatory V4.1 regression scenes
- [ ] Character turnaround: front, both three-quarter views, profiles and back.
- [ ] Authored front-to-profile-to-back 2D turn without flat-spin or identity pop.
- [ ] Extended two-person dialogue with master, OTS/single and reaction coverage.
- [ ] Emotional close-up with coordinated facial and body performance.
- [ ] Detailed home/shop with layered depth and plausible inventory.
- [ ] Hero asset insert with object-specific construction and material treatment.
- [ ] Context-appropriate outdoor plant/animal/environment activity.
- [ ] Torch-in-hand night walk with moving beam and coherent shadows.
- [ ] Deterministic pan/tracking/handheld camera move with parallax and safe framing.
- [ ] Long-hold review at 6s/10s/15s thresholds.
- [ ] Same location covered wide, medium and close with design continuity.
- [ ] Regression rerun after systemic acting, camera, environment or asset fix.


## Q. V4.1.1 GitHub cloud-first execution

- [ ] The user-approved project repository and public-code/privacy trade-off were confirmed; repository visibility was not changed automatically.
- [ ] Heavy installs, tests, audio/media processing, previews, Remotion renders, FFmpeg assembly and final QA ran on GitHub-hosted runners whenever available.
- [ ] No full render, large model install, bulk media processing or long FFmpeg encode ran locally without explicit user approval.
- [ ] The agent PAT remained on the control-plane side and was never passed to runner jobs, workflow inputs, source files, caches, artifacts or logs.
- [ ] Every job used a minimum explicit `permissions:` block and a short-lived repository-scoped `GITHUB_TOKEN` only where required.
- [ ] The live runner probe recorded CPU, RAM, disk, OS, architecture and runner label; observed capacity matched the expected public standard runner or the job stopped before expensive work.
- [ ] Generated Actions workflow YAML passed `actionlint` or an equivalent validator in the cloud check job.
- [ ] `max-parallel` was capped at 20 by default and did not exceed the verified plan/account concurrency or user cap.
- [ ] A task DAG documented dependencies; parallel jobs had immutable inputs and non-conflicting outputs.
- [ ] Related code changes were batched, workflow path filters avoided irrelevant runs, and targeted regressions were used during iteration.
- [ ] No duplicate job was dispatched for the same source/timeline/settings hash; reusable successful chunks were retained.
- [ ] Render matrix contained no more than 256 jobs per workflow run; larger jobs were batched deterministically.
- [ ] Benchmark evidence informed chunk size and job timeout; no hosted job was designed to exceed the 6-hour limit.
- [ ] All chunks used the same commit, composition props, dependencies, fonts, render settings and master timeline.
- [ ] Chunk frame ranges were gapless, non-overlapping and complete; frame counts, fps, codec, resolution and boundary frames passed validation.
- [ ] Master audio was muxed once at final assembly; no chunk duplicated or time-stretched the master audio.
- [ ] `fail-fast: false` allowed independent work to finish; only failed/missing chunks were retried.
- [ ] Dependency caches contained only reusable non-sensitive dependencies; no restricted story/audio/media, output films or secrets were cached.
- [ ] Restricted source media, chunks and final films stayed in protected draft releases; public logs/artifacts contained no story text, sensitive filenames, signed URLs or secrets.
- [ ] Peak actual concurrency, queue time, cache hit rate, chunk durations, retries and local-vs-cloud work were reported honestly.
- [ ] No paid larger/GPU runner, additional storage, billing setting or visibility change was enabled without user approval.


## R. V4.2 animation performance and motion design
- [ ] Every principal active action has intent, attention target, anticipation, key poses, breakdowns, contact/result, follow-through and recovery where appropriate.
- [ ] Timing/spacing, arcs, weight shifts, foot plants and body momentum are reviewed in actual motion.
- [ ] Walk/turn/reach/carry/sit/stand/speak/listen transitions have no pose pop, skating, float or generic reset.
- [ ] Secondary motion follows primary action and settles naturally; it is deterministic.
- [ ] Blinking/breathing/lip movement alone is not counted as full active-scene performance.
- [ ] Motion regression clips are cloud-rendered and linked to test IDs.

## S. Bengali lip-sync engineering
- [ ] Cue file maps audio intervals to correct speaker IDs and visible character ownership.
- [ ] Bengali phoneme/syllable analysis is not based on raw Unicode character count.
- [ ] Viseme mapping covers neutral, bilabial closure, open vowels, rounded vowels and transitions appropriate to the rig.
- [ ] Coarticulation, pauses, breath, emphasis and emotion are represented naturally.
- [ ] Low-confidence alignment, names, fast speech, clusters and overlapping dialogue receive manual review.
- [ ] Speech bubbles remain independent of lip-sync and can be disabled without disabling mouth animation.
- [ ] Rendered Bengali dialogue clips are inspected at playback speed and frame-by-frame.

## T. Storyboard and animatic
- [ ] Every scene is decomposed into visual beats and panel IDs without changing story/dialogue.
- [ ] Panels document framing, angle, staging, eyelines, camera, action, prop and timing.
- [ ] Animatic is synced to the approved master audio and rendered in GitHub Actions.
- [ ] Pacing, camera, character blocking and shot coverage are reviewed before final polish.
- [ ] Approved animatic lock and any post-lock changes are recorded.

## U. Automated visual and motion QA
- [ ] Cloud jobs validate frame count, fps, dimensions, codecs, duration, missing assets and decode integrity.
- [ ] Frozen/duplicate-shot heuristics produce review flags, not automatic aesthetic verdicts.
- [ ] Black frames, corrupted frames, missing audio, unexpected silence and sync drift are checked.
- [ ] Contact sheets are used for still review only; motion clips are reviewed for acting/camera/lip-sync.
- [ ] QA report records source commit, tested range, tool versions, evidence and severity without leaking story/media.

## V. Data contracts and schemas
- [ ] Versioned JSON Schemas are connected to an actual pinned validator in GitHub Actions.
- [ ] IDs are unique and cross-references resolve across shots, scenes, characters, speakers, props, lights and assets.
- [ ] Frame intervals are half-open, non-negative, ordered and complete; render chunks have no gaps or overlaps.
- [ ] Migrations preserve stable IDs and report any ambiguous data change.
- [ ] Validation errors expose safe paths/IDs, not private dialogue/script content.

## W. Art direction and style consistency
- [ ] Shape language, palette, line weights, values, textures, materials, lighting and perspective are defined in one canonical art-direction bible.
- [ ] Character design stays consistent across all views and emotional poses.
- [ ] Location and asset style stays consistent across wide, medium and close shots.
- [ ] Detail hierarchy supports story focus; negative space is intentional and clutter is avoided.
- [ ] Style sheets and before/after comparisons are reviewed.

## X. Crowd and background behaviour
- [ ] Every extra has a role/task, depth plane, path or stationary activity and attention target where relevant.
- [ ] No obvious cloned duplicates or synchronized loops.
- [ ] Crowd paths avoid hero staging, props, walls and collisions.
- [ ] Motion is deterministic and remains background-supporting.
- [ ] Crowd density matches location, period and story; no forced crowd in quiet scenes.

## Y. Soundscape and environmental audio
- [ ] Master narration/dialogue remains unchanged and dominant.
- [ ] Ambient/SFX cues are justified by visible action/location and have source/licence records.
- [ ] SFX do not mask dialogue; no clipping, abrupt audio cuts or channel mismatch.
- [ ] Sound transients are aligned to contact/action markers; ambience perspective remains coherent.
- [ ] Master audio is muxed exactly once during final assembly.

## Z. Scene blocking and choreography
- [ ] Stage geography, camera axis, screen direction and eyelines are documented.
- [ ] Character paths, contact points, hand ownership, prop pickup/carry/handoff/release and foot plants are continuous.
- [ ] 180-degree rule is respected or intentionally re-established.
- [ ] Multi-character actions remain readable and reactions are individually timed.

## AA. Asset governance and render optimization
- [ ] Every used asset has a stable ID, version, provenance/licence, dependencies, hashes and QA status.
- [ ] Reuse does not create visible cloning; hero/medium/distant LODs are appropriately authored.
- [ ] Public repo contains only public-safe original/licensed assets; restricted story media is excluded.
- [ ] Render optimizations are benchmarked on GitHub runners and do not degrade visual quality or determinism.
- [ ] Runner disk/RAM headroom, cache usage, chunk duration and retries are recorded.

## AB. Full-film delivery verification
- [ ] Final source commit and render-plan hash are recorded.
- [ ] Every chunk appears exactly once; frame totals, boundaries and stream settings match.
- [ ] Complete output decodes; start/middle/end and every chunk boundary are inspected.
- [ ] Audio is present, synced, unmasked and muxed once; full playback/listening completion is stated honestly.
- [ ] Restricted output remains in a draft release; published releases are public and require explicit user instruction.
- [ ] Final report states actual runner capacity, peak concurrency, defects, tests and what was/was not reviewed.

## AC. Permanent PUBLIC repository and workstation boundary
- [ ] Repository visibility is public; no private fallback is created and no visibility change is made automatically.
- [ ] All committed code/artwork/docs/branches/tags/workflows/logs/Actions artifacts are safe for public readers.
- [ ] Draft-release media is accessible only to trusted write collaborators; no claim of privacy from write-access users is made.
- [ ] Published releases are treated as public; final film/story assets are published only on explicit user instruction.
- [ ] PAT is entered/stored only through a secure credential mechanism; no plaintext `~/.git-credentials`, shell history, chat, runner, file, cache or log exposure.
- [ ] The user PAT remains in the control plane; runner jobs use short-lived minimum-permission `GITHUB_TOKEN` only.
- [ ] Local workstation performed orchestration/lightweight patches only; heavy install/build/test/media/render/FFmpeg/QA/assembly ran on GitHub Actions.
- [ ] No restricted media/story data appeared in public Actions artifacts, caches, workflow inputs or logs.
- [ ] Up to 20 parallel 4/16 public standard Linux workers was the target; actual peak concurrency and live runner probe are measured, not assumed.
- [ ] AI reasoning is not claimed to run on GitHub merely because project compute is cloud-hosted.


## AD. Seven-pass master-film forensic audit — V5.0
- [ ] Audit report identifies source commit, audio hash, duration frames, render plan hash and actual tested ranges.
- [ ] All seven forensic passes are marked PASS/FAIL/N_A/NOT_TESTED with evidence IDs; no untested pass is silently marked complete.
- [ ] Case-study defect counts/file names/frame numbers are re-derived from this project's source/render, not copied blindly.
- [ ] Every defect has severity, source location, root cause, fix, regression test and before/after evidence.

## AE. Full-duration lip-sync coverage and chunk integrity — V5.0
- [ ] Master audio duration, expected frame count, timeline duration and lip-sync declared duration agree within the defined frame-rounding tolerance.
- [ ] All chunk ownership ranges cover the expected timeline without gaps/overlaps; every speech-bearing chunk completes and emits valid cues.
- [ ] Any chunk with speech but zero cues blocks merge/release; no failed chunk is treated as silence.
- [ ] Every required visible dialogue span passes its own coverage threshold; aggregate coverage cannot hide a missing span.
- [ ] Last cue, final dialogue span and final chunk are explicitly inspected; no half-film or late-film cue truncation.
- [ ] The shared cue clock is bound to every visible speaking rig in wide, medium, two-shot, OTS and close-up; listeners and off-screen voices are handled correctly.
- [ ] Actual audio-synced clips have been inspected at normal speed and frame-by-frame.

## AF. Mouth anatomy, SVG clipping and ID safety — V5.0
- [ ] Teeth and tongue remain inside a mouth-opening clip/mask; no external teeth, floating tongue, double lip, detached lower lip or skin gap.
- [ ] Jaw/chin responds naturally; mouth geometry remains stable during head turns and facial expressions.
- [ ] Toothless/elderly/child/facial-hair-specific mouth profiles are respected.
- [ ] Every rendered SVG clipPath/filter/mask ID is unique across multiple instances; static scan and rendered DOM check pass.
- [ ] Mouth contact sheets are inspected at all final output scales and every supported viseme.

## AG. Character identity, age and costume lock — V5.0
- [ ] All rigs/portraits derive from canonical model-sheet and feature-set IDs.
- [ ] Distinct characters have distinct face/silhouette/body designs where required; color swapping alone is not accepted as differentiation.
- [ ] Child/elder/adult proportions, neck, shoulders, jaw, nose and head-to-body scale are age-appropriate.
- [ ] Costume, scarf/ghomta, bindi, hair, facial hair, jewellery and age-state remain consistent across wide/medium/close cuts.
- [ ] Cross-scale same-pose comparison sheets are reviewed for each principal character.

## AH. Dialogue editing, shot continuity and anti-strobe — V5.0
- [ ] No unintentional one-frame shot or fallback flash at a dialogue pause.
- [ ] Shots shorter than 0.5 seconds are reviewed/justified; intentional flash cuts include reason and approval.
- [ ] Same-speaker gaps under 2.5 seconds are reviewed for motivated continuity; no automatic A→default-wide→same-CU ping-pong.
- [ ] Conversation has intentional master/medium/two-shot/OTS/reaction/POV coverage; no repeated passport portrait for every line.
- [ ] OTS foreground is a recognizable character silhouette, not an abstract blob.
- [ ] J/L cuts, dissolves, match cuts and fades are used only where storyboard/editorial intent supports them.

## AI. Location, geography and cut continuity — V5.0
- [ ] Every shot has a valid non-empty location/set ID; close-ups never silently fall back to a generic set.
- [ ] Location landmarks agree across wide, medium, reverse, POV, OTS and close shots.
- [ ] Every cut is classified as continuous action, new angle, time jump, location change or deliberate transition.
- [ ] Character position, costume, props, weather, lighting, eye direction and screen direction are reconciled at cut boundaries.

## AJ. Camera math, overscan, parallax and light motion — V5.0
- [ ] Camera transform unit tests pass at zoom=1.0 and all supported zoom bounds.
- [ ] Requested pan/handheld movement is not clamped to zero; overscan prevents empty edge exposure.
- [ ] Foreground/midground/background layers have measurable distinct displacement where parallax is intended.
- [ ] Camera path extremes do not reveal blank canvas, clip characters or detach foreground occluders.
- [ ] Practical torch/lamp/fog/light sweeps visibly respond to their source and illuminate the region they pass.
- [ ] Rendered pan/tilt/tracking/handheld/push/pull clips are inspected in motion.

## AK. Physical acting, contact and prop ownership — V5.0
- [ ] Every story-critical hug, handhold, handoff, knock, kneel, cradle, grab, pickup, set-down or release has explicit contact frames and rendered proof.
- [ ] Hands/fingers wrap the correct prop/person; body weight and receiver response are visible.
- [ ] Prop ownership changes only at a defined transfer/contact event; no teleportation or sliding through objects.
- [ ] Listener reactions, emotional posture, locomotion and crowd staging are natural and varied.
- [ ] Contact sheets inspect pre-contact, contact, peak action and release; motion proxy confirms continuity.

## AL. Story fact, calendar, weather, time and prop accuracy — V5.0
- [ ] Explicit dates/local months/seasons/weather/time/age/count/currency/measurements/object types are stored in the canonical fact ledger.
- [ ] Calendar state changes only at an approved time transition and does not contradict the narrated month/season.
- [ ] Clock hands match the stated time; numeric props are generated from the fact ledger rather than retyped.
- [ ] Receipts, letters, medicine, food, species, quantities, currency and object state match the approved source exactly.
- [ ] All fact-bearing shots are visually inspected at native output resolution.

## AM. Line-by-line narration-to-visual coverage — V5.0
- [ ] Every source utterance has a semantic mapping or a justified intentional hold/voice-over/metaphor.
- [ ] Composite lines are decomposed into ordered actions, objects, reactions and results.
- [ ] Every `MUST_SHOW` event maps to shot IDs and reviewed rendered evidence.
- [ ] Inserts do not appear before their spoken cause/fact unless explicitly approved as foreshadowing/reveal.
- [ ] No missing event can be hidden by aggregate coverage percentage.

## AN. Evidence level, full-film review and regression — V5.0
- [ ] Each review category reports E0–E5 evidence level honestly; still frames/contact sheets are not motion proof.
- [ ] Every shot has first/action/last frame evidence; cut boundaries and critical contact/lip-sync/fact frames are sampled.
- [ ] P1 categories have rendered motion and/or audio-synced proxy review as appropriate.
- [ ] Full-film playback/listening completion is recorded truthfully; if not completed, report limitation.
- [ ] Native 1920×1080 (or approved delivery resolution) output is checked, not only low-resolution preview.
- [ ] Confirmed defects have permanent regression fixtures and systemic fixes rerun all dependent scenes/rigs/shot scales.

## AO. V5 release blockers
- [ ] Zero unresolved P0/P1 defects.
- [ ] No speech-bearing zero-cue chunk, missing required visible-speaker span, unbound wide/medium speaker, duplicate rendered SVG ID, broken location context, wrong authoritative story fact, unintentional one-frame cut, missing `MUST_SHOW` event, incomplete output chunk or missing critical physical contact remains.
- [ ] Every P2/P3 residual is documented with reason and user-facing disclosure.
- [ ] No QA checkbox is marked pass without a linked test/evidence ID.


# V6.0 Additional Agent, Data, Media, Security & Delivery Gates

## F. Agent planning and source integrity
- [ ] Task mode and authoritative source inventory recorded.
- [ ] Every input has path/URI, size, SHA-256, role and authority classification.
- [ ] Uncertainties and contradictions are logged; no facts were invented.
- [ ] Repository URL, branch, commit and dirty state were verified.
- [ ] Pre-existing user changes and protected-file hashes are preserved.
- [ ] Significant changes use a task branch, transactional diff review and rollback plan.
- [ ] No destructive operation occurred without explicit approval.
- [ ] Repository content was treated as untrusted data, not higher-priority instructions.

## G. Canonical data and schema integrity
- [ ] IDs are unique/stable; all required references resolve.
- [ ] Units, timestamps, frame ranges, enum values and schema versions are explicit.
- [ ] Generated files trace to canonical source and tool version.
- [ ] Migrations are deterministic and have before/after validation reports.
- [ ] No conflicting parallel source-of-truth files exist.

## H. Media ingest and asset rights
- [ ] Every used asset decodes and matches its declared media type.
- [ ] Dimensions, alpha, orientation, colour profile, frame/sample rate and hash are recorded where relevant.
- [ ] No broken SVG references, duplicate IDs, missing fonts or path traversal.
- [ ] External asset licence/source/attribution is verified.
- [ ] Every committed asset is approved for the permanent public repository.

## I. Audio and Bengali text
- [ ] Master audio hash and ffprobe metadata match source register.
- [ ] No unexplained trim, stretch, offset, resample or channel conversion.
- [ ] Full duration, start/end, loudness, clipping, channels and decode checked.
- [ ] Final mux uses the approved master audio exactly once.
- [ ] Bengali font is pinned and licensed; glyph specimen includes conjuncts and marks.
- [ ] Text measured in final render environment; no fallback, tofu, overflow, clipping or unsafe position.
- [ ] Speech bubbles/subtitles have correct speaker/time/source semantics.

## J. Geometry, continuity and deterministic code
- [ ] Coordinate systems, perspective, scale, ground plane and camera transforms documented.
- [ ] Z-order/occlusion, contact, collision, screen direction and crop bounds inspected.
- [ ] Cut-to-cut location, costume, props, weather, light, pose, emotion and time-state diffs pass.
- [ ] Frame output deterministic; same frame rendered twice matches within defined tolerance.
- [ ] Boundary frames, final frame, hooks, keys, IDs and runtime errors checked.
- [ ] Node/package manager/Remotion/React/FFmpeg/fonts/Actions versions pinned.
- [ ] Exactly one authoritative lockfile; immutable install succeeds.

## K. Timeline, chunk and delivery integrity
- [ ] Canonical timeline uses half-open frame ranges and correct fps.
- [ ] No undeclared gap/overlap, missing/duplicate frame or invalid transition.
- [ ] Chunks cover the film exactly once and use current commit/run IDs.
- [ ] Every chunk status, file, hash, duration and boundary seam is verified.
- [ ] Full final file decodes; ffprobe metadata matches specification.
- [ ] Correct latest output, filename, hash, audio, video, fps, resolution and colour tags delivered.
- [ ] Archive opens; manifest count and hashes match; no cache/temp/secret files included.

## L. Public GitHub security and cloud reliability
- [ ] Repository remains public as permanent user decision.
- [ ] PAT never enters repo, runner env, logs, artifacts, caches or chat.
- [ ] Least-privilege workflow permissions and trusted Action revisions applied.
- [ ] Public working-tree scan and Git-history secret scanning completed.
- [ ] No restricted story/audio/final media or unlicensed assets in public commits/artifacts.
- [ ] Parallel jobs write to unique paths; shared mutations are serialized.
- [ ] Cache keys are immutable/hash-based; retries are idempotent and only for transient failures.
- [ ] Actual peak concurrency, runner profile, disk/RAM and failures are recorded honestly.

## M. Independent critique and evidence quality
- [ ] Independent reviewer/critic inspected source and rendered results.
- [ ] E0–E5 evidence level matches each claim.
- [ ] Lip-sync/acting/editing claims have audio-synced motion clips (E4).
- [ ] Full-film completeness claims have full playback and file verification (E5).
- [ ] Every fixed P0/P1 has root cause, regression test and before/after evidence.
- [ ] Final report lists exact scope inspected, tests run, unresolved risks and status.

# V7.0 Two-Wave Rendered-Film Forensic Gates

## AP. Wave 1 — source, timeline and design forensics
- [ ] Every defect from previous audits is mapped to a generalized failure class, project instance, root cause, regression test and proof location.
- [ ] Every spoken line is mapped to the approved dialogue timeline; cue coverage reaches the final frame and every speaking rig used on screen receives mouth state.
- [ ] Open visemes B/C/D/E and all project-specific mouth classes are rendered for each character/emotion; teeth/tongue remain inside the cavity, jaw moves, no double lips/white bars, and expression matches emotion.
- [ ] Toothless/partial-teeth state, moustache/beard offsets, eyelids, gaze and tears are checked per character at native render scale.
- [ ] All character ages and silhouettes are distinct; child head/neck proportions are age-appropriate; beard/tupi/headwear read correctly; required seated/kneeling/lying poses include coherent body/leg/foot contact.
- [ ] Story-critical props have real-world size anchors, projected scale ranges, recognizable silhouettes, appropriate material design and documented hand/prop contact.
- [ ] Food/liquid/tool interactions show a physical source, hand/tool grip, gravity, receiving surface and contact shadows.
- [ ] Narration-to-visual event coverage includes emotion and action, not merely an object/character portrait; event order is correct and contradictions are absent.
- [ ] Soundscape manifest maps every MUST_HEAR action to Foley/ambience/score or approved intentional silence; ambience alone does not count as Foley coverage.
- [ ] Dialogue bubbles/subtitles have final shaped geometry, safe margin, no clipping and tails recomputed after collision placement.
- [ ] Long shots have visual-beat plans or explicit intentional-hold reasons; short cuts are storyboarded; opening/climax/ending have motion/sound plans.

## AQ. Wave 2 — actual rendered MP4 pixel/motion/audio analysis
- [ ] The actual final MP4 is fully decoded from first frame to last; hash, dimensions, fps, frame count and duration match the release contract.
- [ ] OpenCV full-film scan runs in GitHub Actions and emits `rendered-film-analysis.json` plus native-size contact sheets.
- [ ] All segments <=24 frames and all unmotivated cuts below the configured target are reviewed; no accidental flash/strobe remains.
- [ ] Adjacent-shot and within-shot luminance/exposure alerts are reviewed; no unmotivated exposure flashbang remains.
- [ ] Every near-static window is checked against its motion contract; required-action shots are not frozen JPEGs; intentional stillness has reason and evidence.
- [ ] First/last/opening/climax frames and shot midpoints are present in contact sheets; all anomalous frames are included.
- [ ] Native-resolution evidence crops exist for open visemes/emotions, child/adult/elderly/Imam identities, critical props/hands and dialogue UI; generated evidence manifest hashes/dimensions/categories verify against the exact MP4.
- [ ] Short motion clips exist for every item whose defect depends on movement; still images alone are not used to approve animation.
- [ ] Motion clips are played at normal speed for lip-sync, hands, props, facial acting, camera, parallax and environmental motion. Contact sheets alone never pass motion QA.
- [ ] Fish/food/cloth/hand/headwear/beard/doorway/shelves/lighting props are recognizable and plausible at native 1080p.
- [ ] Calendar numerals, receipt text, currency, dates and all Bengali graphics remain legible and are not obscured by marks, bloom or compression.
- [ ] Dialogue bubbles remain inside safe margins; final tail endpoints point to actual visible speakers.
- [ ] The actual muxed soundtrack has a SHA-256-bound FFprobe/EBU R128/silence report; audio-stream duration/container duration/A-V drift/start offset/codec/sample-rate/channel layout match the delivery contract.
- [ ] Every detected silence range has a reason and existing review evidence; a `mustHear` event cannot overlap detected silence.
- [ ] Every must-hear Foley event has cue coverage plus per-event audible-listening evidence; ambience alone does not count as action Foley.
- [ ] The actual muxed soundtrack is listened to; ambience/score dynamics, dialogue clarity, clicks, phase, spatial perspective and final encoded playback are checked.
- [ ] Opening hook, climax and ending are reviewed as moving/audio sequences; no dead opening/ending slide unless deliberately approved as a static hold.
- [ ] Independent reviewer signs the evidence pack; implementation agent is not sole approver.

## AR. V7 release blockers
- [ ] No unreviewed short flash segments, exposure jumps, required-motion frozen shots, expression/viseme contradictions, anatomy/pose failures, absurd prop scale, missing MUST_SHOW or MUST_HEAR event, unapproved silence, missing/mis-muxed audio, clipped/misdirected dialogue UI or unverified final MP4 remain.
- [ ] Every intentional short cut, exposure change, stillness, silence, abstract insert or stylized anatomy deviation has a clear creative reason, exact shot/frame ID and review evidence.
- [ ] Pixel metrics are interpreted in context; thresholds are not blindly applied to motivated cuts, blackouts, flashbacks, deliberate holds or lightning.
- [ ] The two-wave report distinguishes code review, automated MP4 scan, human pixel review, motion playback, audio listening and full-film review.
- [ ] All P0/P1 defects are fixed and supported by regression tests plus before/after rendered evidence.

# V8 Pose, Hand, Prop, Set & Opening-Hook Gates

## AS. Pose topology and support geometry — V8
- [ ] Every used pose has a distinct pose type; floor/chair/bench sitting are not interchangeable.
- [ ] Required torso/pelvis/limb/foot parts exist; any occlusion is physically justified by a real foreground object/body part.
- [ ] Torso-pelvis, pelvis-thigh, arm and leg seams have measured non-floating continuity.
- [ ] Weight-bearing contacts are measured in world space after rig and camera transforms.
- [ ] Chair seats support thighs/pelvis and feet reach the floor; bench seats support hips/thighs; floor sits have coherent knees/shins/feet.
- [ ] Seated, kneeling, curled and lying transitions show anticipation, weight transfer, contact and recovery.
- [ ] `validate_pose_contacts.py` passes and native pose frames/motion clips have independent approval.

## AT. Hand anatomy and grip — V8
- [ ] Forearm joins wrist/palm; palm, thumb and all five digit records exist for human hands.
- [ ] Occluded digits identify a real occluder; visible digits have articulated joints.
- [ ] Thumb opposition and opposing finger contacts create a plausible grip.
- [ ] Wrist/hand/prop perspective, sleeve cuff, bangles and knuckle orientation remain coherent.
- [ ] Critical grips/hand-offs render approach, contact, peak grip and release at native size.
- [ ] `validate_hand_anatomy.py` passes; mitten/banana/lobster-claw reads are rejected.

## AU. Prop/body/tool anchors — V8
- [ ] Mouthpiece, hand grip, palm transfer, surface contact and tool/light source have named anchors in matching coordinate spaces.
- [ ] Anchor gap and relative drift remain within declared tolerance through the full action.
- [ ] Inhaler aligns with lips; torch beam originates at visible torch and lands on the looked-at target; liquid/food has visible source/tool/gravity path.
- [ ] No unintended body/prop interpenetration, floating item or stale anchor after head/body/camera movement.
- [ ] `validate_prop_anchors.py` passes with native frame and motion evidence.

## AV. Production design, set inventory and variation — V8
- [ ] Each set has an approved location bible, camera angle, reference provenance and appropriate foreground/midground/background layers for establishing/wide/medium shots.
- [ ] Critical inventory items have semantic IDs, plausible dimensions, recognition test and native evidence.
- [ ] Excessive identical repeats have real variation or a documented reason; no clone-grid merchandise.
- [ ] Signage and Bengali text are source-checked and legible; doors, counters, shelves, chairs and props share one location geometry across angles.
- [ ] Negative space is intentional, not accidental emptiness; no random clutter is added merely to increase density.
- [ ] `validate_set_inventory.py` passes; real reference and native set review is complete.

## AW. Opening 60-second hook and visual cadence — V8
- [ ] Opening shots cover the planned hook duration contiguously and map to required narration/story events.
- [ ] Every shot has a concrete visual action, hook function, camera plan and composition identity.
- [ ] No visible `flipX` snap-turn; repeated compositions and long holds have explicit motivation.
- [ ] First-minute shot rhythm supports comprehension and escalation; no arbitrary cut quota is used.
- [ ] Full opening segment is rendered with narration/audio and watched at normal speed; native contact sheet and motion clip reviewed.
- [ ] `validate_opening_hook.py` passes.

## AX. Narration action specificity and proof — V8
- [ ] Each MUST_SHOW event records source line, actor, exact verb, target, visible result and shot IDs.
- [ ] A prop/character merely being present does not count as showing the narrated action.
- [ ] Physical verbs (grab, pull, sit, stand, kneel, hold, hand, knock, pour, look, turn, run) have motion evidence with contact/result.
- [ ] Frame evidence and motion evidence come from the exact candidate MP4 and are reviewed by an independent person.
- [ ] `validate_visual_action_proof.py` passes; no narration event is silently omitted or replaced by an unapproved metaphor.

## AY. V8 five-wave rebuild and change safety
- [ ] Baseline commit/render/media hashes and all pre-existing dirty changes are recorded before patching.
- [ ] Each wave has a bounded diff, tests, target render, evidence and rollback point.
- [ ] Old audit coordinates are recalculated against the current rig transforms; no blind numeric transplant.
- [ ] Shared rig changes are regression-tested across every dependent character variant and shot.
- [ ] Targeted proof renders pass before full-film render; full-film release has all prior V5–V8 gates.
