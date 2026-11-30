# Playbook 34 — Structured Data Contracts & Schema Validation

## Purpose
Prevent silent mismatches between storyboard, shot list, timeline, character rigs, audio cues, asset registry and render matrix.

## 1. Canonical data rules
- Each entity has a stable, unique ID: project, scene, location, shot, character, prop/asset, speaker, animation clip, light source, sound cue and render chunk.
- Maintain one canonical source of truth for each data type. Do not fork `shots.json`, `timeline.json` or `asset-inventory.json` into multiple conflicting versions.
- Keep schemas versioned and stored in `schemas/`. Templates are examples; schemas are validation contracts.
- Use JSON Schema Draft 2020-12 or another explicitly pinned supported schema dialect. Validate syntax and semantic cross-references separately.
- Store time as absolute source timestamps/sample positions where possible, then derive frame intervals once. Internally use half-open `[startFrame, endFrame)`.

## 2. Required validations
- Unique IDs and valid references to existing scenes, assets, characters, speakers and shots.
- Non-negative starts, end > start, complete timeline coverage and no unintended overlaps/gaps.
- Shot frame intervals align to canonical timeline; render chunks exactly cover intended frame ranges once.
- Every visible speaking character maps to a valid audio speaker cue; off-screen/narration has no accidental visible lip-sync owner.
- Asset state/ownership/contact references point to valid props and rig anchors.
- Camera paths, environment activity and practical lights reference valid scene/location IDs.
- Licence/attribution status is known for every external asset used in final output.
- Version migrations are explicit and preserve stable IDs; never silently delete unknown fields.

## 3. Implementation
- Use a pinned validator in GitHub Actions (for example Ajv with a pinned JSON Schema draft implementation) and fail early before expensive renders.
- Separate schema errors from semantic errors. Print only IDs, JSON paths and safe diagnostics; never dump story/dialogue payloads to public logs.
- Keep backwards-compatible defaults only when the old data meaning is unambiguous. Otherwise create a migration note and request approval at the existing gate.
- Save schema version and source hash in each render plan and QA report.

## Required artifacts
`schemas/*.schema.json`, `docs/data-contracts.md`, migration notes and cloud validation workflow. A template without a connected validator is not an implemented schema system.
