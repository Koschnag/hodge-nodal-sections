#!/usr/bin/env python3
"""Prepare the next even-fixed partial-reflection patch; do not solve it."""
from pathlib import Path
import json
import sympy as s

x, y, a, b, c, d, e, h = s.symbols('x y a b c d e h')
forms = [x*x+a*y*y, x*x+b*x*y+y*y, x*x-b*x*y+y*y,
         x*x+c*x*y+d*y*y, x*x+e*x*y+h*y*y]

def col(poly):
    p = s.Poly(poly, x, y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])

M = s.Matrix.hstack(*(col(f**5) for f in forms))
P = col(s.prod(forms))
C = M[:, :4]
pivot = [0, 1, 2, 3]
J = M.extract(pivot, [0, 1, 2, 3])
delta = s.factor(J.det())
adj = J.adjugate()
u = (adj*M.extract(pivot, [4])).applyfunc(s.expand)
v = (adj*P.extract(pivot, [0])).applyfunc(s.expand)
power = (delta*M[:, 4]-C*u).applyfunc(s.expand)
product = (delta*P-C*v).applyfunc(s.expand)
assert all(power[j] == product[j] == 0 for j in pivot)
remaining = list(range(4, 11))

def coefficients(f):
    p = s.Poly(f, x, y)
    return [p.coeff_monomial(m) for m in [x*x, x*y, y*y]]

def resultant(f, g):
    A, B, D = coefficients(f)
    E, F, H = coefficients(g)
    return s.factor(s.det(s.Matrix([[A, B, D, 0], [0, A, B, D],
                                   [E, F, H, 0], [0, E, F, H]])))

discs = [s.factor(B*B-4*A*D) for A, B, D in map(coefficients, forms)]
res = {f'{i}{j}': str(resultant(forms[i], forms[j]))
       for i in range(5) for j in range(i+1, 5)}
out = {
    'status': 'PREPARED ONLY: not saturated, solved, or excluded',
    'field': 'QQ; geometric solutions in algebraic closure of characteristic zero',
    'variables': list(map(str, [a, b, c, d, e, h])),
    'forms': list(map(str, forms)),
    'meaning': 'one even fixed form and one exchanged pair under x -> -x; the other two forms are restricted to the monic x^2 coefficient chart',
    'pivot_rows': pivot,
    'pivot_columns': [0, 1, 2, 3],
    'delta': str(delta),
    'remaining_rows': remaining,
    'seven_power_equations': [str(s.factor(power[j])) for j in remaining],
    'seven_product_equations': [str(s.factor(product[j])) for j in remaining],
    'power_relation_coefficients': list(map(str, [-u[j] for j in range(4)]+[delta])),
    'particular_product_coefficients_numerators': list(map(str, list(v)+[0])),
    'particular_product_coefficients_denominator': str(delta),
    'nonzero_factors': [str(delta)]+[str(z) for z in u]+list(map(str, discs))+list(res.values()),
    'discriminants': list(map(str, discs)),
    'homogeneous_resultants': res,
    'next_test': 'Saturate the fourteen-equation ideal by these open factors; obtain an exact unit certificate or an admissible characteristic-zero point/component.',
    'coverage_limit': 'Only the monic chart of this six-parameter even-fixed family, on delta!=0. Ten distinct roots do not force the last two x^2 coefficients to be nonzero. Their coefficient-boundary charts, other rank patches, and the general seven-parameter configuration remain open.',
}
Path(__file__).with_name('next_even_fixed_system.json').write_text(json.dumps(out, indent=2)+'\n')
print('Prepared 14 exact equations in six parameters, with full-support and ten-root open conditions.')
print('delta =', delta)
print('No saturation, emptiness assertion, or admissible characteristic-zero point was computed.')
