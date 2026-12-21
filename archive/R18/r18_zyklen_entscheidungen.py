#!/usr/bin/env python3
"""Exact finite checks supporting the written R18 geometric exclusions.

These are not a parameter search and do not replace the universal proofs.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def compositions(total: int, length: int):
    if length == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - length + 2):
        for tail in compositions(total - first, length - 1):
            yield (first, *tail)


def main() -> None:
    p, q, r = sp.symbols("p q r")
    k2 = sp.Matrix([[0, p**6], [p**6, 0]])
    k3 = sp.Matrix([[0, p**6, q**6], [p**6, 0, r**6], [q**6, r**6, 0]])
    det2 = sp.factor(k2.det())
    det3 = sp.factor(k3.det())
    assert det2 == -(p**12)
    assert det3 == 2 * p**6 * q**6 * r**6

    # Coefficients in the basis s0*t0, s0*t1, s1*t0, s1*t1.
    forms = [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
        [1, 1, 1, 1],
        [1, 3, 2, 6],
    ]
    rank = sp.Matrix(forms).rank()
    assert rank == 4
    rank_one = [sp.Matrix([[a, b], [c, d]]).det() == 0 for a, b, c, d in forms]
    assert all(rank_one)
    pairs_nonproportional = all(
        sp.Matrix([forms[i], forms[j]]).rank() == 2
        for i in range(6)
        for j in range(i + 1, 6)
    )
    assert pairs_nonproportional

    # The central exponent group is distinguished and listed first.
    # These are necessary patterns only: not every pattern is realizable.
    necessary_patterns = []
    for length in range(1, 7):
        for multiplicities in compositions(6, length):
            if all(m >= 2 for m in multiplicities[1:]):
                necessary_patterns.append(list(multiplicities))
    assert len(necessary_patterns) == 8
    assert max(map(len, necessary_patterns)) == 3
    affine_bounds = [0 if len(m) == 1 else len(m) - 2 for m in necessary_patterns]
    assert max(affine_bounds) == 1
    assert max(n // 2 for n in range(1, 6)) == 2

    result = {
        "status": "all_exact_assertions_passed",
        "sympy_version": sp.__version__,
        "scope": {
            "quadric": "smooth quadric; every nonzero restricted coordinate is a decomposable (1,1) form",
            "quadric_parameter": "all finite complex psi",
            "toric": "monomial maps from a whole torus in the fixed Dwork coordinates",
            "toric_parameter": "psi != 0",
            "not_claimed": [
                "absence of arbitrary quadrics",
                "absence of arbitrary projective transforms of toric surfaces",
                "absence of monomial covers from Fermat hypersurfaces",
                "new nonzero invariant algebraic cycle",
            ],
        },
        "support_two_determinant": str(det2),
        "support_three_determinant": str(det3),
        "six_direction_example": {
            "coefficient_rows": forms,
            "linear_span_rank": rank,
            "all_bilinear_forms_rank_one": all(rank_one),
            "all_pairs_nonproportional": pairs_nonproportional,
            "is_example_on_dwork": False,
        },
        "toric_necessary_patterns_central_group_first": necessary_patterns,
        "toric_max_necessary_direction_count": 3,
        "toric_max_affine_dimension_bound": 1,
        "checks_are_not_a_substitute_for": "the universal proofs in r18_zyklen_entscheidungen.md",
    }
    output = Path(__file__).with_name("r18_zyklen_zertifikat.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
