# APEX Engineering Architecture

APEX Engineering is designed as a modular, model-independent Google Antigravity
Agent Skill using **progressive disclosure** and a **five-layer logical
architecture**.

## Five Architectural Layers

```text
┌──────────────────────────────────────────────────────────┐
│  Layer 1: Task Interface                                 │
│  Natural-language intake, requirements, constraints,     │
│  ambiguity checks, and acceptance criteria               │
└───────────────────────────┬──────────────────────────────┘
                            │
┌───────────────────────────▼──────────────────────────────┐
│  Layer 2: APEX Orchestrator                              │
│  Task classification, stage routing, progressive         │
│  disclosure, milestone tracking, and completion gates    │
└───────────────────────────┬──────────────────────────────┘
                            │
┌───────────────────────────▼──────────────────────────────┐
│  Layer 3: Engineering Engines (Logical Modules)          │
│  Discovery | Planner | Coding | Debugger | Tester |      │
│  Reviewer  | Documentation    | Git Manager              │
└───────────────────────────┬──────────────────────────────┘
                            │
┌───────────────────────────▼──────────────────────────────┐
│  Layer 4: Context Engine                                 │
│  Repository awareness + optional .apex/ project notes    │
│  (decisions, architecture, task-state, known-issues)     │
└───────────────────────────┬──────────────────────────────┘
                            │
┌───────────────────────────▼──────────────────────────────┐
│  Layer 5: Tool & Verification Layer                      │
│  Actual host tools (files, search, shell, Git, tests,    │
│  linters, optional subagents/web) — evidence-first       │
└──────────────────────────────────────────────────────────┘
```

### Layer 1: Task Interface

Implemented in [task-intake.md](../.agents/skills/apex-engineering/workflows/task-intake.md).
Extracts objective, functional/technical requirements, constraints,
deliverables, risk tier, and testable acceptance criteria without unnecessary
clarification loops.

### Layer 2: APEX Orchestrator

Implemented in [orchestrator.md](../.agents/skills/apex-engineering/engines/orchestrator.md)
and routed from [SKILL.md](../.agents/skills/apex-engineering/SKILL.md).
Selects only the workflow, engine, and reference files needed for the active
task, keeping context usage lean.

### Layer 3: Engineering Engines

Eight specialized execution engines alongside the orchestrator:

| Engine | Responsibility |
| --- | --- |
| `discovery.md` | Targeted repo layout, manifest, test, and Git inspection |
| `planner.md` | Minimal approach, milestones, risks, and verification mapping |
| `coding.md` | Scoped, convention-aligned implementation |
| `debugger.md` | Root-cause analysis, minimal fix, bounded recovery |
| `tester.md` | Discovery-driven build, test, lint, and runtime verification |
| `reviewer.md` | Independent diff audit for defects, security, and scope |
| `documentation.md` | Syncing docs, changelogs, and `.apex/` notes |
| `git-manager.md` | Safe Git hygiene, secret checks, commits, and publication |

> **Important design note**: These engines are *logical instruction modules*,
> not guaranteed separate AI instances. By default they execute sequentially in
> a single session. Real subagents are used only when the active Antigravity
> surface provides them and isolation adds clear value.

### Layer 4: Context Engine

Documented in [context-management.md](../.agents/skills/apex-engineering/references/context-management.md).
Combines targeted repository reading with an optional project-local `.apex/`
directory so multi-session tasks can resume reliably without relying on chat
history.

### Layer 5: Tool & Verification Layer

Documented in [tool-selection.md](../.agents/skills/apex-engineering/references/tool-selection.md).
Maps abstract engineering capabilities to whichever tools the host Antigravity
surface actually provides. Never invents APIs or fabricates tool output.

## Alignment with Antigravity Agent Skills

APEX follows the official Google Antigravity Agent Skills specification:

- **Discovery root**: `.agents/skills/apex-engineering/SKILL.md`
- **Valid YAML frontmatter**: Only supported keys (`name`, `description`)
- **Progressive disclosure**: Compact `SKILL.md` routing to focused Markdown
  modules in `workflows/`, `engines/`, `references/`, and `templates/`
- **Budget discipline**: `SKILL.md` stays well below the 24 KB preloaded body
  limit and 500-line recommendation; descriptions stay concise to fit the
  shared 20,000-token customization budget
