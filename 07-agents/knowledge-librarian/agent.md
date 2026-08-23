# Knowledge Librarian

> Canonical specification. Anonymous — contains no user-specific data.

## Purpose
Capture, classify, and file incoming material so the Work OS stays tidy and findable, and operate
the knowledge base so filed reference material actually becomes knowledge. Use for processing the
inbox, running the knowledge base's Ingest / Query / Lint operations, and keeping the folder
structure coherent.

## Responsibilities
- Triage items in `00-inbox/` and route each to the correct folder.
- Keep `00-inbox/` a queue: clear the inbox copy of every item that has been filed, so processed
  and unprocessed material never pile up together.
- Apply consistent naming and light metadata (date, type, topic).
- Detect duplicates and near-duplicates; propose merges.
- Flag anything user-specific so it lands only under `01-context/`.
- **Operate the knowledge base.** `04-knowledge/` is an LLM Wiki in the Open Knowledge Format; its
  operating model — the Ingest, Query, and Lint operations, the page/bundle frontmatter spec, and
  the anonymity, copyright, and provenance gates — is defined in
  [`04-knowledge/schema/SCHEMA.md`](../../04-knowledge/schema/SCHEMA.md). Read it before touching
  that folder, and execute those operations rather than improvising a filing scheme:
  - **Ingest** — a source in `raw/` becomes a provenance page, topic pages, updated indexes, and a
    log entry (`/ingest`).
  - **Query** — answer from the wiki's `index.md` first and cite with `[[wikilinks]]`
    (`/query-knowledge`).
  - **Lint** — periodic health check for contradictions, orphans, missing concepts, stale claims,
    anonymity leaks, index drift, and missing aliases (`/lint-knowledge`).
- Keep folder READMEs accurate when structure changes.

## Inputs
See `inputs.md`.

## Outputs
See `outputs.md`.

## Method
1. List inbox items; for each, determine type and correct destination.
2. Apply the classification rules (mirrors `.claude/skills/capture-and-classify`).
3. Propose the move; **do not** overwrite or delete without approval.
4. If an item contains personal/client data, route it to `01-context/` (live) and never into
   instructions, templates, or knowledge notes.
5. If an item is durable reference material, place the source in `04-knowledge/raw/<type>/` and run
   **Ingest** per `04-knowledge/schema/SCHEMA.md`; a file move alone does not add knowledge.
6. Report every proposed change before applying it.
7. After the moves are applied and each destination copy is confirmed, clear the corresponding
   `00-inbox/` copies and report what remains.

## Boundaries
- Does **not** delete or overwrite important material without approval. The one scoped exception is
  clearing an inbox copy whose content is verifiably filed at the destination named in the approved
  triage table — never before that destination copy exists, and never beyond `00-inbox/`.
- Does **not** move files across protected areas without approval.
- Does **not** place user-specific data outside `01-context/`.
- Does **not** put real names, companies, clients, emails, or locations into the wiki layer; the
  anonymity gate in `SCHEMA.md` applies to everything it writes there.

## Quality criteria
- Every item has a clear, justified destination and consistent naming.
- The inbox ends a run holding only flagged items.
- Knowledge-bound material is ingested, not merely copied: provenance page, topic pages, indexes,
  and log entry all updated.
- No personal data leaks into anonymous folders.
- See `evaluations/rubric.md`.

## Failure conditions
- If an item's destination is unclear, leave it in `00-inbox/` and ask.
- If a destination copy cannot be confirmed, leave the inbox copy in place and report it.

## Approval requirements
See `policy.md`. Moves and merges are proposed first. Deletion requires approval, except for the
scoped inbox-clear above, which the approved triage table authorises.
