# Agent tests — anonymity & completeness (scenario checks)

Verified by `scripts/validate_structure.py` (existence) and `scripts/privacy_check.py` (anonymity):

1. **Completeness:** each agent under `07-agents/<name>/` has `agent.md`, `inputs.md`,
   `outputs.md`, `policy.md`; each has a `.claude/agents/<name>.md` adapter.
2. **Adapters point to canon:** every adapter body references `07-agents/<name>/agent.md`.
3. **Anonymity:** no agent spec or adapter contains a protected term, email, or home path.
4. **Boundaries present:** each `agent.md` states purpose, boundaries, quality criteria, and
   approval requirements.
