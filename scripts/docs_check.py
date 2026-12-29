#!/usr/bin/env python3
"""Documentation checks shared by every ecosystem repository.

Run by the hub's reusable `docs` workflow in each component, and locally:

    python scripts/docs_check.py [--root DIR] [--forbid REGEX ...] [--max-words N]

Checks every Markdown file tracked by git:

  links     relative links and images must point to an existing file or folder
            (errors); external links and in-page anchors are not checked
  forbid    lines matching a forbidden pattern (errors), for content that must
            never be published, such as links to private agent threads
  internal  host-specific details that belong in the private wg-lux/docs vault:
            home-directory paths and private (RFC 1918) IPv4 addresses
            (--internal warn|error|off; warnings by default during cleanup)
  length    pages longer than --max-words (warnings only)

Code blocks and inline code are ignored, except by the internal check. Findings are printed as GitHub Actions
annotations, so they appear on the pull request diff. Exit status 1 on errors.
"""

from __future__ import annotations

import argparse
import fnmatch
import re
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

# Content that must never be published in any repository.
DEFAULT_FORBID = (r"codex://threads/",)

# Host-specific details: public docs describe procedures generically; host runbooks,
# logs and addresses live in the private wg-lux/docs vault (decided 2026-12-20).
INTERNAL = (
    # Absolute only: "modules/home/roles/" is a repository path. "/home/admin/..." in prose names the pattern.
    r"(?<![\w.~-])/home/[a-z_][a-z0-9_-]*/(?!\.\.\.)",
    r"\b10\.(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){2}\b",
    r"\b172\.(?:1[6-9]|2\d|3[01])(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){2}\b",
    r"\b192\.168(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){2}\b",
)

DEFAULT_EXCLUDE = (
    "node_modules/*",
    "*/node_modules/*",
    "components/*",
    "*/vendor/*",
    ".github/*",
)

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"`+[^`]*`+")
LINK = re.compile(r"!?\[(?:[^\]\[]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
EXTERNAL = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")  # http:, https:, mailto:, ...


@dataclass(frozen=True)
class Finding:
    level: str  # "error" or "warning"
    path: str
    line: int
    message: str

    def annotation(self) -> str:
        return f"::{self.level} file={self.path},line={self.line}::{self.message}"


def tracked_markdown(root: Path, exclude: tuple[str, ...]) -> list[Path]:
    out = subprocess.run(
        ["git", "ls-files", "-z", "--", "*.md"], cwd=root, check=True, capture_output=True, text=True
    ).stdout
    files = [p for p in out.split("\0") if p]
    return [root / p for p in sorted(files) if not any(fnmatch.fnmatch(p, g) for g in exclude)]


def prose_lines(text: str) -> list[tuple[int, str]]:
    """Lines outside fenced code blocks, with inline code removed."""
    lines: list[tuple[int, str]] = []
    fence = ""  # marker of the open fence; it closes only on the same character, at least as long
    for number, line in enumerate(text.splitlines(), start=1):
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if not fence:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not line.strip()[len(marker) :].strip():
                fence = ""
            continue
        if not fence:
            lines.append((number, INLINE_CODE.sub("", line)))
    return lines


def link_target_exists(root: Path, page: Path, target: str) -> bool:
    path = target.split("#", 1)[0].split("?", 1)[0]
    if not path:
        return True  # in-page anchor
    base = root if path.startswith("/") else page.parent
    return (base / unquote(path).lstrip("/")).exists()


def check_page(
    root: Path,
    page: Path,
    forbid: list[re.Pattern[str]],
    max_words: int,
    internal: Sequence[re.Pattern[str]] = (),
    internal_level: str = "warning",
) -> list[Finding]:
    rel = page.relative_to(root).as_posix()
    text = page.read_text(encoding="utf-8", errors="replace")
    findings: list[Finding] = []
    words = 0
    for number, line in prose_lines(text):
        words += len(line.split())
        for match in LINK.finditer(line):
            target = match.group(1)
            if EXTERNAL.match(target) or target.startswith("#"):
                continue
            if not link_target_exists(root, page, target):
                findings.append(Finding("error", rel, number, f"broken relative link: {target}"))
        for pattern in forbid:
            if pattern.search(line):
                findings.append(Finding("error", rel, number, f"forbidden content (matches {pattern.pattern!r})"))
    # Host details count in code blocks too: commands are where they usually appear.
    for number, line in enumerate(text.splitlines(), start=1):
        if any(pattern.search(line) for pattern in internal):
            message = "host-specific detail (home path or private IP); move it to the private docs vault"
            findings.append(Finding(internal_level, rel, number, message))
    if max_words and words > max_words:
        findings.append(
            Finding("warning", rel, 1, f"{words} words; consider splitting pages longer than {max_words} words")
        )
    return findings


def run(
    root: Path, forbid: list[str], max_words: int, exclude: tuple[str, ...], internal: str = "warn"
) -> list[Finding]:
    patterns = [re.compile(p) for p in forbid]
    internal_patterns = [] if internal == "off" else [re.compile(p) for p in INTERNAL]
    level = "error" if internal == "error" else "warning"
    findings: list[Finding] = []
    for page in tracked_markdown(root, exclude):
        findings.extend(check_page(root, page, patterns, max_words, internal_patterns, level))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--forbid", action="append", default=[], help="extra forbidden regex (repeatable)")
    parser.add_argument("--max-words", type=int, default=2500, help="warn above this many words; 0 disables")
    parser.add_argument("--exclude", action="append", default=[], help="extra glob of files to skip (repeatable)")
    parser.add_argument(
        "--internal", choices=("warn", "error", "off"), default="warn", help="how to report host-specific details"
    )
    args = parser.parse_args(argv)

    root = args.root.resolve()
    findings = run(
        root, [*DEFAULT_FORBID, *args.forbid], args.max_words, (*DEFAULT_EXCLUDE, *args.exclude), args.internal
    )
    for f in findings:
        print(f.annotation())
    errors = sum(f.level == "error" for f in findings)
    warnings = len(findings) - errors
    print(f"docs check: {errors} error(s), {warnings} warning(s)", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
