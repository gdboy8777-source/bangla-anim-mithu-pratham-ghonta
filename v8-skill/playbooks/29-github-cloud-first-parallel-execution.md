# Playbook 29 — GitHub Cloud-First Parallel Execution & Local-Time Minimization

## Purpose

Make GitHub Actions the compute layer and the AI agent the orchestration layer. The objective is to save the user's local CPU/RAM/disk/time, reduce wall-clock production time through independent work, and avoid repeated local renders or downloads. This playbook expands the existing GitHub setup/control plane; it implements the user's permanent PUBLIC-repository decision, preserves the fine-grained PAT control-plane model, protects story/media in draft releases and respects all approval stops.

## 1. Capacity facts to verify

Current documented standard GitHub-hosted runner profile for a **public** repository:

- `ubuntu-latest`: 4 vCPU, 16 GB RAM, 14 GB SSD, x64.
- Standard GitHub-hosted compute for public repositories is free without a usage-minute cap.
- Standard hosted runner concurrency currently varies by plan: Free 20; Pro 40; Team 60; Enterprise 500.
- - A workflow matrix can contain at most 256 jobs; a GitHub-hosted job can execute for at most 6 hours.

These facts are changeable. Verify official GitHub documentation and record the retrieval date during setup. Confirm actual capacity with a live runner probe. The repository MUST be public under the user's permanent instruction. Still verify visibility and live runner resources; never assume a runner has 4/16 merely because a workflow was dispatched.

**User target:** default to a maximum of 20 parallel standard Linux jobs. This is a ceiling for this project, not a reservation. Twenty public 4/16 VMs theoretically represent 80 vCPU and 320 GB RAM in aggregate, but they are separate machines, not one shared 80-core computer. Work only runs simultaneously when there are at least 20 independent ready jobs, account concurrency slots are available, and GitHub capacity is available.

## 2. Security boundaries

1. The user's fine-grained PAT stays on the agent/control-plane side and is used only for the existing API/Git operations. Obtain it only through a secure credential mechanism, never ordinary chat.
2. Never pass the PAT to the runner, workflow input, repository file, cache, artifact, shell output or log.
3. Each job uses its own ephemeral, repository-scoped `GITHUB_TOKEN`, with a job-level minimum `permissions:` block. Grant `contents: write` only where that job must read/write protected draft releases; render workers that only fetch public code should be read-only.
4. `workflow_dispatch` and `repository_dispatch` can create workflow runs when invoked with `GITHUB_TOKEN`; ordinary pushes made by `GITHUB_TOKEN` do not start a new workflow run. Keep the existing external PAT dispatch path for the agent control plane.
5. This repository is permanently PUBLIC. Source, committed design assets, commit history, workflow files, logs and Actions artifacts are public to anyone with read access. Published releases and assets are public. Draft releases are visible only to repository writers; store story/audio/storyboards/previews/chunks/final films only in draft releases, and restrict write access to trusted collaborators. Do not put restricted project media in public Actions artifacts or caches.
6. Keep `pull_request`, `pull_request_target`, `issue_comment` and other untrusted-code triggers disabled for privileged production workflows unless separately threat-modelled and explicitly approved. Never execute fork-controlled code in a workflow that can access secrets, draft releases or a write-capable token. Never use `pull_request_target` to check out/build/run untrusted pull-request code.
7. Pin third-party Actions to reviewed full commit SHAs. Use minimal permissions, `persist-credentials: false` on checkout unless Git access is explicitly needed, and no shell tracing.

## 3. Local execution policy

### Forbidden by default on the local workstation

- Full `npm ci` or large dependency/browser/model installation for the project.
- Full lint/test/build/composition discovery runs.
- Full-resolution Remotion rendering, long preview batches, frame extraction or contact-sheet batches.
- FFmpeg long encodes, full-film concat/mux, bulk image conversion, ASR and forced alignment.
- Large media downloads, complete frame sequences, full intermediate films or repeated large uploads/downloads.

These tasks must be executed in GitHub Actions when the approved cloud project is available.

### Allowed locally

- Small source-code/text edits, Git commits/pushes and API control-plane operations.
- Lightweight metadata/JSON edits and short static inspections.
- Retrieve compact QA JSON, a small contact sheet, a few selected frames or a short low-resolution proxy for necessary visual review.
- Inspect runner logs only after redacting/avoiding private data.

