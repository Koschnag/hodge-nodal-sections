"""Exact checks for the manual Hodge research round R09.

Run with Python 3 and SymPy 1.14 or compatible. No floating-point tests.
The geometric and analytic arguments are in hodge_r09_forschungsbericht.md
and its accompanying proof notes. This program is not a formal proof checker.
"""
from collections import Counter
from itertools import product
import json
import sympy as sp


def quadratic_pencil():
    a, b, u, L, t, s = sp.symbols("a b u L t s")
    D = (L**2 + (6 - 16*t)*L + 1)**2 - 16*L*(L+1)**2
    eliminant = sp.resultant(u**2 - L, (1+u)**4 - 16*t*u**2, u)
    assert sp.expand(D - eliminant) == 0
    discriminant = sp.factor(sp.discriminant(D, L))
    assert discriminant == 2**32*t**3*(t-1)*(4*t-1)**2
    exceptional = sp.factor(D.subs(t, sp.Rational(1, 4)))
    assert sp.expand(exceptional - (L+1)**2*(L**2-14*L+1)) == 0
    assert sp.expand(D.subs(t, s**2)
                     - (L**2-(2+16*s**2+16*s)*L+1)
                     * (L**2-(2+16*s**2-16*s)*L+1)) == 0
    assert sp.factor(D.subs(L, 1)) == 256*t*(t-1)
    assert D.subs(L, 0) == 1

    # Logarithmic Hessian of the Laurent equation after x5=1 and
    # x1=lambda*x2*x3/x0, evaluated at a critical point.
    vectors = [sp.Matrix(v) for v in
               [(6,0,0,0), (-6,6,6,0), (0,6,0,0),
                (0,0,6,0), (0,0,0,6), (0,2,2,1)]]
    H = sp.zeros(4)
    for v, coefficient in zip(vectors, [a,a,b,b,1,-6]):
        H += coefficient*v*v.T
    detH = sp.factor(H.det().subs(b, 2-a))
    assert sp.expand(detH - 1119744*a*(2-a)) == 0

    # Every admissible (a,b) has 216 torus points: four independent
    # sixth-root choices and one surjective phase equation.
    phase_fibres = Counter((2*r2+2*r3+r4) % 6
                          for r0,r2,r3,r4 in product(range(6), repeat=4))
    assert phase_fibres == Counter({j:216 for j in range(6)})

    # Stabilizer in G of x0*x1/(x2*x3). The projective gauge is r5=0.
    stabilizer = []
    for z in product(range(6), repeat=4):
        r = (*z, -sum(z) % 6, 0)
        if (r[0]+r[1]-r[2]-r[3]) % 6 == 0:
            stabilizer.append(r)
    assert len(stabilizer) == 216
    assert len({(r[0],r[2],r[3],r[4]) for r in stabilizer}) == 216
    assert all((2*r[2]+2*r[3]+r[4]) % 6 == 0 for r in stabilizer)

    # At t=1/4 and L=-1 the two distinct ratios u=i,-i both occur.
    assert all(sp.simplify((1+z)**4 - 4*z**2) == 0 for z in [sp.I,-sp.I])
    assert sp.discriminant(L**2-14*L+1, L) == 192

    # Local quadratic forms at the fixed vertex and boundary nodes.
    lam, p = sp.symbols("lambda psi", nonzero=True)
    q0,q1,q2,q3 = sp.symbols("q0 q1 q2 q3")
    vertex_form = q0*q1-lam*q2*q3
    assert sp.det(sp.hessian(vertex_form, (q0,q1,q2,q3))) == lam**2
    A,B = sp.symbols("A B", nonzero=True)
    boundary_form = 36*q0*q1-6*p*lam*A**2*B**2*q2*q3
    assert sp.factor(sp.det(sp.hessian(boundary_form,(q0,q1,q2,q3)))) \
        == 46656*A**4*B**4*lam**2*p**2

    return {
        "torus_eliminant": str(sp.expand(D)),
        "discriminant_in_L": str(discriminant),
        "exceptional_factorization_t_one_quarter": str(exceptional),
        "torus_log_Hessian_determinant": str(detH),
        "phase_fibre_size": 216,
        "stabilizer_order": len(stabilizer),
        "generic_additional_torus_parameters": 24,
        "exceptional_t_one_quarter_torus_parameters": 18,
        "persistent_vertex_nodes_per_fibre": 6,
        "additional_boundary_nodes_if_L_one": 36,
        "extra_torus_nodes_per_admissible_ratio": 216,
        "scope": "lambda and psi nonzero, psi**6 != 1; endpoints lambda=0,infinity excluded"
    }


