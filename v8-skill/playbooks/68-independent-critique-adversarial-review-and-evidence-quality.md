# Playbook 68 — Independent Critique, Adversarial Review & Evidence Quality

## Review separation
The implementation agent must not be the sole approver of its own work. Run an independent critic pass against source, canonical ledgers, rendered evidence and acceptance criteria. The critic must inspect defects without being primed only with the implementation agent's success narrative.

## Adversarial review questions
- What would make this shot/story confusing if the viewer had never read the script?
- What object, gesture, reaction, location clue or fact is missing?
- What changes between cuts without an on-screen or time-based cause?
- Which character, prop, sound, text or camera movement is present in code but absent in the render?
- What could fail only at frame 0, a chunk boundary, the final frame, a rare glyph, a long dialogue line or a low-memory worker?
- Does the evidence prove the claim, or merely show a nearby still frame?

## Evidence levels
- `E0`: source/config assertion only.
- `E1`: automated static/data test.
- `E2`: unit/integration test or measured render metadata.
- `E3`: native-resolution still/contact sheet.
- `E4`: motion clip with audio when applicable.
- `E5`: full playback and final file verification.

Match evidence to claim. Lip-sync/acting/editing claims require E4; full-film completeness requires E5. Screenshots cannot prove motion or audio sync.

## Findings
Each finding includes ID, severity, exact location, observed symptom, expected behavior, root cause or hypothesis clearly labeled, reproducible steps, evidence, owner, fix, regression test and retest result. Do not confuse symptom with root cause.
