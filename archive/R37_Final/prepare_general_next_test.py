#!/usr/bin/env python3
"""Prepare any of 120 general seven-parameter patches with the R37 open factors.

No saturation or existence decision is made here.  The default is rows 0,1,2.
All rows are coefficients of x^(10-j)y^j; row 5 is reserved for f0^5.
"""
from pathlib import Path
from itertools import combinations
import argparse
import json
import sympy as s

parser = argparse.ArgumentParser()
parser.add_argument('--rows', default='0,1,2')
parser.add_argument('--output', default='next_general_system.json')
args = parser.parse_args()
rows = [int(q) for q in args.rows.split(',')]
allowed = [j for j in range(11) if j != 5]
assert len(rows) == 3 and len(set(rows)) == 3 and all(j in allowed for j in rows)
rows.sort()

x,y,ell,b2,d2,b3,d3,b4,d4 = s.symbols('x y ell b2 d2 b3 d3 b4 d4')
forms = [x*y, (x-y)*(x-ell*y), x*x+b2*x*y+d2*y*y,
         x*x+b3*x*y+d3*y*y, x*x+b4*x*y+d4*y*y]
variables = [ell,b2,d2,b3,d3,b4,d4]

def coefficients(f):
    p = s.Poly(f,x,y)
    return [p.coeff_monomial(z) for z in [x*x,x*y,y*y]]

abc = list(map(coefficients,forms))
discs = [s.factor(B*B-4*A*C) for A,B,C in abc]
def pairing(i,j):
    A,B,C = abc[i]
    D,E,F = abc[j]
    return s.expand(B*E-2*(A*F+D*C))

resultants = {}
for i,j in combinations(range(5),2):
    A,B,C = abc[i]
    D,E,F = abc[j]
    res = s.factor(s.det(s.Matrix([[A,B,C,0],[0,A,B,C],
                                   [D,E,F,0],[0,D,E,F]])))
    assert s.expand(4*res-pairing(i,j)**2+discs[i]*discs[j]) == 0
    resultants[f'{i}{j}'] = str(res)

invariants = {}
for i in range(5):
    for j,k in combinations([q for q in range(5) if q!=i],2):
        inv = s.factor(pairing(i,j)**2*discs[k]-pairing(i,k)**2*discs[j])
        assert inv != 0
        invariants[f'{i};{j}{k}'] = str(inv)
assert len(invariants) == 30

def col(poly):
    p=s.Poly(poly,x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])

M=s.Matrix.hstack(*(col(f**5) for f in forms))
P=col(s.prod(forms))
C=M[:,1:4]
J=M.extract(rows,[1,2,3])
delta=s.factor(J.det())
assert delta != 0
u=(J.adjugate()*M.extract(rows,[4])).applyfunc(s.expand)
v=(J.adjugate()*P.extract(rows,[0])).applyfunc(s.expand)
power=(delta*M[:,4]-C*u).applyfunc(s.expand)
product=(delta*P-C*v).applyfunc(s.expand)
assert all(power[j]==product[j]==0 for j in rows)
remaining=[j for j in allowed if j not in rows]
assert len(remaining)==7
relation=[-power[5],-u[0],-u[1],-u[2],delta]
weights=[product[5],v[0],v[1],v[2],0]
full_relation=M*s.Matrix(relation)
representation=delta*P-M*s.Matrix(weights)
assert s.expand(full_relation[5]) == s.expand(representation[5]) == 0
for j in allowed:
    assert s.expand(full_relation[j]-power[j]) == 0
    assert s.expand(representation[j]-product[j]) == 0

out={
 'status':'PREPARED ONLY: no saturation, emptiness assertion, or admissible point',
 'field':'QQ; geometric solutions over algebraically closed characteristic-zero fields',
 'variables':list(map(str,variables)), 'forms':list(map(str,forms)),
 'coefficient_row_convention':'row j is x^(10-j)*y^j',
 'pivot_rows':rows, 'pivot_columns':[1,2,3], 'delta':str(delta),
 'all_120_pivot_row_choices':list(map(list,combinations(allowed,3))),
 'remaining_rows':remaining,
 'seven_power_equations':[str(s.factor(power[j])) for j in remaining],
 'seven_product_equations':[str(s.factor(product[j])) for j in remaining],
 'pure_relation_coefficients':list(map(str,relation)),
 'particular_product_coefficients_numerators':list(map(str,weights)),
 'particular_product_coefficients_denominator':str(delta),
 'discriminants':list(map(str,discs)), 'homogeneous_resultants':resultants,
 'r37_involution_invariants':invariants,
 'nonzero_factors':list(map(str,relation))+list(map(str,discs))
                  +list(resultants.values())+list(invariants.values()),
 'coverage':'Up to projective variable changes and independent form scalings, the normalization covers all five quadratics with ten distinct roots. Under rank four and a unique full-support relation, the three reduced columns have rank three, so the 120 patches cover the whole target locus. This file spells out only the selected patch.',
 'next_test':'Saturate the fourteen-equation ideal on the selected patch by all listed open factors over QQ; obtain an exact unit certificate or an admissible characteristic-zero point/component. If excluded, cover the remaining patches or prove an exact symmetry reduction between them.',
 'limits':'No claim that one patch covers all configurations. The 30 extra nonzero invariants use the completed R37 theorem. A shape solution alone would not prove the downstream Chow/Galois or Hodge claims.'
}
path=Path(args.output)
if not path.is_absolute(): path=Path(__file__).parent/path
path.write_text(json.dumps(out,indent=2)+'\n')
print('Prepared general seven-parameter system on rows',rows)
print('14 equations, 30 R37 invariant open conditions, 120 explicitly enumerated rank patches.')
print('No saturation or characteristic-zero existence decision performed.')
