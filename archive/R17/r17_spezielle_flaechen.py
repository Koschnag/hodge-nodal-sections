#!/usr/bin/env python3
"""Exact algebraic interfaces for the restricted P3 irreducibility theorem.

The general irreducibility proof is in r17_spezielle_flaechen.md.
No numerical recognition or Hodge-conjecture assumption is used.
"""
import itertools
import json
from pathlib import Path
import sympy as sp

u, v, w, t = sp.symbols("u v w t")
A, B, C, q = sp.symbols("A B C q", nonzero=True)
variables = (u, v, w, t)

def partitions(n, length, lower=1):
    if length == 0:
        if n == 0:
            yield ()
        return
    for first in range(lower, n+1):
        for tail in partitions(n-first, length-1, first):
            yield (first,)+tail

types = {n: list(partitions(n, 4)) for n in (4, 5, 6)}
assert types == {
    4: [(1, 1, 1, 1)],
    5: [(1, 1, 1, 2)],
    6: [(1, 1, 1, 3), (1, 1, 2, 2)],
}
grouping_counts = {
    "six_nonzero_type_2211": int(sp.binomial(6, 4)*3),
    "six_nonzero_type_3111": int(sp.binomial(6, 3)),
    "five_nonzero_type_2111": int(6*sp.binomial(5, 2)),
    "four_nonzero_type_1111": int(sp.binomial(6, 2)),
}
assert list(grouping_counts.values()) == [45, 20, 60, 15]

def analyze(multiplicities, diagonal):
    monomial = sp.prod(x**m for x, m in zip(variables, multiplicities))
    F = sum(a*x**6 for a, x in zip(diagonal, variables))-C*monomial
    gradient = [sp.diff(F, x) for x in variables]
    for i, x in enumerate(variables):
        assert sp.expand(
            x*gradient[i]-(6*diagonal[i]*x**6
                           -multiplicities[i]*C*monomial)
        ) == 0
    assert sp.expand(sum(x*g for x, g in zip(variables, gradient))-6*F) == 0
    # t=1 at a toric critical point gives q=6 and xi^6=mi/Ai.
    sixth_powers = [sp.Rational(multiplicities[i])/diagonal[i] for i in range(3)]
    monomial_sixth_power = sp.prod(
        sixth_powers[i]**multiplicities[i] for i in range(3)
    )
    C_sixth_power = sp.factor(6**6/monomial_sixth_power)
    # Actual multiplicity of the phase map mu6^3 -> mu6.
    counts = [0]*6
    for phases in itertools.product(range(6), repeat=3):
        residue = sum(a*b for a, b in zip(multiplicities[:3], phases)) % 6
        counts[residue] += 1
    assert counts == [36]*6
    # Verify the logarithmic Hessian formula algebraically before specializing.
    log_hessian = sp.Matrix([
        [variables[i]*sp.diff(variables[j]*gradient[j], variables[i])
         for j in range(3)] for i in range(3)
    ])
    expected_log_hessian = sp.Matrix([
        [(36*diagonal[i]*variables[i]**6 if i == j else 0)
         -C*monomial*multiplicities[i]*multiplicities[j]
         for j in range(3)] for i in range(3)
    ])
    assert (log_hessian-expected_log_hessian).applyfunc(sp.expand) == sp.zeros(3)
    m = sp.Matrix(multiplicities[:3])
    reduced_hessian = q*(6*sp.diag(*multiplicities[:3])-m*m.T)
    determinant = sp.factor(reduced_hessian.det())
    return {
        "polynomial": str(F),
        "multiplicities": list(multiplicities),
        "sixth_powers_at_t_1": [str(s) for s in sixth_powers],
        "C_power_6_for_singularities": str(C_sixth_power),
        "phase_fiber_sizes": counts,
        "log_hessian_determinant": str(determinant),
    }

case22 = analyze((2, 2, 1, 1), (A, B, 1, 1))
case31 = analyze((3, 1, 1, 1), (A, 1, 1, 1))
assert case22["C_power_6_for_singularities"] == str(2916*A**2*B**2)
assert case31["C_power_6_for_singularities"] == str(1728*A**3)
assert case22["log_hessian_determinant"] == str(144*q**3)
assert case31["log_hessian_determinant"] == str(108*q**3)

# Degenerate diagonal coefficients: check primality interfaces for every B,
# including B=0. The polynomial proof uses the displayed unit coefficients.
N22 = B*v**6+w**6+t**6
assert sp.Poly(N22.subs(w, 0), v, t).coeff_monomial(t**6) == 1
assert sp.Poly(N22.subs(v, 0), w, t).coeff_monomial(w**6) == 1
assert sp.Poly(N22.subs(t, 0), v, w).coeff_monomial(w**6) == 1
assert sp.gcd(N22, v**2*w*t) == 1
assert sp.gcd(N22.subs(B, 0), v**2*w*t) == 1
N31 = v**6+w**6+t**6
assert sp.Poly(N31.subs(v, 0), w, t).coeff_monomial(w**6) == 1
assert sp.gcd(N31, v*w*t) == 1

# Test the boundary line in the doubly degenerate case: this records why a
# finite-singular-locus argument alone would not have covered that case.
F00 = w**6+t**6-C*u**2*v**2*w*t
assert F00.subs({w: 0, t: 0}) == 0
assert all(sp.diff(F00, x).subs({w: 0, t: 0}) == 0 for x in variables)

# Geometric example x1=x0, x3=2x2.
psi6 = sp.Rational(4225, 256)
assert psi6 != 1
assert 12**6*psi6 == 2916*2**2*65**2
assert sp.Rational(65, 16)**2 == psi6

result = {
    "round": "R17",
    "scope": "Only linear P3 spaces whose coordinate restrictions have four proportionality directions.",
    "sympy_version": sp.__version__,
    "four_direction_partitions": {str(n): [list(p) for p in x] for n, x in types.items()},
    "coordinate_grouping_counts": grouping_counts,
    "type_2211": case22,
    "type_3111": case31,
    "valuation_obstruction": {
        "quadratic": "w-adic valuation of (B*v^6+w^6+t^6)/(C*v^2*w*t) is -1 for every B",
        "cubic": "v-adic valuation of (v^6+w^6+t^6)/(C*v*w*t) is -1",
        "primitive_polynomial_checks": True,
        "doubly_degenerate_singular_line_recorded": True,
    },
    "smooth_ambient_example": {
        "linear_space": "x1=x0, x3=2*x2",
        "psi_cubed": "65/16",
        "psi_sixth_power": str(psi6),
        "ambient_smooth": True,
        "section_nodes": 36,
        "section_irreducible": "Proved in the note, not inferred from a finite factorization search.",
    },
    "all_exact_assertions_passed": True,
    "limits": [
        "No classification of arbitrary linear P3 spaces.",
        "No exclusion of all quadrics or all cubic surfaces on the Dwork fourfold.",
        "No new nonzero invariant primitive algebraic class was constructed.",
    ],
}
if __name__ == "__main__":
    destination = Path(__file__).with_name("r17_spezielle_flaechen_zertifikat.json")
    destination.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
