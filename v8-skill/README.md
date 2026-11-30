# Bangla Remotion Animation Studio — V8.0.0

**The single active V8 production skill: richly directed 2D animation, Bengali/Bangladeshi visual research, permanent public GitHub/cloud-first execution, agent failure prevention, two-wave rendered-film forensics, and anatomy/hand/prop/set/action proof.**

## Locked operating model
- **GitHub repository: PUBLIC always.** Permanent user decision; no private fallback or visibility change.
- **Local workstation: control plane only.** Secure credentials, repository/API control, task dispatch/polling, small patches and compact review outputs.
- **GitHub Actions: compute plane.** Build, ASR/forced alignment, media probe, previews, tests, full render, OpenCV scan, FFmpeg, audio QA and assembly run in cloud workers when available.
- **Parallel target:** up to 20 independent public standard Linux workers, subject to live account/repository capacity. Record observed concurrency; configured concurrency is not achieved concurrency.
- **Public content:** commits, public assets, logs and Actions artifacts may be visible publicly. Never commit PAT/secrets. Only publish story/audio/final media or external assets after explicit public-rights approval. A draft release is visible to repository writers; it is not a private vault.

## What V8 adds
V8 preserves all V3/V4/V4.1/V4.1.1/V4.2/V5/V6/V7 foundations and playbooks 08–80. V7 added playbooks 71–80 for a mandatory two-wave forensic audit:

**Wave 1 — source/data:** canonical story and narration coverage, full-duration lip-sync and rig binding, mouth anatomy, character age/identity and posture, prop/hand physics, location/fact continuity, camera/editing contracts, dialogue UI, soundscape event mapping and render assembly.

**Wave 2 — actual rendered MP4/audio:** full decode, OpenCV cut/strobe candidates, exposure jumps, within-shot luminance swings, near-static windows, shot contact sheets, native-resolution anatomy/prop/UI review, motion playback and actual soundtrack listening.

V7 added media analyzers, native-evidence generation, schemas, review templates, the two-wave protocol and rendered-film/audio regression tests. V8 adds 10 playbooks (81–90), 6 JSON Schemas, 6 starter templates, 6 contract validators and a 12-case synthetic V8 regression suite. The active V8 package contains 83 cumulative playbooks (08–90), 36 JSON Schemas and 53 JSON starter templates. Older numbered playbooks are active foundations, not separate Skills.

## Minimal active package contents
- `SKILL.md` — the single active V8.0.0 skill.
- `playbooks/08–90/` — all cumulative production playbooks, including V8 pose/hand/anchor/set/hook requirements.
- `qa/PRODUCTION_QA_CHECKLIST.md` — cumulative gates; now includes V7 source and rendered-media gates plus V8 anatomy/design/action gates.
- `qa/AGENT_FAILURE_MODE_TAXONOMY.md` — broad agent/pipeline failure prevention.
- `qa/FORENSIC_FAILURE_PATTERN_CATALOG.md` — reusable V5 forensic patterns.
- `qa/WAVE2_RENDERED_FILM_FAILURE_CATALOG.md` — generalized Wave 2 patterns #119–#152.
- `qa/TWO_WAVE_FORENSIC_PROTOCOL.md` — standard source + actual render review workflow.
- `schemas/` and `templates/` — versioned data contracts and starter manifests.
- `tools/` — V5/V6/V7/V8 analyzers, native-resolution evidence generator, contract validators and synthetic regression tests.
- `templates/visual-evidence-plan.template.json` — starter plan for mouth/character/prop/dialogue-UI native crops and optional motion clips.
- `.github/workflows/v8-skill-package-qa.yml` — read-only CI for package integrity and cumulative regressions; it does not render a user film.
- `V8.0.0_CHANGELOG.md` — current V8 release record only; optional for the agent, useful for the maintainer.
- `PACKAGE_MANIFEST.json` — file size/SHA-256 inventory, excludes its own hash.

## Installation / upgrade
1. Back up the current active V7 skill and actual project state.
2. Replace the active instruction file with this package's `SKILL.md`.
3. Keep the entire `playbooks/`, `qa/`, `schemas/`, `templates/` and `tools/` directories together at the package root. Do not copy only `SKILL.md`.
4. The one active skill is V8 `SKILL.md`. Older V4–V7 changelog files and duplicate taxonomy copies are intentionally not included. `V8.0.0_CHANGELOG.md` is a release note, not a second Skill.
5. Integrate the validators into the user's permanently public GitHub repository on a dedicated branch. Do not expose PATs or unapproved assets/media.
6. The included `.github/workflows/v8-skill-package-qa.yml` runs package/regression QA on GitHub Actions for matching pushes and pull requests. It uses read-only repository permissions, no PAT, and an isolated runner environment. For manual reproduction on a disposable GitHub runner, run:

```bash
sudo apt-get update && sudo apt-get install --yes ffmpeg
python3 -m venv /tmp/v8-qa-venv
/tmp/v8-qa-venv/bin/python -m pip install -r tools/requirements-video-audit.txt
python tools/tests/test_validators.py
python tools/tests/test_v6_validators.py
/tmp/v8-qa-venv/bin/python tools/tests/test_v7_validators.py
python tools/tests/test_v8_validators.py
/tmp/v8-qa-venv/bin/python tools/validate_schema_templates.py --root .
python tools/validate_package.py --root .
```

