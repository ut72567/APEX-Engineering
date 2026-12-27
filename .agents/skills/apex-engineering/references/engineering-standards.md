# Reference: Multi-Domain Engineering Standards

APEX is technology-independent. Always detect the actual stack from repository
manifests first, then apply the relevant section below alongside existing
project conventions.

## Universal Standards

- Minimal, cohesive, readable changes that match existing repository idioms.
- Explicit input validation and contextual error handling at boundaries.
- Deterministic, reproducible builds and checks.
- No hardcoded secrets, credentials, or machine-specific private paths.
- Avoid adding new dependencies when existing libraries or standard library suffice.

## Web Development (HTML, CSS, JS/TS, React, Vue, Angular, Next.js, Node.js, APIs, DBs)

- Check `package.json`, lockfile, and `tsconfig.json` before choosing commands or package managers.
- Respect server vs. client boundaries, accessibility semantics, and responsive layout patterns.
- Validate API inputs at boundaries, handle HTTP error codes explicitly, and avoid SQL/XSS/CSRF vulnerabilities.
- Never modify database migrations already applied to shared environments without confirmation.

## Mobile Development (Android, Kotlin, Java, Compose, Flutter, React Native, iOS, Swift)

- Check Gradle/Maven/Pub/CocoaPods/SPM manifests and workspace build constraints before running builds.
- Respect lifecycle, threading/main-thread constraints, permission models, and offline/state restoration.
- Prefer targeted debug/unit builds over full release packaging unless explicitly requested.
- Avoid committing keystores, signing credentials, or `local.properties`.

## Desktop Development (Windows, Linux, macOS, Electron, Tauri, Qt, Native)

- Verify target OS compatibility, path handling, process permissions, and packaging configs.
- Keep IPC/bridge surfaces minimal and validated (especially in Electron/Tauri).
- Handle filesystem and subprocess failures gracefully with user-visible diagnostics.

## Systems Engineering (C, C++, Rust, OS, Embedded)

- Check compiler flags, warnings, sanitizers, memory/ownership safety, and target ABI/architecture.
- Avoid undefined behavior, unchecked buffer operations, integer overflows, and race conditions.
- Verify resource cleanup (memory, file descriptors, locks) across error paths.
- Test hardware-dependent behavior carefully; label hardware-untested paths as `not-verified`.

## AI and Machine Learning

- Pin or document model/library versions, data schemas, and evaluation criteria.
- Keep prompts, configs, and evaluation scripts separate from hardcoded API keys.
- Measure behavior on concrete test cases rather than anecdotal single runs.
- Distinguish deterministic unit tests from stochastic model/pipeline evaluations.

## Infrastructure and DevOps (Git, CI/CD, Containers, Build Systems, Cloud)

- Validate config syntax locally before applying or pushing (e.g., YAML, Dockerfile, Terraform validate).
- Use least-privilege permissions and pin critical base images/actions where repository conventions do.
- Treat production infrastructure, secrets management, and destructive migrations as confirmation-gated actions.
- Keep CI workflows reproducible and avoid exposing secrets in logs.
