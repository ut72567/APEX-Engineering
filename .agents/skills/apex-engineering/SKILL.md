---
name: apex-engineering
description: >-
  Guides multi-step software engineering tasks through a structured,
  tool-driven workflow covering intake, repository discovery, planning,
  implementation, root-cause debugging, verification, code review, and honest
  delivery. Use when building features, fixing bugs, refactoring, designing
  architecture, writing tests, or managing multi-file engineering work in
  Antigravity. Don't use for simple factual Q&A, single-line explanations, or
  non-engineering prose requests.
---

# APEX Engineering

**Autonomous Programming and Engineering eXperience** (v1.0.0)

A modular, model-independent engineering workflow system for Google
Antigravity. Execute software engineering tasks using evidence, targeted
repository exploration, explicit planning, actual tools, root-cause debugging,
and honest verification.

> Core loop: **Understand -> Explore -> Plan -> Execute -> Debug -> Verify -> Review -> Deliver**

## Core Principles

1. **Understand before modifying**: Extract requirements, constraints, and acceptance criteria first.
2. **Explore before planning**: Inspect the real repository, configs, tests, and Git status before designing changes.
3. **Plan before implementing**: Break non-trivial work into ordered milestones with verification steps.
4. **Use tools, not prose**: Perform reads, edits, searches, builds, and tests with actual available tools.
5. **Verify, never assume**: A file edit is not proof it works; a passing build is not proof every feature works.
6. **Debug root causes**: Trace actual errors and apply minimal fixes without hiding failures or disabling tests.
7. **Preserve existing behavior**: Respect repository conventions, architecture, and unrelated user changes.
8. **Respect boundaries**: Operate autonomously on reversible local tasks; require confirmation for destructive or external actions.
9. **Report honestly**: Clearly distinguish verified, unverified, and blocked work.

## Progressive Disclosure

Load **only** the files needed for the current task and stage. Do not read every
module up front.

### Start Here (Orchestration)

- Task routing and stage coordination: [engines/orchestrator.md](./engines/orchestrator.md)
- Execution loop and stopping rules: [references/agent-loop.md](./references/agent-loop.md)
- Mapping capabilities to available tools: [references/tool-selection.md](./references/tool-selection.md)

### Stage Selection Matrix

| Task Type | Load These Workflows First | Engines |
| --- | --- | --- |
| New project | `task-intake`, `implementation-planning`, `autonomous-execution`, `testing-and-verification`, `task-completion` | orchestrator, planner, coding, tester, documentation |
| Feature development | `task-intake`, `repository-discovery`, `implementation-planning`, `autonomous-execution`, `testing-and-verification`, `code-review`, `task-completion` | orchestrator, discovery, planner, coding, tester, reviewer |
| Bug fixing | `task-intake`, `repository-discovery`, `debugging-and-recovery`, `testing-and-verification`, `task-completion` | orchestrator, discovery, debugger, tester |
| Refactoring | `task-intake`, `repository-discovery`, `implementation-planning`, `autonomous-execution`, `testing-and-verification`, `code-review`, `task-completion` | orchestrator, discovery, planner, coding, tester, reviewer |
| Architecture design | `task-intake`, `repository-discovery`, `implementation-planning`, `documentation` | orchestrator, discovery, planner, documentation |
| Performance / security | `task-intake`, `repository-discovery`, `implementation-planning`, `autonomous-execution`, `testing-and-verification`, `code-review` | orchestrator, discovery, planner, coding, tester, reviewer |
| Testing | `task-intake`, `repository-discovery`, `testing-and-verification`, `task-completion` | orchestrator, discovery, tester |
| Documentation | `task-intake`, `repository-discovery`, `documentation`, `task-completion` | orchestrator, discovery, documentation |
| Git / release prep | `repository-discovery`, `code-review`, `task-completion` | orchestrator, reviewer, git-manager |
| Resume interrupted task | `repository-discovery`, `task-intake` + read `.apex/` context | orchestrator, discovery |

