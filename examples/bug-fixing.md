# Example: Root-Cause Bug Fixing

## Scenario

A CI build starts failing with a TypeError after a dependency upgrade, and an
existing unit test suite fails on date parsing across timezones.

## Example Prompt

> "Use apex-engineering to diagnose and fix the failing date-parsing test. Don't skip or weaken the test."

## Expected APEX Workflow Trace

1. **Task Intake**: Classifies as `bug-fixing` (small-to-medium scope). Acceptance criterion: exact failing test passes without changing test intent, no regressions introduced.
2. **Repository Discovery**: Runs `git status` and inspects test config and the implicated source/test files.
3. **Debugging & Recovery**:
   - Captures the exact error output, stack trace, and failing assertion.
   - Traces execution path from test input -> parser -> formatter.
   - Forms one falsifiable root-cause hypothesis (e.g., local-timezone `Date` constructor vs. UTC ISO parsing).
   - Verifies the hypothesis with targeted evidence before editing.
   - Applies the minimal fix at the root cause (never deleting the test or loosening the assertion).
4. **Testing & Verification**: Re-runs the exact failing test first, then runs the broader test suite to confirm no regressions.
5. **Code Review**: Checks nearby callers for the same timezone assumption and verifies diff is minimal.
6. **Task Completion**: Reports root cause, minimal fix, exact test commands/results, and whether any related callers were left untouched intentionally.
