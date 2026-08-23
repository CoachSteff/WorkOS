---
description: Answer a question from the knowledge base, cited with wikilinks, and offer to save the answer.
---

# /query-knowledge

Execute the **Query** operation defined in §5 of `04-knowledge/schema/SCHEMA.md`.

1. **Read the vault's `index.md` first** to navigate. Do not brute-force-load every page.
2. Open only the relevant pages; synthesise an answer.
3. **Cite** with `[[wikilinks]]`, and where a claim rests on a source, its `raw/…` or
   `<vault>/sources/…` provenance. Tag claims `[fact | interpretation | assumption]` and state
   confidence.
4. If the answer is novel and worth keeping, **offer to save it** as a new page (and log it) — that
   is how the base compounds. Say plainly when the base does not cover the question, rather than
   filling the gap from general knowledge without marking it.
