# 08-workflows — multi-step process definitions

Complete, portable specifications for repeatable multi-step processes. Each workflow names its
trigger, inputs, stages, the agents/skills it uses, data written, external tools, **approval
points**, failure handling, and rollback.

## Rules
- Workflows are **anonymous** — no user-specific data. Personalisation reads from `01-context/`.
- Every external side effect (send, publish, purchase, delete) is an explicit approval point and
  defaults to dry-run.
- No external integration is contacted without explicit approval.

## Each workflow folder
```
<workflow-name>/
├── workflow.md         trigger, stages, agents/skills, data, tools, approvals, failure, rollback
├── inputs.md           required and optional inputs
├── outputs.md          what it produces and where
├── approval-policy.md  which steps require human approval
├── schema.json         structured shape of the workflow's output
└── tests/              scenario checks
```

## Workflows
- **capture-and-classify** — triage inbox items to the right folders.
- **meeting-to-actions** — turn a meeting note into decisions and tracked actions.
- **research-to-brief** — turn a question + sources into a source-backed brief.
- **weekly-review** — the weekly cadence: review, plan, surface approvals.
