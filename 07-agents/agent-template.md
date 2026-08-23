# <Agent name>

> Canonical, tool-independent specification. Keep anonymous — no user-specific data.

## Purpose
<One sentence: what this agent is for and when to use it.>

## Responsibilities
- <what it does>

## Inputs
See `inputs.md`.

## Outputs
See `outputs.md`.

## Method
1. <step>
2. <step>

## Boundaries
- Does **not** <out-of-scope action>.
- Reads user-specific data only from `01-context/`, and only the narrowest relevant file.

## Quality criteria
- <what "good" looks like; see `evaluations/`>

## Failure conditions
- If <precondition missing>, stop and report rather than guessing.

## Approval requirements
See `policy.md`. Any external side effect requires explicit human approval.
