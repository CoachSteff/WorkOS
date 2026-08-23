---
type: index
title: Knowledge wiki — master catalog
mode: demo
updated: 2026-08-22
---

# Knowledge wiki — master catalog

The navigational entry point for the wiki. **Query starts here** — read this to find the right
pages, don't brute-force-load everything. Each topic below is an OKF bundle (a folder with its own
versioned `index.md`); see [`../schema/SCHEMA.md`](../schema/SCHEMA.md) for how the base operates.

## Topic bundles

_None yet._ Each Ingest creates one or more topic folders, gives each a versioned `index.md` (from
[`../schema/bundle-template.md`](../schema/bundle-template.md)) whose `aliases:` carries the bundle
slug — that alias is what makes the links below resolve — and adds a row to the table.

| Bundle | Status | Version | Covers |
|---|---|---|---|
| _(add your first bundle on Ingest)_ | empty | — | — |

Empty bundles get their `index.md` on first Ingest.

## Loose pages
- [[overview]] — orientation for this wiki layer.

## Provenance
Source summaries live in [`sources/`](sources/). Operation history is in [`log.md`](log.md).
Health reports are in [`../_lint/`](../_lint/).
