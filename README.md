# APEX Engineering

**Autonomous Programming and Engineering eXperience** — Version **1.0.0**

A modular, model-independent autonomous software engineering skill system for
**Google Antigravity**, built on the open Agent Skills (`SKILL.md`) format and
progressive disclosure.

> **Understand. Explore. Plan. Execute. Debug. Verify. Review. Deliver.**

---

## Introduction

APEX Engineering turns structured software engineering discipline into a
reusable Antigravity skill package. Rather than dumping generic coding advice
into a single giant prompt, APEX breaks real engineering work into focused,
on-demand workflow stages, logical engineering engines, safety boundaries,
recovery strategies, and honest verification checklists.

> **Transparency note**: APEX improves *engineering workflow and process
> discipline*. It does not increase the underlying model's intrinsic
> intelligence, add tools the host surface lacks, or bypass platform permission
> controls.

## Mission & Philosophy

- **Understand before modifying** — Extract real requirements and acceptance criteria first.
- **Explore before planning** — Inspect the actual repository, configs, tests, and Git state.
- **Plan before implementing** — Order changes into minimal, verifiable milestones.
- **Use tools instead of narrating** — Read, edit, search, build, and test using actual host tools.
- **Verify instead of assuming** — Distinguish written code from built, tested, and runtime-verified behavior.
- **Debug root causes** — Trace actual errors and fix causes without disabling tests or hiding failures.
- **Preserve existing behavior** — Respect conventions, architecture, and unrelated user edits.
- **Maintain project context** — Support resumable multi-session work through optional `.apex/` notes.
- **Deliver honestly** — Clearly report verified, unverified, and blocked work.

## Key Features

- **Native Antigravity compatibility**: Standard `.agents/skills/apex-engineering/SKILL.md` discovery layout with minimal valid YAML frontmatter (`name`, `description`).
- **Progressive disclosure**: Compact `SKILL.md` stays far below Antigravity's 24 KB preloaded limit and loads only the modules required for the active task.
- **Model & vendor independent**: Pure Markdown instructions with zero external API keys, vendor dependencies, or background daemons.
- **9-stage engineering loop**: From task intake through root-cause debugging, verification, code review, docs, and honest delivery.
- **9 logical engines**: Clearly specified responsibilities, inputs, procedures, outputs, failure handling, and quality criteria.
- **Bounded failure recovery**: Error classification, retry budgets, and safe escalation instead of infinite loops.
- **Autonomy & security tiers**: Autonomous on safe local work; explicit confirmation gates for destructive, irreversible, or external actions.
- **Zero-dependency validation**: Python 3.8+ validator and `unittest` suites verify structure, compatibility, links, and secret hygiene.

## Architecture Overview

APEX uses five logical layers (see [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)):

1. **Task Interface** — Natural-language intake, requirements, constraints, acceptance criteria.
2. **APEX Orchestrator** — Task classification, stage routing, progressive disclosure, milestone tracking.
3. **Engineering Engines** — Sequential logical modules (`discovery`, `planner`, `coding`, `debugger`, `tester`, `reviewer`, `documentation`, `git-manager`). Use real subagents only when supported and beneficial.
4. **Context Engine** — Targeted repository awareness plus optional project-local `.apex/` continuity files.
5. **Tool & Verification Layer** — Maps capabilities to actual tools available on the active Antigravity surface.

## Engineering Workflow

1. **Task Intake** — Objective, task type, scope tier, constraints, acceptance criteria.
2. **Repository Discovery** — Structure, docs/rules, stack manifests, confirmed test commands, Git state.
3. **Implementation Planning** — Minimal approach, milestones (`pending`/`in_progress`/`completed`/`blocked`/`failed`), risks, verification matrix.
4. **Autonomous Execution** — Convention-aligned, scoped edits with fast feedback checks.
5. **Debugging & Recovery** — Preserve error -> locate origin -> trace -> verify hypothesis -> minimal fix -> re-run.
6. **Testing & Verification** — Discovery-driven checks with honest status labels (`implemented`, `build-verified`, `test-verified`, `runtime-verified`, `not-verified`, `blocked`).
7. **Code Review** — Full diff audit for defects, regressions, security, complexity, tests, and docs.
8. **Documentation** — Sync docs, changelogs, and optional `.apex/` notes.
9. **Task Completion** — Acceptance audit and concise, evidence-backed final report.

Small 1-2 file changes use a documented Fast Path while preserving inspection,
verification, and honest reporting. See [docs/WORKFLOWS.md](./docs/WORKFLOWS.md).

## Supported Development Domains

APEX detects the actual repository stack automatically and provides domain
guidance in [engineering-standards.md](./.agents/skills/apex-engineering/references/engineering-standards.md)
for:

