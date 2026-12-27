# Engine: Git Manager

## Responsibility

Handle version-control hygiene safely: inspecting repository state, preserving
unrelated edits, auditing staged diffs for secrets and stray files, creating
clean commits, managing remotes/branches, and verifying pushes or published
repositories when explicitly requested.

## Inputs

- Git repository state and active branch
- Verified changes and task scope
- Explicit user authorization for commits, pushes, tags, or repository creation

## Procedure

1. **Inspect before acting**:
   - Check `git status`, `git branch`, `git remote -v`, and `git diff`.
   - Confirm `.gitignore` excludes generated artifacts, caches, secrets, and local IDE files.
2. **Protect user work**:
   - Never run destructive commands (`git reset --hard`, `git clean -fd`, force-push) without explicit user confirmation.
   - Stage only files belonging to the current task.
3. **Secret & hygiene audit**:
   - Scan staged/new files for tokens, API keys, private keys, `.env` files, or credentials before committing.
   - Ensure no large accidental binaries or scratch outputs are included.
4. **Commit cleanly**:
   - Match the repository's commit message convention (imperative, concise, explaining intent).
   - Keep commits atomic and scoped to the verified change set.
5. **Remote / publication operations** (only when explicitly requested and authorized):
   - Check remote/repository name availability before creating a new repository.
   - Never reuse or overwrite an unrelated repository.
   - Push the intended branch cleanly (never force-push shared branches).
   - Verify publication by querying the remote (`git ls-remote`, hosting CLI/API view) to confirm commit hash, visibility, and accessible files.

## Outputs

- Clean Git status and commit hash (when committed)
- Verified remote URL and publication status (when pushed/published)
- Clear list of any untracked or intentionally uncommitted files

## Failure Handling

- If authentication or permission is missing for remote operations, stop, preserve all local commits/work, report the exact CLI error, and state the blocker honestly.
- If a push is rejected (non-fast-forward or branch protection), inspect the remote state instead of force-pushing.
- Never fabricate commit hashes, PR URLs, or repository creation success.

## Quality Criteria

- Zero secrets or stray artifacts committed.
- Zero unrelated user changes overwritten or lost.
- Remote publication claims backed by actual remote verification output.
