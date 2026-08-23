# Anonymous AI Work OS

A portable, file-based work system you drive with an AI agent (Claude Code, or any agent with file
access). Clone it, fill in your context, and it becomes *your* Work OS — with a clean separation
between an **anonymous instruction layer** (reusable by anyone) and your **personal context**
(everything about you).

- **Instruction files stay anonymous.** `CLAUDE.md`, everything under `.claude/`, `07-agents/`,
  `08-workflows/`, and `05-templates/` never contain a name, company, client, email, or personal
  preference. That's what makes the repo shareable and reusable.
- **Your data lives under `01-context/`.** You personalise the system by editing context files —
  never by editing instructions, agents, skills, or templates.

## Folder structure

- `00-inbox/` — unprocessed capture; triage before it moves elsewhere
- `01-context/` — your personal context (the only place personal data belongs)
- `02-areas/` — ongoing responsibilities and domains (no end date)
- `03-projects/` — active, waiting, and archived projects
- `04-knowledge/` — durable knowledge and reference notes (optionally an Obsidian/OKF wiki)
- `05-templates/` — reusable, anonymous document and workflow templates
- `06-decisions/` — decision records
- `07-agents/` — portable, tool-independent agent specifications
- `08-workflows/` — multi-step process definitions
- `09-outputs/` — draft and final deliverables
- `10-archive/` — inactive material
- `.claude/` — Claude Code implementation (agents, skills, commands, settings)
- `scripts/` — privacy check and structure validation
- `setup/` — setup guides (build the Work OS; optionally add the knowledge wiki)
- `tests/` — anonymity, structure, and routing tests

## Quick start

1. **Get the repo** and open it as a project in Claude Code (or your agent). `CLAUDE.md` is read
   automatically.
2. **Fill in `01-context/`** — start with `profile.md`, then `roles.md`, `priorities.md`,
   `preferences.md`, `terminology.md`, and `projects.md`. Nothing else needs editing.
3. *(optional)* Add your real name/company/clients to `01-context/protected-terms.txt` so the
   privacy scanner can catch accidental leaks into the anonymous instruction files.
4. **Verify** the install (see below).

In **Claude Code**, `CLAUDE.md` auto-loads and its *Session protocol* runs every session — no extra
setup. On **claude.ai / Desktop / Cowork**, paste the thin master prompt from
[`setup/custom-instructions.md`](setup/custom-instructions.md) into Claude's Custom Instructions so
those sessions discover the Work OS too.

To build a fresh Work OS from scratch with an agent — or to hand this to someone else to set up —
see [`setup/SETUP.md`](setup/SETUP.md). To add an Obsidian-compatible knowledge wiki, see
[`setup/LLMWIKI.md`](setup/LLMWIKI.md).

## Verify the install

```bash
python3 scripts/validate_structure.py    # folder tree + required files present
python3 scripts/privacy_check.py         # no personal data in the anonymous instruction files
python3 tests/run_tests.py               # structure + privacy + scanner self-test
```

> **Windows / Python note:** if `python3` isn't found, use `python`. The scripts use only the
> Python 3 standard library and compute paths relatively, so they run identically on macOS, Linux,
> and Windows. Run them from the repo root, or pass `--root <path>`.

## Safety model

- The assistant does read-only work and produces drafts freely.
- Sending, publishing, purchasing, deleting/overwriting, moving across protected areas, or using
  live calendar/email always requires your explicit approval. See the approval policy in
  [`CLAUDE.md`](CLAUDE.md).
- No secrets in the repo: credentials belong in your OS keychain, a credential manager, or the
  connector's own auth.

See [`AGENTS.md`](AGENTS.md) for the agent entry point.
