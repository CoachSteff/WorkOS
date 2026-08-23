# tests

Lightweight, runnable checks for the Work OS. They verify **structure**, **anonymity**, and
**routing/approval behaviour** — and are themselves anonymous (fixtures with personal-looking data
are generated at runtime in a temp dir, never committed here, so the privacy scan of `tests/`
stays clean). Standard library only; runs on macOS, Linux, and Windows.

## Run everything
```bash
python3 tests/run_tests.py
```
This runs:
1. `scripts/validate_structure.py` — the folder tree and required files exist.
2. `scripts/privacy_check.py` — the anonymous surface is clean.
3. `tests/privacy/test_privacy.py` — the scanner actually *detects* leaks (email, home path,
   protected term) and *refuses* to scan `01-context/` as the anonymous surface.

## Scenario docs (human-checked)
- `agents/` — anonymity expectations for agent specs and adapters.
- `skills/` — routing and approval expectations for skills/workflows.
