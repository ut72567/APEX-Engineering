# Workflow: Task Completion (Stage 9)

## Purpose

Perform a final acceptance audit against the original request and deliver a
concise, completely honest engineering report.

## Inputs

- Original task brief and acceptance criteria
- Final workspace state (`git status`, `git diff`)
- Actual verification matrix and review results

## Procedure

1. **Audit every acceptance criterion**:
   - Check each criterion individually against real evidence.
   - Assign an honest status label from [testing-and-verification.md](./testing-and-verification.md):
     `implemented`, `build-verified`, `test-verified`, `runtime-verified`, `not-verified`, `blocked`.
   - Never mark an item complete because code merely exists.
2. **Verify workspace cleanliness**:
   - Confirm no temporary files, accidental edits, or secrets are left in the workspace or staged for commit.
   - Confirm all referenced files and links exist.
3. **Confirm milestone and context state**:
   - Ensure no active milestone is silently left `in_progress` without explanation.
   - Update `.apex/task-state.md` / `.apex/progress.md` if the project uses `.apex/`.
4. **Check external action confirmations**:
   - If the task included publishing, pushing, or deploying, verify the external platform actually confirmed success (e.g., remote URL, commit hash, HTTP/CLI response).
5. **Write the final delivery report**:
   - Use [completion-report.md](../templates/completion-report.md) as the structure.
   - Include:
     - What was implemented
     - Important files created/modified
     - Key technical decisions
     - Checks and tests executed with **actual** results
     - Honest status for each acceptance criterion
     - Known limitations, blockers, and remaining tasks

## Outputs

A concise, verifiable final engineering report delivered to the user.

## Exit Gate

Task is complete only when all claims in the final report are directly backed
by observed tool results and any unverified or blocked items are clearly labeled.
