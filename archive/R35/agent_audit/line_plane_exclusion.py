"""Exact certificate for the line-containing-plane subcase.

Run with Python 3 and SymPy. All calculations are over QQ, not numerical.
The geometric use of Mustata Corollary 7.1 is separate from this certificate.
"""
import json
import sympy as sp

s, t, z, A, B, k, m, n, rho = sp.symbols("s t z A B k m n rho")
quadric = z**2 - A*s**2 - B*t**2

def reduce_q(poly):
    return sp.Poly(poly, z).rem(sp.Poly(quadric, z)).as_expr().expand()

f = [s+t, s-t, k*s+z, k*s-z, m*s]
full_fermat = sp.expand(sum(v**5 for v in f))
qplus = t**2+s**2+rho*(z**2+k**2*s**2)
qminus = t**2+s**2-rho*(z**2+k**2*s**2)
factored = sp.Poly(10*s*qplus*qminus,rho).rem(sp.Poly(rho**2+k,rho)).as_expr()
assert sp.expand(full_fermat-factored-(m**5-8*(1+k**5))*s**5) == 0
# The two s^2-coefficients cannot vanish when m != 0 on the parameter curve.
assert sp.Poly((1+rho*k**2)*(1-rho*k**2),rho).rem(sp.Poly(rho**2+k,rho)).as_expr() == 1+k**5
fermat = reduce_q(sum(v**5 for v in f))
product = reduce_q(sp.prod(f))
E4 = 1+k*B**2
E2 = 1+k*B*(k**2+A)
E0 = 2+2*k**5+20*k**3*A+10*k*A**2+m**5
assert sp.expand(fermat-(10*E4*s*t**4+20*E2*s**3*t**2+E0*s**5)) == 0
assert sp.expand(product-m*s*(s**2-t**2)*((k**2-A)*s**2-B*t**2)) == 0

U = reduce_q(f[0]**5+f[1]**5)
V = reduce_q(f[2]**5+f[3]**5)
assert U == 2*s**5+20*s**3*t**2+10*s*t**4
assert sp.expand(U+V+m**5*s**5-fermat) == 0
odd_t = reduce_q(f[0]**5-f[1]**5)
odd_z = reduce_q(f[2]**5-f[3]**5)
assert sp.Poly(odd_t, s,t,z).coeff_monomial(t**5) == 2
assert sp.Poly(odd_z, s,t,z).coeff_monomial(z*t**4) == 2*B**2

# After m != 0, membership in span(U, s^5) requires this determinant to vanish.
row2 = sp.Poly(product,s,t).coeff_monomial(s**3*t**2)
row4 = sp.Poly(product,s,t).coeff_monomial(s*t**4)
Eprod = k**2-A+3*B
assert sp.expand(row2-2*row4+m*Eprod) == 0

equations = [E4,E2,E0,Eprod]
gb = sp.groebner(equations,A,B,m,k,domain=sp.QQ,order="lex")
expected = [A+2*k**2, B+k**2, m**5, k**5+1]
assert list(gb) == expected
assert gb.reduce(m**5)[1] == 0
saturated = sp.groebner(equations+[m*n-1],A,B,m,k,n,domain=sp.QQ)
assert list(saturated) == [1]

certificate = {
    "status": "all_exact_assertions_passed",
    "field": "QQ",
    "sympy_version": sp.__version__,
    "equations": [str(e) for e in equations],
    "lex_order": ["A","B","m","k"],
    "reduced_groebner_basis": [str(e) for e in gb],
    "after_imposing_m_nonzero": [str(e) for e in saturated],
    "all_plane_conic_factors_checked": True,
    "scope": "Only the Klein-four normal form of conics in Fermat line-containing planes; the separate geometric reduction uses Mustata Corollary 7.1.",
    "not_claimed": "No exclusion of all full-five-support configurations; no Hodge proof or counterexample."
}
print(json.dumps(certificate, indent=2))
