#!/usr/bin/env python3
"""Update README problem entries with links to matching solution files."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import unicodedata
from urllib.parse import quote

README = Path("README.md")
IGNORED_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules"}

PLATFORM_DIRS = {
    "leetcode": "leetcode",
    "codeforces": "codeforces",
    "boj": "boj",
    "sw expert academy": "swexpertacademy",
    "swea": "swexpertacademy",
}

LANGUAGE_EXTENSIONS = {
    "Python": {".py"},
    "Swift": {".swift"},
    "C++": {".cpp", ".cc", ".cxx"},
    "C": {".c"},
    "TypeScript": {".ts"},
    "SQL": {".sql"},
}

LANGUAGE_ALIASES = {
    **{lang.lower(): lang for lang in LANGUAGE_EXTENSIONS},
    "mysql": "SQL",
}

ENTRY_RE = re.compile(r"^(\s*- )(.+)$")
PROBLEM_RE = re.compile(
    r"(?i)\b(LeetCode|Codeforces|BOJ|SW Expert Academy|SWEA)\s*(\d+[A-Za-z]?)"
)
PROGRAMMERS_RE = re.compile(r"^Programmers\s*:?\s*(.+)$", re.IGNORECASE)
LINK_LABEL_RE = re.compile(r"\[([^\]]+)\]\((?:\./)?[^)]*\)")


def collect_solution_files(root: Path = Path(".")) -> list[Path]:
    return [
        path
        for path in root.rglob("*")
        if path.is_file() and not any(part in IGNORED_DIRS for part in path.parts)
    ]


def normalize_title(title: str) -> str:
    normalized = unicodedata.normalize("NFKC", title).lower()
    return "".join(ch for ch in normalized if ch.isalnum())


def normalize_languages(raw: str) -> list[str]:
    cleaned = raw.replace("▲", "").replace("/", ",")
    result: list[str] = []
    for token in cleaned.split(","):
        canonical = LANGUAGE_ALIASES.get(token.strip().lower())
        if canonical and canonical not in result:
            result.append(canonical)
    return result


def parse_entry(entry: str) -> tuple[str, list[str]] | None:
    """Parse either a linked entry ('Title — [Lang](url)') or plain ('Title - Lang')."""
    if " — " in entry:
        title, links = entry.split(" — ", 1)
        labels = LINK_LABEL_RE.findall(links)
        languages = normalize_languages(", ".join(labels))
        return (title, languages) if languages else None

    if " - " not in entry:
        return None

    title, lang_part = entry.rsplit(" - ", 1)
    # Collapse duplicated suffixes like "Programmers Foo - Swift - Swift"
    while " - " in title and normalize_languages(title.rsplit(" - ", 1)[1]):
        prev_title, prev_lang = title.rsplit(" - ", 1)
        if normalize_languages(prev_lang) == normalize_languages(lang_part):
            title = prev_title
        else:
            break

    languages = normalize_languages(lang_part)
    return (title, languages) if languages else None


def find_matches(files: list[Path], title: str, language: str) -> list[Path]:
    extensions = LANGUAGE_EXTENSIONS.get(language, set())
    if not extensions:
        return []

    problem = PROBLEM_RE.search(title)
    if problem:
        platform, number = problem.groups()
        platform_dir = PLATFORM_DIRS[platform.lower()]
        number_re = re.compile(
            rf"(?i)(?<!\d)(?:leetcode|codeforces|boj|swea)?[_-]?{re.escape(number)}(?=\D|$)"
        )
        return sorted(
            path
            for path in files
            if platform_dir in (part.lower() for part in path.parts)
            and path.suffix.lower() in extensions
            and number_re.search(path.stem)
        )

    programmers = PROGRAMMERS_RE.match(title)
    if programmers:
        target = normalize_title(programmers.group(1))
        candidates = sorted(
            path
            for path in files
            if "programmers" in (part.lower() for part in path.parts)
            and path.suffix.lower() in extensions
        )
        exact = [path for path in candidates if normalize_title(path.stem) == target]
        if exact:
            return exact
        return [path for path in candidates if target in normalize_title(path.stem)]

    return []


def link_entry(entry: str, files: list[Path]) -> str:
    parsed = parse_entry(entry)
    if not parsed:
        return entry

    title, languages = parsed
    links: list[str] = []
    for language in languages:
        for path in find_matches(files, title, language):
            target = quote(path.as_posix(), safe="/._-+")
            links.append(f"[{language}](./{target})")

    return f"{title} — {', '.join(links)}" if links else entry


def update_readme(readme_path: Path = README, dry_run: bool = False) -> int:
    text = readme_path.read_text(encoding="utf-8")
    files = collect_solution_files()

    updated_lines: list[str] = []
    changed = 0

    for line in text.splitlines(keepends=True):
        raw = line.rstrip("\n")
        match = ENTRY_RE.match(raw)
        if not match:
            updated_lines.append(line)
            continue

        new_raw = match.group(1) + link_entry(match.group(2), files)
        if new_raw != raw:
            changed += 1
            if dry_run:
                print(f"- {raw}\n+ {new_raw}")
        newline = "\n" if line.endswith("\n") else ""
        updated_lines.append(new_raw + newline)

    result = "".join(updated_lines)
    if not result.endswith("\n"):
        result += "\n"

    if not dry_run and result != text:
        readme_path.write_text(result, encoding="utf-8")

    return changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dry-run", action="store_true", help="Preview changes without modifying README.md"
    )
    args = parser.parse_args()

    changed = update_readme(dry_run=args.dry_run)
    action = "Would update" if args.dry_run else "Updated"
    print(f"{action} {changed} entr{'y' if changed == 1 else 'ies'}.")


if __name__ == "__main__":
    main()
