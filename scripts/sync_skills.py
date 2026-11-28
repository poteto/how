#!/usr/bin/env python3
"""Synchronize the canonical How skill into host-specific discovery locations."""

from pathlib import Path
import shutil
import sys


ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / ".agents" / "skills" / "how"
DESTINATIONS = (
    ROOT / ".github" / "skills" / "how",
    ROOT / ".opencode" / "skills" / "how",
    ROOT / "skills" / "how",
)


def copy_skill() -> list[Path]:
    if not (CANONICAL / "SKILL.md").is_file():
        raise RuntimeError(f"canonical skill not found: {CANONICAL}")

    updated: list[Path] = []
    for destination in DESTINATIONS:
        if destination.is_symlink() or (destination.exists() and not destination.is_dir()):
            raise RuntimeError(f"destination exists and is not a regular directory: {destination}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(CANONICAL, destination, dirs_exist_ok=True)
        updated.append(destination)
    return updated


if __name__ == "__main__":
    try:
        for destination in copy_skill():
            print(destination.relative_to(ROOT))
    except (OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
