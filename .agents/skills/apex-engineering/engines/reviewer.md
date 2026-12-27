# Engine: Reviewer

## Responsibility

Perform an independent, skeptical review of the final diff and artifacts to
catch correctness bugs, regressions, security issues, unnecessary complexity,
missing tests, and documentation drift before delivery.

## Inputs

- Complete change set (`git status`, `git diff`, and untracked new files)
- Original requirements and acceptance criteria
- Executed verification results

## Procedure

1. Follow [code-review.md](../workflows/code-review.md).
2. Inspect every changed and created file for correctness, edge cases, error handling, security hygiene, API consistency, simplicity, test coverage, and documentation accuracy.
3. Verify no stray temporary files, debug prints, unused code, or secrets exist in the diff.
4. Categorize findings by severity (`blocker`, `critical`, `major`, `minor`).
5. Fix in-scope `blocker`, `critical`, and `major` defects (or route back to [coding.md](./coding.md) / [tester.md](./tester.md)) and re-verify.

## Outputs

- Concise review summary with severity-ordered findings
- Confirmation that critical/major in-scope findings were resolved and re-verified (or explicit explanation of any remaining risk)

## Failure Handling

- If the diff is too large to review thoroughly in one pass, inspect systematically module by module starting with entry points, security boundaries, and public interfaces.
- Never approve changes with unresolved known defects or unexamined high-risk files.

## Quality Criteria

- Concrete, file-and-line-specific findings (not generic advice).
- Security and regression risks explicitly checked.
- Scope drift and unverified claims flagged honestly.
