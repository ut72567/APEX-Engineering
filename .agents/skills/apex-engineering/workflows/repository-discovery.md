# Workflow: Repository Discovery (Stage 2)

## Purpose

Build an accurate, evidence-based understanding of the workspace before making
any plan or code change.

## Inputs

- Task brief from [task-intake.md](./task-intake.md)
- Workspace root path

## Procedure

1. **Inspect workspace layout** (targeted, top-level first):
   - List root files and key directories.
   - Avoid recursively reading large vendor, build, or dependency directories (`node_modules`, `.git`, `build`, `dist`, `target`, `.venv`).
2. **Read governing instructions and docs**:
   - Check `AGENTS.md`, `GEMINI.md`, `.agents/` customizations, `README.md`, `CONTRIBUTING.md`.
   - Check `.apex/` persistent context files (`project-context.md`, `architecture.md`, `decisions.md`, `task-state.md`, `known-issues.md`).
3. **Detect technology stack and tooling**:
   - Identify languages, frameworks, runtime versions, and package managers.
   - Inspect dependency manifests (`package.json`, `pyproject.toml`, `requirements.txt`, `Cargo.toml`, `go.mod`, `build.gradle*`, `pom.xml`, `CMakeLists.txt`, `pubspec.yaml`, etc.).
4. **Locate build, test, lint, and analysis commands**:
   - Read scripts/targets from manifests, Makefiles, CI workflows (`.github/workflows/`), or build configs.
   - Never assume a test or lint command exists without confirming it.
5. **Map relevant modules and entry points**:
   - Search for symbols, routes, handlers, CLI entry points, or failing error strings tied to the task.
   - Read only the files needed to trace behavior and conventions accurately.
6. **Inspect existing tests and conventions**:
   - Check test framework, naming, directory layout, fixtures, and assertion style.
   - Note code formatting, error handling, typing, and logging conventions.
7. **Inspect Git state**:
   - Check whether the directory is a Git repository.
   - Run status and recent log inspection to detect uncommitted user changes, active branch, and commit conventions.
   - Never overwrite or revert unrelated user modifications.
8. **Verify environment capabilities**:
   - Check available CLI tools, SDKs, or runtimes required by the task (e.g., compiler, test runner, VCS CLI).

## Outputs

A concise discovery summary covering:
- Stack, versions, and architecture overview
- Relevant files and entry points (with paths)
- Confirmed build, test, and lint commands
- Existing conventions and constraints
- Git status and pre-existing uncommitted changes
- Missing tools, environment blockers, or relevant `.apex/` findings

## Exit Gate

Proceed to [implementation-planning.md](./implementation-planning.md) for
medium/large tasks, or directly to [autonomous-execution.md](./autonomous-execution.md)
for trivial 1-2 file tasks where the fix is unambiguous.
