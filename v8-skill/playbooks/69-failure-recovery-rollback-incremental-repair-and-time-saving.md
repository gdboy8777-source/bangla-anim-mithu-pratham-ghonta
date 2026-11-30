# Playbook 69 — Failure Recovery, Rollback, Incremental Repair & Time Saving

## Diagnose before patching
Reproduce the failure on a small deterministic fixture. Identify the earliest failing layer: input, schema, timeline, component, browser render, chunk, assembly or delivery. Fix the earliest common cause rather than patching every downstream scene.

## Efficient repair strategy
1. Group defects by shared root cause/component.
2. Fix one root cause and add a regression test.
3. Re-run the smallest relevant test set.
4. Render affected shots plus before/after boundaries.
5. Run related regression scenes.
6. Run full film only at milestone/release or when shared changes affect the whole film.

## Avoid wasted compute
- Do not render the full film after every text/code tweak.
- Use low-resolution/short-range previews for layout; native 1920×1080 evidence for final visual QA.
- Cache only immutable reusable outputs with hash keys.
- Do not rebuild unaffected assets. Do not reuse stale artifacts from a different commit.
- Stop runaway jobs, duplicate dispatches and obsolete workflows.

## Recovery classes
Transient infra: retry with backoff. Deterministic code/input: fail fast. Resource exhaustion: profile, split workload or raise resources within available limits. Corrupt artifact: discard and rebuild from verified inputs. Bad patch: rollback task branch. Secret leak: revoke/rotate first, then clean history with approval. Public accidental media release: initiate incident response and do not pretend deletion fully retracts downloads/forks.

## User reporting
Report what failed, root cause status, exact files/jobs affected, what was retried, what was rolled back and remaining risk. Do not hide failures behind green final summaries.
