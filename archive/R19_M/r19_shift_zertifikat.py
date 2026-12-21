#!/usr/bin/env python3
"""Exact finite certificates for r19_analytischer_versuch.md.

No numerical zero recognition is used. Convergence, contour displacement of
Fourier integrals, and integration of the elementary generators are justified
in the accompanying mathematical note, not by this script.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def require_zero(name: str, expression: sp.Expr, output: dict) -> None:
    result = sp.simplify(sp.factor(expression))
    if result != 0:
        raise AssertionError(f"{name}: {result}")
    output[name] = "0 (exact)"


def main() -> None:
    cert: dict[str, object] = {
        "method": "exact symbolic arithmetic; no floating-point evaluation",
        "scope": "finite algebraic checks, supplementing the written analytic proof",
    }
    n, x, j = sp.symbols("n x j")
    half = sp.Rational(1, 2)

    # Independent finite proof of the rank-3 contiguity used to prove Eq. 18.
    rho = (n + x + half) ** 2 / (
        2 * (n + x + 1) * (n + sp.Rational(3, 2) - x)
    )
    shift = (
        ((n + x + half) / (x + half)) ** 2
        * (x + 1) / (n + x + 1)
        * (n + half - x) / (half - x)
    )
    a = 16 * x**2 / (2 * x - 1)
    b = (2 * x + 1) ** 2 / (4 * (x + 1))
    q = (2 * n - 2 * x + 1) * (2 * n + 6 * x + 1) / (2 * x - 1)
    require_zero("rank3_contiguity_residual", rho*q.subs(n, n+1)-q-a-b*shift, cert)
    require_zero("rank3_boundary", -q.subs(n, 0) - (6*x+1), cert)
    e_ratio = (x + half)**3 / (8*(x+1)**3)
    require_zero("rank3_antiperiodicity_coefficient", a.subs(x, x+1)*e_ratio-b, cert)

    # Ratio bound for the new shifted WZ limit, with k=j+1 and delta=1/16.
    delta = sp.Rational(1, 16)
    k = j + 1
    margin = (
        sp.Rational(15, 4)*(2*n+k+1-2*delta)*(2*n+k+2-2*delta)
        -(3*n+k+3+3*delta)*(3*n+2*k+sp.Rational(5, 2)+3*delta)
    )
    expected_margin = (
        sp.Rational(7, 4)*j*j + 6*j*n + sp.Rational(19, 4)*j
        + 6*n*n + 9*n + sp.Rational(75, 128)
    )
    require_zero("normal_convergence_margin_identity", margin-expected_margin, cert)
    cert["positive_margin"] = str(expected_margin)
    cert["geometric_ratio_bound"] = str(sp.Rational(3375, 4096))

    # The binomial moment identity C_k=c_(2k)c_k: equal initial value and ratio.
    ratio_c2 = (2*n+half)*(2*n+sp.Rational(3, 2))/((2*n+1)*(2*n+2))
    ratio_c1 = (n+half)/(n+1)
    ratio_quarter = (n+sp.Rational(1, 4))*(n+sp.Rational(3, 4))/(n+1)**2
    require_zero("quarter_moment_ratio", ratio_c2*ratio_c1-ratio_quarter, cert)

    # Prove the two elementary generators by their differential equations.
    z = sp.symbols("z")
    binom_log = 2*sp.log(2/(1+sp.sqrt(1-z)))
    require_zero("binomial_log_generator_ode", z*sp.diff(binom_log, z)-(1/sp.sqrt(1-z)-1), cert)
    require_zero("binomial_log_generator_initial", binom_log.subs(z, 0), cert)
    harmonic = 2/sp.sqrt(1-z)*sp.log((1+sp.sqrt(1-z))/(2*sp.sqrt(1-z)))
    harmonic_ode = (1-z)*sp.diff(harmonic,z)-half*harmonic-(1/sp.sqrt(1-z)-1)/z
    # Substitution sqrt(1-z)=w makes the cancellation manifest algebraically.
    w = sp.symbols("w", positive=True)
    require_zero("harmonic_generator_ode", harmonic_ode.subs(z, 1-w*w), cert)
    require_zero("harmonic_generator_initial", harmonic.subs(z, 0), cert)

    # Independently combine the four integrated harmonic contributions.
    C, D, A, ell = sp.symbols("C D A ell")
    pi = sp.pi
    root2 = sp.sqrt(2)
    S0 = pi/(2*root2)
    integral_half = -2*root2*C
    integral_integer = 8*root2*D-2*root2*C
    integral_extra = root2*(C+3*pi*ell/8)
    Sprime = sp.expand(3*integral_half-integral_integer+2*integral_extra-2*S0)
    A_integral = -8*C/pi-32*D/pi
    target_Sprime = pi/(2*root2)*(A+3*ell-2)
    require_zero("parameter_derivative_integral_identity", Sprime-target_Sprime.subs(A, A_integral), cert)

    # Exact coefficients of the full shifted WZ expression through degree 3.
    u0 = 1/pi**2
    u1 = sp.Integer(0)
    u2 = half - 4*root2/pi*S0 + sp.Rational(2, 3)
    u3 = -4*root2/pi*target_Sprime+6*ell-4+2*A
    require_zero("u2_value", u2+sp.Rational(5, 6), cert)
    require_zero("u3_vanishes", u3, cert)

    # Norm lemma supplied independently by r19_polarisation.py.
    u4 = sp.symbols("u4")
    J = sp.Matrix([
        [16*pi**4/3, 0, -5*pi**2, 0, 1],
        [0, 5*pi**2, 0, -1, 0],
        [-5*pi**2, 0, 1, 0, 0],
        [0, -1, 0, 0, 0],
        [1, 0, 0, 0, 0],
    ])
    U = sp.Matrix([u0, u1, sp.simplify(u2), sp.simplify(u3), u4])
    norm = sp.Rational(1930, 384)**2/(1+sp.Rational(729, 4096))
    require_zero("polarisation_norm_value", norm-sp.Rational(193, 9), cert)
    u4_value = sp.solve((U.T*J*U)[0]-norm, u4)[0]
    require_zero("u4_value", u4_value-85*pi**2/24, cert)
    eta = U.subs(u4, u4_value)
    expected_pairing = sp.Matrix([313*pi**2/24, 0, -sp.Rational(35, 6), 0, 1/pi**2])
    for r in range(5):
        require_zero(f"hodge_pairing_component_{r}", (J*eta-expected_pairing)[r], cert)

    # The constant in the elementary Fourier proof of the rank-3 identity.
    h_half = sp.Rational(2)/pi
    E_half = h_half**3/(2*root2)
    S_half = pi/2
    residue = 2*E_half*S_half
    require_zero("rank3_residue", residue-2*root2/pi**2, cert)
    require_zero("rank3_fourier_constant", pi*residue-2*root2/pi, cert)

    cert["proved_shift_coefficients"] = [str(sp.simplify(v)) for v in eta]
    cert["all_checks_passed"] = True
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(cert, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(cert, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
