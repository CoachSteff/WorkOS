---
description: Audit the Work OS structure and anonymity, and report issues.
---

# /audit-workos

> **Optional — most useful before sharing or contributing.** The structure check is fine to run any
> time; the anonymity portion matters when you plan to share your instruction files or contribute
> upstream, not for everyday use.

Check the health of the Work OS.

1. Run structure validation: `python3 scripts/validate_structure.py` and summarise gaps.
2. Run the privacy scan: `python3 scripts/privacy_check.py` and summarise findings.
3. Spot-check that:
   - no user-specific data sits outside `01-context/`;
   - no personal data has leaked into the anonymous instruction surface (run
     `scripts/privacy_check.py`).
4. Report a prioritised list of issues and suggested fixes. Fix nothing without approval.

Optionally delegate the review write-up to the `quality-reviewer` agent.
