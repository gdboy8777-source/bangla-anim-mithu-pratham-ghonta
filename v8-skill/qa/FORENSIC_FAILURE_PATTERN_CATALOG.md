# V5 Forensic Failure-Pattern Catalog

This catalog generalizes the user's supplied forensic audit into reusable prevention patterns. It deliberately omits case-specific dialogue, character names, private story facts, file paths, frame numbers and counts. Those must be re-derived from the actual project.

| Failure class | Typical observable symptom | Primary prevention contract | Automated gate | Required human/render evidence |
|---|---|---|---|---|
| Full-duration lip-sync truncation | Cue file ends early; later dialogue plays with closed/frozen mouths; failed chunk treated as silence | Playbooks 31, 43 | `validate_lipsync_coverage.py` checks frame duration, per-span coverage, chunk ownership, status and zero-cue speech chunks | Audio-synced clips at beginning, middle, end and every chunk boundary |
| Mouth anatomy / SVG errors | Teeth outside lips, unclipped tongue, double lip, floating lower lip, frozen jaw, duplicate clip IDs | Playbooks 31, 44 | Static ID scan plus rendered DOM uniqueness test; cue/rig regression | Mouth-shape sheets at native output scale and talking clips for every character profile |
| Same-face / age / wardrobe drift | Children look adult, all adults share a face, costume/accessories change between wide and CU | Playbook 45 | `validate_identity_ledger.py` checks canonical model sheet, feature set, views and wardrobe states | Same-pose cross-scale and age-variant comparison sheets; inspect cuts in motion |
| Dialogue ping-pong / strobe | One-frame or sub-second fallback wide flashes between the same speaker's lines | Playbook 46 | `validate_timeline_strobe.py` detects unmotivated one-frame shots and A→wide→A patterns | Continuous dialogue proxy; inspect every pause and cut boundary |
| Passport-photo editing / fake OTS | Repeated isolated portrait; no shared two-shot, listener reaction or recognizable foreground OTS anatomy | Playbook 46 | Shot-coverage data audit and repeated-composition review | Scene-wide animatic and motion proxy with speaker/listener in the same geography |
| Location teleportation / geography drift | CU uses a generic set; character jumps indoors/outdoors; landmarks disappear | Playbook 47 | `validate_narration_visual_matrix.py` and `validate_continuity_ledger.py` require a valid location/state per shot | Wide/medium/CU/reverse/OTS contact sheets and adjacent-cut playback |
| Camera pan/handheld mathematically clamped | Camera request exists in data but actual translation is zero, especially at zoom 1 | Playbook 48 | `validate_camera_motion.py` compares requested/actual transform at zoom bounds | Render camera calibration clip with measured anchors and no blank-edge exposure |
| Flat environment / absent depth response | Foreground, characters and background move as one flat image; parallax layers are indistinguishable | Playbook 48 | Camera-motion manifest checks distinct depth displacement | Pan/tracking proxy with clear foreground/midground/background separation |
| Frozen mannequin / missing contact | Characters remain rigid during speech or grief; handoff, hug, knock, kneel or prop grab is only implied by nearby positions | Playbook 49 | Interaction manifest and action/contact frame checks | Pre-contact, contact, peak and release frames plus motion proxy |
| Prop ownership / physical continuity | Money, food, bundle, medicine or another prop teleports or changes owner/state | Playbook 49 | Continuity ledger references plus project-specific ownership validator | Hand/prop contact frames across shot boundaries |
| Calendar / clock / numeric / object fact mismatch | Wrong month, season, time, quantity, currency, species, item type or receipt text | Playbook 50 | `validate_continuity_ledger.py` checks fact-to-shot references; project text/prop checks compare rendered content | Native-resolution inspection of every fact-bearing prop; verify against approved fact ledger |
| Narration-to-visual mismatch / missing beat | Narration describes an action/object/result not shown, or insert appears before its cause | Playbook 51 | `validate_narration_visual_matrix.py` checks every MUST_SHOW event, shot reference, ordering and evidence link | Line-by-line event reel; verify visible action and semantic match, not only a generic portrait |
| Incomplete forensic approval | Build passes or contact sheet looks good, but movement/audio/late-film sections were never played | Playbook 42, 52, 53 | Seven-pass report and evidence-level completion | Motion clips, audio-synced review and honest full-playback statement |

## Required defect-to-regression mapping
For every confirmed finding, record `defectId → patternClass → rootCause → sourceFixCommit → regressionTestId → evidenceAfter`. Do not close a defect merely because the source file changed. The relevant automated test and rendered evidence must pass.

## Fail-closed examples
- Speech-bearing chunk with zero output cues: fail.
- Required visible dialogue span with any uncovered voiced frame: fail.
- `MUST_SHOW` event with no shot/evidence: fail.
- Missing shot location or authoritative fact link: fail.
- Unjustified one-frame shot: fail.
- Canonical character feature/costume state mismatch: fail.
- Camera request not reflected in actual transform: fail.
- P0/P1 defect still unresolved: release blocked.

Automation can prove data references and numerical contracts; it cannot by itself decide whether a rendered face looks natural, an embrace feels emotionally true, an OTS reads clearly, or a shot tells the right story. Those require rendered visual review.