- **Web**: HTML, CSS, JavaScript, TypeScript, React, Vue, Angular, Next.js, Node.js, REST APIs, Databases
- **Mobile**: Android, Kotlin, Java, Jetpack Compose, Flutter, React Native, iOS, Swift
- **Desktop**: Windows, Linux, macOS, Electron, Tauri, Qt, native frameworks
- **Systems**: C, C++, Rust, OS, embedded, low-level software
- **AI / ML**: Model integrations, pipelines, agentic systems, evaluation scripts
- **Infrastructure / DevOps**: Git, CI/CD, containers, build systems, cloud workflows

## Installation

### Workspace installation (recommended)

```bash
git clone https://github.com/ut72567/APEX-Engineering.git /tmp/apex-engineering
mkdir -p .agents/skills
cp -r /tmp/apex-engineering/.agents/skills/apex-engineering .agents/skills/apex-engineering
rm -rf /tmp/apex-engineering
```

### Global installation

Copy `.agents/skills/apex-engineering` into `~/.gemini/config/skills/apex-engineering`
(preferred for Antigravity App & CLI) or `~/.agents/skills/apex-engineering`.

See [docs/INSTALLATION.md](./docs/INSTALLATION.md) for `skills.json` manifest
setup, remote agents, updating, and uninstalling.

## Usage & Example Prompts

Antigravity activates `apex-engineering` automatically for matching multi-step
engineering requests, or you can invoke it explicitly (e.g., `/apex-engineering`
in CLI/App).

- *"Use apex-engineering to add search filtering and pagination to `GET /api/articles`, with tests and no new dependencies."*
- *"Use apex-engineering to diagnose why the date-parsing unit test fails, fix the root cause, and verify no regressions."*
- *"Use apex-engineering to refactor duplicated retry logic in `src/clients/` without changing public behavior."*
- *"Use apex-engineering to resume the task from `.apex/task-state.md` after reconciling with current Git state."*

More examples: [docs/USAGE.md](./docs/USAGE.md) and [examples/](./examples/).

## Configuration

APEX requires **zero configuration** out of the box. Optional extensions
(project-local `.apex/` context, `AGENTS.md` / `GEMINI.md` rules, `skills.json`
manifests, and native `hooks.json`) are documented in
[docs/CONFIGURATION.md](./docs/CONFIGURATION.md).

## Security & Permissions

APEX enforces three autonomy tiers (see
[security-policy.md](./.agents/skills/apex-engineering/references/security-policy.md)):

- **Tier 1 (Autonomous)**: Reading, searching, scoped local edits, local builds/tests/linters, Git inspection.
- **Tier 2 (Explicitly Requested)**: Commits, dependency installs, creating/pushing new requested repositories.
- **Tier 3 (Confirmation Required)**: Destructive deletions, history rewrites, irreversible migrations, production deployments, paid actions, credentials/secrets, out-of-scope system edits.

See [SECURITY.md](./SECURITY.md) for vulnerability reporting and secret hygiene.

## Known Limitations

- Instruction-based workflow (not mathematically enforced at runtime unless paired with native permissions/hooks).
- Does not create missing host tools, SDKs, network access, or subagents.
- Execution quality depends on the underlying model's capabilities.
- Cross-session continuity relies on explicitly reading/updating `.apex/` files.
- Full behavioral evaluation requires live Antigravity sessions on target repos.

See [docs/LIMITATIONS.md](./docs/LIMITATIONS.md) and [docs/FAQ.md](./docs/FAQ.md).

## Repository Layout

```text
APEX-Engineering/
├── .agents/skills/apex-engineering/
│   ├── SKILL.md
│   ├── workflows/     # 9 workflow stages
│   ├── engines/       # 9 logical engineering engines
│   ├── references/    # 6 on-demand reference guides
│   └── templates/     # 3 reusable Markdown templates
├── docs/              # Architecture, install, usage, workflows, config, FAQ, limitations
├── examples/          # Web, Android, bug-fixing, large-project walkthroughs
├── tests/             # Structural tests, compatibility tests, behavioral test cases
├── scripts/           # validate_skill.py (Python 3.8+ stdlib only)
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
└── .gitignore
```

## Testing & Validation

Requires only Python 3.8+ (no external packages):

```bash
python3 scripts/validate_skill.py --strict
python3 -m unittest discover -s tests/structural-tests -v
python3 -m unittest discover -s tests/compatibility-tests -v
```

Behavioral evaluation scenarios and manual verification procedures are in
[tests/test-cases.md](./tests/test-cases.md).

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md)
before opening a pull request.

## License

Licensed under the [MIT License](./LICENSE).

---

*Inspired by publicly documented agentic coding workflow practices. Independent open-source project; not affiliated with or derived from any proprietary coding agent.*
