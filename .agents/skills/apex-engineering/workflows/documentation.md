# Workflow: Documentation (Stage 8)

## Purpose

Keep user-facing documentation, inline technical docs, and optional `.apex/`
project intelligence accurate, concise, and synchronized with actual behavior.

## Inputs

- Finalized implementation and review outcomes
- Existing docs, README, changelog, and `.apex/` files (if present)

## Procedure

1. **Determine which documentation is affected**:
   - Public behavior, flags, APIs, install steps, or config changed -> update `README.md` / `docs/`.
   - Non-obvious design trade-off made -> add/update comment or `.apex/decisions.md`.
   - New module, interface, or data flow added -> update `.apex/architecture.md` if project uses `.apex/`.
   - Known limitation or workaround discovered -> record in `docs/LIMITATIONS.md` or `.apex/known-issues.md`.
   - Release/version milestone requested -> update `CHANGELOG.md`.
2. **Apply documentation standards**:
   - Describe what is *actually implemented*, never planned or hypothetical behavior presented as done.
   - Verify every path, command, flag, and link referenced in documentation.
   - Keep instructions reproducible and copy-paste accurate.
   - Avoid duplicating the same explanation across many files; link to the canonical source.
   - Never include passwords, tokens, private keys, or personal credentials.
3. **Maintain `.apex/` context responsibly**:
   - Follow [context-management.md](../references/context-management.md).
   - Do not create `.apex/` directories for trivial tasks.
   - Preserve existing useful context; update rather than wipe.

## Outputs

- Updated documentation files matching implemented behavior
- Verified links, commands, and code examples
- Updated `.apex/` notes when appropriate for substantial projects

## Exit Gate

Proceed to [task-completion.md](./task-completion.md) once docs accurately
reflect the verified state of the workspace.
