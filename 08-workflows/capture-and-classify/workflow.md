# Workflow: capture-and-classify

## Trigger
User runs `/process-inbox`, or new items accumulate in `00-inbox/`.

## Inputs
See `inputs.md`.

## Stages
1. **Enumerate** — list items in `00-inbox/`.
2. **Classify** — apply the `capture-and-classify` skill and its `classification-rules.md`.
3. **Personal-zone routing** — route any personal item to `01-context/`, where your own data belongs.
4. **Propose** — present a triage table (item → destination → filename → flags).
5. **Approval** — wait for human approval. [APPROVAL POINT]
6. **Apply** — write each approved item to its destination, and record source → destination in the
   triage report. Durable reference material goes to `04-knowledge/raw/<type>/` and is then
   **ingested** per `04-knowledge/schema/SCHEMA.md` — the five-step Ingest (provenance page, topic
   pages, bundle and master indexes, log entry), not a plain file copy.
7. **Clear** — for each item whose destination copy is confirmed to exist, remove the `00-inbox/`
   copy. Flagged items, and any item whose destination copy cannot be confirmed, stay in
   `00-inbox/`. Report results: what was filed, what was cleared, what remains.

## Agents / skills
- Skill: `capture-and-classify`. Agent: `knowledge-librarian` (for large inboxes).
- Knowledge-bound material continues into the `/ingest` operation (`04-knowledge/schema/SCHEMA.md`).

## Data written
- Files written to their destinations, and the corresponding `00-inbox/` copies removed once those
  destinations are confirmed. A triage report in `09-outputs/drafts/`.

## External tools
- None. Filesystem only.

## Approval points
- Before any move (the Approval stage). Approving the triage table also authorises clearing the
  `00-inbox/` copies of the items it names, once their destination copies exist — see
  `approval-policy.md`. Any other deletion or overwrite still requires explicit approval.

## Failure handling
- Ambiguous destination → leave item in `00-inbox/` and flag it.
- Destination copy cannot be confirmed → leave the `00-inbox/` copy in place and report it.
- Any write error → stop, report, leave source untouched.

## Audit
- The triage report records source → destination for each item, with a timestamp, and marks which
  items were cleared and which remain flagged. It is written in the Apply stage, before anything is
  cleared, so the record outlives the inbox copy.

## Rollback
- Rollback runs from the **destination**, using the triage report's source → destination record:
  move the filed item back to `00-inbox/` under its original name, then re-run triage.
- The Apply → Clear order is what makes this safe: nothing leaves `00-inbox/` before its destination
  copy exists, so the content is never held in fewer than one place.
- For material that went through Ingest, the destination is `04-knowledge/raw/…`; the wiki pages
  derived from it are listed in that ingest's `log.md` entry and are reverted separately.
