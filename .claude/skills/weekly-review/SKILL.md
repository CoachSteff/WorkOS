---
name: weekly-review
description: Run a structured weekly review across inbox, projects, priorities, and decisions, ending with a focused plan for the coming week. Use for the weekly cadence.
---

# Weekly Review

## When to use
On the weekly cadence, or whenever the Work OS needs a reset and a clear plan for the next week.

## Inputs
- Current `00-inbox/`, `03-projects/`, and the active priorities under `01-context/`.

## Procedure
1. **Clear the inbox** — triage each item (via capture-and-classify) or list what remains.
2. **Review projects** — for each active project: status, next step, any blockers.
3. **Check priorities** — compare against `01-context/priorities.md`; note drift.
4. **Capture decisions** — file any decisions made this week (via decision-record).
5. **Plan next week** — 3–5 focused priorities and their first concrete steps.
6. **Flag approvals** — list anything waiting on the user (sends, publishes, deletions).

## Outputs
A Markdown weekly-review note in `09-outputs/drafts/` (or `04-knowledge/` if kept as a log):
inbox status, project statuses, priority drift, decisions, next-week plan, pending approvals.

## Context dependencies
- Reads priorities/projects from `01-context/`. Keeps personal data in place.

## Prohibited actions
- Performing any flagged external action; the review only *lists* them for approval.
- Contacting external integrations or performing external side effects without approval.

## Quality checklist
- [ ] Inbox triaged or remaining items listed.
- [ ] Every active project has a next step.
- [ ] Next-week plan has 3–5 priorities with first steps.
- [ ] Pending approvals surfaced, not acted on.
