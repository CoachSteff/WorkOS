# Workflow: research-to-brief

## Trigger
User asks a research question, or runs research off a saved question (e.g.
`01-context/examples/research-question.md`).

## Inputs
See `inputs.md`.

## Stages
1. **Frame** — restate the question and scope; confirm if ambiguous. [APPROVAL POINT if scope unclear]
2. **Gather** — collect sources (WebSearch/WebFetch, which requires approval; otherwise use provided sources).
3. **Assess** — rate sources with the `research-synthesis` skill's `source-rubric.md`.
4. **Synthesise** — label facts/interpretations/assumptions; cluster into themes.
5. **Draft** — write the brief with `synthesis-template.md`; state confidence and open questions.
6. **Save** — to `09-outputs/drafts/`. Publishing/sending is a separate approval.

## Agents / skills
- Agent: `research-analyst`. Skill: `research-synthesis`. Reviewer: `quality-reviewer` (optional).

## Data written
- A research brief in `09-outputs/drafts/`.

## External tools
- Web research (read-only). External web research requires approval; nothing is published or sent without approval.

## Approval points
- Before any external web research.
- Before publishing or sending the brief.

## Failure handling
- Insufficient/contradictory sources → say so; do not force a conclusion.
- Ambiguous question → ask before searching.

## Audit
- Every claim traces to a dated source listed in the brief.

## Rollback
- Output is a draft; edit or discard. No external publication without approval.
