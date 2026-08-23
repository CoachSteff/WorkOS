---
name: decision-record
description: Capture a decision with its context, options, choice, and consequences as a dated record. Use when a choice is worth remembering and explaining later.
---

# Decision Record

## When to use
When a meaningful decision is made and future-you (or a collaborator) would want to know what was
decided, why, and what it ruled out.

## Inputs
- The decision, the context that prompted it, and the options considered.
- `decision-template.md`.

## Procedure
1. State the decision in one sentence.
2. Capture the context/problem that forced the choice.
3. List the options considered and their trade-offs.
4. Record the decision and the reasoning.
5. Note consequences: what becomes easier, harder, or is now ruled out.
6. Save as a dated record in `06-decisions/` using `decision-template.md`.

## Outputs
A Markdown decision record in `06-decisions/` named `YYYY-MM-DD-short-title.md`.

## Context dependencies
- If the decision involves real clients/people, keep those specifics in `01-context/` and
  reference them generically in the anonymous record if the record is meant to be shareable.

## Prohibited actions
- Rewriting history: never silently alter a past decision — add a new dated record that supersedes it.

## Quality checklist
- [ ] Decision stated in one sentence.
- [ ] Context and options captured.
- [ ] Reasoning explicit.
- [ ] Consequences (including what's ruled out) noted.
- [ ] Dated and filed in `06-decisions/`.
