"""Tests for safe installation and synchronization of skill copies."""

from pathlib import Path
import importlib.util
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


install_skill = load_module("install_skill", ROOT / "scripts" / "install_skill.py")
sync_skills = load_module("sync_skills", ROOT / "scripts" / "sync_skills.py")


class SkillFileOperationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.source = self.root / "source" / "how"
        (self.source / "references").mkdir(parents=True)
        (self.source / "SKILL.md").write_text("canonical\n", encoding="utf-8")
        (self.source / "references" / "guide.md").write_text("guide\n", encoding="utf-8")
        self.addCleanup(self.temporary_directory.cleanup)

    def test_install_preserves_unrelated_files(self) -> None:
        target_directory = self.root / "personal" / "how"
        target_directory.mkdir(parents=True)
        (target_directory / "custom.md").write_text("keep\n", encoding="utf-8")

        with patch.object(install_skill, "SOURCE", self.source):
            destination = install_skill.install(target_directory.parent)

        self.assertEqual((destination / "custom.md").read_text(encoding="utf-8"), "keep\n")
        self.assertEqual((destination / "SKILL.md").read_text(encoding="utf-8"), "canonical\n")

    def test_install_refuses_to_overwrite_conflicting_files_without_force(self) -> None:
        target_directory = self.root / "personal" / "how"
        target_directory.mkdir(parents=True)
        (target_directory / "SKILL.md").write_text("user-edited\n", encoding="utf-8")

        with patch.object(install_skill, "SOURCE", self.source):
            with self.assertRaisesRegex(RuntimeError, "rerun with --force"):
                install_skill.install(target_directory.parent)

        self.assertEqual((target_directory / "SKILL.md").read_text(encoding="utf-8"), "user-edited\n")

    def test_force_replaces_conflicts_without_deleting_unrelated_files(self) -> None:
        target_directory = self.root / "personal" / "how"
        target_directory.mkdir(parents=True)
        (target_directory / "SKILL.md").write_text("user-edited\n", encoding="utf-8")
        (target_directory / "custom.md").write_text("keep\n", encoding="utf-8")

        with patch.object(install_skill, "SOURCE", self.source):
            install_skill.install(target_directory.parent, force=True)

        self.assertEqual((target_directory / "SKILL.md").read_text(encoding="utf-8"), "canonical\n")
        self.assertEqual((target_directory / "custom.md").read_text(encoding="utf-8"), "keep\n")

    def test_sync_preserves_unrelated_destination_files(self) -> None:
        canonical = self.root / "canonical"
        canonical.mkdir()
        (canonical / "SKILL.md").write_text("canonical\n", encoding="utf-8")
        destination = self.root / "destination"
        destination.mkdir()
        (destination / "custom.md").write_text("keep\n", encoding="utf-8")

        with patch.object(sync_skills, "CANONICAL", canonical), patch.object(
            sync_skills, "DESTINATIONS", (destination,)
        ):
            updated = sync_skills.copy_skill()

        self.assertEqual(updated, [destination])
        self.assertEqual((destination / "custom.md").read_text(encoding="utf-8"), "keep\n")
        self.assertEqual((destination / "SKILL.md").read_text(encoding="utf-8"), "canonical\n")


if __name__ == "__main__":
    unittest.main()
