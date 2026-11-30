# Playbook 67 — Visual Accessibility, Colour, Safe Areas & Platform Delivery

## Readability
Check contrast for text and key story objects, colour-only meaning, line thickness at final viewing size, fast flashes, motion sensitivity and subtitle reading speed. Avoid rapid high-contrast flashes; review any intentional strobe/flash with a safe alternative.

## Colour and exposure
- Declare colour pipeline, working space, transfer and output tags. Do not mix unmanaged images and colour profiles silently.
- Keep skin, cloth, night scenes, fog and practical lights coherent across shots. Prevent crushed blacks, clipped highlights, banding, oversaturated skin and sudden white-balance shifts.
- Check alpha premultiplication and colour fringes at compositing edges.

## Framing
Keep important faces, hands, props and text inside safe action/title areas. Verify crop for target device/player and any platform UI overlays. Do not place subtitles/bubbles over key action or faces. Validate 16:9 master plus any explicitly requested alternate aspect ratio as separate reframes, not naive crops.

## Delivery profile
Use the user/platform specification when supplied. If none is supplied, use the project's approved default and report it. Confirm codec, pixel format, colour tags, dimensions, fps and audio with actual media probing and playback.
