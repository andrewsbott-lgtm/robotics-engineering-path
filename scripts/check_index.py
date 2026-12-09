#!/usr/bin/env python3
"""Check that the robotics path in README.md stays internally consistent.

Run from the repository root:

    python3 scripts/check_index.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HEADING = re.compile(
    r"^### (?P<num>\d+)\. \[(?P<title>[^\]]+)\]\((?P<url>https://github\.com/[^)\s]+)\)\s*$"
)
BOTTOM = re.compile(r"^(?P<num>\d+)\. (?P<url>https://github\.com/\S+)\s*$")
STAGE = re.compile(
    r"^\| (?P<name>[^|]+?) \| (?P<start>\d+)[–-](?P<end>\d+) \| (?P<outcome>[^|]+) \|\s*$"
)
H2 = re.compile(r"^## (?P<title>.+?)\s*$")

COURSE_URL = "https://movez.substack.com/p/how-to-become-a-robotics-engineer"
COURSE_LINK = re.compile(r"\[6-month course\]\(([^)]+)\)")
WOKWI_URL = "https://wokwi.com/projects/new/arduino-uno"
ARDUINO_DOWNLOAD = "https://www.arduino.cc/en/software"
BREW_CASK = "brew install --cask arduino-ide"


def check_text(text: str) -> list[str]:
    """Return human-readable problems. An empty list means the index is consistent."""
    lines = text.splitlines()
    errors: list[str] = []

    headings: list[tuple[int, str, str]] = []
    for line in lines:
        match = HEADING.match(line)
        if match:
            headings.append((int(match.group("num")), match.group("title"), match.group("url")))

    if [num for num, _, _ in headings] != list(range(1, 21)):
        errors.append(
            "Project headings should be numbered 01 through 20 with no gaps. "
            f"Found: {[num for num, _, _ in headings]}"
        )

    urls = [url for _, _, url in headings]
    if len(urls) != len(set(urls)):
        errors.append("Two project headings point at the same GitHub repository.")

    bottom: list[tuple[int, str]] = []
    in_bottom = False
    for line in lines:
        if line.strip() == "## All 20 links":
            in_bottom = True
            continue
        if in_bottom and line.startswith("## "):
            break
        if in_bottom:
            match = BOTTOM.match(line)
            if match:
                bottom.append((int(match.group("num")), match.group("url")))

    if [num for num, _ in bottom] != list(range(1, 21)):
        errors.append(
            "The list under 'All 20 links' should be numbered 1 through 20. "
            f"Found: {[num for num, _ in bottom]}"
        )
    elif [url for _, url in bottom] != urls:
        errors.append(
            "The list under 'All 20 links' does not match the links in the project headings."
        )

    stages: list[tuple[str, int, int]] = []
    for line in lines:
        match = STAGE.match(line)
        if match:
            stages.append((match.group("name").strip(), int(match.group("start")), int(match.group("end"))))

    covered: list[int] = []
    for name, start, end in stages:
        if end < start:
            errors.append(f"Stage '{name}' ends before it starts ({start}–{end}).")
            continue
        covered.extend(range(start, end + 1))
    if covered != list(range(1, 21)):
        errors.append(
            "Stage ranges should cover projects 1 through 20 exactly once. "
            f"Covered: {covered}"
        )

    sections: list[tuple[str, list[int]]] = []
    current_title: str | None = None
    current_nums: list[int] = []
    for line in lines:
        h2 = H2.match(line)
        if h2:
            if current_title is not None:
                sections.append((current_title, current_nums))
            current_title = h2.group("title").strip()
            current_nums = []
            continue
        heading = HEADING.match(line)
        if heading and current_title is not None:
            current_nums.append(int(heading.group("num")))
    if current_title is not None:
        sections.append((current_title, current_nums))

    project_sections = [(title, nums) for title, nums in sections if nums]
    if len(project_sections) != len(stages):
        errors.append(
            f"Found {len(stages)} stage rows and {len(project_sections)} sections that contain projects."
        )
    else:
        for (stage_name, start, end), (title, nums) in zip(stages, project_sections):
            expected = list(range(start, end + 1))
            if title != stage_name:
                errors.append(
                    f"Section heading '{title}' does not match stage name '{stage_name}'."
                )
            if nums != expected:
                errors.append(
                    f"Section '{title}' has projects {nums}; stage '{stage_name}' says {start}–{end}."
                )

    course_links = COURSE_LINK.findall(text)
    if course_links != [COURSE_URL]:
        errors.append(
            "The words '6-month course' should link to the Substack article: " + COURSE_URL
        )

    errors.extend(_section_notes(lines))
    return errors


def _section_between(lines: list[str], start_heading: str, end_heading: str) -> str:
    collecting = False
    chunk: list[str] = []
    for line in lines:
        if line.startswith(start_heading):
            collecting = True
            chunk.append(line)
            continue
        if collecting and line.startswith(end_heading):
            break
        if collecting:
            chunk.append(line)
    return "\n".join(chunk)


def _section_notes(lines: list[str]) -> list[str]:
    errors: list[str] = []
    first_hour = _section_between(lines, "## First hour on a Mac", "## ")
    if not first_hour.startswith("## First hour on a Mac"):
        errors.append("Missing the 'First hour on a Mac' section.")
    else:
        for needle in (ARDUINO_DOWNLOAD, BREW_CASK, WOKWI_URL):
            if needle not in first_hour:
                errors.append(f"First hour section is missing {needle!r}.")

    project_10 = _section_between(lines, "### 10. ", "### 11. ")
    if "SO-101" not in project_10 or "deprecated" not in project_10.lower():
        errors.append(
            "Project 10 should say that the SO-100 docs are deprecated and that the arm to build is the SO-101."
        )
    return errors


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    path = Path(args[0]) if args else Path("README.md")
    if not path.is_file():
        print(f"Could not read {path}", file=sys.stderr)
        return 1
    errors = check_text(path.read_text(encoding="utf-8"))
    if errors:
        print(f"{path} has {len(errors)} problem(s):")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"{path}: 20 projects, stage ranges, and both link lists agree.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
