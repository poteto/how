#!/usr/bin/env python3
"""Install the portable How skill for Copilot, OpenCode, and Hermes."""

from pathlib import Path
import argparse
import os
import shutil
import sys


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills" / "how"


def install(directory: Path, force: bool = False) -> Path:
    if not (SOURCE / "SKILL.md").is_file():
        raise RuntimeError(f"skill not found: {SOURCE}")

    destination = directory / "how"
    if destination.exists() or destination.is_symlink():
        if destination.is_symlink() or not destination.is_dir():
            raise RuntimeError(f"destination exists and is not a regular directory: {destination}")

        source_files = {
            path.relative_to(SOURCE): path.read_bytes()
            for path in SOURCE.rglob("*")
            if path.is_file()
        }
        source_directories = [
            path.relative_to(SOURCE)
            for path in SOURCE.rglob("*")
            if path.is_dir()
        ]
        for relative_path in source_directories:
            target = destination / relative_path
            if target.is_symlink() or (target.exists() and not target.is_dir()):
                raise RuntimeError(f"destination path conflicts with a skill directory: {target}")

        conflicts = []
        for relative_path, content in source_files.items():
            target = destination / relative_path
            if target.is_symlink() or (target.exists() and target.is_dir()):
                raise RuntimeError(f"destination path conflicts with a skill file: {target}")
            if target.is_file() and target.read_bytes() != content:
                conflicts.append(relative_path)
        if conflicts and not force:
            paths = ", ".join(str(path) for path in conflicts)
            raise RuntimeError(
                f"installation would overwrite existing files in {destination}: {paths}; "
                "review them or rerun with --force"
            )

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, destination, dirs_exist_ok=True)
    return destination


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--copilot", action="store_true", help="install under ~/.copilot/skills")
    parser.add_argument("--opencode", action="store_true", help="install under ~/.agents/skills")
    parser.add_argument("--hermes", action="store_true", help="install under ~/.hermes/skills")
    parser.add_argument("--all", action="store_true", help="install for every supported host")
    parser.add_argument(
        "--force",
        action="store_true",
        help="replace conflicting skill files without deleting unrelated destination files",
    )
    args = parser.parse_args()

    if args.all:
        args.copilot = args.opencode = args.hermes = True
    if not (args.copilot or args.opencode or args.hermes):
        parser.print_help()
        return 2

    home = Path.home()
    try:
        if args.copilot:
            print(install(home / ".copilot" / "skills", force=args.force))
        if args.opencode:
            print(install(home / ".agents" / "skills", force=args.force))
        if args.hermes:
            hermes_home = Path(os.environ.get("HERMES_HOME", str(home / ".hermes")))
            print(install(hermes_home / "skills", force=args.force))
    except (OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
