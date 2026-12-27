# Workflow: Implementation Planning (Stage 3)

## Purpose

Produce an ordered, minimal, verifiable plan before modifying files so changes
remain coherent, scoped, and reversible.

## Inputs

- Task brief from [task-intake.md](./task-intake.md)
- Discovery summary from [repository-discovery.md](./repository-discovery.md)

## Procedure

1. **Choose the minimal viable approach**:
   - Reuse existing modules, utilities, patterns, and dependencies where possible.
   - Prefer small, cohesive edits over sweeping rewrites.
   - Avoid adding new dependencies unless clearly justified.
2. **Enumerate file-level changes**:
   - List files to create, modify, or delete (and why).
   - Identify public API, schema, CLI, or config compatibility impacts.
3. **Map dependencies and order**:
   - Order steps so foundational types/configs/interfaces come before callers, and tests/docs follow or accompany implementation.
   - Flag independent steps that can run in parallel when tools support it.
4. **Decompose large tasks into milestones**:
   - Track each milestone using the standard states:
     - `pending` — not started
     - `in_progress` — actively being executed
     - `completed` — implemented and backed by concrete evidence
     - `blocked` — cannot proceed due to missing dependency, tool, or authorization
     - `failed` — attempted and failed after recovery budget
5. **Identify technical risks and mitigations**:
   - Highlight regressions, breaking changes, platform limitations, or security concerns.
   - Note fallback options if an external dependency or tool is unavailable.
6. **Define verification strategy**:
   - Map each acceptance criterion to a concrete check (build, unit test, integration test, linter, static check, runtime command, or manual procedure).
7. **Persist the plan when warranted**:
   - For large or multi-session tasks, save the plan or task state using [implementation-plan.md](../templates/implementation-plan.md) and [task-state.md](../templates/task-state.md).

## Outputs

An actionable implementation plan containing:
- Selected approach and brief rationale
- Ordered milestones with status
- Files to create/modify/delete
- Dependency order and risks
- Verification plan mapped to acceptance criteria

## Exit Gate

Before starting [autonomous-execution.md](./autonomous-execution.md):
- Every requirement in the task brief is addressed by a milestone.
- High-risk or irreversible actions are flagged for confirmation.
- Verification commands are grounded in repository discovery.
