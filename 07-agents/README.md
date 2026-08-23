# 07-agents — portable agent specifications

Canonical, tool-independent agent definitions live here. They describe *what* each agent does,
its inputs, outputs, boundaries, and quality criteria — independent of any specific runtime.

Claude Code adapters under `.claude/agents/` are thin pointers to these specs and add
runtime-specific frontmatter (name, description, tools).

## Rules
- Every agent is **anonymous**: no names, companies, clients, emails, or personal preferences.
- When an agent needs personalisation, it reads the narrowest relevant file under `01-context/`
  — it never embeds user-specific data.
- Prefer specialised agents over one unrestricted general agent.

## Each agent folder
```
<agent-name>/
├── agent.md        purpose, responsibilities, method, boundaries, quality bar, failure modes
├── inputs.md       required and optional inputs
├── outputs.md      expected deliverables and format
├── policy.md       approval, safety, and context-access rules
├── examples/       anonymous illustrative examples
└── evaluations/    rubric(s) for judging output quality
```

Start from [`agent-template.md`](agent-template.md) when adding an agent.

## Agents
- **research-analyst** — source-backed research briefs; flags uncertainty.
- **knowledge-librarian** — captures, classifies, and files knowledge; keeps the OS tidy.
- **planner** — turns an objective into a structured plan, agenda, or outline.
- **quality-reviewer** — reviews deliverables against quality and anonymity standards.
