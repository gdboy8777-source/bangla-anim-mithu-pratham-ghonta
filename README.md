# Bangla Remotion 2D Animation Engine (`bangla-anim-mithu-pratham-ghonta`)

Pure-2D deterministic Remotion animation engine, Bengali viseme rig system, procedural soundscape mixer, and V8.0.0 multi-wave forensic QA suite.

## Architecture Overview

1. **Public Repository Policy**: Only pure-2D TypeScript/React Remotion engine code, procedural SVG rig components, schemas, validation tools, and pinned GitHub Actions workflows live in git history. All narration audio, Bengali story scripts, transcripts, aligned subtitle tracks, and rendered MP4 chunks are stored outside git in unpublished GitHub Draft Releases during ephemeral cloud execution.
2. **Cloud-First Parallel Execution (`ubuntu-latest`)**:
   - `cloud-audio-and-qa.yml`: Runs V8 package/schema/validator regression tests, probes runner hardware, analyzes master narration audio (`analyze_rendered_audio.py`), executes 10-way parallel `faster-whisper` (`medium`, `bn`) word-timestamp extraction, performs global sequence alignment + acoustic pause snapping, and synthesizes 100%-covered Bengali phonological viseme/jaw timelines.
   - `cloud-render-and-forensic-audit.yml`: Synthesizes the ducked procedural soundscape (`<= -18 dB` below voice), renders the 24 fps `1920x1080` Remotion composition across 20 parallel `ubuntu-latest` workers, concatenates lossless-aligned H.264/AAC chunks via stream-copy/exact-frame verification, and runs the complete Two-Wave V7 + Five-Wave V8 forensic visual/audio/sync/continuity gate suite before final release.
3. **Pure-2D Hand-Crafted Aesthetic**: Multi-plane 2.5D parallax, joint-pinned hierarchical character rigs (head, torso, upper/lower arms, hands, upper/lower legs, feet, coupled jaw + 8 Bengali viseme mouth shapes, deterministic blink controller), collision-solved Bengali dialogue bubbles, and zero raster images, zero Three.js/WebGL, and zero stock textures.
