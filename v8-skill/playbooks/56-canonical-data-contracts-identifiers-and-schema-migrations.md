# Playbook 56 — Canonical Data Contracts, Stable IDs & Schema Migrations

## Canonical records
Every production entity receives a stable ID: utterance, semantic event, shot, scene, character, rig, asset, location, prop, dialogue span, cue, sound event, fact, render chunk, evidence item and defect. IDs are immutable after publication; display names may change.

## One source of truth
- Story text, event order and factual details come from the approved script and fact ledger.
- Master audio timing comes from probed source media and the approved alignment record.
- Character appearance comes from the canonical character bible/model sheet and wardrobe-state ledger.
- Set geography and set dressing come from the location bible.
- Actual shot boundaries come from one authoritative timeline.
- Cue data, render manifests, subtitles and reports are derived artifacts, never alternate masters.

## Data-contract rules
- Every foreign reference must resolve to exactly one canonical ID.
- Reject duplicate IDs, dangling references, ambiguous aliases, case-only path collisions and silently reused IDs.
- Use enums for statuses/types, numeric units for time/size, explicit units for currency/measurements, and ISO dates with timezone where relevant.
- Declare schema version and migration version. Validate before and after migration.
- Migrations must be deterministic, reversible where practical, and include a before/after record count plus referential-integrity report.
- Never mutate the source file in place when a derived timeline/ledger can be written separately.
- JSON Schema validates shape; semantic validators must separately validate uniqueness, ranges, chronology, cross-references and business meaning.

## Fail-closed conditions
Unknown schema version, missing mandatory field, duplicate ID, unresolved required reference, unsupported enum, stale generated file or migration without provenance blocks downstream render. Do not fill missing values with plausible defaults unless the schema explicitly defines that default.
