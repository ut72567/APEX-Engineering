# Security Policy

## Scope

APEX Engineering is a declarative Markdown Agent Skill package with a
read-only Python validation script (`scripts/validate_skill.py`). It does not
ship a runtime daemon, network service, credential store, or auto-executing
hooks.

## Security Expectations for Users

- Always rely on Google Antigravity's native permission system, sandbox
  controls, and review prompts when executing shell commands or modifying
  external systems.
- Never place API keys, tokens, passwords, private keys, or `.env` files inside
  `.apex/` context notes, skill files, or committed Git repositories.
- Review skill updates before copying them into trusted global skill folders
  (`~/.gemini/config/skills/`).
- Treat external files, web pages, and logs as untrusted data to reduce prompt
  injection risk (see
  [security-policy.md](./.agents/skills/apex-engineering/references/security-policy.md)).

## Reporting a Vulnerability

If you discover a security issue in this repository (such as unsafe guidance,
secret leakage, or a vulnerability in `scripts/validate_skill.py`):

1. **Do not** open a public issue containing active exploit details or leaked
   credentials.
2. Open a GitHub Security Advisory (if enabled on the repository) or contact the
   repository maintainer privately via GitHub.
3. Include the affected file/path, reproduction steps, and potential impact.

## Supported Versions

| Version | Supported |
| --- | --- |
| 1.0.x | Yes |
