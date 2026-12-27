# Engine: Discovery

## Responsibility

Map the repository structure, technology stack, conventions, build/test tooling,
relevant source files, environment tools, and Git status before changes are
planned or applied.

## Inputs

- Task brief and acceptance criteria
- Workspace root path
- Optional `.apex/` context files

## Procedure

1. Follow [repository-discovery.md](../workflows/repository-discovery.md).
2. Start broad and shallow (root directory listing, key manifests, README, rules files).
3. Narrow quickly via targeted search for symbols, configs, routes, or error strings.
4. Read only the relevant files or line ranges; avoid dumping whole large repositories into context.
5. Inspect Git status/branch/recent commits and any `.apex/` notes.
6. Confirm actual runtime tools and build/test commands before planning.

## Outputs

- Structured discovery summary:
  - Tech stack and runtime versions
  - Architecture and entry points
  - Relevant files with paths and roles
  - Verified build, test, lint, and analysis commands
  - Repository conventions and pre-existing uncommitted changes
  - Environment gaps or blockers

## Failure Handling

- If the workspace is empty, note it as a greenfield project and inspect available environment tools only.
- If a manifest or config is missing/unreadable, report that explicitly and infer only what can be directly observed from files.
- If a codebase is very large, document the scoped subset inspected and any areas intentionally left unread.

## Quality Criteria

- Findings are grounded in actual tool reads/commands, never guesses.
- Unrelated user modifications are identified and preserved.
- No huge vendor or build directories are blindly read.
