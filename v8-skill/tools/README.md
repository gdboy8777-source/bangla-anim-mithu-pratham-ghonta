# V5 + V6 + V7 Production Validators

The V5/V6/V7 contract validators mostly use the Python standard library and are intended to run in GitHub Actions. Exceptions: rendered-video analysis needs OpenCV/NumPy/Pillow; native evidence generation/manifest verification need OpenCV/Pillow; rendered-audio analysis needs `ffmpeg`/`ffprobe`; schema/template validation needs `jsonschema`. Validators check declared contracts and analysis evidence; they do not independently prove that the rendered film looks or sounds artistically correct.

## V5 validator contracts
See V5 README and commands for lip-sync coverage, narration/visual mapping, strobe/timeline, continuity, identity, speaker-rig binding, camera motion and SVG IDs.

## V6 validator contracts
- `validate_timeline_contract.py`: `fps`, `durationFrames`, `segments` (`id`, half-open `startFrame`, `endFrame`), optional explicitly reasoned `intentionalGaps`; overlaps require a shared approved `transitionId` and `transitionKind`.
- `validate_asset_manifest.py`: `assets` with unique `id`, safe `path`, `used`, `licenseStatus`, `repoIncluded`, `publicApproved`, optional `source`, `attribution`, `sha256`.
- `validate_audio_delivery.py`: `expected` and `probe`; `probe` is ffprobe JSON with `streams`.
- `validate_text_layout.py`: `textBlocks` with font/glyph proof, measured dimensions, safe-area, clipping and approved/rendered text SHA-256 equality.
- `validate_render_chunks.py`: `fps`, `totalFrames`, and `chunks` with exact half-open range, `status`, `outputPath`, optional `sha256` and `durationSeconds`.
- `validate_release_evidence.py`: `defects` and `claims`; P0/P1 fixes require root cause, regression test, before/after evidence; evidence paths must exist.
- `validate_dependency_lock.py`: checks `package.json`, one authoritative npm/pnpm/yarn lockfile and obvious floating direct dependency specs.
- `validate_public_repo_policy.py`: working-tree secret/path scan, optional `restrictedPathPrefixes` policy. It does not scan Git history.
- `validate_change_safety.py`: structured report for repository/commit, dirty-change preservation, task branch, diff review, tests and protected/destructive operations.

Run `python tools/tests/test_validators.py` and `python tools/tests/test_v6_validators.py`. Use actual project adapters to emit the contracts. Keep source audio/scripts and secrets out of public CI logs/artifacts.

- `validate_package.py`: verifies the V7 package manifest, file hashes, V7 video/audio forensic tools, public package-QA workflow, required files and playbook numbering.

- `validate_remotion_source_policy.py`: conservative static scan for unseeded randomness, wall-clock/timer APIs, render-time network dependencies and forbidden 3D/WebGL use. Optional exceptions require a narrow path/rule/reason allowlist.

