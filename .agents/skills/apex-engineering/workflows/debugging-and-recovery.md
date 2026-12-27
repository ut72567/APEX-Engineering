# Workflow: Debugging and Recovery (Stage 5)

## Purpose

Diagnose failures systematically from real evidence, fix the root cause with
the smallest safe change, and prevent endless retry loops.

## Inputs

- Failing command, test, build, or runtime behavior
- Complete error output, stack trace, or logs
- Recent changes (diff) and relevant source files

## Procedure

1. **Preserve the actual error**:
   - Capture the full error message, exit code, stack trace, and exact reproduction command.
   - Do not truncate away the root cause at the top or bottom of logs.
2. **Locate the origin**:
   - Distinguish the symptom site from the originating code, config, dependency, or environment issue.
   - Check whether the failure is pre-existing or introduced by recent edits.
3. **Trace the execution path**:
   - Read the implicated code, callers, inputs, types, and configuration.
   - Form **one concrete root-cause hypothesis** before editing.
4. **Test the hypothesis**:
   - Gather confirming or refuting evidence (targeted log/assertion, minimal repro, inspecting state/config).
   - If refuted, discard the hypothesis and form a new one from the new facts.
5. **Apply the smallest appropriate fix**:
   - Change only what resolves the confirmed root cause.
   - Never hide errors by deleting tests, weakening assertions, silencing warnings blindly, or wrapping failures in empty catch blocks.
   - Do not randomly edit unrelated files.
6. **Re-run and verify**:
   - Re-run the exact failing operation to prove the error is resolved.
   - Run nearby/affected tests to check for regressions.
7. **Apply controlled recovery limits**:
   - Follow retry limits and fallback rules in [recovery-strategies.md](../references/recovery-strategies.md).
   - Never repeat the exact same failing command unchanged hoping for a different outcome.
   - After exhausting the retry budget, stop looping, preserve diagnostics, mark the item `blocked` or `failed`, and report clearly.

## Outputs

- Confirmed root cause (or narrowed blocker hypothesis if unresolved)
- Minimal fix applied
- Re-run command and actual output showing pass/fail
- Regression check result

## Exit Gate

Return to [autonomous-execution.md](./autonomous-execution.md) (if mid-task) or
[testing-and-verification.md](./testing-and-verification.md) once the failure is
resolved and verified. If blocked externally, record the blocker accurately and
continue independent work.
