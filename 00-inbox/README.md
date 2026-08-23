# 00-inbox

Unprocessed capture. Anything new and un-triaged lands here first, then gets routed by the
`capture-and-classify` skill / `/process-inbox` command.

## Lifecycle — this is a queue, not a store

An inbox item exists in order to be filed and then to leave. One triage run takes an item through
four steps:

1. **Land** — the item is dropped here, un-triaged.
2. **Classify** — `/process-inbox` proposes a destination for every item (the triage table).
3. **Apply** — after approval, the item's content is written to that destination.
4. **Clear** — once the content is verifiably filed at the destination named in the approved
   triage table, the `00-inbox/` copy is removed. Nothing is removed before its destination copy
   exists.

An item whose destination is unclear is **not** removed: it stays here and is flagged for the next
run. A healthy inbox is therefore empty, or holds only flagged items.

Step 4 is authorised by this lifecycle — it is not a general licence to delete. It covers only an
inbox copy whose destination copy has been confirmed to exist. See
[`../08-workflows/capture-and-classify/approval-policy.md`](../08-workflows/capture-and-classify/approval-policy.md).

## Rules

- If an item contains user-specific data, it must be routed to `01-context/`, never to an
  anonymous folder.
- Durable reference material is routed to `04-knowledge/raw/<type>/` and then **ingested** per
  [`../04-knowledge/schema/SCHEMA.md`](../04-knowledge/schema/SCHEMA.md) — filing it there means
  running Ingest, not copying a file in.
- Naming: `YYYY-MM-DD-short-kebab-title.md`.
- The contents of this folder are git-ignored (only this README is tracked). Inbox material often
  comes from elsewhere — recorded-session transcripts, exports, other people's data — so it stays
  out of the shareable template by default.
