# Reference: Context Management (`.apex/` Project Intelligence)

New agent conversations do **not** automatically retain state from previous
sessions. For substantial or multi-session projects, APEX uses an optional
project-local `.apex/` directory to persist durable engineering context.

## When to Create `.apex/`

- **Do NOT create** for trivial tasks, one-off bug fixes, or quick questions.
- **DO create/maintain** for multi-session projects, large architectural efforts, or repositories where ongoing decision/task continuity saves significant rediscovery.

## Directory Layout

```text
.apex/
├── project-context.md   # Stack, purpose, key entry points, confirmed build/test commands
├── architecture.md      # Modules, data flows, boundaries, external integrations
├── decisions.md         # Architecture decision records (ADRs) with rationale & trade-offs
├── progress.md          # Dated milestone log with verification evidence
├── task-state.md        # Active task snapshot for resuming interrupted work
├── known-issues.md      # Confirmed bugs, tech debt, limitations, workarounds
├── changelog.md         # Notable engineering changes tracked locally
└── reports/             # Saved completion, audit, or verification reports
```

Only create the specific files actually needed — do not populate empty stub
files.

## Operating Rules

1. **Read before starting**: During Stage 2 (Repository Discovery), check if `.apex/` exists and read `task-state.md`, `project-context.md`, and `known-issues.md` first.
2. **Update after milestones**: After significant decisions or completed milestones, update only the relevant file(s) concisely.
3. **Preserve existing knowledge**: Merge new facts; never wipe valid prior notes without confirmation.
4. **Stay factual and concise**: Record verified commands, paths, and outcomes — remove stale guesses.
5. **Project isolation**: Never assume `.apex/` notes from one repository apply to another.
6. **Zero secrets**: NEVER store API keys, tokens, passwords, private keys, `.env` values, or personal credentials in `.apex/`.
7. **Git hygiene**: Ask or follow repository convention on whether `.apex/` is committed (team-shared) or ignored in `.gitignore` (local scratch context).

## Resuming an Interrupted Task

When asked to continue prior work:
1. Read `.apex/task-state.md` and `.apex/progress.md`.
2. Verify actual workspace state (`git status`, `git diff`, existing files) — never assume saved state is still fresh if files changed since.
3. Reconcile any drift between `.apex/task-state.md` and reality.
4. Continue from the first incomplete milestone.
