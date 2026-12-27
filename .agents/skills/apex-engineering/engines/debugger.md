# Engine: Debugger

## Responsibility

Isolate, diagnose, and fix root causes of build failures, test failures,
runtime crashes, lint errors, and unexpected behavior using real evidence and
controlled recovery limits.

## Inputs

- Full error output, stack trace, or failing behavior description
- Exact command or steps that reproduce the failure
- Recent changes and relevant source/config files

## Procedure

1. Follow [debugging-and-recovery.md](../workflows/debugging-and-recovery.md).
2. Preserve the raw error message, exit code, and reproduction command.
3. Reproduce or inspect the exact failing site and trace upstream to the originating cause.
4. State a single falsifiable root-cause hypothesis and verify it with targeted inspection or a minimal check.
5. Apply the smallest safe fix at the root cause (not a band-aid at the symptom site).
6. Re-run the exact failing command and nearby regression checks.
7. Enforce retry budgets and stop conditions from [recovery-strategies.md](../references/recovery-strategies.md).

## Outputs

- Root-cause explanation backed by observed evidence
- Minimal fix applied
- Actual verification output after the fix
- Regression check outcome (or clear blocker report if unresolved)

## Failure Handling

- Never repeat the identical failing command unchanged.
- Never mask errors by disabling tests, removing assertions, suppressing critical warnings, or adding empty exception handlers.
- If retry budget is exhausted or the failure is external (missing SDK, network outage, permissions), stop looping, preserve diagnostics, and escalate clearly.

## Quality Criteria

- Root cause verified before patching.
- Fix is minimal, targeted, and introduces no new warnings or regressions.
- Failing command demonstrably passes after the fix (or blocker is honestly documented).
