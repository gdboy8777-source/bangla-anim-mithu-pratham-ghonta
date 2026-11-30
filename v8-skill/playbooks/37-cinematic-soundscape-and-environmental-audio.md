# Playbook 37 — Cinematic Soundscape & Environmental Audio

## Purpose
Add restrained sound that gives the world physical presence while preserving the original narration/dialogue as the master storytelling track.

## 1. Audio authority and hierarchy
- The user-supplied master narration/dialogue remains immutable and dominant. Do not rewrite, time-stretch, replace, denoise destructively or normalize it without explicit approval.
- Additional layers may include ambience, environmental beds, spot SFX, movement/fabric/prop sounds, weather, animals and transitions when justified.
- Dialogue/narration must remain intelligible above all other elements. SFX should be subtle by default and never mask speech.
- Keep original master and all derived stems separate until final mix; use non-destructive gain/automation and record the mix settings.

## 2. Soundscape design
- Tie sounds to visible causes and location: market murmur, pond water, leaves, footsteps on soil, tin-roof rain, birds, insects, cart/wheel, cloth movement, utensils, doors, fire, torch handling, etc. Use only sounds appropriate to the story, region, time, season and shot.
- Do not add a sound merely because an asset exists. Every important visible action should have a considered sound/no-sound decision.
- Avoid continuous loud generic ambience. Use perspective and shot distance to change level, density, stereo placement and filtering coherently.
- Sync transient SFX to frame/action/contact markers. Maintain tail/reverb continuity across cuts where the environment remains the same.
- Use only user-supplied, original, public-domain or properly licensed assets; record source/licence/attribution. Do not scrape copyrighted sound effects.

## 3. Technical handling
- Keep audio sample rate, channels, start time and duration in the manifest. Use deterministic timeline-based audio placement.
- Use loudness/true-peak analysis as diagnostics. Do not auto-modify the master; adjust additional stems first.
- Check clipping, phase problems, accidental silence, abrupt starts/stops, channel mismatch and sync drift.
- Mux the master audio exactly once at final assembly after silent render chunks pass.

## Required artifact
`docs/soundscape-map.md`, SFX licence register and cloud-rendered audio QA report. Full-film audio QA is mandatory before release.
