---
type: reference
title: Wiki overview
id: overview
created: 2026-08-22
updated: 2026-08-22
confidence: high
mode: demo
tags: [meta]
sources: []
related: []
---

# Wiki overview

This is the LLM-Wiki layer of `04-knowledge/`. Pages are anonymous, typed (OKF) markdown,
organised into topic bundles and cross-linked with `[[wikilinks]]`.

- **Navigate:** start at [`index.md`](index.md).
- **Operate:** the Ingest / Query / Lint procedures are in [`../schema/SCHEMA.md`](../schema/SCHEMA.md).
- **Format:** see [`../schema/frontmatter.md`](../schema/frontmatter.md) and
  [`../schema/page-template.md`](../schema/page-template.md).

This folder is the one you open as an Obsidian vault.

The wiki starts empty. Run an **Ingest** (per `../schema/SCHEMA.md`, or `/ingest`) to create your
first source page, concept pages, and topic bundle.
