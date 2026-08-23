---
description: Triage everything in 00-inbox and route it to the right folders.
---

# /process-inbox

Process `00-inbox/` end to end.

1. For each inbox item, apply the `capture-and-classify` skill:
   - determine type and destination via `classification-rules.md`;
   - route any personal data to the personal zone (`01-context/`);
   - detect duplicates.
2. Present a triage table (item → destination → filename → flags) and **ask for approval** before
   moving anything.
3. After approval, apply moves; never delete or overwrite without explicit confirmation.
4. Report what changed and what remains in the inbox.

Delegates heavy triage to the `knowledge-librarian` agent when the inbox is large.
