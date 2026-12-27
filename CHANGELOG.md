# Changelog

All notable changes to APEX Engineering are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-27

### Added

- Official Google Antigravity Agent Skill bundle at
  `.agents/skills/apex-engineering/SKILL.md` with valid minimal frontmatter
  (`name`, `description`) and progressive disclosure design.
- Nine modular workflow stages under `workflows/`:
  `task-intake`, `repository-discovery`, `implementation-planning`,
  `autonomous-execution`, `debugging-and-recovery`, `testing-and-verification`,
  `code-review`, `documentation`, and `task-completion`.
- Nine logical engineering engine specifications under `engines/`:
  `orchestrator`, `discovery`, `planner`, `coding`, `debugger`, `tester`,
  `reviewer`, `documentation`, and `git-manager`.
- Six progressive-disclosure reference guides under `references/`:
  `agent-loop`, `tool-selection`, `context-management`,
  `engineering-standards`, `security-policy`, and `recovery-strategies`.
- Three reusable task templates under `templates/`:
  `implementation-plan`, `task-state`, and `completion-report`.
- Optional `.apex/` project-local context convention for multi-session task
  continuity without storing secrets.
- Project documentation under `docs/`: `ARCHITECTURE`, `INSTALLATION`, `USAGE`,
  `WORKFLOWS`, `CONFIGURATION`, `FAQ`, and `LIMITATIONS`.
- Domain walkthrough examples under `examples/`: `web-development`,
  `android-development`, `bug-fixing`, and `large-project`.
- Zero-dependency Python 3.8+ validation script (`scripts/validate_skill.py`)
  checking structure, Antigravity frontmatter/size limits, internal links,
  reachability, engine/workflow completeness, and secret patterns.
- Automated structural and compatibility test suites under `tests/` plus
  seven reproducible behavioral evaluation scenarios in `tests/test-cases.md`.
- MIT `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `README.md`, and
  `.gitignore`.
