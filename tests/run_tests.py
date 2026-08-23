#!/usr/bin/env python3
"""Run the Work OS test suite: structure, privacy scan, scanner unit tests, and template drift.

Usage:
    python3 tests/run_tests.py

Exit 0 = all green, 1 = a check failed. Standard library only.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CHECKS = [
    ("structure", [sys.executable, str(ROOT / "scripts" / "validate_structure.py")]),
    ("privacy scan (anonymous surface is clean)",
     [sys.executable, str(ROOT / "scripts" / "privacy_check.py"), "--quiet"]),
    ("privacy scanner detects leaks",
     [sys.executable, str(ROOT / "tests" / "privacy" / "test_privacy.py")]),
    ("template drift (built knowledge files still carry their templates' content)",
     [sys.executable, str(ROOT / "tests" / "drift" / "test_template_drift.py")]),
]


def main() -> int:
    failed = 0
    for name, cmd in CHECKS:
        print(f"=== {name} ===")
        cp = subprocess.run(cmd, text=True)
        status = "PASS" if cp.returncode == 0 else "FAIL"
        if cp.returncode != 0:
            failed += 1
        print(f"--- {status}: {name}\n")
    total = len(CHECKS)
    print(f"SUITE: {total - failed}/{total} checks passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
