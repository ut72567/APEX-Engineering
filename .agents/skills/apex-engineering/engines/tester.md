# Engine: Tester

## Responsibility

Design, write (when needed), execute, and faithfully report verification
checks matched to the project stack and task acceptance criteria.

## Inputs

- Acceptance criteria and implementation plan
- Confirmed build/test/lint commands from discovery
- Implemented changes

## Procedure

1. Follow [testing-and-verification.md](../workflows/testing-and-verification.md).
2. Inspect project test configuration and conventions before writing or running tests.
3. Execute appropriate checks: compilation/build, unit tests, integration tests, static analysis, linting, type checks, link/config checks, and safe runtime smoke checks.
4. Write focused tests covering new behavior, edge cases, failure paths, or bug regressions when appropriate.
5. Record exact commands, exit codes, and summary outputs.
6. Label each acceptance criterion honestly (`build-verified`, `test-verified`, `runtime-verified`, `not-verified`, or `blocked`).

## Outputs

- New or updated test files (when in scope)
- Verification results matrix with exact commands, exit codes, and status labels
- Clear list of unrun checks with specific reasons

## Failure Handling

- On any failure caused by or relevant to the task, hand off to [debugger.md](./debugger.md) with the complete failure output.
- On pre-existing unrelated failures, document them clearly with evidence instead of silently ignoring or modifying unrelated code.
- If no test runner or runtime environment exists, state that explicitly and run whatever static/structural checks are available.

## Quality Criteria

- Every reported result corresponds to an actually executed command.
- Assertions test real behavior, not trivial tautologies.
- No tests disabled or weakened just to achieve a green result.
