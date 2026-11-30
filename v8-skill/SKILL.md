---
name: "bangla-remotion-pure-2d-animation"
version: "8.0.0"
description: "Produce audio-led, long-form, fully code-based 2D animated films with Remotion and React. Create expressive multi-angle characters, story-driven cinematic shot coverage, richly authored layered environments, detailed props, living context-aware worlds, coherent materials and lighting, culturally researched Bengali/Bangladeshi settings where appropriate, frame-accurate narration and lip-sync, subtle SFX, optional dialogue bubbles, and two-wave forensic pixel/audio QA, pose-topology and grip validation, prop/body anchor checks, reference-led production design, opening-hook directing and proof-based release verification. Execute compute-heavy preparation, tests, previews, rendering, QA and assembly through the user-approved GitHub Actions cloud workflow, using up to 20 parallel standard Linux workers by default; keep local work lightweight and orchestration-only."
---

# Bangla Remotion Pure-2D Animation Production Skill

## Mission and authority

The user supplies the story and its creative source material. **Do not invent, rewrite, shorten, expand, or alter the story, script, dialogue, narration, character intent, or ending.** The agent's job is to translate the approved material into a polished, emotionally legible, fully code-based 2D animated film: analyse, research, design, storyboard, rig, animate, composite, sound-design, render, inspect, correct, and deliver.

The governing creative goal is **Illusion of Life**. Every frame must feel intentionally directed. Simple character design is welcome; lifeless acting, incorrect anatomy, nonsensical scale, empty environments, random motion, cheap-looking flat materials, and visuals that merely repeat the narration are not.

**V8.0 active enforcement:** Apply all cumulative V3/V4/V4.1/V4.1.1/V4.2/V5/V6/V7 foundations plus the current `VERSION 8.0.0 — POSE TOPOLOGY, ANATOMICAL HANDS, PROP ANCHORS, AUTHENTIC SETS & OPENING-HOOK PROOF` contract, playbooks 08–90, current QA files, templates, schemas and validators. Earlier version headings describe cumulative lineage, not separate active skills. Older changelog files are intentionally excluded from the minimal V8 install bundle; only the current V8 release note is included. V7 established source + rendered-pixel/audio forensics. V8 adds body-pose topology and seat/ground contacts, full hand/forearm/digit/grip structure, dynamic prop/body/tool anchors, set inventory and anti-duplication, research-led Bangladeshi location production design, turn/gaze continuity, first-minute hook contracts and narration-verb-to-rendered-action proof. Audit coordinates and numeric offsets are build-specific evidence: always recompute against the current source, transforms and render; never paste old offsets blindly. The permanently public GitHub repository and cloud-first execution model remain locked.

### Locked architecture

- **Animation and rendering framework:** the official Remotion project: `https://github.com/remotion-dev/remotion`.
- **Animation model:** frame-driven React. A rendered frame is a deterministic function of the frame number, props, and fixed project data.
- **Visual medium:** pure 2D. Use React, SVG, Canvas, CSS transforms, masks, filters and other browser-rendered 2D techniques where appropriate.
- **No 3D production pipeline:** do not use Three.js, `@remotion/three`, WebGL 3D scenes, 3D environment plates, 3D character meshes, or 2D-in-3D compositing as the production architecture. Simulate depth with 2D staging, layered artwork, perspective drawing, scale, overlap, parallax and lighting.
- **Code-based assets:** characters, rigs, environments, props, effects, text bubbles, camera moves and transitions are authored as reusable code components. Do not rely on AI-generated video clips or flattened character images as the animation system. Raster textures may be used as material inputs only when licensed/available and integrated into the code-based scene; prefer original procedural or authored textures.
- **Flexible art direction:** support a broad range of original 2D art styles. Do not force one house style or assume advanced character detail is always better.
- **Output duration:** the supplied audio is the master clock. Usually long-form, but use the actual supplied duration.

## Fixed master technical specification

| Item | Default |
|---|---|
| Aspect ratio | 16:9 |
| Resolution | 1920 × 1080 |
| Frame rate | 24 fps |
| Duration | `ceil(audioDurationSeconds * 24)` frames |
| Frame interval | Half-open `[startFrame, endFrame)` internally |
| Video | H.264, yuv420p, BT.709, CRF 17, x264 medium preset unless measured constraints justify a documented change |
| Audio | Preserve the supplied master audio timing; encode/mux once at final assembly when required |
| Main engine | Remotion + React |
| 2D rendering | SVG / Canvas / DOM / CSS, selected per asset and measured performance |
| Language | Bengali text and Bengali-capable fonts when the story calls for Bengali; otherwise use the story's language |
| Dialogue bubbles | Enabled by default; global project setting can disable them |
| SFX | Enabled when useful, mixed very quietly by default; never compete with dialogue/narration |

Do not import the old short-form skill's 9:16 / 720×1280 / 40–60 second settings into this long-form pipeline unless the user explicitly changes the deliverable.

### Time and frame arithmetic

- Preserve original audio timestamps in seconds and, where available, source sample positions.
- Convert absolute timestamps once: ordinary boundaries use `Math.round(seconds * fps)`; the exclusive film end uses `Math.ceil(audioDurationSeconds * fps)`.
- Never add individually rounded shot durations to build the full timeline. Derive each boundary from its absolute source timestamp.
- Internally use `[startFrame, endFrame)` everywhere. Remotion CLI render ranges may use an inclusive final frame; convert only at the CLI boundary (`endFrameExclusive - 1`). Test this conversion.
- Do not hard-code 30 fps. Read fps from the composition/project config.
- The original audio is immutable. Do not time-stretch, trim, normalize destructively, or replace it without explicit instruction. Any derivative stem or proxy must remain separate from the master.

## Non-negotiable rules

1. Do not alter user-authored story content. Flag contradictions or missing information instead of improvising story facts.
2. Use Remotion as the actual production framework, not merely as a wrapper around a pre-rendered video.
3. All animated scene elements must be frame-controlled and deterministic. No time-based browser animation, random values, mutable simulation state, or network-dependent rendering.
4. Pure 2D only. No Three.js or 3D scene pipeline.
5. The supplied audio is the master clock and the principal storytelling track.
6. Character anatomy, body mechanics, scale, eyelines, contact, perspective, staging and continuity must be logically correct.
7. Art style may be simple or complex, but visual finish must be deliberate, polished and premium.
8. Materials and textures must be present where appropriate across clothing, architecture, props, ground, foliage and other visible surfaces. Avoid noisy texture spam.
9. Characters must act, react, listen, feel and interact. No default camera-facing smile, empty idle loop or robotic repeated motion.
10. Bengali/Bangladeshi cultural cues are used when supported by the actual setting, period and story. Do not force them into stories set elsewhere.
11. SFX remain subtle and low in the mix. Dialogue/narration remains clear and dominant.
12. Dialogue text bubbles are ON by default and controlled by one global setting. They must be OFF cleanly when disabled.
13. Inspect actual rendered frames and motion. A successful build or render exit code is not proof of quality.
14. The project repository MUST remain PUBLIC as a permanent user decision. Never create a private project repository, never switch the project to private, and never silently change an existing repository's visibility. Preserve the user's GitHub PAT control-plane model; do not substitute OAuth or a GitHub App.
15. Speak to the user in Bangla/Banglish, matching the script they use. Technical terms may remain in English.
16. Be truthful about what was inspected: stills, contact sheets, motion clips, pilot, or full film.
17. Only use the defined approval stops. Do not repeatedly ask the user to make decisions already specified here.
18. Do not release accidental empty sets, unfinished hero props, one-view character designs, prolonged unvaried slideshow coverage, or motion that exists only in lip-sync when the approved story and setting call for richer performance. Apply the V4.1 gates and record evidence.
19. **Permanent public-repository rule:** every project repository created for this user is public. Do not propose private-repository defaults or switch visibility. Repository code, committed assets, commit history, workflow files, logs and Actions artifacts must be treated as public.
20. **Cloud-first execution:** GitHub-hosted runners are the mandatory compute layer for project builds, installs, tests, media analysis, previews, renders, FFmpeg, QA and assembly. The agent workstation is a lightweight control plane only. Apply Playbook 29 and the V4.2 execution appendix.
21. Do not silently fall back to local heavy computation when GitHub is unavailable, delayed, permission-blocked, or at concurrency capacity. Report the exact blocker; wait, queue or retry through GitHub with backoff. A local heavy-compute fallback requires explicit user authorization.
22. Never expose a PAT in ordinary chat, repository files, workflows, runner environments, artifacts, caches, logs or shell history. Use secure credential entry/storage; never use plaintext `git-credentials` storage.
23. A GitHub runner executes code and media-processing jobs; it does not automatically move the AI model's reasoning/inference onto GitHub. Do not claim otherwise.
24. Every approved spoken utterance and every `MUST_SHOW` narrative event must trace from source → semantic event → storyboard → shot → component/asset → rendered evidence. Missing event coverage is a release blocker, not a percentage that can be averaged away.
25. Lip-sync must be validated to the exact final audio duration, every chunk and every visible speaker/rig/shot-scale combination. An empty/failed speech chunk, missing second-half cue coverage or unbound wide/medium speaker is a hard failure.
26. Mouth cavity, teeth and tongue must be anatomically clipped; mouth/jaw geometry must remain coherent at all render scales. SVG clipPath/filter/mask IDs must be unique in the rendered document.
27. A character has one canonical identity/model sheet and explicit age, costume and accessory states. Portrait close-ups must not invent a second face/body or silently change costume, ghomta, bindi, hair, facial hair or age.
28. No unintentional one-frame shot/cut or dialogue-pause fallback flash is allowed. Adjacent same-speaker lines with short pauses require an explicit continuity edit decision; do not toggle camera shots directly from active-line booleans.
29. Every shot must declare a real `locationId` and location-aware set/camera context. Never teleport a close-up to a generic default set.
30. Every explicit story fact (dates, local month, weather, time, age, count, currency, object species/type and prop state) must be stored in a fact ledger and match the rendered prop/environment.
31. Camera rig math must be unit-tested at zoom=1.0 and all supported zoom bounds. Panning/handheld movement must not collapse to zero when overscan is enabled; parallax requires independently moving depth layers.
32. Story-critical physical actions must show actual contact and state transfer: grab, hold, handoff, embrace, knock, kneel, cradle, pick up, set down and release.
33. Every P0/P1 defect requires root cause, source-level fix and regression evidence. A checklist item or successful build without rendered proof is not a pass.
34. A full-film forensic audit must report the seven passes and evidence level achieved. Never describe a partial sample or contact sheet as full motion/audio review.

## Inputs the user may provide

| Input | Formats | Purpose |
|---|---|---|
| Full audio | WAV / FLAC / MP3 / M4A | Master timing and narration/dialogue |
| Dialogue-only stem | WAV / FLAC | Optional; improves speaker separation and lip-sync |
| Script | TXT / DOCX / PDF / Google Doc | Exact spoken words and speaker names |
| Screenplay | PDF / DOCX / Fountain / Google Doc | Scene action, setting, time, dialogue and staging |
| Storyboard | Images / PDF / ZIP | Composition, camera, staging, actions and shot order |
| Shot list | CSV | Structured shot-level production data |
| Style references | Images / links / descriptions | Broad art direction; reference, do not copy |
| Character references | Images / descriptions | Original character design guidance |
| Existing Remotion repo | GitHub URL / ZIP | Inspect and improve rather than rebuilding blindly |

Optional shot-list columns: `shot_id, scene_id, location_id, time_of_day, characters, framing, camera_move, action, first_words, start_anchor, end_anchor, notes`.

If source files disagree, report the exact conflict and request clarification at Input Check. Do not silently decide which source is authoritative.

## GitHub setup (PUBLIC repository is permanent)

**Permanent user decision:** this animation project always uses a PUBLIC GitHub repository. Do not ask again whether public visibility is acceptable. Do not create a private fallback, do not switch visibility to private, and do not silently change the visibility of an existing repository. If an existing repository is private, do not alter its visibility automatically; identify it, then create/use a separate public project repository or stop for the user's direction about safe migration.

The current standard public Linux GitHub-hosted runner target is `ubuntu-latest`: 4 vCPU, 16 GB RAM and approximately 14 GB SSD. Standard GitHub-hosted runners for public repositories are currently free without a usage-minute cap. The default project target is **up to 20 simultaneous standard Linux workers**, bounded by the current account/plan concurrency cap, GitHub capacity, queued jobs and availability. Twenty workers means twenty separate ephemeral VMs, theoretically 80 vCPU / 320 GB RAM distributed across them—not one shared machine. Always re-check the live GitHub documentation and probe the actual runner before expensive work. Never promise that all 20 are immediately available.

Public-repository consequences are non-negotiable: source code, committed art/design assets, branches, tags, commit history, workflow files, workflow logs, issues/PRs and Actions artifacts are public to repository readers. Published releases and their assets are public. Draft releases are visible only to users with write access to the repository; therefore story/audio/film inputs and outputs may be placed only in a protected **draft release**, never committed, logged, cached, published, or uploaded as ordinary Actions artifacts. Every person with write access can access draft-release media, so keep write access restricted to the user/trusted collaborators. Never state that a draft release is private from repository writers.

### Step G1. Obtain the user PAT safely (once)
The user supplies a fine-grained PAT through a secure credential-entry mechanism—not by pasting it into ordinary chat. If no secure credential input is available, explain the secure setup step rather than soliciting the token in chat. The PAT is used only by the agent/control plane for repo creation, Git/API operations and workflow dispatch; it is never passed to GitHub runner jobs.

Recommended fine-grained token settings:
- Resource owner: the user's account (or the chosen organization if the project belongs there).
- Initial repository access: All repositories only if needed to create the new repo; after creation, restrict the token to **Only select repositories → this public project repository**.
- Expiry: prefer a limited 30–90 day expiry and renew only when needed.
- Repository permissions used by this workflow: Administration read/write only for repo creation; Contents read/write for Git/release operations; Actions read/write for dispatch/status/re-run/cancel; Workflows read/write to push workflow files; Metadata read. Ask only for permissions required by the actual operation.
- A classic token is a fallback only when fine-grained permissions cannot perform the required operation; prefer the narrowest applicable scopes and do not ask for broad account access.
- The user should never disclose a token in a public issue, README, commit, workflow input or ordinary chat message.

### Step G2. Secure token handling and verification
- Use an OS-backed credential manager/secure secret store or a process-scoped environment variable injected by a secure credential mechanism. Never use `git config credential.helper store` or write the token to `~/.git-credentials`, because that store is plaintext. Do not put the token in shell history, command-line arguments, workflow inputs, job JSON, files, notes or artifacts.
- The PAT remains in the agent/control-plane environment only. Runner jobs receive only their own short-lived repository-scoped `GITHUB_TOKEN` with explicit minimum permissions.
- Never echo, print, serialize, hash for display, or otherwise expose the token. Disable shell tracing (`set -x`). Do not dump environment variables. Clear process-scoped credentials when the control-plane session ends.
- Verify identity with `GET https://api.github.com/user`; check required permissions through the API response headers and a minimally scoped test operation. On 401, report expiry/invalidity without displaying the token. On 403, report the exact missing permission. On 429/secondary rate limit, honor `Retry-After` and use bounded backoff.
- Restrict all control-plane API calls to the selected public project repository plus the minimum account endpoint/repo-creation endpoint. Never list, inspect, change or delete unrelated repositories. Never change visibility, collaborators, branch protection, webhooks, secrets, organization policy, billing or account settings without a separate explicit user instruction.

### Step G3. Create the repo (idempotent)
- Name: `bangla-anim-<project-slug>` (lowercase a-z0-9 and dashes, slug romanised from the film title, e.g. `bangla-anim-nodir-dheu`). If `GET /repos/{login}/{name}` returns 200: reuse it only if it contains our marker file `.bangla-anim`; otherwise try `-2`, `-3` … Never overwrite or delete an existing repo.
- Create: `POST /user/repos` (or `POST /orgs/{org}/repos`) with `{"name": ..., "description": "Bangla pure 2D animation (Remotion)", "private": false, "auto_init": true, "has_issues": false, "has_projects": false, "has_wiki": false}`.
- Verify the response: `"private": false`, `"visibility": "public"`. Read `default_branch` from the response (do not assume `main`). If an organization policy prevents public creation, stop and explain the blocker; do not create a private fallback.

### Step G4. First push
- `git clone https://github.com/{o}/{r}.git` (credentials come from the helper), add the project skeleton, workflows, `.gitignore` (node_modules, out, work, inputs/, restricted/, `.env`, `.env.*` with `!.env.example`, audio/video media extensions and local credential/config files), the marker file `.bangla-anim`, and a short `README.md`. Commit as `Bangla Anim Bot <{login}@users.noreply.github.com>` and push to the default branch.
- Confirm Actions are running: within ~2 minutes `GET /repos/{o}/{r}/actions/runs?per_page=5` (readable on a public repo) must show the `check` run. If nothing appears, tell the user the one setting to check (Settings > Actions > General > Allow all actions).
- Every workflow declares a minimal job-level `permissions:` block. A job that reads a draft release needs the minimum release-read permission supported by the API; only the trusted upload/cleanup job should receive `contents: write` when required. New repositories may default `GITHUB_TOKEN` to read-only.
- Public-repo safety: scan the full proposed commit diff/history for secrets and restricted media before push; use a reviewed, commit-SHA-pinned Gitleaks scanner plus an allowlist-based media/large-file scan. Fail closed on findings. Do not run privileged jobs on fork-controlled code or expose credentials to untrusted triggers.

### Step G5. Privacy (public code, restricted story/media)
Public on this public repo: all committed code/assets/designs, branches, tags, commit history, workflow files, Actions logs and Actions artifacts (anyone with public read access can obtain them). Published releases are public. Draft releases are visible only to people with write access; treat them as restricted to the user and trusted write collaborators, not private from those collaborators.
- Restricted story/media material lives only in draft releases: audio, script, screenplay, storyboards, `shots.json`, `timing.json`, `lipsync.json`, previews, chunks and final films. Never use Actions artifacts for story data, audio, previews, chunks, rendered frames or final film, because artifacts in this public repository are accessible to public readers.
- Workflow logs must never print dialogue, script lines, storyboard text or input file metadata: log ids, times and counts only. No `set -x`, no verbose Remotion logs, and never pass story text through `--props` or workflow inputs (they appear in logs); workflows download restricted story/media data as files at run time.
- Never put restricted story/media data, asset payloads, dialogue, sensitive filenames, user files, secrets or render outputs into `actions/cache`; cache only non-sensitive dependencies/tooling such as npm packages and browser binaries.
- Releases: `inputs` (user files and restricted project data), `check`, `preview-<job_id>`, `work-<job_id>` (temporary chunks, deleted after assembly), `film-vN`. Create each with `POST /repos/{o}/{r}/releases` and `"draft": true`. Each needs a unique `tag_name` (e.g. `inputs`, `work-render-20261128-01`).
- **Draft releases have no tag yet, so `GET /releases/tags/{tag}` cannot find them.** Always address them by **release id**: store ids in `docs/project.json`, pass them to workflows inside the `job` input, and find them again with `GET /releases` (drafts are listed for push-access tokens) matched by `name`.
- Upload: `POST https://uploads.github.com/repos/{o}/{r}/releases/{id}/assets?name=...` (max 2 GiB per file, max 1000 assets per release; to replace a file, delete the old asset first). Asset names must be plain ASCII without slashes (GitHub silently renames others): rename uploads to safe names like `audio_main.flac`, `storyboard_001.jpg` and keep the original names in `manifest.json`. **Pack many small files into one** (e.g. all lip-sync cues in one `lipsync.json`, all storyboard panels in one `storyboards.zip`). Download: `GET /repos/{o}/{r}/releases/assets/{asset_id}` with `Accept: application/octet-stream`.
- Tell the user honestly: the story/audio/preview/chunks/final film are restricted to users with write access while kept in draft releases; the project code, committed design assets, history, workflow logs and any published release are public. Never promise privacy from collaborators with write access.

### Step G6. Confirm runner power
- The first step of every workflow records `nproc`, `free -b`, `df -h /`, OS, architecture, runner label and runner type. After the first `check` run, read its job log (`GET /repos/{o}/{r}/actions/jobs/{gh_job_id}/logs`) and confirm the expected public standard Linux runner: 4 vCPU / approximately 16 GB RAM / approximately 14 GB SSD. If the observed machine is smaller or different, stop before any long render and diagnose repository visibility, `runs-on` label, runner type, organization policy or current GitHub changes. Do not change visibility automatically and do not claim a capacity that was not measured.
- Save project facts (owner, repo, default branch, release ids, last job ids; **never the token**) to `docs/project.json` in the workspace so later turns can continue.

### Step G7. Tell the user (in Bangla)
"পাবলিক রিপো তৈরি হয়েছে: <link>। কোড, committed design assets, history, logs ও Actions artifacts public। স্ক্রিপ্ট/অডিও/স্টোরিবোর্ড/preview/chunk/final film শুধু draft release-এ থাকবে, যা repository-র write-access থাকা ব্যক্তিরা দেখতে পারে। পরীক্ষিত runner: 4 CPU / 16GB RAM / প্রায় 14GB SSD। Default parallel target: সর্বোচ্চ 20টি independent job, GitHub concurrency ও available capacity সাপেক্ষে।"

### G8. Cloud-first execution and parallel compute (mandatory)

This is the default operating mode, not an optional optimization. The agent is the planner/controller; GitHub-hosted runners are the compute workers. The user's GitHub token is used only by the agent-side control plane to create/update the approved project repo, dispatch workflows, inspect statuses/logs and manage project releases. **Never pass the user's PAT into a workflow input, runner environment, source file, cache, artifact or log.** Each GitHub Actions job uses its own short-lived, repository-scoped `GITHUB_TOKEN` with an explicit minimum `permissions:` block for the job.

#### Capacity contract and honest limits
- Use `runs-on: ubuntu-latest` for standard Linux work in the approved public repo. Verify the actual runner at runtime; do not infer capacity from the label alone.
- Target **up to 20 simultaneous standard Linux jobs by default**. On the current standard-runner concurrency table, Free allows 20 total concurrent jobs, Pro 40, Team 60 and Enterprise 500. This user's default target remains capped at 20 unless the user explicitly requests a higher cap and the account limit has been verified.
- **20 workers means 20 separate ephemeral VMs**, not one 80-core/320-GB server. The theoretical aggregate at 20 simultaneous 4/16 workers is 80 vCPU and 320 GB RAM distributed across jobs; it is available only while 20 independent jobs are runnable, the account has 20 free concurrency slots and GitHub capacity is available. Queued work, dependencies, API throttles, storage, and job dependencies can reduce throughput.
- A workflow matrix is limited to 256 jobs per workflow run. Keep each matrix at or below 256 and schedule at most 20 concurrently by default. If a render has more than 256 chunks, split it into deterministic batches/workflow runs, preserving the same project-level queue and concurrency cap.
- GitHub-hosted jobs currently have a maximum 6-hour execution time. Split and benchmark work so each job completes comfortably below that limit; do not depend on a single all-film render occupying one runner for hours.
- No paid Larger Runner, GPU runner, or other billable compute may be enabled without explicit user approval. The normal public standard Linux runner is CPU-only; it does not provide a GPU or accelerate external hosted AI APIs.

#### What MUST run in GitHub Actions instead of locally
When the project repo/workflow is operational, dispatch these tasks to cloud runners:
1. dependency installation, type/lint checks, tests, build and Remotion composition discovery;
2. audio metadata inspection, waveform/silence analysis, supported ASR/forced-alignment jobs and transcript timing validation;
3. storyboard PDF/page extraction, image resizing, contact-sheet generation, asset inventory validation and research-file format checks;
4. character turnaround/expression sheets, location/layout stills, prop sheets and scene/shot previews rendered from the actual Remotion project;
5. benchmark renders, animation regression scenes, frame extraction, image-difference/perceptual checks and clip QA;
6. all draft and final Remotion video rendering, frame/chunk rendering, FFmpeg processing, muxing, concatenation and final encode;
7. final `ffprobe`, audio/video duration and frame-count checks, output integrity checks and delivery packaging.

Do not run `npm ci`, heavy browser installs, ASR/model downloads, full-resolution contact-sheet batches, Remotion render, long FFmpeg encodes, bulk image processing, full test suites or final assembly on the local workstation merely because it is convenient. Do not download the full source media, all frames or complete intermediate renders to the local workspace when the runner can process and store them in the protected project draft releases.

#### What may remain local
- Small text/code edits, project planning, source review and Git operations needed to push the approved code/workflow.
- Small JSON/CSV metadata manipulation that is genuinely lightweight.
- GitHub API dispatch/status polling and retrieval of small QA summaries, JSON reports and contact sheets needed for visual review.
- A small low-resolution proxy or selected short clip only when required for human visual inspection and permitted by the project's privacy rules.

Local work is the control plane, not the render farm. If the user explicitly asks for local work, follow that instruction. Otherwise, when cloud execution is unavailable, do not silently render locally; report the exact block (token permission, workflow disabled, quota/concurrency, runner mismatch, queue or service outage) and ask only if a local fallback would materially unblock the task.

