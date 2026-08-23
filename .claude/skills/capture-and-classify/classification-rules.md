# Classification rules

Route by the item's primary nature. When two rules compete, prefer the more specific one; when
still unclear, leave it in `00-inbox/` and ask.

| If the item is... | Destination |
|---|---|
| Raw, unprocessed capture not yet triaged | `00-inbox/` (stays until classified) |
| User-specific: profile, priorities, clients, private examples, terminology | `01-context/` (git-ignored) |
| Fictional persona/sample data for demos | `01-context/demo/` |
| An ongoing responsibility with no end date | `02-areas/` |
| Work with a defined outcome and completion point | `03-projects/` (active / waiting / archive) |
| Durable reference knowledge or research notes | `04-knowledge/` |
| A reusable, anonymous document/agenda/template | `05-templates/` |
| A decision worth remembering, with rationale | `06-decisions/` |
| A portable agent specification | `07-agents/` |
| A multi-step process definition | `08-workflows/` |
| A finished or draft deliverable for others | `09-outputs/` (drafts / final) |
| Completed or stale material to retain but retire | `10-archive/` |

## Anonymity gate (always applies)
If an item contains a real name, company, client, email, location, or personal preference, it may
only be filed under `01-context/`. It must never enter `CLAUDE.md`, `.claude/**`,
`05-templates/`, `07-agents/`, or `08-workflows/`.

## Naming
`YYYY-MM-DD-short-kebab-title.md`. Keep titles descriptive and lowercase.
