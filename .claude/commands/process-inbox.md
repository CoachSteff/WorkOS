---
description: Triage everything in 00-inbox and route it to the right folders.
---

# /process-inbox

Process `00-inbox/` end to end. The inbox is a queue: a run ends with every filed item cleared out
of it, and only flagged items left behind.

1. For each inbox item, apply the `capture-and-classify` skill:
   - determine type and destination via `classification-rules.md`;
   - route any personal data to the personal zone (`01-context/`);
   - route durable reference material to `04-knowledge/raw/<type>/`, to be **ingested** per
     `04-knowledge/schema/SCHEMA.md` (run `/ingest`) rather than copied into `04-knowledge/`;
   - detect duplicates.
2. Present a triage table (item → destination → filename → flags) and **ask for approval** before
   moving anything.
3. After approval, apply the moves and record source → destination in the triage report.
4. Clear the inbox: remove the `00-inbox/` copy of each item whose destination is named in the
   approved table and whose destination copy is confirmed to exist. Nothing is removed before its
   destination copy exists; flagged or unconfirmed items stay. Any other deletion or overwrite
   still requires explicit confirmation.
5. Report what changed and what remains in the inbox (flagged items only, ideally none).

Delegates heavy triage to the `knowledge-librarian` agent when the inbox is large.
