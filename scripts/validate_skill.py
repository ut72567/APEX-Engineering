#!/usr/bin/env python3
"""Validate the APEX Engineering Antigravity Agent Skill repository.

Zero external dependencies; compatible with Python 3.8+.
Checks:
  1. Required repository and skill directory layout.
  2. SKILL.md YAML frontmatter validity and Antigravity compatibility.
  3. Antigravity file-size, line-count, and description-length budgets.
  4. Relative Markdown link resolution across the entire repository.
  5. Reachability of all skill modules from SKILL.md (no orphaned files).
  6. Engine and workflow content completeness checks.
  7. Basic secret / credential pattern scanning across repository files.
"""

import argparse
from collections import deque
import json
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Optional, Set, Tuple

SKILL_REL_PATH = Path(".agents") / "skills" / "apex-engineering"
ALLOWED_FRONTMATTER_KEYS = {"name", "description", "disable-slash-command"}
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Official Antigravity / Agent Skills limits
MAX_NAME_CHARS = 64
MAX_DESC_CHARS = 1024
MAX_SKILL_BODY_BYTES = 24000
MAX_SKILL_BODY_LINES = 500
MAX_FILE_BYTES = 46080
MAX_FILE_LINES = 800

REQUIRED_WORKFLOWS = [
    "task-intake.md",
    "repository-discovery.md",
    "implementation-planning.md",
    "autonomous-execution.md",
    "debugging-and-recovery.md",
    "testing-and-verification.md",
    "code-review.md",
    "documentation.md",
    "task-completion.md",
]

REQUIRED_ENGINES = [
    "orchestrator.md",
    "discovery.md",
    "planner.md",
    "coding.md",
    "debugger.md",
    "tester.md",
    "reviewer.md",
    "documentation.md",
    "git-manager.md",
]

REQUIRED_REFERENCES = [
    "agent-loop.md",
    "tool-selection.md",
    "context-management.md",
    "engineering-standards.md",
    "security-policy.md",
    "recovery-strategies.md",
]

REQUIRED_TEMPLATES = [
    "implementation-plan.md",
    "task-state.md",
    "completion-report.md",
]

REQUIRED_ENGINE_SECTIONS = [
    "## Responsibility",
    "## Inputs",
    "## Procedure",
    "## Outputs",
    "## Failure Handling",
    "## Quality Criteria",
]

REQUIRED_ROOT_FILES = [
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CHANGELOG.md",
    ".gitignore",
]

REQUIRED_DOCS = [
    "ARCHITECTURE.md",
    "INSTALLATION.md",
    "USAGE.md",
    "WORKFLOWS.md",
    "CONFIGURATION.md",
    "FAQ.md",
    "LIMITATIONS.md",
]

REQUIRED_EXAMPLES = [
    "web-development.md",
    "android-development.md",
    "bug-fixing.md",
    "large-project.md",
]

MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)

