# Playbook 87 — Story-Action Specificity & Narration Event Visual Proof

## Purpose
Prevent a scene from containing the right character/prop but failing to show the actual verb in the narration (e.g., a fish on screen but no hand grabbing it; a person near a pillar but not holding it; a calendar visible but not showing the described change).

## Event decomposition
For every story-relevant utterance, split the narration into atomic visual events. Each event records:
- source line/time/frame range and factual context;
- actor, action verb, target/receiver, location and emotional intention;
- starting state, anticipation, action/contact, visible result and ending state;
- essential object/state/quantity and what must not contradict the line;
- shot IDs, composition, camera, motion and sound cue;
- proof frames and a motion clip when the verb implies movement/contact.

Examples: `Ma stands by pillar` is not equivalent to `Ma grips pillar`; `Rasel holds torch` is not equivalent to `torch beam reveals Ma`; `Runa is near child` is not equivalent to `Runa grabs and pulls child's hand`; `a calendar is present` is not equivalent to `date 31 appears or transforms`.

## Rendered event verification
Review the action at the moment it happens, not only a later still. Verify hand/prop contact, body response, visible result, correct subject, location, temporal order and shot continuity. A generic portrait, icon, symbolic substitute or prop-only insert does not satisfy a literal action unless approved as a deliberate metaphor.

## Source fidelity
Do not add unapproved events or rewrite the story to make the visuals easier. When source narration is ambiguous, preserve it and flag the ambiguity for user/producer decision; do not silently invent the missing action. Distinguish literal depiction, approved visual metaphor and inferred detail in the record.

## Validation
Use `visual-action-proof.json`, its schema/template and `tools/validate_visual_action_proof.py`. Every `MUST_SHOW` event needs a concrete action verb, actor/target when applicable, one or more shot references, rendered event evidence and reviewer disposition. Physical actions require motion evidence; static facts/objects may use native-resolution frames.
