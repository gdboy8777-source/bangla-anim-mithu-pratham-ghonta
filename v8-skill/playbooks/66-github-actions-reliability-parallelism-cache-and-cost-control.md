# Playbook 66 — GitHub Actions Reliability, Parallelism, Cache & Cost Control

## Parallelize correctly
Build a dependency DAG. Parallelize independent scene analysis, asset validation, tests, previews, frame ranges and forensic passes. Serialize shared writes, timeline mutation, version bumps, assembly and release publishing. Use unique work directories and outputs per job.

## Capacity truth
The default target is up to 20 independent public standard Linux workers, subject to live account/repository limits and GitHub availability. Probe actual CPU/RAM/disk and record peak concurrent jobs. Do not claim 20 workers merely because a workflow sets `max-parallel: 20`.

## Runner efficiency
- Run cheap static validation before expensive render jobs.
- Use dependency caches keyed by OS, architecture, Node/package manager version and lockfile hash. Do not cache final mutable outputs under broad keys.
- Use immutable artifacts between jobs; pass only necessary files. Avoid uploading huge intermediates when they can be deterministically recreated more cheaply.
- Estimate disk and RAM before fan-out. Limit per-worker concurrency to avoid Chromium/FFmpeg memory pressure.
- Pre-render shared assets once and publish a hash-verified artifact; never let 20 workers independently regenerate different variants of a supposedly shared asset.
- Use incremental builds and render only affected ranges plus boundary/regression scenes; run full render for final release.

## Retries and API
- Retry only transient network/rate-limit/runner failures with exponential backoff and jitter; preserve `Retry-After` when supplied.
- Do not retry deterministic code failures, invalid input, schema errors or OOM without changing resource plan.
- Make jobs idempotent and artifact names unique by run/attempt/commit.
- Respect API rate limits; poll with backoff and summarize status rather than busy-loop.
- Cancel obsolete runs only when their outputs are not needed and cancellation is safe.
- Do not let parallel jobs mutate the same branch, lockfile, generated manifest or cache key.

## Failure policy
A local heavy-compute fallback is prohibited without explicit user approval. If cloud quota is exhausted, queue or defer through GitHub and explain the blocker. Keep the workstation as lightweight control plane only.
