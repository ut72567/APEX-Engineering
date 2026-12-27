# Engine: Planner

## Responsibility

Translate task requirements and discovery findings into a minimal, ordered,
risk-aware implementation plan with explicit milestones and verifiable
acceptance checks.

## Inputs

- Task brief (objective, constraints, acceptance criteria)
- Discovery summary (stack, files, commands, risks)

## Procedure

1. Follow [implementation-planning.md](../workflows/implementation-planning.md).
2. Evaluate the smallest change that cleanly solves the task within existing architecture.
3. Break multi-file or multi-stage tasks into ordered, independently verifiable milestones.
4. Specify exact file targets (`create`, `modify`, `delete`) and inter-step dependencies.
5. Call out technical risks, backward-compatibility concerns, security gates, and rollback considerations.
6. Map every acceptance criterion to a concrete verification check (or state why automation is unavailable).
7. Use [implementation-plan.md](../templates/implementation-plan.md) when persisting plans for substantial tasks.

## Outputs

- Concrete implementation plan with:
  - Approach & rationale
  - Milestone table with initial status (`pending`)
  - File change list
  - Risks & mitigations
  - Verification matrix

## Failure Handling

- If critical unknowns prevent a reliable plan (e.g., ambiguous breaking API change), list the exact unknown and either run targeted discovery or ask the user before implementing.
- If a planned approach proves invalid during execution, revise the plan explicitly rather than silently drifting.

## Quality Criteria

- Minimal scope — no speculative features or unrelated refactors.
- Clear dependency ordering with no circular steps.
- Every acceptance criterion has an observable verification method.
