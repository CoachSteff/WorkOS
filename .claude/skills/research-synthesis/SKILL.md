---
name: research-synthesis
description: Turn gathered sources into a concise, source-backed brief that separates facts from interpretation and states confidence. Use for evidence synthesis and briefing.
---

# Research Synthesis

## When to use
When you have a research question and some sources (or need to gather them) and want a decision-
useful brief with explicit uncertainty.

## Inputs
- A specific research question and scope.
- Sources or notes (or approval to gather them).
- `source-rubric.md` and `synthesis-template.md`.

## Procedure
1. Restate the question and scope; confirm if ambiguous.
2. Assess each source with `source-rubric.md` (relevance, credibility, recency); keep link + date.
3. Extract findings; label each **fact / interpretation / assumption**.
4. Cluster into themes; note agreements, conflicts, and gaps.
5. Draft using `synthesis-template.md`: answer first, then evidence, confidence, open questions,
   next actions, sources.
6. State overall confidence and what would change the conclusion.

## Outputs
A Markdown research brief (see `synthesis-template.md`), saved to `09-outputs/drafts/`.

## Context dependencies
- Read the narrowest relevant `01-context/` file only if the question depends on the user's
  situation. Keep reusable phrasing anonymous.

## Prohibited actions
- Presenting interpretation as fact; inventing sources; dropping dates/links.
- Publishing or sending without approval.

## Quality checklist
- [ ] Leads with a direct answer.
- [ ] Every non-obvious claim has a dated source.
- [ ] Facts / interpretations / assumptions labelled.
- [ ] Confidence stated; open questions listed.
- [ ] Ends with practical next actions.
