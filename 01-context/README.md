# 01-context — your context

This is **your** data zone — put your real profile, clients, priorities, and preferences here. That
is exactly what belongs in `01-context/`, not a privacy violation. This folder is git-ignored, so
nothing here is ever committed.

Instruction files (`CLAUDE.md`, `.claude/**`, `07-agents/**`, `08-workflows/**`, `05-templates/**`)
stay anonymous and reusable — they reference this folder instead of embedding anything about you.
That anonymity keeps the *shareable* template reusable for the next person; it is not a rule about
what you keep here.

## Get started: copy the templates

The repo ships **`*.example.*` templates** (committed). Your real working files are **git-ignored**,
so personal context can never be committed by accident. On first setup, copy each template to its
working name:

```bash
# macOS / Linux
cd 01-context
for f in profile roles priorities preferences terminology projects lessons; do cp "$f.example.md" "$f.md"; done
cp protected-terms.example.txt protected-terms.txt
```

```powershell
# Windows (PowerShell)
cd 01-context
foreach ($f in 'profile','roles','priorities','preferences','terminology','projects','lessons') { Copy-Item "$f.example.md" "$f.md" }
Copy-Item protected-terms.example.txt protected-terms.txt
```

Then fill in the working files (`profile.md`, `roles.md`, …). The assistant reads the working
files; if one is missing it will fall back to the matching `.example` or ask you.

```
01-context/
├── README.md                 (this file — ships)
├── *.example.md / *.txt      starter templates (ship; copy these)
├── profile.md                who you are and how you work        (git-ignored)
├── roles.md                  roles and responsibilities          (git-ignored)
├── priorities.md             current focus, active + waiting      (git-ignored)
├── preferences.md            writing, working style, approvals    (git-ignored)
├── terminology.md            your shorthand, acronyms, frameworks (git-ignored)
├── projects.md               a quick index of your work           (git-ignored)
├── lessons.md                append-only corrections log          (git-ignored)
├── protected-terms.txt       names the privacy scanner watches    (git-ignored)
└── examples/                 your own reference examples          (git-ignored)
```

## Contract

- The assistant reads only the **narrowest relevant** file here when a task needs personalisation,
  not everything by default.
- Personal data is **never** copied into instruction files, agents, skills, or templates.
- No secrets. Passwords, API keys, and tokens belong in the OS keychain, a credential manager, or
  the connector's own auth — never in any file in this repo.

## Privacy guarantee

Only the README, the `*.example.*` templates, and `examples/.gitkeep` are tracked by Git — see the
`01-context/` block in `.gitignore`. Everything you fill in stays local. Run
`python3 scripts/privacy_check.py` to confirm none of your protected terms have leaked into the
anonymous instruction surface.
