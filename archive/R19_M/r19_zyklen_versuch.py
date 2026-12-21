#!/usr/bin/env python3
"""Exact identities for the bounded geometric R19 investigation.

No numerical scan and no general claim about all surfaces on the sextic.
The universal irreducibility arguments are written in the companion note.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


def main() -> None:
    x, y, z, t, k, psi, u, eta, omega = sp.symbols("x y z t k psi u eta omega")
    xyz = (x, y, z)
    S = x**6 + y**6 + z**6
    P = x * y * z
    F = sp.expand(sum(v**6 + (k * v + t)**6 for v in xyz)
                  - 6 * psi * P * sp.prod(k * v + t for v in xyz))
    F0 = F.subs(t, 0)
    F1 = sp.diff(F, t).subs(t, 0)
    assert sp.expand(F0 - ((1 + k**6) * S - 6 * psi * k**3 * P**2)) == 0
    first_jet = 6 * k**5 * sum(v**5 for v in xyz) - 6 * psi * k**2 * P * (x*y+x*z+y*z)
    assert sp.expand(F1 - first_jet) == 0

    phi3 = omega**2 + omega + 1
    def mod_phi3(poly):
        return sp.rem(sp.expand(poly), phi3, omega)

    conic_factorizations = []
    for e in (1, omega, omega**2):
        quadrics = [x**2 + omega**j*y**2 + omega**(2*j)*e*z**2 for j in range(3)]
        residue = mod_phi3(sp.prod(quadrics) - (S - 3*e*P**2))
        assert residue == 0
        conic_factorizations.append({"eta": str(e), "residue": str(residue)})

    critical = 27*(1+u**2)**3 - 1000*u**3
    quartic = 9*u**4 + 30*u**3 + 118*u**2 + 30*u + 9
    assert sp.expand(critical - (u-3)*(3*u-1)*quartic) == 0
    disc = sp.discriminant(quartic, u)
    assert disc == 75600**2 * 19
    assert mod_phi3((25*omega-9)*(25*omega**2-9)) == 49*19

    # At a critical eta, first-order coefficient zero would force psi^6=1.
    critical_quadratic = u**2 - 2*psi*eta**2*u + 1
    obstruction_zero = u - psi*eta**2
    r1 = sp.resultant(critical_quadratic, obstruction_zero, u)
    r2 = sp.factor(sp.resultant(eta**3-1, r1, eta))
    assert sp.expand(r2-(1-psi**6)) == 0

    # Three explicit cross-conic points for eta=1; they obstruct every partition.
    q = [x**2 + omega**j*y**2 + omega**(2*j)*z**2 for j in range(3)]
    node_data = [((0, 1), (1, -omega**2, omega)),
                 ((0, 2), (1, -omega, omega**2)),
                 ((1, 2), (1, 1, 1))]
    node_certificates = []
    for pair, point in node_data:
        values = {x:point[0], y:point[1], z:point[2]}
        assert all(mod_phi3(q[j].subs(values)) == 0 for j in pair)
        jet_at_point = mod_phi3(F1.subs(values).subs(psi, sp.Rational(5,3)))
        for u_value in (sp.Integer(3), sp.Rational(1,3)):
            jet = sp.rem(jet_at_point, k**3-u_value, k)
            jet = mod_phi3(jet)
            assert jet != 0
            node_certificates.append({"conic_pair": list(pair),
                                      "point": [str(a) for a in point],
                                      "kappa_cubed": str(u_value),
                                      "first_jet": str(jet)})
    corner_jets = [sp.expand(F1.subs(dict(zip(xyz,p)))) for p in ((1,0,0),(0,1,0),(0,0,1))]
    assert corner_jets == [6*k**5]*3

    # Segre determinant section and its finite cover of a (3,2) K3 model.
    a,b,p0,p1,p2,U,V,q0,q1,q2 = sp.symbols("a b p0 p1 p2 U V q0 q1 q2")
    segre_coordinates = (a*p0,a*p1,a*p2,b*p0,b*p1,b*p2)
    segre_equation = sp.expand(sum(c**6 for c in segre_coordinates)
                              - 6*psi*sp.prod(segre_coordinates))
    expected_segre = (a**6+b**6)*(p0**6+p1**6+p2**6)-6*psi*a**3*b**3*(p0*p1*p2)**2
    assert sp.expand(segre_equation-expected_segre) == 0
    K3 = (U**2+V**2)*(q0**3+q1**3+q2**3)-6*psi*U*V*q0*q1*q2
    assert sp.expand(K3.subs({U:a**3,V:b**3,q0:p0**2,q1:p1**2,q2:p2**2})-segre_equation) == 0
    A,B = sp.symbols("A B")
    quadratic_discriminant = sp.discriminant(A*u**2-6*psi*B**2*u+A,u)
    assert sp.expand(quadratic_discriminant + 4*(A-3*psi*B**2)*(A+3*psi*B**2)) == 0
    k3_singularity_resultant = sp.factor(sp.resultant(u**2-1, (u**2+1)**3-8*psi**3*u**3,u))
    assert sp.expand(k3_singularity_resultant-64*(1-psi**6)) == 0

    out = {
        "status": "all_exact_assertions_passed",
        "sympy_version": sp.__version__,
        "p3_equations": ["x3-x4-kappa*(x0-x1)", "x3-x5-kappa*(x0-x2)"],
        "p3_restriction_at_t0": str(F0),
        "p3_first_transverse_jet": str(sp.factor(F1)),
        "conic_factorization_checks": conic_factorizations,
        "critical_u_polynomial_at_psi_5_over_3": str(sp.expand(critical)),
        "critical_u_factorization": str((u-3)*(3*u-1)*quartic),
        "critical_quartic_discriminant": int(disc),
        "critical_quartic_discriminant_square_class": 19,
        "critical_quartic_discriminant_square_multiplier": 75600,
        "obstruction_elimination_resultant": str(r2),
        "explicit_first_jet_obstructions": node_certificates,
        "degenerate_t0_corner_jets": [str(j) for j in corner_jets],
        "segre_surface_generators": ["x0*x4-x1*x3", "x0*x5-x2*x3", "x1*x5-x2*x4",
                                      "sum(xi**6)-10*product(xi)"],
        "segre_class_on_smooth_sextic": "3*h^2",
        "segre_primitive_G_average": "0",
        "K3_equation_at_psi_5_over_3": str(K3.subs(psi,sp.Rational(5,3))),
        "K3_map": {"q_i": "p_i^2", "U": "a^3", "V": "b^3", "generic_degree": 12},
        "K3_singularity_elimination_resultant": str(k3_singularity_resultant),
        "scope": ["Universal proofs require psi != 0 and psi^6 != 1.",
                  "P3 irreducibility concerns only the stated one-parameter family and its symmetry images.",
                  "The determinantal surface is irreducible and has zero primitive G-average.",
                  "The occurrence of sqrt(19) does not identify a Betti/Asai correspondence.",
                  "No new nonzero invariant Hodge cycle or counterexample is claimed."],
    }
    target=Path(__file__).with_name("r19_zyklen_zertifikat.json")
    target.write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"status":out["status"],"output":str(target)},ensure_ascii=False))


if __name__ == "__main__":
    main()
