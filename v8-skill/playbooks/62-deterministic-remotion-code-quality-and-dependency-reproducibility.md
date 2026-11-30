# Playbook 62 — Deterministic Remotion Code, Quality & Dependency Reproducibility

## Deterministic frame contract
A frame is a pure function of `frame`, immutable props and versioned data. Prohibit `Math.random()` without a seeded deterministic function, wall-clock time, network fetches at render time, browser storage, mutable global state, nondeterministic iteration, race-dependent asset loading and uncontrolled CSS animation.

## React/Remotion implementation safety
- Respect React hook rules; no hooks in loops, conditions or nested callbacks.
- Use Remotion frame/time APIs and `interpolate`/`spring` with explicit clamp/easing behavior. Avoid manual math that yields NaN/Infinity at boundary frames.
- Every animation handles frame 0, last frame, negative/overshoot inputs and composition duration boundaries.
- Use stable keys and stable IDs. Avoid index keys for reorderable assets and duplicate SVG definition IDs.
- Keep component props/schema typed and validate runtime data. Do not swallow render errors into blank fallback elements.
- Avoid expensive work in render: parse/precompute data outside per-frame render when possible; do not load network assets per frame.

## Build reproducibility
- Pin Node/runtime and package manager versions; commit exactly one authoritative lockfile. Use `npm ci`, `pnpm install --frozen-lockfile` or equivalent immutable install.
- Pin Actions by immutable commit SHA for security-sensitive workflows, or apply the project's reviewed pinning policy.
- Record Remotion, React, renderer, FFmpeg and font versions.
- Reject floating `latest`, unpinned git branches, silent major upgrades and mixed package-manager lockfiles.
- Use deterministic seed, asset hashes, schema version and commit SHA in each render manifest.

## Tests
Run typecheck, lint, unit tests, composition discovery, deterministic double-render comparison for representative frames, boundary-frame tests, and source scans. A build passing on one worker is not proof of deterministic rendering.

## Static source guard
Run `tools/validate_remotion_source_policy.py --root . --paths src` before render. Unapproved `Math.random`, wall-clock APIs, timer-driven animation, render-time network calls and 3D/WebGL imports fail. Exceptions must be narrow, path-specific and documented in a checked-in allowlist with a reason; the scanner is conservative and must be paired with ESLint/typecheck and deterministic rendered-frame comparisons.
