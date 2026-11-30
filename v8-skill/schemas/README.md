# V8 JSON Schema Index

This directory contains the 36 active JSON Schema 2020-12 contracts used by the V8 production pipeline. They validate structure; the matching Python validators check semantic links, uniqueness, frame ranges, coverage and evidence. A schema pass does not prove that a rendered frame or film is visually correct.

## Main contract groups
- Story, timing and dialogue: `narration-visual-matrix`, `timeline-contract`, `bengali-lipsync`, `lipsync-integrity`, `speaker-rig-binding`, `storyboard-animatic`.
- Character and performance: `animation-performance`, `character-identity-ledger`, `expression-viseme-compatibility`, `pose-contact`, `hand-anatomy`, `prop-anchor`.
- Sets, assets and continuity: `asset-manifest`, `continuity-fact-ledger`, `set-inventory`, `prop-scale`, `camera-motion-test`.
- Render, evidence and delivery: `render-chunks`, `rendered-film-analysis`, `rendered-film-review`, `rendered-audio-analysis`, `rendered-audio-review`, `visual-evidence-plan`, `visual-proof-pack`, `release-evidence`, `delivery-verification`.
- Public cloud execution and safety: `cloud-job-manifest`, `change-safety`, `audio-delivery`, `text-layout`, `dialogue-ui-geometry`, `shot-rhythm`, `soundscape-coverage`, `opening-hook`, `visual-action-proof`, `forensic-audit`.

All template IDs, asset IDs, hashes, paths, timestamps and evidence locations are placeholders until replaced with real project data. Keep story text, private audio and unapproved source media out of public logs and artifacts. Run `python tools/validate_schema_templates.py --root .` and then the semantic validators.
