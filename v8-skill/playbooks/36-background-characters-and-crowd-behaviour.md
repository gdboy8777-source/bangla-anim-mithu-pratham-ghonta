# Playbook 36 — Background Characters & Crowd Behaviour

## Purpose
Make populated places feel inhabited without stealing focus from the story.

## 1. Background role design
- Assign extras a simple readable role/task: selling, buying, carrying, waiting, sweeping, repairing, walking, talking, tending animals or moving goods.
- Each visible extra has a position, facing, path/task, attention target, activity phase and depth plane.
- Background actions must fit the location, period, weather, time and story. Do not populate a quiet/private scene with arbitrary crowds.
- Avoid duplicated silhouettes, identical face/wardrobe combinations, cloned props and synchronized loops.

## 2. Spatial behaviour
- Define walk lanes, entrances/exits, stall zones, queues and no-go regions.
- Maintain plausible distances, collision avoidance, screen direction and perspective scale.
- Extras must not walk through hero characters, props, walls or each other. Use clear occlusion order and contact points.
- Background activity supports visual rhythm: low-amplitude actions farther away; more legible but restrained tasks in midground; foreground extras only when story staging allows.

## 3. Deterministic motion
- Use authored loop variants with stable phase offsets derived from IDs or stored seeds, not frame-random values.
- Provide start/stop/turn variants where a path intersects a shot boundary.
- Reuse rigs and motion primitives, but vary clothing, shape, colour and activity without creating impossible identity changes.
- Keep background motion subtle; no constant jitter, excessive gesturing or unnecessary animal/people activity.

## Acceptance tests
Render a populated market/courtyard/road when the story calls for it. Inspect crowd flow, clipping, duplicates, loop synchronization, screen direction, hero-action readability and continuity across cuts.

## Required artifact
`docs/crowd-behaviour-plan.md` or canonical background-activity data and at least one cloud-rendered crowd regression clip where applicable.
