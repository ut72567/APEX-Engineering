# Example: Web Development Feature

## Scenario

Adding case-insensitive search filtering and pagination to an existing Express +
TypeScript REST API endpoint (`GET /api/articles`) in an unfamiliar repo.

## Example Prompt

> "Use apex-engineering to add `q`, `page`, and `limit` query parameters to `GET /api/articles` with input validation, unit/integration tests, and no new dependencies."

## Expected APEX Workflow Trace

1. **Task Intake**: Classifies as `feature-development` (medium scope). Extracts acceptance criteria: valid filtering, bounded pagination defaults, 400 error on invalid params, existing response compatibility, zero new deps.
2. **Repository Discovery**: Inspects `package.json`, `tsconfig.json`, route files, controller/repository layers, existing test runner (e.g., `vitest` or `jest`), and `git status`.
3. **Implementation Planning**: Maps exact edits across route validator, service/query builder, and tests. Identifies SQL/query-injection and pagination off-by-one risks.
4. **Autonomous Execution**: Implements minimal edits matching existing TypeScript types and error-response shapes.
5. **Testing & Verification**: Runs type-check, linter, and confirmed test script (e.g., `npm test`). Records exact exit codes and counts.
6. **Code Review**: Audits diff for missing edge cases (`page=0`, negative `limit`, empty `q`, very large `limit`), unintended changes, and security issues.
7. **Task Completion**: Delivers completion report with `test-verified` / `build-verified` labels and notes any check not run (e.g., live DB integration if unavailable).
