---
description: Ingest a source from 04-knowledge/raw/ into the knowledge base (provenance page, topic pages, indexes, log).
---

# /ingest

Execute the **Ingest** operation defined in §4 of `04-knowledge/schema/SCHEMA.md`. Read that file
first — it is the contract; this command only sequences it.

**Input:** a source in `04-knowledge/raw/<type>/` (or a source the user points at, which is saved
there first). Material routed here by `/process-inbox` arrives this way.

1. **Read** the source in `raw/`. State the mode. Summarise the key takeaways for the user.
2. **Summarise into provenance.** Create `<vault>/sources/<YYYY-MM-DD-source-slug>.md`
   (`type: reference`) with the takeaways, the `raw/…` path, and the original link/date. Its
   filename is dated, so it needs `aliases: [<id>]`.
3. **Fold into topic pages.** Create or update `concept` / `reference` / `howto` pages in the right
   `<vault>/<topic>/` bundle, from `04-knowledge/schema/page-template.md`. Add `[[wikilinks]]`; bump
   each touched page's `updated:`.
4. **Update indexes.** The bundle's `index.md` (from `04-knowledge/schema/bundle-template.md` —
   bump `version:`, and a new bundle index must carry `aliases: [<bundle-slug>]` or the master
   catalog's link to it breaks), then the vault's `index.md`.
5. **Log it.** Append one entry to `<vault>/log.md`: date, source, pages touched, notable findings.

**Gates (all four apply):** anonymity — generalise real names, companies, clients, emails, and
locations; personal specifics go to `01-context/`, never into the wiki. Copyright — summarise, never
paste raw text. Provenance — every non-obvious claim carries a `source:`. No side effects without
approval.

**Finish by verifying:**

```bash
python3 setup/verify.py 04-knowledge <VAULT> && python3 scripts/privacy_check.py --quiet
```
