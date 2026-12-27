"""Structural tests for the APEX Engineering skill repository."""

import importlib.util
from pathlib import Path
import unittest

REPO_ROOT = Path(__file__).resolve().parents[2]
VALIDATOR_PATH = REPO_ROOT / "scripts" / "validate_skill.py"


def load_validator():
    spec = importlib.util.spec_from_file_location("validate_skill", str(VALIDATOR_PATH))
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class TestRepositoryStructure(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.validator = load_validator()
        cls.skill_dir = REPO_ROOT / cls.validator.SKILL_REL_PATH

    def test_required_files_exist_and_nonempty(self) -> None:
        report = self.validator.ValidationReport()
        self.validator.check_structure(REPO_ROOT, report)
        self.assertEqual(report.errors, [], "\n".join(report.errors))

    def test_all_links_resolve_and_no_orphans(self) -> None:
        report = self.validator.ValidationReport()
        self.validator.check_links_and_reachability(REPO_ROOT, report)
        self.assertEqual(report.errors, [], "\n".join(report.errors))

    def test_engines_and_workflows_have_required_sections(self) -> None:
        report = self.validator.ValidationReport()
        self.validator.check_engine_and_workflow_content(REPO_ROOT, report)
        self.assertEqual(report.errors, [], "\n".join(report.errors))

    def test_no_secret_patterns_committed(self) -> None:
        report = self.validator.ValidationReport()
        self.validator.check_secrets(REPO_ROOT, report)
        self.assertEqual(report.errors, [], "\n".join(report.errors))

    def test_expected_module_counts(self) -> None:
        self.assertEqual(
            len(list((self.skill_dir / "workflows").glob("*.md"))),
            len(self.validator.REQUIRED_WORKFLOWS),
        )
        self.assertEqual(
            len(list((self.skill_dir / "engines").glob("*.md"))),
            len(self.validator.REQUIRED_ENGINES),
        )
        self.assertEqual(
            len(list((self.skill_dir / "references").glob("*.md"))),
            len(self.validator.REQUIRED_REFERENCES),
        )
        self.assertEqual(
            len(list((self.skill_dir / "templates").glob("*.md"))),
            len(self.validator.REQUIRED_TEMPLATES),
        )


if __name__ == "__main__":
    unittest.main()
