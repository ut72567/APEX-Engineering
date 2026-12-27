# Reference: Failure Recovery Strategies

Controlled recovery keeps the agent productive without falling into infinite
retry loops or hiding real defects.

## Error Classification

| Category | Examples | Strategy |
| --- | --- | --- |
| **Transient environment** | Temporary network timeout, rate limit, busy lock | Retry up to 2 times with brief pause only if clearly transient |
| **Command / usage error** | Wrong flag, missing cwd, wrong interpreter version | Fix the command after checking `--help` or runtime version; do not retry verbatim |
| **Dependency / tooling missing** | Compiler, package, CLI, SDK not installed | Check alternate installed path/manifest; if truly missing, report blocker |
| **Code / logic defect** | Syntax error, type error, failed assertion, crash | Diagnose root cause via [debugging-and-recovery.md](../workflows/debugging-and-recovery.md) |
| **Configuration / environment** | Missing env var, bad config schema, offline cache miss | Inspect config & docs; retry once with corrected config or online fallback if allowed |
| **Permission / auth / sandbox** | 401/403, missing token scope, blocked path/network | **Do not bypass.** Preserve work, record exact error, report blocker |
| **Flaky / non-deterministic** | Race condition, timing-sensitive test | Investigate root cause; confirm with bounded re-run (max 2), never mask as fixed |

## Retry Budgets

- **Identical command unchanged**: **0 retries** (unless explicitly transient network/rate-limit, max 2).
- **Same hypothesis / fix approach**: **max 2 attempts** before stepping back to re-read code and form a fundamentally different hypothesis.
- **Per distinct failing step**: **max 3 targeted fix-and-verify cycles** before stopping to report diagnostics and ask for guidance.
- **Long-running or timed-out commands**: Never retry unchanged; inspect logs/resource limits first.

## Safe Fallback Protocol

When a recovery budget is exhausted or an external blocker hits:
1. **Stop the failing loop immediately.**
2. **Preserve valid state** — revert only broken experimental edits if they worsened the workspace; keep working completed milestones intact.
3. **Save diagnostic facts** — exact command, exit code, concise error excerpt, hypotheses already ruled out.
4. **Continue independent work** — complete any unaffected milestones/docs that remain safe to finish.
5. **Report transparently** — label the affected item `blocked` or `failed`, state what was tried, and give the user the exact next action to unblock it.

## Anti-Patterns (Strictly Forbidden)

- Repeatedly running the same broken command hoping for a different exit code
- Deleting or skipping failing tests to produce a green run
- Lowering compiler/linter strictness or swallowing exceptions silently
- Guessing blindly across unrelated files
- Claiming a blocked check passed
