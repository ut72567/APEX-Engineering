# Contributing to APEX Engineering

Thank you for your interest in improving APEX Engineering!

## Design Principles

When contributing, keep these core constraints in mind:

1. **Antigravity compatibility first**: Follow the official Agent Skills spec
   (`SKILL.md` frontmatter, `.agents/skills/<name>/SKILL.md` layout, progressive
   disclosure, and size budgets). Do not add unsupported metadata fields or
   invent platform APIs.
2. **Concise & non-redundant**: Offload details to focused modules instead of
   bloating `SKILL.md`. Avoid duplicating instructions across files.
3. **Model & vendor independence**: Keep modules usable across any model
   supported by Antigravity without adding vendor lock-in or runtime API deps.
4. **Honest & verifiable**: Never document unimplemented or unverified
   capabilities as working.
5. **Zero secrets**: Never commit tokens, keys, `.env` files, or private paths.

## Making Changes

1. Fork or branch from the default branch.
2. Keep changes focused and minimal.
3. Update relevant documentation (`README.md`, `docs/`, `CHANGELOG.md`) if
   behavior, structure, or compatibility changes.
4. Run validation and automated tests locally (Python 3.8+ standard library):

   ```bash
   python3 scripts/validate_skill.py --strict
   python3 -m unittest discover -s tests/structural-tests -v
   python3 -m unittest discover -s tests/compatibility-tests -v
   ```

5. Review `git diff` to verify links, formatting, and scope before opening a
   pull request.

## Adding or Editing Skill Modules

- Keep every file under `.agents/skills/apex-engineering/` reachable from
  `SKILL.md` (or a linked module) so no orphaned modules accumulate.
- Keep `SKILL.md` well below 24,000 bytes and 500 lines.
- For new engines under `engines/`, include these standard sections:
  `Responsibility`, `Inputs`, `Procedure`, `Outputs`, `Failure Handling`, and
  `Quality Criteria`.
- Use relative Markdown links and verify them with `scripts/validate_skill.py`.

## Reporting Issues

Include:
- Antigravity surface (App, CLI, IDE, SDK) and version if known
- Relevant module/file path
- Reproduction steps and actual vs. expected behavior
- Output of `python3 scripts/validate_skill.py` if relevant

## License

By contributing, you agree that your contributions will be licensed under the
[MIT License](./LICENSE).
