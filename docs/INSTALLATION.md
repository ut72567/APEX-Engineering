# Installation Guide

APEX Engineering uses the official Google Antigravity Agent Skills directory
layout (`.agents/skills/apex-engineering/SKILL.md`).

## Option 1: Workspace Installation (Recommended)

Install APEX into a specific project so it applies to that repository and can
optionally be committed for team sharing.

### From a local clone

```bash
git clone https://github.com/ut72567/APEX-Engineering.git /tmp/apex-engineering
mkdir -p .agents/skills
cp -r /tmp/apex-engineering/.agents/skills/apex-engineering .agents/skills/apex-engineering
rm -rf /tmp/apex-engineering
```

### Verify workspace installation

Confirm this file exists inside your project root:

```text
<your-project>/.agents/skills/apex-engineering/SKILL.md
```

In the Antigravity CLI (`agy`), run `/skills reload` if a session is already
running, or start a new session. Antigravity automatically discovers
`.agents/skills/<skill-folder>/SKILL.md`.

## Option 2: Global Installation

To make APEX available across all workspaces on your machine:

| Surface | Global Directory |
| --- | --- |
| Antigravity App & CLI (preferred) | `~/.gemini/config/skills/apex-engineering/` |
| Cross-tool Agent Skills location | `~/.agents/skills/apex-engineering/` |
| Antigravity CLI only (legacy/extra) | `~/.gemini/antigravity-cli/skills/apex-engineering/` |

Note: Skills in `~/.gemini/config/skills/` take precedence over skills with the
same name in `~/.agents/skills/`.

```bash
git clone https://github.com/ut72567/APEX-Engineering.git /tmp/apex-engineering
mkdir -p ~/.gemini/config/skills
cp -r /tmp/apex-engineering/.agents/skills/apex-engineering ~/.gemini/config/skills/apex-engineering
rm -rf /tmp/apex-engineering
```

## Option 3: Shared Manifest (`skills.json`)

If you prefer keeping the repository in a custom directory rather than copying
it into `.agents/skills/`, register it in `.agents/skills.json` (workspace) or
`~/.gemini/config/skills.json` (global):

```json
{
  "entries": [
    {
      "path": "/absolute/path/to/APEX-Engineering/.agents/skills"
    }
  ]
}
```

## Option 4: Remote Agent Conversations

Commit `.agents/skills/apex-engineering/` directly inside the GitHub
repository attached to your remote Antigravity conversation. Locally installed
global skills are not automatically available in remote sessions.

## Verifying the Skill Bundle

If you have Python 3.8+ available, validate the cloned repository locally:

```bash
python3 scripts/validate_skill.py
```

## Updating

Re-clone and replace the `.agents/skills/apex-engineering` (or global
`~/.gemini/config/skills/apex-engineering`) folder, then run `/skills reload`
in the CLI or start a new session.

## Uninstalling

Delete the `apex-engineering/` directory from `.agents/skills/` (workspace) or
`~/.gemini/config/skills/` (global).
