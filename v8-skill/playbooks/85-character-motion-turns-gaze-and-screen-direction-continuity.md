# Playbook 85 — Character Motion, Turn Transitions, Gaze & Screen Direction

## Purpose
Prevent abrupt `flipX` snaps, characters turning without head/body anticipation, torch/prop actions that contradict gaze, sliding locomotion, and characters staring at camera or empty space while interacting.

## Facing and turn contract
- Never toggle facing/`flipX` instantaneously on a visible character mid-shot unless an explicitly designed stylized snap is approved and motion-tested.
- A natural turn has eye lead, head rotation, shoulder/torso follow, pelvis/feet adjustment and final gaze settle. Use a cut/match cut only when the edit is motivated.
- Maintain handedness and costume asymmetry correctly when mirroring; never mirror unique marks, text, jewelry placement, scars, buttons, instrument/prop details or asymmetric garments accidentally.
- Track screen direction and the 180-degree axis. Cross only with a deliberate camera crossing, neutral re-establishing shot or clear geography reset.

## Gaze-to-action contract
Every meaningful beat names a gaze target (person, prop, doorway, ground, horizon, camera, or none with reason). Head/eye direction must be consistent with the target and camera framing. If a character shines a torch at a person on the ground, the face, eyes, neck, arm and beam all coordinate toward that person.

## Locomotion and body mechanics
Walk/run includes foot plant, stride phase, body mass transfer, torso lean, head balance, arm swing, cloth/accessory follow-through and ground contact. No x-position translation with stationary feet sliding. For old/injured/cold characters, change stride length, foot clearance, tempo, pauses and support use rather than simply slowing a normal walk.

## Performance continuity
Preserve pose/hand/prop state across adjacent frames and shots. Blend between action states with anticipation and recovery. Do not use a fixed sine-wave head bob as a substitute for acting. Every character's idle behaviour is varied and motivated; subtle stillness is valid when performance intent is documented.

## Validation
Use movement keyframes and motion clips for turns, walking, reaching, looking down/up and critical prop actions. Source-code checks can locate abrupt facing toggles but cannot prove performance; approve the rendered motion at normal speed and frame-by-frame around the turn.
