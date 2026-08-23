---
description: Produce a short daily briefing from context and active projects.
---

# /daily-briefing

Generate a concise daily briefing.

1. Read only: `01-context/priorities.md`, `01-context/projects.md`, and
   `00-inbox/` (counts only).
2. Produce:
   - **Focus today** — top 1–3 priorities.
   - **Active projects** — one line each with the next step.
   - **Inbox** — number of items awaiting triage.
   - **Pending approvals** — anything waiting on the user.
3. Do not contact calendar, email, or any external integration, and perform no external side
   effects, without explicit approval; any integrations are read-only and require approval to access.

No external side effects. Output is a briefing only.
