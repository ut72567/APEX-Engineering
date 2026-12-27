# Known Limitations

Being transparent about what an instruction-based skill can and cannot do is a
core principle of APEX Engineering.

## 1. Instruction-Based, Not Runtime-Enforced

APEX is an Agent Skill (`SKILL.md` + Markdown modules). It guides the model's
workflow, but it cannot mathematically guarantee that an underlying model will
always follow every instruction under extreme context pressure or ambiguity.
For deterministic enforcement (e.g., hard-blocking shell commands), pair APEX
with Antigravity's native permissions system, sandbox settings, or `hooks.json`.

## 2. Does Not Add Missing Capabilities

APEX cannot create tools, network access, SDKs, credentials, emulators, or
subagents that the host Antigravity surface does not provide. It adapts to
available capabilities and reports gaps transparently.

## 3. Model-Dependent Execution Quality

Although APEX is model-independent, smaller or less capable models may require
more explicit user constraints or smaller milestone breakdowns to achieve the
same reliability as stronger reasoning models.

## 4. Context Budget Trade-Offs

Even with progressive disclosure, loading many workflow/engine files inside a
long session consumes context window tokens. Antigravity enforces a shared
20,000-token customization discovery budget and a 24 KB preloaded body limit
on `SKILL.md`. APEX stays comfortably within those limits, though very large
skill libraries installed alongside it may compete for discovery budget.

## 5. No Automatic Cross-Session Memory

New Antigravity conversations do not automatically retain prior chat history.
APEX mitigates this with optional `.apex/` files, which must be read and
maintained explicitly during sessions.

## 6. No Built-In Persistent Background Daemon

APEX does not run a background process, telemetry collector, or remote service.
All actions happen inside the user's Antigravity session using the host's
permission model.

## 7. Behavioral Evaluation Requires Live Projects

This repository includes automated structural, compatibility, and validation
tests runnable anywhere with Python 3.8+. Full end-to-end *behavioral*
evaluation (measuring how a live agent performs on real repositories using the
scenarios in [test-cases.md](../tests/test-cases.md)) depends on an active
Antigravity session and target test repositories, and is documented as a
reproducible manual evaluation procedure rather than falsely marked automated.
