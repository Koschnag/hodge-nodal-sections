"""Exact checks for the ternary sextic incidence calculation.
Requires SymPy. This verifies the finite polynomial calculations, not the
algebraic-geometric dimension/uniqueness arguments in the accompanying text.
"""
from itertools import product
import sympy as sp


def monomials(n, d):
    return {a for a in product(range(d + 1), repeat=n) if sum(a) == d}


def shifted(n, d, shift):
    return {tuple(a+b for a,b in zip(m,shift)) for m in monomials(n,d)}

# Differential at the Fermat point: x_1^3 delta C, x_0^4 delta D,
# and x_2^5 delta H, with nonzero scalar factors suppressed.
blocks = [shifted(3,3,(0,3,0)), shifted(3,2,(4,0,0)), shifted(3,1,(0,0,5))]
assert [len(b) for b in blocks] == [10,6,3]
assert len(set.union(*blocks)) == 19
assert len(monomials(4,6)) == 84
assert len(monomials(4,5)) == 56
assert len(monomials(4,4)) == 35
assert len(monomials(3,6)) == 28
assert 56 + 19 == 75
assert 6 + 32 + 35 == 73
print('Dimension and differential checks passed.')

# Explicit torus-type sextic with exactly six ordinary cusps.
x,y,z,w,s,t=sp.symbols('x y z w s t')
C=x**3+z**3
D=x*z-y**2
F=C**2+D**3
# The smooth conic D=0 has parametrization [s^2:s*t:t^2].
restriction=C.subs({x:s**2,y:s*t,z:t**2},simultaneous=True).expand()
assert restriction == s**6+t**6
assert sp.gcd(sp.Poly(s**6+1,s),sp.Poly(6*s**5,s)).degree()==0
# There are no other singularities. Saturate by D in two projective charts.
for sub,vars_ in [({z:1},(w,x,y)),({z:0,x:1},(w,y))]:
    equations=[sp.diff(F,u).subs(sub) for u in (x,y,z)]
    equations.append(w*D.subs(sub)-1)
    G=sp.groebner(equations,*vars_)
    assert list(G)==[1]
# Remaining projective point is not on F=0.
assert F.subs({x:0,y:1,z:0})==-1
print('Explicit six-cusp example: all checks passed.')
