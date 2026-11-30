# Playbook 55 — Safe Repository Editing, Transactional Patches & Recovery

## Before editing
- Confirm repository URL, owner/name, default branch, current branch and commit SHA. Never assume the current folder is the intended project.
- Run `git status --short`, `git branch --show-current`, `git remote -v`, and record `git rev-parse HEAD`.
- Preserve pre-existing user changes. If the worktree is dirty, identify each modified/untracked file and do not overwrite, reset, stash, clean or discard it without explicit authority.
- Create a dedicated task branch or worktree for substantial changes. Never edit directly on the protected production branch unless the project policy explicitly requires it.
- Back up or version the exact files being replaced. Record pre-edit hashes for critical source, master audio, story data and configuration.

## Patch discipline
- Read the complete target file and its imports/callers before modifying it. Do not patch from snippets alone.
- Use AST/structured edits for JSON, TSX, YAML and workflow files whenever feasible. Avoid broad regex replacement and blind global string substitutions.
- Apply one coherent change-set at a time; inspect the diff immediately.
- Do not reformat or regenerate unrelated files. Preserve formatting conventions and public APIs.
- Never overwrite a user-authored master audio or original script with a derivative.
- Avoid deleting or renaming files unless references, imports, workflows, assets and tests have been updated.
- Add regression tests before or alongside the fix. Keep a rollback commit/patch for risky changes.

## Transaction stages
`inspect → snapshot → branch → patch → diff review → targeted tests → full affected tests → commit → cloud CI → review artifact → merge`.
A failed stage stops the transaction. Fix or roll back; do not keep stacking speculative patches.

## Destructive-operation guard
Require explicit approval before history rewrite, force push, branch deletion, bulk asset deletion, repository visibility change, irreversible release deletion, credential rotation that changes user's access, or replacing canonical source media. `git reset --hard`, `git clean -fd`, `git push --force` and recursive deletion are prohibited as convenience shortcuts.

## Recovery
If a patch worsens output: stop additional edits, preserve logs and failing artifacts, revert only the task's change-set, restore the previous known-good commit, reproduce the failure, then make a smaller fix. Do not conceal failed attempts from the handoff report.
