# Workflow: Code Review (Stage 7)

## Purpose

Audit the full set of changes objectively before completion to catch defects,
regressions, security issues, scope creep, and documentation drift.

## Inputs

- Git diff / list of created and modified files
- Task brief and acceptance criteria
- Verification results from [testing-and-verification.md](./testing-and-verification.md)

## Procedure

1. **Inspect the complete change set**:
   - Review `git status` and `git diff` (and inspect newly created untracked files).
   - Confirm no stray scratch files, debug leftovers, build artifacts, or unintended edits slipped in.
2. **Audit against the review checklist**:
   - **Correctness**: Does the logic satisfy every requirement, including boundary and edge cases?
   - **Regressions**: Could any caller, contract, schema, or existing workflow break?
   - **Error handling**: Are failure paths handled explicitly and surfaced clearly (no silent swallowing)?
   - **Security**: Any hardcoded secrets, injection risks, unsafe deserialization, missing auth/validation, path traversal, or overly permissive defaults?
   - **API consistency**: Do names, signatures, configs, and return shapes match repository conventions?
   - **Simplicity**: Is there dead code, duplication, over-engineering, or unnecessary dependency?
   - **Tests**: Are changed behaviors and regressions adequately tested?
   - **Documentation**: Do README, docs, comments, examples, and CLI help match the final code?
   - **Scope**: Are all edits strictly tied to the requested task?
3. **Classify findings by severity**:
   - `blocker` / `critical` — defect, regression, security vulnerability, broken requirement
   - `major` — missing edge case, inadequate error handling, misleading docs
   - `minor` — readability, naming, small cleanup
4. **Fix in-scope defects**:
   - Resolve `blocker`, `critical`, and `major` issues inside task scope.
   - Re-run affected verification checks from [testing-and-verification.md](./testing-and-verification.md) after fixes.
   - Note any pre-existing unrelated issues separately without silently rewriting unrelated code.

## Outputs

- Structured review findings (severity, file/location, issue, fix or rationale)
- Updated diff with critical/major issues resolved and re-verified

## Exit Gate

Proceed to [documentation.md](./documentation.md) (if docs/context need updating)
or [task-completion.md](./task-completion.md) once no unresolved blocker or
critical issues remain inside task scope.
