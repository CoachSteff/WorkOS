# SETUP — Build Your Private AI Work OS

**Audience:** an AI coding agent (e.g. Claude Code) with file-write and shell access.
**Goal:** scaffold a portable, file-based **Work OS** whose *instruction layer is anonymous and
reusable* while *all personal data lives under `01-context/`* — then optionally add an
Obsidian/OKF knowledge wiki.

Read this whole file first. Then **ask the intake questions in §1 and wait for answers** before
creating anything. Build in the phase order of §3. Keep the invariants in §6 true at every step.

> This guide is anonymous by design and must stay that way. Everything it tells you to write is
> reusable and identity-free. Every user-specific answer you collect goes **only** under
> `01-context/` — never into `CLAUDE.md`, `.claude/**`, `07-agents/**`, `08-workflows/**`,
> `05-templates/**`, or this guide.

> **Already have this repo?** Then the structure exists. You don't need to scaffold — just help the
> user fill in `01-context/` and run the verification in §4. Use this guide when building a Work OS
> somewhere new, or to understand how the pieces fit.

> **This becomes the user's own instance.** Their real context goes in `01-context/` and that is
> exactly where it belongs — not a leak. The anonymity rule below keeps the *shareable instruction
> layer* reusable for the next person; it does not restrict what the user puts in `01-context/`, and
> the privacy scan is a pre-share / contribution check, not everyday hygiene.

---

## 0. How to use this guide

1. Read the whole file.
2. Ask the user the **intake questions** (§1). Present them grouped; accept defaults for anything
   they skip. Do not start scaffolding until you have their answers (or an explicit "use defaults").
3. Echo back a short **build plan** and the list of files/folders you will create. Get a go-ahead.
4. Execute §3 phase by phase. Prefer the smallest sufficient change; never overwrite existing user
   files without confirmation.
5. Run the **verification** in §4 and report results.

**Cross-platform:** use forward slashes in paths (they work on macOS, Linux, and Windows) and
compute paths relative to the repo root — never hard-code an absolute or home-directory path. The
helper scripts are pure Python 3 standard library. Invoke them as `python3 …`; on Windows, if
`python3` is not found, use `python …`.

**How future sessions find the harness.** Claude Code auto-loads `CLAUDE.md` from the repo root, so
its "Session protocol" runs every session with no extra setup. On surfaces that don't auto-read the
repo (claude.ai, Desktop, Cowork), the user pastes the thin **master prompt** from
`setup/custom-instructions.md` into Claude's Custom Instructions — it just routes Claude to
`CLAUDE.md` + `01-context/`. Keep behaviour changes in `CLAUDE.md`, never in that pasted box.

**Template vs. your working copy.** This repo (the one you share/publish) is a *template*: its
`.gitignore` ignores all personal content — `01-context/` working files **and** work-product under
`00-inbox/`, `03-projects/`, `06-decisions/`, `09-outputs/` — so only the scaffold (READMEs,
`*.example.*` templates, `.gitkeep`) is ever committed. Do your **real work in a separate private
clone**, not in the template:

1. Create a **private** repo and clone the template into a new folder (e.g. `WorkOS-live`).
2. Point that clone's `origin` at your private repo; keep the public template as `upstream` (fetch
   only) so you can pull improvements with `git fetch upstream && git merge upstream/main`.
3. In the private clone, loosen `.gitignore` so your real work **is** tracked and backed up (keep
   only the secrets/OS/temp rules). This divergence is intentional — never push that `.gitignore`
   (or any personal content) to the public template; only push anonymous template improvements,
   and do those from the template copy, not the working clone.

---

## 1. Intake questions (ask these first)

Ask all of the questions below, grouped as shown. Every question has a default so a user can say
"just use defaults". Record the answers to drive the build; store any personal answers under
`01-context/` only.

### A. Scope & location
1. **Root path** — where should the Work OS live? *(default: `./` — the current repo root; a fresh
   install may use a new folder such as `WorkOS/`.)*
2. **Folder scheme** — keep the numbered scheme below, or rename the buckets to your own words? The
   numbering and the *separation* must stay; labels may change. *(default: keep as-is.)*
   `00-inbox 01-context 02-areas 03-projects 04-knowledge 05-templates 06-decisions 07-agents 08-workflows 09-outputs 10-archive`
3. **Git** — initialize a Git repository? *(default: yes. No commit is made without explicit
   approval. This is your own copy, so your `01-context/` is normally committed to your private
   repo; nothing here is designed for a public repo unless you choose to make one.)*

### B. You (fills `01-context/` and shapes `02-areas`)
4. **Profile basics** — a sentence or two on who you are and how you work (seeds
   `01-context/profile.md`). *(default: leave the template with prompts to fill in later.)*
