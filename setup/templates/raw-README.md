# raw/ — immutable primary material

Drop found material here: web clippings, PDFs, papers, exported files, datasets. This is the
**source of truth** every wiki claim traces back to.

## Rules

- **Read, never edit.** Raw sources are immutable. Corrections happen in `{{VAULT}}/`, not here.
- **Not committed.** This folder's contents are git-ignored (see `.gitignore`) because raw material
  may be personal or copyrighted. Only this README and the folder structure are tracked.
- **Not the shareable layer.** The anonymous, shareable output lives in `{{VAULT}}/`. Wiki pages
  *summarise and cite* raw files by path (e.g. `raw/articles/some-file.md`) — they never paste raw
  text verbatim.

## Subfolders (adapt as needed)

- `articles/` — blog posts, news, essays.
- `papers/` — academic / technical papers.
- `web/` — saved web pages, threads, transcripts.
- `files/` — documents, exports, slides.
- `data/` — datasets, tables, CSVs.

## How raw material becomes knowledge

Run **Ingest** (see [`../schema/SCHEMA.md`](../schema/SCHEMA.md)): the source is summarised into a
provenance page under `{{VAULT}}/sources/`, then folded into the relevant topic pages.
