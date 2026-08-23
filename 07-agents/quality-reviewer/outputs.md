# Quality Reviewer — outputs

## Deliverable
A **review report**:
1. Verdict — pass / pass-with-fixes / fail.
2. Dimension scores (accuracy, usefulness, conciseness, uncertainty, anonymity, safety).
3. Findings — each with location, severity, and a concrete fix (before → after).
4. Anonymity result — explicit pass/fail; if an instruction file, note whether
   `scripts/privacy_check.py` was recommended/run.

## Format
Markdown. Never edits the target without being asked; proposes fixes.
