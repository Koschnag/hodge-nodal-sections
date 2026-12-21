#!/usr/bin/env python3
"""Independent exact checks of the structural steps in the R36 theorem.

No numerical or finite-field inference is used.  The human proof explains
the case split; this script verifies its polynomial identities and matches
the seven residuals to the system prepared in R35.
"""
from pathlib import Path
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
x, y, b, c, d, e, h = s.symbols('x y b c d e h')
U, V, w, S = s.symbols('U V w S')
forms = [x*y, x*x+b*x*y+y*y, x*x-b*x*y+y*y,
         x*x+c*x*y+d*y*y, x*x+e*x*y+h*y*y]

def col(poly):
    p = s.Poly(poly, x, y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])

M = s.Matrix.hstack(*(col(f**5) for f in forms))
P = col(s.prod(forms))
C = M[:, 1:4]
J = M.extract([0, 1, 2], [1, 2, 3])
delta = s.factor(J.det())
a = d+2*c*c-1-2*b*b
assert s.expand(delta+50*b*a) == 0
assert all(s.expand(z) == 0 for z in J.adjugate()*J-delta*s.eye(3))
v = J.adjugate()*P.extract([0, 1, 2], [0])
residual = (delta*P-C*v).applyfunc(s.expand)
u = J.adjugate()*M.extract([0, 1, 2], [4])
power = (delta*M[:, 4]-C*u).applyfunc(s.expand)
rows = [3, 4, 6, 7, 8, 9, 10]
prepared_path = ROOT/'inputs'/'r35_next_test_system.json'
if prepared_path.exists():
    prepared = json.loads(prepared_path.read_text())
    symbols = {str(z): z for z in [x, y, b, c, d, e, h]}
    for j, q in zip(rows, prepared['seven_product_equations']):
        assert s.expand(residual[j]-s.sympify(q, locals=symbols)) == 0
    for j, q in zip(rows, prepared['seven_power_equations']):
        assert s.expand(power[j]-s.sympify(q, locals=symbols)) == 0
    relation = [-power[5], -u[0], -u[1], -u[2], delta]
    for p, q in zip(relation, prepared['power_relation_coefficients']):
        assert s.expand(p-s.sympify(q, locals=symbols)) == 0

# The elimination of lambda_4 uses the full relation, never an inverse
# of a possibly singular pivot matrix.  Once lambda_4=0, the following
# is an identity for arbitrary remaining product coefficients.
q0, q1, q2, q3 = s.symbols('q0 q1 q2 q3')
Q = M[:, 0]*q0+C*s.Matrix([q1, q2, q3])
universal = delta*Q-C*J.adjugate()*Q.extract([0, 1, 2], [0])
assert all(s.expand(universal[j]-delta*q0*M[j, 0]) == 0 for j in range(11))

# Actual product endpoint and next-to-endpoint coefficients.
assert P[0] == P[10] == 0
assert s.expand(P[2]-(c+e)) == 0
assert s.expand(Q[2].subs(q2, -q1-q3)-5*a*q3) == 0
assert s.expand(Q[10].subs(q2, -q1-q3)-(d**5-1)*q3) == 0
r0, r1, r2, r3, r4 = s.symbols('r0 r1 r2 r3 r4')
R = M*s.Matrix([r0, r1, r2, r3, r4])
assert s.expand(R[10]-R[0]-r3*(d**5-1)-r4*(h**5-1)) == 0

# On e=-c the possible singular pivot causes no missing branch:
# row 2 minus 5*(1+2*b^2)*row 0 equals
# 5*((r3+r4)*a+r4*(h-d)).
assert s.expand((R[2]-5*(1+2*b*b)*R[0]).subs(e, -c)
                -5*((r3+r4)*a+r4*(h-d))) == 0

# Even part of the full product under x -> -x.
evenP = s.Poly((s.prod(forms)+s.prod([f.subs(x, -x) for f in forms]))/2, x, y)
expected = x*x*y*y*((x*x+y*y)**2-b*b*x*x*y*y)*((c+e)*x*x+(c*h+e*d)*y*y)
assert s.expand(evenP.as_expr()-expected) == 0

# d=h=1 is impossible already for a pure full-support relation.
# In S=x^2+y^2, w=xy the four shifted fifth powers have a nonzero
# 4x4 Vandermonde minor if their form lines are pairwise distinct.
shifts = [b, -b, c, e]
VM = s.Matrix([[s.binomial(5, j)*t**j for t in shifts] for j in range(4)])
vandermonde = -1000*b*(c*c-b*b)*(e*e-b*b)*(e-c)
assert s.expand(VM.det()-vandermonde) == 0
# The substitution from k[S,w] to k[x,y] is injective; in degree five
# it suffices to check independence of the six displayed monomials.
substitution = s.Matrix.hstack(*(col((x*x+y*y)**(5-j)*(x*y)**j) for j in range(6)))
assert substitution.rank() == 6

out = {
    'status': 'PASS',
    'arithmetic': 'exact QQ polynomial identities',
    'pivot_determinant': str(delta),
    'product_endpoint_identity': 'c+e=5*(d+2*c^2-1-2*b^2)*lambda_3',
    'singular_pivot_identity': 'R2-5*(1+2*b^2)*R0=5*((r3+r4)*a+r4*(h-d)) on e=-c',
    'vandermonde_d_h_one': str(vandermonde),
    'r35_residuals_matched': prepared_path.exists(),
    'no_full_relation_or_product_existence_claim': True,
}
Path(__file__).with_name('structure_certificate.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))
