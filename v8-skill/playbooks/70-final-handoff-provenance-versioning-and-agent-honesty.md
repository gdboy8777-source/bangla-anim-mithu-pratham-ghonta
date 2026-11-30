# Playbook 70 — Final Handoff, Provenance, Versioning & Agent Honesty

## Delivery bundle
Final handoff includes: final video, actual probed metadata, master-audio hash/relationship, source commit SHA, package/lockfile versions, render run ID, chunk manifest, output SHA-256, test report, QA report, known limitations and asset attribution/credits.

## Handoff verification
- Open and decode the actual final file; verify nonzero size, full duration, resolution, fps, video/audio streams, last frame, first/last playback and hash.
- Confirm delivered file path/name matches the validated artifact; never link an obsolete render.
- Compare output timestamp/commit with latest accepted run. Reject stale or incomplete outputs.
- Keep changelog, active SKILL version and manifest version synchronized. Changelogs are historical reference, not active instructions.
- Package all required playbooks, schemas, templates, tools, tests, QA files and manifests together. Never include Python cache, temp render, secrets or local machine metadata.
- Verify archive opens, file count matches manifest, every SHA-256 matches and required files exist.

## Truthful final report
State exact version, what changed, what was tested, which tests passed/failed, which rendered outputs were inspected (stills, clips, pilot or full film), what remains unimplemented/unverified and where to find artifacts. Never claim a source-code feature works because a skill paragraph exists.
