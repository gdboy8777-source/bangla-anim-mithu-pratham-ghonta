# Playbook 65 — Public Repository Security, Secrets, Supply Chain & Licensing

## Permanent visibility
The user's project repository must remain PUBLIC. Treat every commit, source file, asset, branch, tag, issue, pull request, workflow log and Actions artifact as public unless GitHub explicitly provides a narrower visibility boundary. Draft releases are visible to repository writers; they are not a private vault.

## Secret protection
- PAT exists only in secure local control-plane storage and is never placed in project files, runner inputs, logs, artifacts, cache keys, command echoes or chat.
- Workflows use minimally permissioned, short-lived `GITHUB_TOKEN` where possible. Set explicit least-privilege permissions per job.
- Never print environment variables, tokens, signed URLs or secret-bearing command arguments.
- Use secret scanning and push protection where available; add pre-commit and CI scans. Scan tracked and untracked intended-to-commit files before push.
- If a secret is exposed, stop, revoke/rotate it immediately, assess logs/caches/artifacts/history, then clean history only with explicit approval and a documented recovery plan. Deleting the latest file alone does not erase public Git history.

## Public data allowlist
Before commit, classify every file: `PUBLIC_CODE`, `PUBLIC_ARTWORK`, `PUBLIC_REFERENCE_WITH_RIGHTS`, `PUBLIC_DOCS`, `SECRET`, `RESTRICTED_STORY_MEDIA`, `UNLICENSED`, `UNKNOWN`. Only approved public classes may be committed. Do not assume user's story/audio is safe to publish merely because repository is public.

## Workflow and dependency safety
- Pin third-party Actions to reviewed immutable SHAs; restrict permissions; avoid `pull_request_target` with untrusted checkout/code; do not run fork-supplied scripts with secrets.
- Review transitive dependencies, install scripts, package provenance, lockfiles and update PRs.
- Never execute downloaded shell scripts without inspecting source and pinning checksum/commit.
- Do not use untrusted artifact names/paths to construct shell commands.

## Licensing
Every used external image, font, texture, SFX and music asset must have documented rights and required attribution. Public repository status does not grant redistribution rights.
