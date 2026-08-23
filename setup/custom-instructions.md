# Master prompt — Claude Custom Instructions

A **thin router** to paste into Claude's Custom Instructions so any session (claude.ai, Desktop,
Cowork) discovers and uses your Work OS. It carries no logic itself — it points Claude at the
version-controlled instructions in the repo, so you update behaviour by editing `CLAUDE.md`, never
this box.

> **Claude Code** already auto-loads `CLAUDE.md` from the repo root, so it needs no master prompt.
> Use this on surfaces that don't auto-read the repo.

## How to use
1. Replace `<WORKOS_ROOT>` below with the path to your Work OS on this surface (e.g. the folder in
   Cowork or your filesystem connector). On claude.ai without file access, keep the fallback line —
   Claude will ask you to share the file it needs.
2. Copy everything in the box into **Settings → Custom Instructions** (or a Project's instructions).
3. That's it. Update behaviour later by editing `CLAUDE.md` in the repo, not this text.

> **Claude Cowork:** make sure the Work OS folder is part of your Cowork workspace so Claude can
> read `CLAUDE.md` and `01-context/`; then set `<WORKOS_ROOT>` to that folder.

## Paste this

```
I keep a file-based Work OS at <WORKOS_ROOT>. Treat it as the source of truth for how I work.

At the start of any substantive task:
1. Read <WORKOS_ROOT>/CLAUDE.md and follow its "Session protocol" — it defines the folder
   structure, when to use which skill/agent, how to start work, save decisions, and record lessons.
2. Read the narrowest relevant file(s) under <WORKOS_ROOT>/01-context/ for who I am and how I work
   (usually profile.md and preferences.md), and skim 01-context/lessons.md for past corrections.
3. Briefly tell me what you understood and how you'll proceed.

If you can't access these files here, ask me to paste the relevant one instead of guessing.

Never put my personal details into instruction files (CLAUDE.md, .claude/**, templates, agents,
workflows) — personal data lives only under 01-context/. Ask before anything is sent, published,
deleted, or has an external side effect.
```

## Keeping it working
- The whole point is brevity: if you're tempted to add rules here, add them to `CLAUDE.md`'s
  Session protocol instead so every surface (including Claude Code) benefits.
- If you move the Work OS, update `<WORKOS_ROOT>` in your Custom Instructions.
