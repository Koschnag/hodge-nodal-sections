#!/usr/bin/env python3
"""Reproduce the two exact R17 algebraic checks and retain their actual output.

This is a test runner, not a formal proof of Katz, Pila--Wilkie or the
analytic/geometric arguments. See hodge_r17_forschungsbericht.md and the notes.
Run with: python3 hodge_r17_pruefung.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
from datetime import datetime, timezone


ROOT = Path(__file__).resolve().parent
CASES = (
    ("r17_perioden_zaehlung.py", "r17_perioden_zaehlung_zertifikat.json"),
    ("r17_spezielle_flaechen.py", "r17_spezielle_flaechen_zertifikat.json"),
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    logs = ROOT / "r17_logs"
    logs.mkdir(exist_ok=True)
    started = datetime.now(timezone.utc).isoformat()
    results = []
    for program, certificate in CASES:
        path = ROOT / program
        run = subprocess.run(
            [sys.executable, str(path)], cwd=ROOT, capture_output=True,
            text=True, timeout=120, check=False,
        )
        stdout_path = logs / f"{path.stem}.stdout.txt"
        stderr_path = logs / f"{path.stem}.stderr.txt"
        stdout_path.write_text(run.stdout, encoding="utf-8")
        stderr_path.write_text(run.stderr, encoding="utf-8")
        passed = False
        error = None
        if run.returncode == 0:
            try:
                emitted = json.loads(run.stdout)
                saved = json.loads((ROOT / certificate).read_text(encoding="utf-8"))
                passed = (
                    emitted == saved
                    and saved.get("all_exact_assertions_passed") is True
                    and saved.get("round") == "R17"
                )
            except (OSError, ValueError) as exc:
                error = str(exc)
        results.append({
            "program": program,
            "program_sha256": sha256(path),
            "exit_code": run.returncode,
            "stdout": str(stdout_path.relative_to(ROOT)),
            "stderr": str(stderr_path.relative_to(ROOT)),
            "certificate": certificate,
            "certificate_sha256": sha256(ROOT / certificate)
                if (ROOT / certificate).exists() else None,
            "output_matches_success_certificate": passed,
            "error": error,
        })
        print(f"{program}: exit={run.returncode}, certificate_passed={passed}")
    all_passed = all(r["exit_code"] == 0 and r["output_matches_success_certificate"]
                     for r in results)
    record = {
        "round": "R17",
        "started_at_utc": started,
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": platform.python_version(),
        "programs": results,
        "all_passed": all_passed,
        "scope": "Exact symbolic interfaces; no formalization of external theorems or full analytic proofs.",
    }
    (ROOT / "hodge_r17_prueflauf.json").write_text(
        json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"all_passed={all_passed}")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
