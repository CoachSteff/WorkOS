---
name: meeting-to-actions
description: Convert a meeting note into structured decisions and action items with owners and due dates. Use after a meeting to extract who-does-what-by-when.
---

# Meeting to Actions

## When to use
When a meeting note (or transcript) needs to become a clean list of decisions and trackable
action items.

## Inputs
- A meeting note or transcript (e.g. an example under `01-context/examples/`).
- `action-schema.json` for the action-item shape.

## Procedure
1. Read the note; identify attendees, decisions, actions, and open questions.
2. For each **action**, capture: description, owner, due date, status, and source (meeting + date).
   Conform to `action-schema.json`.
3. Separate **decisions** (settled) from **open questions** (unsettled).
4. Flag actions with external side effects (emails to send, things to publish) as
   **approval-required** — draft them but do not perform them.
5. Produce the structured output and propose where each action should be filed/tracked.

## Outputs
- A decisions list.
- An actions list matching `action-schema.json`.
- An open-questions list.
Saved to `09-outputs/drafts/` or attached to the relevant `03-projects/` item.

## Context dependencies
- Meeting notes with real attendees/clients live under `01-context/`; keep them there.

## Prohibited actions
- Sending, scheduling, or publishing any action without explicit approval.
- Inventing owners or due dates — mark unknowns as `null` and flag them.

## Quality checklist
- [ ] Every action has a description, owner (or flagged unknown), and due date (or flagged).
- [ ] Decisions vs. open questions separated.
- [ ] External side effects flagged approval-required, not performed.
- [ ] Output validates against `action-schema.json`.
