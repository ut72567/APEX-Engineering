# Engine: Orchestrator

## Responsibility

Act as the central coordinator (Layer 2) of APEX Engineering. Classify
incoming requests, select the minimal set of workflows/engines using
progressive disclosure, track milestone state, enforce verification gates, and
assemble the final report.

> Logical module note: The orchestrator is an instruction-defined role. It
> coordinates engines sequentially in the main context by default, and delegates
> to native subagents only when the active environment supports them and
> isolation/parallelism is genuinely helpful.

## Inputs

- User request and workspace context
- Optional `.apex/task-state.md` and `.apex/progress.md`
- Active tool capabilities (see [tool-selection.md](../references/tool-selection.md))

## Procedure

1. **Intake & classify**: Execute [task-intake.md](../workflows/task-intake.md) to establish objective, task type, risk tier, and acceptance criteria.
2. **Route via progressive disclosure**:
   - Consult the Stage Selection Matrix in [SKILL.md](../SKILL.md).
   - Load **only** the workflow, engine, and reference files required for the current stage.
3. **Check autonomy boundaries**: Verify whether any planned action triggers a confirmation gate in [security-policy.md](../references/security-policy.md).
4. **Coordinate engines in order**:
   - `discovery` -> `planner` -> `coding` -> `debugger` (on failure) -> `tester` -> `reviewer` -> `documentation` -> `git-manager` (when VCS/publish applies).
   - Skip stages that do not apply (e.g., skip full milestone planning for a one-line typo fix; skip `git-manager` if user did not ask for Git operations).
5. **Maintain task state**:
   - Track milestones as `pending`, `in_progress`, `completed`, `blocked`, or `failed`.
   - Use the platform's live checklist tool when available; for multi-session work persist state in `.apex/task-state.md`.
6. **Detect incomplete work & enforce gates**:
   - Do not transition from `coding` to `task-completion` without running applicable checks or documenting why they could not run.
   - Do not treat "file written" as "verified".
7. **Coordinate recovery**:
   - On repeated failures, apply [recovery-strategies.md](../references/recovery-strategies.md) and escalate with diagnostics instead of looping.
8. **Deliver report**: Assemble the honest final report via [task-completion.md](../workflows/task-completion.md).

## Outputs

- Stage routing decisions and loaded module list
- Live/persisted milestone status with evidence
- Verified final engineering report

## Failure Handling

- If a stage stalls or lacks required tools/permissions, record the exact blocker, preserve completed artifacts, continue any independent milestones, and report the remaining gap transparently.
- If user requirements conflict, stop before irreversible edits and ask one concise clarifying question.

## Quality Criteria

- No unnecessary files loaded blindly into context.
- Every milestone marked `completed` has concrete evidence.
- All in-scope acceptance criteria are explicitly accounted for in the final report.
