# Workflow: Task Intake (Stage 1)

## Purpose

Convert a natural-language engineering request into a clear, scoped,
verifiable task specification before inspecting or changing code.

## Inputs

- User request and any attached context or files
- Existing `.apex/task-state.md` or `.apex/project-context.md` (if present)

## Procedure

1. **Restate the objective** in one concrete sentence focused on the user's desired outcome.
2. **Extract requirements**:
   - Functional requirements (what must work)
   - Technical requirements (language, API, compatibility, performance, security)
   - Constraints (directories, deadlines, forbidden changes, dependency limits)
   - Explicit deliverables (code, tests, docs, PR, repo, report)
3. **Classify the task** (choose primary and any secondary types):
   - `new-project`
   - `feature-development`
   - `bug-fixing`
   - `refactoring`
   - `architecture-design`
   - `performance-optimization`
   - `security-improvement`
   - `testing`
   - `documentation`
   - `research`
   - `maintenance`
4. **Assess risk and scope**:
   - Small / isolated (1-2 files, reversible, local)
   - Medium (multi-file within one module/service)
   - Large (cross-cutting, architectural, multi-stage, external effects)
   - Flag any action requiring user confirmation per [security-policy.md](../references/security-policy.md).
5. **Define acceptance criteria**:
   - Write concrete, observable, testable conditions that prove completion.
   - Distinguish code existence from build, test, and runtime verification.
6. **Check for material ambiguity**:
   - Resolve minor details using repository conventions and sensible defaults.
   - Ask targeted questions **only** when a missing answer would block safe or correct execution (e.g., irreversible schema choices, conflicting requirements, missing credentials).
7. **Select execution path**:
   - Load the workflows and engines specified in the [SKILL.md](../SKILL.md) Stage Selection Matrix.

## Outputs

A concise task brief containing:
- Objective
- Task classification and scope tier
- Functional/technical requirements and constraints
- Deliverables
- Acceptance criteria checklist
- Open blockers or assumptions (if any)

## Exit Gate

Proceed to [repository-discovery.md](./repository-discovery.md) once the
objective, scope, and acceptance criteria are clear enough to explore safely.
