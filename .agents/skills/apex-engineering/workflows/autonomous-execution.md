# Workflow: Autonomous Execution (Stage 4)

## Purpose

Implement planned changes accurately and minimally using actual tools while
preserving existing architecture, conventions, and unrelated work.

## Inputs

- Implementation plan from [implementation-planning.md](./implementation-planning.md)
- Discovery summary from [repository-discovery.md](./repository-discovery.md)

## Procedure

1. **Execute milestone by milestone**:
   - Mark the active milestone `in_progress`.
   - Read a target file's relevant section before editing it.
   - Apply targeted edits rather than rewriting entire files unnecessarily.
2. **Follow engineering hygiene**:
   - Match existing naming, structure, typing, formatting, and error-handling conventions.
   - Reuse existing helpers; avoid duplicate implementations.
   - Keep public interfaces backward-compatible unless change was requested.
   - Avoid introducing speculative abstractions or unrelated refactors.
   - Do not add placeholder stubs presented as finished work.
   - Do not hardcode secrets, credentials, or environment-specific private paths.
3. **Run fast feedback checks as you go**:
   - After completing a coherent change or milestone, run the quickest relevant check (syntax check, compile, focused test).
   - If a failure occurs, immediately switch to [debugging-and-recovery.md](./debugging-and-recovery.md).
4. **Re-inspect major edits**:
   - Verify edited imports, signatures, cross-file references, and edge cases after substantial changes.
5. **Update progress honestly**:
   - Mark a milestone `completed` only after its files are written and relevant evidence exists.
   - For substantial tasks, update `.apex/progress.md` or `.apex/task-state.md` after meaningful milestones.
6. **Respect scope and authorization**:
   - Stop and ask before crossing into destructive, irreversible, paid, or out-of-scope operations.

## Outputs

- Actual modified/created files in the workspace
- Updated milestone statuses with evidence notes
- Any new technical decisions or discovered constraints

## Exit Gate

Proceed to [testing-and-verification.md](./testing-and-verification.md) once all
in-scope milestones are implemented and syntax/build blockers are resolved.
