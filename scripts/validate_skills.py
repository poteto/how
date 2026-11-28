#!/usr/bin/env python3
"""Validate Agent Skills metadata and synchronized skill copies."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
CANONICAL = ROOT / ".agents" / "skills" / "how"
COPIES = (
    CANONICAL,
    ROOT / ".github" / "skills" / "how",
    ROOT / ".opencode" / "skills" / "how",
    ROOT / "skills" / "how",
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
    if not (CANONICAL / "SKILL.md").is_file():
        return [f"canonical SKILL.md not found: {CANONICAL / 'SKILL.md'}"]

    canonical_text = (CANONICAL / "SKILL.md").read_text(encoding="utf-8")
    try:
        metadata = frontmatter(canonical_text)
    except ValueError as exc:
        metadata = {}
        errors.append(str(exc))

    name = metadata.get("name")
    if name != "how":
        errors.append("frontmatter name must be 'how'")
    description = metadata.get("description")
    if not description:
        errors.append("frontmatter description is required")
    elif len(description) > 60:
        errors.append("frontmatter description exceeds Hermes's 60-character authoring limit")

    required_references = (
        "routing-and-evidence.md",
        "examples.md",
        "explorer-prompt.md",
        "explainer-prompt.md",
        "critic-prompt.md",
        "critique-rubric.md",
        "audit-prompt.md",
        "audit-rubric.md",
    )
    for reference in required_references:
        if not (CANONICAL / "references" / reference).is_file():
            errors.append(f"missing reference: references/{reference}")

    canonical_files = files_under(CANONICAL)
    for copy in COPIES:
        if not (copy / "SKILL.md").is_file():
            errors.append(f"missing SKILL.md: {copy}")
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
    print("How skill metadata and all host copies are valid.")
