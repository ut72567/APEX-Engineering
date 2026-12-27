# Configuration Guide

APEX Engineering requires **no external runtime dependencies, API keys, or
custom config files** to run as a standard Antigravity skill.

## Optional Project-Local Context (`.apex/`)

For substantial or multi-session projects, APEX may create files under
`.apex/` at your project root:

| File | Purpose |
| --- | --- |
| `.apex/project-context.md` | Stack, entry points, verified build/test commands |
| `.apex/architecture.md` | Module layout, data flows, key boundaries |
| `.apex/decisions.md` | Technical decisions and trade-offs (ADRs) |
| `.apex/progress.md` | Dated milestone log with evidence |
| `.apex/task-state.md` | Snapshot for resuming interrupted work |
| `.apex/known-issues.md` | Confirmed bugs, limitations, workarounds |
| `.apex/changelog.md` | Local engineering change log |
| `.apex/reports/` | Saved verification or completion reports |

Decide per repository whether to **commit** `.apex/` (for shared team context)
or add `.apex/` to `.gitignore` (for personal local tracking). Never store
credentials or secrets inside `.apex/`.

## Optional Antigravity Rules Integration

To reinforce workspace-specific constraints (such as exact test commands or
protected directories) alongside APEX, add a project-level `AGENTS.md` (or
`GEMINI.md`) at your repository root. Antigravity loads directory-based rules
automatically and keeps them separate from the skill customization budget.

## Optional Antigravity `skills.json` Registration

Use `.agents/skills.json` when storing APEX outside `.agents/skills/`:

```json
{
  "entries": [
    {
      "path": "path/to/APEX-Engineering/.agents/skills",
      "include_only": ["apex-engineering"]
    }
  ]
}
```

## Optional Antigravity Lifecycle Hooks

APEX ships as a pure, portable skill with zero mandatory hooks. Users who want
deterministic runtime enforcement (for example, blocking dangerous shell
commands or running a linter after every edit) can configure Antigravity's
native `.agents/hooks.json` separately. APEX itself does not silently install
or modify hooks.

## Customizing `SKILL.md`

If you fork APEX for an organization:
- Keep `name` lowercase and hyphenated (max 64 chars) matching its folder name.
- Keep `description` concise (max 1,024 chars) and include negative triggers to avoid over-activation.
- Set `disable-slash-command: true` in frontmatter only if you want to hide `/apex-engineering` from the slash menu while keeping autonomous discovery active.
- Re-run `python3 scripts/validate_skill.py` after any edits.
