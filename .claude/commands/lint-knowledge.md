---
description: Run the knowledge base health check and write a dated lint report.
---

# /lint-knowledge

Execute the **Lint** operation defined in §6 of `04-knowledge/schema/SCHEMA.md`. Run it during the
weekly review, or on request.

Scan the vault for:
- **Contradictions** — claims that conflict between pages.
- **Orphans** — pages with no incoming `[[wikilinks]]`.
- **Missing concepts** — ids referenced in `[[links]]` with no page.
- **Stale claims** — a page whose `updated:` predates a newer source on the same topic.
- **Low-confidence items** — `confidence: low` pages needing follow-up.
- **Anonymity leaks** — any real name, company, client, email, or location that slipped in.
- **Index drift** — bundle `entries:` or the master `index.md` out of sync with disk.
- **Missing aliases** — dated pages (filename ≠ `id`), and bundle `index.md` files missing
  `aliases: [<bundle-slug>]`.

Write findings to `04-knowledge/_lint/lint-<YYYY-MM-DD>.md` and append a one-line summary to the
vault's `log.md`. **Propose** fixes; do not auto-fix contradictions or delete pages without approval.

The mechanical checks back this up and should be run alongside it:

```bash
python3 setup/verify.py 04-knowledge <VAULT> && python3 scripts/privacy_check.py --quiet
```
