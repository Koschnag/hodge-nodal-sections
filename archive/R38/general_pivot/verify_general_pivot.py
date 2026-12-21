#!/usr/bin/env python3
"""Exact supporting checks for the R38 universal standard-pivot lemma.

The proof is in general_pivot_proof.md. These identities audit its elementary
algebra; a finite symbolic run is not substituted for the proof.
"""

from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "inputs/r37_general_system.json"
checks = []


def verify(name: str, condition: bool, detail: str = "") -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append({"name": name, "passed": True, "detail": detail})


def zero(expr):
    return sp.expand(expr) == 0


# 1. Leading coefficients of a four-function Wronskian.
n = sp.symbols("n0:4")
falling = sp.Matrix(4, 4, lambda i, j: sp.prod(n[j] - r for r in range(i)))
vandermonde = sp.prod(n[j] - n[i] for i in range(4) for j in range(i + 1, 4))
verify("falling_factorial_determinant_is_vandermonde", zero(falling.det() - vandermonde))

# These finite arithmetic checks corroborate the inequalities proved in prose.
sequences = list(itertools.combinations(range(11), 4))
verify("distinct_degree_sequences_0_to_10", len(sequences) == 330)
max_degree = max(sum(s) - 6 for s in sequences)
verify("wronskian_degree_bound_28", max_degree == 28)
root_sequences = [s for s in sequences if s[3] >= 5]
bad_sequences = [s for s in root_sequences if s[2] >= 3]
verify("root_weight_at_least_two", min(sum(s) - 6 for s in root_sequences) == 2)
verify("bad_root_weight_at_least_three", min(sum(s) - 6 for s in bad_sequences) == 3)
verify("at_most_eight_bad_roots", max(k for k in range(11) if 20 + k <= 28) == 8)

# 2. Rank of a length-three jet survives a coordinate and line-bundle change.
u = sp.symbols("u")
alpha, beta = sp.symbols("alpha beta")
m0, m1, m2 = sp.symbols("m0 m1 m2")
F0, F1, F2 = sp.symbols("F0 F1 F2")
t_of_u = alpha * u + beta * u**2
unit = m0 + m1 * u + m2 * u**2
new_section = sp.expand(unit * (F0 + F1 * t_of_u + F2 * t_of_u**2))
jet_matrix = sp.Matrix([[m0, 0, 0], [m1, m0 * alpha, 0], [m2, m1 * alpha + m0 * beta, m0 * alpha**2]])
new_jet = sp.Matrix([new_section.coeff(u, i) for i in range(3)])
verify("jet_coordinate_and_unit_matrix", all(zero(e) for e in new_jet - jet_matrix * sp.Matrix([F0, F1, F2])))
verify("jet_transformation_determinant", zero(jet_matrix.det() - m0**3 * alpha**3))

# 3. Generic cofactor identity for a 3 x 4 matrix.
entries = sp.symbols("j0:12")
J = sp.Matrix(3, 4, entries)
cofactors = sp.Matrix([(-1)**i * J[:, [j for j in range(4) if j != i]].det() for i in range(4)])
verify("all_four_cofactor_kernel_identities", all(zero(e) for e in J * cofactors))

# 4. Exact coefficient convention in the prepared seven-parameter chart.
x, y = sp.symbols("x y")
b = sp.symbols("b1:5")
d = sp.symbols("d1:5")
quadrics = [x**2 + b[i] * x * y + d[i] * y**2 for i in range(4)]
powers = [sp.Poly(q**5, x, y) for q in quadrics]
head = sp.Matrix(3, 4, lambda row, col: powers[col].coeff_monomial(x**(10 - row) * y**row))
head_expected = sp.Matrix([[1] * 4, [5 * bi for bi in b], [5 * di + 10 * bi**2 for bi, di in zip(b, d)]])
verify("power_head_rows_0_1_2", head == head_expected)
f0_power = sp.Poly((x * y)**5, x, y)
verify("f0_power_vanishes_in_head", all(f0_power.coeff_monomial(x**(10 - i) * y**i) == 0 for i in range(3)))
verify("f0_power_supported_only_row_five", all(f0_power.coeff_monomial(x**(10 - i) * y**i) == int(i == 5) for i in range(11)))

standard_delta = head[:, [0, 1, 2]].det()
standard_delta_expected = 25 * (
    (b[1] - b[0]) * (d[2] - d[0] + 2 * b[2]**2 - 2 * b[0]**2)
    - (b[2] - b[0]) * (d[1] - d[0] + 2 * b[1]**2 - 2 * b[0]**2)
)
verify("standard_delta_closed_form", zero(standard_delta - standard_delta_expected))

data = json.loads(INPUT.read_text())
ell = sp.symbols("ell")
locals_dict = {str(s): s for s in [x, y, ell, *b, *d]}
prepared_delta = sp.sympify(data["delta"], locals=locals_dict)
normalization = {b[0]: -(1 + ell), d[0]: ell}
verify("prepared_input_standard_pivot_rows", data["pivot_rows"] == [0, 1, 2])
verify("prepared_input_standard_pivot_columns", data["pivot_columns"] == [1, 2, 3])
verify("prepared_input_delta_matches", zero(prepared_delta - standard_delta.subs(normalization)))
verify("first_quadric_normalization", zero(quadrics[0].subs(normalization) - (x - y) * (x - ell * y)))

# 5. Optional endpoint-pivot and fixed-coordinate eight-patch corollaries.
P = sp.Poly(x * y * sp.prod(quadrics), x, y)
verify("product_endpoint_and_first_coefficients", [P.coeff_monomial(x**(10 - i) * y**i) for i in [0, 1, 10]] == [0, 1, 0])
endpoint_head = sp.Matrix([[1] * 4, [5 * bi for bi in b], [di**5 for di in d]])
endpoint_delta_expected = 5 * (
    (b[1] - b[0]) * (d[2]**5 - d[0]**5)
    - (b[2] - b[0]) * (d[1]**5 - d[0]**5)
)
verify("endpoint_delta_closed_form", zero(endpoint_head[:, [0, 1, 2]].det() - endpoint_delta_expected))
verify("fixed_coordinate_remaining_eight_rows", [j for j in range(11) if j not in {0, 1, 5}] == [2, 3, 4, 6, 7, 8, 9, 10])

certificate = {
    "date": "2026-12-06",
    "status": "EXACT_SUPPORTING_CHECKS_PASSED; elementary proof supplied separately",
    "sympy_version": sp.__version__,
    "input_relative_to_package_root": str(INPUT.relative_to(HERE.parent)),
    "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
    "check_count": len(checks),
    "checks": checks,
    "main_conclusion": "At least two of the ten distinct roots have rank-three length-three jets; after relabeling and PGL2 normalization the prepared (0,1,2) by (1,2,3) pivot is nonzero.",
    "limitations": [
        "No claim that the pivot is nonzero in an arbitrary fixed original coordinate system.",
        "No Groebner or saturation calculation was performed here.",
        "No existence or emptiness result for the general seven-parameter system.",
        "No Hodge conjecture or unproved geometric lemma used."
    ]
}
(HERE / "general_pivot_certificate.json").write_text(json.dumps(certificate, indent=2, ensure_ascii=False) + "\n")
log = (
    f"PASS: {len(checks)} exact supporting checks\n"
    "Wronskian degree bound: 28; mandatory root weight: 20; bad roots <= 8\n"
    "Prepared standard delta: exact agreement\n"
)
(HERE / "verify_general_pivot.log").write_text(log)
print(log, end="")


if __name__ == "__main__":
    pass
