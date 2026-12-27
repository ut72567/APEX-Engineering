# Frequently Asked Questions

## Does APEX make the underlying AI model smarter?

No. APEX does not change model weights, token limits, or platform tool
capabilities. It improves *process reliability* by steering the model toward
repository discovery, structured planning, root-cause debugging, actual tool
verification, and honest reporting.

## Is APEX tied to a specific AI model or vendor?

No. It is written in plain Markdown following the open Agent Skills format
supported by Google Antigravity, so it works with whichever model Antigravity
is configured to use. It has no runtime dependency on any specific vendor or
external API.

## Is APEX affiliated with or copied from Claude Code?

No. APEX is an independent open-source project inspired by widely documented
agentic coding principles (explore before editing, plan before large changes,
verify with real tools, recover from root causes, report honestly). It contains
no proprietary code and makes no claim of identical performance.

## Are the nine engines separate AI agents?

By default, no. They are logical Markdown modules loaded progressively by the
orchestrator inside a single conversation. If the active Antigravity surface
exposes native subagents, the agent may delegate separable tasks when useful.

## Will APEX slow down simple questions?

`SKILL.md` includes explicit negative triggers discouraging activation on
simple factual Q&A, single-line explanations, and non-engineering prose. For
small 1-2 file code changes, APEX also defines a lightweight Fast Path.

## Should I commit `.apex/` to Git?

It depends on your team. Commit `.apex/` if you want shared architectural
notes and task continuity across contributors; add it to `.gitignore` if you
prefer local-only tracking. Either way, never store secrets in `.apex/`.

## How do I verify my copy of APEX has no broken links or invalid metadata?

Run:

```bash
python3 scripts/validate_skill.py
```

And run the automated test suites:

```bash
python3 -m unittest discover -s tests/structural-tests -v
python3 -m unittest discover -s tests/compatibility-tests -v
```