7. Adapt the supplied JSON templates to the real project. Replace all example IDs, hashes, paths and placeholder evidence. A valid example template is not production evidence.
8. Run Wave 1 source/data audit; fix root causes and add project-specific regression fixtures.
9. Render the candidate in GitHub Actions. Run both video and audio analysis against the exact final muxed MP4:

```bash
V8PY=/tmp/v8-qa-venv/bin/python
$V8PY tools/analyze_rendered_video.py --video dist/final.mp4 --output-dir qa/render-scan --shots docs/timeline-contract.json
$V8PY tools/analyze_rendered_audio.py --input dist/final.mp4 --output qa/render-scan/rendered-audio-analysis.json
$V8PY tools/generate_forensic_evidence.py --video dist/final.mp4 --plan docs/visual-evidence-plan.json --output-dir qa/forensic-evidence
$V8PY tools/validate_forensic_evidence_manifest.py --input qa/forensic-evidence/forensic-evidence-manifest.json --video dist/final.mp4
$V8PY tools/validate_rendered_film_analysis.py --analysis qa/render-scan/rendered-film-analysis.json --review docs/rendered-film-review.json --root .
$V8PY tools/validate_soundscape_coverage.py --input docs/soundscape-coverage.json --root .
$V8PY tools/validate_rendered_audio_analysis.py --analysis qa/render-scan/rendered-audio-analysis.json --review docs/rendered-audio-review.json --root .
$V8PY tools/validate_shot_rhythm.py --input docs/shot-rhythm.json --root .
$V8PY tools/validate_dialogue_ui_geometry.py --input docs/dialogue-ui-geometry.json --root .
$V8PY tools/validate_prop_scale.py --input docs/prop-scale.json --root .
$V8PY tools/validate_expression_visemes.py --input docs/expression-visemes.json --root .
$V8PY tools/validate_visual_proof_pack.py --input docs/visual-proof-pack.json --root .
```

10. Run V8 pose/hand/anchor/set/hook validators using the six commands in the V8 section below.
11. Independently inspect contact sheets and motion clips, listen to the actual muxed film, close defects with before/after proof and sign off the release.

## V7 tool notes (retained)
- `analyze_rendered_video.py` requires OpenCV, NumPy and Pillow. `generate_forensic_evidence.py` and `validate_forensic_evidence_manifest.py` require OpenCV and Pillow. Use the pinned `tools/requirements-video-audit.txt` in GitHub Actions. Do not run full-film analysis on the local control workstation unless explicitly authorized.
- `analyze_rendered_audio.py` and its validator require `ffmpeg` and `ffprobe`; the included GitHub workflow installs FFmpeg for synthetic tests. The analyzer uses audio-stream duration rather than silently substituting container duration, and reports A/V duration drift and audio start offset. Analyze the final muxed MP4, not only a pre-mux stem.
- `generate_forensic_evidence.py` creates original-resolution crops, per-category navigation sheets, and optional short motion clips from an explicit frame/ROI plan. `validate_forensic_evidence_manifest.py` checks every output hash, dimensions, required category and optional source-video hash. Contact-sheet thumbnails never replace native crops or actual motion playback.
- The analyzer decodes every frame, reports frame count/duration, mean-luma/clipping metrics, cut candidates, short segments, possible flash inserts, exposure jumps, within-shot luma swings, near-static windows and per-shot/optional subject-ROI metrics. It outputs contact sheets plus selected full-resolution source frames under `native_frames/`.
- `validate_rendered_film_analysis.py` reconciles metric alerts with reviewer decisions. Intentional holds, flashbacks, exposure transitions and short inserts are allowed only with a reason and evidence.
- The remaining V7 contract validators use Python standard library only except `validate_schema_templates.py`, which uses pinned `jsonschema`.
- Sound cue count has no fixed quota. Every story event marked `mustHear` needs a cue or an approved intentional-silence decision.
- Motion/luma/cut thresholds are review triggers. They must be interpreted using fps, resolution, compression, action masks, storyboard intent and independent review.

## Honest limits
This is a skill, documentation, schema, template and validation-tool upgrade. It does not automatically repair an external Remotion source project, rebuild rigs, re-author audio, run a live GitHub workflow, or certify an actual film. Static contracts cannot fully judge anatomy, emotional performance, visual storytelling or sound quality. Final approval requires the real public project, actual cloud render, full MP4 decode, pixel review, motion playback, audio listening and independent sign-off.


## V8 pose, hand, prop-anchor, set and hook contracts
Use the six new starters only after replacing sample IDs and paths with the actual project records:

```bash
python tools/validate_pose_contacts.py --input docs/pose-contact.json --root .
python tools/validate_hand_anatomy.py --input docs/hand-anatomy.json --root .
python tools/validate_prop_anchors.py --input docs/prop-anchor.json --root .
python tools/validate_set_inventory.py --input docs/set-inventory.json --root .
python tools/validate_opening_hook.py --input docs/opening-hook.json --root .
python tools/validate_visual_action_proof.py --input docs/visual-action-proof.json --root .
```

These validators check declared geometric/data contracts and evidence existence. They do not infer anatomy from pixels. Final review must inspect the exact rendered pose, hand, prop contact, set angle and opening sequence at native size and normal playback speed. Do not copy numeric coordinates from an old forensic report into a new source tree without recomputing its transform chain.
