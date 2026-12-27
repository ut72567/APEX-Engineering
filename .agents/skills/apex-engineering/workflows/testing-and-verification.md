# Workflow: Testing and Verification (Stage 6)

## Purpose

Gather actual execution evidence proving that implemented changes compile,
pass relevant checks, and satisfy acceptance criteria without regressions.

## Inputs

- Modified/created files and implementation plan
- Confirmed build, test, lint, and analysis commands from [repository-discovery.md](./repository-discovery.md)
- Acceptance criteria from [task-intake.md](./task-intake.md)

## Procedure

1. **Discover real verification commands**:
   - Use scripts/targets confirmed in project configuration (never guess or assume a test command exists).
2. **Select checks matched to the change and stack**:
   - Syntax / compilation / build verification
   - Focused unit tests covering changed behavior and edge cases
   - Integration or contract tests across affected modules
   - Type checking, linting, or static analysis
   - Dependency / config / link validation
   - Runtime smoke test where safe and feasible
   - UI tests when applicable and available
3. **Add or update tests when behavior changed**:
   - Follow existing test framework and naming conventions.
   - Cover happy paths, edge cases, and failure/error paths relevant to the change.
   - For bug fixes, prefer a regression test that fails before the fix and passes after.
4. **Execute checks and record exact results**:
   - Capture command, exit code, pass/fail counts, and relevant error/warning output.
   - If a command is long-running, monitor it properly rather than guessing completion.
5. **Handle failures honestly**:
   - Switch to [debugging-and-recovery.md](./debugging-and-recovery.md) for any failure caused by the change or relevant to the task.
   - Distinguish pre-existing failures from newly introduced failures with evidence.
   - Never disable tests, skip mandatory checks silently, or fabricate pass results.
6. **Document unrun checks**:
   - If a verification step cannot run (missing SDK, emulator, network, credentials, hardware), record the exact reason and label it `not-verified` or `blocked`.

## Verification Status Labels

Use these exact labels in reports:
- `implemented` — code/files written, not yet verified by build/tests
- `build-verified` — compilation/build succeeded
- `test-verified` — automated test suite(s) executed and passed
- `runtime-verified` — actual runtime execution confirmed expected behavior
- `not-verified` — check could not be run or was not executed (state why)
- `blocked` — cannot proceed due to external constraint or missing permission

## Outputs

- Verification matrix mapping each acceptance criterion to command, status label, and result summary
- Any newly added/updated tests

## Exit Gate

Proceed to [code-review.md](./code-review.md) after relevant verification checks
have run and results are faithfully recorded.
