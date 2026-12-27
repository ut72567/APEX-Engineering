# Reference: Agent Execution Loop

APEX organizes work into a deterministic, evidence-gated cycle inspired by
proven agentic coding workflows (explore before planning, plan before editing,
verify before reporting).

## The Nine-Stage Loop

```text
1. Task Intake
       │
       ▼
2. Repository Discovery
       │
       ▼
3. Implementation Planning  ◄──────────┐ (plan invalidated)
       │                               │
       ▼                               │
4. Autonomous Execution ───────────────┘
       │            ▲
       │ (error)    │ (fixed)
       ▼            │
5. Debugging & Recovery ──► (budget exhausted -> Blocked Report)
       │
       ▼
6. Testing & Verification ──► (failure -> Stage 5)
       │
       ▼
7. Code Review ──► (critical/major defect -> Stage 4 & Stage 6)
       │
       ▼
8. Documentation (when docs / .apex/ affected)
       │
       ▼
9. Task Completion & Honest Report
```

## Stage Exit Gates

| Stage | Minimum Exit Evidence |
| --- | --- |
| 1. Intake | Objective, scope, constraints, and acceptance criteria identified |
| 2. Discovery | Real layout, manifests, relevant files, test commands, and Git status inspected |
| 3. Planning | Minimal ordered changes, risks, and verification mapping established |
| 4. Execution | Scoped edits applied on disk following repository conventions |
| 5. Debugging | Confirmed root cause + minimal fix + re-run evidence (or blocker recorded) |
| 6. Verification | Actual check outputs recorded with honest status labels |
| 7. Review | Full diff inspected; critical/major in-scope issues resolved and re-verified |
| 8. Documentation | Affected docs/context updated and internal references validated |
| 9. Completion | Every acceptance criterion audited; final report matches tool evidence |

## Fast Path Rules

A task may collapse Stages 3 and 8 when **all** of the following hold:
- Touches 1-2 files in a well-understood module
- No public API, schema, dependency, or security-boundary changes
- Reversible and purely local
- Verification command is known and fast

Even on the fast path, **never skip** inspecting the target file, checking the
relevant test/build (or stating why it could not run), and reporting honestly.

## Stopping Conditions

Stop the loop and report immediately when any of the following occurs:
1. All acceptance criteria are satisfied and verified.
2. A required action needs user authorization under [security-policy.md](./security-policy.md).
3. A retry budget is exhausted under [recovery-strategies.md](./recovery-strategies.md).
4. Missing credentials, hardware, network, or permissions block remaining work.
5. Requirements conflict materially and guessing could cause harm or wasted work.

When stopped early by conditions 2-5, preserve all valid completed work and
report exactly what succeeded, what is blocked, and what is needed next.
