# Workflow Reference

APEX defines nine workflow stages stored under
`.agents/skills/apex-engineering/workflows/`. The orchestrator loads only the
stages relevant to each task type.

## Stage Overview

| # | Stage | File | Primary Goal |
| --- | --- | --- | --- |
| 1 | Task Intake | `task-intake.md` | Objective, classification, scope, acceptance criteria |
| 2 | Repository Discovery | `repository-discovery.md` | Targeted exploration, stack/tooling, Git state |
| 3 | Implementation Planning | `implementation-planning.md` | Ordered minimal plan, milestones, risks, verification |
| 4 | Autonomous Execution | `autonomous-execution.md` | Minimal, convention-aligned implementation |
| 5 | Debugging & Recovery | `debugging-and-recovery.md` | Root-cause analysis, bounded retry, regression check |
| 6 | Testing & Verification | `testing-and-verification.md` | Actual execution evidence and status labels |
| 7 | Code Review | `code-review.md` | Diff audit for correctness, security, and scope |
| 8 | Documentation | `documentation.md` | Sync docs, ADRs, changelogs, and `.apex/` context |
| 9 | Task Completion | `task-completion.md` | Acceptance audit and honest final report |

## Verification Status Vocabulary

APEX uses standardized labels so reports never overstate confidence:

- **`implemented`** — Code/files written on disk; not yet built or tested.
- **`build-verified`** — Compilation/build command exited successfully.
- **`test-verified`** — Automated tests executed and passed.
- **`runtime-verified`** — Real runtime behavior confirmed.
- **`not-verified`** — Not executed (must explain why).
- **`blocked`** — Prevented by missing permissions, tools, network, or external dependency.

## Milestone Status Vocabulary

- `pending` — Not yet started.
- `in_progress` — Currently executing.
- `completed` — Finished **with observed evidence**.
- `blocked` — Cannot proceed due to external constraint or confirmation gate.
- `failed` — Attempted and unresolved after exhausting the recovery budget.

## Fast Path vs. Full Workflow

Small, reversible 1-2 file changes may skip full milestone tables and formal
documentation passes while still preserving file inspection, targeted
verification, and honest reporting. Large or risky changes execute the full
loop with explicit review and verification gates.
