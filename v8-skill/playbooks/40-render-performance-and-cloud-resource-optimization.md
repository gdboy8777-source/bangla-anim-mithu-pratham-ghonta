# Playbook 40 — Render Performance & Cloud Resource Optimization

## Purpose
Reduce wall-clock time and wasted runner minutes without degrading visual quality, deterministic output or frame accuracy.

## 1. Measure before optimizing
On the verified public `ubuntu-latest` runner, benchmark representative light/medium/heavy shots at intended final quality. Record frames/second, seconds/frame, peak RSS, disk growth, CPU utilization, browser startup, dependency setup time, cache hit/miss and encoded output size.

## 2. Choose the 2D implementation by evidence
- Use SVG for crisp vector shapes, layered paths and resolution-independent artwork when DOM complexity stays reasonable.
- Use Canvas for many repeated/dense 2D particles or sprites when measured faster and when deterministic drawing is tested.
- Use DOM/CSS for simple compositing/transforms and text where it performs well.
- Do not migrate technologies based on fashion. Compare actual render throughput, memory, visual fidelity and maintainability.
- Avoid expensive blur/filter stacks, huge off-screen surfaces, unnecessary per-frame geometry reconstruction and repeated path parsing. Precompute immutable data outside frame rendering.
- Use memoization/caching only for deterministic static computations; never retain mutable state across frame renders.

## 3. Quality-preserving optimization
- Use appropriate raster/vector resolution for the maximum displayed size; avoid giant source textures that exceed the scene's needs.
- Pre-render static background layers only when they remain visually consistent and do not flatten required parallax/lighting interaction.
- Cull off-screen/non-visible objects by shot bounds where safe; never cull a prop that should enter during camera movement.
- Use stable simplified variants for distant assets; switch LOD at controlled thresholds to avoid popping.
- Share immutable geometry/material data; avoid duplicating identical large objects in memory.
- Use deterministic seeds for procedural layouts; write generated assets once in the preparation job, then distribute immutable files.
- Keep Remotion and `@remotion/*` package versions aligned and pinned. Use lockfiles and `npm ci`.

## 4. Cloud resource management
- Each runner is ephemeral and currently has approximately 14 GB SSD on standard public Ubuntu; measure real free space. Split workloads that exceed safe disk headroom.
- Benchmark chunk size to balance startup/cache overhead against retry cost. Do not create many tiny jobs or a few very long jobs; keep job wall time comfortably below the 6-hour hosted-job maximum.
- Cache only non-sensitive dependencies/tooling. Never cache media/story data or outputs.
- Use one prepared immutable plan and matrix workers on the same commit, fonts, assets and renderer version. Avoid duplicate installs when a reusable workflow/container is justified by measurement.
- Keep one active final-render orchestrator; queue previews/tests below final delivery priority.
- Reuse successful chunks only when source, timeline, assets, renderer and settings hashes match exactly.

## 5. Report performance truthfully
Record baseline vs optimized throughput and render time. State if an optimization changes quality, compression, antialiasing, texture resolution or motion fidelity. Never claim faster performance without benchmark evidence.

## Required artifact
`docs/render-benchmark.json`, cloud runner profile and before/after render comparison.
