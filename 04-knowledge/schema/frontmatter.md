# Frontmatter spec

YAML frontmatter is used **only** inside `WorkOSWiki/` (and the `schema/` templates). The rest of the
Work OS keeps its bold inline-metadata-line style; this typed frontmatter is a deliberate, contained
convention that gives OKF its deterministic routing.

## Page frontmatter

```yaml
---
type: concept | reference | howto | decision | metric   # OKF's five types — required
title: <human-readable title>                            # required
id: <stable-kebab-slug>                                   # required; target of [[id]] wikilinks
aliases: [<id>]                                          # required when filename != id (dated pages); Obsidian resolves [[id]] via this
created: YYYY-MM-DD                                       # required
updated: YYYY-MM-DD                                       # required; bump on every edit
confidence: high | medium | low                          # required
mode: demo | live                                        # optional: demo = fictional/public seed content, live = personal knowledge
tags: [topic-a, topic-b]                                 # optional
sources:                                                 # optional but expected for non-obvious pages
  - WorkOSWiki/sources/<slug>.md                               #   a provenance page, or
  - "<title>, <url>, <YYYY-MM-DD>"                        #   an external citation
related:                                                 # optional; cross-references
  - "[[other-id]]"
status: proposed | accepted | superseded                 # optional; mainly for type: decision
---
```

### Type meanings (OKF)

| `type` | Use for |
|---|---|
| `concept` | An idea, model, or mental framework (e.g. a pattern, a theory). |
| `reference` | A factual reference note or a source summary. |
| `howto` | A procedure — steps to achieve an outcome. |
| `decision` | A recorded choice with context and consequences. |
| `metric` | A tracked measure — its definition, target, and current value. |

### Field rules

- **`id`** — unique across the wiki, kebab-case, equal to the filename without `.md` for living
  pages. `[[id]]` links resolve to the page whose `id` matches.
- **`aliases`** — Obsidian resolves `[[id]]` against **filenames**, not the `id` field. Living
  pages need no alias (filename == id). **Dated snapshot pages** (`WorkOSWiki/sources/…`, `_lint/…`)
  have `filename != id`, so they **must** carry `aliases: [<id>]` — otherwise their `[[id]]` links
  break in Obsidian. Add more aliases here for common synonyms if useful.
- **`updated`** — must be bumped whenever the page changes; Lint compares it against source dates.
- **`mode`** — `demo` for fictional/public seed content; `live` for real personalised knowledge.
- **`sources`** — keeps every page traceable; prefer a `WorkOSWiki/sources/…` provenance page over a bare
  URL so the chain to `raw/…` is explicit.

## Bundle index frontmatter (OKF bundle)

Each `WorkOSWiki/<topic>/index.md`:

```yaml
---
type: index
title: <Bundle name>
version: 0.1.0            # semver; bump on every ingest that changes the bundle
mode: demo | live
updated: YYYY-MM-DD
entries:                 # the pages in this bundle, in reading order
  - <page-file>.md
---
```

`WorkOSWiki/index.md` (the master catalog) is a living navigational document listing all bundles and any
loose pages; it does not need `entries:`/`version:` but should carry `type: index`, `title`,
`mode`, and `updated`.
