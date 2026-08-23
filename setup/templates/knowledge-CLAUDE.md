# {{KNOWLEDGE_DIR}} — agent entry point

This folder is an **LLM Wiki** (Andrej Karpathy's pattern) whose pages follow the
**Open Knowledge Format (OKF)**. It has three layers:

- `raw/` — immutable primary material you or agents drop in (web clips, PDFs, files, data).
- `{{VAULT}}/` — the anonymous, LLM-maintained knowledge pages. This is the shareable layer, and the
  folder you open as an Obsidian vault.
- `schema/` — how the base is structured and operated.

**Before you Ingest, Query, or Lint this knowledge base, read
[`schema/SCHEMA.md`](schema/SCHEMA.md).** It defines the operations, the page format, the naming
rules, and the anonymity and no-side-effects-by-default gates.

Two hard rules:

1. **`{{VAULT}}/` is anonymous.** No real names, companies, clients, emails, or locations in wiki
   pages. Personal specifics belong outside the wiki, in the private context folder (in a Work OS,
   `01-context/`). `raw/` is the only non-anonymous layer and is git-ignored.
2. **No external side effects by default.** Do not contact external integrations or perform
   external side effects without explicit approval; prefer dry-run, and use only fictional or
   public sources for seed content.
