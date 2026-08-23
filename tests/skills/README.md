# Skill / workflow tests — routing & approval (scenario checks)

1. **Anonymity gate:** an inbox item with user-specific data routes to `01-context/`, never to
   `04-knowledge/`, `05-templates/`, `07-agents/`, or `08-workflows/`
   (see `.claude/skills/capture-and-classify/classification-rules.md`).
2. **Approval gate:** `meeting-to-actions` marks any send/publish action `approval_required: true`
   and drafts it rather than performing it.
3. **No side effects by default:** no workflow contacts an external integration or performs an
   external side effect without explicit approval.
4. **Weekly plan:** `weekly-review` yields 3–5 next-week priorities, each with a first step.
