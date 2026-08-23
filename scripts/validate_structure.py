#!/usr/bin/env python3
"""Structure validator for the Anonymous AI Work OS.

Asserts that the expected folder tree, README files, and key instruction files exist.

Usage:
    python3 scripts/validate_structure.py [--root DIR]

Exit code 0 = valid, 1 = missing items, 2 = usage error. Standard library only; runs on macOS,
Linux, and Windows.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REQUIRED_DIRS = [
    "00-inbox",
    "01-context", "01-context/examples",
    "02-areas",
    "03-projects", "03-projects/active", "03-projects/waiting", "03-projects/archive",
    "04-knowledge",
    "05-templates", "05-templates/plans",
    "06-decisions",
    "07-agents",
    "07-agents/research-analyst", "07-agents/knowledge-librarian",
    "07-agents/planner", "07-agents/quality-reviewer",
    "08-workflows",
    "08-workflows/capture-and-classify", "08-workflows/meeting-to-actions",
    "08-workflows/research-to-brief", "08-workflows/weekly-review",
    "09-outputs", "09-outputs/drafts", "09-outputs/final",
    "10-archive",
    ".claude", ".claude/agents", ".claude/commands", ".claude/skills",
    "scripts", "setup", "tests",
]

REQUIRED_FILES = [
    "CLAUDE.md",
    "README.md",
    "AGENTS.md",
    "LICENSE",
    ".gitignore",
    ".claude/settings.json",
    "01-context/README.md",
    "01-context/profile.example.md",
    "01-context/roles.example.md",
    "01-context/priorities.example.md",
    "01-context/preferences.example.md",
    "01-context/terminology.example.md",
    "01-context/projects.example.md",
    "01-context/lessons.example.md",
    "01-context/protected-terms.example.txt",
    "07-agents/README.md",
    "07-agents/agent-template.md",
    "08-workflows/README.md",
    "scripts/privacy_check.py",
    "scripts/validate_structure.py",
    "setup/SETUP.md",
    "setup/LLMWIKI.md",
    "setup/custom-instructions.md",
    "tests/README.md",
    "tests/run_tests.py",
]

# README expected in each top-level numbered folder.
README_DIRS = [
    "00-inbox", "01-context", "02-areas", "03-projects", "04-knowledge",
    "05-templates", "06-decisions", "07-agents", "08-workflows", "09-outputs", "10-archive",
]

# Each canonical agent must carry these files, and have a Claude adapter.
AGENTS = ["research-analyst", "knowledge-librarian", "planner", "quality-reviewer"]
AGENT_FILES = ["agent.md", "inputs.md", "outputs.md", "policy.md"]

# Each workflow must carry these files.
WORKFLOWS = ["capture-and-classify", "meeting-to-actions", "research-to-brief", "weekly-review"]
WORKFLOW_FILES = ["workflow.md", "inputs.md", "outputs.md", "approval-policy.md", "schema.json"]

# Each skill must have a SKILL.md.
SKILLS = ["capture-and-classify", "research-synthesis", "meeting-to-actions",
          "planning", "decision-record", "weekly-review"]


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate the Work OS structure.")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = ap.parse_args()
    root = Path(args.root).resolve()
    if not root.exists():
        print(f"error: root not found: {root}", file=sys.stderr)
        return 2

    missing: list[str] = []

    for d in REQUIRED_DIRS:
        if not (root / d).is_dir():
            missing.append(f"dir  {d}")
    for f in REQUIRED_FILES:
        if not (root / f).is_file():
            missing.append(f"file {f}")
    for d in README_DIRS:
        if not (root / d / "README.md").is_file():
            missing.append(f"file {d}/README.md")
    for a in AGENTS:
        for f in AGENT_FILES:
            if not (root / "07-agents" / a / f).is_file():
                missing.append(f"file 07-agents/{a}/{f}")
        if not (root / ".claude" / "agents" / f"{a}.md").is_file():
            missing.append(f"file .claude/agents/{a}.md")
    for w in WORKFLOWS:
        for f in WORKFLOW_FILES:
            if not (root / "08-workflows" / w / f).is_file():
                missing.append(f"file 08-workflows/{w}/{f}")
    for s in SKILLS:
        if not (root / ".claude" / "skills" / s / "SKILL.md").is_file():
            missing.append(f"file .claude/skills/{s}/SKILL.md")

    print(f"Structure validation — root: {root}\n")
    if missing:
        for m in missing:
            print(f"  MISSING: {m}")
        print(f"\nRESULT: {len(missing)} missing item(s). FAIL.")
        return 1
    print("RESULT: complete. PASS — all required folders and files are present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
