#!/usr/bin/env python3
"""Synchronize canonical skills into host-specific discovery locations."""

from pathlib import Path
import shutil
import sys


ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / ".agents" / "skills"
DESTINATIONS = (
    ROOT / ".claude" / "skills",
    ROOT / ".github" / "skills",
    ROOT / ".kiro" / "skills",
    ROOT / ".opencode" / "skills",
    ROOT / "skills",
)


def copy_skills() -> list[Path]:
    skills = sorted(
        path for path in CANONICAL.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    ) if CANONICAL.is_dir() else []
    if not skills:
        raise RuntimeError(f"no canonical skills found: {CANONICAL}")

    updated: list[Path] = []
    for skill in skills:
        for destination_root in DESTINATIONS:
            destination = destination_root / skill.name
            if destination.is_symlink() or (destination.exists() and not destination.is_dir()):
                raise RuntimeError(
                    f"destination exists and is not a regular directory: {destination}"
                )
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(skill, destination, dirs_exist_ok=True)
            updated.append(destination)
    return updated


if __name__ == "__main__":
    try:
        for destination in copy_skills():
            print(destination.relative_to(ROOT))
    except (OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
