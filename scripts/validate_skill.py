#!/usr/bin/env python3
"""Validate the muse-video-prompt skill package.

Checks:
- required files exist
- SKILL.md has valid frontmatter and a valid name / description
- Markdown code fences are balanced in every Markdown file
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "references/templates.md",
    "references/iteration.md",
]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, ["SKILL.md must start with a '---' frontmatter block"]

    try:
        end = next(i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        return {}, ["SKILL.md frontmatter is missing its closing '---'"]

    data: dict[str, str] = {}
    for line_no, line in enumerate(lines[1:end], start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"SKILL.md:{line_no}: frontmatter line is not 'key: value'")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if not value:
            errors.append(f"SKILL.md:{line_no}: empty frontmatter value for '{key}'")
            continue
        data[key] = value

    return data, errors


def check_fences(path: Path, text: str) -> list[str]:
    """Return fence errors. Supports nested fences when the outer fence is longer."""
    errors: list[str] = []
    fence: tuple[str, int, int] | None = None

    for line_no, line in enumerate(text.splitlines(), start=1):
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if not match:
            continue
        token, rest = match.groups()
        char, length = token[0], len(token)

        if fence is None:
            fence = (char, length, line_no)
        elif char == fence[0] and length >= fence[1] and rest.strip() == "":
            fence = None

    if fence is not None:
        char, length, line_no = fence
        errors.append(f"{path.relative_to(ROOT)}:{line_no}: unclosed {char * length} fence")

    return errors


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")

    skill_path = ROOT / "SKILL.md"
    if skill_path.is_file():
        frontmatter, fm_errors = parse_frontmatter(skill_path.read_text(encoding="utf-8"))
        errors.extend(fm_errors)

        name = frontmatter.get("name", "")
        description = frontmatter.get("description", "")

        if not name:
            errors.append("SKILL.md: missing frontmatter field 'name'")
        elif not NAME_RE.fullmatch(name) or len(name) > 64:
            errors.append(
                "SKILL.md: 'name' must be lowercase letters/digits with single hyphens "
                "and at most 64 characters"
            )

        if not description:
            errors.append("SKILL.md: missing frontmatter field 'description'")
        elif len(description) > 1024:
            errors.append(
                f"SKILL.md: 'description' is {len(description)} characters; limit is 1024"
            )
        elif len(description) < 40:
            warnings.append("SKILL.md: 'description' is short; add trigger wording")

        print(f"frontmatter: name={name or '(missing)'}")
        print(f"frontmatter: description={len(description)} characters")

    markdown_files = sorted(ROOT.rglob("*.md"))
    if not markdown_files:
        errors.append("no Markdown files found")

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        errors.extend(check_fences(path, text))

    print(f"markdown files checked: {len(markdown_files)}")
    print(f"required files present: {sum((ROOT / rel).is_file() for rel in REQUIRED_FILES)}/{len(REQUIRED_FILES)}")

    for warning in warnings:
        print(f"WARNING: {warning}")

    if errors:
        print("\nValidation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("\nValidation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