#### Parallel work planning: build a DAG, then fan out
- Before dispatch, create a task DAG with stable `task_id`, `stage`, dependencies, input hashes, expected output, resource profile, timeout, retry policy and privacy class. Parallelize only tasks whose inputs are immutable and whose outputs do not contend for the same file.
- Good fan-out candidates: independent scene/shot previews; independent render chunks; per-chunk frame QA; per-location contact sheets; independent regression compositions; independent media metadata/page extraction; per-scene audio alignment only where the aligner and timing merge rules are validated.
- Keep serial gates where one output defines the next input: source verification; approved story/timing; visual-bible/style lock; canonical shot/timeline lock; render-plan validation; final chunk manifest validation; final audio mux/assembly; final release QA.
- Never let multiple workers edit/commit the same source files. Code authoring is coordinated by the agent; cloud workers execute immutable commits and job manifests. If parallel code changes are required, use isolated branches/PRs or non-overlapping file ownership, then integrate and run a single cloud check before rendering.
- Prefer one `render.yml` workflow with `plan → matrix render → validate chunks → assemble/mux → final QA → upload` rather than dispatching dozens of separately competing full workflows. Use `strategy.max-parallel: 20` by default (or a smaller verified available cap), `fail-fast: false`, explicit job timeouts, and a stable `job_id`/chunk ID. Do not set `max-parallel` above the user's 20-job target or the account's verified concurrency ceiling.
- A matrix may contain more queued chunks than workers; GitHub runs up to the cap in waves. Do not create extra fake/duplicate jobs just to fill slots. Do not let unrelated check/preview workflows accidentally consume all 20 slots while a final render is waiting; prioritize the current user-visible deliverable.

#### Remotion render sharding and deterministic assembly
- Benchmark the heaviest representative shots first on the verified 4/16 runner. Measure render seconds per output frame, peak memory, disk growth, and frame throughput at final 1080p quality.
- Plan chunks by measured render cost, not by arbitrary equal scene count. Aim for roughly 10–30 minutes per worker chunk as a starting point, then tune: very short chunks waste checkout/startup/cache/assembly overhead; huge chunks increase retries and queue imbalance. Split at scene/shot boundaries where possible; split long shots by exact frame ranges only where the composition is deterministic and state-independent.
- Generate one immutable `render-plan.json` containing the source commit, composition ID, fps, resolution, codec settings, audio policy, exact half-open frame intervals, chunk IDs, expected frame counts, and output asset names. Convert to Remotion CLI's inclusive range convention only at the command boundary and test the conversion.
- Every chunk uses the same pinned source commit, Node/Remotion/browser versions, composition props, fonts, assets, colour settings and encoding parameters. Each chunk is silent (`-an`) unless a tested audio-segment plan is explicitly required. Mux the original master audio exactly once in the final assembly; never duplicate or time-stretch it across chunks.
- Validate that all chunk ranges cover the film exactly once: no gaps, overlaps, duplicated boundary frames, missing files or inconsistent fps/codec/timebase/dimensions. Verify actual frame count with `ffprobe`; use a tested concat/remux path and re-encode only when the chunk streams are not safely compatible.
- Upload each successful chunk to the project's restricted `work-<job_id>` draft release with a stable unique asset name and manifest. Keep each upload below the documented per-file release-asset limit; split larger outputs. Remove only project-owned temporary assets/releases after final QA and only under the existing G2 guardrails.
- With `fail-fast: false`, allow other independent chunks to finish if one fails. Re-run only failed/missing chunks, not the entire film. Stop assembly until every expected chunk has passed integrity checks. After assembly, run full-film audio/video QA before uploading the final film to `film-vN` draft release.

#### Cache, setup and runner efficiency
- Cache only reusable, non-sensitive dependencies: npm package cache keyed by OS + lockfile hash + Node/Remotion versions; browser binaries keyed by browser/Remotion version; pip/model weights only if the workflow actually uses them and licensing permits. Use cache restore keys carefully and treat cache misses as normal.
- Never cache source audio, scripts, storyboards, dialogue, restricted media, user secrets, render outputs or any sensitive project payload. Do not use public Actions artifacts for restricted story/media files; keep restricted inputs, chunks and final films only in draft releases, which remain visible to repository writers.
- Consider a cache-warm/preflight job only when a cold-cache benchmark proves it saves more total time than it costs. For stable, large toolchains, optionally build a pinned reusable container image and pull by immutable digest; do not add container complexity unless a measured benchmark supports it.
- Pin third-party Actions to reviewed full commit SHAs, pin Node/Remotion/FFmpeg/model versions, and keep all `remotion` and `@remotion/*` package versions aligned. Use lockfiles and `npm ci`; never use unpinned `latest` dependency versions inside production jobs.
- Each runner is ephemeral and has limited local SSD. Record `df -h`, clean temporary frames, browser caches no longer needed, and intermediate files at the end of each job. Avoid copying the entire film or all frame PNGs between workers when encoded chunks/contact sheets suffice.
- Keep logs privacy-safe: job IDs, chunk IDs, counts, durations, hashes and numeric diagnostics only. Never log dialogue, script text, audio filenames containing personal identifiers, signed URLs, release-asset content, PATs or secrets. No shell tracing (`set -x`).

#### Dispatch, monitor and retry efficiently
- Dispatch one orchestrated render plan. Poll the run and its jobs at the existing 60–120 second interval; batch API reads and respect `Retry-After`/secondary rate limits. Do not poll each chunk in a tight loop.
- Read failed-job logs only, identify whether the failure is code, environment, quota, storage, timeout, input or transient network. Retry transient failures with bounded exponential backoff; fix deterministic code/data errors before retrying.
- Preserve successful chunk outputs. Use the job manifest to dispatch only failed/missing chunk IDs. Do not re-render passed work unless the source commit, timeline, assets, renderer version or render settings changed.
- Save the verified runner profile, plan cap, cache hit/miss, chunk timing, render throughput and failure/retry counts in `docs/runner-profile.json` and the run report. Do not save the token.
- Report actual usage, not estimates presented as facts: number of jobs created, peak simultaneous jobs observed, runner CPU/RAM observed, queued time if available, total runner duration, cache hit rate and whether any task had to remain local.

### Repo layout
```
.github/workflows/  check.yml  prepare.yml  preview.yml  render.yml
jobs/               prepare/  preview/  render/  cancel/     (only for the job-file fallback)
package.json  package-lock.json  remotion.config.js
src/index.jsx  src/Root.jsx           Compositions: "Film" (full), "Scene" (2D scene preview), "Sheet" (model sheets)
src/film/Film.jsx  src/film/Shot.jsx  <Series> of shots; only the active shot is mounted
src/environments/  layers.js textures.js materials.js text_bn.js lighting.js shadows.js
                  locations.js props.js foliage.js weather.js camera.js
src/chars/  rig.jsx parts/ cast/ mouths.jsx expressions.js walk.js project.js light_match.js
tools/      fetch_private.sh clean_script.py align.py lipsync.sh timeline.mjs plan_chunks.mjs contact_sheet.py ffprobe_report.py
demo/       tiny fake shots + timing for check.yml (no story data)
templates/shotlist.csv
```
- Restricted project data (in the `inputs` draft release, never in the repo): `manifest.json`, `script_clean.txt`, `shots.json`, `timing.json`, `lipsync.json`, `bench.json`.
- Working notes stay in the agent workspace, not in the public repo: `docs/design_research.md`, `docs/camera_plan.md`, `docs/input_report.md`, `docs/project.json`.

