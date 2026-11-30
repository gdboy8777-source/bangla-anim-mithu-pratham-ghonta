# Playbook 49 — Physical Acting, Contact, Prop Transfer & Reaction Proof

## Purpose
Prevent characters from merely sliding near one another while the narration describes embraces, hand-grabs, money handoffs, touching feet, knocking, kneeling, carrying or other physical actions.

## Action-to-contact contract
Each story-critical physical action has a choreography record with: actor, receiver, action verb, target body/prop, start/anticipation frame, approach, contact point, contact frame/range, force/response, release, recovery, camera coverage and evidence frames.
- Use existing rig limbs; do not draw duplicate detached overlay arms/hands while the original arm remains visible.
- Contact is visible and anatomically plausible. Hands wrap around the right surface; wrists/elbows/shoulders respond; object and receiver react with appropriate weight.
- An embrace requires actual arm placement and torso proximity; a handhold requires hands to meet and remain connected; a handoff requires transfer of prop ownership; knocking requires hand-to-door contact and door response where appropriate.
- When story says a person sits, lies down, kneels, cradles, picks up or puts down something, show that body-state change. Do not substitute parallel translation or a nearby static pose.
- For grief, fear, shame, cold, pain and exhaustion, encode body mechanics: tremor, hunch, recoil, guarded breathing, head drop, weight collapse, protective reach, wiping tears, etc. Use restraint appropriate to style.

## Listener and crowd reaction
- The non-speaking character has an attention target and timed reaction: glance, flinch, lean, withdrawal, lowered eyes, hand movement or stillness with an explicit dramatic reason.
- Crowd composition uses depth clusters, varied poses, attention directions and individual activity. Avoid evenly spaced horizontal rows unless the story intentionally stages them that way.

## Prop state and ownership
- Every hand-held prop has an owner/state: `ON_SURFACE`, `HELD_LEFT`, `HELD_RIGHT`, `TRANSFER_IN_PROGRESS`, `HELD_BY_OTHER`, `DROPPED`, `STORED` or project-defined equivalent.
- Prop ownership changes at a specific contact/transfer frame. It cannot teleport between character hands or from hand to floor.
- Money, letters, food, medicine, inhalers, bundles, clothing and household objects use the exact story-defined quantity, shape and state.

## Acceptance tests
- Render contact sheets for pre-contact, contact, peak action and post-release frames.
- Render motion proxies for each critical interaction and inspect contact continuity, limb count, grip, weight and reaction.
- Fail any story-critical physical action that is only implied by nearby positioning when the narration explicitly describes contact.
