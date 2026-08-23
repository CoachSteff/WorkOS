# setup/ — build the Work OS, and optionally an LLM Wiki

This folder holds two agent-driven installers:

- **[`SETUP.md`](SETUP.md)** — build (or understand) the whole **Anonymous AI Work OS**: the folder
  structure, anonymous instruction layer, `01-context/` personal zone, agents, skills, commands,
  workflows, privacy scripts, and tests. Start here.
- **[`LLMWIKI.md`](LLMWIKI.md)** — *optional* add-on. Turn `04-knowledge/` into a Karpathy-style
  **LLM Wiki** whose pages follow the **Open Knowledge Format (OKF)**, ready to open in **Obsidian**.

Both are written for an AI coding agent (e.g. Claude Code): hand it the guide and it does the work.

## Build the Work OS

Point an agent at this repo and say:

> Follow `setup/SETUP.md`. Ask me the intake questions first, then build.

The agent reads [`SETUP.md`](SETUP.md), asks a short set of questions (root path, your areas, which
agents/skills/commands/workflows, whether to add the wiki), scaffolds the structure, and self-checks:

```bash
python3 scripts/validate_structure.py
python3 scripts/privacy_check.py
python3 tests/run_tests.py
```

*(On Windows, use `python` if `python3` is unavailable. The scripts are pure Python 3 standard
library and run on macOS, Linux, and Windows.)*

## Optional: install the LLM Wiki (OKF)

If the user wants the knowledge base, the agent follows [`LLMWIKI.md`](LLMWIKI.md):

> Follow `setup/LLMWIKI.md` to build the knowledge base. Ask me for the vault name and topics first.

It reads [`LLMWIKI.md`](LLMWIKI.md), copies the files in [`templates/`](templates/) (substituting
the vault name and knowledge-dir), seeds the base with a first **Ingest**, and self-checks with:

```bash
python3 setup/verify.py <KNOWLEDGE_DIR> <VAULT>
```

Then open **`<KNOWLEDGE_DIR>/<VAULT>/`** as your Obsidian vault (not the parent).

## Contents

- [`SETUP.md`](SETUP.md) — the Work OS build playbook (start here).
- [`custom-instructions.md`](custom-instructions.md) — the thin **master prompt** to paste into
  Claude's Custom Instructions so claude.ai / Desktop / Cowork sessions discover the Work OS.
  (Claude Code auto-loads `CLAUDE.md`, so it doesn't need this.)
- [`LLMWIKI.md`](LLMWIKI.md) — the optional Obsidian/OKF wiki installer.
- [`templates/`](templates/) — the canonical wiki files the agent writes out, parameterised by
  `{{KNOWLEDGE_DIR}}` and `{{VAULT}}`.
- [`verify.py`](verify.py) — validates the wiki: structure, Obsidian link resolution, bundle
  integrity, aliases, and that `raw/` is git-ignored.

## The two ideas, in one line

**OKF** is the *file format* (typed frontmatter + versioned bundles); the **LLM Wiki** is the
*operating loop* (`raw/ → wiki → schema`, driven by Ingest / Query / Lint). The wiki installer wires
them together and makes the result an Obsidian vault.

> These installers and templates are anonymous and reusable — they contain no personal data by
> design. Keep it that way: personal specifics belong in `01-context/`, never in the wiki or
> templates.
