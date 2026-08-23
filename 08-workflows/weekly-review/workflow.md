# Workflow: weekly-review

## Trigger
The weekly cadence, or user runs `/weekly-review`.

## Inputs
See `inputs.md`.

## Stages
1. **Inbox** — triage `00-inbox/` (via capture-and-classify) or list what remains. [APPROVAL POINT for moves]
2. **Projects** — for each active project: status, next step, blockers.
3. **Priorities** — compare against `01-context/priorities.md`; note drift.
4. **Decisions** — file any decisions made this week (via decision-record).
5. **Plan** — 3–5 focused priorities for next week with first steps.
6. **Approvals** — list anything waiting on the user; do not act.

## Agents / skills
- Skill: `weekly-review` (+ `capture-and-classify`, `decision-record`).

## Data written
- A weekly-review note in `09-outputs/drafts/YYYY-MM-DD-weekly-review.md`.
- Any inbox moves (after approval) and decision records in `06-decisions/`.

## External tools
- None by default. A tracker/calendar may be read read-only, with approval.

## Approval points
- Before moving inbox items; before any external action listed under "Approvals".

## Failure handling
- Missing priorities file → note it and proceed with what's available.

## Audit
- The review note is dated and records project statuses and decisions filed.

## Rollback
- The review is a note; edit or discard. Inbox moves reversible per capture-and-classify.
