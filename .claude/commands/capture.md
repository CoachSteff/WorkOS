---
description: Capture a new item into 00-inbox for later triage.
---

# /capture

Quickly capture an item into `00-inbox/` without triaging it yet.

1. Write the provided content to `00-inbox/YYYY-MM-DD-short-title.md`.
2. If the item obviously contains user-specific data, note that it must later be routed to
   `01-context/` (not an anonymous folder).
3. Do not classify or move anything else now — that's `/process-inbox`.

Uses skill: `capture-and-classify` (classification deferred to processing time).
