# WorkOSWiki/sources/ — provenance pages

One page per ingested source. A source page summarises what a `raw/…` item says and links back to
it, so every claim elsewhere in the wiki traces to a source without pasting raw material verbatim.

- **Type:** `reference`.
- **Naming:** dated — `YYYY-MM-DD-source-slug.md` (snapshots of a source, not living concept pages).
- **Aliases:** because the filename is dated (≠ `id`), each source page must carry
  `aliases: [<id>]` so its `[[id]]` links resolve in Obsidian.
- **Anonymous:** yes. Summarise; keep personal specifics out of the wiki — relocate them to `01-context/`.

Created during **Ingest** (see [`../../schema/SCHEMA.md`](../../schema/SCHEMA.md)).
