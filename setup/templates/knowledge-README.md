# {{KNOWLEDGE_DIR}}

Durable reference knowledge, run as an **LLM Wiki** (Karpathy's pattern) with pages in the
**Open Knowledge Format (OKF)**. Knowledge lives here as a graph that compounds over time, instead
of being re-discovered on every question.

## The three layers

| Layer | What it holds | Editable? | Anonymous? |
|---|---|---|---|
| `raw/` | Primary material you or agents find — web clips, PDFs, files, datasets. | Read-only | No — git-ignored |
| `{{VAULT}}/` | LLM-maintained OKF pages, in topic bundles, with `index.md` + `log.md`. | LLM-maintained | **Yes** |
| `schema/` | The operating model, page format, and rules. | Rarely | Yes |

Tooling reads [`schema/SCHEMA.md`](schema/SCHEMA.md) to operate the base; a short auto-loaded
[`CLAUDE.md`](CLAUDE.md) points there.

## How it runs — three operations

- **Ingest** — a new source in `raw/` is summarised into `{{VAULT}}/sources/` and folded into the
  relevant topic pages, updating the indexes and the log.
- **Query** — questions are answered from `{{VAULT}}/index.md` first, cited with `[[wikilinks]]`,
  and good answers are saved back as pages so knowledge compounds.
- **Lint** — a periodic health check for contradictions, orphans, stale claims, and missing pages.

## Open in Obsidian

**Open `{{KNOWLEDGE_DIR}}/{{VAULT}}/` as your Obsidian vault** (not `{{KNOWLEDGE_DIR}}/`). That keeps
the private, git-ignored `raw/` layer out of Obsidian's index and gives a clean graph of just the
knowledge pages. The vault name in Obsidian is the folder name (`{{VAULT}}`).

## Anonymity

`{{VAULT}}/` notes are **anonymous references**. Real names, companies, clients, emails, or
locations belong outside the wiki, in the private context folder (in a Work OS, `01-context/`),
never in `{{VAULT}}/`, `schema/`, or templates. `raw/` may contain personal or copyrighted material, so it is git-ignored and never
shared; wiki pages *summarise and cite* raw material, they never reproduce it verbatim.
