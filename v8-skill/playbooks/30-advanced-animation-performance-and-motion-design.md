# Playbook 30 — Advanced Animation Performance & Motion Design

## Purpose
Turn character motion from generic transform changes into readable, emotionally motivated 2D performance. This playbook applies to every principal character and to supporting characters when their action is story-relevant.

## 1. Performance breakdown
For each meaningful action, define:
1. **Intent:** what the character wants, fears, notices or decides.
2. **Attention target:** who/what they look at, including gaze shifts before/after action.
3. **Preparation/anticipation:** weight shift, eye lead, hand preparation, compression or pause where appropriate.
4. **Primary action:** key poses and path of motion.
5. **Breakdowns:** intermediate poses that define arcs, overlap and timing.
6. **Contact/result:** precise hand/foot/object/environment contact.
7. **Reaction/follow-through:** body parts and props settle with believable delay.
8. **Recovery/next intent:** the next action must grow from the previous pose, not pop to a default idle.

## 2. Motion construction rules
- Use authored key poses, breakdowns and deterministic interpolation. Do not rely on one generic CSS transition for complex acting.
- Use timing and spacing to communicate weight, speed, hesitation and emotion. Equal spacing is not the default.
- Respect arcs for hands, head, torso and carried props unless the action is intentionally linear.
- Apply anticipation, follow-through, overlapping action and squash/stretch only where the art style and anatomy support them.
- Feet must plant or visibly transfer weight. Avoid skating, floating, rubber limbs and sudden root-position snaps.
- Build distinct cycles/states: idle variants, listening, speaking, thinking, walking, hurried walk, running, tired movement, turning, reaching, carrying, sitting, standing and emotional reactions when needed.
- Idle behaviour is subtle and context-specific. Breathing/blinking alone does not count as complete performance during an active beat.
- Secondary motion (hair, scarf, loose cloth, sleeves, accessories, bag straps) follows primary acceleration and settles believably. It must not move independently without cause.
- Hand/finger poses must match grip, contact and emotional intent. Props attach to the correct hand only after contact.
- Use animation state transitions with explicit start/end poses and continuity. Never teleport between unrelated cycles.
- Every animation is a deterministic function of frame, fixed props and authored data. No wall-clock timers, unseeded random motion, mutable simulation or network calls during render.

## 3. Motion libraries and reuse
- Create reusable motion primitives, but vary timing, pose offsets and gesture selection by character, context and intent.
- Store motion clips as versioned data with stable character/action IDs, fps, duration, key poses, interpolation/easing, root path, contact markers and secondary-motion tracks.
- Use deterministic authored variation. Do not use the same synchronized idle/walk loop for every character.
- Make loops seamless at the boundary and verify the loop does not visibly jump.

## 4. Evidence and acceptance tests
- Create cloud-rendered motion tests for: idle → notice → turn; walk → stop → turn → walk; reach → grasp → lift → carry → release; sit → stand; emotional shift; speaking → pause → listening.
- Review clips at real playback speed and frame-by-frame around contacts, starts, stops and turns.
- Track foot-slip, pose-pop, limb inversion, contact delay, wrong-hand ownership, missing anticipation and repeated generic gesture as named defects.
- No principal character can pass active-scene QA using only blinking/breathing/lip movement while the body/action should participate.

## Required artifact
`docs/animation-performance-bible.md` or the project's canonical equivalent, plus motion-test clips and QA records. Do not create a duplicate if an existing motion bible can be extended.