5. **Areas of responsibility** — 3–6 ongoing domains with no end date. These become `02-areas/`
   subfolders. *(default: a neutral knowledge-worker set — `projects`, `stakeholders`,
   `operations`, `professional-development` — which the user renames to fit their role.)*
6. **Current priorities & projects** — a few you're working on now (seed
   `01-context/priorities.md` and `projects.md`). *(default: leave templates blank.)*
7. **Language & tone preferences** — for generated outputs (stored in `01-context/preferences.md`,
   not in instructions). *(default: clear, plain, Markdown, no emojis.)*
8. **Naming convention** — file naming for notes/records. *(default:
   `YYYY-MM-DD-short-kebab-title.md`.)*
9. **Protected terms** — the real names, company, client names, domains, and product names that
   must **never** leak into anonymous files. These seed `01-context/protected-terms.txt`, which the
   privacy scanner watches. *(default: none — but recommended.)*

### C. Components to install
10. **Agents** — install the four starter agents (`research-analyst`, `knowledge-librarian`,
    `planner`, `quality-reviewer`), a subset, or add your own? *(default: all four.)*
11. **Skills** — install the six starter skills (`capture-and-classify`, `research-synthesis`,
    `meeting-to-actions`, `planning`, `decision-record`, `weekly-review`)? *(default: all.)*
12. **Commands** — install the ten starter commands (`capture`, `process-inbox`,
    `daily-briefing`, `prepare-meeting`, `weekly-review`, `audit-workos`, `privacy-check`, and —
    with the knowledge base — `ingest`, `query-knowledge`, `lint-knowledge`)? *(default: all.)*
13. **Workflows** — install the four workflow specs (`capture-and-classify`, `meeting-to-actions`,
    `research-to-brief`, `weekly-review`)? *(default: all.)*

### D. Optional knowledge base (Obsidian / OKF LLM Wiki)
14. **Install the knowledge base?** — do you want an Obsidian-compatible **LLM Wiki** (Open
    Knowledge Format) inside `04-knowledge/`? This is **optional** and independent of the rest of
    the Work OS. *(default: no — a plain `04-knowledge/` folder with a README is created instead.)*
15. *(only if yes)* **Vault name** — the Obsidian vault folder name (becomes the vault's name; pick
    something distinctive, not `wiki`). *(default: ask; no default.)*
16. *(only if yes)* **Topics** — 3–6 topic bundles (kebab-case) for the wiki. *(default: ask.)*

    → If yes, **defer to [`LLMWIKI.md`](LLMWIKI.md)** for this part (see §5). Do not hand-roll the
    wiki; that installer already encodes the Obsidian/OKF gotchas.

### E. Integrations (documented, not activated)
17. **Which external tools do you use?** — calendar, email, filesystem, web research, MCP services,
    n8n, local models. These are **documented only** — nothing is connected or given write access.
    Calendar/email default to read-only and draft-only. *(default: document the generic set;
    activate nothing.)*

After collecting answers, summarise the resulting build (root, areas, components, whether the KB is
included) and confirm before writing files.

---

## 2. Target structure

```text
<root>/
├── CLAUDE.md                 # anonymous operating manual (auto-loaded)
├── README.md                 # anonymous setup/usage guide
├── AGENTS.md                 # one-line pointer → CLAUDE.md
├── .gitignore                # ignores secrets, OS files, opt-in private files
├── 00-inbox/                 # unprocessed capture
├── 01-context/               # YOUR context (the only personal-data zone)
│   ├── README.md             # ships
│   ├── *.example.md / .txt   # starter templates that SHIP (profile, roles, priorities,
│   │                         #   preferences, terminology, projects, lessons, protected-terms)
│   ├── <working files>       # copies without .example — hold real data, GIT-IGNORED
│   └── examples/             # your own reference examples (git-ignored except .gitkeep)
├── 02-areas/                 # ongoing domains (from Q5)
├── 03-projects/              # active / waiting / archive
├── 04-knowledge/             # plain notes, OR an OKF LLM Wiki (Q14 → LLMWIKI.md)
├── 05-templates/             # reusable, anonymous templates
├── 06-decisions/             # dated decision records
├── 07-agents/                # canonical, tool-independent agent specs
├── 08-workflows/             # multi-step process specs (with approval points)
├── 09-outputs/               # drafts / final deliverables
├── 10-archive/               # inactive material
├── .claude/                  # agents/ · commands/ · skills/ · settings.json
├── scripts/                  # privacy_check.py · validate_structure.py
├── setup/                    # SETUP.md (this) · LLMWIKI.md · custom-instructions.md · templates/ · verify.py
└── tests/                    # runnable structure/anonymity/routing checks
```

The numbering and the separation between context, knowledge, agents, workflows, and
Claude-specific config are load-bearing. Labels may be adapted to the user's Q2 answer.

