---
name: planning
description: Turn an objective into a structured, actionable plan — project plan, meeting agenda, document outline, or initiative roadmap. Use to sequence a goal into executable steps with owners, estimates, and a definition of done.
---

# Planning

## When to use
When a goal needs to become a concrete plan a person can execute: a project plan, a time-boxed
meeting agenda, a document outline, or an initiative roadmap.

## Inputs
- Objective, audience/stakeholders, scope, deadline or duration, constraints.
- Optional context reference under `01-context/`.
- `plan-template.md` and `quality-rubric.md`.

## Procedure
1. Clarify objective, audience/stakeholders, scope, and deadline/duration; confirm if any are missing.
2. Define the outcome and a concrete success check.
3. Draft the structure using `plan-template.md`:
   - **project/initiative** → phases and milestones;
   - **meeting** → time-boxed agenda blocks;
   - **document** → a section outline.
4. Sequence the steps; note dependencies, owners, and effort/time estimates.
5. Add risks, assumptions, and open questions; state a clear definition of done.
6. Self-check against `quality-rubric.md` before delivering.

## Outputs
A Markdown plan (see `plan-template.md`) in `09-outputs/drafts/`; reusable skeletons may go to
`05-templates/plans/` (anonymous).

## Context dependencies
- Read only the narrowest relevant `01-context/` file; keep reusable plans anonymous.

## Prohibited actions
- Fabricating constraints, owners, or deadlines.
- Committing people, scheduling, sending, or publishing without approval.

## Quality checklist
- [ ] Every step has a purpose; sequence and dependencies are explicit.
- [ ] Estimates are realistic; for a meeting, timings sum to the duration.
- [ ] Success and definition-of-done are checkable.
- [ ] Reusable parts contain no user-specific data.
