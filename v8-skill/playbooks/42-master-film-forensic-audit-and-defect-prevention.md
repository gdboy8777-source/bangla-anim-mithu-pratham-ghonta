# Playbook 42 — Master-Film Forensic Audit & Defect Prevention

## Purpose
Turn the user's supplied forensic audit pattern into a repeatable, evidence-led prevention system. This playbook treats defects as system failures with root causes, not isolated frame blemishes. It must be applied to new productions and existing-film repairs.

## Source authority and scope
- The detailed audit supplied with the V5 upgrade is a **user-provided case study**. Its file names, frame numbers, dialogue counts, dates, currency amounts, line IDs and measured percentages belong to that specific film. Do not copy those values into another project as facts or universal thresholds.
- Reuse the failure classes: truncated lip-sync, unbound speaking rigs, malformed mouth geometry, duplicate faces, child/adult proportion mismatch, costume teleportation, one-frame cut ping-pong, missing location context, flat backgrounds, camera math that clamps movement, no parallax, frozen acting, absent physical contact, timeline/story mismatch, prop/fact errors, and inadequate visual evidence.
- Do not claim that a defect exists in a project until the source, render or supporting report has actually been inspected. Mark findings as `CONFIRMED`, `SUSPECTED`, `NOT_TESTED`, or `NOT_APPLICABLE`.

## The seven forensic passes (all required for a full-film audit)
1. **Narration/audio/timeline pass:** reconcile the approved transcript, master audio, utterance IDs, absolute timestamps, shot boundaries and semantic visual beats. Confirm the final audio duration and last frame, not only the first half or an arbitrary sample.
2. **Lip-sync data-to-rig pass:** compare the complete dialogue-span inventory against cue duration, cue coverage, speaker ownership, per-chunk status and the mouth-shape prop delivered to every visible speaking rig at every shot scale.
3. **Mouth anatomy and character identity pass:** inspect SVG mouth clipping, teeth/tongue containment, lip geometry, jaw motion, toothless/age-specific design, unique character anatomy, age proportions and costume continuity in wide, medium and close shots.
4. **Edit/camera/location pass:** inspect every cut boundary, short shots, dialogue-pause transitions, recurring compositions, OTS/two-shots, required location IDs, camera transform bounds, overscan, parallax and practical-light movement.
5. **Acting/contact/prop pass:** inspect active performer and listener acting, locomotion, body mechanics, hand-object contact, physical transfers, embraces, kneeling, falls, crowd staging and environmental reactions.
6. **Narration-to-render semantic pass:** compare every utterance and every meaningful action/object/fact against what actually appears in the assigned rendered frames. Check order, timing, quantities, names, dates, seasons, weather, locations and prop identity.
7. **Native-render evidence pass:** inspect the actual full-resolution render using frame samples, contact sheets, motion clips, targeted dialogue playback, cut-boundary playback and full-film playback/listening when feasible. Technical build success and still frames alone are never proof of animation quality.

## Audit execution rules
- Build a stable `defectId` for every finding and attach: severity, category, affected scene/shot/utterance/asset IDs, first/last frame, source evidence, render evidence, root cause, proposed source-level fix, regression tests and status.
- Reproduce each defect on the smallest useful test composition before changing shared code. Then fix the shared root cause and re-run every dependent scene/rig/shot.
- Trace failures through `source data → timeline → React/Remotion component → frame output → encoded film`. Do not patch only the final frame or mask a systemic source bug with a local exception.
- A test is not passed because the agent wrote a checklist item. A pass requires executable test output or rendered evidence and a reviewer decision where aesthetics/anatomy are involved.
- Parallelize independent forensic passes in GitHub Actions; consolidate findings into one canonical report before fixes. All heavy processing remains cloud-first under Playbook 29.

## Severity
- **P0:** corrupted/incomplete film, missing audio/video segment, exposed secret/restricted payload, or a release that cannot be trusted as the approved deliverable.
- **P1:** missing or wrong dialogue mouth motion, wrong visible speaker, wrong child/adult identity, impossible mouth anatomy, missing essential narrated action, wrong location, major costume/prop/fact discontinuity, unintentional one-frame flash, camera/rig failure that breaks a scene, frozen hero performance, or broken physical contact at a story-critical beat.
- **P2:** repeated generic compositions, noticeable but non-critical style drift, secondary acting omissions, under-detailed props/backgrounds, weak parallax or camera variation.
- **P3:** isolated optional polish not affecting comprehension or continuity.
- Release requires **zero unresolved P0/P1**. P2/P3 can remain only with explicit rationale, owner, and user-facing disclosure; a large repeated P2 pattern may be promoted to P1.

## Required outputs
`docs/forensic/forensic-audit.json`, `docs/forensic/defect-register.json`, `docs/forensic/narration-visual-matrix.json`, `docs/forensic/continuity-ledger.json`, `docs/forensic/evidence-index.json`, plus a concise `docs/forensic/forensic-summary.md`.

## Completion gate
The report must state all seven pass statuses, what fraction of the full duration was inspected, what was sampled versus played in motion, which source files were reviewed, which automated tests ran, and all unresolved findings. Never label a partial sample a full-film forensic audit.