---

## 3. Build steps

### Phase 1 — Foundation
- Create the folder tree from §2 (respect the user's root path and any relabels).
- Write an **anonymous `CLAUDE.md`**: purpose, identity/privacy rule, folder conventions,
  agent/skill rules, safety rules, change protocol, context protocol, approval policy, quality
  standard. No names, companies, clients, emails, locations, or personal preferences.
- Write an anonymous `README.md` (what it is, quick start, how to run the scripts, safety model)
  and keep `AGENTS.md` as a pointer to `CLAUDE.md`.
- Create the **context layer** under `01-context/`. Ship **`*.example.*` templates** (committed):
  `profile.example.md`, `roles.example.md`, `priorities.example.md`, `preferences.example.md`,
  `terminology.example.md`, `projects.example.md`, `lessons.example.md`,
  `protected-terms.example.txt`, plus `README.md` and `examples/.gitkeep`. The user copies each to
  its working name (drop `.example`) and fills it in; the working files hold real data and are
  **git-ignored** so personal context can never be committed. Only the templates ship.
- Give `CLAUDE.md` a **"Session protocol"** section: read this file → read the narrowest relevant
  `01-context/` file → skim `01-context/lessons.md` → then a compact "when to use which skill/agent"
  map and short recipes for starting work, saving decisions, and recording lessons. This is the
  single behaviour spec everything else routes to.
- Write `.gitignore`. It must (a) ship only templates from `01-context/` — ignore
  `01-context/*` but re-include `!01-context/README.md`, `!01-context/*.example.md`,
  `!01-context/*.example.txt`, and `!01-context/examples/.gitkeep`; and (b) ignore secrets and
  local files: `**/private/`, `**/confidential/`, `**/secrets/`, `*.local.md`, `.env*`, `*.pem`,
  `*.key`, `*.token`, `credentials.json`, `secrets.json`, `.DS_Store`,
  `.claude/settings.local.json`, `tmp/`, `.cache/`, `*.log`.
- If Q3 = yes, `git init`. **Do not commit** without explicit approval.

### Phase 2 — Agents & skills (only those chosen in Q10–Q11)
- For each agent, write a canonical spec under `07-agents/<name>/` with `agent.md`, `inputs.md`,
  `outputs.md`, `policy.md`, `examples/`, `evaluations/`. Each `agent.md` states purpose,
  responsibilities, method, boundaries, quality criteria, failure conditions, approval
  requirements.
- Write a thin Claude adapter `.claude/agents/<name>.md` (YAML frontmatter: name, description,
  tools) whose body points to `07-agents/<name>/agent.md` and forbids embedding user data.
- For each skill, write `.claude/skills/<name>/SKILL.md` (+ supporting rubric/template/schema
  files). Every SKILL.md states: when to use, inputs, procedure, outputs, context dependencies,
  prohibited actions, quality checklist. All anonymous.

### Phase 3 — Commands & workflows (Q12–Q13)
- Write `.claude/commands/*.md` as thin **orchestrators** that call the relevant skill/agent, read
  only the narrowest relevant file under `01-context/`, and route personal data only to
  `01-context/`.
- Write each workflow under `08-workflows/<name>/` with `workflow.md`, `inputs.md`, `outputs.md`,
  `approval-policy.md`, `schema.json`, `tests/`. Every workflow names trigger, stages,
  agents/skills used, data written, external tools, **approval points**, failure handling, and
  rollback. Every external side effect defaults to dry-run and requires approval.
- Fill each numbered folder's `README.md` and add a few generic anonymous templates in
  `05-templates/` (meeting note, proposal, status report, agenda skeleton).

### Phase 4 — Privacy, validation, tests
- `scripts/privacy_check.py` — scans the anonymous surface (`CLAUDE.md`, `README.md`, `.claude/`,
  `07-agents/`, `08-workflows/`, `05-templates/`, `06-decisions/`, `setup/`, `tests/`, and the
  knowledge base's shareable layers `04-knowledge/<VAULT>/` + `04-knowledge/schema/`) for emails,
  phone numbers, token-like strings, absolute home paths, the Q9 protected terms, and private URLs.
  It **never** scans `01-context/` (the personal zone). Exit non-zero on findings.
- `scripts/validate_structure.py` — asserts the tree, required READMEs, and agent/workflow/skill
  files all exist.
- `tests/` — a runnable suite (`tests/run_tests.py`) covering structure, the anonymity scan, a
  scanner self-test that plants a leak in a temp dir (so committed tests stay clean) and confirms
  detection + that `01-context/` is refused as the anonymous surface, and a template-drift check
  that fails if a built `04-knowledge/` file has lost content its `setup/templates/` source carries.

### Phase 5 — Integrations (documented, not activated)
- Document integrations under `04-knowledge/integrations/` per Q17 (purpose, read/write perms, data
  classification, approval). Activate nothing. Calendar/email stay read-only and draft-only.
- Credentials are never written to any file — they live in the OS keychain, a secure credential
  manager, or the connector's auth.

---

## 4. Verify

```bash
python3 scripts/validate_structure.py     # tree + required files present
python3 scripts/privacy_check.py          # anonymous surface is clean
python3 tests/run_tests.py                # structure + privacy + scanner self-test
```

*(On Windows, use `python` if `python3` is unavailable.)*

Also confirm: a search for the Q9 protected terms over the anonymous surface returns nothing, and a
dry-run of a command such as `daily-briefing` uses only `01-context/` data with no external side
effects.

If the knowledge base was requested, additionally run its own verifier (see §5).

---

## 5. Optional: Obsidian / OKF knowledge base

If Q14 = **yes**, do **not** hand-build the wiki. Defer to the dedicated installer:

1. Read [`LLMWIKI.md`](LLMWIKI.md) end to end.
2. Provide its parameters: `{{KNOWLEDGE_DIR}}` (default `04-knowledge`), `{{VAULT}}` (the vault name
   from Q15), and the topic bundles (Q16).
3. Follow its steps: copy `setup/templates/` verbatim (substituting the placeholders), seed the
   base with a first **Ingest**, and self-check:

   ```bash
   python3 setup/verify.py <KNOWLEDGE_DIR> <VAULT>
   ```
4. Open **`<KNOWLEDGE_DIR>/<VAULT>/`** as the Obsidian vault (not the parent) so the private `raw/`
   layer stays out of the index.

If Q14 = **no**, create a plain `04-knowledge/` with a `README.md` and topic subfolders only. The
Work OS is fully functional without the wiki; it can be added later by running `LLMWIKI.md`.

The knowledge base shares the Work OS anonymity rule: nothing personal in the vault, schema, or
templates — private material stays in `raw/` (git-ignored) and personal identity stays in
`01-context/`.

---

## 6. Invariants (keep these true at every step)

- **Anonymous instruction layer.** No name, company, client, email, location, or personal
  preference in `CLAUDE.md`, `.claude/**`, `07-agents/**`, `08-workflows/**`, `05-templates/**`,
  this guide, or the KB vault/schema/templates. All personal data lives under `01-context/` only.
  The one intentional exception is **authorship/license attribution** — the author's name in
  `LICENSE` and the README's license/credits section — which is public by design.
- **Personal zone is separate and never committed.** `01-context/` holds your data and is never
  scanned as the anonymous surface. Only the `*.example.*` templates, the README, and
  `examples/.gitkeep` are tracked; every working file you fill in is git-ignored, so personal
  context cannot be committed by accident.
- **Safe by default.** Do not contact external integrations or perform external side effects
  without explicit approval; prefer dry-run drafts the user can review.
- **Approval before side effects.** Sending, publishing, purchasing, deleting/overwriting, moving
  across protected areas, or using live calendar/email always requires explicit human approval.
  Read-only work and draft generation may proceed.
- **No secrets in files.** Credentials belong in the OS keychain / a credential manager / the
  connector — never in any git-controlled file.
- **Protected-terms watch-list.** Seed `01-context/protected-terms.txt` from Q9 so the privacy
  scanner catches accidental identity leaks.
- **Cross-platform paths.** Forward slashes, relative paths, no home-directory assumptions. The
  scripts run identically on macOS, Linux, and Windows.

---

## 7. Acceptance checklist

Structure
- [ ] The full folder tree exists; every numbered folder has a README; the root README explains the
      quick start, privacy, and usage.

Anonymity
- [ ] No personal names, company/client names, emails, or personal preferences in any instruction
      file. All personalisation points to `01-context/`. The privacy scan passes.

Context
- [ ] `01-context/` holds flat starter templates the user fills in; the agent reads only the
      narrowest relevant file rather than loading everything.

Agents & skills
- [ ] The chosen agents exist with purpose/inputs/outputs/tools/boundaries/quality; each has a
      Claude adapter pointing to its canonical spec. The chosen skills each have a `SKILL.md`.

Safety
- [ ] Destructive actions and external side effects require approval; a privacy-check command and a
      structure validator exist; secrets are excluded from Git.

Optional KB
- [ ] If requested, the Obsidian/OKF wiki was built via `LLMWIKI.md` and passes `setup/verify.py`;
      if not requested, a plain `04-knowledge/` exists.

Usability
- [ ] A new user understands the structure from the README; the owner can populate `01-context/`
      without touching any instruction file; the agent can run a daily briefing, process the inbox,
      draft a plan, and run a weekly review.
