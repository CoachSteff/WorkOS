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
6. **Apply** — move approved items; report results.

## Agents / skills
- Skill: `capture-and-classify`. Agent: `knowledge-librarian` (for large inboxes).

## Data written
- Files moved from `00-inbox/` to their destinations. A triage report in `09-outputs/drafts/`.

## External tools
- None. Filesystem only.

## Approval points
- Before any move (the Approval stage). Deletion/overwrite always requires explicit approval.

## Failure handling
- Ambiguous destination → leave item in `00-inbox/` and flag it.
- Any write error → stop, report, leave source untouched.

## Audit
- The triage report records source → destination for each moved item, with a timestamp.

## Rollback
- Since originals are moved (not deleted), reverse a mis-file by moving the item back; the report
  provides the original path.
