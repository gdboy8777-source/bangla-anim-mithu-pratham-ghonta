# Playbook 51 — Line-by-Line Narration-to-Visual Coverage & Event Order

## Purpose
Ensure the film shows the actual event, object, action, expression, reaction and result described by every important narration/dialogue line, in the correct order—not merely a related background or generic portrait.

## Coverage graph
Build a traceability graph:
`source utterance/phrase → semantic event(s) → storyboard panel(s) → shotId(s) → scene/component/asset IDs → rendered evidence frame/clip → QA status`.
Every edge uses stable IDs. Do not rely on free-text notes alone.

## Decompose composite narration
- Parse each utterance for actors, verbs, objects, attributes, quantities, location, time, emotion, cause/result and temporal order.
- If one line describes multiple sequential actions, create separate ordered visual events. Example classes: remove jewellery → sell it; boil rice → press dheki → show cracked heel; knock → door opens → shutter closes; hand grasps → note transfers → hand releases.
- An event may be shown literally, through an explicitly planned metaphor/flashback or through a justified reaction hold. Record the chosen method and why it preserves the meaning.
- Do not put an insert before the narration mentions the fact unless the approved edit plan identifies it as anticipation, foreshadowing or a deliberate reveal.
- Do not place an action one shot late simply because that shot already has a convenient prop.

## Required mapping per event
Each event has: event ID, source utterance ID, actor, action verb, target/object, required prop/location, expected start/end anchor, assigned shot IDs, visibility priority, expected visual state, and render-evidence references.
- Essential story actions/objects are `MUST_SHOW`; supporting facts can be `SUPPORTING`; deliberate omission/metaphor requires an explicit approved note.
- A dialogue-only close-up is not accepted as the only visual for a line whose meaning is a physical event unless the line intentionally calls for a reaction rather than showing the event.
- Check that the event appears at the right moment and stays long enough to be understood.

## Coverage metrics
- Report utterance coverage, event coverage and critical-event coverage separately. Aggregate coverage must never hide a missing event or missing line.
- Hard gate: 100% of `MUST_SHOW` events are mapped to shots and have rendered evidence. Each evidence item is visually reviewed for semantic correctness; file existence alone is not proof.
- Any unmapped source utterance must be an explicitly justified intentional hold, voice-over over a relevant visual, or user-approved exception.
- No missing, reordered or contradicted event may pass because the overall percentage is high.

## Acceptance tests
Generate a line/event/shot matrix sorted by source time. Inspect first/middle/last frames of each assigned event and action contact points. Review every out-of-order, unmapped, duplicate, contradictory or evidence-missing record.