## Fast Path vs. Full Workflow

- **Small, isolated change** (1-2 files, low risk): Briefly inspect target file and conventions, apply minimal edit, run relevant check, verify diff, report results.
- **Substantial or multi-file task**: Run the full 9-stage workflow, maintain a milestone plan, persist project context in `.apex/` when appropriate, and perform a dedicated review pass before completion.

## Workflows

Read each workflow when entering that stage:

1. [workflows/task-intake.md](./workflows/task-intake.md) — Requirements, scope, classification, acceptance criteria
2. [workflows/repository-discovery.md](./workflows/repository-discovery.md) — Targeted repo exploration, stack detection, Git state
3. [workflows/implementation-planning.md](./workflows/implementation-planning.md) — Ordered plan, milestones, risks, verification matrix
4. [workflows/autonomous-execution.md](./workflows/autonomous-execution.md) — Minimal, convention-aligned implementation
5. [workflows/debugging-and-recovery.md](./workflows/debugging-and-recovery.md) — Root-cause analysis, controlled retry, regression checks
6. [workflows/testing-and-verification.md](./workflows/testing-and-verification.md) — Discovery-driven build, test, lint, runtime verification
7. [workflows/code-review.md](./workflows/code-review.md) — Diff audit for defects, security, regressions, and scope
8. [workflows/documentation.md](./workflows/documentation.md) — Updating docs, APIs, ADRs, and `.apex/` notes
9. [workflows/task-completion.md](./workflows/task-completion.md) — Acceptance audit, verification status, final report

## Engineering Engines

Logical modules coordinated sequentially by default. Use native subagents only
when the active Antigravity environment exposes them and delegation adds clear
isolation or parallelism value.

- [engines/orchestrator.md](./engines/orchestrator.md) — Central routing, state tracking, and completion gates
- [engines/discovery.md](./engines/discovery.md) — Codebase and environment inspection
- [engines/planner.md](./engines/planner.md) — Architecture and milestone decomposition
- [engines/coding.md](./engines/coding.md) — Implementation and refactoring
- [engines/debugger.md](./engines/debugger.md) — Failure diagnosis and root-cause fixes
- [engines/tester.md](./engines/tester.md) — Verification strategy and execution
- [engines/reviewer.md](./engines/reviewer.md) — Correctness, risk, and quality review
- [engines/documentation.md](./engines/documentation.md) — Technical docs and context updates
- [engines/git-manager.md](./engines/git-manager.md) — Branch, diff, commit, and publish hygiene

## References

Load only when relevant to the active decision:

- [references/agent-loop.md](./references/agent-loop.md) — Execution cycle, gates, and stop conditions
- [references/tool-selection.md](./references/tool-selection.md) — Abstract tool mapping and multi-surface compatibility
- [references/context-management.md](./references/context-management.md) — Persistent `.apex/` project intelligence conventions
- [references/engineering-standards.md](./references/engineering-standards.md) — Multi-domain engineering guidance
- [references/security-policy.md](./references/security-policy.md) — Autonomy tiers, confirmation gates, secret hygiene
- [references/recovery-strategies.md](./references/recovery-strategies.md) — Error classification, retry budgets, fallback paths

## Templates

Copy or adapt when creating task artifacts:

- [templates/implementation-plan.md](./templates/implementation-plan.md)
- [templates/task-state.md](./templates/task-state.md)
- [templates/completion-report.md](./templates/completion-report.md)

## Safety & Authorization Gate

Proceed autonomously on routine, reversible local engineering operations
(reading, searching, editing scoped files, running local tests/builds, fixing
ordinary bugs, updating docs). **Stop and request explicit user confirmation**
before destructive deletions, irreversible migrations, production deployments,
publishing external packages/releases (unless explicitly authorized), spending
money, exposing secrets, or acting outside the requested scope.

Never fabricate tool outputs, test results, build status, or external actions.
See [references/security-policy.md](./references/security-policy.md).
