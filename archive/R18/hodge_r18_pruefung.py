#!/usr/bin/env python3
"""Reproduce the R18 finite checks and record their exact scope.

Default: run the YY, Barnes and geometric programs, then validate the stored
80/120-digit experiment and independently recompute its rational norms.
--numeric: also rerun that experiment. No run proves a special period is zero.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from fractions import Fraction
from functools import reduce
import hashlib
import importlib.metadata
import json
from math import gcd
from pathlib import Path
import subprocess
import sys
import time
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
LOGS = BASE / "r18_logs"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_program(name: str) -> dict:
    started = time.monotonic()
    result = subprocess.run(
        [sys.executable, str(BASE / name)], cwd=BASE, capture_output=True,
        text=True, timeout=600, check=False,
    )
    stdout = LOGS / (Path(name).stem + ".stdout.txt")
    stderr = LOGS / (Path(name).stem + ".stderr.txt")
    stdout.write_text(result.stdout, encoding="utf-8")
    stderr.write_text(result.stderr, encoding="utf-8")
    item = {
        "program": name, "exit_code": result.returncode,
        "elapsed_seconds": round(time.monotonic() - started, 4),
        "source_sha256": sha256(BASE / name),
        "stdout": str(stdout.relative_to(BASE)),
        "stderr": str(stderr.relative_to(BASE)),
    }
    if result.returncode:
        raise RuntimeError(f"{name} exited with {result.returncode}; see {stderr}")
    return item


def verify_stored_candidates() -> dict:
    path = BASE / "r18_betti_kandidaten_ergebnis.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["all_program_checks_passed"] is True
    assert data["independent_ode"]["certified_interval_enclosure"] is False
    expected = {
        "11": ([23, 5, 7, -2, 2], Fraction(579, 2), 27, 193),
        "12": ([157, 28, 20, -7, 10], Fraction(1824), 216, 19),
        "13": ([109, 7, -9, -9, 7], Fraction(1075, 18), 15, 129),
    }
    gram_numerators = [
        [3, -29, -29, -29, -29],
        [-29, 3, 131, 419, 579],
        [-29, 131, 3, 131, 419],
        [-29, 419, 131, 3, 131],
        [-29, 579, 419, 131, 3],
    ]
    computed = []
    for row, (v, norm, scale, d) in expected.items():
        q = sum(Fraction(v[i] * gram_numerators[i][j] * v[j], 18)
                for i in range(5) for j in range(5))
        assert q == norm
        assert 486 * q == scale * scale * d
        assert reduce(gcd, map(abs, v)) == 1
        recorded = next(x for x in data["exact_norm_checks"] if x["row"] == row)
        assert recorded["vector"] == v and Fraction(recorded["Q"]) == q
        computed.append({"row": row, "Q": str(q), "486Q": str(486 * q)})
    checks = data["numerical_checks"]
    assert {(x["row"], x["dps"]) for x in checks} == {
        (row, dps) for row in expected for dps in (80, 120)
    }
    for check in checks:
        assert check["candidate_vector"] == expected[check["row"]][0]
        # This checks recorded numerical output, not an enclosure of true values.
        assert 0 < float(check["computed_abs_period"]) < 1e-70
        assert 0 < float(check["computed_abs_derivative"]) < 1e-70
    return {
        "stored_result": path.name, "sha256": sha256(path),
        "exact_norms_recomputed_with_standard_library": computed,
        "six_numerical_records_consistent": True,
        "classification": "Floating-point evidence only; no exact zero proof.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--numeric", action="store_true",
                        help="rerun the separate 80/120-digit Betti experiment")
    args = parser.parse_args()
    LOGS.mkdir(exist_ok=True)
    programs = ["r18_yy_operator.py", "r18_barnes_bruecke.py",
                "r18_zyklen_entscheidungen.py"]
    # Independent checks write distinct certificates and distinct logs.
    with ThreadPoolExecutor(max_workers=3) as executor:
        runs = list(executor.map(run_program, programs))
    if args.numeric:
        runs.append(run_program("r18_betti_kandidaten.py"))
    yy = json.loads((BASE / "r18_yy_operator_zertifikat.json").read_text())
    barnes = json.loads((BASE / "r18_barnes_bruecke_zertifikat.json").read_text())
    geometry = json.loads((BASE / "r18_zyklen_zertifikat.json").read_text())
    assert yy["all_exact_checks_passed"] is True
    assert yy["exterior_square_identity_residual"] == ["0"] * 6
    assert yy["exterior_square_image_rank_at_z2"] == 5
    assert barnes["exact_checks_passed"] is True
    assert geometry["status"] == "all_exact_assertions_passed"
    candidate_check = verify_stored_candidates()
    manifest = {
        "round": "R18", "status": "all_checks_passed",
        "completed_at": datetime.now(ZoneInfo("Europe/Berlin")).isoformat(),
        "python": sys.version.split()[0],
        "dependencies": {p: importlib.metadata.version(p) for p in ("sympy", "mpmath")},
        "program_runs": runs,
        "betti_experiment_rerun_by_this_driver": args.numeric,
        "stored_betti_validation": candidate_check,
        "proof_scope": {
            "exact": "Rational operator identity, gamma/trigonometric coefficient algebra, polarization basis change, finite geometry checks, norms.",
            "written_proofs": "Barnes continuation, MUM/Pluecker arguments and universal geometric exclusions are written and independently reviewed, not formalized in a proof assistant.",
            "numerical": "Betti residuals, ODE continuation and Barnes special-value evaluations are ordinary floating point.",
            "not_proved": ["R(10^-6)=theta R(10^-6)=0", "special rational Hodge point", "algebraic cycle", "counterexample", "general Hodge conjecture"],
        },
    }
    target = BASE / "hodge_r18_prueflauf.json"
    target.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": manifest["status"], "manifest": target.name,
                      "programs": [{"name": r["program"], "exit_code": r["exit_code"]} for r in runs],
                      "numeric_rerun": args.numeric}, ensure_ascii=False))


if __name__ == "__main__":
    main()
