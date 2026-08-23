#!/usr/bin/env python3
"""Verify an OKF / LLM-Wiki knowledge base built from setup/SETUP.md.

Usage:
    python3 setup/verify.py [KNOWLEDGE_DIR] [VAULT]

Defaults: KNOWLEDGE_DIR=04-knowledge, VAULT=wiki. Exit 0 = pass, 1 = problems found.
Standard library only. Run from the repo root.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


def frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            return parts[1]
    return ""


def main() -> int:
    kdir = Path(sys.argv[1] if len(sys.argv) > 1 else "04-knowledge")
    vault_name = sys.argv[2] if len(sys.argv) > 2 else "wiki"
    vault = kdir / vault_name
    problems: list[str] = []

    # 1. Required structure
    required = [
        kdir / "CLAUDE.md", kdir / "README.md",
        kdir / "raw" / ".gitignore", kdir / "raw" / "README.md",
        kdir / "schema" / "SCHEMA.md", kdir / "schema" / "frontmatter.md",
        kdir / "schema" / "page-template.md", kdir / "schema" / "bundle-template.md",
        vault / "index.md", vault / "log.md", vault / "overview.md",
        vault / ".gitignore", vault / "sources" / "README.md",
        kdir / "_lint" / "README.md",
    ]
    for p in required:
        if not p.exists():
            problems.append(f"missing: {p}")

    md_files = list(kdir.rglob("*.md")) if kdir.exists() else []

    # 2. No leftover template placeholders
    for f in md_files + [p for p in (vault / ".gitignore", kdir / "raw" / ".gitignore") if p.exists()]:
        if "{{" in f.read_text():
            problems.append(f"unsubstituted placeholder in: {f}")

    # 3. Obsidian link resolution within the vault (filename OR alias)
    targets: set[str] = set()
    vault_md = list(vault.rglob("*.md")) if vault.exists() else []
    for f in vault_md:
        targets.add(f.stem)
        m = re.search(r"aliases:\s*\[([^\]]*)\]", frontmatter(f.read_text()))
        if m:
            targets.update(a.strip() for a in m.group(1).split(",") if a.strip())
    for f in vault_md:
        body = re.sub(r"`[^`]*`", "", f.read_text())  # ignore inline-code examples
        for link in re.findall(r"\[\[([^\]]+)\]\]", body):
            base = link.split("|")[0].split("#")[0].strip()
            if base and base not in targets:
                problems.append(f"broken [[{base}]] in {f.name}")

    # 4. Bundle entries match files on disk
    for idx in vault.rglob("index.md") if vault.exists() else []:
        t = idx.read_text()
        if "entries:" not in t:
            continue
        block = t.split("entries:")[1].split("---")[0]
        entries = re.findall(r"^\s*-\s+(\S+\.md)\s*$", block, re.M)
        for e in entries:
            if not (idx.parent / e).exists():
                problems.append(f"{idx.parent.name}/index.md lists missing entry: {e}")

    # 5. Dated pages carry aliases (filename != id)
    for f in vault_md:
        fm = frontmatter(f.read_text())
        idm = re.search(r"^id:\s*(\S+)\s*$", fm, re.M)
        if idm and idm.group(1) != f.stem and "aliases:" not in fm:
            problems.append(f"dated page needs aliases: {f.name} (id={idm.group(1)})")

    # 6. Bundle indexes carry an alias (every bundle index is named index.md, so [[bundle-slug]]
    #    can only resolve through aliases:)
    for idx in vault.rglob("index.md") if vault.exists() else []:
        if idx.parent == vault or idx.parent.name == "sources":
            continue  # the master catalog is not a bundle; nothing links to it by slug
        slug = idx.parent.name
        m = re.search(r"aliases:\s*\[([^\]]*)\]", frontmatter(idx.read_text()))
        aliases = {a.strip() for a in m.group(1).split(",")} if m else set()
        if slug not in aliases:
            problems.append(f"bundle {slug}/index.md needs aliases: [{slug}] "
                            f"(otherwise [[{slug}]] cannot resolve)")

    # 7. raw/ contents git-ignored (best-effort; requires git)
    probe = kdir / "raw" / "web" / ".verify-probe.md"
    try:
        probe.parent.mkdir(parents=True, exist_ok=True)
        probe.write_text("probe\n")
        r = subprocess.run(["git", "check-ignore", str(probe)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            problems.append("raw/ material is NOT git-ignored (check raw/.gitignore)")
    except Exception:
        pass
    finally:
        if probe.exists():
            probe.unlink()

    print(f"Verify — knowledge dir: {kdir}  vault: {vault_name}\n")
    if problems:
        for p in problems:
            print(f"  PROBLEM: {p}")
        print(f"\nRESULT: {len(problems)} problem(s). FAIL.")
        return 1
    print(f"Checked {len(md_files)} markdown file(s), {len(targets)} link target(s).")
    print("RESULT: PASS — structure, links, bundles, aliases, and raw/ ignore all valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