# High-confidence secret patterns (avoid matching short doc prefix examples)
SECRET_PATTERNS = [
    ("GitHub classic PAT", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained PAT", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("AWS Access Key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----")),
    ("OpenAI-style API Key", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{16,}\b")),
]

PLACEHOLDER_PATTERNS = [
    re.compile(r"\b(?:TODO|FIXME|TBD|PLACEHOLDER_HERE)\b"),
]

EXCLUDED_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}


class ValidationReport:
    def __init__(self) -> None:
        self.errors = []  # type: List[str]
        self.warnings = []  # type: List[str]
        self.checks_run = 0

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def ok_check(self) -> None:
        self.checks_run += 1

    def to_dict(self) -> Dict[str, Any]:
        return {
            "passed": len(self.errors) == 0,
            "checks_run": self.checks_run,
            "error_count": len(self.errors),
            "warning_count": len(self.warnings),
            "errors": self.errors,
            "warnings": self.warnings,
        }


def parse_frontmatter(text: str) -> Tuple[Optional[Dict[str, Any]], str, Optional[str]]:
    """Minimal YAML frontmatter parser for SKILL.md (stdlib only)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text, "SKILL.md must begin with YAML frontmatter delimiter '---'"

    end_idx = None  # type: Optional[int]
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break

    if end_idx is None:
        return None, text, "SKILL.md YAML frontmatter is missing closing '---'"

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])
    data = {}  # type: Dict[str, Any]

    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if ":" not in raw:
            return None, body, "Invalid frontmatter line: {!r}".format(raw)

        key, value = raw.split(":", 1)
        key = key.strip()
        value = value.strip()

        if key in data:
            return None, body, "Duplicate frontmatter key: {!r}".format(key)

        if value in (">-", ">", "|-", "|"):
            block_lines = []  # type: List[str]
            i += 1
            while i < len(fm_lines):
                nxt = fm_lines[i]
                if nxt.startswith((" ", "\t")):
                    block_lines.append(nxt.strip())
                    i += 1
                elif nxt.strip() == "":
                    block_lines.append("")
                    i += 1
                else:
                    break
            if value.startswith(">"):
                data[key] = " ".join(part for part in block_lines if part).strip()
            else:
                data[key] = "\n".join(block_lines).strip()
            continue

        if value.lower() == "true":
            data[key] = True
        elif value.lower() == "false":
            data[key] = False
        elif len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            data[key] = value[1:-1]
        else:
            data[key] = value
        i += 1

    return data, body, None


def strip_code_fences(markdown: str) -> str:
    return CODE_FENCE_RE.sub("", markdown)


def iter_repo_files(repo_root: Path) -> List[Path]:
    files = []  # type: List[Path]
    for path in sorted(repo_root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_DIRS for part in path.relative_to(repo_root).parts):
            continue
        files.append(path)
    return files


def check_structure(repo_root: Path, report: ValidationReport) -> None:
    report.ok_check()
    skill_dir = repo_root / SKILL_REL_PATH

    expected_paths = [
        skill_dir / "SKILL.md",
    ]
    for name in REQUIRED_WORKFLOWS:
        expected_paths.append(skill_dir / "workflows" / name)
    for name in REQUIRED_ENGINES:
        expected_paths.append(skill_dir / "engines" / name)
    for name in REQUIRED_REFERENCES:
        expected_paths.append(skill_dir / "references" / name)
    for name in REQUIRED_TEMPLATES:
        expected_paths.append(skill_dir / "templates" / name)
    for name in REQUIRED_ROOT_FILES:
        expected_paths.append(repo_root / name)
    for name in REQUIRED_DOCS:
        expected_paths.append(repo_root / "docs" / name)
    for name in REQUIRED_EXAMPLES:
        expected_paths.append(repo_root / "examples" / name)

    for path in expected_paths:
        rel = path.relative_to(repo_root)
        if not path.exists():
            report.error("Missing required file: {}".format(rel))
        elif path.stat().st_size == 0:
            report.error("Required file is empty: {}".format(rel))


def check_frontmatter_and_budgets(repo_root: Path, report: ValidationReport) -> None:
    report.ok_check()
    skill_md = repo_root / SKILL_REL_PATH / "SKILL.md"
    if not skill_md.exists():
        return

    text = skill_md.read_text(encoding="utf-8")
    fm, body, err = parse_frontmatter(text)
    if err:
        report.error(err)
        return
    assert fm is not None

    # Only allow supported Antigravity frontmatter fields
    unknown_keys = sorted(set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS)
    if unknown_keys:
        report.error(
            "Unsupported SKILL.md frontmatter key(s): {}".format(", ".join(unknown_keys))
        )

    name = fm.get("name")
    if name is not None:
        if not isinstance(name, str) or not SKILL_NAME_RE.match(name):
            report.error("SKILL.md 'name' must be lowercase hyphenated: {!r}".format(name))
        else:
            if len(name) > MAX_NAME_CHARS:
                report.error(
                    "SKILL.md 'name' exceeds {} chars ({})".format(MAX_NAME_CHARS, len(name))
                )
            if name != skill_md.parent.name:
                report.error(
                    "SKILL.md 'name' ({!r}) does not match folder name ({!r})".format(
                        name, skill_md.parent.name
                    )
                )

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        report.error("SKILL.md 'description' is required and must be a non-empty string")
    else:
        if len(desc) > MAX_DESC_CHARS:
            report.error(
                "SKILL.md 'description' exceeds {} chars ({})".format(
                    MAX_DESC_CHARS, len(desc)
                )
            )
        if "don't use" not in desc.lower() and "do not use" not in desc.lower():
            report.warn(
                "SKILL.md 'description' has no negative trigger ('Don't use for...')"
            )

    if "disable-slash-command" in fm and not isinstance(fm["disable-slash-command"], bool):
        report.error("SKILL.md 'disable-slash-command' must be a boolean")

    body_bytes = len(body.encode("utf-8"))
    body_lines = len(body.splitlines())
    if body_bytes > MAX_SKILL_BODY_BYTES:
        report.error(
            "SKILL.md body exceeds {} bytes ({})".format(MAX_SKILL_BODY_BYTES, body_bytes)
        )
    if body_lines > MAX_SKILL_BODY_LINES:
        report.error(
            "SKILL.md body exceeds recommended {} lines ({})".format(
                MAX_SKILL_BODY_LINES, body_lines
            )
        )

    # Check per-file read limits on every Markdown file in the skill bundle
    skill_dir = repo_root / SKILL_REL_PATH
    for md in sorted(skill_dir.rglob("*.md")):
        raw = md.read_bytes()
        rel = md.relative_to(repo_root)
        if len(raw) > MAX_FILE_BYTES:
            report.error(
                "{} exceeds per-read byte ceiling {} ({})".format(
                    rel, MAX_FILE_BYTES, len(raw)
                )
            )
        line_count = len(raw.decode("utf-8").splitlines())
        if line_count > MAX_FILE_LINES:
            report.error(
                "{} exceeds per-read line ceiling {} ({})".format(
                    rel, MAX_FILE_LINES, line_count
                )
            )


def check_links_and_reachability(repo_root: Path, report: ValidationReport) -> None:
    report.ok_check()
    repo_root_resolved = repo_root.resolve()
    md_files = [p for p in iter_repo_files(repo_root) if p.suffix == ".md"]

    skill_dir = (repo_root / SKILL_REL_PATH).resolve()
    graph = {}  # type: Dict[Path, Set[Path]]

    for md in md_files:
        text = strip_code_fences(md.read_text(encoding="utf-8"))
        md_resolved = md.resolve()
        graph[md_resolved] = set()

        for match in MARKDOWN_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            # Strip anchor fragment if present
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            try:
                resolved.relative_to(repo_root_resolved)
            except ValueError:
                report.error(
                    "Link escapes repository root in {}: {}".format(
                        md.relative_to(repo_root), target
                    )
                )
                continue
            if not resolved.exists():
                report.error(
                    "Broken relative link in {}: {}".format(
                        md.relative_to(repo_root), target
                    )
                )
                continue
            if resolved.is_file() and resolved.suffix == ".md":
                graph[md_resolved].add(resolved)

    # Verify every file in the skill bundle is reachable from SKILL.md
    skill_md = (skill_dir / "SKILL.md").resolve()
    if skill_md.exists():
        visited = {skill_md}
        queue = deque([skill_md])
        while queue:
            current = queue.popleft()
            for neighbor in graph.get(current, set()):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        for md in sorted(skill_dir.rglob("*.md")):
            if md.resolve() not in visited:
                report.error(
                    "Orphaned skill file (not reachable from SKILL.md): {}".format(
                        md.relative_to(repo_root)
                    )
                )


def check_engine_and_workflow_content(repo_root: Path, report: ValidationReport) -> None:
    report.ok_check()
    skill_dir = repo_root / SKILL_REL_PATH

    for name in REQUIRED_ENGINES:
        path = skill_dir / "engines" / name
        if not path.exists():
            continue
        content = path.read_text(encoding="utf-8")
        for heading in REQUIRED_ENGINE_SECTIONS:
            if heading not in content:
                report.error(
                    "Engine {} is missing required section '{}'".format(name, heading)
                )

    for name in REQUIRED_WORKFLOWS:
        path = skill_dir / "workflows" / name
        if not path.exists():
            continue
        content = path.read_text(encoding="utf-8")
        for heading in ("## Purpose", "## Procedure", "## Outputs", "## Exit Gate"):
            if heading not in content:
                report.error(
                    "Workflow {} is missing required section '{}'".format(name, heading)
                )

    # Check for unintended TODO/FIXME/TBD placeholders in non-template docs
    self_path = (repo_root / "scripts" / "validate_skill.py").resolve()
    for path in iter_repo_files(repo_root):
        if path.resolve() == self_path or path.suffix not in (".md", ".py"):
            continue
        text = path.read_text(encoding="utf-8")
        for pat in PLACEHOLDER_PATTERNS:
            if pat.search(text):
                report.warn(
                    "Placeholder token found in {}: {}".format(
                        path.relative_to(repo_root), pat.pattern
                    )
                )


def check_secrets(repo_root: Path, report: ValidationReport) -> None:
    report.ok_check()
    for path in iter_repo_files(repo_root):
        if path.suffix not in (".md", ".py", ".json", ".yml", ".yaml", ".txt", ".sh"):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pat in SECRET_PATTERNS:
            if pat.search(text):
                report.error(
                    "Potential {} detected in {}".format(
                        label, path.relative_to(repo_root)
                    )
                )


def validate(repo_root: Path) -> ValidationReport:
    report = ValidationReport()
    check_structure(repo_root, report)
    check_frontmatter_and_budgets(repo_root, report)
    check_links_and_reachability(repo_root, report)
    check_engine_and_workflow_content(repo_root, report)
    check_secrets(repo_root, report)
    return report


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate the APEX Engineering Antigravity Agent Skill repository."
    )
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parent.parent),
        help="Path to the repository root (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as validation failures.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit validation report as JSON.",
    )
    args = parser.parse_args(argv)

    repo_root = Path(args.root).resolve()
    if not repo_root.is_dir():
        print("Error: repository root not found: {}".format(repo_root), file=sys.stderr)
        return 1

    report = validate(repo_root)
    failed = bool(report.errors) or (args.strict and bool(report.warnings))

    if args.json:
        payload = report.to_dict()
        if args.strict and report.warnings:
            payload["passed"] = False
        print(json.dumps(payload, indent=2))
    else:
        print("APEX Engineering Validator")
        print("Root: {}".format(repo_root))
        print("Checks run: {}".format(report.checks_run))
        print("Errors: {}".format(len(report.errors)))
        print("Warnings: {}".format(len(report.warnings)))
        for msg in report.errors:
            print("  [ERROR] {}".format(msg))
        for msg in report.warnings:
            print("  [WARN]  {}".format(msg))
        print("Result: {}".format("FAILED" if failed else "PASSED"))

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