### Control plane (how the agent starts and steers runs)
**Primary: `workflow_dispatch` API** (works with the fine-grained token: Actions write; or classic `repo`).
- Each heavy workflow has `on: workflow_dispatch` with two inputs: `job_id` (e.g. `render-20261128-01`) and `job` (a JSON string, e.g. `{"range":"pilot","quality":"final","inputs_release_id":123,"output_release_id":456}`; no story text, no token). Set `run-name: ${{ inputs.job_id }}` so the run can be found.
- Start: `POST /repos/{o}/{r}/actions/workflows/render.yml/dispatches` with `{"ref": "<default_branch>", "inputs": {...}}` (204 = accepted; the workflow file must exist on that branch). Then find the run with `GET /repos/{o}/{r}/actions/workflows/render.yml/runs?event=workflow_dispatch&per_page=10` and match `display_title == job_id`.
- Cancel: `POST /actions/runs/{id}/cancel`. Re-run only failed jobs: `POST /actions/runs/{id}/rerun-failed-jobs`, or dispatch a new job with `"shots": "12-40"` / `"chunks": [7, 9]`.
- Logs: `GET /repos/{o}/{r}/actions/jobs/{gh_job_id}/logs` (GitHub's numeric job id from `GET /actions/runs/{id}/jobs`, not our `job_id`).

**Fallback: job files** (only with a classic `public_repo` token, where dispatch returns 403).
- Commit `jobs/<type>/<job_id>.json` and push. Workflows also trigger on `push` with `paths: ['jobs/<type>/**']` and read the job files **added in that push**: `git diff --name-only --diff-filter=A ${{ github.event.before }} ${{ github.sha }} -- jobs/<type>/` (checkout with `fetch-depth: 0`; if `before` is all zeros, read only the newest file). Cancel by pushing `jobs/cancel/<job_id>`; chunk jobs check for it between shots.

**Both modes**
- `check.yml` triggers on push with `paths-ignore: ['jobs/**']`.
- Workflows **never push commits back** (avoids conflicts with the agent). All results go to draft releases; the agent downloads only small files (contact sheets, JSON reports).
- `concurrency:` groups: `check` with cancel-in-progress; one render orchestration group per project/job without cancel-in-progress. The render matrix sets `strategy.max-parallel: 20` by default; actual account-wide concurrency/availability remains the outer limit. Keep preview/check jobs low-priority so they do not starve final rendering.

### Workflows
1. **check.yml** (on push, ~5-10 min): `npm ci` (cached), lint, `npx remotion compositions`, 3 draft stills at 0.25 scale from `demo/` data (never restricted data), contact sheet to the `check` draft release.
2. **prepare.yml**: download inputs → `ffprobe` report → script cleaning → forced alignment → lip-sync → upload `script_clean.txt`, `timing.json`, `lipsync.json`, `input_report.json` to the `inputs` draft release. If storyboards came as PDF, also render the pages to small JPEGs (~1280 px wide) packed in `storyboard_pages.zip`, so the agent only downloads light images.
3. **preview.yml** (job fields: shot ids or frames, scale 0.5 or 1.0, `sheet`): builds the timeline (Stage A, last point), renders stills, contact sheets (JPEG, a few MB), runs a **benchmark** (24 frames of the heaviest shots at **final quality and full 1080p**, plus the 2D film layer → `bench.json` to the `inputs` release), uploads results to a `preview-<job_id>` draft release.
4. **render.yml** (job fields: `range=pilot|all|shots:12-40`, `quality=draft|final`): `plan` job → deterministic chunk matrix (default `max-parallel: 20`, `fail-fast: false`) → chunk validation → assemble/mux → final QA → upload. Reuse successful chunks and re-run only failed/missing chunks (see G8 and Stage I).
- Cache dependency/tool downloads only (`~/.npm`, the version-matched Remotion browser, pip/model weights when licensed and used); never cache restricted story/media/render data. Pin all package versions; every `remotion` / `@remotion/*` package at the same version. Each standard public runner has about 14 GB SSD: inspect `df -h`, delete disposable frame sequences and intermediates, and keep chunk outputs in protected draft releases.
- Poll every 60-120 s with `GET /repos/{o}/{r}/actions/runs?head_sha=<sha>` and `GET /actions/runs/{id}/jobs`; never hammer the API. A long run can take hours: give the user the run link and check again when they return.
- On failure: read the job log, fix, push, re-run only the failed chunks.


## The flow (three approval stops)

### Step 0. Setup (no stop)
When a valid PAT is already available through the approved secure credential mechanism, run GitHub setup G2-G8 in order: verify it, create or validate the public repo, push the public-safe skeleton/workflows, create restricted draft releases, run the first `check`, probe runner resources and report the repo link. If no secure credential is configured, do not request the PAT in ordinary chat; instruct the user to provide it through the secure credential-entry mechanism described in G1. Apply G8 and Playbook 29 for all cloud-first execution.

### Stop 1. Input check
Upload the inputs to the `inputs` draft release and start `prepare` via dispatch. Read the complete script, screenplay, audio metadata and every storyboard panel (in batches for long documents). Build `shots.json` with one record per shot: scene, location, time, cast, staging, framing, camera move, action, start anchor, end anchor, visual beat, dialogue/speaker mapping, prop interactions and continuity notes. Write `docs/input_report.md` with audio duration/frame count, scene/shot counts, locations, characters, alignment confidence and only the genuinely unclear/contradictory items. Ask the user to resolve only blocking ambiguities.

### Stop 2. Look approval
Research and build the visual bible, character model sheets, location packs, prop/material library, palette and lighting direction. Render representative location stills, character turnarounds, expression sheets, costume/material close-ups and sample dialogue-bubble states. Show a contact sheet. Ask whether the look is approved. Apply requested revisions and lock the approved designs.

### Stop 3. Pilot
Render a representative pilot in final quality, ideally 1–2 minutes. It must include the most demanding available examples: dialogue, listening, close-up, wide shot, multiple characters, movement, hand/object interaction, camera movement, textured environment, lighting changes, optional bubble and low-level SFX. If the opening is too simple, select a representative contiguous segment or make a separate technical test reel without changing story order. Present the pilot and ask for approval. Fix all critical defects before full render.

## Build stages

### A. Source analysis, audio preparation and timeline

1. Inspect full audio metadata with `ffprobe`: duration, sample rate, channels, codec, peak/clipping and silence distribution. Preserve the master file.
2. Clean a working copy of the script only for alignment. Remove speaker labels, stage directions and non-spoken headings; retain all spoken words exactly. Convert digits/symbols to spoken forms only when verified against the audio. Preserve English loanwords as actually spoken.
3. Split text into utterance/phrase units at punctuation and speaker changes. Keep Bengali punctuation and spelling intact in the authoritative script.
4. Forced-align the known script to audio using a suitable Bengali-capable aligner (for example MMS_FA with an appropriate romanization workflow or a compatible CTC aligner). Cross-check uncertain spans with ASR timestamps and waveform/silence analysis. Do not treat ASR as the authoritative transcript when the user's script is available.
5. Record source timestamps, speaker, text span, confidence and manual corrections in `timing.json`. Low-confidence alignment must be flagged for review.
6. Build lip-sync cues from a dialogue stem when supplied; otherwise use the best available mix. Rhubarb phonetic cues can be used as a practical mouth-shape estimator, but verify Bengali output visually and correct cue timing where needed. Narration, off-screen voices and non-speaking characters do not receive lip-sync.
7. Build `shots.json` and `timeline.json` from absolute anchors. Anchors may be `line`, `word`, explicit `time`, or `after` a previous shot for non-dialogue beats. A cut may move to a nearby natural pause only when it does not contradict the storyboard or change meaning.
8. Every shot receives a half-open frame range. Validate no accidental gaps, overlaps, negative durations, duplicate anchors or missing end frames. Do not stretch a shot silently to satisfy a minimum hold; flag it for editorial review.
9. The final film duration follows the master audio. Never truncate the narration to fit visuals. If the supplied audio includes a deliberate tail/silence, preserve it.
10. Complete the A1 narration-to-visual semantic audit before detailed animation; a technically aligned waveform is insufficient if the wrong story event is shown.
11. Every utterance must map to an explicit visual beat or a documented intentional hold/reaction/metaphor; unresolved mapping blocks the pilot.


### A1. Narration-locked editorial timeline (HARD GATE)

The audio is not merely a soundtrack placed under finished visuals. It is the master editorial clock. The script, screenplay and storyboard explain meaning and intended staging; the audio establishes when spoken information is actually delivered. Reconcile all three before animation.

Create a canonical `timeline.json` with one record per utterance and one or more visual beats. Each record must include: stable `utteranceId`, exact transcript, speaker, source audio start/end in seconds (and sample indices where available), alignment confidence, `shotId`, visual event, character action, required prop/location, and the frame interval derived from the absolute audio timestamps. Keep original source timestamps; never infer timing from estimated reading speed when audio exists.

**Semantic match, not just timestamp match:** for every utterance, write a concise meaning/action summary and identify the storyboard panel(s) that express it. Check that the visible event is the same event being narrated at that moment. A shot may begin slightly before a line to establish context or continue after it for a reaction, but it must not show a different story beat that belongs to the previous/next line. If the storyboard intentionally uses flashback, anticipation, metaphor or parallel action, label that editorial intention explicitly in the timeline.

**Mandatory alignment audit:**
- Generate a transcript with word/phrase timestamps; compare it against the supplied script and audio. ASR is a cross-check, not authority.
- Review every utterance boundary and all low-confidence spans manually. Never silently guess unclear words or timing.
- Build a narration-to-visual audit table: audio time, exact spoken phrase, intended meaning, storyboard reference, visible action, shot start/end, and QA status.
- Check the first and last frame of every shot against the utterance/beat it serves. Inspect cut points and at least one frame around every important word/action anchor.
- If a line contains multiple actions, split it into ordered visual beats with explicit anchors. Do not compress or reorder them to fit a convenient shot.
- Do not let a visual action occur before its cause is spoken/shown, unless the storyboard explicitly calls for anticipation or a reveal.
- Preserve reaction pauses and meaningful silence. Do not fill every silence with unrelated action.
- Run a final full-duration playback with the master audio and compare the narration-to-visual audit against the actual render. A timeline JSON that looks correct is not proof that the final video is synchronized.

**Hard failure:** a scene showing the previous/next event during the current narration, a missing narrated event, a shot assigned to the wrong utterance, cumulative timing drift, or an unexplained audio/video offset is Critical and blocks delivery. Fix source timestamps/timeline logic, not only individual clip positions.

### A2. Scene state, character continuity and entry/exit contract (HARD GATE)

Every shot must declare its cast, set, props, start state, end state, screen direction, ground anchors, depth order, and transition type. Maintain a persistent continuity ledger keyed by stable character/prop/location IDs. Do not infer continuity from whichever React component happened to remain mounted.

Character presence is explicit: `OFFSCREEN`, `ENTERING`, `PRESENT`, `ACTING`, `EXITING`, `OFFSCREEN`. A character may change state only through a defined event and valid frame interval. Every entrance has a visible or editorially justified origin (doorway, frame edge, behind an object, cut-in, etc.); every exit has a destination or a deliberate cut. Teleportation is allowed only when the edit intentionally cuts to a new time/place and the continuity report explains it.

At every shot boundary validate:
- which characters and props should exist before and after the cut;
- screen position, facing direction, scale, costume, held items and emotional state;
- whether the next shot is continuous action, a new angle, a time jump or a location jump;
- that old scene layers, opacity, transforms, masks, shadows and cached canvases cannot leak into the next scene;
- that transitions do not create accidental ghosting, duplicate characters, residual limbs or double exposure.

Use shot-scoped scene roots and explicit layer cleanup. Avoid reusing mutable drawing buffers across shots unless they are fully cleared and deterministic. Add regression tests for cut boundaries and for the first/last frames of every scene.

### A3. Character rig ownership, pose and prop-contact contract (HARD GATE)

Each character has one authoritative rig root and a documented hierarchy. Each visible body part has one owner and one render path per frame. Never draw an additional hand/arm as a separate interaction overlay if the rig's original limb remains visible; animate the existing limb or deliberately hide/occlude its original segment during the handoff.

For every action, define a pose/action record: active limb, shoulder/elbow/wrist targets, hand orientation, thumb side, finger pose, prop contact point, contact start/end, and return/rest pose. The non-active hand must remain in its planned pose. Use explicit layer/occlusion order for arm-behind-body versus arm-in-front-of-body. Validate left/right identity after mirroring; do not mirror asymmetric hands, props, text, clothing details or character features blindly.

For hand-object actions (writing on a calendar, holding a cup, opening a door, picking up an item, pointing, handing over):
- define the target contact point on the prop and the matching hand anchor;
- establish approach → contact → action → release → recovery phases;
- keep contact stable during the action (no hand sliding through the object);
- keep the prop stable or move it only as a physical consequence of contact;
- ensure fingers wrap/overlap the object in a visually plausible order;
- prevent the hand, forearm or prop from passing through the body or set;
- verify the frame before contact, contact frame(s), and frame after release.

Automated checks should assert expected limb count/visibility, unique limb IDs, valid parent-child transforms, non-null anchors, and no duplicate render IDs. These checks cannot prove anatomy visually; render frame samples and inspect them. Any unexplained extra limb, missing limb, detached part, reversed hand or impossible joint is a Critical/Major defect and must be fixed before delivery.

### A4. Locomotion and ground-contact contract (HARD GATE)

A character translating across the set must use a locomotion action, not merely an X/Y position interpolation. Define gait phase, stance foot, swing foot, stride length, cadence, pelvis/torso response, arm counter-swing and ground plane. During stance, the planted foot remains locked to its ground contact point while the body travels over it; during swing, the foot lifts, advances and lands. Do not slide both feet continuously along the floor.

For stylized or limited-animation art, use a deliberate walk cycle with fewer poses if appropriate, but preserve clear foot alternation, weight transfer and ground contact. Floating/gliding is permitted only when the story shows levitation, supernatural motion, sliding on a surface or another explicit cause. For stairs, slopes, uneven ground and entering vehicles, define the relevant foot/ground plane and body balance.

Check character shadow/contact shadow follows the feet and floor plane. A shadow detached from the character or moving independently is a defect. If the character is stationary, do not run a walk cycle in place unless the character is intentionally walking on a treadmill or similar.

### A5. Dialogue bubble layout contract (HARD GATE)

Treat every bubble as a measured layout object, not a fixed decorative coordinate. Measure the final shaped Bengali text using the actual production font and final font size. Compute the bubble rectangle and tail from those measurements. Recalculate on speaker changes, camera changes, character movement and text changes.

Run collision checks against protected regions: eyes/face/mouth, active hands, important props, other characters' faces, other bubbles, frame edges and story-critical background text. Use a deterministic candidate-placement order (for example above-left, above-right, side-left, side-right, below only when safe), score candidates by overlap and reading order, and select the best valid location. Keep a safe margin and ensure the tail identifies the correct speaker without crossing a face or another bubble.

If no safe position exists, use a smaller but still legible bubble, reposition the composition/camera if editorially safe, or use a clean alternate bubble layout. Never cover the speaker's eyes or mouth merely to keep the bubble near the head. Bubble OFF must remove the entire bubble layer and its reserved layout space. Test ON and OFF renders, long Bengali text, two simultaneous speakers, edge-of-frame speakers and close-ups.

### A6. Spatial staging, scale, occlusion and collision contract (HARD GATE)

For each set, define a consistent 2D world coordinate system, ground plane, perspective guides, scale references and named interaction zones. Every character and prop has a world position, ground/contact anchor, bounding region and depth/layer order. Convert world positions to screen positions through one shared camera transform; do not position related objects independently in screen space without a reason.

Use a collision/overlap policy with two categories: intentional contact (hugging, holding, sitting, carrying, crowding) and forbidden intersection. Record intentional contacts in shot data. Validate body silhouettes, limbs, props, furniture, walls, doorways, floor and vehicle interiors. A character must not pass through another character, a wall, a chair or a vehicle; a character entering a room/car must follow a plausible path and respect doorway/seat dimensions.

Maintain plausible human-to-building/tree/car/door/furniture scale. Use consistent reference dimensions and perspective. Distant objects may appear smaller according to the same projection, not arbitrary per-object scaling. Keep feet attached to the ground plane and props supported by hands or surfaces. Check occlusion ordering at every crossing: the correct limb/object must pass in front of or behind the correct layer. Do not solve overlap errors by simply hiding a limb that should be visible.

### A7. Visual QA coverage and evidence contract (HARD GATE)

Do not inspect only a handful of attractive screenshots. QA coverage must span the entire film. Generate a contact sheet at regular intervals (default every 1–2 seconds for long films, plus every shot boundary) and a shot index. This is a screening aid, not motion proof. For every shot, inspect first, last, midpoint and quarter points; add dense samples around fast movement, contacts, turns, entrances/exits, camera moves, occlusions, dialogue bubble changes and transitions. Inspect actual moving clips at normal speed for every shot with motion; inspect frame-by-frame around any suspected defect.

For long films, divide QA into named ranges and track coverage so no interval is skipped. Keep evidence for each finding: timecode, frame number, shot ID, screenshot/clip reference, severity, root cause, fix commit/change, and recheck result. A test is not passed because the code compiles or the render completes. It passes only after the actual rendered output is examined.

Use automated heuristics as alarms, not as proof: frame-difference/freeze detection, black-frame detection, unexpected opacity/ghosting checks, audio waveform and sync checks, text-safe-area checks, bounding-box overlap checks, asset existence checks and duplicate ID checks. False positives must be reviewed; visually subtle failures still require human/model inspection.

### A8. Defect prevention, regression tests and release gate (HARD GATE)

Every discovered defect must be converted into a reusable regression test or checklist item. Fix the root cause in shared components, data contracts, timeline generation or validation scripts. Do not patch only the current frame unless the issue is genuinely unique to that frame. After a shared rig, bubble, timeline, camera, transition, sound or material component changes, rerender all affected test scenes and compare against approved references.

Maintain `docs/qa_report.md` and `docs/regression_tests.md`. The QA report must list all critical/major/minor defects, their timecodes, evidence, cause, fix and recheck. The regression suite should include at minimum: two-person dialogue with listener reaction; long Bengali bubble near frame edge; one-hand prop interaction while the other hand remains visible; calendar writing/pointing; walk across frame with planted feet; doorway entrance/exit; shot cut with a character absent in the next scene; close-up with no bubble-face collision; camera pan with registered parallax; mirrored character pose; lighting continuity; audio line with two visual beats; and scene transition with no ghosting.

**Release is blocked** if any Critical defect remains, any Major defect affects story clarity/readability, any narration beat is visually mistimed, any unexplained extra/missing limb exists, any character/prop penetrates another object, any walk cycle visibly floats, any bubble obscures a face, or full-film QA coverage is incomplete. Minor issues may be documented only if genuinely non-distracting and disclosed. Never claim “zero errors”; report what was tested and what remains uncertain.

### B. Research, setting lock and visual bible

Research before drawing. For every unique location, costume, vehicle, plant, important prop and period-sensitive detail:

- Establish country, region/district, settlement type, period/year, season, time of day and weather from the source material.
- Search for specific local visual references and record source links, dates and what each source actually supports.
- Separate verified facts from visual interpretation and unresolved assumptions.
- Record materials, approximate real-world dimensions, object scale, local palette, signage/script, clothing, transport, vegetation and a “do not include” list.
- Use reference images to study form, material, light, density and colour. Do not paste, trace, or reproduce a reference image's exact composition, branded content, watermark or identifiable design.
- Use original artwork and code. Do not imitate a named studio, show, creator or competitor's distinctive character designs. Broad genre traits and general simplicity are fine.

Create `design_research.md` and `visual_bible.md`. The visual bible defines:

- art style and shape language;
- line weight and contour treatment;
- palette and colour hierarchy;
- character-to-background contrast;
- shading model and texture density;
- lighting direction, softness, colour and time-of-day presets;
- material treatment;
- environment detail density;
- camera language and composition;
- typography and Bengali text rules;
- animation timing/acting principles;
- prohibited visual shortcuts and common failure patterns.

### C. Art-style selection: flexible, not one forced house style

The agent must support simple, medium and advanced visual complexity and select what best serves the story, target audience, emotional tone, production scope and reference direction.

| Complexity | Character approach | Environment approach | Finish requirement |
|---|---|---|---|
| Simple / approachable | Clear silhouettes, reduced facial features, simple limbs and shapes | Clean readable shapes with selected material cues | Premium palette, shading, shadows, highlights, texture and composition |
| Medium stylized | More expressive face, layered costume and articulated hands | Layered sets, material variation, richer light | Strong acting, surface identity and cinematic depth |
| Advanced stylized | Detailed anatomy, costume construction, nuanced face and hand poses | Dense authored environment and fine surface detail | Controlled detail, consistent rendering and no visual clutter |
| Anime / graphic / painterly / storybook / flat / cut-out / mixed 2D | Use style-appropriate anatomy and graphic conventions | Use matching line, shape, palette and texture language | Coherent, original, intentional and technically consistent |

**Simple is not a downgrade.** Never add detail merely to appear advanced. Never remove detail if it is essential to the story, material, culture or emotional readability. Design complexity may vary by character role, age, social context, shot scale and story beat, but maintain a coherent project-wide art direction.

The supplied competitor screenshot is a broad reference for audience-friendly simplicity, readable Bengali thumbnails and clear storytelling. Learn from its general appeal: uncomplicated characters, legible composition, strong contrast and direct visual communication. Do not copy its character models, exact layouts, title treatments, scenes or distinctive design.

### D. Character design, rigs and model consistency

Create a Character Bible and a model sheet for every recurring character.

Each model sheet includes:
- front, three-quarter, side and back views;
- neutral pose and proportion guide;
- face/eye/brow/mouth construction;
- emotion sheet (at least neutral, happy, sad, angry, worried, afraid, surprised, confused, listening);
- hand-pose sheet (open, relaxed, fist, point, grip, support, wave and story-specific poses);
- costume layers, fabric/material, seams, folds, accessories and footwear;
- palette swatches, outline weight and shadow/highlight rules;
- height and body-proportion reference relative to other cast members;
- rig pivot map and allowed joint ranges;
- signature posture, gesture rhythm and movement identity.

Build character components as reusable React/SVG rigs. A typical hierarchy is pelvis/hips → torso → neck → head; shoulder → upper arm → forearm → wrist → hand; hip → thigh → knee → shin → ankle → foot. Use stable local pivots, parent-child transforms and explicit front/back layer order. Choose SVG for articulated vector paths and Canvas only where measured performance or a specific effect justifies it.

Character complexity must match the chosen style. A simple character still needs correct joints, readable hands, expressive face, intentional silhouette, consistent proportions and high-quality finish.

**Anatomy and rig constraints:**
- Define joint pivots and valid angle ranges. Prevent elbows/knees bending in impossible directions unless the style intentionally stylizes it and remains readable.
- Maintain left/right identity through turns and screen-direction changes.
- Hands must have correct palm/back orientation, wrist alignment, thumb side, finger count and grip direction. No mirrored hand accidentally used as the wrong hand.
- Keep shoulders, elbows, wrists, hips, knees and ankles connected through the motion range.
- Prevent body parts from detaching, crossing through the torso, flipping, twisting, popping or changing length without an intentional squash/stretch.
- Keep facial features attached to the head transform; pupils and eyelids must remain inside the eye shapes.
- Use a small approved pose library for difficult actions rather than forcing arbitrary interpolation between incompatible poses.
- Preserve costume silhouette and accessory placement through all views and actions.

### E. Environment, set design and Bengali/Bangladeshi authenticity

Every location is a complete 2D set, not a random backdrop. Create a location pack with:

- top-down layout and camera-view reference;
- building footprints, wall elevations, rooflines, openings and ground planes;
- fixed landmarks and screen-space relationships;
- foreground, midground and background layers;
- object inventory and scale references;
- surface/material map;
- lighting direction and practical light sources;
- environmental motion and ambience cues;
- entry/exit routes and character blocking zones;
- continuity rules across shots.

For Bangladesh or West Bengal settings, research the actual region and period. Do not treat Bangladesh, West Bengal and Kolkata as interchangeable. Verify country-specific currency, scripts, transport, signage, packaging, uniforms, architecture, religious/civic details and contemporary objects. Avoid generic “South Asian” shorthand.

When the story is set in Bangladesh, use contextually appropriate local elements where supported: homes, courtyards, verandahs, tin/mud/brick/bamboo construction, roads, shops, markets, tea stalls, rickshaws, vans, ponds, ghats, tube wells, local trees, crops, household objects, clothing and signage. These are options, not mandatory decorations. Select only details supported by the story's location, season, period and social context.

When the story is set in Kolkata or elsewhere in West Bengal, research that actual neighbourhood/district and use India/West Bengal details where relevant. When the story is set in Italy or another country, build that country's world. Bengali-speaking characters do not automatically imply a Bangladesh setting.

Avoid stereotype-by-prop. Do not add a pond, banyan tree, bullock cart, mosque, temple, rickshaw, mustard field, tube well or thatched roof simply to signal “Bengal”. Authenticity comes from specific, researched choices, not a pile of clichés.

### F. Material, texture and surface rendering specification

**Every major visible material must have an intentional surface identity.** This applies to clothing, walls, floors, roofs, furniture, vehicles, tools, roads, plants, water, skin/hair treatment and small props where the camera can read them.

Material examples:

| Material | Visual treatment |
|---|---|
| Cotton | Fine weave, soft diffuse response, natural folds and seam detail |
| Muslin / fine cloth | Very subtle weave, lightness and delicate drape; avoid noisy crosshatch |
| Jamdani-inspired fabric | Authored woven motif placement, restrained thread relief and correct drape; do not use generic random ornament |
| Printed cotton | Repeating print with believable scale, alignment and fold distortion |
| Knit / wool | Soft fibre suggestion, thicker folds and lower-frequency surface detail |
| Wood | Directional grain, tonal variation, edge wear, joints and scratches |
| Bamboo / cane | Longitudinal fibres, nodes, woven structure and irregular thickness |
| Mud / plaster | Trowel/sweep variation, pores, hairline cracks, damp base and repairs |
| Brick | Mortar joints, chipped edges, colour variation and weathering |
| Concrete / cement | Fine granular surface, stains, patch repairs and worn edges |
| Corrugated tin | Repeating ribs, subtle rust, dents, faded paint and directional highlights |
| Metal | Harder highlights, controlled reflections, scratches and corrosion where appropriate |
| Glass | Clear/translucent surface, reflections and edge highlights; never opaque grey by default |
| Soil / road | Footprints, wheel marks, dust, gravel, wet/dry patches and erosion where story supports them |
| Foliage | Species-appropriate leaf forms, layered greens, translucency and irregular clusters |
| Water | Surface reflections, ripples, depth colour, shoreline contact and interaction |

Each major surface should use a coherent subset of these layers:
1. Base colour/albedo.
2. Broad material variation.
3. Fine texture or pattern at a scale appropriate to the shot.
4. Form shading and contact shadow.
5. Light response/highlight.
6. Wear, dirt, dampness or age only where justified.
7. Optional edge/line accents that match the art style.

Texture must follow geometry and perspective. Fabric motifs should distort with folds and remain attached to the garment. Wall stains should respect gravity and exposure. Wood grain follows the board direction. Brick patterns follow perspective and wall structure. Texture must not float, slide, flicker or change randomly between frames.

**Texture density by camera distance:**
- Wide shot: large-scale material read, silhouette, colour blocks and broad variation; tiny details should not shimmer.
- Medium shot: visible weave/grain/joints/folds and controlled wear.
- Close-up: finer texture, stitching, pores, edge detail and local highlights where appropriate.
- During camera movement: use scale-aware detail and stable patterns to avoid aliasing, moiré and crawling noise.

Use deterministic procedural texture, SVG patterns, Canvas-generated textures or authored reusable texture assets. Seed all procedural variation. Do not use unseeded `Math.random()`, per-frame random texture changes or arbitrary speckle overlays. Texture should enrich the story, not obscure the acting. Avoid over-sharpening, repetitive tiling, uniform noise and plastic surfaces.

### G. Lighting, shadows, shading and highlights

Even the simplest art style must have a deliberate lighting plan. “Flat art style” does not mean visually unfinished.

Every scene specifies:
- key-light source, direction, colour and softness;
- fill level and ambient value;
- cast-shadow direction, length, softness and opacity;
- contact shadows at feet, furniture, props and wall/floor intersections;
- character form shading consistent with the style;
- highlights and rim light only when motivated;
- background atmospheric separation and contrast hierarchy;
- practical lights (bulb, lamp, candle, phone, shop light) where present.

Use 2D techniques: layered SVG shapes, gradients, masks, clipped shadow shapes, translucent overlays, soft blur sparingly, Canvas compositing and frame-driven light effects. Shadows must follow the same light source across people, buildings, vehicles, props and ground. A window light entering from screen-left cannot cast a character shadow to screen-left as well unless another source explains it.

Use consistent scene presets such as morning, hard noon, overcast/rain, golden hour, dusk, indoor warm practical light, moonlit night or mixed street lighting. Presets are starting points, not fixed colour filters. Adjust to the story and maintain continuity across adjacent shots.

Do not apply bloom, vignette, blur, grain or glow as universal polish. Use them only when the shot benefits. Never crush Bengali text or facial expressions under dark grading. Keep character readability and visual hierarchy.

### H. 2D perspective, scale, staging and spatial logic

Pure 2D still needs convincing spatial reasoning. Build a scene coordinate plan and a consistent perspective system for each location. Use perspective grids, ground-plane guides, horizon/vanishing points where applicable, size references and fixed landmarks.

**Relative scale must be believable:**
- People must be appropriately smaller than houses/buildings, trees, buses/cars and other large objects.
- Doors, windows, chairs, tables, beds, steps, vehicles, rickshaws, trees and household props must have mutually plausible dimensions.
- Use actual reference dimensions where possible; otherwise define a consistent scale chart before layout.
- Apparent size changes with depth according to the chosen perspective. Do not resize a distant object arbitrarily to fit a composition.
- Keep character height consistent between shots and locations unless age, costume, camera perspective or story explicitly explains a difference.

**Placement and collision:**
- Assign each character a ground/contact point and bounding region.
- Define foreground/midground/background and draw order/occlusion explicitly.
- Keep feet on the correct ground plane and aligned to perspective.
- Characters must not overlap/interpenetrate one another unintentionally. No torso-through-torso, head-through-wall, limb-through-furniture, prop-through-hand, or foot-through-floor errors.
- Intentional contact (hugging, holding, carrying, pushing) must have clear contact points and appropriate overlap order.
- Keep enough screen-space separation for readable silhouettes unless the story intentionally stages a crowd or physical contact.
- Ensure props are held, worn, carried, placed and released with continuous contact and believable hand position.

**Perspective and projection:**
- Establish a horizon and vanishing directions for each set when perspective is visible.
- Maintain consistent object orientation and convergence within a shot.
- Avoid mixing incompatible camera angles, scale systems or floor directions.
- Use 2D perspective transforms, skew/warp or drawn foreshortening sparingly and consistently.
- Never distort character anatomy just to fake a camera move. Prefer camera moves compatible with the 2D art and rig.

### I. Camera, composition and shot design

Plan shots to communicate the story, not to show off motion. Use establishing wides, mediums, close-ups, inserts, reaction shots and motivated camera movement. Every shot must have a purpose and a clear visual focal point.

- Camera moves may include pan, tilt, push/pull, lateral track, follow, reveal, rack-like focus simulation, parallax and restrained handheld-style movement when justified.
- Camera motion is a 2D transform/composition move. Keep all layers and characters registered to the same scene coordinate system.
- Parallax is allowed only when layer depth and camera movement justify it. Do not slide unrelated layers independently.
- Respect the 180-degree line, screen direction, eyelines and geography. If the camera crosses the line, make the transition legible.
- Avoid moving every shot. A locked camera may be the best choice for intimate dialogue, tension or grief.
- Use foreground framing and environmental depth to create cinematic staging without clutter.
- Leave clean negative space for dialogue bubbles when enabled, but do not compose every shot around a bubble if the setting toggle is OFF.
- Do not let text bubbles cover faces, eyes, important hand action, story props or critical background information.
- Transitions must follow emotional rhythm and geography. Hard cuts are valid. Do not use the same fade for every scene.
- Camera movement must be smooth at 24 fps, with motivated acceleration/deceleration and no jitter, sudden zooms or accidental cropping.

### J. Character acting: Illusion of Life

Characters must not behave like static AI avatars. Their performance is a combination of primary action, emotional acting, listening, secondary motion and environmental response.

**No robotic idle:**
- A character waiting may shift weight, adjust posture, blink, breathe subtly, glance toward a sound, hold an object, fidget, sit or lean naturally.
- Idle behaviour must be character-specific and situation-specific. Do not loop the same blink/head-bob on every character.
- Stillness is allowed when dramatically motivated. It must feel intentional, not like a missing animation.
- Do not keep every character moving constantly. Avoid meaningless motion and overacting.

**Primary and secondary action:**
- Primary action: speak, walk, sit, stand, work, pick up, hand over, open, close, search, react or perform the scripted action.
- Secondary action: blink, breathe, adjust grip, cloth follow-through, head settle, small eye movement, hand relaxation, weight shift or environmental response.
- Secondary motion must support the primary action and emotion, not distract.
- Use anticipation, clear action, follow-through and settle. Respect timing, arcs, overlap, weight and balance.

**Emotional acting:**
- Emotion must be visible in face, gaze, posture, hands, torso and timing, not only in a smile/frown mouth swap.
- Sadness may use reduced movement, lowered gaze, collapsed posture and delayed reaction.
- Anger may use tension, sharper gestures, controlled head movement and focused gaze.
- Fear may use guarded posture, recoil, interrupted motion and scanning gaze.
- Happiness may use open posture and responsive movement, not an automatic fixed grin.
- Confusion may use a pause, eye shift, head tilt and uncertainty in gesture.
- Surprise requires anticipation/reaction timing, not just wide eyes.
- Expressions must transition; do not snap randomly between extremes.

**Listening is acting:**
- The listener reacts to what is being said: eye movement, slight nod, hesitation, breath, concern, disbelief, interruption preparation or purposeful looking away.
- Listener reactions must be timed to the spoken beat and character relationship.
- Not every listener nods continuously. Do not create generic synchronized nodding.

**Personality-specific movement:**
- Define each recurring character's posture, gesture size, pace, preferred gaze, emotional restraint/exaggeration and idle behaviour.
- Children, elders, workers, anxious people, confident people and physically tired characters should not share one generic movement style.
- Keep acting within the selected art style and character's physical ability.

### K. Eyes, eyelines and conversational staging

Default characters must not stare into the camera or smile at the viewer. Camera-facing gaze is allowed only when the script/storyboard calls for direct address, a deliberate visual gag, narration to camera or a purposeful moment.

For every dialogue beat, define a gaze target:
- the other speaker's eyes/face;
- a held object or task;
- a relevant point in the environment;
- the floor/ground when ashamed, grieving or thinking;
- an off-screen person or sound source;
- the camera only when intentionally directed.

Maintain screen-space eye contact across shot/reverse-shot. A character on screen-left should not inexplicably look away from the conversational partner after a cut. Match head orientation and pupil direction. Gaze shifts need a reason and should occur at meaningful beats. Characters may avoid eye contact naturally; do not force constant eye contact.

### L. Dialogue, lip-sync and text-bubble system

- Dialogue and narration audio remain authoritative. Never invent or rewrite spoken text.
- Lip-sync is applied only to the active visible speaker. Off-screen voices, narration and silent listeners do not receive mouth movement unless specifically staged.
- Mouth shapes must be timed to phonetic cues, but prioritize readable speech rhythm over exaggerated mouth flapping.
- Support pauses, breaths, overlapping dialogue and speaker changes. Do not animate a mouth during silence.
- Keep head, jaw and cheeks stable; mouth shapes must remain attached to the face and not deform outside the model.

**Dialogue bubbles default ON:**
- Project config: `dialogueBubbles.enabled = true` by default.
- A single global setting must disable all dialogue bubbles cleanly: `dialogueBubbles.enabled = false`.
- When OFF, no bubble background, tail, text, shadow, label or leftover layout reservation may render. Composition should reflow without awkward empty space.
- Bubbles show only actual spoken dialogue assigned to an on-screen character. Do not show narration, stage directions, speaker IDs, sound descriptions or invented paraphrases.
- If a line is too long, use measured wrapping and a readable maximum width; do not shrink text to illegibility. Split across beats only if the timing supports it and text remains exact.
- Use Bengali-capable fonts and correct shaping for যুক্তাক্ষর, কার, ফলা, রেফ and punctuation. Never split Bengali into individual Unicode code points for animation; use grapheme-aware segmentation or a mask/wipe reveal.
- Bubble tail points toward the speaker without crossing faces or other characters. Place it in available negative space and keep it within frame safe margins.
- Do not cover eyes, mouths, hands performing important actions, key props or another speaker's bubble.
- Bubble timing must match the corresponding utterance and disappear after the line according to a consistent, unobtrusive rule.
- Dialogue bubbles are not subtitles. If the speaker is off-screen or a narrator, do not fabricate an on-screen bubble.
- Use a project setting for bubble style (shape, font, outline, background, opacity, padding) so all scenes remain consistent.

### M. Hands, props and physical interaction

For each object interaction, define the contact sequence: approach → anticipation → contact → grip/support → action → release → hand settle.

- Hand orientation, thumb side, finger curl and wrist angle must match the object and camera view.
- Fingers must wrap around handles and surfaces plausibly. No hand floating beside a cup while the cup magically follows.
- Objects must have a stable pivot, weight cue and clear contact point.
- When an object is picked up, it must leave the supporting surface at the right moment. When placed down, it must make contact and stop without floating or sinking.
- Door hinges, drawers, lids, handles, tools, utensils and vehicle controls must move around plausible pivots.
- Maintain object identity, orientation and hand ownership across cuts. Do not teleport an object between hands.
- Use overlapping action and anticipation for heavy or awkward objects. A large object requires more effort than a light one.
- If exact grip anatomy is too complex for the current rig, simplify the pose but preserve the contact logic and silhouette.

### N. Locomotion, balance and body mechanics

Walking, running, turning, sitting, standing, lifting and falling must communicate weight and intent.

- Use clear contact, passing, up/down and swing phases for walk cycles.
- Feet must plant and lock during stance; no sliding unless the ground or action explains it.
- Keep body mass over the support foot. Use counter-rotation in shoulders/hips where appropriate.
- Knees and elbows bend in plausible directions. Foot orientation follows the leg and ground plane.
- Use anticipation before jumps, impacts, lifts and sudden turns.
- Respect gravity, momentum, inertia and follow-through. A heavy body does not stop instantly without a reason.
- Sitting requires contact with the seat and a believable centre-of-mass shift. Standing requires weight transfer through the feet.
- Falling must have a clear cause, trajectory, impact and recovery/settle where relevant.
- Character movement must respect scene geography, screen direction and camera framing.

### O. Environment animation and living backgrounds

The world should feel inhabited, but background activity must not steal attention from the main story.

Use story-appropriate motion: leaves, curtains, hanging fabric, steam, smoke, rain, water ripples, distant pedestrians, a vendor arranging goods, a fan, a clock, traffic, birds or animals. Each motion needs a physical cause, correct scale and plausible timing.

- Avoid every leaf/plant moving in perfect sync.
- Avoid repeating identical background people or looping the same action visibly.
- Background extras need their own gaze, activity and screen direction; they must not stare at the camera.
- Background activity must obey the same perspective, ground contact, scale and occlusion rules as main characters.
- Weather affects surfaces and movement coherently: rain wets ground and clothing, wind affects loose fabric and foliage, smoke rises and disperses, water responds to contact.
- Do not add ambient life that contradicts the story (e.g. lively crowd during an explicitly deserted scene).
- Keep background motion subtle in dialogue close-ups and stronger only when the setting/story calls for it.

### P. Sound design and subtle SFX

The user's supplied audio is the main track. Sound effects are a supporting layer, not a second narrator.

- Use SFX only when they clarify action, reinforce setting, or add emotional/physical presence.
- Default SFX mix must be very quiet and unobtrusive. Start conservatively, audition against the actual master audio, and lower further if the effect attracts attention away from speech.
- Dialogue/narration intelligibility always wins. Never mask consonants, quiet emotional delivery or important pauses.
- Do not add a sound to every movement. Avoid repetitive, cartoonish, exaggerated or startling effects.
- Match SFX to exact visual contact/action frames: footsteps, door movement, cup placement, cloth, rain, wind, birds, traffic, room tone, utensil handling and similar cues only when relevant.
- Use realistic perspective: distant ambience is quieter and less bright; close actions may be clearer but still restrained.
- Avoid abrupt starts/stops. Use gentle fades and natural tails. Do not clip or peak.
- Keep the original dialogue/narration unchanged. Do not use aggressive master compression or loudness normalization that changes the user's intended dynamics.
- Record each cue in `sound_cues.json`: `cue_id, start_frame, end_frame, asset, source, gain_db, fade_in_frames, fade_out_frames, pan, perspective, reason, approved`.
- Set conservative initial gain per cue, then verify by listening to a mix. There is no single safe dB value for every source; the mandatory rule is that SFX remain very low relative to speech and never annoying. Do not claim a numerical mix target was met unless measured.
- If no suitable SFX is available or it adds no value, omit it. Silence is valid.

### Q. Bengali typography and on-screen text

- Use bundled/local fonts that support Bengali shaping; do not rely on network fonts at render time.
- Test conjuncts, reph, kar, phala, vowel signs, punctuation and Bengali numerals in actual rendered stills.
- Avoid `letterSpacing` on Bengali. Do not split words into code points for typewriter effects. Use grapheme clusters, word-level reveals or a clipping mask.
- All signs, labels, shop names, posters, letters, calendars and interface text must match the story's place, country and period.
- Do not invent legible text on background signs. If exact text is not in the source and not needed, use non-readable visual marks or keep the sign out of focus.
- No subtitles unless requested. Dialogue bubbles are the separate default-on option described above.

### R. Remotion code architecture and implementation rules

Use the official Remotion framework and current compatible APIs. Before implementation, inspect the official repository/docs and the actual installed version. Do not assume a method, package export, CLI flag or configuration is current. Pin all Remotion packages to the same compatible version and keep the lockfile committed.

Core Remotion principles:
- `useCurrentFrame()` is the source of animation time inside a composition/sequence.
- Use `interpolate()` for controlled value mapping with explicit extrapolation/clamping where needed.
- Use `spring()` only when a spring-like response is visually justified; tune damping/stiffness/mass and verify no overshoot violates spatial constraints.
- Use `Sequence`, `Series`, `Composition` and other APIs only as supported by the pinned version and official docs.
- Every animation value must be derived from frame, immutable props and deterministic data.
- Do not use `setTimeout`, `requestAnimationFrame`, CSS keyframe animations, animated GIFs, video clips or wall-clock time as the source of motion.
- Avoid hidden state that changes with render order. Rendering frame 240 first must produce the same image as reaching frame 240 sequentially.
- Keep React components pure and avoid unnecessary re-renders or enormous DOM trees.

Suggested project structure:

```text
.github/workflows/
  check.yml
  prepare.yml
  preview.yml
  render.yml
src/
  index.ts
  Root.tsx
  config/project.ts
  compositions/Film.tsx
  compositions/Shot.tsx
  timeline/
    buildTimeline.ts
    frameMath.ts
    anchors.ts
  characters/
    cast/
    rigs/
    parts/
    expressions/
    mouthShapes/
    actions/
    modelSheets/
  environments/
    locations/
    layers/
    props/
    materials/
    lighting/
    weather/
  camera/
  typography/
  bubbles/
  sound/
  effects/
  styles/
tools/
  clean_script.py
  align.py
  lipsync.py
  build_timeline.ts
  plan_chunks.ts
  validate_assets.ts
  contact_sheet.py
  ffprobe_report.py
  qa_report.py
docs/
  design_research.md
  visual_bible.md
  character_bible.md
  location_bible.md
  camera_plan.md
  input_report.md
  qa_report.md
demo/
templates/
  shotlist.csv
```

Keep restricted story/audio files out of the public repository. Use a typed project config for defaults:

```ts
export const projectConfig = {
  width: 1920,
  height: 1080,
  fps: 24,
  dialogueBubbles: { enabled: true },
  sound: { sfxEnabled: true, sfxDefaultGainDb: -24 }, // conservative starting point only; audition and adjust
  renderQuality: "final",
} as const;
```

The `sfxDefaultGainDb` is only a conservative starting value, not a guaranteed mix level. Verify the actual mix. A project may choose a quieter setting or disable SFX globally.

Build reusable primitives for: character rigs, pose interpolation, gaze targets, mouth cues, speech bubbles, material fills, texture masks, cast shadows, contact shadows, lighting overlays, parallax layers, props, environment motion and transitions. Keep story-specific logic in data/config rather than scattering it through component code.

### S. Rendering, chunks and performance

Heavy rendering, audio processing and full-resolution previews run on GitHub Actions, not in the agent sandbox. The sandbox may inspect inputs, write code, run lightweight validation, call GitHub APIs and inspect small contact sheets/reports. Do not install/render large media locally when the GitHub pipeline is the specified execution model.

- Benchmark the heaviest representative 2D shots at full 1080p final quality before planning chunks.
- Profile SVG node count, filter cost, Canvas operations, texture memory, image decode, composition mount time and render time.
- Use SVG for vector art and articulated shapes; use Canvas for large numbers of repeated particles or complex raster effects only when benchmarked.
- Avoid expensive full-screen blur/filter stacks and huge SVG filters. Prefer precomputed static layers and efficient masks.
- Mount only the active shot/necessary layers. Do not keep the entire long film's animated scene tree active simultaneously.
- Cache only public dependencies and non-sensitive build resources. Never cache audio, scripts, storyboards, restricted previews or final films.
- Chunk only at safe shot boundaries. Use half-open internal frame ranges and validate first/last frame and frame count for each chunk.
- Verify all chunk codecs, dimensions, fps, pixel format, colour metadata, time base, frame count and timestamps before concatenation. If stream-copy concatenation is unsafe, re-encode to a common specification.
- Estimate disk and memory before render; clean disposable intermediates only after confirming a valid retained copy.
- Retry transient network/API failures with bounded exponential backoff. Do not endlessly retry deterministic code failures.
- Preserve the original audio as a separate immutable asset and mux it once at final assembly.
- Never use FFmpeg `-shortest` blindly if it could truncate the master audio. Explicitly verify final duration and audio tail.
- After assembly, verify dimensions, frame rate, frame count, duration, audio stream, audio start, audio end, A/V sync and file integrity.

### T. QA: visual, spatial, motion, audio and continuity gates

A successful render is not approval. QA is a mandatory correction loop.

**T1. Technical checks**
- Composition registration, frame rate, duration, dimensions, missing assets/fonts, invalid JSON, broken SVG, console errors, render exceptions and file integrity.
- No missing, duplicate, black, frozen or unintended blank frames.
- All shot, character, location, prop, font, audio and SFX references resolve.
- Bengali glyph shaping and text-bubble toggle both render correctly.

**T2. Scale and perspective checks**
- Compare people to buildings, doors, vehicles, trees, furniture and props using the scale sheet.
- Check horizon/vanishing directions and ground-plane consistency.
- Check feet, wheels, furniture legs and object bases contact the correct surface.
- Inspect foreground/midground/background ordering and occlusion.
- Check no unintended body/object penetration or overlapping silhouettes.
- Check the same character's apparent size across cuts is explained by camera distance/framing.

**T3. Anatomy and acting checks**
- Inspect hand orientation, thumb side, finger count, wrist alignment, elbow/knee direction and limb attachment.
- Check eye direction, pupil placement, facial expression, mouth shapes and head turns.
- Check no default camera stare or generic smile unless motivated.
- Check primary action, listening, secondary action, emotion and character-specific movement.
- Check walk cycles, foot lock, balance, anticipation, follow-through and settle.

**T4. Texture, light and art checks**
- Verify clothing and surfaces show appropriate material identity at the intended shot scale.
- Check textures are stable, correctly mapped, perspective-aware and non-flickering.
- Check material response, shading, highlights and shadows share coherent lighting direction.
- Check background detail supports the story without overwhelming the characters.
- Check no plastic-looking flat surfaces unless the chosen art style intentionally requires them.

**T5. Motion checks**
- Contact sheets cannot validate motion. Inspect actual video clips.
- For every moving shot inspect first, quarter, midpoint, three-quarter and last frame, plus frames around contacts, turns, cuts, occlusions and camera keys.
- Review walking, running, sitting, standing, reaching, object handling, conversation, listening, emotion changes and camera movement where present.
- Check jitter, pose pops, foot sliding, floating, interpenetration, wrong screen direction, abrupt acceleration and unstable spring motion.
- Check lip-sync at normal speed and frame-by-frame around difficult words and speaker changes.

**T6. Sound checks**
- Listen to the full pilot mix or a representative mix segment with headphones/speakers at normal listening level.
- Confirm SFX are very low, non-annoying, correctly timed and never mask speech.
- Confirm no clipping, abrupt cue cuts, duplicated cues, unwanted noise or accidental master-audio edits.
- Confirm final audio duration and tail are preserved.

**T7. Storytelling and continuity checks**
- Does each visual beat support or enrich the spoken story rather than mechanically duplicating it?
- Are gaze, screen direction, props, hand ownership, costume, lighting, time of day, weather and set landmarks continuous across cuts?
- Does each character react to what is happening? Do silent characters remain meaningfully present?
- Is the visual focus clear and is the scene emotionally legible without relying solely on dialogue bubbles?
- Does each spoken phrase match the correct visual event at that exact point in the final rendered film?
- Are all character entrances/exits motivated and free of spawn, teleport, duplicate, ghost or residual-layer artifacts?
- Does every moving character use a valid locomotion cycle with planted-foot phases unless floating is explicitly motivated?
- Are there any duplicate/extra/missing limbs, incorrect hand ownership, or hand/prop contact discontinuities?
- Are dialogue bubbles measured and collision-tested against face, hands, props, other bubbles and frame boundaries?
- Has every shot and every timeline interval received documented QA coverage, not just selected hero frames?
- Are Bengali/Bangladeshi details accurate to the actual place and period where applicable?

**Severity:**
- Critical: wrong story, missing scene/audio, major anatomy or scale error, broken A/V sync, severe spatial impossibility, exposed restricted or personal data, corrupt film. Block delivery.
- Major: obvious reversed/twisted hand, character penetration, impossible eye contact, wrong setting, broken text shaping, lip-sync failure on key dialogue, distracting texture/light mismatch, SFX masking speech. Fix before delivery.
- Minor: subtle texture repetition, small non-distracting secondary motion issue, minor background inconsistency. Record and fix when practical.
- Any repeated defect after a previous fix is a regression: block release, identify why the regression test failed or was missing, and update the shared system.

Every issue record includes severity, shot, frame/time, description, evidence, cause, correction, status and recheck result. Never mark passed just because code ran.

### U. Pilot, final delivery and handoff

The pilot must be representative of the film's real difficulty. It should include, where present, wide/medium/close framing, multiple characters, Bengali dialogue, listening, gaze changes, hand-object contact, locomotion, camera motion, material textures, lighting/shadows, environmental motion, dialogue bubbles and quiet SFX.

After pilot approval, freeze approved character models, rigs, environment kits, palettes, material settings, bubble style, SFX policy, timeline and render settings. Log any later changes and apply them consistently.

Final handoff includes:
- draft-release final film link and file size;
- exact resolution, fps, duration and audio status;
- whether dialogue bubbles were enabled;
- whether SFX were included and how they were checked;
- what was actually inspected: technical metadata, stills, motion clips, pilot and/or full film;
- known critical/major/minor issues or an explicit statement that none were observed in the inspected material;
- work not performed or not verifiable.

### V. Agent execution discipline

- Read every supplied input and inspect every storyboard panel before designing.
- Inspect the existing repository before modifying it. Do not rebuild working components blindly.
- Before changing a subsystem, identify its current behaviour, dependencies and tests. Make the smallest coherent change and run the relevant checks.
- Build in validated increments: repo check → input prep → design preview → still QA → motion preview → pilot → full render → final QA.
- Keep decisions in `docs/decision_log.md`. Keep issue evidence in `docs/qa_report.md`.
- Do not ask the user technical questions that this skill already answers. Ask only at approval stops or when a real missing input blocks correctness.
- Do not claim a feature exists until the code and rendered evidence prove it.
- If a desired effect is too expensive or unreliable on the available CPU runner, benchmark a lighter 2D approximation and disclose the difference. Do not quietly substitute an inferior method.
- Never sacrifice story clarity for visual complexity, camera movement, texture density or effects.

## Required project files and data contracts

Keep these working documents current:
- `docs/input_report.md`
- `docs/design_research.md`
- `docs/visual_bible.md`
- `docs/character_bible.md`
- `docs/location_bible.md`
- `docs/camera_plan.md`
- `docs/decision_log.md`
- `docs/continuity_report.md`
- `docs/regression_tests.md`
- `docs/qa_report.md`
- `docs/performance_report.md`

Restricted draft-release JSON data should include schema/version fields and validation:
- `manifest.json`: logical filename, safe asset filename, SHA-256, byte size, media type and source version.
- `shots.json`: shot/scene ids, half-open frame range, anchors, action, acting, camera, gaze, staging, location and continuity metadata.
- `timing.json`: source timestamps, utterance/word spans, speaker ids, confidence and correction status.
- `lipsync.json`: speaker, absolute cue frames, mouth shape, confidence/source and valid speech range.
- `sound_cues.json`: cue id, frame range, asset, gain, fade, pan, perspective and reason.
- `visual_config.json`: style, palette, texture density, lighting presets, bubble toggle and material settings.
- `bench.json`: shot complexity, render time, peak memory and disk footprint.
- `report.json`: output metadata, validation results, issue severity, inspected evidence and known limitations.

## Handover language (Bangla)

Pilot: “প্রতিনিধিত্বমূলক পাইলট রেডি। এখানে দেখুন: <link>। দেখে যে পরিবর্তন দরকার বলুন; critical visual বা sync সমস্যা থাকলে আগে সেগুলো ঠিক করব।”

Render running: “পুরো ফিল্মের রেন্ডার GitHub-এ চলছে। রান লিংক: <link>। শেষ হলে রেন্ডার, অডিও ও Visual QA যাচাই করে দেব।”

Done: “ফিল্ম রেডি: <draft release link; visible to repository writers>। রেজোলিউশন, fps, দৈর্ঘ্য ও অডিও যাচাই করেছি। Visual QA-তে যা পরীক্ষা করেছি: <specific checks>। জানা সমস্যা: <issues or none observed in inspected material>।”

## Existing-project repair mode

When the user supplies an already-rendered sample or reports defects, do not start a fresh film or merely write advice. Inspect the actual Remotion source project, identify the root causes, and repair the shared production systems while preserving approved art direction and story content. Prioritize in this order: (1) master-audio/script/storyboard mapping and timeline; (2) scene state and cut continuity; (3) rig/limb ownership and hand-object interaction; (4) locomotion/ground contact; (5) spatial scale/occlusion; (6) bubble layout; (7) expression/acting; (8) lighting/material polish. Re-render affected shots, then the complete film. Add every confirmed defect to regression tests so it is prevented in all later projects. If source code or original inputs are unavailable, clearly state what cannot be repaired or verified; never pretend a visual review alone has fixed the pipeline.

## Final production principle

**Simple characters. Rich, coherent materials. Premium lighting. Correct scale and perspective. Expressive acting. Natural eye contact. Meaningful movement. Very subtle sound. Clear story-driven visuals.**

The animation must feel alive without becoming noisy. The visuals must complement the audio, not compete with it. Every detail must belong to the story's world, and every movement must make physical, emotional and spatial sense.

---

# VERSION 3.0 — PROFESSIONAL AUTONOMOUS 2D ANIMATION STUDIO UPGRADE

This section upgrades the existing skill into a modular, production-grade animation pipeline. It supplements and strengthens the v2 rules; it does not weaken, replace, or silently reinterpret any existing non-negotiable requirement.

## 1. Upgrade authority and compatibility

1. Preserve the existing Remotion-based, code-driven 2D architecture and all user-approved technical constraints.
2. Preserve the user's GitHub repository, token-entry process, permission choices, public-repository privacy model and agent-managed automation. Do not replace the authentication/control plane; the later user-authorized V4.1.1 G8 may optimize workflow contents, deterministic job scheduling, matrix parallelism and cloud compute without changing repository ownership, visibility or token permissions.
3. Preserve the user's supplied audio, script, screenplay, storyboard, story events, dialogue, intended ending, and approved art direction. Do not rewrite or omit them to make animation easier.
4. Existing good work is protected. Improve only what is defective or explicitly requested. Do not redesign a character, simplify the art style, replace assets, or change the narrative without authorization.
5. The 25 upgrades below are mandatory capabilities, but their implementation must be proportional to the project. Do not add complexity that makes a simple scene slower, less clear, or visually worse.
6. Never claim a capability is implemented merely because it appears in a plan. Record implementation status as `implemented`, `partially implemented`, `not implemented`, or `blocked`, with evidence.

## 2. Modular production architecture

Organize the system into independent, reusable modules with explicit input/output contracts. Keep modules in the existing repository structure where possible; do not break working paths merely to match example names.

### Required logical modules

- `input_intelligence`: source inventory, file integrity, script/storyboard/audio parsing, missing-input detection.
- `story_bible`: immutable story facts, character profiles, setting facts, cultural references, visual style decisions.
- `storyboard_interpreter`: panel analysis, shot intent, blocking, props, screen direction, visual evidence.
- `editorial_timeline`: narration/dialogue timing, shot boundaries, action beats, holds, transitions.
- `character_system`: identity lock, rigs, pose library, emotion, acting, locomotion, entry/exit.
- `world_system`: environment, architecture, props, material definitions, weather, ambient motion.
- `camera_system`: shot size, composition, perspective, camera movement, screen direction, continuity.
- `interaction_system`: hand-object contact, body-object contact, collision, occlusion, physical response.
- `audio_system`: narration, dialogue, phoneme timing, lip-sync, ambience, SFX, mixing.
- `render_system`: deterministic Remotion composition, chunk rendering, recovery, assembly.
- `qa_system`: automated tests, frame sampling, visual review, audio review, regression, release gate.
- `delivery_system`: final validation, metadata, handoff report, asset/license manifest.

Each module must expose documented data contracts. Avoid circular dependencies. Keep narrative facts separate from visual implementation details. Use a single source of truth for character IDs, asset IDs, scene IDs, shot IDs, frame ranges, and audio cue IDs.

### Canonical project data

Use structured data (TypeScript types and validated JSON/TS objects as appropriate) for:
- `ProjectManifest`
- `SourceManifest`
- `StoryBible`
- `CharacterBible`
- `EnvironmentBible`
- `AssetManifest`
- `StoryboardPanel`
- `ScenePlan`
- `ShotPlan`
- `TimelineCue`
- `CharacterState`
- `PropState`
- `CameraPlan`
- `AudioCue`
- `QAResult`
- `DefectRecord`
- `DeliveryReport`

Every entity needs a stable unique ID. Never identify an asset only by its display name. Validate required fields before rendering. Keep source facts traceable to their source file and page/panel/line/timecode whenever possible.

## 3. Upgrade 1 — Intelligent storyboard interpretation

For every storyboard panel, extract and record:
- panel ID and intended narrative beat;
- shot size, camera angle, camera height, lens/perspective intent if specified;
- visible characters and their identity IDs;
- character position, facing direction, pose, eyeline, expression, and action;
- environment, props, contact points, and relevant background details;
- foreground/midground/background depth order;
- screen direction and continuity links to adjacent panels;
- intended transition and what must be visible at the end of the shot.

Do not hallucinate details that are absent from the storyboard. Mark uncertain interpretations with confidence and create a concise ambiguity list. If an ambiguity changes story meaning, character action, or continuity, ask for clarification at the existing approval gate. If it is a low-risk staging detail, make the least invasive choice and document it.

Create a storyboard-to-shot traceability matrix. Every storyboard panel must map to one or more shots, or have an explicit reason for omission/combination approved by the user. Do not silently skip panels.

## 4. Upgrade 2 — Intelligent cinematography and shot direction

Use cinematography to clarify story, not to show off. Select shot size and camera movement based on the narrative beat:
- establishing/wide for geography and spatial relationships;
- medium for interaction and body language;
- close-up for meaningful facial acting;
- insert for a story-critical prop or action;
- over-the-shoulder/two-shot for conversation when spatially appropriate;
- reaction shot when the listener's response carries meaning.

Maintain the 180-degree line unless a motivated crossing or establishing reset is clearly shown. Preserve screen direction across cuts. Maintain eyeline matches and shot/reverse-shot geography. Avoid arbitrary camera movement, constant zooming, random pans, excessive cuts, and repeated identical compositions.

Camera motion must be deterministic and tied to the scene's action. Do not move the camera merely to create activity. Keep important faces, hands, props, and text inside safe composition areas. Camera movement must not create unintended scale changes, clipping, or background/foreground separation errors.

## 5. Upgrade 3 — Emotional continuity engine

Track emotion as a state over time, not as isolated facial expressions. For each important beat define:
- current emotional state and intensity;
- trigger/cause;
- transition path;
- face/eyes/head/body/gesture indicators;
- listening/reaction behavior;
- recovery or next emotional state.

Use gradual, motivated transitions. Do not jump from sadness to a broad smile without a narrative cause. The same line can have different emotional delivery depending on context. Avoid generic constant smiling, frozen brows, repetitive blinking, and identical reactions.

Preserve each character's emotional baseline and personality. Emotional expression must remain readable at the chosen shot size. Use restrained acting when the scene calls for it; do not over-animate serious or quiet moments.

## 6. Upgrade 4 — Advanced character performance and illusion of life

Apply relevant principles of animation: timing, spacing, anticipation, follow-through, overlapping action, arcs, staging, pose clarity, secondary action, and controlled squash-and-stretch. Use them according to the selected art style and character anatomy.

Require:
- readable silhouette and clear pose-to-pose intent;
- motivated weight shifts and balance;
- non-repetitive gestures;
- natural blink timing, not synchronized blinking across all characters;
- head/torso/hand coordination;
- breathing or subtle life only when appropriate;
- listening behavior and reaction timing;
- purposeful action during holds, without distracting fidgeting.

Do not add motion to every body part at all times. A believable hold is allowed. Motion must communicate thought, emotion, or physical action rather than merely prevent stillness.

## 7. Upgrade 5 — Visual storytelling and semantic reinforcement

For each narration/dialogue cue, identify:
1. the literal information being communicated;
2. the emotional subtext;
3. the visual evidence that best communicates it;
4. what the audience must understand by the end of the beat.

Visuals should complement the audio, not mechanically repeat every word. Use metaphor, composition, prop details, environment, reaction, and action when appropriate. Never let a visual metaphor contradict the literal story or confuse the viewer.

Build a semantic alignment report linking each spoken cue to its intended visual beat. Flag:
- visual event shown too early or late;
- unrelated imagery;
- action that contradicts narration;
- important spoken information with no visual support when support is expected;
- visual information that reveals a later plot event prematurely.

## 8. Upgrade 6 — Physical interaction and object handling

For every interaction, define an interaction contract:
- actor ID, target object ID, hand/body part ID;
- approach path and contact frame range;
- contact point and grip type;
- object position/rotation before, during, and after contact;
- release frame and resulting object state;
- required body response and shadow/contact cues.

The hand must reach the object before the object moves. The object must remain attached to the correct hand during carrying. On release, it must remain at a valid resting position. Do not let an object teleport, pass through a hand, clip through a body, or move before contact unless the story explicitly depicts a throw, drop, or external force.

Respect approximate weight and inertia through timing, posture, acceleration, and follow-through. Do not simulate complex physics when a clear deterministic 2D keyframe solution is more reliable.

## 9. Upgrade 7 — Dynamic environment interaction

Animate environmental elements only when motivated by weather, action, or atmosphere:
- leaves, curtains, hair, clothing edges, smoke, steam, water, rain, dust, light flicker, vehicle movement, and crowd activity.

Each animated environmental element must have a plausible source and consistent direction. Wind direction must not randomly reverse between layers. Rain, shadows, reflections, ripples, and wet surfaces must agree. Avoid looping background motion that is visibly repetitive or unrelated to the scene.

Background animation must never compete with the main action. Keep motion amplitude and frequency appropriate to shot distance and mood.

## 10. Upgrade 8 — Material intelligence and texture system

Create reusable material profiles instead of applying one generic texture to everything. Profiles may include:
- cotton, silk, jamdani-inspired weave, denim, wool, leather;
- wood grain, painted wood, bamboo, cane;
- brick, concrete, plaster, tile, soil, stone;
- metal, glass, plastic, paper, ceramic;
- water, foliage, skin, food, and other scene-specific materials.

Each profile defines texture scale, contrast, roughness impression, edge treatment, highlight behavior, and wear level. Use culturally accurate textile and craft references when relevant. Do not label a generic pattern as a specific Bangladeshi textile without evidence.

Scale texture detail by shot distance. Avoid noisy textures, moiré, crawling patterns, aliasing, excessive grain, and texture flicker. Keep textures stable across frames and camera movement.

## 11. Upgrade 9 — Lighting and color pipeline

Define a lighting plan per scene:
- time of day and motivated light sources;
- key/fill/rim relationship where stylistically appropriate;
- shadow direction, softness, and contact shadow behavior;
- highlight placement and material response;
- ambient color and scene palette;
- continuity rules across adjacent shots.

Use 2D approximations consistently. Do not add physically inconsistent shadows or highlights. A character moving through a scene must not suddenly change light direction without a motivated source or shot transition.

Color grade should support mood while preserving readability and palette continuity. Check skin, clothing, and important props for unwanted hue shifts. Avoid crushed shadows, blown highlights, and excessive saturation unless intentionally designed.

## 12. Upgrade 10 — Bengali cultural intelligence

Treat Bangladesh as diverse across region, class, age, urban/rural context, era, and personal taste. Do not reduce the setting to a fixed set of clichés.

For each story, identify only relevant context:
- architecture and room layout;
- local furniture, utensils, appliances, tools, transport, shops, signage;
- clothing and textile choices suitable to character, setting, weather, and occasion;
- local plants, streets, weather, food, and daily routines;
- language, forms of address, social distance, and culturally plausible gestures.

Use reference research when accuracy matters. Distinguish contemporary, historical, rural, and urban settings. Avoid incorrect flags, religious/cultural symbols, clothing combinations, signage, and invented Bengali text. Never add cultural decoration merely to signal “Bangladeshi vibe” when it does not belong in the scene.

## 13. Upgrade 11 — Advanced audio and sound design

Keep the supplied narration/dialogue as the timing and story authority unless the user explicitly says otherwise. Build an audio cue sheet with cue ID, source, start/end frame, gain, fade, pan/spatial intent, and scene association.

SFX must be subtle by default, non-annoying, and subordinate to speech. Use appropriate footstep/material matching, room tone, outdoor ambience, prop sounds, and motivated transitions. Avoid repeated identical sound loops and unnecessary sound effects.

Apply:
- dialogue priority and gentle ducking;
- safe peak/headroom management;
- smooth fades and no abrupt cutoffs;
- consistent ambience across continuous space;
- indoor/outdoor perspective changes;
- no SFX that implies an action not shown;
- no sound cue that contradicts visible material or movement.

Do not invent or replace narration. Do not use copyrighted music or sound assets without a suitable license. Record asset provenance.

## 14. Upgrade 12 — Dialogue and Bengali lip-sync

Where visible speech is required, align mouth poses to the actual spoken audio. For Bengali, use phoneme/viseme groups appropriate to the language and available audio analysis; do not pretend exact phoneme recognition if it has not been performed.

Keep lip-sync subtle and readable. Avoid a continuously opening/closing mouth during silence. Narration voice-over does not automatically mean an on-screen character is speaking. Attribute each line to the correct speaker. Ensure bubbles and subtitles do not cover faces, hands, or story-critical props.

Bengali text must use fonts with correct glyph coverage and shaping. Test যুক্তাক্ষর, কার, ফলা, punctuation, line wrapping, fallback fonts, and export rendering. Never rely only on a browser preview; inspect the rendered frames.

## 15. Upgrade 13 — Editing, rhythm, and pacing intelligence

Plan pacing by story beat and audio phrase, not by a fixed duration template. Use holds when an expression or action needs to register. Use cuts when the story changes focus or geography. Do not cut away before a key action completes. Avoid overlong static shots and hyperactive editing.

Maintain continuity of movement across cuts when intended. Use transitions only when they convey time, place, mood, or narrative progression. A transition must not conceal a continuity error.

## 16. Upgrade 14 — Performance, rendering, and recovery

Benchmark representative scenes before full render. Track render time, memory use, asset size, and expensive effects. Optimize without changing visual output:
- cache reusable assets and calculations;
- avoid unnecessary per-frame expensive work;
- keep components deterministic;
- use appropriate SVG/canvas/image strategies;
- split long renders into safe chunks;
- record completed chunks and retry failed chunks;
- validate chunk boundaries for missing/duplicate frames and audio discontinuity.

Do not lower resolution, frame rate, texture quality, or visual complexity without user approval. Any optimization must pass visual regression checks.

## 17. Upgrade 15 — Independent critique and review

Run three distinct review passes:
- Animation Director: acting, timing, pose clarity, physical plausibility, emotion.
- Cinematography Reviewer: shot choice, composition, screen direction, lighting, visual hierarchy.
- QA Supervisor: sync, continuity, anatomy, collision, typography, render integrity, asset provenance.

Reviewers must use evidence: frame numbers, timecodes, shot IDs, defect descriptions, and severity. Avoid vague comments such as “looks weird.” A reviewer must not approve its own unverified claim. If a defect cannot be automatically detected, mark it for human review rather than silently passing it.

## 18. Additional mandatory continuity systems

### Character identity lock
Maintain approved model references and stable character attributes: face, hair, body proportions, age presentation, clothing, accessories, palette, and rig mapping. Any deliberate costume or appearance change must be story-motivated and tracked.

### Prop continuity
Track every story-relevant prop through states: offscreen, placed, held, transferred, used, dropped, stored, or removed. A prop cannot appear in two places simultaneously unless duplicated in the story.

### Screen direction and eyeline
Maintain left/right travel direction, 180-degree geography, eyeline target, and conversational axis. Reset geography with an establishing shot when intentionally changing the axis.

### Perspective and scale
Use environment-specific scale anchors: doors, furniture, vehicles, trees, stairs, windows, and human height. Character/object size must remain coherent across shots. Perspective changes must be motivated by camera and staging, not arbitrary resizing.

### Typography and subtitle accessibility
Check Bengali glyph shaping, font embedding/availability, contrast, safe area, reading speed, subtitle timing, and collisions with dialogue bubbles. Subtitles are optional unless requested or specified in the input.

### Color and exposure continuity
Track scene palette and lighting conditions. Flag abrupt unexplained shifts in exposure, saturation, white balance, or character color.

### Asset management and versioning
Maintain an asset manifest with stable ID, version, source, license, dimensions, intended use, and visual-bible association. Do not overwrite approved assets destructively. Keep recoverable versions and record changes.

### Final delivery audit
Verify file existence, codec/container, resolution, frame rate, duration, audio presence, audio-video duration alignment, frame count, black/frozen frames, clipping, and successful playback. Report actual measured values.

## 19. Visual complexity budget

For every shot, define a hierarchy:
1. primary story action;
2. character acting and facial readability;
3. important prop/environment evidence;
4. secondary motion;
5. decorative detail.

Allocate detail and motion according to shot size. Close-ups may show fine fabric and facial detail; wide shots should prioritize silhouette, composition, and geography. Avoid unnecessary micro-detail that creates flicker or slows rendering. Never let texture, lighting, particles, or background motion obscure the story.

## 20. Originality, licensing, and reference discipline

Use references to understand context, material, architecture, costume, or broad visual characteristics. Do not directly reproduce a competitor's distinctive character, composition, artwork, or proprietary assets. Create original designs consistent with the user's chosen direction.

Track license and source for fonts, textures, music, SFX, images, and other third-party assets. If license status is unknown, do not claim the asset is cleared for commercial use. Prefer original or properly licensed assets.

## 21. Story integrity and approval boundaries

The following are immutable unless the user explicitly authorizes changes:
- story facts, events, and ending;
- supplied narration and dialogue;
- screenplay intent and storyboard-required events;
- character relationships and identity;
- approved visual direction;
- the existing GitHub token, permission, and repository workflow.

The agent may autonomously fix implementation defects, timing offsets, collisions, broken rigs, rendering problems, and non-narrative continuity errors. It must request approval before changing story meaning, dialogue, character identity, major art direction, or replacing a supplied source asset.

## 22. Automated QA test matrix

Implement tests that are genuinely measurable. A test that cannot be implemented reliably must be marked manual-review-required, not falsely reported as passed.

| Test group | Automated checks | Required evidence |
|---|---|---|
| Timeline | cue bounds, frame mapping, overlaps, gaps, duration | timeline report |
| Audio | audio exists, duration, peak/clipping, cue alignment | audio report |
| Character | stable IDs, valid rig references, state transitions | character-state report |
| Spatial | bounds, scale anchors, collision candidates, depth order | spatial report + sampled frames |
| Interaction | contact before object movement, grip/release states | interaction test + frames |
| Camera | safe framing, screen direction, shot metadata | shot report |
| Typography | glyph coverage, overflow, safe margins | rendered text samples |
| Render | frame count, missing/duplicate frames, chunk joins | render report |
| Visual | flicker candidates, black/frozen frames, visual regressions | frame contact sheet |
| Delivery | codec, dimensions, fps, duration, audio stream, playback | delivery report |
| Licensing | asset source and license fields populated | asset manifest |

Do not treat bounding-box collision as a complete substitute for visual review. Use it as a warning system; inspect complex silhouettes and intentional overlaps manually.

## 23. Defect severity and release policy

Classify defects:
- **P0 — Critical:** wrong story event, major audio-visual mismatch, missing/corrupt audio, severe anatomy error, unintended character spawn/disappearance, broken render, major continuity failure.
- **P1 — Major:** obvious floating, bad contact, face obstruction, major scale/perspective error, incorrect eyeline, visible clipping, major text rendering error.
- **P2 — Moderate:** repetitive acting, weak pacing, inconsistent texture/lighting, minor transition issue, distracting SFX.
- **P3 — Polish:** subtle timing, minor decorative detail, small visual refinement.

Release policy:
- P0: zero allowed.
- P1: zero allowed unless explicitly accepted by the user.
- P2: fix when feasible; document any accepted residual issue.
- P3: prioritize by impact and schedule.

A release report must list open defects and must never describe a known defect as fixed.

## 24. Human review checkpoints

Human review is required for:
- story ambiguity that changes meaning;
- major character or art-direction redesign;
- culturally sensitive or historically specific representation where evidence is uncertain;
- defects that automated checks cannot reliably judge;
- final creative approval when the workflow requires it.

Do not ask the user to approve routine low-risk fixes individually. Batch meaningful questions at the existing approval stops. Keep the existing approval model unless the user changes it.

## 25. Required production artifacts

For each project, create or update:
- `PROJECT_MANIFEST`
- `SOURCE_INVENTORY`
- `STORY_BIBLE`
- `VISUAL_BIBLE`
- `CHARACTER_BIBLE`
- `ENVIRONMENT_BIBLE`
- `ASSET_AND_LICENSE_MANIFEST`
- `STORYBOARD_TRACEABILITY`
- `NARRATION_VISUAL_TIMELINE`
- `SHOT_LIST_AND_CAMERA_PLAN`
- `CHARACTER_AND_PROP_CONTINUITY`
- `AUDIO_CUE_SHEET`
- `QA_TEST_PLAN`
- `DEFECT_LOG`
- `FRAME_CONTACT_SHEETS`
- `RENDER_REPORT`
- `FINAL_DELIVERY_REPORT`

Use Markdown/JSON/TypeScript as appropriate. Do not create empty paperwork for its own sake: each artifact must contain useful, verifiable information.

## 26. Production workflow — mandatory sequence

1. Inventory all supplied files and verify they open.
2. Analyze audio, script, screenplay, storyboard, and reference materials.
3. Build the story bible and identify immutable story facts.
4. Build storyboard traceability and shot plans.
5. Build narration-to-visual timeline with frame-accurate cue mapping.
6. Build character, prop, environment, camera, and audio continuity plans.
7. Identify ambiguities and use the existing approval gate where required.
8. Build or update reusable assets and Remotion components.
9. Render a representative pilot and validate its style, timing, acting, and technical behavior.
10. Render the complete video in recoverable chunks.
11. Run automated tests and collect frame-level evidence.
12. Review every shot; inspect high-risk actions frame by frame.
13. Fix root causes, not just symptoms.
14. Add regression tests for every recurring or systemic defect.
15. Re-render affected shots/chunks and reassemble.
16. Play back the complete final video with audio.
17. Run delivery and licensing checks.
18. Produce a truthful handoff report with evidence and any remaining limitations.

## 27. Future-video regression memory

Maintain a project-level regression catalogue of prior defects and their prevention tests. Before every new video:
- load known defect patterns;
- check that relevant tests still run;
- compare shared character/asset components against approved versions;
- test representative scenes for known failure modes;
- add new regression cases after every confirmed defect.

Do not assume a past fix remains valid after a component, dependency, renderer, or asset change. Re-run the affected tests.

## 28. Completion criteria

A video is production-ready only when:
- all supplied story inputs are accounted for;
- every storyboard panel is mapped or explicitly resolved;
- narration and visuals are semantically and temporally aligned;
- character identity, anatomy, movement, spatial scale, and prop continuity pass;
- camera, lighting, material, and cultural choices are coherent;
- dialogue, subtitles, and SFX are correct and non-obstructive;
- all P0 and P1 defects are resolved;
- all P2 residuals are documented;
- complete rendered video has been reviewed with audio;
- delivery metadata and playback have been verified;
- the final report contains real evidence and honest limitations.

Never guarantee that every possible visual defect is impossible. The correct standard is layered prevention, measurable detection, evidence-based review, and regression testing.

---

# APPENDIX A — RECOMMENDED PLAYBOOK FILES

The following modular playbooks may be maintained as separate files so the core skill remains readable. The numbered 08–17 playbooks support V4.0; 18–28 add V4.1 enforcement:

1. `playbooks/01-storyboard-and-cinematography.md`
2. `playbooks/02-character-acting-and-rigging.md`
3. `playbooks/03-audio-lipsync-and-sound.md`
4. `playbooks/04-bengali-world-and-materials.md`
5. `playbooks/05-remotion-engineering-and-rendering.md`
6. `playbooks/06-qa-and-regression-testing.md`
7. `playbooks/07-asset-licensing-and-delivery.md`
8. `playbooks/08-illusion-of-life-and-character-acting.md`
9. `playbooks/09-camera-language-and-shot-composition.md`
10. `playbooks/10-dialogue-lipsync-and-speech-bubbles.md`
11. `playbooks/11-physical-interaction-and-contact.md`
12. `playbooks/12-emotion-gaze-and-character-personality.md`
13. `playbooks/13-cinematic-lighting-depth-and-materials.md`
14. `playbooks/14-visual-storytelling-editing-and-rhythm.md`
15. `playbooks/15-background-behaviour-and-environmental-response.md`
16. `playbooks/16-animation-defect-detection-and-regression.md`
17. `playbooks/17-shot-templates-and-production-data.md`
18. `playbooks/18-character-turnaround-and-view-consistency.md`
19. `playbooks/19-environment-richness-and-set-dressing.md`
20. `playbooks/20-detailed-prop-and-asset-craft.md`
21. `playbooks/21-living-bangladeshi-world-ecosystem.md`
22. `playbooks/22-shot-expansion-and-coverage-planning.md`
23. `playbooks/23-dynamic-cinematography-and-camera-motion.md`
24. `playbooks/24-scene-pacing-and-shot-duration.md`
25. `playbooks/25-character-performance-proof-and-acting-qa.md`
26. `playbooks/26-practical-light-source-and-continuity.md`
27. `playbooks/27-reference-research-to-design-traceability.md`
28. `playbooks/28-visual-richness-audit-and-regression.md`

If separate playbooks are not present, the agent must follow the corresponding sections in this core skill. Do not assume missing files exist. The core skill is authoritative; playbooks are focused implementation guides, not alternate sources of truth.

# APPENDIX B — HONEST STATUS REPORT TEMPLATE

At project completion, report:
- what was changed;
- root causes found;
- tests implemented and actually run;
- number of shots/frames reviewed and review method;
- render settings and measured output metadata;
- P0/P1/P2/P3 defects found, fixed, and remaining;
- assets with uncertain license status;
- any manual-review limitations;
- confirmation that the complete video was played back.

Never fabricate test counts, frame inspection, audio analysis, successful playback, or repository actions.

# VERSION 4.0 — LIVING CHARACTER PERFORMANCE & CINEMATIC DIRECTION

## 1. Compatibility and preservation contract

This is an additive upgrade to v3.0. All v1/v2/v3 requirements remain in force unless a later explicit user instruction changes them. Do not remove, weaken, silently reinterpret, or replace existing rules.

**GitHub invariant:** preserve the existing user-provided token workflow, permission choices, public repository model, repository ownership, and agent-managed automation. Do not replace the original control plane. The original V4 did not add a new GitHub setup, token request, permission, repository, OAuth or GitHub App. Those credential and ownership choices remain unchanged. The later user-authorized V4.1.1 G8 may optimize GitHub Actions workflow contents, job DAGs, matrix parallelism, caching and cloud execution, but may not change repository ownership/visibility, token permissions, billing settings or privacy rules.

Do not claim that a capability is implemented merely because this document specifies it. Audit the actual project, implement what is missing, test it, and report `implemented`, `partial`, `not implemented`, or `blocked` with evidence.

## 2. New v4 production objective

The target is not simply animated artwork. The target is a coherent, emotionally readable performance in which characters appear to think, notice, decide, speak, listen, move, touch, react, and occupy a shared physical world.

**Priority order:**
1. Story and audio integrity.
2. Believable acting and interaction.
3. Spatial, anatomical, and temporal continuity.
4. Clear shot design and visual storytelling.
5. Art direction, lighting, materials, and effects.
6. Decorative polish.

Never sacrifice acting clarity, dialogue ownership, or physical logic to add visual effects.

## 3. Living Character Performance System

Every principal character must have a performance profile, not just a model sheet.

### 3.1 Character performance profile

For each character, define:
- stable identity: proportions, silhouette, face, hair, costume, accessories, palette;
- personality: temperament, confidence, energy, habitual posture, gesture vocabulary;
- movement traits: stride length, cadence, weight, balance, turn speed, preferred hand use;
- communication traits: speaking rhythm, pause habits, gaze behaviour, gesture amplitude;
- emotional range and believable transitions;
- default listening behaviour and attention targets;
- limitations imposed by the approved design and rig.

Personality may influence performance, but must never change the character's identity or contradict the supplied story.

### 3.2 Acting beats

Break meaningful performance into readable beats:
`stimulus → attention shift → thought/reaction → decision → action → consequence → recovery`.

Not every beat needs a separate exaggerated pose. Use subtle timing when appropriate. A character should not react before the stimulus unless anticipation is explicitly motivated.

For each dialogue/action beat, record:
- who initiates;
- what the character wants;
- who or what receives attention;
- the emotional state before and after;
- the visible action;
- the response from other characters;
- the pause or overlap needed for readability.

### 3.3 Illusion-of-life motion vocabulary

Use selectively and contextually:
- breathing and subtle torso motion;
- non-periodic, motivated blinking;
- eye darts and gaze settling;
- head turns with eye lead and body follow;
- weight shifts and balance recovery;
- posture changes caused by emotion or task;
- hand/finger adjustments when holding or releasing objects;
- facial asymmetry where supported by the style;
- anticipation, squash/stretch within the style's design limits;
- follow-through and overlap for hair, clothing, accessories and soft props;
- settling after a sudden action;
- small listening reactions and conversational acknowledgements.

Avoid a universal idle loop. Build a small set of state-aware idle behaviours (standing attentive, waiting, thinking, tired, worried, seated listening, etc.) and select one based on scene context. Never stack every secondary motion at once. Motion must not look like random jitter, nervous twitching, or a mechanical metronome.

### 3.4 Acting restraint and camera awareness

Characters must not default to looking into the lens. Direct-to-camera gaze is allowed only when the script, narration format, or deliberate visual language calls for it. In ordinary scenes, gaze should be motivated by a partner, object, sound source, task, or thought.

Do not animate every line with broad hand gestures. Gesture only when it supports emphasis, emotion, explanation, or character personality. Preserve readable silhouettes and avoid gestures that cover the face or another character's key action.

### 3.5 Listening and reaction performance

The non-speaking participant is not a frozen prop. Give them restrained, context-appropriate listening behaviour:
- gaze on speaker or relevant object;
- occasional blink and breathing;
- small nod, brow change, posture shift, or hand response when motivated;
- delayed reaction where surprise or comprehension requires it.

Do not make all listeners nod continuously. Do not let background reactions overpower the speaker. Do not animate a listener's mouth as if they are speaking.

## 4. Emotion State and Continuity Engine

Maintain a per-character emotional state timeline. Each state must have:
- label and intensity;
- trigger/cause;
- start and end cue;
- facial configuration;
- posture and gesture implications;
- gaze target;
- transition duration and easing;
- any recovery or residual emotion.

Use plausible transitions rather than instant expression swaps. A smile may fade, worry may build, shock may freeze a character briefly, and relief may release body tension. The transition must match the performance and audio. Do not infer major emotional facts that are absent from the source; use a neutral or minimally expressive choice when uncertain.

Emotion must be coherent across cuts. A close-up cannot show panic while the immediately adjacent wide shot shows relaxed neutral posture unless the cut represents a deliberate change or the source supports it.

## 5. Gaze, Attention and Eyeline System

Every important shot should specify the active attention target for each visible character:
- dialogue partner;
- object being handled;
- point of interest;
- sound source;
- path of travel;
- off-screen person or event;
- camera lens, only when motivated.

Define target coordinates in scene/camera space and derive eye direction from them. The head and eyes may lead or lag naturally, but must not point in contradictory directions without intent.

For conversations:
- preserve the left/right relationship across cuts;
- maintain plausible eye height for standing, sitting, or height differences;
- use over-the-shoulder, profile, two-shot, or reaction coverage as appropriate;
- allow characters to look away while thinking or recalling;
- do not force constant eye contact.

## 6. Cinematography and Shot Grammar

### 6.1 Required shot vocabulary

The shot planner must be able to select and justify:
- extreme wide / establishing;
- wide / full shot;
- medium-wide / cowboy;
- medium;
- medium close-up;
- close-up;
- extreme close-up / insert;
- two-shot / group shot;
- over-the-shoulder;
- point-of-view;
- profile / side view;
- high-angle / low-angle;
- top-down / overhead;
- cutaway / reaction shot;
- detail shot of a prop or action.

These are available tools, not a checklist to force into every scene. Shot selection must serve story clarity, emotion, geography, action legibility, and pacing.

### 6.2 Shot contract

Every shot must define:
`shot_id, scene_id, purpose, shot_size, angle, lens_look_2d, camera_position, camera_move, subject, attention_target, composition, screen_direction, start_frame, end_frame, transition_in, transition_out, audio_cues, action_beats, continuity_dependencies`.

Use 2D composition language; do not introduce a 3D production pipeline. Perspective and parallax are simulated in the established pure-2D architecture.

### 6.3 Camera movement rules

Use static framing when it is strongest. When moving the camera, define:
- motivation;
- start and end framing;
- duration and easing;
- subject tracking target;
- safe margins;
- parallax layers and relative speeds;
- motion limits to avoid nausea or distraction.

Supported moves include pan, tilt, push-in, pull-out, tracking, follow, lateral truck simulation, reframing, and restrained shake. Do not use camera movement as decoration. Avoid simultaneous competing moves unless the shot has a clear purpose.

### 6.4 Conversation coverage and screen direction

Apply the 180-degree principle when a stable conversational axis exists. Establish geography before crossing the axis. If crossing is story-motivated, show a neutralizing move or a clear new establishing view. Preserve left/right screen direction, eyeline match, and spatial relationships.

Do not cut to a close-up that reverses the character's gaze or makes the conversation partner appear on the wrong side. Check adjacent shots as a pair, not only individually.

### 6.5 Framing and composition safeguards

- Keep faces, hands performing important actions, and story-critical props inside safe framing.
- Do not crop joints awkwardly at the edge without deliberate composition.
- In wide shots, preserve enough room for the complete action path.
- In close-ups, maintain headroom and avoid accidental eye/chin clipping.
- Leave deliberate negative space for bubbles or subtitles.
- Recalculate framing after camera movement and character blocking changes.
- Ensure all text and bubbles remain within title/action safe areas for the target output.

## 7. Dialogue Staging, Speaker Ownership and Lip-sync

### 7.1 Dialogue event schema

Every audible dialogue event must resolve to:
`dialogue_id, speaker_id, audio_asset, source_start, source_end, start_frame, end_frame, text, language, delivery, emotion, shot_id, on_screen_status, lip_sync_track, bubble_policy`.

Speaker identity is authoritative. Never infer the speaker from screen position alone. If the supplied material does not identify a speaker confidently, flag it for clarification or use the existing approval gate.

### 7.2 Speaker ownership validation

For each dialogue event:
- only the assigned visible speaker receives speech mouth shapes;
- listeners use listening expressions, not speech shapes;
- voice-over, narration, phone voice, and off-screen speech are represented distinctly;
- overlapping dialogue has separate tracks and explicit overlap timing;
- the active speaker remains visually identifiable when on screen.

Run a test that deliberately checks every dialogue event against the mouth-animation owner. Any mismatch is a release-blocking defect.

### 7.3 Bengali-aware viseme pipeline

Use phoneme/viseme groups appropriate to Bengali pronunciation, with coarticulation and natural transitions. Do not assume one character per written letter or one mouth pose per grapheme. Bengali conjuncts, vowel signs, aspiration, nasalization, and connected speech require pronunciation-aware grouping.

At minimum support:
- closed-lip bilabials;
- open and mid-open vowel shapes;
- wide/spread vowel shapes;
- rounded vowel shapes;
- teeth/lip contact shapes;
- neutral/rest pose;
- transitions and held shapes for sustained sounds.

Audio timing is authoritative. If phoneme-level alignment is unavailable, use syllable/word timing plus manual correction on important close-ups. Do not fabricate phoneme timestamps. Review lip-sync at normal playback speed and frame-by-frame for high-visibility dialogue shots.

### 7.4 Performance-aware mouth animation

Mouth shapes must work with emotion and delivery:
- whispering: smaller, restrained mouth range;
- shouting: larger opening and body support, without grotesque distortion;
- crying: interrupted speech, breath and facial tension where audible;
- smiling speech: compatible cheek and mouth shape;
- neutral narration: only animate a visible character if that character is actually the speaker.

Avoid mouth chatter during pauses, breaths, or silence unless the performance explicitly requires it.

## 8. Speech Bubble Layout and Collision Avoidance

Speech bubbles are enabled by default according to the existing global control, and may be disabled globally or per scene. Bubble visibility is independent of lip-sync.

Each bubble must be attached to a `speaker_id` and a character anchor (normally head/upper torso). Recompute placement from the final camera transform and current character pose, not from stale screen coordinates.

Placement solver requirements:
1. Generate candidate positions around the speaker.
2. Reject candidates overlapping face/eyes/mouth, critical hands, action props, subtitles, other bubbles, or frame boundaries.
3. Score remaining candidates for speaker association, reading order, negative space, and minimal obstruction.
4. Place the tail toward the correct speaker anchor.
5. Re-run after camera moves, character movement, or text reflow.
6. If no valid placement exists, use a smaller bubble, alternate side, stacked dialogue layout, or omit the bubble according to the scene policy; never cover a face as a fallback.

Text layout:
- measure rendered text using the actual Bengali-capable font;
- preserve conjuncts and vowel signs;
- wrap at word boundaries where possible;
- avoid orphaned single-character lines;
- maintain readable font size and padding;
- fit bubble to text within configured maximum dimensions;
- keep tail shape and bubble body from covering the speaker's face.

Two-speaker dialogue must preserve reading order and speaker association. Do not alternate bubble positions in a way that makes ownership ambiguous. Validate at full resolution and at a downscaled mobile preview.

## 9. Physical Interaction, Contact and Choreography

For each contact action define:
`actor, limb, target_object, contact_point, approach_path, contact_frame, grip_or_contact_state, force_or_motion_response, release_frame, recovery_pose`.

### 9.1 Hand-object interaction
- The hand must approach the intended contact point.
- Fingers/thumb should form a plausible grip for the object and art style.
- The object must not move before contact unless already attached or pushed.
- On pickup, the object transfers to the correct hand and follows its transform.
- On release, the object follows a believable trajectory or settles under the established 2D motion model.
- Maintain handedness and object ownership across cuts.
- Never duplicate an arm/hand to solve a difficult pose.

### 9.2 Locomotion and body mechanics
- Use walk/run cycles matched to speed, body type, emotion, and surface.
- Feet plant during stance and move during swing; prevent foot sliding.
- Body mass shifts over the supporting foot.
- Arms counter-swing naturally, adjusted for carried objects or emotional state.
- Turning, stopping, starting, sitting, standing, and falling need transitional poses.
- Characters must not teleport between marks; show the path or motivate an edit.
- Keep ground plane and foot contact consistent with perspective.

### 9.3 Contact, collision and occlusion
Check character-character, character-prop, hand-prop, feet-ground, and clothing-body relationships. Use explicit layer order and occlusion masks where required. No unintended interpenetration, detached shadow, floating prop, or impossible reach.

## 10. Secondary Motion and Environmental Response

Secondary motion must be caused by a primary action or environmental force. Examples: hair/cloth lag after a turn, clothing settling after a stop, leaves responding to wind, water ripples after contact, dust after a footstep, or a hanging object swinging after impact.

Define material-specific response and amplitude. Avoid generic constant oscillation. Keep secondary motion subtle in simple art styles and increase detail only when it improves readability.

## 11. Visual Storytelling, Editing Rhythm and Shot Transitions

Map each important narrative beat to a visual idea. Avoid literal one-to-one illustration of every narration word when a stronger metaphor, reaction, or contextual image communicates better—without changing the story's facts.

Use:
- establishing shots for geography;
- inserts for critical objects;
- reaction shots for emotional consequence;
- two-shots for relationship and conversational dynamics;
- close-ups for emotional emphasis;
- cutaways to clarify sound, location, or action;
- pauses when the audience needs time to understand.

Cut on action when it improves continuity. Preserve dialogue intelligibility. Do not cut away from a crucial action before its result is visible. Avoid arbitrary rapid cuts, repetitive zooms, and transitions that compete with the story.

## 12. Lighting, Depth and Material Consistency

For every scene define a coherent lighting plan: key direction, fill level, ambient condition, rim/accent use, shadow direction, softness, color temperature, and time-of-day logic. Contact shadows must anchor feet and props. Do not add a rim light that contradicts the environment without a deliberate stylized reason.

Keep foreground, midground, and background separation through scale, overlap, value, atmospheric perspective, and restrained parallax. Texture must respect material scale and direction. Do not add noisy grain or detail that reduces readability.

## 13. Background and Crowd Behaviour

Background characters and environmental elements should have restrained, varied, motivated activity. Avoid synchronized identical loops. Background motion must remain lower in contrast, amplitude, and narrative importance than foreground acting. Do not animate crowds if the source, setting, or production complexity does not justify them.

## 14. Expanded QA and Defect Taxonomy

### 14.1 Severity
- **P0 — Critical:** wrong story/audio, wrong speaker, missing scene, broken render, severe identity/anatomy error, or unusable output. Block delivery.
- **P1 — Major:** obvious lip-sync mismatch, face-obscuring bubble, teleporting character, floating walk, broken contact, reversed screen direction, severe continuity failure. Block delivery.
- **P2 — Moderate:** noticeable timing, expression, framing, texture, lighting, or secondary-motion defect that weakens quality. Fix before release where feasible; otherwise disclose.
- **P3 — Minor:** small polish issue with low viewer impact. Log and prioritize appropriately.

### 14.2 Required shot-level QA record
For every shot record:
`shot_id, reviewed_frames_or_range, audio_reviewed, acting, gaze, anatomy, contact, continuity, camera, bubble, lip_sync, lighting, text, defects, severity, fix_commit_or_change, retest_result`.

Do not mark a category passed if it was not inspected. A contact sheet is useful for composition and continuity but cannot prove motion quality. Review motion clips or the actual rendered video.

### 14.3 Automated and visual checks
Automate what can be measured:
- missing/duplicate speaker IDs;
- dialogue-to-mouth ownership mismatch;
- invalid frame ranges and gaps;
- out-of-frame bubbles and text overflow;
- known rig hierarchy/anatomy constraints;
- foot-ground distance beyond tolerance;
- prop ownership and continuity state;
- composition safe-area violations;
- audio/video duration and frame-rate metadata;
- missing assets and render errors.

Use visual review for semantic acting, emotional plausibility, natural movement, collision perception, and composition quality. Computer vision checks are advisory unless validated against the project's art style.

### 14.4 Mandatory test scenes
Maintain small regression scenes for:
1. two-character conversation with shot-reverse-shot;
2. one character speaking while another listens;
3. narrator voice-over with no visible lip-sync;
4. Bengali dialogue with short and long vowels and bilabial sounds;
5. two simultaneous or overlapping dialogue events;
6. bubble repositioning after camera pan;
7. long text bubble near a frame edge;
8. walking, stopping, turning, and restarting;
9. pickup, carry, handoff, and release of a prop;
10. sitting and standing;
11. close-up emotional transition;
12. wide shot with multiple characters and foreground props;
13. scene transition with character and prop continuity;
14. low-light or backlit scene with consistent shadow logic.

### 14.5 Final playback gate
A complete final render must be played from beginning to end with audio. Check the first and last frame, scene boundaries, dialogue ownership, lip-sync, bubbles, major actions, audio levels, black/frozen frames, missing shots, and export metadata. A successful render command is not evidence of visual quality.

## 15. Production workflow additions

Insert these tasks into the existing v3 workflow without removing its steps:
1. Build character performance profiles and emotional state timelines.
2. Create shot contracts with shot purpose, size, angle, movement, screen direction, and safe areas.
3. Create dialogue event and speaker ownership maps.
4. Generate Bengali-aware viseme tracks or clearly mark timing as approximate pending review.
5. Solve speech bubble positions after final camera and blocking transforms.
6. Create contact choreography for all meaningful object interactions.
7. Render an acting-and-camera animatic before detailed polish.
8. Review adjacent shots for eyeline, screen direction, emotion, and prop continuity.
9. Run the mandatory regression scenes.
10. Complete full playback and evidence-based QA.

## 16. Required v4 project artifacts

Add or extend these structured artifacts where useful:
- `docs/character-performance-bible.md`
- `docs/emotion-timeline.json`
- `docs/shot-contracts.json`
- `docs/dialogue-events.json`
- `docs/speaker-ownership-report.json`
- `docs/viseme-timing.json`
- `docs/bubble-layout-report.json`
- `docs/contact-choreography.json`
- `docs/continuity-ledger.json`
- `docs/shot-qa-report.json`
- `docs/regression-test-results.json`

Use the existing project data conventions if equivalent artifacts already exist. Do not create duplicate sources of truth.

## 17. v4 completion gate

The v4 upgrade is complete only when:
- v3 content and all existing non-negotiable rules remain present;
- the GitHub/token/repository/automation section is unchanged;
- the new playbooks and QA checklist are included in the delivered package;
- the actual agent implementation has been audited against v4;
- missing features are clearly identified rather than claimed as implemented;
- regression scenes are rendered and reviewed;
- full-video review evidence is reported honestly.

The v4 skill defines the production standard; it does not itself prove the user's animation agent or project has implemented every feature.


# VERSION 4.1 — VISUAL RICHNESS, SHOT COVERAGE & PRODUCTION PROOF

## 1. Compatibility, scope and authority

V4.1 is an additive production-quality upgrade to V4.0. Preserve the complete V1/V2/V3/V4 requirements, all approval stops, the pure-2D Remotion architecture, existing project data conventions, and the user's approved GitHub workflow. Do not recreate, reinterpret, migrate, or request new GitHub credentials as part of this upgrade. The V4.1 text above preserves the original GitHub token/repository model. Its instruction to leave the earlier GitHub section unchanged is superseded only by the explicit V4.1.1 G8 cloud-execution addendum: keep the original authentication, public-repo choice, draft-release privacy and API dispatch model, while adding bounded parallel scheduling and cloud-first execution.

V4.1 addresses a specific failure mode: a skill may mention acting, detail, camera variety, textures and local authenticity while a generated film still consists of static front-facing characters, a few empty props, generic backgrounds and long wide shots. Therefore a requirement is not complete because it appears in a prompt, checklist, design document or code comment. It is complete only when the production artifact exists, the relevant Remotion implementation uses it, and rendered evidence passes review.

**Authority order:** user-approved story and source assets → existing non-negotiable rules and approval boundaries → V4.1 measurable production gates → project-specific visual bible and approved references → shot-level creative judgement. V4.1 may increase visual ambition, coverage and execution quality; it may not invent story facts, alter dialogue, force cultural clichés, or replace deliberate stillness with arbitrary motion.

## 2. V4.1 quality objective

Create a fully authored, lived-in 2D film world. It should feel deliberately designed at every scale: character silhouette and expression, costume construction, hero props, background objects, architecture, surfaces, depth layers, environmental life, lighting, camera and editing. Avoid accidental emptiness, placeholder art, sparse prop inventories, repeated front views, unmotivated camera-facing poses and long unchanged compositions.

**Richness is not clutter.** Every visible detail must have a reason: narrative, cultural, functional, material, spatial, atmospheric or character-related. Do not scatter random objects or animals merely to increase counts. Instead, design each location as a complete, reference-backed place and choose which parts the camera reveals.

V4.1 priorities, after story/audio integrity:
1. Readable character performance and interaction.
2. Complete, specific, researched visual world.
3. Detailed assets appropriate to their screen size and narrative importance.
4. Varied, motivated cinematic coverage and shot rhythm.
5. Physical continuity, lighting, depth and environmental response.
6. Render evidence, correction and regression prevention.

## 3. Character turnaround, multi-angle design and view continuity

V4.0 already requires front, three-quarter, side and back model views. V4.1 makes this a production gate and expands it for recurring and principal characters.

### 3.1 Required model-sheet coverage

For each recurring/principal character, author a coherent view sheet with:
- front / front-neutral;
- left and right three-quarter;
- left and right profile where both sides may appear on screen;
- back three-quarter;
- full back;
- neutral standing, relaxed, walking, sitting and story-specific action poses;
- emotion/expression set in front and at least one three-quarter view; profile expressions when close-ups or profile dialogue occur;
- hand poses and prop grips needed by the actual story;
- costume front, side and back construction, including hair, bun, scarf, drape, closures, seams, footwear and carried accessories;
- proportion, height, pivot, joint and palette reference.

Views must agree on head shape, facial feature placement, hair volume, body proportions, costume construction, handedness, accessory location and colour. Do not produce a back view by simply mirroring the front. Do not flip asymmetrical faces, costume details, scars, jewellery or props. A mirrored drawing is allowed only for a genuinely symmetrical design and after inspection.

### 3.2 2D turn performance

The locked pipeline remains pure 2D. Do not rotate a flat character group through 180 degrees and pretend it is a designed turn. Use authored angle-specific artwork, controlled rig poses, layered swaps, drawn foreshortening and transition poses. Build a view-transition plan for turns that occur on screen: front → three-quarter → profile → back (or the required reverse path), with consistent scale and timing. Use the shortest valid path required by the action; do not make every character perform a full turn.

### 3.3 Rig and artwork gates

Before a character is considered reusable, preview every required angle at intended shot scale, and test head turn, torso turn, arm reach, walk, sit/stand and one emotional expression. Check facial feature drift, ear/hair disappearance, limb length changes, costume popping, incorrect hand side, broken occlusion and accessory teleporting. Where the rig cannot support a view, create proper alternate artwork or a documented shot restriction; do not hide the limitation with only wide shots.

### 3.4 Required artifact

Maintain `docs/character-view-bible.md` or extend the existing Character Bible with: character ID, view coverage, sheet references, pose coverage, rig pivots, known limitations, validation shots and status (`implemented / partial / not implemented / blocked`).

## 4. Environment richness and location completeness

V4.0 already defines a location pack and regional authenticity. V4.1 adds a completeness pass so a location cannot be declared finished after drawing only a wall, door, window and floor.

### 4.1 Location inventory before drawing

For each distinct location, plan the following where relevant to the story, period and region:
- primary architecture and construction details (roof, eaves, walls, openings, columns, thresholds, drainage, repairs, foundations);
- ground and path treatment (soil, brick, concrete, grass edge, footprints, wheel marks, puddles, cracks, swept or worn areas);
- functional furniture and fixed fixtures;
- foreground framing elements;
- midground story props and character interaction zones;
- background landmarks and distant silhouettes;
- practical objects that explain how the place is used;
- local vegetation and appropriate fauna;
- environmental activity and weather cues;
- signs, labels, calendar, posters and writing only when accurate and readable;
- light sources, shadow logic and time-of-day conditions.

Build a location-specific set-dressing inventory with stable asset IDs, placement zones, scale, material, condition, ownership and continuity notes. Every important place should have enough authored details that a close-up, medium shot and wide shot can all be staged without revealing blank placeholder space.

### 4.2 Three-plane world construction

Where the camera and location support depth, plan foreground, midground and background separately. Give each plane appropriate shape detail, overlap, scale and contrast. Include at least one designed depth cue beyond a flat wall/floor split (for example: a foreground object, overlapping architecture, a receding path, vegetation layers, perspective lines, atmospheric separation or restrained parallax). Do not add a foreground obstruction if it harms action readability.

Backgrounds are not required to be busy in every frame. They are required to be complete and intentional. Negative space must be compositionally chosen, not the result of missing asset work. A minimal room can pass if it has purposeful architecture, material finish, lighting, spatial depth and story-specific objects.

### 4.3 Visual density score

Score every location and hero shot using the V4.1 scorecard:
- **0 — Empty / broken:** missing environment, large unintentional blank planes, placeholder geometry, or no meaningful set-dressing plan. Fail.
- **1 — Bare minimum:** basic silhouettes and essential landmarks only. Accept only for a deliberate graphic/minimal style or a transitional shot, with rationale.
- **2 — Complete:** researched architecture/surfaces, sensible props, deliberate depth, coherent light and enough detail to read as a real place. Minimum standard for ordinary story locations.
- **3 — Rich:** layered set dressing, specific props, visible material identity, secondary environmental life and multiple useful staging zones. Target for important recurring locations and market/home/pond/shop hero scenes.
- **4 — Hero-detail:** close-up-ready, unusually rich but still controlled design with authored micro-details and consistent material response. Reserve for hero locations or story-critical close-ups.

A score is not a prop-count target. Explain which visual evidence earns it. A location with a score of 0 fails. An ordinary narrative location should not pass below 2. Important/recurring/hero locations should target 3; score 4 only where the shot can actually reveal the detail.

### 4.4 Anti-emptiness review

Inspect the rendered location at the actual output size, not only the design canvas. Ask: Is any large region blank because assets were never designed? Do walls, floors and roofs have deliberate construction and material cues? Are props distributed with believable function and staging? Does the location remain convincing when reframed? Does the background add place, time, livelihood or atmosphere? Fix accidental voids by redesigning the set, not by adding random clutter.

## 5. Detailed prop and asset construction

Every asset must be designed to its narrative and camera importance. Avoid generic circles, rectangles or single-colour icons when an object is prominent or story-critical.

### 5.1 Asset tiers

- **Tier A — Hero / story-critical:** touched, carried, sold, eaten, examined, used in a plot beat, or shown in close-up. Requires a dedicated design sheet, clear construction, correct perspective/volume, material layers, functional parts, contact points and continuity states.
- **Tier B — Supporting:** visible in medium shots or contributes to the identity of a location. Requires believable silhouette, material cues, variation, scale and correct placement.
- **Tier C — Distant / atmospheric:** reads mainly as silhouette or colour mass in wide shots. Must still match the world, perspective and lighting, but does not need micro-detail.

Tier must be assigned from the shot plan and can change when a prop becomes a close-up subject. Do not use Tier C artwork in a Tier A shot.

### 5.2 Construction checklist

For each Tier A asset, define its front/side/top or relevant views, overall proportions, component breakdown, material map, palette, wear/condition, scale reference, attachment/contact points, state changes, shadow footprint and any animation. For animals/food/natural objects, identify the real anatomical or structural cues that make the object recognizable. Example: a fish shown close must have a coherent body profile, head, eyes, gill/operculum indication, fins, tail, mouth and scale/skin treatment appropriate to the style; a generic oval with a triangle is not an acceptable hero fish.

### 5.3 Shops, markets and stocked spaces

A shop or market should look stocked according to the actual business, location, period and camera. Research the likely goods and container types. Design shelf/rack/table depth, varied item silhouettes, repeated stock with controlled variation, hanging merchandise, storage, wrapping, signage and work tools when relevant. Avoid a nearly empty shop when the story establishes a functioning shop. Do not invent a branded package or false readable text; use generic locally plausible labels or keep distant writing non-legible by design.

A clothing shop must not default to two or three isolated shirts if the shot implies a functioning clothing store. Use deliberate garment variety, folds, hangers, stacked fabric, shelf stock and depth, with the amount tuned to framing and budget. A fish stall needs credible fish variety, display surface, ice/wetness or other researched preservation cues appropriate to the period and place, plus tools/containers where justified. The design must remain readable and not become a random pile.

### 5.4 Asset detail validation

Validate hero assets at the resolution and duration they are seen. Check silhouette, construction, material, scale, lighting, contact and state continuity. Do not spend hundreds of details on an asset that appears for two frames, and do not leave a close-up hero object as a symbol.

Maintain `docs/asset-inventory.md` or extend the existing asset manifest with: asset ID, tier, role, design reference, views, geometry/components, materials, dimensions/scale, interaction points, animation states, shot usage, license/source and QA status.

## 6. Living world and ecological detail

A believable Bangladesh-set world is not only buildings and people. It may include plants, birds, domestic animals, insects, water, weather, sound and small environmental events. Use region-, season-, habitat-, period- and story-appropriate choices. Do not insert an animal or plant solely to tick a box.

### 6.1 Context-aware world catalogue

Where supported by reference research and story context, consider:
- vegetation: grass, weeds, shrubs, bamboo, banana plants, palms, fruit trees, flowering plants, crops, climbers and pond-edge plants;
- birds: locally plausible domestic or wild birds, with species-appropriate silhouette and movement;
- domestic animals: cows, goats, chickens, ducks, cats, dogs or other locally and narratively supported animals;
- small life: butterflies, dragonflies, bees, ants, lizards, geckos, spiders/webs and other appropriate insects or small creatures;
- water/land life: fish, frogs, snails or other pond/riverside life where supported;
- environmental traces: nests, feathers, footprints, webs, fallen leaves, seed pods, mud, droppings or feeding traces only where contextually suitable.

This is a research menu, not a mandatory checklist for every scene. Choose a coherent subset for each location and season. Avoid forcing every listed animal into one frame or treating all rural Bangladesh as identical.

### 6.2 Activity and interaction

Living-world motion needs a cause and a natural rhythm: a bird crosses the distance, a chicken pecks, a goat shifts weight, leaves react to wind, a butterfly briefly passes a flower, a spider web catches light, an insect crawls along a wall, pond water ripples after contact. Each movement must have plausible scale, path, timing, ground/contact relation, shadow and occlusion. Use non-synchronized variation; no cloned identical loops marching together.

Background life should not distract from dialogue or the main action. Prioritize a small number of motivated, clearly designed actions over dozens of unreadable moving dots. Static environmental evidence (nest, web, footprints, fallen leaves, water plants) can make a world feel inhabited even when motion is not justified.

### 6.3 Habitat and continuity

Do not put pond species in dry indoor rooms, birds inside closed spaces without a reason, or incompatible species into a habitat. Keep the same animal/plant population, weather and time-of-day consistent across adjacent shots unless a time jump or location change occurs. Use researched regional references, not generic clip-art wildlife.

Maintain `docs/living-world-plan.md` with location, season, habitat, selected flora/fauna, evidence/source, activity, screen zone, motion rationale, continuity and QA.

## 7. Shot expansion, coverage and visual storytelling

V4.0 already contains a broad shot vocabulary. V4.1 requires the director to plan coverage from story beats rather than relying on one wide shot to cover an entire scene.

### 7.1 Beat-to-shot expansion

For each scene, break the approved narration/action into meaningful visual beats: establish geography; introduce who/what matters; show the action; show the result; show the reaction; reveal important object or environmental information; transition to the next beat. Not every beat needs a cut, but every important beat needs a visible storytelling choice.

Make a shot coverage map before animation. For each beat choose the best tool: establishing wide, master/two-shot, medium, single, OTS, profile, close-up, extreme close-up/insert, reaction, POV, cutaway, tracking/follow or environmental detail. Explain the purpose and the visual change. Do not merely copy the same composition and change the speech bubble.

### 7.2 Coverage expectations

Use adaptive coverage rather than arbitrary cut counts:
- A dialogue scene with two or more visible characters should normally have a geography/master view plus selective singles/OTS/reaction coverage. For an extended exchange (roughly 15 seconds or longer), plan at least three meaningfully distinct framings or angles unless a deliberate locked-off visual style is documented.
- A key emotional turn should receive a readable reaction or closer view when the story benefits from it.
- A story-critical object action should receive enough framing to understand the approach, contact, result and reaction; add an insert when the object detail matters.
- A location introduction should establish geography, then later shots may move closer rather than repeating the same wide view.
- A walking or traveling beat should show spatial progress through tracking, changing landmarks, cutaways or motivated shot changes; do not leave a character tiny in a static wide for the whole journey.
- A scene with several distinct actions must not be compressed into one generic pose.

These are defaults, not automatic quotas. If a sequence intentionally uses a single uninterrupted shot, document why the continuous staging is more effective and ensure there is meaningful character/environment performance throughout.

### 7.3 Shot diversity report

Track shot-size and angle distribution per scene. Flag scenes where one framing dominates without a story reason, where all characters are only shown front-on, where no reaction/insert coverage exists despite a relevant beat, or where camera movement is never used across a film that would benefit from it. Variety must remain motivated; do not cut randomly just to increase a count.

Required fields for each shot expand the existing shot contract with: `beat_id, coverage_role, foreground_elements, midground_elements, background_elements, visible_asset_tiers, character_action, secondary_action, environmental_activity, visual_change_from_previous, density_score, reference_ids, rationale_for_hold`.

Maintain `docs/shot-coverage-map.md` or extend existing `shots.json`/`camera_plan.md`; do not create a duplicate source of truth.

## 8. Dynamic cinematography and camera motion

Camera movement must be implemented as deterministic 2D transforms in the scene coordinate system. Support intentional pan, tilt, push-in, pull-out, tracking/follow, lateral truck simulation, reveal, motivated reframing and restrained handheld movement where the narrative tone supports it.

For every moving camera shot, define: motivation, target, start/end framing, duration, easing, movement path, parallax layer response, safe margins, stabilization/handheld character, and transition continuity. A camera move must reveal, follow, emphasize, disorient, or respond to something. Never add motion because the scene feels empty when the real problem is missing acting or set design.

### 8.1 Handheld style

Use handheld selectively for tension, urgency, instability, documentary immediacy or subjective experience. Keep it controlled and stylistically consistent. Define amplitude, frequency/rhythm, axis, duration and settle. Use deterministic seeded curves or authored keyframes; do not use unseeded random jitter. Do not combine high-frequency shake with rapid push/zoom or fast character movement unless deliberately tested. Faces, text and key props must remain readable.

### 8.2 Pan, tilt and tracking

Pan to follow a subject, reveal a location or transfer attention; tilt to reveal vertical information or track vertical action; push-in to intensify attention; pull-out to reveal context; tracking/follow to preserve travel and spatial progression. Keep characters anchored to the same world coordinates; all scene layers respond coherently with appropriate parallax. Never move a background independently merely to imitate depth.

### 8.3 Camera movement QA

Review the complete move at normal speed and frame by frame at start, midpoint, end and any key transition. Check no edge exposure, layer separation, parallax mismatch, scale pop, jitter, motion sickness, clipped face/prop, reversed direction or mismatch between camera and speech bubble. If a move is not clearly beneficial, simplify it.

## 9. Scene pacing and shot-duration control

Pacing follows the audio, emotional beat and action complexity; it is not controlled by one universal shot length. Nevertheless, V4.1 forbids accidental multi-minute static compositions.

Use these review triggers as production defaults:
- During active dialogue, flag a shot if the composition and visible performance remain effectively unchanged for more than about 6 seconds.
- Flag a visually unchanged hold beyond about 10 seconds for mandatory director justification.
- Any single unchanged composition lasting 15 seconds or more must have a documented narrative reason and meaningful visual performance; otherwise split or re-stage it.
- A scene lasting 30 seconds or longer must be reviewed for multiple visual beats and appropriate shot/acting variation. A single master shot is allowed only when it is a deliberate, well-executed continuous take, not a shortcut.

These are review thresholds, not a command to cut on a timer. Meaningful change can be an action, gaze shift, character entrance/exit, blocking change, camera reframing, environmental event or clear emotional transition. Tiny idle jitter does not count. A static camera may pass when the scene itself is alive. Conversely, a moving camera over frozen characters does not pass.

Always protect comprehension: allow sufficient time to read a face, understand object contact, follow movement, and hear dialogue. Do not shorten a shot before the story beat resolves. Avoid overcutting, decorative zooms and repetitive camera moves.

Maintain `rationale_for_hold` for every flagged hold and store the result in `docs/shot-pacing-review.md` or the existing QA report.

## 10. Character performance proof: no frozen tableau

V4.0 lists acting vocabulary; V4.1 requires the actual shot plan and render to show motivated action. For each visible principal character, specify their role in the shot: speaking, listening, acting, observing, travelling, waiting, reacting, or intentionally still. Assign an attention target and an action/reaction beat where appropriate.

A foreground character in an active scene must not remain in the same front-facing neutral pose and fixed gaze through the entire scene. When a character is not speaking, choose relevant listening or task behaviour: eyes follow the speaker/object, posture responds, hand/prop use continues, weight shifts, or a delayed reaction occurs. Do not force constant nodding, blinking, waving or body bobbing. Natural stillness is allowed when it is an intentional emotional choice and the shot communicates it.

For every important acting beat, inspect the body silhouette, eyes, brows, mouth, head, shoulders, hands, torso and feet as appropriate. Facial expression alone is not full acting. Do not let every character stare at the lens unless the narrative explicitly calls for it.

The pilot must demonstrate: a multi-angle character turn; a speaking/listening exchange; a close-up emotion; a character performing a task; a meaningful walk/stop/turn; and at least one non-character environmental action where the story/location supports it.

## 11. Practical light source, torch and physical continuity

Every visible practical light source must have a consistent physical explanation. If a character is shown carrying or using a torch, lamp, candle, phone light or lantern, the source object must be visible in the correct hand or mounted at a believable location. Its beam/glow, cast light, spill, shadow direction and effect on nearby surfaces must match its position and orientation.

For a torch shot, define: torch asset ID, holder/hand, grip/contact, source position, beam direction/cone, falloff, illuminated surfaces, shadow response, movement relationship and state (on/off). The beam must follow the torch, not drift independently. If the character lowers or turns it, the beam and lit region respond accordingly. The torch must not vanish between frames or cuts without an explained handoff, pocketing or edit.

Natural ambient sources such as daylight, moonlight or sky illumination do not require a handheld prop, but still need consistent direction and intensity. A visible glow without a plausible source is a continuity defect unless it is clearly supernatural or stylistically intentional in the approved story.

Extend the existing continuity ledger with `light_source_id, source_type, source_position, source_owner, active_state, beam_direction, affected_surfaces, shadow_direction, continuity_notes`.

## 12. Reference research → design traceability

V4.0 already requires research before drawing. V4.1 requires proof that research informs the final design.

For every important location, principal costume, hero prop, species-specific plant/animal, period-sensitive object, transport type, signage treatment and architecture style, keep a reference record containing: source URL/title, publisher/photographer where available, access date, geographic/period relevance, what visible facts it supports, confidence/uncertainty, design decisions derived from it, and final asset IDs using it.

For a Bangladesh setting, identify the actual district/region, settlement type, season, period and local ecology before choosing architecture, plants, animals, dress, shop stock, transport or household objects. Do not treat all Bangladesh as one generic village. Distinguish Bangladesh from West Bengal and other Bengali-speaking settings. Use image references to inspect shape/material/arrangement and reliable written sources for factual context. Create original art; do not trace or copy reference compositions, identifiable people, brands, watermarks or protected designs.

If web access or source access is unavailable, state that research was not verified and mark affected details as provisional. Do not invent URLs, source details or citations. A design is not `research-verified` merely because the prompt said “authentic Bangladesh”.

Maintain `docs/reference-to-design-register.md` and link each record to the visual bible, character/location/asset ID and shots where it appears.

## 13. Remotion implementation contract for the new systems

Implement V4.1 in the existing React/Remotion architecture. Keep every animated property deterministic from `frame`, props and validated data. No wall-clock time, unseeded randomness, network fetch during render, mutable state, browser timer, or nondeterministic animation. Reuse existing canonical schemas where present; extend them only with versioned fields. Do not create parallel sources of truth.

### 13.1 Expected reusable systems

Audit whether the project has working components/data for:
- angle-aware character artwork and view transitions;
- pose/action tracks and per-character attention targets;
- scene/location layer groups and object inventory;
- asset tiers and prop design metadata;
- background activity/event tracks;
- camera path and deterministic handheld curves;
- practical light source/beam/shadow coupling;
- shot-level density and coverage metadata;
- review clip/contact-sheet generation and QA evidence.

For each system report `implemented / partial / not implemented / blocked`, affected files/components, tests, rendered evidence and known limitations. Do not report `implemented` when only a schema, stub, prompt, static illustration or unconnected component exists.

### 13.2 Asset and shot data extension

Extend existing project data rather than duplicating it. Recommended fields include:
- character: `view_assets, turn_transitions, pose_library, expression_library, rig_limits, view_qa_status`;
- location: `set_dressing_inventory, depth_planes, surface_map, flora_fauna, practical_lights, density_score, research_refs`;
- asset: `asset_tier, design_views, components, materials, scale, contact_points, state_variants, source_refs, license_status`;
- shot: `beat_id, coverage_role, framing, angle, camera_path, action_beats, attention_targets, environment_activity, density_score, hold_rationale, evidence_status`.

These are suggested logical fields, not a command to break existing interfaces. Add schema migrations and backward-compatible defaults only if code inspection proves they are needed. Keep data validated and IDs stable.

### 13.3 Deterministic asset variation

Repeated merchandise, foliage, masonry, crowd silhouettes or environmental details should use authored variants or stable seeded variation at asset/build time. Do not create random position, colour or frame changes on every render frame. Variant selection must remain identical across renders of the same project.

## 14. V4.1 workflow gates

Insert the following gates into the existing production workflow without removing or reordering the established approval stops:

**Gate R1 — Reference and setting lock:** location, region, period, season and key asset references logged; uncertainties identified.

**Gate R2 — Visual bible and richness plan:** art style, palette, material language, environment density targets, three-plane layout, location inventory and anti-clutter rules approved internally against the user brief.

**Gate R3 — Character and asset readiness:** recurring characters have angle sheets and tested view transitions; hero props have construction sheets and contact points; asset tiers assigned.

**Gate R4 — Shot coverage and pacing:** story beats map to shots; coverage roles, shot sizes, angles, camera motivation, duration review triggers and long-hold rationales are recorded.

**Gate R5 — Animatic / motion proof:** rough timing and camera/acting are rendered before final polish. Confirm that the scene does not rely on a single static wide unless intentionally designed.

**Gate R6 — Richness pilot:** pilot includes a location scored at least 2 (hero location target 3), multi-angle character design, meaningful close/medium/wide variation where appropriate, one detailed hero prop, layered depth, and context-aware environmental life when supported.

**Gate R7 — Visual and motion QA:** every shot receives the updated scorecard, actual motion review and issue evidence. P0/P1 defects block; systemic P2 visual emptiness/frozen acting must be corrected before full render.

**Gate R8 — Regression and release:** re-run affected tests after fixes, play the complete final video with audio, compare against the visual bible and produce a truthful report.

Do not bypass a gate by filling a document with unchecked statements. Each gate must link to real artwork, code, tests or render evidence.

## 15. V4.1 visual richness and performance scorecard

Score each scene and each hero shot from 0–4 in these categories:
1. Character design/view consistency.
2. Character acting/emotion/gaze.
3. Shot variety and visual storytelling.
4. Environment completeness/set dressing.
5. Depth/layering/perspective.
6. Prop/asset craftsmanship.
7. Material/texture/lighting finish.
8. Living-world/environmental response where context supports it.
9. Physical/light/prop continuity.
10. Pacing and visual change.

Use the same 0–4 interpretation as the density score: 0 broken/absent; 1 bare-minimum/provisional; 2 complete and acceptable; 3 rich and well executed; 4 hero-level. Mark categories `N/A` only with a written reason (for example, no animal life is appropriate indoors). Do not average away a critical failure.

**Pass standard:** no 0 in any applicable category; ordinary scene average at least 2; hero scene target at least 3 in the categories central to that scene; all P0/P1 defects closed; no repeated systemic visual defect. A character-heavy dialogue scene cannot pass on environment points if acting is frozen. A rich background cannot compensate for missing story coverage.

For each score record the reason, shot IDs, evidence frames/clips, reviewer, issues and retest. Store in `docs/visual-richness-scorecard.md` or extend the existing QA report.

## 16. Defect taxonomy additions and release policy

Add these V4.1 defect patterns to the existing P0–P3 taxonomy:
- **P1 / release-blocking when systemic or dominant:** prolonged frozen principal characters in active scenes; repeated camera-facing neutral poses that contradict the action; one static wide composition covering an extended dialogue/action scene without a justified continuous-shot design; major location left as obvious placeholder/blank geometry despite the visual bible; a Tier A hero prop rendered as an unreadable generic symbol; practical torch/light source visibly missing or disconnected from its beam; character turn requiring a view that the model/rig cannot support.
- **P2 / fix before full-film release where feasible:** repetitive shot-size/angle pattern; thin but not completely empty set dressing; weak secondary life; Tier B props lacking material identity; camera move with little purpose; absent reaction/insert coverage; under-designed background shop inventory; flat depth separation; texture or environmental motion too sparse for the approved look.
- **P3:** minor optional polish that does not materially weaken readability, authenticity or emotional impact.

A defect becomes systemic when it repeats across scenes, characters, assets or locations, or when it reveals a shared pipeline limitation. Fix the shared component or production rule, not only the one frame. Do not downgrade a defect to P3 merely because the renderer completed.

## 17. V4.1 mandatory regression scenes

Add these to the V4.0 regression set:
1. Recurring character displayed front, left/right three-quarter, both profiles and back; verify identity and costume consistency.
2. Character turns from front to profile and back using authored 2D view transitions; verify no flat-spin shortcut or face/accessory pop.
3. Two-person dialogue longer than 15 seconds with master, OTS/single and reaction coverage; verify no frozen listener or one-angle slideshow.
4. Emotional close-up with eyes, brows, mouth, head, posture and vocal delivery coordinated.
5. Rich indoor home/shop with foreground, midground, background, believable inventory and correct scale.
6. Hero object insert (for example, a fish, garment, tool or household object) with construction and material detail appropriate to close-up.
7. Outdoor village space with researched plants/animals and restrained, motivated background activity where appropriate.
8. Torch-in-hand night walk: visible torch, correct owner/hand, moving beam, illuminated surfaces, coherent shadows and continuity across cuts.
9. Camera pan/tracking/handheld sequence with deterministic motion, parallax, safe framing and no exposed layers.
10. Long-hold review: 6s/10s/15s thresholds, justified stillness vs accidental frozen composition.
11. Location re-use across wide, medium and close shots; verify set continuity and that closer framing reveals designed detail rather than blank geometry.
12. Full-scene scorecard plus regression after a systemic fix to acting, environment density, camera or asset construction.

## 18. Required V4.1 artifacts

Create or extend only where useful and avoid duplicate sources of truth:
- `docs/character-view-bible.md`
- `docs/environment-richness-plan.md`
- `docs/asset-inventory.md`
- `docs/living-world-plan.md`
- `docs/shot-coverage-map.md`
- `docs/shot-pacing-review.md`
- `docs/practical-light-continuity.md`
- `docs/reference-to-design-register.md`
- `docs/visual-richness-scorecard.md`
- `docs/v41-implementation-audit.md`

Existing `character_bible.md`, `location_bible.md`, `camera_plan.md`, `visual_bible.md`, `shots.json`, `continuity_report.md`, `regression_tests.md` and `qa_report.md` may be extended instead. The agent must state which canonical file holds each data type.

## 19. Existing-video / repair mode additions

When the user supplies a rendered sample showing empty environments, static characters, repetitive wide shots, sparse props or missing physical sources, perform a defect-led audit before making broad changes:
1. Map each visible defect to the shot, asset, location, rig, camera, timing or shared component responsible.
2. Determine whether the root cause is missing design, missing code implementation, unused existing capability, incorrect data, or QA failure.
3. Preserve story and existing approved identity while redesigning only the assets/views/sets needed to fix the problem.
4. Expand the affected beat into proper coverage rather than stretching one shot.
5. Repair shared rigs, set kits, prop libraries and camera/acting systems where the same issue repeats.
6. Render representative before/after clips and run the matching regression cases.
7. Update the implementation audit with evidence and honest remaining limits.

If only still frames are available, report that motion diagnosis is limited. Do not claim to have repaired animation until actual clips or the complete render have been inspected.

## 20. V4.1 completion gate

A V4.1 production is complete only when:
- all V1/V2/V3/V4 requirements and story/architecture/GitHub invariants remain intact;
- recurring character view sheets and any required turn transitions are authored and inspected;
- every location has an intentional inventory, depth plan and density score; ordinary locations score at least 2;
- all hero assets have appropriate construction/material/interaction detail;
- shops and other stocked spaces look functionally and culturally plausible for the story;
- flora/fauna and background activity are context-appropriate, researched and motivated where used;
- shot coverage maps important beats to meaningful varied framing and angles;
- no accidental long static slideshow composition remains;
- all practical light sources and related beams/shadows pass continuity;
- V4.1 scorecards and new regression tests are complete with evidence;
- P0/P1 defects are resolved and recurring systemic P2 defects are fixed or explicitly accepted by the user;
- the complete final film is played back with audio and the final report accurately describes what was inspected.

V4.1 is a production standard, not proof that the project already satisfies it. A prompt, checklist, design sheet, stub or successful render is never a substitute for implemented code plus reviewed rendered evidence.


# VERSION 4.2.0 — FULL PRODUCTION SYSTEM + PERMANENT PUBLIC GITHUB CLOUD-FIRST EXECUTION

V4.1.1 supersedes only legacy wording that said the GitHub workflow code/scheduling must remain wholly unchanged: the existing token, repository ownership/visibility, credential permissions, privacy and approval model stay intact, while G8 and playbook 29 explicitly authorize workflow-content, job-DAG, matrix-parallelism, cache and cloud-execution improvements. Never alter billing, visibility or credentials without approval. V4.2.0 retains the mandatory GitHub cloud execution contract in G8 and playbook 29, and adds playbooks 30–41 for animation execution, Bengali lip-sync, previsualization, automated QA, schemas, art direction, crowd behaviour, soundscape, blocking, asset management, render optimization and final delivery. Heavy compute belongs on verified GitHub-hosted runners. The default target is up to 20 parallel standard Linux workers, each verified at 4 vCPU / 16 GB RAM in the approved public repository. This is a capped, plan-dependent target—not a promise that 20 jobs are always immediately available. Keep the workstation as a control plane only: secure token handling, GitHub API calls, dispatch/polling, lightweight source patches, compact metadata and small review proxies. Do not install dependencies, build, run tests, process media, render, encode, assemble or run bulk QA locally. Use deterministic task DAGs, matrix render chunks, protected draft releases, dependency-only caches, bounded retries and evidence-based runner profiling. Do not expose the user's PAT to runner jobs, log private source material, silently fall back to local heavy work, enable paid larger/GPU runners without approval, or claim a speedup/capacity not measured in a live run.


# VERSION 4.2.0 — ADVANCED ANIMATION EXECUTION AND DELIVERY SYSTEM

V4.2.0 is a full additive upgrade on V4.1.1. It preserves all V3/V4 story authority, pure-2D Remotion architecture, V4.1 visual richness systems, GitHub PAT control plane and public repository model. It adds Playbooks 30–41 and the matching QA gates/templates. Apply these playbooks together; they are not optional when the relevant content exists.

## V4.2 production systems (mandatory when applicable)

- **Playbook 30 — Advanced Animation Performance & Motion Design:** pose-to-pose construction, key poses, breakdowns, timing/spacing, weight, arcs, anticipation, follow-through, overlapping and secondary motion; no breathing/blinking-only performance.
- **Playbook 31 — Bengali Lip-sync Engineering:** audio-led Bengali phoneme/syllable analysis, viseme mapping, coarticulation, speaker ownership, frame-accurate cues and manual correction; speech-bubble logic remains separate.
- **Playbook 32 — Storyboard, Animatic & Previsualization:** visual-beat panelization, edit timing, rough camera/action preview and pre-final approval of pacing.
- **Playbook 33 — Automated Visual & Motion QA:** cloud-generated frame samples, frozen/duplicate-shot heuristics, black-frame/audio/video integrity, asset checks and human review evidence.
- **Playbook 34 — Structured Data Contracts & Schema Validation:** versioned schemas, stable IDs, cross-reference checks, frame interval validation, migration and deterministic input validation.
- **Playbook 35 — Art Direction & Style Consistency:** cohesive shape language, palette, line weight, value hierarchy, materials, texture scale and character/background integration.
- **Playbook 36 — Background Characters & Crowd Behaviour:** differentiated extras, motivated tasks, spatial paths, phase-varied loops and non-cloned crowd staging.
- **Playbook 37 — Cinematic Soundscape & Environmental Audio:** restrained ambient/SFX layers, location-aware sound cues, dialogue priority, audio sync and immutable master audio.
- **Playbook 38 — Scene Blocking & Character Choreography:** stage geography, screen direction, eyelines, paths, contact marks, spatial continuity and readable multi-character action.
- **Playbook 39 — Asset Reuse, Variation & Version Governance:** canonical asset registry, authored variants, LOD, stable identity, licensing and dependency-aware updates.
- **Playbook 40 — Render Performance & Cloud Resource Optimization:** benchmark-led SVG/Canvas/DOM selection, render-time profiling, memory/disk efficiency, chunk balancing and quality-preserving optimization on GitHub runners.
- **Playbook 41 — Full-Film Regression & Delivery Verification:** end-to-end video/audio verification, regression evidence, metadata checks, restricted draft-release delivery and explicit publication approval.

## Permanent public-repository and workstation boundary

The repository visibility is permanently PUBLIC for this user's animation projects. Never offer a private-repository default or silently change visibility. Public source means all committed files, code, art assets, workflow definitions, branches, tags, logs and Actions artifacts must be safe for anyone to read. Published releases are public. Restricted story/media can only live in draft releases, visible to repository writers; do not grant write access casually. Never store restricted story/media in commits, issues, PRs, workflow inputs/logs, caches or Actions artifacts.

Local workstation role: **control plane only**. Local tasks are limited to secure credential handling, GitHub API control, workflow dispatch/status polling, small code/text patches, metadata summaries and compact review outputs. All installs, builds, lint/tests, composition discovery, audio metadata/ASR/forced alignment, image/PDF processing, previews, renders, FFmpeg, chunk QA, full-film validation and final assembly run in GitHub Actions on verified public standard Linux runners. Do not silently fall back to local compute.

Default cloud target: up to 20 independent standard Linux jobs in parallel, each expected to probe as 4 vCPU / 16 GB RAM / about 14 GB SSD on the standard public `ubuntu-latest` runner. The actual cap is whichever is lower: user's 20-job project cap, current account concurrency, organization policy, available GitHub capacity or number of independent tasks. Record actual observed parallelism; never equate configured `max-parallel` with achieved concurrency. A 20-worker pool is 20 independent VMs, not a single 80-core host.

The assistant's language-model reasoning remains in its execution service; GitHub Actions runs project code, tests, media processing and rendering. Do not claim that a PAT makes GitHub run the model's inference.

## V4.2 gate order

After the existing V4.1 gates, apply: **R9 motion-performance proof → R10 Bengali lip-sync proof → R11 storyboard/animatic lock → R12 schema and data validation → R13 style-consistency review → R14 blocking/crowd/soundscape integration → R15 automated cloud QA → R16 full-film regression and delivery**. A gate is complete only with actual files/code/tests/render evidence. A checklist, prompt or schema without connected implementation is not proof.

## V4.2 release blockers

Block final delivery for: frozen principal performance in active scenes; timing/spacing discontinuities that break action; visibly incorrect Bengali speaker/viseme timing; unapproved storyboard-to-final changes that change story intent; invalid timeline/asset/speaker references; severe style drift; broken stage geography or screen direction; audio masking dialogue; asset license/attribution uncertainty for a used external asset; repeated render corruption; missing/corrupt audio/video; incomplete chunk coverage; failed critical regression; or accidental publication of restricted story/media. Resolve shared/systemic causes, then rerun affected cloud jobs and regression cases.

V4.2 is a production standard, not evidence that a specific Remotion codebase has implemented every feature. Always perform a repository implementation audit and compare rendered output against the playbooks.


# VERSION 5.0.0 — MASTER FILM FORENSIC VALIDATION & REGRESSION PREVENTION

## 1. Compatibility and preservation
V5.0.0 is a cumulative upgrade to V4.2.0. Preserve story integrity, pure-2D Remotion, the permanently public GitHub repository, cloud-first compute, existing production modules and all historical playbooks. Do not create a second active skill or remove older modules. Playbooks 42–53 are the current forensic enforcement layer.

## 2. The traceability rule
No important story or technical requirement is considered implemented until it can be traced through:
`approved source utterance/fact → semantic event → storyboard/animatic panel → shot ID → React/Remotion component and asset IDs → rendered frame/clip evidence → QA result → defect status`.
Use stable IDs at every stage. A free-text description without resolved IDs is not enough. Every event is either `MUST_SHOW`, `SUPPORTING`, or an approved `INTENTIONAL_OMISSION/HOLD` with reason.

## 3. Seven mandatory forensic passes
Run Playbook 42 across the complete source and render:
1. Narration/audio/timeline reconciliation.
2. Lip-sync cue/chunk/speaker/rig integrity.
3. SVG mouth anatomy, character identity, age and costume consistency.
4. Editing cadence, cut strobe, camera math, location and screen geography.
5. Character acting, listeners, contact choreography and prop ownership.
6. Line-by-line narration-to-visual semantic/fact coverage.
7. Native-resolution rendered evidence, motion/audio playback and full-film delivery checks.
Independent passes may run in parallel in GitHub Actions when inputs are immutable; the final triage and release decision is a single consolidated gate.

## 4. Lip-sync fail-closed protocol
Before rendering, compare master audio metadata, expected frame duration, dialogue spans, voiced intervals, chunk manifest, cue JSON and speaker/rig bindings. A chunk containing speech but producing zero cues is failed, never silence. Any required visible speaker span below the per-span coverage threshold fails. Check the last cue, last dialogue event and final audio frame; do not infer completeness from the header or first half. Test each visible speaker on every rig family and shot scale. Apply Playbooks 31, 43 and 44.

## 5. Identity and anatomy lock
The canonical model sheet controls all rigs and portraits. Enforce child/elder/adult proportions, unique face silhouettes, costume/accessory state, age variant and facial anatomy. Teeth/tongue are clipped inside the actual mouth aperture; lips cannot double, cross, float or detach. Character-specific toothless/dental design is explicit. Duplicate SVG definition IDs are blocked by static and rendered-DOM checks. Apply Playbooks 44–45.

## 6. Editing, location and camera safety
Dialogue edits are shot-level, not a boolean fallback driven by each individual utterance. Under-0.5-second shots trigger review; unmotivated one-frame cuts fail. Same-speaker line gaps under 2.5 seconds are examined for continuity, reaction or motivated insert; A→default-wide→same-CU ping-pong is blocked unless explicitly designed. Every shot requires a valid location/set/time/weather context. Camera transforms are tested at zoom 1.0 and boundary values; parallax must have measurable depth-plane displacement and no exposed blank edges. Apply Playbooks 46–48.

## 7. Physical event and fact ledger
Every critical action has a visible contact/release proof and state transition. Props have stable identities, ownership and state. Every explicit fact (date, local month, season, weather, clock time, number, currency, measurement, age, food/animal/object type, wardrobe or medicine state) is derived from one canonical ledger and checked across all relevant shots. A contradictory receipt, calendar, clock, meal or prop is P1. Apply Playbooks 49–50.

## 8. Narration coverage and story order
Decompose every utterance into actors, verbs, objects, attributes, quantities, location, emotion, cause/result and ordered actions. Map each event to shot IDs and rendered evidence. If a line contains multiple sequential actions, it may require multiple beats/shots. Do not move an insert before the line that introduces it unless foreshadowing/anticipation is approved. A missing `MUST_SHOW` event cannot be hidden by high aggregate coverage. Apply Playbook 51.

## 9. Evidence and release policy
Use evidence levels E0–E5 in Playbook 52. Still frames/contact sheets prove appearance only, not motion. Lip-sync requires audio-synced clip review; acting/camera transitions require motion proxies; full playback claims require actual full-film playback. Every P0/P1 fix gets a regression test and before/after evidence. Zero unresolved P0/P1 defects are allowed at release. Apply Playbooks 42, 52 and 53.

## 10. Permanent regression fixtures
Build a reusable regression suite covering at least:
- lip-sync cue file truncated at 50%, missing middle chunks, zero-cue speech chunk and missing final utterance;
- visible speaker in wide/medium/CU with correct and incorrect rig binding;
- teeth/tongue escaping mouth, double lips, toothless elder teeth and duplicate SVG IDs;
- adult face/neck/collar applied to a child, same-face clones, costume/ghomta/bindi/moustache jumps;
- one-frame dialogue gap flash, short A→wide→A ping-pong and repeated passport-close-up edit;
- missing/wrong location on close-up, OTS blob instead of recognizable foreground silhouette;
- zoom=1 camera pan clamped to zero, no parallax and overscan blank-edge reveal;
- frozen character, sliding feet, missing handhold/handoff/hug/knock/kneel/contact;
- wrong calendar month, season/weather mismatch, wrong watch time, amount/quantity/species or receipt text;
- missing narrated action, out-of-order insert, empty prop/plate or missing key reaction;
- chunk gap/overlap, incomplete final duration, silent/corrupt segment and wrong native resolution.
These are test patterns, not claims that every film contains these events. Instantiate only when the project has the relevant feature.

## 11. Required V5 artifacts
- `docs/forensic/forensic-audit.json`
- `docs/forensic/defect-register.json`
- `docs/forensic/narration-visual-matrix.json`
- `docs/forensic/continuity-ledger.json`
- `docs/forensic/evidence-index.json`
- `docs/character-identity-ledger.json`
- `docs/lipsync-chunk-report.json`, `docs/lipsync-coverage-report.json` and `docs/forensic/speaker-rig-bindings.json`
- `docs/forensic/camera-motion-test.json` and `docs/forensic/continuity-ledger.json`
- `tools/` validators run in GitHub Actions, their test output and versioned fixtures.

## 12. V5 completion gate
V5.0.0 does not certify external source code by itself. Audit the actual repository, install the validators in the public GitHub Actions pipeline, render the regression fixtures, inspect motion/audio evidence, fix source-level root causes and re-run all affected tests. Report exact implementation status: `NOT_IMPLEMENTED`, `IMPLEMENTED_UNVERIFIED`, `AUTOMATED_PASS`, `VISUAL_PASS`, `AUDIO_SYNC_PASS`, or `WAIVED_WITH_APPROVAL`. Never turn a written rule into a claimed implementation.


# VERSION 6.0.0 — FULL AGENT FAILURE PREVENTION & PRODUCTION RELIABILITY

## 1. Compatibility and active-version rule
V6.0.0 is a cumulative upgrade to V5.0.0. It preserves the original V3/V4/V4.1/V4.1.1/V4.2 foundations, V5 forensic controls, pure-2D Remotion architecture, permanent public GitHub repository, cloud-first execution and all existing playbooks. The only active instruction file is this `SKILL.md`; prior version headings describe cumulative lineage, and older changelog files are not part of the active install. Playbooks 54–70 extend the system. Do not install multiple competing active versions.

## 2. Broader agent failure prevention
The agent must assume it can make errors at every layer—not only animation. Before work, consult `qa/AGENT_FAILURE_MODE_TAXONOMY.md` and classify each domain as applicable, not applicable with reason, or blocked. Never treat an unexamined domain as passed. The agent must protect against: wrong source/branch, stale or partial input, invented facts, scope drift, destructive patches, invalid IDs/contracts, corrupt/unlicensed assets, audio mismatch, broken Bengali shaping, frame/timebase errors, spatial/continuity defects, nondeterministic code, dependency drift, CI races, cache poisoning, chunk gaps, public secret/media leakage, false QA claims, failed recovery and stale final delivery.

## 3. Mandatory agent transaction
For every significant source-code task use:
`identify task mode → inventory inputs/repo → verify branch/remote/commit/dirty state → snapshot critical hashes → create task branch → plan dependency DAG → patch smallest root cause → inspect diff → run targeted tests → run affected regression → cloud CI → inspect artifacts → independent critique → commit/merge with approval boundary → verify handoff`.
Do not overwrite user changes or modify protected source media. Never use destructive git commands as shortcuts. Follow Playbooks 54–55. Before editing, read the complete target file and its callers. Use structured edits rather than blind regex replacement. Keep rollback data.

## 4. Canonical-source, IDs and schema migration gate
Every production record uses stable IDs and explicit units. The approved story/script/audio and canonical ledgers outrank derived JSON, code comments and old renders. Do not silently reconcile contradictory source data. Use schema versions and deterministic migrations. Validate shape and semantics separately. Reject duplicate IDs, unresolved references, case-only path collisions, missing mandatory fields, unknown enums and stale generated artifacts. Follow Playbook 56.

## 5. Media ingest and provenance gate
Probe and hash all media before use. Detect corrupt/zero-byte sources, extension/content mismatch, wrong dimensions/fps/sample rate, EXIF orientation, alpha defects, bad SVG references, low-resolution close-up assets, path traversal and missing files. Each used external asset needs verified rights/provenance and attribution where required. Every asset committed to the permanently public repository must have explicit public approval. Follow Playbook 57 and run `validate_asset_manifest.py`.

## 6. Master audio, sync and mux gate
The supplied master audio remains immutable and is the master timebase. Capture its hash and exact ffprobe metadata. Validate duration, codec, sample rate, channel count/layout, start time, decode status and final mux. Do not destructively normalize, stretch, trim, resample or replace master audio. Prefer silent video chunks followed by exactly one master-audio mux. Check chunk seams and audio playback. Run `validate_audio_delivery.py`; see Playbook 58.

## 7. Bengali text and typography gate
Use pinned, licensed fonts with verified Bengali glyph coverage. Render a specimen sheet containing conjuncts, vowel signs, reph, punctuation, numerals and mixed-script text. Measure actual shaped text in the same browser/font environment as final render. Reject tofu, fallback, detached marks, clipping, overflow, wrong speaker tail, unreadable duration and unsafe margins. Do not rewrite the user's dialect/orthography. Hash the approved source string and rendered text string; they must match unless a user-approved revision is recorded. Run `validate_text_layout.py`; see Playbook 59.

## 8. Stage geometry and cross-scene continuity gate
Declare coordinate systems, anchors, ground planes, perspective guide, scale, occlusion/z-order, contact points, screen direction and camera crop. Enforce plausible reach, foot contact, hand/object layering, character scale and spatial continuity. Each scene/shot declares time, weather, location, character pose/emotion/costume, prop ownership/state, light and environmental persistence. A close-up inherits the established physical location unless a motivated transition changes it. Generate cut-to-cut state diffs. Follow Playbooks 60–61.

## 9. Deterministic code and dependency gate
Every rendered frame must be deterministic from frame number, immutable props and pinned data. No unseeded randomness, wall-clock dependence, render-time network request, hidden mutable state, unstable ordering or uncontrolled CSS animation. Test boundary frames and double-render identical frames. Pin Node/package manager/Remotion/React/FFmpeg/font/Actions versions and use one authoritative lockfile with immutable install. Run `validate_dependency_lock.py` and `validate_remotion_source_policy.py`; see Playbook 62.

## 10. Timeline and chunk assembly gate
Use one canonical half-open `[startFrame,endFrame)` timeline. Derive boundaries from absolute timestamps; convert to inclusive CLI ranges only at the CLI boundary. All gaps/overlaps/transitions must be explicit and justified. Chunks must cover `[0,totalFrames)` exactly once, with no gaps, overlaps, stale output or missing first/last frame. Validate chunk paths, hashes, statuses and duration metadata. Inspect every seam. Mux master audio once. Run `validate_timeline_contract.py` and `validate_render_chunks.py`; follow Playbooks 63–64.

## 11. Public GitHub security and cloud reliability
The repository stays PUBLIC permanently. Treat all commits, assets, workflow logs, caches and Actions artifacts as public. PAT remains only in secure local control-plane storage; runners receive minimum-permission short-lived `GITHUB_TOKEN` where applicable. Never print secrets. Scan the current worktree before push and use GitHub secret scanning/history controls; a working-tree scan does not prove history is clean. Do not commit restricted story/audio/final media or assets without rights. Keep workflows least-privilege and pin third-party Actions. Parallelize independent jobs only; serialize shared writes/assembly; use unique output paths, hash-keyed caches, idempotent retries and exponential backoff. Record actual concurrency and runner profile. Run `validate_public_repo_policy.py`; follow Playbooks 65–66.

## 12. Accessibility, colour and final-format gate
Verify text contrast/readability, safe areas, high-contrast flashing, title/subtitle placement, alpha edges, colour tags, pixel format, dimensions, fps, audio stream and platform-specific output. Do not assume command-line settings prove file metadata. Follow Playbook 67.

## 13. Independent adversarial review
The implementation agent cannot approve its own work alone. An independent critic checks source, ledgers, render clips, unusual boundary frames, long Bengali text, chunk seams, opening/middle/ending and defect-prone scenes. Match evidence level to claim. Motion/lip-sync claims require audio-synced clips; full-film claims require full playback. Follow Playbook 68.

## 14. Root-cause repair and time-saving
Group symptoms by common cause, fix the earliest failing layer, add a regression test, render only affected ranges plus boundaries, then run full regression at release. Retry transient infrastructure failures only; fail fast on deterministic code/input errors. Avoid full-film rerender after every tiny edit. Keep local workstation control-plane only; heavy processing/rendering stays in GitHub Actions. Follow Playbook 69.

## 15. Delivery and truthfulness gate
Verify the actual final file by full decode, ffprobe, beginning/middle/end playback, audio check, chunk manifest, source commit, output SHA-256 and package hashes. Ensure the linked file is the latest accepted artifact, not a stale render. Include known limitations and exact evidence scope. Run `validate_release_evidence.py`; follow Playbook 70. Never claim a skill rule is implemented in source code until the real repository and rendered result prove it.

## 16. New V6 validators
The V6 package adds standard-library validators:
- `validate_timeline_contract.py` — frame ranges, gaps, overlaps and transition declarations.
- `validate_asset_manifest.py` — IDs, safe paths, file existence, hashes, rights and public approval.
- `validate_audio_delivery.py` — ffprobe audio metadata against expected master/delivery contract.
- `validate_text_layout.py` — measured text, Bengali glyph/font proof, clipping and safe area.
- `validate_render_chunks.py` — exact chunk coverage, statuses, files, hashes and duration.
- `validate_release_evidence.py` — unresolved P0/P1 defects and claim/evidence level.
- `validate_dependency_lock.py` — one authoritative lockfile and obvious floating dependency specs.
- `validate_public_repo_policy.py` — current working-tree secret/path scan (not a Git-history scanner).
- `validate_change_safety.py` — structured source-edit transaction report.
- `validate_remotion_source_policy.py` — conservative scan for nondeterministic browser APIs and forbidden 3D/WebGL imports.
All validators require the project's data adapters to emit the documented JSON contracts. Synthetic tests only prove the validator handles its fixtures; they do not certify the actual film.

## 17. V6 completion status
Use `NOT_IMPLEMENTED`, `IMPLEMENTED_UNVERIFIED`, `AUTOMATED_PASS`, `VISUAL_PASS`, `AUDIO_SYNC_PASS`, `FULL_REVIEW_PASS`, `BLOCKED`, or `WAIVED_WITH_APPROVAL`. Zero unresolved P0/P1 defects at release. An approval waiver must identify the approver and reason; secrets, corrupted media, missing master audio and unapproved story/source changes cannot be waived. Complete `qa/AGENT_FAILURE_MODE_TAXONOMY.md` and V6 QA checklist for every production.

## 18. V7.0 — Two-wave rendered-film forensics and proof-based release

V7 is an additive cumulative upgrade. Keep V6 and all earlier playbooks, schemas, validators and public GitHub/cloud-first decisions. V7 adds playbooks 71–80 and makes rendered-media inspection a first-class release requirement.

### 18.1 Two independent forensic waves
- **Wave 1 (source/data):** audit canonical narration/dialogue, timeline spans, lip-sync cue duration and chunk status, every visible speaker/rig binding, expression/viseme compatibility, SVG mouth clipping/IDs, character anatomy/poses/identity, narration-to-shot event order, prop scale/hand contact, locations, calendar/weather/time/facts, shot rhythm, camera math, dialogue UI, sound cue coverage and output assembly.
- **Wave 2 (actual pixels/audio):** decode the actual 1080p (or approved delivery-size) MP4 from first frame to last. Run `analyze_rendered_video.py` in GitHub Actions. Review contact sheets, short visual segments, cut candidates, frame-to-frame motion, exposure changes, near-static windows, clipping, composition and native-size object/text readability. Listen to the final muxed soundtrack and verify every required sound event.
- Never infer Wave 2 pass from source-code inspection, a successful render job, or a few contact-sheet images. Motion requires motion playback; sound requires listening.

### 18.2 Pixel-level analysis thresholds
Default review alarms at 24fps are: segments <=24 frames; unmotivated cuts shorter than 36 frames; adjacent-cut or within-shot luminance changes above 45/255; and median normalized frame difference below 0.55/255 in a 6-frame window. These are adjustable analysis defaults, not automatic universal aesthetic laws. Review against storyboard intent, fps, image dimensions, compression, action regions and approved transitions. An intentional cut/hold/exposure change must carry shot/frame ID, reason and evidence. A failed metric cannot be relabeled intentional without independent review.

### 18.3 Facial expression and anatomy
- Generate B/C/D/E and all project viseme samples for every speaking character family and key emotion. Angry/hostile dialogue must not read as smiling; grief must not collapse to a neutral oval; toothless characters must not show teeth or detached lip cushions.
- Inspect actual rendered mouth anatomy at native resolution: tooth/tongue containment, lip outlines, jaw motion, moustache/beard offsets, eyelids, gaze and tears.
- Character sheets must include child/adult/elderly proportions, silhouette, beard/tupi/headwear, shoulder anatomy, hands and genuine sitting/kneeling/lying/crouching poses where used.
- A character's silhouette and face must remain recognizable at wide, medium and close scales; palette swaps are not unique character design.

### 18.4 Prop scale and semantic recognition
Story-critical props must have a plausible physical scale anchor and remain recognizable at native output resolution. Test projected scale against a known character/hand/table/door. Verify material, silhouette, texture, state, orientation, contact shadow, hand grip and physical transfer. Food/liquid must obey gravity and have a visible source/container/tool. A prop represented as a plain rectangle or tiny geometric icon fails if its narrative identity cannot be recognized without narration.

### 18.5 Soundscape event coverage
Create `soundscape-coverage.json`. Every `mustHear` narrated/action event maps to an audible Foley/ambience/score cue or documented intentional silence with review evidence. After final mux, run the FFmpeg-backed audio analyzer, verify the media-bound SHA-256 and duration/codec/sample-rate/channel contract, review all detected silence ranges, and validate the final encoded stream. Each `mustHear` cue requires per-event audible-listening evidence; a cue file existing is not proof it is audible in the MP4. Ambience hiss does not satisfy missing action Foley. Do not impose an arbitrary total cue quota; coverage is event-driven. Check location-specific perspective, cue gain automation, dialogue masking, true peak, loudness target, sync, clicks and actual mux playback. Intentional emotional silence is valid when designed and documented.

### 18.6 Dialogue UI and text geometry
After final text shaping and collision placement, validate the entire box including border/shadow and safe area. Recompute the tail after moving the bubble; tail must point toward the visible speaker's actual mouth anchor. Review native 1080p and mobile scale. If the bubble harms the cinema language, use approved subtitles or no UI; lip-sync must continue independently.

### 18.7 Shot rhythm, bookends and dead zones
Use shot-level motion contracts: `ACTIVE`, `SUBTLE`, `INTENTIONAL_STILLNESS` or `STATIC_INSERT`. Long shots require meaningful visual beats or a justified intentional hold. Do not solve pacing by random cuts or forced motion. Check repeated composition, solo-CU dominance, two-shot/listener/reaction coverage, dialogue ping-pong and short flash segments. The opening hook, climax and final image each receive an explicit visual/sound/motion plan and rendered review.

### 18.8 Required V7 validators and evidence
- `analyze_rendered_video.py` — OpenCV full-frame scan and native-resolution selected frames/contact sheets; run in GitHub Actions using `tools/requirements-video-audit.txt`.
- `analyze_rendered_audio.py` — ffprobe/EBU R128/silence scan of the actual muxed audio stream, bound to the final container hash.
- `generate_forensic_evidence.py` — generates native-resolution crops, per-category contact sheets and optional short motion clips from a declared frame/ROI plan.
- `validate_forensic_evidence_manifest.py` — verifies generated evidence hashes, dimensions, categories and source-video identity.
- `validate_rendered_audio_analysis.py` — checks audio metrics, event/silence overlap and listening review against the final media hash.
- `validate_rendered_film_analysis.py` — reconciles short segments, exposure jumps and near-still shots against reviewer-approved rationale.
- `validate_soundscape_coverage.py` — event-to-cue / intentional-silence coverage, per-event audibility evidence, score-plan decision, cue paths and mix-listening evidence.
- `validate_shot_rhythm.py` — shot durations, long-hold reasons, motion contracts and dialogue coverage review thresholds.
- `validate_dialogue_ui_geometry.py` — final bubble/subtitle box bounds and speaker-tail geometry.
- `validate_prop_scale.py` — declared physical scale, native-resolution recognition and contact evidence for critical props.
- `validate_expression_visemes.py` — emotion/viseme compatibility, toothless state and jaw/mouth coverage.
- `validate_visual_proof_pack.py` — required visual/audio evidence categories, source/render identity, defect closure evidence and independent review.

Run `tools/tests/test_v7_validators.py` and `tools/validate_schema_templates.py --root .` after installing the pinned video-audit requirements. The video analyzer needs OpenCV/NumPy/Pillow; the native evidence generator and its manifest verifier need OpenCV/Pillow; audio analysis needs FFmpeg/ffprobe; schema-template validation uses pinned `jsonschema`; other V7 contract validators use the Python standard library. Run heavy analysis in GitHub Actions, not the user's local workstation. The video analyzer stores selected original-resolution frames as well as contact sheets. The targeted evidence generator also preserves native crops and optional motion clips; category sheets are navigation aids, not native-pixel approval. The review plan must bind to the exact source MP4 SHA-256.

### 18.9 Release gate
No V7 release claim is allowed without the two-wave report, actual MP4 hash, full decode, rendered-pixel analysis, all-shot contact sheets, anomaly review, audio event coverage, native-size anatomy/prop/UI sheets, motion clips, opening/climax/ending review, chunk seams and independent reviewer sign-off. P0/P1 defects remain release blockers. Intentional exceptions require a reason and evidence. Synthetic tests validate tools only; they do not certify a production film.



## 19. V8.0 — Pose, Hand, Prop, Set and Opening-Hook Proof Enforcement

V8 is an additive cumulative upgrade. Keep V7 and every earlier foundation, validator, public-repository rule and GitHub cloud-first workflow. The active playbook range is now 08–90; there is one active instruction file, this `SKILL.md`.

### 19.1 Treat the new audit as build-specific evidence, not universal coordinates
The supplied `FULL FILM CREW AUDIT & v7 CINEMA REDESIGN BLUEPRINT` concerns one audited source/render. Its root-cause hypotheses, file/line references and numeric offsets must be reproduced against the current project before editing. Do not copy a `torsoDropY`, local mouth coordinate, seat y-position, scale multiplier or other numeric fix into another rig without recomputing local → world → stage → camera transforms and verifying dependent variants. Preserve approved story and design intent.

### 19.2 Pose topology and grounded seating are first-class contracts
- Distinguish `seated_floor`, `seated_chair`, `seated_bench`, `kneeling`, `crouching`, `lying`, `curled`, `standing` and supported poses. Do not reuse one generic seated blob.
- Verify torso/pelvis/thigh/shin/foot topology, seam overlap, required parts, real occluders and world-space support contacts. A visible seated character cannot be a head/torso floating above a disconnected lap; a bench pose must include coherent legs/feet or a justified tucked pose.
- Seat/floor contact uses geometry plus style-appropriate contact cues; shadows do not hide gaps. Chair poses need a real chair and a reachable desk/table.
- Entering/leaving a pose requires anticipation, weight transfer, contact and recovery. The pose must remain sound while talking, breathing, reaching, shivering and under camera movement.
- Required data and tools: `pose-contact.json`, `schemas/pose-contact.schema.json`, `templates/pose-contact.template.json`, `tools/validate_pose_contacts.py`.

### 19.3 Hand anatomy and grip contract
- Build a reusable forearm/wrist/palm/thumb/four-finger system with character- and perspective-specific variants. Human hands have five digit records; visible digits need articulated joints and hidden digits need a declared physical occluder. Do not force all digits visible when perspective legitimately hides them.
- A grip includes thumb opposition, opposing finger contact, wrist/forearm continuity, object response and hand/prop motion. A mitten/banana/lobster claw is not acceptable for story-critical hand macros.
- Keep stylized design coherent; anatomy does not mean photorealism. The action and object ownership must read at native output size.
- Required data and tools: `hand-anatomy.json`, schema/template and `tools/validate_hand_anatomy.py`.

### 19.4 Prop/body/tool anchor contract
- Mouthpieces, hands, props, surfaces, feet, tools and light emitters use explicit named anchors with matching coordinate spaces. Record contact frames, maximum gap, relative drift, penetration state and review evidence.
- An inhaler must meet the mouth, a hand-held object must follow its grip, a torch beam must originate at the visible emitter and illuminate the target that the character looks toward, and pouring must show a physical source/tool/gravity path.
- Recompute anchors when head, jaw, body, hand, camera or rig scale changes; no stale static coordinates.
- Required data and tool: `prop-anchor.json`, schema/template and `tools/validate_prop_anchors.py`.

### 19.5 Production design, set inventory and visual hierarchy
- Every significant set has a researched location bible, angle/layout guide, semantic item inventory, plausible dimensions, materials, camera view, depth layers, variation and negative-space intent.
- Repeated stock is allowed but must read as varied real merchandise or have an explicit intentional-repeat reason. No accidental copy/paste grids, giant hero garments/fish, floating props, flat Tetris shelves, fake pseudo-text or empty void inserts.
- Do not overfill every shot. Keep negative space when composition/emotion needs it; record why. Prioritize silhouette/readability before microdetail.
- Bangladeshi shop/office/mess/dhekighor elements are research prompts, not stereotypes or universal mandatory decor. Record source references and label unsupported specifics `UNVERIFIED`.
- Required data and tool: `set-inventory.json`, schema/template and `tools/validate_set_inventory.py`, plus native set/angle sheets.

### 19.6 Turn, gaze, locomotion and action direction
- No visible mid-shot `flipX` snap-turn. Animate eye lead, head, shoulders, torso, pelvis/feet and gaze settle, or use a motivated cut. Check mirrored costume asymmetry/text/props.
- Every key action has a gaze target and screen-direction contract. A torch, inhaler, handoff, grip or look must align the actor's eyes/head/body with the target.
- Walking/running has foot-plant, weight transfer, stride, torso balance, arm swing and cloth follow-through; translation without foot traction fails.

### 19.7 First-minute hook and cadence
- Plan the first 60 seconds line-by-line with visual question, reveal, contrast, action, emotional shift, shot scale, camera, sound and transition. A roughly 3–4.5 second average beat may guide planning, but is not a mandatory cut quota.
- Each cut adds information/reaction/reveal/geography. Do not replace static boredom with arbitrary strobing. No long multi-event narration may sit on one unchanging still unless intentional and justified.
- Remove paper-cutout left/right flips. Use tracking, match cuts, motivated lights/doors/geography and coherent screen direction.
- Required data and tool: `opening-hook.json`, schema/template and `tools/validate_opening_hook.py`; review the full rendered first minute with audio at normal speed.

### 19.8 Narration verb-to-visual-action proof
A character or prop merely appearing in frame does not satisfy a narrated action. Every MUST_SHOW event must specify source line, actor, exact verb, target, visible result, shot IDs, rendered frames and motion proof when movement/contact is described. For example, standing near a pillar is not gripping it; holding a torch is not illuminating the person; having a child nearby is not grabbing the child's hand. An abstraction/metaphor requires approval and cannot silently replace a literal event. Use `visual-action-proof.json` and `tools/validate_visual_action_proof.py`.

### 19.9 Five-wave implementation order
1. Baseline the current commit/media hashes and reproduce defects.
2. Repair character pose topology, body seams and support contacts.
3. Build the hand system and prop/body/tool anchors.
4. Rebuild researched locations, scale, merchandise and set inventory.
5. Re-direct the opening and all MUST_SHOW events; render targeted native-size proof cases before full film.

Each wave must have bounded source diff, test output, cloud render identity, native stills/motion clips, defect-register updates and a rollback point. Shared-rig changes require dependent-variant regression renders.

### 19.10 V8 release gates
Run all cumulative V5/V6/V7/V8 regressions, schema/template checks and package hash validation. Run all six V8 validators. Review seated-pose sheets, hand/grip crops, anchor motion, set inventory/angle sheets, opening 60-second playback and every known defective shot. P0/P1 defects block full render/release. Synthetic tests validate tools only; they do not certify the actual film. Final approval still requires exact source/render hashes, full MP4 decode, pixel/motion/audio review and independent sign-off.
