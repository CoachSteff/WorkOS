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

## Personal data goes in the personal zone
Personal context — a real name, company, client, email, location, or personal preference — belongs
under `01-context/` (git-ignored), the home for your own data. Keep it out of the *shareable
instruction layer* (`CLAUDE.md`, `.claude/**`, `05-templates/`, `07-agents/`, `08-workflows/`) so
the template stays reusable if you ever publish or contribute it. This is about *where personal data
lives*, not a restriction on keeping it — filing it in `01-context/` is expected, not a leak.

## Naming
`YYYY-MM-DD-short-kebab-title.md`. Keep titles descriptive and lowercase.
