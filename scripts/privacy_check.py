#!/usr/bin/env python3
"""Privacy scanner for the Anonymous AI Work OS.

Scans the *anonymous surface* (instruction, config, and reusable files) for content that must
never appear there: emails, phone numbers, token-like strings, absolute home paths, protected
names/terms, and private URLs.

The `01-context/` folder is the personal zone — it is *expected* to contain personal data, so it
is never scanned as part of the anonymous surface, and pointing the scanner at it yields a warning
rather than a "clean" result.

Usage:
    python3 scripts/privacy_check.py [--root DIR] [--quiet] [paths ...]

Exit code 0 = clean, 1 = findings, 2 = usage/other error. Standard library only; runs on macOS,
Linux, and Windows.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

# Anonymous surface that must stay clean (relative to root).
SCAN_TARGETS = [
    "CLAUDE.md",
    "README.md",
    "AGENTS.md",
    ".claude",
    "07-agents",
    "08-workflows",
    "05-templates",
    "06-decisions",
    "setup",
    "tests",
    # The knowledge base's shareable layers. `04-knowledge/raw/` is deliberately excluded: it is
    # documented as the non-anonymous layer and is git-ignored, so scanning it is guaranteed noise.
    "04-knowledge/WorkOSWiki",
    "04-knowledge/schema",
]

# Personal-data zone — allowed to contain identifiers; never scanned as "must be clean".
PRIVATE_PREFIXES = ["01-context"]

# Files/dirs to skip entirely. `.obsidian`/`.trash` are Obsidian's per-machine vault config: they
# sit inside the wiki folder but are git-ignored, are not knowledge, and their JSON trips the
# numeric heuristics.
SKIP_NAMES = {".git", ".DS_Store", "__pycache__", ".cache", "tmp", "node_modules",
              ".obsidian", ".trash"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".py", ".sh", ".toml", ".cfg", ""}

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
# Phone: international or grouped digits (avoid matching plain dates/short numbers).
PHONE_RE = re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)")
TOKEN_RES = [
    re.compile(r"\bsk-[A-Za-z0-9]{16,}\b"),           # OpenAI-style secret
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),               # AWS access key id
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),     # GitHub token
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),   # Slack token
    re.compile(r"\b[A-Za-z0-9_\-]{32,}\.[A-Za-z0-9_\-]{6,}\b"),  # long dotted secret/JWT-ish
]
HOME_PATH_RE = re.compile(r"/(?:Users|home)/[^/\s\"')]+")
# Private URL heuristics: localhost and private IP ranges.
PRIVATE_URL_RE = re.compile(
    r"https?://(?:localhost|127\.0\.0\.1|10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\S*"
)


def load_protected_terms(root: Path) -> list[str]:
    """Load protected terms from the personal-zone config, if present."""
    for candidate in ("01-context/protected-terms.txt", "01-context/private/protected-terms.txt"):
        path = root / candidate
        if path.exists():
            terms = []
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    terms.append(line)
            return terms
    return []


def iter_files(root: Path, targets: list[str]):
    for target in targets:
        base = root / target
        if not base.exists():
            continue
        if base.is_file():
            yield base
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in SKIP_NAMES]
            for name in filenames:
                if name in SKIP_NAMES:
                    continue
                p = Path(dirpath) / name
                if p.suffix.lower() in TEXT_SUFFIXES:
                    yield p


def rel(root: Path, p: Path) -> str:
    try:
        return str(p.relative_to(root))
    except ValueError:
        return str(p)


def scan_file(root: Path, path: Path, protected: list[str]) -> list[tuple[int, str, str]]:
    findings: list[tuple[int, str, str]] = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:  # pragma: no cover
        return [(0, "read-error", str(exc))]

    protected_res = [
        (t, re.compile(r"(?<!\w)" + re.escape(t) + r"(?!\w)", re.IGNORECASE)) for t in protected
    ]

    for lineno, line in enumerate(text.splitlines(), start=1):
        for m in EMAIL_RE.finditer(line):
            findings.append((lineno, "email", m.group(0)))
        for rgx in TOKEN_RES:
            for m in rgx.finditer(line):
                findings.append((lineno, "token-like", m.group(0)[:12] + "…"))
        for m in HOME_PATH_RE.finditer(line):
            findings.append((lineno, "home-path", m.group(0)))
        for m in PRIVATE_URL_RE.finditer(line):
            findings.append((lineno, "private-url", m.group(0)))
        # Phone last (noisiest); require enough digits to avoid matching dates.
        for m in PHONE_RE.finditer(line):
            digits = re.sub(r"\D", "", m.group(0))
            if len(digits) >= 9:
                findings.append((lineno, "phone", m.group(0).strip()))
        for term, rgx in protected_res:
            if rgx.search(line):
                findings.append((lineno, "protected-term", term))
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description="Privacy scanner for the Anonymous AI Work OS.")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent),
                    help="Work OS root (default: parent of scripts/).")
    ap.add_argument("--quiet", action="store_true", help="Only print findings and the verdict.")
    ap.add_argument("paths", nargs="*", help="Optional explicit paths to scan instead of defaults.")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not root.exists():
        print(f"error: root not found: {root}", file=sys.stderr)
        return 2

    # Guard: refuse to scan the personal zone as if it were the anonymous surface.
    for pth in (args.paths or []):
        norm = str(Path(pth)).replace("\\", "/")
        if any(pp in norm for pp in PRIVATE_PREFIXES):
            print("WARNING: 01-context/ is the personal zone by design.")
            print("It is expected to hold personal data and is never scanned as the anonymous surface.")
            return 1

    targets = args.paths if args.paths else SCAN_TARGETS
    protected = load_protected_terms(root)

    if not args.quiet:
        print(f"Privacy scan — root: {root}")
        print(f"Protected terms loaded: {len(protected)}"
              + ("" if protected else " (none configured in 01-context/protected-terms.txt)"))
        print(f"Targets: {', '.join(targets)}\n")

    total = 0
    scanned = 0
    for path in iter_files(root, targets):
        # Never scan the personal zone as if it should be clean.
        r = rel(root, path).replace("\\", "/")
        if any(r.startswith(pp) for pp in PRIVATE_PREFIXES):
            continue
        scanned += 1
        for lineno, kind, snippet in scan_file(root, path, protected):
            total += 1
            print(f"  {r}:{lineno}: [{kind}] {snippet}")

    print()
    print(f"Scanned {scanned} file(s).")
    if total:
        print(f"RESULT: {total} finding(s). FAIL — remove personal/sensitive data from the "
              f"anonymous surface (keep it under 01-context/).")
        return 1
    print("RESULT: clean. PASS — no personal or sensitive data found in the anonymous surface.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
