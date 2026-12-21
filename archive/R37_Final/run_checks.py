#!/usr/bin/env python3
"""Reproduce R37's exact certificates and the prepared next system.

Run from any directory: python3 /path/to/hodge_r37/run_checks.py
The first twelve jobs check mathematical identities. The thirteenth only
reconstructs the next problem; it does not solve that problem.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

import sympy

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "final_checks"
JOBS = [
    ("01_compact_reconstruction", "agent_parity/verify_compact_reconstruction.py"),
    ("02_opposite_middle", "agent_audit/verify_opposite_middle.py"),
    ("03_opposite_endpoints", "agent_audit/verify_opposite_endpoints.py"),
    ("04_finite_and_remainder", "agent_elimination/verify_finite_and_remainder.py"),
    ("05_generic_cross_audit", "agent_parity/verify_generic_cross_audit.py"),
    ("06_plane_reconstruction", "root_analysis/reconstruct_plane_system.py"),
    ("07_generic_even", "agent_audit/verify_generic_even.py"),
    ("08_plane_and_octic_certificates", "agent_elimination/verify_generic_elimination.py"),
    ("09_lowdegree_certificates", "agent_parity/verify_lowdegree_certificates.py"),
    ("10_zero_gap_boundary", "agent_audit/verify_zero_odd_gap_boundary.py"),
    ("11_nonmonic_boundary", "root_boundary/verify_nonmonic_even_fixed.py"),
    ("12_invariant_obstruction", "agent_parity/invariant_obstruction.py"),
    ("13_next_system_preparation_only", "agent_audit/verify_general_next_source.py"),
]


def run_job(job: tuple[str, str]) -> dict:
    name, relative = job
    command = [sys.executable, str(ROOT / relative)]
    started = time.monotonic()
    log = OUT / (name + ".log")
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    with log.open("w", encoding="utf-8") as handle:
        result = subprocess.run(command, cwd=ROOT, env=environment,
                                stdout=handle, stderr=subprocess.STDOUT,
                                check=False)
    status = result.returncode == 0
    answer = {
        "name": name,
        "script": relative,
        "status": "PASS" if status else "FAIL",
        "returncode": result.returncode,
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "log": str(log.relative_to(ROOT)),
        "script_sha256": hashlib.sha256((ROOT / relative).read_bytes()).hexdigest(),
        "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest(),
        "claim": "next-system construction only" if name.startswith("13_")
                 else "exact mathematical identity checks",
    }
    print(f"{answer['status']}: {name} ({answer['elapsed_seconds']} s)", flush=True)
    return answer


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resume-completed-mathematics", action="store_true",
                        help="Reuse the twelve recorded successful mathematical jobs after verifying their script and log hashes; run the independent next-system checker.")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    started = time.monotonic()
    results = []
    jobs = JOBS
    resume_receipt = None
    if args.resume_completed_mathematics:
        resume_receipt = json.loads((OUT / "completed_mathematical_jobs.json").read_text())
        assert resume_receipt["mathematical_jobs_completed"] == 12
        results = resume_receipt["results"]
        assert len(results) == 12
        for expected, result in zip(JOBS[:12], results):
            assert (result["name"], result["script"]) == expected
            assert result["status"] == "PASS" and result["returncode"] == 0
            assert hashlib.sha256((ROOT / result["script"]).read_bytes()).hexdigest() == result["script_sha256"]
            assert hashlib.sha256((ROOT / result["log"]).read_bytes()).hexdigest() == result["log_sha256"]
        jobs = JOBS[12:]
        print("PASS: resumed twelve completed mathematical jobs; all script and log hashes match.", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        futures = {executor.submit(run_job, job): job for job in jobs}
        for future in concurrent.futures.as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda result: result["name"])
    passed = all(result["status"] == "PASS" for result in results)
    summary = {
        "iteration": "R37-M",
        "status": "PASS" if passed else "FAIL",
        "python": platform.python_version(),
        "sympy": sympy.__version__,
        "mathematical_check_programs": 12,
        "preparation_only_programs": 1,
        "all_13_programs_passed": passed,
        "elapsed_seconds": round(time.monotonic() - started, 3),
        "scope": "Exact rational polynomial checks; not a formal proof-assistant verification. R34/R36 are retained prior theorem dependencies, not re-proved by this driver.",
        "next_problem_status": "Prepared only; no general existence or emptiness result.",
        "preparation_check_method": "Independent exact convolution and reconstruction of the stored polynomials; the generator remains available separately.",
        "resumed_completed_mathematics": bool(resume_receipt),
        "results": results,
    }
    if resume_receipt:
        summary["initial_preparation_regeneration"] = resume_receipt["initial_preparation_regeneration"]
        summary["timing_note"] = "elapsed_seconds measures this resume invocation only; each mathematical result records its original completed job time."
    (ROOT / "verification_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"R37 FINAL: {summary['status']}; {len(results)} programs; "
          f"{summary['elapsed_seconds']} s", flush=True)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
