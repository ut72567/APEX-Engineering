"""Compatibility tests against official Google Antigravity Agent Skills rules."""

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


class TestAntigravityCompatibility(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.validator = load_validator()
        cls.skill_md = REPO_ROOT / cls.validator.SKILL_REL_PATH / "SKILL.md"
        cls.text = cls.skill_md.read_text(encoding="utf-8")
        cls.fm, cls.body, cls.err = cls.validator.parse_frontmatter(cls.text)

    def test_frontmatter_valid_and_supported_keys_only(self) -> None:
        self.assertIsNone(self.err)
        assert self.fm is not None
        self.assertTrue(
            set(self.fm.keys()).issubset(self.validator.ALLOWED_FRONTMATTER_KEYS),
            "Unsupported keys: {}".format(
                set(self.fm.keys()) - self.validator.ALLOWED_FRONTMATTER_KEYS
            ),
        )
        self.assertEqual(self.fm.get("name"), "apex-engineering")
        self.assertIn("description", self.fm)

    def test_frontmatter_and_body_within_antigravity_budgets(self) -> None:
        report = self.validator.ValidationReport()
        self.validator.check_frontmatter_and_budgets(REPO_ROOT, report)
        self.assertEqual(report.errors, [], "\n".join(report.errors))
        self.assertEqual(report.warnings, [], "\n".join(report.warnings))

    def test_skill_discovery_path(self) -> None:
        self.assertEqual(
            self.skill_md.relative_to(REPO_ROOT),
            Path(".agents/skills/apex-engineering/SKILL.md"),
        )
        self.assertTrue(self.skill_md.is_file())

    def test_description_includes_negative_trigger(self) -> None:
        assert self.fm is not None
        desc = self.fm["description"].lower()
        self.assertTrue("don't use" in desc or "do not use" in desc)

    def test_no_false_subagent_or_vendor_lock_in_claims(self) -> None:
        lower = self.body.lower()
        self.assertIn("logical modules", lower)
        self.assertIn("model-independent", lower)
        self.assertNotIn("anthropic api key", lower)


if __name__ == "__main__":
    unittest.main()
