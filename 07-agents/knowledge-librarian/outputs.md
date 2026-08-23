# Knowledge Librarian — outputs

## Deliverable
A **triage report** listing, for each item:
- proposed destination folder and filename;
- item type (note, project, decision, template, context, output, archive);
- whether it contains user-specific data (→ must go to `01-context/`);
- duplicate/merge flags;
- whether the item requires **Ingest** (`04-knowledge/raw/…` → wiki) rather than a plain move.

Followed by the applied moves **after approval**, and a closing state: which inbox copies were
cleared and which items remain flagged in `00-inbox/`.

## Format
Markdown report. Moves are only executed once approved. The report records source → destination
before anything is cleared, so it remains the rollback record.
