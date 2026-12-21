#!/usr/bin/env python3
"""Independent exact R16 audit; no numerical recognition or HC assumption.

The analytic endpoint arguments, CDK and the transcendence theorem are
mathematical inputs documented in hodge_r16_forschungsbericht.md.
This script verifies their algebraic interfaces, not those external theorems.
"""
import json
from pathlib import Path
import sympy as sp

y, p, kappa = sp.symbols("y p kappa")
A, C, z = sp.symbols("A C z")
qvar = sp.symbols("qvar")

# Independently derive the series using only the necessary terms of u and v.
# y=psi/d1, kappa=d1**6. The omitted terms first affect orders beyond p**5.
c = [
    sp.Rational((m + 1)**5, sp.prod(m + j for j in range(2, 7)))
    for m in range(5)
]
u = 1/(18*y**2) + sp.Rational(4, 3)*y**2 + (c[0]-c[2])*kappa*y**4/18
v = 1/y + 8*y + (c[1]-c[2])*kappa*y**5
p_y = sp.series(sp.diff(v, y)/sp.diff(u, y), y, 0, 9).removeO().expand()
z_y = sp.series(2*(v-p_y*u), y, 0, 7).removeO().expand()
b3, b5, b7 = sp.symbols("b3 b5 b7")
inverse = p/9 + b3*p**3 + b5*p**5 + b7*p**7
residual = sp.series(p_y.subs(y, inverse)-p, p, 0, 9).removeO().expand()
solution = sp.solve([residual.coeff(p, n) for n in (3, 5, 7)],
                    (b3, b5, b7), dict=True)[0]
inverse = inverse.subs(solution)
z_p = sp.series(z_y.subs(y, inverse), p, 0, 7).removeO().expand()
expected = (
    9/p + sp.Rational(16, 9)*p + sp.Rational(40, 729)*p**3
    + (sp.Rational(640, 59049)-sp.Rational(7, 34012224)*kappa)*p**5
)
assert sp.expand(z_p-expected) == 0
assert sp.diff(z_p.coeff(p, 5), kappa) == -sp.Rational(7, 34012224)

# Rational projective coordinate changes, checked in both directions.
C_p = -(1+p)/(1-p)
A_pz = 2*(z-sp.Rational(29, 3)*p)/(1-p)
assert sp.cancel(((-C-1)/(1-C)).subs(C, C_p)-p) == 0
assert sp.cancel(((A-sp.Rational(29, 3)*(C+1))/(1-C))
                 .subs({A: A_pz, C: C_p})-z) == 0
assert sp.cancel(C_p.subs(p, (-C-1)/(1-C))-C) == 0
assert sp.cancel(A_pz.subs({
    p: (-C-1)/(1-C),
    z: (A-sp.Rational(29, 3)*(C+1))/(1-C)
}, simultaneous=True)-A) == 0

# Full geometrically marked Gram matrix from R05/R14.
G = sp.Matrix([
    [3, -29, -29, -29, -29],
    [-29, 3, 131, 419, 579],
    [-29, 131, 3, 131, 419],
    [-29, 419, 131, 3, 131],
    [-29, 579, 419, 131, 3],
])/18
h = sp.Matrix([A, C, 0, 0, 1])
Qh = sp.factor((h.T*G*h)[0])
F = z**2/6+sp.Rational(16, 27)*p**2-16
assert sp.cancel(Qh.subs({A: A_pz, C: C_p})-4*F/(1-p)**2) == 0

# Actual local reflection, needed in addition to the exponents to exclude logs.
delta = sp.Matrix([1, -1, 0, 0, 0])
T0 = sp.eye(5)-sp.Rational(9, 16)*delta*(delta.T*G)
assert T0*T0 == sp.eye(5)
assert T0.T*G*T0 == G
assert sp.factor(T0.charpoly(qvar).as_expr()) == (qvar-1)**4*(qvar+1)

# The leading coefficients of D^5-psi*(psi*D+1)^5 at psi=1.
# A simple zero of the highest coefficient gives a regular singular point.
rho = sp.symbols("rho")
fall = lambda n: sp.prod(rho-j for j in range(n))
indicial = sp.factor(-6*fall(5)-15*fall(4))
assert indicial == -3*rho*(rho-3)*(rho-2)*(rho-1)*(2*rho-3)
assert set(sp.solve(indicial, rho)) == {0, 1, 2, 3, sp.Rational(3, 2)}

# Integral denominator-clearing of the geometric Fermat class.
alpha = sp.Matrix([1, 0, 0, 0, 0])
integral_norm = ((108*alpha).T*G*(108*alpha))[0]
assert integral_norm == 1944
assert 3888-36*108+324*6 == integral_norm
jet_coefficients = [6**j*sp.factorial(j) for j in range(5)]
assert jet_coefficients == [1, 6, 72, 1296, 31104]

result = {
    "round": "R16",
    "sympy_version": sp.__version__,
    "first_hypergeometric_coefficients": [str(x) for x in c],
    "scaled_variable": "y=psi/d1; kappa=d1**6",
    "p_of_y": str(p_y),
    "z_of_y": str(z_y),
    "y_of_p": str(inverse),
    "z_of_p_through_degree_5": str(z_p),
    "transcendental_coefficient_multiplier": "-7/34012224",
    "rational_coordinate_change_invertible": True,
    "normalized_geometric_norm": str(F),
    "local_monodromy_involutive_and_isometric": True,
    "local_monodromy_characteristic_polynomial": str((qvar-1)**4*(qvar+1)),
    "indicial_polynomial_at_psi_1": str(indicial),
    "integral_norm_of_108_alpha": str(integral_norm),
    "five_fermat_jet_coefficients": [int(x) for x in jet_coefficients],
    "all_exact_assertions_passed": True,
    "limits": [
        "No rational point has been certified or excluded by this series alone.",
        "CDK, the Gamma-value transcendence theorem and analytic continuation are not formalized.",
        "No proof or counterexample of the general rational Hodge conjecture is claimed."
    ]
}
if __name__ == "__main__":
    Path(__file__).with_name("hodge_r16_zertifikat.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