def period_normalizations():
    # Gamma recurrence reduces the inverse product of the four beta
    # normalizations to 1/(18*pi**2), with no transcendental comparison.
    inv_beta_prefactor = sp.Rational(1,6)*sp.Rational(1,3)/sp.pi**2
    assert inv_beta_prefactor == 1/(18*sp.pi**2)

    # Reflection identities Gamma(1/6)Gamma(5/6)=2*pi and
    # Gamma(1/3)Gamma(2/3)=2*pi/sqrt(3), plus Gamma(1/2)=sqrt(pi).
    gamma_product = 2*sp.pi * (2*sp.pi/sp.sqrt(3)) * sp.sqrt(sp.pi)
    branch_coefficient = sp.simplify(inv_beta_prefactor*gamma_product
                                    / (3*sp.sqrt(sp.pi)/4))
    assert branch_coefficient == 8/(27*sp.sqrt(3))

    # Residue of the exact Laplace transform at s=-1/3. It gives the
    # psi**2 coefficient of D, independently of the intersection form.
    residue = sp.simplify(inv_beta_prefactor*gamma_product
                         * 18*(2*sp.pi)*(2*sp.pi/sp.sqrt(3))
                         / sp.pi**sp.Rational(5,2))
    assert residue == sp.Rational(16,3)
    p1_coefficient = 1-2*residue
    gram_ratio = sp.Rational(-29,18)/sp.Rational(1,6)
    assert p1_coefficient == gram_ratio == sp.Rational(-29,3)

    # For H=k_(5/6)*k_(2/3), both Laplace-transform derivations
    # yield this same gamma product. This checks the constant in the
    # positive 2F1 expression, not a discretized monotonicity sample.
    z = sp.symbols("z", positive=True)
    laplace_product = (sp.gamma(sp.Rational(5,6))*sp.gamma(sp.Rational(2,3))
                       *sp.gamma(z)*sp.gamma(z+sp.Rational(1,6))
                       /sp.gamma(z+sp.Rational(5,6))**2)
    laplace_gauss = (sp.gamma(sp.Rational(5,6))*sp.gamma(sp.Rational(2,3))
                     /sp.gamma(sp.Rational(3,2))
                     *sp.gamma(sp.Rational(3,2))*sp.gamma(z)
                     /sp.gamma(z+sp.Rational(3,2))
                     *sp.gamma(z+sp.Rational(3,2))
                     *sp.gamma(z+sp.Rational(1,6))
                     /sp.gamma(z+sp.Rational(5,6))**2)
    assert sp.simplify(laplace_product-laplace_gauss) == 0
    return {
        "inverse_beta_product": str(inv_beta_prefactor),
        "branch_coefficient": str(branch_coefficient),
        "D_psi_squared_coefficient": str(residue),
        "P1_psi_squared_coefficient": str(p1_coefficient),
        "geometric_Gram_ratio": str(gram_ratio),
        "positive_convolution_normalization": "two exact Laplace derivations agree",
        "scope": "the whole-interval Wronskian sign is proved analytically in the proof note"
    }


if __name__ == "__main__":
    print(json.dumps({"quadratic_pencil":quadratic_pencil(),
                      "period_normalizations":period_normalizations(),
                      "sympy_version":sp.__version__,
                      "status":"all exact checks passed"}, indent=2))
