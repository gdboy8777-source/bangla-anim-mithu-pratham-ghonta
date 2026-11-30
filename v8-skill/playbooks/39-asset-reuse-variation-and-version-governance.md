# Playbook 39 — Asset Reuse, Variation & Version Governance

## Purpose
Increase production speed through reusable assets without making the world repetitive, generic or inconsistent.

## 1. Canonical asset registry
Each asset record should include stable ID, category, version, source file/component, licence/attribution, material, scale, view availability, LOD, variants, dependencies, contact anchors, usage shots, last QA state and content hash.

## 2. Reuse rules
- Reuse canonical assets when identity should remain stable (character, house, shop fixture, recurring prop).
- Create authored variants where real-world repetition occurs (clothing colours, fish species, produce, foliage, bricks, containers, crowd wardrobe) while preserving cultural/period plausibility.
- Never silently clone one hero asset to represent several distinct objects if the camera can reveal the duplication.
- Use level-of-detail variants: hero close-up, medium, distant. Do not upscale distant-only artwork into a close-up.
- Keep silhouette/material/colour identity consistent across views and shots.

## 3. Versioning and dependencies
- Store asset versions and dependency graph. Any change to a character rig, material, prop anchor, location landmark or font identifies affected shots/tests.
- Content hashes allow safe reuse only when all dependencies (source commit, asset hashes, fonts, rig version, timing, renderer, render settings) match.
- Invalidate only affected preview/render/test jobs; run full regression for shared systemic changes.
- Do not delete/replace an asset that is referenced by a released render plan without a migration note.

## 4. Public repository licensing rule
The project repository is public. Commit only original/user-owned or redistribution-permitted assets with recorded provenance. Never commit unlicensed reference photos, copied artwork, commercial stock files, private user media or story source files. Store restricted user media in draft releases; record only non-sensitive IDs/hashes in public registries.

## Required artifact
`docs/asset-registry.json` (or existing asset inventory extended) and a dependency-aware invalidation report.
