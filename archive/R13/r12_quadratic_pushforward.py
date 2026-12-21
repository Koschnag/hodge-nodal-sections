#!/usr/bin/env python3
"""Exact finite checks for the R12 (2,2,3) surface family.

This verifies the explicit algebra in r12_quadratic_pushforward.md.
It does not replace the written proofs of integrality, flatness, resolution,
or Betti transport, and makes no claim to solve the general Hodge conjecture.
"""

import json
from itertools import permutations

import sympy as sp


def main():
    u, v, w, a, b, c = sp.symbols("u v w a b c")
    kappa, scale, psi, eta = sp.symbols("kappa scale psi eta", nonzero=True)
    q1 = u**2 + v**2 + w**2
    q2 = a**2 + b**2 + c**2
    A, B = u*v*w, a*b*c
    r1 = u**4 + v**4 + w**4 - u**2*v**2 - u**2*w**2 - v**2*w**2
    r2 = a**4 + b**4 + c**4 - a**2*b**2 - a**2*c**2 - b**2*c**2
    triple = sp.expand(u**6 + v**6 + w**6 - 3*A**2 - q1*r1)
    assert triple == 0
    f = sum(x**6 for x in (u,v,w,a,b,c)) - 6*psi*A*B
    g = A - kappa*B
    gi = A - B/kappa
    identity = sp.expand(f.subs(psi, (kappa+1/kappa)/2) - q1*r1 - q2*r2 - 3*g*gi)
    assert identity == 0

    # The t^3=kappa base change explicitly trivializes the surface family.
    scaling = {u: scale*u, v: scale*v, w: scale*w}
    assert sp.expand(q1.subs(scaling) - scale**2*q1) == 0
    assert sp.expand(q2.subs(scaling) - q2) == 0
    assert sp.expand(g.subs(kappa, scale**3).subs(scaling) - scale**3*(A-B)) == 0

    # Enumerate the six distinct zeroes of coordinate product on the conic.
    # In each coordinate line, the other two coordinates can be chosen 1, +/-i.
    conic_points = []
    local_determinants = []
    for zero_index in range(3):
        others = [j for j in range(3) if j != zero_index]
        for sign in (-1, 1):
            p = [sp.Integer(0)]*3
            p[others[0]] = sp.Integer(1)
            p[others[1]] = sign*sp.I
            assert sp.expand(sum(x*x for x in p)) == 0
            assert sp.prod(p) == 0
            # The zero coordinate itself is a local coordinate on the conic:
            # fixing one nonzero coordinate, solve Q for the other nonzero one.
            Q_derivative = 2*p[others[1]]
            product_derivative = p[others[0]]*p[others[1]]
            assert Q_derivative != 0 and product_derivative != 0
            conic_points.append([str(x) for x in p])
    assert len({tuple(p) for p in conic_points}) == 6

    # Check every analogous local elimination at the twelve singular sections.
    # First triple zero: choose a chart in second triple, eliminate its zero
    # coordinate and one remaining coordinate via Q2 and g.
    second_vars = (a,b,c)
    for zero_index in range(3):
        others = [j for j in range(3) if j != zero_index]
        chart_index, solve_index = others
        for sign in (-1,1):
            point = {u:0,v:0,w:0,second_vars[zero_index]:0,
                     second_vars[chart_index]:1,
                     second_vars[solve_index]:sign*sp.I}
            jac = sp.Matrix([q2,g]).jacobian([second_vars[zero_index],second_vars[solve_index]])
            determinant = sp.simplify(jac.det().subs(point))
            assert determinant == -2*kappa
            local_determinants.append(str(determinant))
    first_vars = (u,v,w)
    for zero_index in range(3):
        others = [j for j in range(3) if j != zero_index]
        chart_index, solve_index = others
        for sign in (-1,1):
            point = {a:0,b:0,c:0,first_vars[zero_index]:0,
                     first_vars[chart_index]:1,
                     first_vars[solve_index]:sign*sp.I}
            jac = sp.Matrix([q1,g]).jacobian([first_vars[zero_index],first_vars[solve_index]])
            determinant = sp.simplify(jac.det().subs(point))
            assert determinant == 2
            local_determinants.append(str(determinant))
    hessian_determinant = sp.hessian(q1, (u,v,w)).det()
    assert hessian_determinant == 8

    # Exact Chern and intersection calculations.
    h,z = sp.symbols("h z")
    chern = sp.series((1+2*h)**2*(1+3*h)/(1+6*h),h,0,3).removeO().expand()
    assert chern == 1+h+10*h**2
    hilbert = (1-z**2)**2*(1-z**3)/(1-z)**6
    surface_degree = int(sp.limit((1-z)**3*hilbert,z,1))
    assert surface_degree == 12
    h4 = 6
    self_intersection = int(chern.coeff(h,2))*surface_degree
    primitive_coefficient = sp.Rational(surface_degree,h4)
    primitive_square = self_intersection - 2*primitive_coefficient*surface_degree + primitive_coefficient**2*h4
    assert self_intersection == 120 and primitive_coefficient == 2 and primitive_square == 96

    # The double covers are etale after deleting psi^6=1.
    cover = kappa**2 - 2*eta*psi*kappa + 1
    discriminant = sp.discriminant(cover,kappa)
    assert sp.expand(discriminant - 4*(eta**2*psi**2-1)) == 0
    assert sp.simplify(cover.subs(psi,(kappa+1/kappa)/(2*eta))) == 0
    assert sp.simplify(((1/eta)**6-1)*eta**6 - (1-eta**6)) == 0
    assert sp.simplify(((-1/eta)**6-1)*eta**6 - (1-eta**6)) == 0

    # Exact diagonal identity modulo zeta_j^6=1, no numerical roots of unity.
    xs = sp.symbols("x0:6")
    phases = sp.symbols("zeta0:6")
    phase_product = sp.prod(phases)
    twisted = sum((phases[j]*xs[j])**6 for j in range(6)) - 6*psi*phase_product*sp.prod(xs)
    target = sum(x**6 for x in xs)-6*(phase_product*psi)*sp.prod(xs)
    difference = sp.Poly(sp.expand(twisted-target),*phases)
    phase_reduced = 0
    for exps, coefficient in difference.terms():
        phase_reduced += coefficient*sp.prod(phases[j]**(exps[j]%6) for j in range(6))
    phase_reduced = sp.expand(phase_reduced)
    assert phase_reduced == 0

    result = {
        "triple_identity": True,
        "dwork_factorization_identity": True,
        "isotrivial_after_kappa_equals_scale_cubed": True,
        "six_conic_product_zeroes": conic_points,
        "local_elimination_determinants_at_all_12_nodes": local_determinants,
        "node_hessian_determinant": int(hessian_determinant),
        "chern_polynomial_through_degree_two": str(chern),
        "degree": surface_degree,
        "self_intersection": self_intersection,
        "primitive_h2_coefficient": int(primitive_coefficient),
        "primitive_square": int(primitive_square),
        "twisted_cover_discriminant": str(discriminant),
        "diagonal_identity_modulo_sixth_roots": True,
        "scope": "Exact algebra checks; geometric arguments are in the companion note. No general Hodge-conjecture claim."
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