## V7 two-wave forensic tools
- `analyze_rendered_video.py --video dist/final.mp4 --output-dir qa/render-scan --shots docs/timeline-contract.json` — OpenCV full-frame scan; writes `rendered-film-analysis.json`, contact sheets and selected full-resolution source frames under `native_frames/`. Optional pinned dependencies: `pip install -r tools/requirements-video-audit.txt`.
- `analyze_rendered_audio.py --input dist/final.mp4 --output qa/render-scan/rendered-audio-analysis.json` — ffprobe + EBU R128 + silence-detection report from the actual muxed audio.
- `generate_forensic_evidence.py --video dist/final.mp4 --plan docs/visual-evidence-plan.json --output-dir qa/forensic-evidence` — creates native-resolution ROI crops, category contact sheets and optional motion clips.
- `validate_forensic_evidence_manifest.py --input qa/forensic-evidence/forensic-evidence-manifest.json --video dist/final.mp4` — verifies source identity, crop/clip/sheet hashes, image dimensions and required categories.
- `validate_rendered_audio_analysis.py --analysis qa/render-scan/rendered-audio-analysis.json --review docs/rendered-audio-review.json --root .` — checks duration/codec/sample rate/channels/loudness targets/intentional silence and actual listening evidence.
- `validate_rendered_film_analysis.py --analysis qa/render-scan/rendered-film-analysis.json --review docs/rendered-film-review.json --root .` — requires explicit reason/evidence for short segments, exposure alerts and intentional static shots.
- `validate_soundscape_coverage.py --input docs/soundscape-coverage.json --root .` — maps each `mustHear` event to cue coverage or approved intentional silence; no fixed cue count.
- `validate_shot_rhythm.py --input docs/shot-rhythm.json --root .` — shot durations, long-shot visual beats/holds, measured motion and dialogue coverage review thresholds.
- `validate_dialogue_ui_geometry.py --input docs/dialogue-ui-geometry.json --root .` — safe area, final font measurement, bubble bounds and tail-to-mouth geometry after placement.
- `validate_prop_scale.py --input docs/prop-scale.json --root .` — scale anchors, native-1080p recognition, material and hand-contact evidence for critical props.
- `validate_expression_visemes.py --input docs/expression-visemes.json --root .` — emotion/viseme compatibility, jaw coverage and toothless-state validation.
- `validate_visual_proof_pack.py --input docs/visual-proof-pack.json --root .` — checks evidence paths/categories, source commit, render identity, defect closures and independent reviewer.

The analyzer reports candidates; it does not autonomously decide whether a cut, exposure change or stillness is artistically valid. Use `rendered-film-review.template.json` to record review dispositions. Never hide a bad result by changing a threshold or labelling it intentional without independent evidence.


## V7 audio analysis requirements
- System packages: `ffmpeg` and `ffprobe` must be installed on the runner.
- Python dependencies: install `tools/requirements-video-audit.txt` in a disposable virtual environment.
- Analyze the final muxed MP4, so the audio report SHA-256 binds to the exact video/audio deliverable.
- Review detected silence against the designed silence map; silence detection is not automatically a defect. Every required Foley event also needs a real audible-listening evidence file.
- The synthetic WAV tests prove that the tool can detect a known silence interval and that the validator rejects unapproved silence or a `mustHear` event that overlaps silence. They do not prove the quality of a production soundtrack.

## Included GitHub workflow
`.github/workflows/v7-skill-package-qa.yml` runs cumulative V5/V6/V7 regression tests, installs FFmpeg, validates JSON Schemas/templates and verifies the exact package manifest. It uses read-only permissions and does not receive a user PAT. It is package CI only; connect the actual Remotion build/render/film-audit jobs separately after project paths and manifests have been adapted.


## V8 pose, hand, prop-anchor, set and hook validators
- `validate_pose_contacts.py --input docs/pose-contact.json --root .`: validates pose-specific required body parts, anatomical seams, world-space seat/ground support contacts and native/motion evidence.
- `validate_hand_anatomy.py --input docs/hand-anatomy.json --root .`: validates wrist/forearm continuity, palm, five digit records, justified occlusion, thumb opposition, opposing grip contacts and evidence.
- `validate_prop_anchors.py --input docs/prop-anchor.json --root .`: validates actor/prop coordinate-space agreement, contact gap, relative drift, penetration and actual native/motion proof.
- `validate_set_inventory.py --input docs/set-inventory.json --root .`: validates camera view, depth layers, set evidence, reference status, story-critical item recognition/scale and anti-duplication variation.
- `validate_opening_hook.py --input docs/opening-hook.json --root .`: validates contiguous first-minute coverage, shot actions, required event coverage, snap-turn prohibition, repeated compositions and justified holds.
- `validate_visual_action_proof.py --input docs/visual-action-proof.json --root .`: validates source-line → actor/verb/target/result → shot → frame/motion evidence and independent review.

Run `python tools/tests/test_v8_validators.py`. These validators check declared contracts and evidence existence; they cannot infer visual anatomy from SVG alone or replace playback review.
