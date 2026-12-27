# Engine: Documentation

## Responsibility

Create and maintain clear, accurate technical documentation, usage guides,
inline comments (where helpful), changelogs, and optional `.apex/` persistent
project context files.

## Inputs

- Verified implementation and final architecture
- Review findings and known limitations
- Existing docs and `.apex/` directory (if present)

## Procedure

1. Follow [documentation.md](../workflows/documentation.md).
2. Update only documentation affected by the task (README, `docs/`, API references, `CHANGELOG.md`, examples).
3. Update `.apex/` context files only for substantial projects per [context-management.md](../references/context-management.md).
4. Verify every referenced file path, relative link, CLI command, flag, and config key against actual code.
5. Keep language precise, honest, and free of hype or unsupported claims.

## Outputs

- Synchronized documentation and/or `.apex/` context updates
- Verified link and command accuracy

## Failure Handling

- If a feature is unverified or blocked, document that status honestly rather than writing usage docs as though it were proven working.
- Do not overwrite or delete user-authored documentation outside the task scope.

## Quality Criteria

- Zero broken internal links or invented flags/commands.
- Instructions are concise, runnable, and accurate.
- Zero credentials, private tokens, or sensitive personal data included.
