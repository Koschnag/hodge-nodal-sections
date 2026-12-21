#!/usr/bin/env python3
"""Reproduce the finite R19 certificates, recording their precise scope.

The analytic proof is written in the accompanying Markdown notes. This runner
checks rational identities and coefficient algebra; it is not a proof assistant.
The Barnes program also performs explicitly labelled floating-point comparisons.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from fractions import Fraction
import hashlib
import importlib.metadata
import json
from pathlib import Path
import subprocess
import sys
import time
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
LOGS = BASE / "r19_logs"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_program(name: str) -> dict:
    start = time.monotonic()
    result = subprocess.run(
        [sys.executable, str(BASE / name)], cwd=BASE, capture_output=True,
        text=True, timeout=600, check=False,
    )
    stem = Path(name).stem
    stdout = LOGS / (stem + ".stdout.txt")
    stderr = LOGS / (stem + ".stderr.txt")
    stdout.write_text(result.stdout, encoding="utf-8")
    stderr.write_text(result.stderr, encoding="utf-8")
    item = {
        "program": name, "exit_code": result.returncode,
        "elapsed_seconds": round(time.monotonic() - start, 4),
        "source_sha256": digest(BASE / name),
        "stdout": str(stdout.relative_to(BASE)),
        "stderr": str(stderr.relative_to(BASE)),
    }
    if result.returncode:
        raise RuntimeError(f"{name} exited with {result.returncode}; see {stderr}")
    return item


def read_certificate(name: str) -> dict:
    return json.loads((BASE / name).read_text(encoding="utf-8"))


def main() -> None:
    LOGS.mkdir(exist_ok=True)
    programs = [
        "r19_wz_zertifikat.py", "r19_shift_zertifikat.py",
        "r19_polarisation.py", "r19_barnes_11.py", "r19_zyklen_versuch.py",
        "r19_spezialisierte_obstruktion.py",
    ]
    with ThreadPoolExecutor(max_workers=3) as executor:
        runs = list(executor.map(run_program, programs))
    wz = read_certificate("r19_wz_zertifikat.json")
    shift = read_certificate("r19_shift_zertifikat.json")
    norm = read_certificate("r19_polarisation_zertifikat.json")
    barnes = read_certificate("r19_barnes_11_zertifikat.json")
    geometry = read_certificate("r19_zyklen_zertifikat.json")
    assert wz["status"] == "PASS"
    assert wz["wz_residual"] == wz["classical_shift_contiguity_residual"] == "0"
    assert shift["all_checks_passed"] is True
    exact_shift_checks = sum(value == "0 (exact)" for value in shift.values())
    assert exact_shift_checks == 21
    assert norm["status"] == "all_exact_checks_passed"
    assert norm["phase_change_exp_i_pi_N_preserves_J"] is True
    assert norm["jet_Gram_differential_residual"] == [["0"] * 5 for _ in range(5)]
    assert barnes["exact_checks_passed"] is True
    assert geometry["status"] == "all_exact_assertions_passed"
    specialized = read_certificate("r19_spezialisierte_obstruktion_zertifikat.json")
    assert specialized["all_checks_passed"] is True
    specialized_count = sum(value == "0 (exact)" for value in specialized.values())
    assert specialized_count == 24
    assert specialized["complete_invariant_triple_counts"] == {
        "C3": 240, "C6_without_5": 20, "C6_with_5": 20,
    }
    cubic = read_certificate("r19_obstruktion_kubik.json")
    assert len(cubic["variables"]) == 120 and len(cubic["terms"]) == 280

    # Independent standard-library arithmetic in the established Betti basis.
    v = [23, 5, 7, -2, 2]
    gram = [
        [3, -29, -29, -29, -29],
        [-29, 3, 131, 419, 579],
        [-29, 131, 3, 131, 419],
        [-29, 419, 131, 3, 131],
        [-29, 579, 419, 131, 3],
    ]
    q = sum(Fraction(v[i] * gram[i][j] * v[j], 18)
            for i in range(5) for j in range(5))
    assert q == Fraction(579, 2)
    assert 486 * q == 27**2 * 193
    z11 = -Fraction(3, 4)**6
    norm11 = Fraction(1930, 384)**2 / (1 - z11)
    assert norm11 == Fraction(193, 9)
    z12 = Fraction(3, 5)**6
    norm12 = Fraction(2128, 375)**2 / (1 - z12)
    assert norm12 == Fraction(304, 9)
    assert (norm12 - Fraction(184, 9)) / 2 == Fraction(20, 3)

    proof_notes = [
        "r19_analytischer_versuch.md", "r19_wz_analytik_audit.md",
        "r19_barnes_11.md", "r19_barnes_norm_audit.md",
        "r19_zyklen_versuch.md", "r19_geometrie_audit.md",
        "r19_literatur_entscheidungen.md",
        "r19_auto_geometrie_audit.md", "r19_spezialisierte_obstruktion.md",
    ]
    manifest = {
        "round": "R19-M", "status": "all_checks_passed",
        "completed_at": datetime.now(ZoneInfo("Europe/Berlin")).isoformat(),
        "python": sys.version.split()[0],
        "dependencies": {p: importlib.metadata.version(p) for p in ("sympy", "mpmath")},
        "program_runs": runs, "exact_shift_residual_count": exact_shift_checks,
        "specialized_obstruction_exact_residual_count": specialized_count,
        "specialized_cubic": {
            "variables": 120, "monomials": 280, "coefficient_field": "QQ",
            "data_sha256": digest(BASE / "r19_obstruktion_kubik.json"),
            "scope": "Full second-jet condition on the chosen moduli slice; no assertion about higher orders or algebraicity.",
        },
        "independent_rational_checks": {
            "betti_vector": v, "geometric_norm": str(q),
            "scaled_norm": str(486 * q), "row11_polarization_norm": str(norm11),
            "row12_conditional_polarization_norm": str(norm12),
        },
        "proof_note_sha256": {name: digest(BASE / name) for name in proof_notes},
        "proof_scope": {
            "exact_programs": "WZ and contiguity recurrences, coefficient algebra, phase isometry, jet Gram identity, rational norms and finite geometric identities.",
            "written_proofs": "Normal convergence, Fourier argument, integrated generators, Barnes continuation, Hodge criterion and universal geometric arguments are written and independently internally reviewed.",
            "numerical": "The Barnes program also compares two formulas away from the zero and checks residuals at the candidate. These values are not used to prove vanishing.",
            "established_in_written_argument": "A particular rational primitive invariant (2,2)-class on the smooth Dwork sextic at psi=(4/3)*exp(i*pi/6), in the previously established geometric Betti marking.",
            "not_claimed": [
                "formal verification in a proof assistant",
                "external peer review or historical novelty",
                "algebraicity of the particular class",
                "Hodge property of candidate 12 or 13",
                "a counterexample or a proof of the general Hodge conjecture",
            ],
        },
    }
    target = BASE / "hodge_r19_manuell_prueflauf.json"
    target.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": manifest["status"], "manifest": target.name,
        "programs": [{"name": r["program"], "exit_code": r["exit_code"]} for r in runs],
        "exact_shift_checks": exact_shift_checks, "geometric_norm": str(q),
        "specialized_obstruction_exact_checks": specialized_count,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
