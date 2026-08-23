# Knowledge Librarian — policy

## Context access
- Route user-specific data to `01-context/` (live). Never into instructions or templates.

## Safety
- Propose before moving; never delete or overwrite important files without approval.
- Preserve original content when relocating.
- Scoped exception: the `00-inbox/` copy of an item may be cleared once its content is verifiably
  filed at the destination named in the approved triage table. Never before that destination copy
  exists, and never outside `00-inbox/`.

## Approval
- Filing new items and creating notes: may proceed when destination is clear.
- Moving across protected areas, merging, or deleting: explicit approval required.
- Clearing filed inbox items: authorised by the approved triage table (see the scoped exception in
  `08-workflows/capture-and-classify/approval-policy.md`).

## Knowledge base
- `04-knowledge/` is operated per `04-knowledge/schema/SCHEMA.md`: Ingest, Query, Lint.
- `raw/` is immutable and git-ignored — read it, never edit it.
- The wiki layer is anonymous and shareable; generalise personal specifics before writing there.

## Mode behaviour
- **demo:** operate only on demo/sample material; dry-run proposed moves.
- **live:** real material permitted; destructive actions still require approval.
