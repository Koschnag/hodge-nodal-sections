#!/usr/bin/env python3
"""Exact algebra checks for the second R12 (2,2,3) surface family."""

import json
import sympy as sp


def main():
    xs = sp.symbols("x0:6")
    x0,x1,x2,x3,x4,x5 = xs
    c,psi,rho,z,eta,h = sp.symbols("c psi rho z eta h")
    eps = sp.I*sp.sqrt(3)
    cover = c**3-3*psi**2*c-2
    U,T,V = x1**3+x2**3, x0*x1*x2, x3*x4*x5
    Q0 = x0**2-c*x1*x2
    Q1 = x3**2+x4**2+x5**2
    Q2 = U+eps*(V-psi*T)
    G0 = x0**4+c*x0**2*x1*x2+c**2*x1**2*x2**2
    G1 = x3**4+x4**4+x5**4-x3**2*x4**2-x3**2*x5**2-x4**2*x5**2
    R0 = G0-3*psi**2*x1**2*x2**2
    R2 = U-eps*(V-psi*T)
    F = sum(x**6 for x in xs)-6*psi*sp.prod(xs)
    defect = sp.expand(F-Q0*R0-Q1*G1-Q2*R2)
    assert sp.expand(defect-cover*x1**3*x2**3) == 0
    cover_discriminant = sp.discriminant(cover,c).factor()
    assert sp.expand(cover_discriminant-108*(psi**6-1)) == 0
    assert cover.subs(c,0) == -2
    q0_hessian_determinant = sp.hessian(Q0,(x0,x1,x2)).det()
    assert q0_hessian_determinant == -2*c**2
    assert sp.hessian(Q1,(x3,x4,x5)).det() == 8

    # Binary sextic as quadratic in z=s^3/t^3.
    binary_quadratic = z**2-eps*psi*rho*z+1
    binary_discriminant = sp.discriminant(binary_quadratic,z).subs(rho**2,c).expand()
    assert binary_discriminant == -3*psi**2*c-4
    assert sp.expand(binary_discriminant+(c**3+2)-cover) == 0
    exceptional_resultant = sp.resultant(cover,c**3+2,c).factor()
    assert sp.expand(exceptional_resultant+2*(27*psi**6-32)) == 0

    twisted_cover = c**3-3*eta**2*psi**2*c-2
    twisted_discriminant = sp.discriminant(twisted_cover,c)
    assert sp.expand(twisted_discriminant-108*(eta**6*psi**6-1)) == 0

    chern = sp.series((1+2*h)**2*(1+3*h)/(1+6*h),h,0,3).removeO().expand()
    degree = 2*2*3
    self_intersection = degree*chern.coeff(h,2)
    primitive_square = self_intersection-degree**2/sp.Integer(6)
    assert chern == 1+h+10*h**2
    assert degree == 12 and self_intersection == 120 and primitive_square == 96

    print(json.dumps({
        "factorization_remainder": str(sp.factor(defect)),
        "factorization_modulo_cover": True,
        "cover_discriminant": str(sp.expand(cover_discriminant)),
        "c_never_zero": True,
        "conic_hessian_determinants": [str(q0_hessian_determinant),8],
        "binary_discriminant": str(binary_discriminant),
        "binary_discriminant_modulo_cover": "-(c^3+2)",
        "exceptional_parameter_resultant": str(exceptional_resultant),
        "exceptional_psi_sixth_power": "32/27",
        "twisted_cover_discriminant": str(twisted_discriminant),
        "degree": degree,
        "self_intersection": int(self_intersection),
        "primitive_square": int(primitive_square),
        "scope": "Exact algebra only; flatness and Betti transport, including singular cycle fibres, are proved in the companion note."
    },ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
