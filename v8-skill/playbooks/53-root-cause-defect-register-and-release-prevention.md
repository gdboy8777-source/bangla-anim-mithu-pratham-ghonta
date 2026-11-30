# Playbook 53 — Root-Cause Defect Register & Release Prevention

## Purpose
Make defects repeatable to diagnose, fix at source, and prevent from returning in later episodes/films.

## Defect record
Every defect uses: stable ID, title, category, severity, status, affected IDs/ranges, reproduction steps, expected result, actual result, source file/component, root cause, fix commit, regression test ID, before/after evidence, reviewer and waiver (if any).

Statuses: `NEW`, `REPRODUCED`, `ROOT_CAUSE_FOUND`, `FIX_IN_PROGRESS`, `FIXED`, `REGRESSION_PASSED`, `WAIVED_WITH_APPROVAL`, `REOPENED`.

## Root-cause rules
- Group symptoms that share a cause. Example: missing second-half lipsync, zero-cue chunks and final-span dead mouths may share a failed chunk merge; fix the pipeline, not each shot.
- Distinguish source-data, timeline, component wiring, rig geometry, camera math, asset design, render configuration, encoding and editorial causes.
- Do not mark fixed after changing source code. Require the exact regression case to pass and affected rendered clips to be reviewed.
- For systemic changes, rerun all dependent scenes/rigs/shot scales and at least one end-to-end film segment, including the last chunk.
- Add each confirmed defect pattern to a permanent regression suite so it cannot recur silently.

## Release gates
- P0 and P1 must be zero unresolved.
- No missing dialogue cue chunk, uncovered visible-speaker span, missing required story event, broken identity, wrong location, wrong authoritative fact, unintentional 1-frame cut, duplicate rendered SVG ID, missing critical prop contact, incomplete chunk range or corrupt native render may pass.
- P2/P3 require documented acceptance rationale; repeated defects across many shots are escalated.
- No checklist checkbox can be marked pass without linked test output/evidence ID.
- The final release report lists confirmed defects, tests, waivers, evidence level and remaining unknowns.
