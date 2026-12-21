#!/usr/bin/env python3
"""Verify the current input and prepare its still-open complement c+e!=0.

This program preserves all fourteen original equations and all twenty
original nonzero factors, and adds exactly the factor c+e. It performs no
elimination or saturation and does not determine the new patch's existence.
"""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

from agent_theory.verify_even_fixed_input import DEFAULT_INPUT, verify_input


ROOT = Path(__file__).resolve().parent


def main() -> None:
    source, verification = verify_input(DEFAULT_INPUT)
    prepared = copy.deepcopy(source)
    prepared["status"] = "OPEN, PREPARED ONLY: complement c+e!=0; no saturation, solution, or emptiness decision"
    prepared["nonzero_factors"].append("c + e")
    prepared["additional_nonzero_factors"] = ["c + e"]
    prepared["additional_factor_justification"] = (
        "R37 excludes e=-c under the original ten-root, form-rank-three, power-rank-four, "
        "full-relation and product-span hypotheses. The symmetry cases use the historical "
        "R34 result explicitly; the case c!=0,h!=d uses the separate R37 secant proof. "
        "This preparation script checks the input identities, not that lemma's proof."
    )
    prepared["source_input"] = {
        "relative_path": "inputs/r36_next_even_fixed_system.json",
        "sha256": verification["input_sha256"],
        "equations_unchanged": True,
        "original_open_factor_count": 20,
        "new_open_factor_count": 21,
    }
    prepared["next_test"] = (
        "Determine over QQ the saturation of the same fourteen-equation ideal by the "
        "listed twenty-one factors, including c+e. Provide a complete exact emptiness "
        "certificate or an exactly verified admissible characteristic-zero point/component. "
        "The complement c+e!=0 remains OPEN."
    )
    prepared["coverage_limit"] = (
        "Only the monic six-parameter even-fixed family on delta!=0 and c+e!=0. "
        "Delta=0, other rank patches, the last-two-form x^2-coefficient boundary charts, "
        "and the general seven-parameter configuration remain open. No pencil alternative "
        "from the independent R36-A audit is used as the next test."
    )
    assert prepared["seven_power_equations"] == source["seven_power_equations"]
    assert prepared["seven_product_equations"] == source["seven_product_equations"]
    assert prepared["nonzero_factors"][:20] == source["nonzero_factors"]
    assert prepared["nonzero_factors"][20:] == ["c + e"]
    assert len(prepared["nonzero_factors"]) == 21

    output_path = ROOT / "next_even_fixed_system.json"
    raw = (json.dumps(prepared, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    output_path.write_bytes(raw)
    certificate = {
        "status": "PASS: exact input audit and unchanged-equation preparation only; complement OPEN",
        "date": "2026-12-05",
        "source_input_sha256": verification["input_sha256"],
        "source_input_checks_passed": verification["checks_passed"],
        "preparation_assertions_passed": 5,
        "equations": 14,
        "old_open_factors": 20,
        "new_open_factors": 21,
        "only_added_factor": "c + e",
        "output_file": output_path.name,
        "output_sha256": hashlib.sha256(raw).hexdigest(),
        "not_performed": ["saturation", "elimination", "search for admissible points", "proof of emptiness of c+e!=0"],
    }
    certificate_path = ROOT / "next_test_preparation_certificate.json"
    certificate_path.write_text(json.dumps(certificate, indent=2, ensure_ascii=False) + "\n")
    print(f"PASS: {verification['checks_passed']} exact input checks plus five preparation assertions.")
    print("Prepared the same 14 equations with 21 open factors; only c+e was added.")
    print("The complement c+e!=0 and excluded chart boundaries remain OPEN.")


if __name__ == "__main__":
    main()
