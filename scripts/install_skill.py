#!/usr/bin/env python3
"""Install a portable skill for supported agent hosts."""

from pathlib import Path
import argparse
import os
import shutil
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / ".agents" / "skills"
SOURCE = SKILLS_ROOT / "how"


def install(directory: Path, force: bool = False, source: Path | None = None) -> Path:
    source = source or SOURCE
    if not (source / "SKILL.md").is_file():
        raise RuntimeError(f"skill not found: {source}")

    destination = directory / source.name
    if destination.exists() or destination.is_symlink():
        if destination.is_symlink() or not destination.is_dir():
            raise RuntimeError(f"destination exists and is not a regular directory: {destination}")

        source_files = {
            path.relative_to(source): path.read_bytes()
            for path in source.rglob("*")
            if path.is_file()
        }
        source_directories = [
            path.relative_to(source)
            for path in source.rglob("*")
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
    shutil.copytree(source, destination, dirs_exist_ok=True)
    return destination


def install_targets(args: argparse.Namespace, home: Path) -> list[Path]:
    targets: list[Path] = []
    if args.copilot:
        targets.append(home / ".copilot" / "skills")
    if args.agents or args.opencode or args.codex or args.gemini or args.cursor:
        targets.append(home / ".agents" / "skills")
    if args.claude:
        targets.append(home / ".claude" / "skills")
    if args.kiro:
        targets.append(home / ".kiro" / "skills")
    if args.hermes:
        hermes_home = Path(os.environ.get("HERMES_HOME", str(home / ".hermes")))
        targets.append(hermes_home / "skills")
    return list(dict.fromkeys(targets))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--copilot", action="store_true", help="install under ~/.copilot/skills")
    parser.add_argument(
        "--agents",
        action="store_true",
        help="install under ~/.agents/skills (Codex, Gemini, Cursor, OpenCode)",
    )
    parser.add_argument(
        "--opencode",
        action="store_true",
        help="install under ~/.agents/skills",
    )
    parser.add_argument("--codex", action="store_true", help="install under ~/.agents/skills")
    parser.add_argument("--gemini", action="store_true", help="install under ~/.agents/skills")
    parser.add_argument("--cursor", action="store_true", help="install under ~/.agents/skills")
    parser.add_argument("--claude", action="store_true", help="install under ~/.claude/skills")
    parser.add_argument("--kiro", action="store_true", help="install under ~/.kiro/skills")
    parser.add_argument("--hermes", action="store_true", help="install under ~/.hermes/skills")
    parser.add_argument("--all", action="store_true", help="install for every supported host")
    parser.add_argument(
        "--skill",
        choices=sorted(
            path.name for path in SKILLS_ROOT.iterdir()
            if path.is_dir() and (path / "SKILL.md").is_file()
        ) if SKILLS_ROOT.is_dir() else (),
        default="how",
        help="skill to install (default: how)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="replace conflicting skill files without deleting unrelated destination files",
    )
    args = parser.parse_args()

    if args.all:
        args.copilot = True
        args.agents = True
        args.opencode = True
        args.codex = True
        args.gemini = True
        args.cursor = True
        args.claude = True
        args.kiro = True
        args.hermes = True
    targets = install_targets(args, Path.home())
    if not targets:
        parser.print_help()
        return 2

    source = SKILLS_ROOT / args.skill
    try:
        for target in targets:
            print(install(target, force=args.force, source=source))
    except (OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
