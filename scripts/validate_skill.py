#!/usr/bin/env python3
"""Validate the muse-video-prompt skill package.

Checks:
- required files exist
- SKILL.md has valid frontmatter and a valid name / description
- VERSION is valid SemVer and matches CHANGELOG.md
- required chapters and local references exist
- README does not contain unresolved placeholders
- Markdown code fences are balanced in every Markdown file
- scripts/prompt_lint.py passes its built-in self-test
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "VERSION",
    "references/templates.md",
    "references/iteration.md",
    "references/continuity-ledger.md",
    "references/qa-rubric.md",
    "scripts/validate_skill.py",
    "scripts/prompt_lint.py",
]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
LOCAL_REF_RE = re.compile(r"(?:references/[A-Za-z0-9._-]+\.md|scripts/[A-Za-z0-9._-]+\.py)")
PLACEHOLDER_RE = re.compile(r"<\s*[^<>\n]{1,80}\s*>|YOUR_[A-Z_]{2,}")
REQUIRED_SKILL_SECTIONS = [
    "## 交付原则",
    "## 快速路由",
    "## 工作流",
    "#### 图生视频（I2V）",
    "#### 首尾帧过渡",
    "#### 多镜头",
    "### 6. 自检清单",
    "### 7. 输出格式",
    "### 8. 改稿协议",
]
REQUIRED_SKILL_TERMS = [
    "prompt_lint.py",
    "continuity-ledger.md",
    "qa-rubric.md",
    "首尾帧",
    "连续性账本",
]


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


def check_version(errors: list[str], warnings: list[str]) -> str:
    version_path = ROOT / "VERSION"
    if not version_path.is_file():
        return ""
    version = version_path.read_text(encoding="utf-8").strip()
    if not VERSION_RE.fullmatch(version):
        errors.append(f"VERSION: '{version}' is not valid SemVer (expected MAJOR.MINOR.PATCH)")
        return version

    changelog_path = ROOT / "CHANGELOG.md"
    if changelog_path.is_file():
        changelog = changelog_path.read_text(encoding="utf-8")
        if f"## [{version}]" not in changelog:
            errors.append(f"CHANGELOG.md: missing '## [{version}]' entry for VERSION")

    readme_path = ROOT / "README.md"
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        if f"version-{version}" not in readme and f"v{version}" not in readme:
            warnings.append(f"README.md: version {version} is not mentioned")

    print(f"version: {version}")
    return version


def check_skill_structure(skill_text: str, errors: list[str]) -> None:
    for heading in REQUIRED_SKILL_SECTIONS:
        if heading not in skill_text:
            errors.append(f"SKILL.md: missing required section '{heading}'")
    for term in REQUIRED_SKILL_TERMS:
        if term not in skill_text:
            errors.append(f"SKILL.md: missing required reference or concept '{term}'")

    for match in sorted(set(LOCAL_REF_RE.findall(skill_text))):
        if not (ROOT / match).is_file():
            errors.append(f"SKILL.md: local reference does not exist: {match}")

    templates_path = ROOT / "references" / "templates.md"
    if templates_path.is_file():
        templates = templates_path.read_text(encoding="utf-8")
        for number in range(1, 11):
            if f"## {number}." not in templates:
                errors.append(f"references/templates.md: missing numbered template section {number}")


def check_readme_placeholders(readme_text: str, errors: list[str]) -> None:
    if PLACEHOLDER_RE.search(readme_text):
        errors.append("README.md: unresolved placeholder or template token found")


def check_prompt_lint(errors: list[str]) -> None:
    lint_path = ROOT / "scripts" / "prompt_lint.py"
    if not lint_path.is_file():
        return
    try:
        result = subprocess.run(
            [sys.executable, str(lint_path), "--self-test"],
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        errors.append(f"scripts/prompt_lint.py self-test could not run: {exc}")
        return
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip().splitlines()
        first = detail[0] if detail else f"exit code {result.returncode}"
        errors.append(f"scripts/prompt_lint.py self-test failed: {first}")
    else:
        print("prompt_lint self-test: passed")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")

    version = check_version(errors, warnings)

    skill_path = ROOT / "SKILL.md"
    if skill_path.is_file():
        skill_text = skill_path.read_text(encoding="utf-8")
        frontmatter, fm_errors = parse_frontmatter(skill_text)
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
        check_skill_structure(skill_text, errors)

    readme_path = ROOT / "README.md"
    if readme_path.is_file():
        check_readme_placeholders(readme_path.read_text(encoding="utf-8"), errors)

    markdown_files = sorted(ROOT.rglob("*.md"))
    if not markdown_files:
        errors.append("no Markdown files found")

    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        errors.extend(check_fences(path, text))

    check_prompt_lint(errors)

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
