---
name: capture-and-classify
description: Triage an unsorted item and route it to the correct Work OS folder with consistent naming. Use when processing 00-inbox or filing new material.
---

# Capture and Classify

## When to use
When an item lands in `00-inbox/` (or arrives loose) and needs to be routed to the right folder,
named consistently, and checked for user-specific data.

## Inputs
- One or more items to classify (text, note, file reference).
- The rules in `classification-rules.md`.

## Procedure
1. Read the item and determine its **type** using `classification-rules.md`.
2. Decide the **destination folder** and a clear, dated filename.
3. Check for **personal data** (names, clients, emails, private detail). If present, route it to the
   personal zone under `01-context/` (where your own data belongs) rather than a shareable folder.
4. Check for **duplicates**; if a near-match exists, propose a merge instead of a new file.
5. **Propose** the move (source → destination, new name). Do not overwrite or delete without
   approval.
6. After approval, apply the move and record source → destination in the triage report. Durable
   reference material goes to `04-knowledge/raw/<type>/` and is then **ingested** per
   `04-knowledge/schema/SCHEMA.md`, not merely copied in.
7. **Clear** the `00-inbox/` copy of each item whose destination copy is confirmed to exist, so the
   inbox stays a queue. Leave flagged and unconfirmed items in place. Report what changed.

## Outputs
A triage decision per item: type, destination path, filename, personal-zone routing note,
duplicate/merge note, and whether the inbox copy was cleared.

## Context dependencies
- Never copy personal data out of `01-context/`.

## Prohibited actions
- Deleting or overwriting important files without approval. Clearing an inbox copy is the one
  scoped exception: it is authorised once the item's content is verifiably filed at the destination
  named in the approved triage table, and never before that destination copy exists. See
  `08-workflows/capture-and-classify/approval-policy.md`.
- Placing user-specific data outside `01-context/`.

## Quality checklist
- [ ] Correct type and destination, justified by the rules.
- [ ] Consistent, dated filename.
- [ ] Personal data routed to the personal zone (`01-context/`).
- [ ] Knowledge-bound material ingested per the schema, not just copied into `04-knowledge/`.
- [ ] Duplicates detected and flagged.
- [ ] Move proposed before applied.
- [ ] Inbox cleared of everything filed; only flagged items remain.
