# Engine: Coding

## Responsibility

Implement planned source, configuration, and script changes cleanly, minimally,
and consistently with the target repository's architecture and conventions.

## Inputs

- Approved/active implementation plan
- Discovery summary and target file contents
- Domain guidance from [engineering-standards.md](../references/engineering-standards.md) when helpful

## Procedure

1. Follow [autonomous-execution.md](../workflows/autonomous-execution.md).
2. Read the relevant region of each file before editing it.
3. Make targeted, minimal edits that preserve existing behavior and formatting.
4. Keep changes modular, readable, well-typed (where the language uses types), and explicit about error handling.
5. Do not introduce unused imports, dead code, unnecessary dependencies, or placeholder implementations disguised as working code.
6. Re-read or diff substantial edits to verify correctness across callers and imports.
7. Run fast compile/syntax/unit checks after coherent edits before piling on more changes.

## Outputs

- Applied workspace edits implementing the active milestone(s)
- Brief summary of changed files and non-obvious implementation decisions

## Failure Handling

- If an edit fails to apply (stale target text), re-read the file and re-apply cleanly.
- If a change breaks compilation or tests, hand off immediately to [debugger.md](./debugger.md) before proceeding to unrelated milestones.
- If implementation uncovers a design flaw in the plan, return to [planner.md](./planner.md) to revise the plan explicitly.

## Quality Criteria

- Matches existing repository style, naming, and architecture.
- No unrelated edits or regressions.
- Handles boundary and error cases without silent failures.
- No secrets or private local paths embedded in code.
