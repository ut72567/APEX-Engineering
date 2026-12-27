# Usage Guide

Once installed, APEX Engineering works in two ways:

1. **Autonomous activation**: Antigravity indexes the `name` and `description`
   of `apex-engineering` and loads `SKILL.md` automatically when your prompt
   involves multi-step software engineering work.
2. **Explicit invocation**: Reference the skill directly by name or slash
   command (`/apex-engineering` in surfaces that expose skills as slash
   commands).

## Example Prompts

### Feature Development

> "Use apex-engineering to add pagination and search filtering to the `/api/items` endpoint. Follow existing conventions, add unit tests, and run the test suite."

### Bug Investigation & Fix

> "Use apex-engineering to diagnose why `npm test` fails on the checkout module, identify the root cause, apply a minimal fix, and verify no regressions."

### Multi-File Refactoring

> "Use apex-engineering to extract the duplicated retry logic in `src/clients/` into a shared helper without changing external behavior. Verify with existing tests."

### Resume Interrupted Work

> "Use apex-engineering to resume the task recorded in `.apex/task-state.md`. Reconcile it with the current Git state first, then finish the remaining milestones."

### Architecture & Planning Only

> "Use apex-engineering to explore this repository and propose a phased implementation plan for adding OAuth2 login. Do not edit code yet."

### Code Review & Pre-Publish Audit

> "Use apex-engineering to review our current Git diff for bugs, security issues, missing tests, and documentation drift."

## What to Expect

For non-trivial tasks, APEX guides the agent to:

1. Restate the objective and acceptance criteria.
2. Inspect the repository structure, manifests, tests, and Git status.
3. Produce a concise milestone plan with verification checks.
4. Implement scoped edits using real tools.
5. Debug actual failures from root cause when errors appear.
6. Run relevant checks and record real outputs.
7. Audit the diff for defects, security risks, and scope drift.
8. Report completed, unverified, and blocked items honestly.

## Tips for Best Results

- State constraints clearly (e.g., "no new dependencies", "don't modify database migrations").
- Mention acceptance criteria if you have specific targets (e.g., target runtime or test command).
- For multi-session work, ask APEX to maintain `.apex/task-state.md` and `.apex/decisions.md`.
- Keep trivial one-line questions direct; APEX is designed not to over-trigger on simple Q&A.