If cloud execution is blocked, do not silently switch to a local render. Report the precise blocker and ask before any substantial local fallback. No repeated local retries to bypass a missing GitHub permission or quota.

## 4. Workload classification

| Workload | Preferred execution | Parallelism |
|---|---|---|
| `npm ci`, lint, unit/integration tests, Remotion composition listing | GitHub Actions | Matrix only across independent test dimensions |
| Audio metadata, waveform analysis, ASR/forced alignment | GitHub Actions | By independent audio segments only after timing merge is validated |
| PDF storyboard page extraction, resizing, contact sheets | GitHub Actions | Page batches / location packs |
| Character/location/prop still renders | GitHub Actions | Independent assets/scenes after design data is locked |
| Scene/shot preview and regression frames | GitHub Actions | Per scene/shot matrix |
| Final-quality Remotion render | GitHub Actions | Per scene/shot or exact frame chunks |
| Chunk QA | GitHub Actions | One QA job per chunk or small batch |
| Final concat/mux/encode | GitHub Actions | Serial assembly job after all chunks pass |
| Final full-film playback review | Human/agent review with compact proxies/contact sheets and final output | Serial final gate |

Do not parallelize tasks that share mutable source files or depend on an unapproved design. Lock the script/timing, visual bible, canonical timeline, source commit and render settings before fan-out.

## 5. Required workflow architecture

Use one orchestrated render workflow whenever practical:

```text
check / validate inputs
        ↓
prepare + lock canonical timeline/assets
        ↓
benchmark + plan_chunks
        ↓
render matrix (max-parallel: 20, fail-fast: false)
        ↓
validate every chunk and manifest
        ↓
serial assemble + mux master audio once
        ↓
full output QA + regression samples
        ↓
upload final to protected draft release
```

- Prefer matrix fan-out inside a single `render.yml` run over dozens of separately dispatched workflows.
- Generate the matrix from `render-plan.json`; do not hand-type a static list of shot ranges.
- Default `max-parallel` to 20, and lower it when current plan limit, user setting, runner health or available capacity is lower. Do not raise it above 20 unless the user explicitly asks.
- Use `fail-fast: false` so one independent chunk failure does not cancel successful chunks. The assemble job must still wait for every expected chunk to pass validation.
- Keep one active final render orchestrator per project/job. Preview and routine-check workflows must be low priority and must not starve the final render.
- Matrix maximum is 256 jobs per workflow run. Above this, create deterministic batches with a shared project queue and exact chunk manifest.
- Set explicit `timeout-minutes` per job. Split long workloads before the hosted-job 6-hour ceiling.

## 6. Remotion chunking strategy

1. Run a small final-quality benchmark on the real heaviest shots at 1920×1080. Record frame throughput, elapsed seconds, peak RAM and disk growth.
2. Choose chunk boundaries from measured cost. Roughly 10–30 minutes of runner work per chunk is a starting point, not a law; tune for shot complexity, startup overhead, memory pressure and retry cost. Do not create hundreds of tiny jobs.
3. Prefer shot/scene boundaries. Split a long composition by exact frame ranges only when rendering is deterministic and no state leaks across chunk boundaries.
4. Record immutable plan data: `job_id`, source commit SHA, composition, fps, dimensions, codec/preset, exact `startFrame`, `endFrameExclusive`, CLI inclusive range, expected frame count, chunk ID, input hashes and output asset name.
5. Keep every worker on the same commit, dependency lock, Remotion/browser version, fonts, props, colour profile and render settings.
6. Render chunks without audio by default. At assembly, validate contiguous non-overlapping ranges and exact frame totals, then mux the immutable master audio once. Never duplicate the entire audio track in every chunk.
7. Verify every output with `ffprobe`: codec, width/height, fps/timebase, duration and frame count. Confirm no missing first/last frame and inspect chunk boundaries for visual/audio discontinuities.
8. Store chunk files in the protected `work-<job_id>` draft release with a manifest. Keep asset names stable and ASCII; split uploads below the current per-file release-asset maximum.
9. Re-run only failed/missing chunks. Do not re-render successful chunks unless source commit, render settings, timeline or assets changed.

## 7. Speed techniques that should be measured

