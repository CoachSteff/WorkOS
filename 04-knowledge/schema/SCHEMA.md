# Knowledge base schema — operating model

This file governs how `04-knowledge/` is structured and operated. It is the equivalent of the
`CLAUDE.md` schema in Karpathy's LLM Wiki pattern, expanded into the `schema/` folder. Any agent
working in this folder reads this before ingesting, querying, or linting.

Companion files:
- [`frontmatter.md`](frontmatter.md) — the typed frontmatter spec (page + bundle index).
- [`page-template.md`](page-template.md) — copy this to start a new wiki page.
- [`bundle-template.md`](bundle-template.md) — copy this to start a new topic bundle `index.md`.

---

## 1. Layers

| Layer | Path | Role | Anonymous? |
|---|---|---|---|
| Raw | `raw/` | Immutable primary material (web, PDFs, files, data). Read, never edit. | No — git-ignored |
| Wiki | `WorkOSWiki/` | LLM-maintained OKF pages + `index.md` + `log.md` + `sources/`. | **Yes** |
| Schema | `schema/` | This governance layer. | Yes |

`WorkOSWiki/` is organised into **topic bundles** — one subfolder per topic (`ai/`, `strategy/`,
`research/`, `operations/`, `systems-thinking/`, `tools-and-workflows/`). Each bundle is an OKF
bundle: a folder with its own `index.md` carrying a semver `version` and an `entries:` list.
`WorkOSWiki/index.md` is the master catalog over all bundles.

## 2. Page format

Every `WorkOSWiki/` page carries YAML frontmatter — see [`frontmatter.md`](frontmatter.md) for the full
spec. The five OKF types are `concept`, `reference`, `howto`, `decision`, `metric`. Cross-links use
`[[id]]` wikilinks; sources cite `raw/…` paths or a `WorkOSWiki/sources/…` provenance page.

**Naming:** living pages use **stable kebab-case concept filenames** (e.g. `systems-thinking.md`),
no date prefix, so wikilinks stay stable and pages are updated in place. Dated `YYYY-MM-DD-…`
naming is used only for `WorkOSWiki/sources/` summaries and `_lint/` reports (which are snapshots); those
dated pages must carry `aliases: [<id>]` so their `[[id]]` links resolve in Obsidian (which matches
links to filenames, not the `id` field).

**Obsidian:** this folder's `WorkOSWiki/` is designed to be opened directly as an Obsidian vault — open
`04-knowledge/WorkOSWiki/`, not `04-knowledge/` (that keeps the private, git-ignored `raw/` layer out of
Obsidian's index). Frontmatter `tags:` and `related: ["[[id]]"]` show up as Obsidian tags and graph
links. Obsidian's own config (`.obsidian/`) is git-ignored via `WorkOSWiki/.gitignore`.

**In-body claims** are tagged with the house vocabulary from the research-synthesis skill:
`[fact | interpretation | assumption]`, each with a `source:`. Confidence is `high | medium | low`.

## 3. Gates (apply to every operation)

- **No-side-effects gate.** Do not contact external integrations or perform external side effects
  without explicit approval; prefer dry-run, use only fictional or public sources for seed content,
  and label sample output.
- **Anonymity gate.** `WorkOSWiki/` is anonymous. Real names, companies, clients, emails, locations, and
  personal preferences go to `01-context/` — never into `WorkOSWiki/`, `schema/`, or templates. When a
  source contains such specifics, generalise them in the wiki page and, if worth keeping, file the
  specifics under `01-context/`.
- **Copyright gate.** Summarise raw material; do not reproduce it verbatim in `WorkOSWiki/`. Cite the
  `raw/…` path so the claim remains traceable.
- **Provenance gate.** Every non-obvious claim in a wiki page traces to a `source:` — a `raw/…`
  file, a `WorkOSWiki/sources/…` page, or an external `title, url, date`.

---

## 4. Ingest — turn a source into knowledge

Trigger: new material has landed in `raw/`, or the user points you at a source.

1. **Read** the source in `raw/`. State the mode. Summarise the key takeaways for the user.
2. **Summarise into provenance.** Create `WorkOSWiki/sources/<YYYY-MM-DD-source-slug>.md`
   (`type: reference`) with the takeaways, the `raw/…` path, and the original link/date. Anonymous.
   Because its filename is dated (≠ its `id`), include `aliases: [<id>]` so `[[id]]` links to it
   resolve in Obsidian.
3. **Fold into topic pages.** Create or update the relevant `concept` / `reference` / `howto`
   pages in the right `WorkOSWiki/<topic>/` bundle. Add `[[wikilinks]]` between related pages. Bump each
   touched page's `updated:` date. A single ingest may touch several pages.
4. **Update indexes.** Add/adjust entries in the bundle's `index.md` (bump its `version`) and in
   `WorkOSWiki/index.md`.
5. **Log it.** Append one entry to `WorkOSWiki/log.md`: date, source, pages touched, notable findings.

## 5. Query — answer from the wiki

1. **Read `WorkOSWiki/index.md` first** to navigate — do not brute-force-load every page.
2. Open only the relevant pages. Synthesise an answer.
3. **Cite** with `[[wikilinks]]` and, where a claim rests on a source, the `raw/…` or
   `WorkOSWiki/sources/…` provenance.
4. If the answer is novel and worth keeping, **offer to save it** as a new wiki page (and log it).
   Knowledge compounds — a good answer becomes a page the next query can reuse.

## 6. Lint — keep the wiki healthy

Run periodically (e.g. during the weekly review) or on request.

Scan `WorkOSWiki/` for:
- **Contradictions** — claims that conflict between pages.
- **Orphans** — pages with no incoming `[[wikilinks]]`.
- **Missing concepts** — ids referenced in `[[links]]` that have no page.
- **Stale claims** — a page whose `updated:` predates a newer source on the same topic.
- **Low-confidence items** — `confidence: low` pages needing follow-up.
- **Anonymity leaks** — any real name/company/client/email/location that slipped into `WorkOSWiki/`.
- **Index drift** — bundle `entries:` or `WorkOSWiki/index.md` out of sync with files on disk.
- **Missing aliases** — dated pages (filename ≠ `id`) lacking `aliases: [<id>]`, which would break
  their `[[id]]` links in Obsidian.

Write the findings to `_lint/lint-<YYYY-MM-DD>.md` and append a one-line summary to `WorkOSWiki/log.md`.
Do not auto-fix contradictions or delete pages without approval; propose fixes.
