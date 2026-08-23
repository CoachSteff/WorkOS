---
description: Scan anonymous/instruction files for leaked personal or sensitive data.
---

# /privacy-check

> **Optional — a pre-share check, not daily hygiene.** Reach for this only before you share your
> instruction files, publish the template, or contribute upstream. Your own data under `01-context/`
> is never scanned and is not what this looks for.

Run the privacy scanner over the anonymous surface of the Work OS.

1. Run `python3 scripts/privacy_check.py`.
2. The scan inspects at least: `CLAUDE.md`, `README.md`, `.claude/`, `07-agents/`,
   `08-workflows/`, `05-templates/`, `tests/`.
3. It looks for emails, phone numbers, token-like strings, absolute home paths, configured
   protected names/terms, and private URLs.
4. It never scans `01-context/` as part of the anonymous surface (that folder is the personal zone).
5. Summarise findings with file + line and a suggested fix. Exit non-zero means issues were found.

Fix nothing automatically; propose fixes and ask before editing.
