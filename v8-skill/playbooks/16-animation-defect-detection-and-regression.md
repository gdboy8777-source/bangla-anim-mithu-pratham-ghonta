# 16 — Animation Defect Detection & Regression

## Severity
P0: story/audio mismatch, wrong speaker, missing scene, broken output, severe identity/anatomy failure. Block.
P1: obvious lip-sync error, face-covered bubble, teleport, floating walk, broken contact, reversed screen direction. Block.
P2: noticeable acting, timing, framing, continuity, lighting, or texture defect. Fix where feasible or disclose.
P3: minor polish issue. Log.

## Automated checks
Validate dialogue ownership, frame ranges, missing assets, bubble bounds/overlap, text overflow, rig hierarchy constraints, foot-ground tolerance, prop ownership, safe areas, audio/video duration, frame rate, and render integrity. Automated visual heuristics are advisory until validated against the art style.

## Required regression scenes
Two-person conversation; listener reaction; narration with no visible lip-sync; Bengali viseme variety; overlapping dialogue; bubble after camera pan; long bubble near edge; walk/stop/turn; pickup/carry/handoff/release; sit/stand; emotional close-up; multi-character wide shot; scene transition with props; backlit/low-light scene.

## Evidence
For every shot record reviewed range, audio review, acting, gaze, anatomy, contact, continuity, camera, bubble, lip-sync, lighting, text, defects, severity, fix, and retest result. A contact sheet does not prove motion quality. Review actual clips and the complete final video with audio.
