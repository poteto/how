#!/usr/bin/env python3
"""Validate Agent Skills metadata and synchronized skill copies."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
CANONICAL_ROOT = ROOT / ".agents" / "skills"
COPY_ROOTS = (
    ROOT / ".claude" / "skills",
    ROOT / ".github" / "skills",
    ROOT / ".kiro" / "skills",
    ROOT / ".opencode" / "skills",
    ROOT / "skills",
)


def frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.DOTALL)
    if not match:
        raise ValueError("missing YAML frontmatter")

    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def files_under(directory: Path) -> dict[Path, bytes]:
    return {
        path.relative_to(directory): path.read_bytes()
        for path in directory.rglob("*")
        if path.is_file()
    }


def validate() -> list[str]:
    errors: list[str] = []
    skills = sorted(
        path for path in CANONICAL_ROOT.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    ) if CANONICAL_ROOT.is_dir() else []
    if not skills:
        return [f"no canonical skills found: {CANONICAL_ROOT}"]

    required_references = {
        "how": (
            "routing-and-evidence.md",
            "examples.md",
            "explorer-prompt.md",
            "explainer-prompt.md",
            "critic-prompt.md",
            "critique-rubric.md",
            "audit-prompt.md",
            "audit-rubric.md",
        ),
    }

    for skill in skills:
        skill_file = skill / "SKILL.md"
        try:
            metadata = frontmatter(skill_file.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"{skill.name}: {exc}")
            metadata = {}

        if metadata.get("name") != skill.name:
            errors.append(f"{skill.name}: frontmatter name must be '{skill.name}'")
        description = metadata.get("description")
        if not description:
            errors.append(f"{skill.name}: frontmatter description is required")
        elif len(description) > 60:
            errors.append(
                f"{skill.name}: frontmatter description exceeds Hermes's "
                "60-character authoring limit"
            )

        for reference in required_references.get(skill.name, ()):
            if not (skill / "references" / reference).is_file():
                errors.append(f"{skill.name}: missing reference: references/{reference}")

        canonical_files = files_under(skill)
        for copy_root in COPY_ROOTS:
            copy = copy_root / skill.name
            if not (copy / "SKILL.md").is_file():
                errors.append(f"missing SKILL.md: {copy.relative_to(ROOT)}")
                continue
            if files_under(copy) != canonical_files:
                errors.append(f"out of sync: {copy.relative_to(ROOT)}")
    return errors


if __name__ == "__main__":
    issues = validate()
    if issues:
        for issue in issues:
            print(f"error: {issue}", file=sys.stderr)
        raise SystemExit(1)
    print("Skill metadata and all host copies are valid.")
