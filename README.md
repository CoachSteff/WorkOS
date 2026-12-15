# WorkOS — Your Private AI Work OS

A portable, file-based AI work system for knowledge workers. By Steff Vanhaverbeke, [CoachSteff.live](https://coachsteff.live).

[![Release](https://img.shields.io/github/v/release/CoachSteff/WorkOS?label=release)](https://github.com/CoachSteff/WorkOS/releases)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-blue.svg)](LICENSE)
[![Brand: all rights reserved](https://img.shields.io/badge/brand-all%20rights%20reserved-393939)](TRADEMARKS.md)
[![Keep a Changelog](https://img.shields.io/badge/changelog-keep%20a%20changelog-393939)](CHANGELOG.md)
![Use this template](https://img.shields.io/badge/GitHub-Use%20this%20template-2ea44f?logo=github)
![Works with Claude Code and Cowork](https://img.shields.io/badge/Works%20with-Claude%20Code%20%C2%B7%20Cowork-8A63D2)
![Cross-platform](https://img.shields.io/badge/OS-macOS%20%C2%B7%20Linux%20%C2%B7%20Windows-informational)
[![Educational example](https://img.shields.io/badge/purpose-educational%20example-7E00FF)](CONTRIBUTING.md)
[![Contributions: not accepted](https://img.shields.io/badge/contributions-not%20accepted-A61C38)](CONTRIBUTING.md)

> **An example for educational purposes.** This is a teaching template for professional knowledge workers. Use it as-is,
> or fork it and make it your own; please do not contribute to it. No issues or pull requests, see
> [CONTRIBUTING.md](CONTRIBUTING.md).

A portable, file-based **work operating system** you drive with an AI agent — Claude Code, Claude
Cowork, or any agent that can read your files. Clone it, fill in your context, and it becomes *your*
Work OS, with a clean separation between an **anonymous, reusable instruction layer** and your
**private context**.

<p align="center">
  <img src="docs/assets/workos-cartoon.jpeg" alt="Cartoon: on the left, a person clutches their head beside a laptop reading 'Context not saved' — lost context, every single new chat. On the right, a confident figure gestures at folders labelled WORK, PROFILE, PROJECTS and a STYLE file next to a 'WORK OS' USB stick marked CC BY-SA 4.0, with the caption: AI gets useful when it understands your situation, not when it gets smarter — build a system with files you own. Free WorkOS." width="800">
</p>

## Contents

- [Why](#why)
- [What's inside](#whats-inside)
- [Repository structure](#repository-structure)
- [Quick start](#quick-start)
- [How it works](#how-it-works)
- [Works with](#works-with)
- [Skills & agents](#skills--agents)
- [Optional: Obsidian / OKF knowledge wiki](#optional-obsidian--okf-knowledge-wiki)
- [Verifying the install](#verifying-the-install)
- [For educators & students](#for-educators--students)
- [Privacy & safety](#privacy--safety)
- [Contributing](#contributing)
- [License](#license)
- [Author & acknowledgements](#author--acknowledgements)

## Why

Most people use AI in one-off chats. A **Work OS** gives the AI a durable place to stand: it knows
who you are, where things live, how you like to work, and which repeatable procedures to run — so
every session starts oriented instead of from zero. This repo is that scaffold, kept deliberately
generic so it fits any knowledge worker and can be shared without exposing anyone's private data.

Two design rules make that possible:

- **The instruction layer stays anonymous.** `CLAUDE.md`, everything under `.claude/`, `07-agents/`,
  `08-workflows/`, and `05-templates/` never contain a name, company, client, email, or personal
  preference — so the same system is reusable by anyone.
- **Your data lives only under `01-context/`.** You personalise the system by editing context
  files, never by editing instructions. Those working files are git-ignored, so personal data is
  never committed.

This split keeps the template *shareable* — it is not a restriction on you. Real names, clients, and
preferences in `01-context/` are exactly what belongs there, not a leak. The anonymity rule governs
only the instruction layer you might share — not your everyday work.

## What's inside

- **4 agents** — `research-analyst`, `knowledge-librarian`, `planner`, `quality-reviewer`
  (portable specs in `07-agents/`, Claude Code adapters in `.claude/agents/`).
- **6 skills** — capture-and-classify, research-synthesis, meeting-to-actions, planning,
  decision-record, weekly-review (`.claude/skills/`).
- **10 commands** — capture, process-inbox, daily-briefing, prepare-meeting, weekly-review,
  audit-workos, privacy-check, and the knowledge-base trio ingest, query-knowledge, lint-knowledge
  (`.claude/commands/`).
- **4 workflows** — with explicit approval points and dry-run defaults (`08-workflows/`).
- **A "Session protocol"** in `CLAUDE.md` that tells any agent how to orient and which skill to use.
- **Privacy & structure tooling** — `scripts/privacy_check.py`, `scripts/validate_structure.py`,
  and a runnable test suite (`tests/`).
- **An optional Obsidian/OKF knowledge wiki** scaffold under `04-knowledge/`.
- **Setup guides** for building, extending, and wiring the OS to any Claude surface (`setup/`).

## Repository structure

```
WorkOS/
├── CLAUDE.md            # anonymous operating manual (auto-loaded by Claude Code)
├── AGENTS.md            # pointer to CLAUDE.md
├── 00-inbox/            # unprocessed capture
├── 01-context/          # YOUR context (only *.example.* templates ship; real files git-ignored)
├── 02-areas/            # ongoing responsibilities
├── 03-projects/         # active / waiting / archive
├── 04-knowledge/        # durable knowledge (optionally an OKF/Obsidian wiki)
├── 05-templates/        # reusable, anonymous templates
├── 06-decisions/        # decision records
├── 07-agents/           # portable agent specifications
├── 08-workflows/        # multi-step processes with approval points
├── 09-outputs/          # drafts / final deliverables
├── 10-archive/          # inactive material
├── .claude/             # agents · skills · commands · settings
├── scripts/             # privacy_check.py · validate_structure.py
├── setup/               # SETUP.md · LLMWIKI.md · custom-instructions.md · templates · verify.py
└── tests/               # structure / anonymity / routing checks
```

## Quick start

1. **Get the repo** — click **“Use this template”** on GitHub, or:
   ```bash
   git clone https://github.com/CoachSteff/WorkOS.git
   cd WorkOS
   ```
2. **Create your context files** from the shipped templates:
   ```bash
   # macOS / Linux
   cd 01-context
   for f in profile roles priorities preferences terminology projects lessons; do cp "$f.example.md" "$f.md"; done
   cp protected-terms.example.txt protected-terms.txt
   cd ..
   ```
   ```powershell
   # Windows (PowerShell)
   cd 01-context
   foreach ($f in 'profile','roles','priorities','preferences','terminology','projects','lessons') { Copy-Item "$f.example.md" "$f.md" }
   Copy-Item protected-terms.example.txt protected-terms.txt
   cd ..
   ```
   Then fill in `01-context/profile.md`, `preferences.md`, etc. (These working files are git-ignored.)
3. **Point your AI agent at it:**
   - **Claude Code** — open the folder as a project; `CLAUDE.md` auto-loads and its *Session
     protocol* runs every session. Nothing else to do.
   - **claude.ai / Desktop / Cowork** — paste the thin master prompt from
     [`setup/custom-instructions.md`](setup/custom-instructions.md) into Claude’s Custom
     Instructions (set your Work OS path once).
4. **Verify** (see [below](#verifying-the-install)).

Building one from scratch, or teaching an agent to? See [`setup/SETUP.md`](setup/SETUP.md).

## How it works

At the start of any substantive task, the agent follows the **Session protocol** in
[`CLAUDE.md`](CLAUDE.md): read the manual → read the narrowest relevant `01-context/` file → skim
`01-context/lessons.md` for past corrections → then use the right skill for the job. Behaviour is
version-controlled in `CLAUDE.md`, so you improve the whole system by editing one file — never by
rewriting a long prompt in a settings box.

## Works with

The Work OS is just files and Markdown, so it runs with any AI agent that can read your files:

- **Claude Code** — first-class. It auto-loads `CLAUDE.md` and can use the native `.claude/` slash
  commands and subagents. Nothing to configure.
- **Claude Cowork** — add the Work OS folder to your Cowork workspace and paste the master prompt
  from [`setup/custom-instructions.md`](setup/custom-instructions.md) into Custom Instructions. The
  Session protocol, your `01-context/`, the skills, and the workflows all apply.
- **claude.ai / Desktop** — the same master prompt; if the surface can't read files directly, it
  asks you to paste the relevant one.
- **Other agents & automation (MCP, n8n, local models)** — point them at the same files.

The `.claude/` folder adds Claude Code-native conveniences (slash commands, subagents). On other
surfaces the *same procedures* live as the skills (`.claude/skills/`, `SKILL.md`) and workflow specs
(`08-workflows/`) the agent reads — so behaviour carries across even where the slash-command UI
doesn't exist.

## Skills & agents

| Situation | Use |
|---|---|
| Unsorted item to file | `capture`, then `process-inbox` |
| A source to turn into durable knowledge | `ingest` |
| A question the knowledge base may answer | `query-knowledge` |
| Knowledge base health check | `lint-knowledge` |
| A question needing sources | `research-analyst` / research-synthesis |
| Meeting notes → actions | meeting-to-actions |
| Turn a goal into a plan, agenda, or outline | `planner` / planning |
| A choice worth remembering | decision-record → `06-decisions/` |
| Tidy or reorganise the OS | `knowledge-librarian` |
| Final check before sharing | `quality-reviewer` |
| Weekly reset and plan | weekly-review |

## Optional: Obsidian / OKF knowledge wiki

`04-knowledge/` ships as an empty, ready-to-fill **LLM Wiki** using the
[Open Knowledge Format (OKF)](https://okf.md/), openable as an Obsidian vault. To build or extend
it, follow [`setup/LLMWIKI.md`](setup/LLMWIKI.md) and validate with `python3 setup/verify.py
04-knowledge WorkOSWiki`. If you don’t want it, ignore `04-knowledge/` — the Work OS works without it.

## Verifying the install

```bash
python3 scripts/validate_structure.py    # folder tree + required files present
python3 scripts/privacy_check.py         # no personal data in the anonymous instruction layer
python3 tests/run_tests.py               # structure + privacy + scanner self-test + template drift
```

> **Windows / Python:** if `python3` isn’t found, use `python`. The scripts use only the Python 3
> standard library and relative paths, so they run identically on macOS, Linux, and Windows.

The structure check is handy any time. The **privacy scan** matters most before you *share your
instruction files* — for your own daily use you can skip it.

## For educators & students

This repo is a **GitHub template** — click **“Use this template”** to get your own copy with a
clean history, then work through [`setup/SETUP.md`](setup/SETUP.md). Nothing here contains anyone’s
personal data; each learner fills in their own `01-context/`, which stays private on their machine.

**This is *your* instance — put your real context in `01-context/` and use it freely.** The
anonymity rules exist only to keep the template reusable for the next person; they don’t police your
own data, and you won’t trip over privacy warnings during normal daily use.

## Privacy & safety

- **Personal data never ships.** Only `01-context/*.example.*` templates, the README, and
  `examples/.gitkeep` are tracked; your filled-in files are git-ignored.
- **Anonymity is checkable — when you need it.** Planning to share your instruction files? `scripts/privacy_check.py` scans the *instruction layer* (never your
  `01-context/`) for leaked emails, tokens, home paths, and any terms you list in
  `01-context/protected-terms.txt`. It’s an optional pre-share check, not daily hygiene.
- **Safe by default.** The agent does read-only work and drafts freely, but sending, publishing,
  purchasing, deleting, or any external side effect requires your explicit approval
  (see the approval policy in [`CLAUDE.md`](CLAUDE.md)).
- **No secrets in the repo.** Credentials belong in your OS keychain, a credential manager, or a
  connector’s own auth.

## Contributing

This repository does not take contributions. It is published as an educational example: copy it, fork it or use it as a
template and adapt it under CC BY-SA 4.0, without the CoachSteff brand. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[TRADEMARKS.md](TRADEMARKS.md).

## License

Licensed under the **Creative Commons Attribution-ShareAlike 4.0 International License
(CC BY-SA 4.0)** — see [`LICENSE`](LICENSE).

You may share and adapt this material, including commercially, as long as you:

- **give appropriate credit** to the original author, **Steff Vanhaverbeke**, link to the license,
  and indicate changes; and
- **license your adaptations under CC BY-SA 4.0** (ShareAlike / copyleft).

Suggested attribution:

> Based on [WorkOS](https://github.com/CoachSteff/WorkOS) by Steff Vanhaverbeke, licensed under
> [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Author & acknowledgements

Created by **Steff Vanhaverbeke** — [github.com/CoachSteff](https://github.com/CoachSteff).

Built to be driven by Claude — via [Claude Code](https://claude.com/claude-code), Claude Cowork,
claude.ai, or any file-capable agent. The optional knowledge wiki draws on the
[Open Knowledge Format](https://okf.md/) and Andrej Karpathy’s “LLM wiki” idea.
