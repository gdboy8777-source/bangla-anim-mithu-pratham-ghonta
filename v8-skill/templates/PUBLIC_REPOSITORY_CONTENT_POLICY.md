# Permanent Public Repository Content Policy

This user's animation project repository is always public. Apply this policy before the first push, every subsequent push, and every release candidate.

## Safe for public commit (only when original, approved and licensed)
- Source code, reusable generic animation components, Remotion workflow definitions and non-secret configuration.
- Public-facing README/documentation, issue templates, build scripts and tests.
- Original character/environment/prop artwork explicitly approved for public release, plus public-safe visual bibles that do not reveal unreleased story beats or personal data.
- Demo fixtures that contain synthetic or explicitly public data only.

## Never commit or publish to ordinary Actions artifacts/caches
- PATs, API keys, passwords, cookies, signed URLs, `.env` files, private keys or credential exports.
- User-supplied scripts, screenplay, dialogue text, narration/dialogue audio, storyboard pages, timing/lip-sync cue files, unreleased scene renders, preview videos, render chunks and final film.
- Personal data, confidential filenames, private notes, customer/user data, or third-party assets without redistribution permission.
- Any logs, screenshots or crash dumps that might include the above.

## Restricted project material handling
- Store restricted story/media files only in draft GitHub Releases. Draft releases are visible to every account with repository write access; keep write access limited to trusted collaborators. They are not private from collaborators.
- Published Releases are public. Publish story/media/final film only after explicit user instruction.
- Public Actions artifacts are readable by public repository readers. Use them only for non-sensitive reports and public build metadata.
- Actions caches are not secret storage. Cache only public dependencies and tool binaries.

## Mandatory scans
- Run a secret scanner against the full commit range/history (for example, a reviewed and commit-SHA-pinned Gitleaks action or pinned CLI version).
- Run an allowlist-based scan for restricted media, unexpected binary/large files, personal data and unapproved third-party assets.
- Fail closed. Do not push if any finding is unresolved. If a credential was ever committed, revoke/rotate it immediately; deleting the line in a later commit is not sufficient. Then follow the approved history-remediation procedure.
- Keep scan output privacy-safe: report finding type, file path and remediation status without echoing secret values or story text.