- `npm` cache keyed by OS + `package-lock.json` hash + Node version. Use `npm ci` with a warm package cache; never cache restricted project inputs. Keep the aggregate cache within the current repository cache quota and prune stale/oversized entries only when the quota is reached; do not clear a useful warm cache on every run.
- Remotion browser cache keyed by exact Remotion/browser version. Cache only the browser binaries/tooling, never profiles containing secrets.
- Optional Python/model-weight caches only for tools actually invoked and only when licensing permits. Avoid large model downloads when a lightweight tool already meets the accuracy threshold.
- Optional cache-warm job only when benchmarks show net savings. A warm-up job can become a serial bottleneck if used blindly.
- Optional pinned container image for stable heavy toolchains; build only when dependency setup is a measured bottleneck, and pull by immutable digest.
- Keep all `remotion` and `@remotion/*` versions aligned; lock all packages and pin external Action commit SHAs.
- Avoid rendering full-resolution PNG sequences for tasks that can use encoded chunks or small contact sheets. Keep temporary frame files local to each worker and delete after upload/QA.
- Avoid downloading large artifacts between jobs. Use draft release assets for restricted media per the existing public-repository data contract; pass only small manifest/IDs between jobs.
- Use preview scale 0.25/0.5 for layout review; render only final candidate shots at full quality for motion/visual QA. Never use a low-resolution preview as proof of final-quality output.
- Batch related source edits into a coherent push so the project does not start a fresh check for every tiny edit. Keep `check.yml` path filters tight, and let `workflow_dispatch` run expensive jobs only when their inputs are ready.
- Use shallow checkout (`fetch-depth: 1`) for ordinary build/render workers; fetch full history only for the job-file fallback, version comparison or another specific operation that requires it.
- Detect changed scene/component/asset IDs from the commit diff and run targeted previews/regressions for only the affected scope. Run the full regression suite before the pilot/final release, not after every small edit.
- Use idempotent job IDs and content hashes so an identical job is not dispatched twice. Reuse chunks only when source commit, timeline, assets, fonts, renderer version and render settings all match exactly.
- Start independent tasks as soon as their own dependencies are locked; do not make a location preview wait for unrelated audio alignment if it does not depend on it. Conversely, never start final chunks before the canonical timeline and visual-bible locks are complete.
- Prioritize the critical path to the user-visible deliverable. Routine lint, optional contact sheets and non-blocking experiments must not occupy all 20 slots while approved final-render chunks are waiting.
- Keep one dependency install/cache strategy per workflow family and use reusable workflows/composite actions for repeated setup. Avoid 20 different scripts performing duplicate downloads or rebuilding the same immutable preparation output.

## 8. Runner probe and capacity validation

The first step of every job must record, without exposing restricted project data or credentials:

- `nproc`;
- total/available RAM (`free -b` or equivalent);
- free disk (`df -h /`);
- OS and architecture;
- `ImageOS`/`ImageVersion` or equivalent runner image metadata;
- selected `runs-on` label and job ID.

Save a compact profile in `docs/runner-profile.json`. On the public standard Ubuntu target, expect 4 vCPU / about 16 GB / about 14 GB SSD. If not achieved, stop large fan-out, investigate the runner label/repository visibility/organization policy/current docs, and explain. Do not change visibility automatically. On every run, compare the live profile to the stored profile; runner images may update.

## 9. Monitoring, backoff and recovery

- The agent dispatches the workflow and checks status using the existing API control plane. Poll every 60–120 seconds, batch requests, and honour `Retry-After` and secondary rate limits.
- Record peak concurrent jobs actually observed, queued/running/completed counts, per-chunk duration, cache hit/miss, failure/retry counts and runner profile. Distinguish account-plan concurrency from matrix `max-parallel`; do not infer actual parallelism from YAML configuration.
- If jobs are queued, do not dispatch duplicate jobs. Check whether account-wide concurrency is occupied by other workflows or the plan cap.
- Classify failure: source/code, deterministic data, runner image, disk, timeout, API/rate limit, transient network or service outage.
- Retry transient infrastructure failures with bounded exponential backoff. Fix deterministic code/data failures before retry. Re-run only failed jobs/chunks.
- Cancel only project-owned runs and only when the current job is superseded or the user requests it. Never cancel unrelated runs or manipulate other repositories.

## 10. Cost, privacy and approval guardrails

