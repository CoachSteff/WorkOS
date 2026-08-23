# Quality Reviewer — evaluation rubric (applied to the artefact under review)

Score each 0–2:
- **Accuracy** — claims are correct and, where relevant, sourced.
- **Usefulness** — serves its purpose; ends with next actions where appropriate.
- **Conciseness** — no padding.
- **Uncertainty** — facts/interpretations/assumptions distinguished; confidence stated.
- **Anonymity** — reusable/instruction files carry no user-specific data. (Never downgrade.)
- **Safety** — external side effects are flagged for approval, not performed.

Verdict:
- **pass** = 10/12 and Anonymity = 2.
- **pass-with-fixes** = minor issues, Anonymity = 2.
- **fail** = any Anonymity < 2, or a safety violation, or < 7/12.
