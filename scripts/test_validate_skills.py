#!/usr/bin/env python3
"""Tests for skill metadata and host-copy validation."""

from pathlib import Path
import importlib.util
import unittest


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = ROOT / "scripts" / "validate_skills.py"
SPEC = importlib.util.spec_from_file_location("validate_skills", VALIDATOR_PATH)
assert SPEC and SPEC.loader
validate_skills = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validate_skills)


class SkillValidationTests(unittest.TestCase):
    def test_repository_is_valid(self) -> None:
        self.assertEqual(validate_skills.validate(), [])

    def test_frontmatter_has_required_fields(self) -> None:
        text = (
            validate_skills.CANONICAL_ROOT / "how" / "SKILL.md"
        ).read_text(encoding="utf-8")
        metadata = validate_skills.frontmatter(text)
        self.assertEqual(metadata["name"], "how")
        self.assertTrue(metadata["description"])
        self.assertLessEqual(len(metadata["description"]), 60)

    def test_required_routing_sections_exist(self) -> None:
        text = (
            validate_skills.CANONICAL_ROOT / "how" / "SKILL.md"
        ).read_text(encoding="utf-8")
        for heading in (
            "## Request Routing",
            "## Scope and Limits",
            "## Evidence Standard",
            "## Subagent Limits",
        ):
            self.assertIn(heading, text)

    def test_reference_examples_exist(self) -> None:
        references = validate_skills.CANONICAL_ROOT / "how" / "references"
        self.assertTrue((references / "routing-and-evidence.md").is_file())
        self.assertTrue((references / "examples.md").is_file())

    def test_verified_work_skill_has_portable_guidance(self) -> None:
        skill = validate_skills.CANONICAL_ROOT / "verified-work" / "SKILL.md"
        text = skill.read_text(encoding="utf-8")
        metadata = validate_skills.frontmatter(text)
        self.assertEqual(metadata["name"], "verified-work")
        self.assertIn("## 3. Implement and verify", text)
        self.assertIn("## 5. Report evidence", text)
        self.assertIn("fails if the defect is reintroduced", text)
        self.assertIn("Low-risk, reversible changes", text)
        self.assertIn("High-impact or hard-to-reverse changes", text)


if __name__ == "__main__":
    unittest.main()
