#!/usr/bin/env python3
"""Template-drift check for the built knowledge base.

The files under `04-knowledge/` are built from `setup/templates/` by substituting the setup
placeholders. Hand-editing a built file is allowed — instances add their own detail — but a built
file must never *lose* content its template carries. That is how the bundle-aliases rule and the
"missing aliases" lint item disappeared from the built wiki while their templates still had them.

This check substitutes each template and compares it with its built counterpart:

1. **Frontmatter keys** — every key in the template's frontmatter must exist in the built file's.
2. **Dropped content** — a run of consecutive template words absent from the built file (default 3+)
   is reported as lost content.

Insertions and reflowed line wrapping are ignored, so instance-specific additions pass. Rewording
that drops several template words in a row is reported; either restore the wording or update the
template so both agree.

Usage:
    python3 tests/drift/test_template_drift.py [--root DIR] [--knowledge-dir DIR] [--vault NAME]
                                               [--min-run N]

Exit 0 = no drift, 1 = content lost, 2 = usage error. Standard library only.
"""
from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

# template (under setup/templates/) -> built file (under the knowledge dir), as built by
# setup/LLMWIKI.md. {VAULT} is filled in from the detected vault name.
MAPPING = [
    ("raw-gitignore", "raw/.gitignore"),
    ("raw-README.md", "raw/README.md"),
    ("schema-SCHEMA.md", "schema/SCHEMA.md"),
    ("schema-frontmatter.md", "schema/frontmatter.md"),
    ("schema-page-template.md", "schema/page-template.md"),
    ("schema-bundle-template.md", "schema/bundle-template.md"),
    ("vault-gitignore", "{VAULT}/.gitignore"),
    ("vault-index.md", "{VAULT}/index.md"),
    ("vault-log.md", "{VAULT}/log.md"),
    ("vault-overview.md", "{VAULT}/overview.md"),
    ("sources-README.md", "{VAULT}/sources/README.md"),
    ("lint-README.md", "_lint/README.md"),
    ("knowledge-CLAUDE.md", "CLAUDE.md"),
    ("knowledge-README.md", "README.md"),
]

PLACEHOLDER_RE = re.compile(r"<[^<>\n]{1,60}>")          # <topic>, <YYYY-MM-DD>, <one line>
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
WORD_RE = re.compile(r"[a-z0-9][a-z0-9_.'/-]*")


def detect_vault(kdir: Path) -> str:
    """The vault is the folder under the knowledge dir holding index.md, log.md, and overview.md."""
    if kdir.is_dir():
        for child in sorted(kdir.iterdir()):
            if child.is_dir() and all((child / f).exists()
                                      for f in ("index.md", "log.md", "overview.md")):
                return child.name
    return "wiki"


def substitute(text: str, kdir: str, vault: str) -> str:
    return text.replace("{{KNOWLEDGE_DIR}}", kdir).replace("{{VAULT}}", vault)


def frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            return parts[1]
    return ""


def frontmatter_keys(text: str) -> list[str]:
    return re.findall(r"^([A-Za-z_][A-Za-z0-9_-]*):", frontmatter(text), re.M)


def words(text: str) -> list[str]:
    """Normalise to a word stream: placeholders and dates dropped, punctuation and wrapping ignored."""
    text = PLACEHOLDER_RE.sub(" ", text)
    text = DATE_RE.sub(" ", text)
    return WORD_RE.findall(text.lower())


def lost_runs(template: str, built: str, min_run: int) -> list[str]:
    """Runs of >= min_run consecutive template words with no counterpart in the built file."""
    a, b = words(template), words(built)
    findings = []
    for tag, i1, i2, _j1, _j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ("delete", "replace") and (i2 - i1) >= min_run:
            findings.append(" ".join(a[i1:i2]))
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description="Detect content lost from built knowledge-base files.")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--knowledge-dir", default="04-knowledge")
    ap.add_argument("--vault", default=None, help="Vault folder name (auto-detected by default).")
    ap.add_argument("--min-run", type=int, default=3,
                    help="Consecutive lost template words that count as dropped content.")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not root.exists():
        print(f"error: root not found: {root}", file=sys.stderr)
        return 2
    kdir = root / args.knowledge_dir
    vault = args.vault or detect_vault(kdir)

    print(f"Template-drift check — knowledge dir: {args.knowledge_dir}  vault: {vault}\n")

    problems: list[str] = []
    checked = 0
    for tpl_name, built_rel in MAPPING:
        tpl = root / "setup" / "templates" / tpl_name
        built = kdir / built_rel.format(VAULT=vault)
        if not tpl.exists():
            problems.append(f"missing template: {tpl.relative_to(root)}")
            continue
        if not built.exists():
            problems.append(f"missing built file: {built.relative_to(root)} (from {tpl_name})")
            continue
        checked += 1
        tpl_text = substitute(tpl.read_text(encoding="utf-8"), args.knowledge_dir, vault)
        built_text = built.read_text(encoding="utf-8")

        for key in frontmatter_keys(tpl_text):
            if key not in frontmatter_keys(built_text):
                problems.append(f"{built.relative_to(root)}: frontmatter key dropped: `{key}:` "
                                f"(present in {tpl_name})")
        for run in lost_runs(tpl_text, built_text, args.min_run):
            problems.append(f"{built.relative_to(root)}: content dropped from {tpl_name}: \"{run}\"")

    if problems:
        for p in problems:
            print(f"  DRIFT: {p}")
        print(f"\nRESULT: {len(problems)} drift finding(s). FAIL — the built file lost content its "
              f"template carries. Restore it, or update the template if the built wording is the "
              f"one you want.")
        return 1
    print(f"Compared {checked} template/built pair(s).")
    print("RESULT: no drift. PASS — every built file still carries its template's content.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