- The repository MUST remain public. Public code, committed artwork, history, workflow definitions, logs and Actions artifacts must contain only material safe for public access. Published releases are public. Draft releases can be viewed by people with write access; keep write access tightly restricted.
- Keep restricted story, source audio, script, storyboard, dialogue cue data, preview, render chunks and final film only in draft releases. A draft release is not private from repository writers. Never move these files into the repo, issues, PRs, caches, workflow inputs/logs or Actions artifacts.
- Do not offer a private repository fallback. If public source/design code cannot be used for a particular project, stop and explain the conflict with the user's permanent public-repository decision; do not create a private repo.
- Do not enable a paid larger runner, GPU runner, extra storage, cloud VM, paid container registry or external compute without explicit user approval and a clear cost explanation.
- No automatic plan upgrades, spending-limit changes, billing toggles, repository visibility changes, collaborator changes, branch-protection changes or secret-management changes.
- Keep the user's token out of every workflow. Never claim that GitHub compute runs the AI model's reasoning; GitHub executes the code/tools in the workflow, while the AI agent continues to plan and inspect results.

## 11. Completion report

Report:
- which stages ran in GitHub and which small steps (if any) remained local;
- verified runner CPU/RAM/disk and runner label;
- requested max parallel vs actual peak simultaneous jobs;
- chunk count, completed/failed/retried counts;
- cache hits/misses and any observed queue delay;
- output QA result and final draft-release link;
- any capacity/billing/privacy limit that prevented the full target.

Do not say “20 machines were used” unless logs prove 20 distinct jobs ran simultaneously. Distinguish the maximum configured parallelism from the peak concurrency actually observed.

## Official references

Checked 2026-11-29; re-check when implementing because GitHub may change these limits:

- GitHub-hosted runner hardware: https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- Larger runners: https://docs.github.com/en/actions/reference/runners/larger-runners
- Actions limits and plan concurrency: https://docs.github.com/en/actions/reference/limits
- Billing and usage: https://docs.github.com/en/actions/concepts/billing-and-usage
- Workflow matrix and `max-parallel`: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Dependency caching and cache security: https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching
- `GITHUB_TOKEN` lifecycle and workflow-trigger behavior: https://docs.github.com/en/actions/concepts/security/github_token


## 12. Permanent public-repository contract and local-only control plane

- Public visibility is a standing user decision, not a per-project question. New project repositories are created with `private: false`; verify the API response reports `visibility: public` and `private: false`. Never flip an existing repository's visibility automatically. If an existing private repo is supplied, do not use it as this project's compute repository; create a dedicated public project repo or stop for migration direction.
- Treat every committed asset as public IP. Do not commit story text, script, narration/dialogue audio, storyboards, timing/lip-sync files, unreleased scene renders, final film, personal data or third-party assets whose licence forbids redistribution. Use only original/user-approved/licensed code and artwork in the public repo. Before first push and before each release candidate, run a secret scan (e.g. pinned Gitleaks action/CLI) plus an allowlist-based media scan; fail closed on credentials, private media extensions, unexpected large files or unapproved third-party assets.
- Draft-release media is restricted only from people without write access. Every collaborator with write access may see the draft assets; do not invite collaborators casually. Never call draft releases “private” without this qualification. Publishing a release makes it public; publish final films/assets only on explicit user instruction.
- Ordinary Actions artifacts in this public repository are public to repository readers. Use them only for non-sensitive reports and public build metadata. Never upload restricted media there, even briefly. Caches are likewise non-secret shared build state: only cache public dependencies and tool binaries.
- The local environment may handle credentials, small code diffs, metadata, dispatch, polling and compact review. All project installs/builds/tests/media operations/renders/encodes/assembly/full QA run on GitHub-hosted runners. Do not download the full output to local just to inspect it; request cloud-generated contact sheets, selected frames and short review proxies.
- The AI model's reasoning is not performed by GitHub Actions. Only deterministic project code, tests, media tools and render jobs run there unless a separately approved model API integration exists. Never imply that a PAT transfers inference to GitHub.
- Default matrix `max-parallel` is 20, `fail-fast: false`; actual concurrency is verified from job start times. If account concurrency is lower, keep at most that many; do not generate fake work to fill slots.
- For every workflow, use explicit job-level `permissions`, pin third-party Actions to reviewed full commit SHAs, set `persist-credentials: false` on checkout when subsequent Git operations do not require checkout credentials, and keep production triggers limited to trusted dispatch/push events. Do not run privileged builds on fork-controlled code.
