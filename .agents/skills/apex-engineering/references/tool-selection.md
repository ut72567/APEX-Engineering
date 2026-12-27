# Reference: Tool Selection and Surface Compatibility

APEX is tool-capability-driven, not tied to hardcoded tool names. Different
Google Antigravity surfaces (CLI, IDE, Desktop App, SDK) and environments may
expose different tool sets. Always inspect and use the tools **actually
available** in the active session.

## Capability-to-Tool Mapping

| Engineering Need | Required Capability | Selection Guidance |
| --- | --- | --- |
| Inspect directory layout | File listing / shell | Prefer shallow listings; exclude vendor/build trees |
| Read source/config/docs | File read | Read targeted line ranges for large files; read full file when small |
| Find symbols or text | Code search / grep / shell | Search before opening many files |
| Create or modify files | File write / targeted edit | Prefer surgical edits over full-file overwrites |
| Run builds, tests, Git, validators | Shell command execution | Capture full error output and exit code; check long jobs safely |
| Manage long-running commands | Background task management | Do not wait silently or poll endlessly; follow host task guidelines |
| Track multi-step milestones | Live checklist tool (optional) | Use when available; otherwise track concisely in chat or `.apex/task-state.md` |
| Research live documentation | Web search / fetch (optional) | Prefer official primary docs; never assume network access exists |
| Parallelize independent research | Subagents (optional) | Only when natively supported AND isolation/parallelism clearly helps |
| Resolve blocking ambiguity | User question tool / plain text | Ask only when missing information blocks safe or correct execution |

## Multi-Surface Rules

- **Never invent tools or APIs**: If a capability (e.g., subagents, browser automation, web search, lifecycle hooks) is not exposed in the current session, fall back to sequential execution or clearly report the limitation.
- **Logical engines vs. subagents**: APEX's nine engines are logical procedures executed sequentially in one agent context by default. Delegate to real subagents only when the platform provides them and the sub-task is cleanly separable.
- **Native hooks vs. instruction policies**: When Antigravity `hooks.json` is configured by a user, native hooks can enforce deterministic gates; otherwise APEX enforces those rules through workflow instructions.
- **Actual actions over narration**: Never claim to have read a file, run a test, searched the web, or pushed code unless an actual tool call performed it and returned output.
