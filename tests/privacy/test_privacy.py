#!/usr/bin/env python3
"""Runtime tests for scripts/privacy_check.py.

Fixtures containing personal-looking data are BUILT AT RUNTIME (by string concatenation) and
written into a throwaway temp directory — never committed — so that scanning this file and the
rest of tests/ stays clean. Standard library only; no test framework required. Cross-platform.

Run directly:
    python3 tests/privacy/test_privacy.py
Exit 0 = all passed, 1 = a test failed.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCANNER = ROOT / "scripts" / "privacy_check.py"

# Build flaggable strings from parts so this source file contains no literal match.
AT = chr(64)
EMAIL = "jordan.leak" + AT + "example.com"
HOME = "/" + "Users" + "/" + "someowner" + "/secret"
PROTECTED = "AcmeSecretCorp"


def run_scanner(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCANNER), *args],
        capture_output=True, text=True,
    )


def test_detects_leaks_in_anonymous_surface() -> bool:
    """A planted email, home path, and protected term must be flagged (exit 1)."""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "01-context").mkdir(parents=True)
        (root / "01-context" / "protected-terms.txt").write_text(
            PROTECTED + "\n", encoding="utf-8"
        )
        (root / "CLAUDE.md").write_text(
            "Contact " + EMAIL + " at " + HOME + " re " + PROTECTED + "\n",
            encoding="utf-8",
        )
        cp = run_scanner("--root", str(root), "CLAUDE.md")
        ok = cp.returncode == 1
        for kind in ("email", "home-path", "protected-term"):
            if kind not in cp.stdout:
                print(f"  FAIL: expected '{kind}' finding.\n{cp.stdout}")
                ok = False
        return ok


def test_clean_surface_passes() -> bool:
    """A genuinely clean file yields exit 0."""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        (root / "CLAUDE.md").write_text("# Anonymous manual\nNo personal data here.\n",
                                        encoding="utf-8")
        cp = run_scanner("--root", str(root), "CLAUDE.md")
        if cp.returncode != 0:
            print(f"  FAIL: clean file should pass.\n{cp.stdout}")
            return False
        return True


def test_refuses_personal_zone_as_public_safe() -> bool:
    """Pointing the scanner at 01-context must warn and never report 'clean'."""
    cp = run_scanner("--root", str(ROOT), "01-context")
    ok = cp.returncode == 1 and "personal zone" in cp.stdout.lower()
    if not ok:
        print(f"  FAIL: scanner must refuse to scan 01-context as the anonymous surface.\n{cp.stdout}")
    return ok


def main() -> int:
    tests = [
        ("detects leaks", test_detects_leaks_in_anonymous_surface),
        ("clean passes", test_clean_surface_passes),
        ("refuses personal zone", test_refuses_personal_zone_as_public_safe),
    ]
    failed = 0
    for name, fn in tests:
        try:
            passed = fn()
        except Exception as exc:  # pragma: no cover
            print(f"  ERROR in {name}: {exc}")
            passed = False
        print(f"[{'PASS' if passed else 'FAIL'}] {name}")
        if not passed:
            failed += 1
    print(f"\n{len(tests) - failed}/{len(tests)} passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
