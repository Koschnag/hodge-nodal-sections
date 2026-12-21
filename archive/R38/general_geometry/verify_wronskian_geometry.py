#!/usr/bin/env python3
"""Independent exact checks for the R38 Wronskian chart-coverage argument."""
from pathlib import Path
from itertools import combinations
import json
import sympy as s

ROOT=Path(__file__).resolve().parent
checks=[]
def zero(name, expr):
    assert s.expand(s.cancel(expr))==0,(name,s.factor(expr))
    checks.append(name)
def check(name, value):
    assert value,name
    checks.append(name)

# The leading determinant for four distinct local orders is Vandermonde.
a=s.symbols('a0:4')
fall=lambda n,j:s.prod(n-r for r in range(j))
D=s.Matrix([[fall(n,j) for n in a] for j in range(4)])
zero('falling_factorial_vandermonde',
     D.det()-s.prod(a[j]-a[i] for i in range(4) for j in range(i+1,4)))

# Generic common multiplier and coordinate change through derivative order 3.
g0,g1,g2,g3,t1,t2,t3=s.symbols('g0 g1 g2 g3 t1 t2 t3')
mult=s.Matrix([[g0,0,0,0],[g1,g0,0,0],
               [g2,2*g1,g0,0],[g3,3*g2,3*g1,g0]])
chain=s.Matrix([[1,0,0,0],[0,t1,0,0],
                [0,t2,t1*t1,0],[0,t3,3*t1*t2,t1**3]])
zero('unit_multiplier_determinant',mult.det()-g0**4)
zero('coordinate_change_determinant',chain.det()-t1**6)
zero('combined_wronskian_transform',(mult*chain).det()-g0**4*t1**6)
zero('two_jet_transform',(mult[:3,:3]*chain[:3,:3]).det()-g0**3*t1**3)
u=s.symbols('u',nonzero=True)
zero('infinity_transition_degree_28',(u**10)**4*(-u**-2)**6-u**28)
check('global_degree',4*10+6*(-2)==28)
check('maximum_affine_degree',sum([7,8,9,10])-sum(range(4))==28)

# Vanishing orders of a 4-space containing a section of exact order 5.
# This finite verification checks only the arithmetic classification;
# existence of adapted bases and the Wronskian formula are proved in prose.
sequences=[(0,)+tail for tail in combinations(range(1,11),3) if 5 in tail]
weights={seq:sum(seq)-6 for seq in sequences}
good=[seq for seq in sequences if sum(v<3 for v in seq)==3]
bad=[seq for seq in sequences if sum(v<3 for v in seq)<=2]
check('good_vanishing_sequence_exactly_0125',good==[(0,1,2,5)])
check('all_marked_weights_at_least_two',min(weights.values())==2)
check('bad_weight_at_least_three',min(weights[seq] for seq in bad)==3)
check('residual_degree',28-2*10==8)
check('at_least_two_good_roots',10-(28-2*10)==2)

# Leading coefficient at a simple root for the ordered basis
# (f_i^5,s_1,s_2,s_3), using Taylor coefficients, not raw derivatives.
t,v,w=s.symbols('t v w')
others=[[s.Symbol(f'z{j}{r}') for r in range(4)] for j in range(3)]
f=v*t+w*t*t
first=[s.Poly(s.diff(f**5,t,r),t).coeff_monomial(t**2) for r in range(4)]
# After factoring t^2 from the first column, its value at zero is
# (0,0,0,60*v^5); all columns are polynomial.
for r in range(4):
    zero('first_column_divisible_by_t2_'+str(r),
         s.rem(s.diff(f**5,t,r),t*t,t))
leadmat=s.Matrix([[first[r]]+[s.factorial(r)*others[j][r] for j in range(3)] for r in range(4)])
jet=s.Matrix([[others[j][r] for j in range(3)] for r in range(3)])
zero('local_residual_coefficient',leadmat.det()+120*v**5*jet.det())

# Generic cofactor kernel of a 3x4 matrix. Rank three plus a full-support
# kernel vector implies that all four maximal minors are nonzero.
zz=s.symbols('j0:12')
J=s.Matrix(3,4,zz)
cof=s.Matrix([(-1)**j*J[:,[k for k in range(4) if k!=j]].det() for j in range(4)])
for r in range(3):
    zero('cofactor_kernel_'+str(r),(J*cof)[r])

# Reconstruct the exact pre-existing row-012 pivot from the source system.
source=ROOT.parent/'inputs/r37_general_system.json'
data=json.loads(source.read_text())
x,y,ell,b2,d2,b3,d3,b4,d4=s.symbols('x y ell b2 d2 b3 d3 b4 d4')
local={str(v):v for v in [x,y,ell,b2,d2,b3,d3,b4,d4]}
forms=[s.sympify(v,locals=local) for v in data['forms']]
M=s.Matrix([[s.Poly(s.expand(forms[j]**5),x,y).coeff_monomial(x**(10-r)*y**r)
             for j in [1,2,3,4]] for r in [0,1,2]])
check('source_pivot_rows',data['pivot_rows']==[0,1,2])
check('source_pivot_columns',data['pivot_columns']==[1,2,3])
zero('existing_selected_delta',M[:,:3].det()-s.sympify(data['delta'],locals=local))
for col,(b,d) in enumerate([(-ell-1,ell),(b2,d2),(b3,d3),(b4,d4)]):
    expected=[1,5*b,10*b*b+5*d]
    for row in range(3):
        zero(f'monic_fifth_power_jet_{col}_{row}',M[row,col]-expected[row])

out={
'date':'2026-12-06',
'status':'all exact assertions passed',
'checks':checks,'number_of_checks':len(checks),
'claim':'At least two of the ten distinct quadratic roots have full order-two jet rank; after a projective variable change and relabeling the pre-existing row-012 chart covers every characteristic-zero target configuration.',
'minimum_assumptions_for_good_roots':['five nonzero binary quadratics over an algebraically closed characteristic-zero field','the product has ten distinct roots','fifth powers span a four-dimensional vector space'],
'additional_assumption_for_every_three_column_minor':'the unique fifth-power relation has all five coefficients nonzero',
'not_used':['product belongs to fifth-power span','quadratic form rank three','R37 involution invariants'],
'residual_octic':'The Wronskian section is divisible by P^2; its nonzero quotient has degree eight. Its common roots with P are exactly the roots where the order-two jet rank is at most two.',
'local_coefficient':'For the ordered basis (f_i^5,s1,s2,s3), [t^2]W=-120*(f_i_prime(0))^5*det(Taylor_jet_rows_012(s1,s2,s3)).',
'source':'Dan Laksov, Wronskians and Pluecker formulas for linear systems on curves, Ann. Sci. ENS 17 (1984), 45-66, Theorem 15, doi:10.24033/asens.1465.',
'limits':'The chart-coverage theorem does not prove that the selected fourteen-equation system is empty, does not classify the endpoint-evaluation exception, and makes no general Hodge claim.',
'sympy_version':s.__version__
}
(ROOT/'wronskian_geometry_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} exact assertions.')
print('The global existence argument is proved in wronskian_geometry_audit.md; the code verifies its determinant and jet identities.')

