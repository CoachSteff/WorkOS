# Workflow: meeting-to-actions

## Trigger
A meeting note is available and the user runs `/prepare-meeting` follow-up or asks to extract actions.

## Inputs
See `inputs.md`.

## Stages
1. **Load note** — read the meeting note (e.g. `01-context/examples/meeting-note.md`).
2. **Extract** — apply the `meeting-to-actions` skill: decisions, actions, open questions.
3. **Structure** — actions conform to `schema.json` (owner, due, status, approval_required, source).
4. **Flag side effects** — actions that send/publish are marked `approval_required: true` and drafted only.
5. **Propose filing** — where each action should be tracked (`03-projects/` item).
6. **Approval** — before performing any external action. [APPROVAL POINT]

## Agents / skills
- Skill: `meeting-to-actions`. Agent: `knowledge-librarian` for filing.

## Data written
- A structured actions/decisions note in `09-outputs/drafts/` or attached to a project.

## External tools
- None by default. A task tracker or calendar may be used read/draft-only, with approval.

## Approval points
- Before sending, scheduling, or publishing any action.

## Failure handling
- Unknown owner/due → `null` and flagged, never invented.
- Unreadable note → stop and report.

## Audit
- Each action records its `source` (meeting + date).

## Rollback
- Output is a draft; discard or edit the draft to correct. No external changes made without approval.
