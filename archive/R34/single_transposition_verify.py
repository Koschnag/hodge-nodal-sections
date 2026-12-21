#!/usr/bin/env python3
"""Exact certificates excluding full-support-five product cases with one transposition.

Geometric hypotheses and quotient-basis argument are in the derivation. The
polynomial ideal certificates below are checked by direct multiplication.
"""
import json
from pathlib import Path
import sympy as s

z,c,k=s.symbols('z c k')
S=z+c
Q=k*(z*z+z+1)
R=s.Poly(32*S**5-40*S**3*Q+10*S*Q**2,z)
coeff=[R.nth(i) for i in range(6)]
E=[s.expand((coeff[2]-2*coeff[1])/10),
   s.expand((coeff[3]-2*coeff[1])/10),
   s.expand((coeff[4]-coeff[1])/10)]

# Bezout certificates; every coefficient is a rational polynomial.
C=[
 [-(208*c**3-40*c*c*k+160*c*c-3*c*k*k-84*c*k-160*c+3*k*k-88)/768,
  (416*c**3-28*c*c*k-96*c*c-3*c*k*k-156*c*k-176*c+3*k*k-64*k+96)/1536,
  (8*c*k-96*c-3*k*k+64*k-96)/1536],
 [-(272*c**3-56*c*c*k+224*c*c-3*c*k*k-108*c*k-176*c+3*k*k-80)/48,
  (544*c**3-44*c*c*k-96*c*c-3*c*k*k-180*c*k-160*c+3*k*k-104*k+96)/96,
  -(8*c*k+192*c+3*k*k-104*k)/96]
]
targets=[c*c-c,k*k-4*k]
assert all(s.expand(sum(a*b for a,b in zip(row,E))-target)==0
           for row,target in zip(C,targets))
G=s.groebner(targets,c,k,domain=s.QQ)
assert all(G.reduce(e)[1]==0 for e in E)
assert [p.as_expr() for p in s.groebner(E,c,k,domain=s.QQ).polys]==targets

# The complementary S=1 chart (the coefficient of z is zero).
S0=s.Integer(1)
R0=s.Poly(32*S0**5-40*S0**3*Q+10*S0*Q**2,z)
a0=[R0.nth(i) for i in range(6)]
E0=[s.expand((a0[2]-2*a0[1])/10),s.expand((a0[3]-2*a0[1])/10),
    s.expand((a0[4]-a0[1])/10)]
assert all(s.expand(left-right)==0 for left,right in
           zip(E0,[-k*(k-4),-2*k*(k-4),-k*(k-4)]))

survivors=[]
for SS,expected in [(z,[0,-32,32]),(z+1,[32,32,0]),(s.Integer(1),[-32,0,32])]:
 QQ=4*(z*z+z+1)
 RR=s.expand(32*SS**5-40*SS**3*QQ+10*SS*QQ**2)
 assert s.expand(RR-expected[0]*z**5-expected[1]-expected[2]*(z+1)**5)==0
 assert sum(v!=0 for v in expected)==2
 survivors.append({'S':str(SS),'Q':str(QQ),'pair_sum_coefficients':expected})

# Product membership fixes Q by a complete three-linear-form identity.
assert s.expand(z**5+1-(z+1)**5+5*z*(z+1)*(z*z+z+1))==0

# One odd fixed form: the odd part cannot be proportional to (xy)^5
# unless the mean S vanishes, making the transposed forms proportional.
x,y,a,b,d=s.symbols('x y a b d')
mean=a*x*x+b*y*y
odd=d*x*y
diff=s.expand((mean+odd)**5-(mean-odd)**5)
divided=s.cancel(diff/(2*odd))
assert s.expand(divided-(5*mean**4+10*mean**2*odd**2+odd**4))==0
assert s.expand(divided.subs(x,0))==5*b**4*y**8
assert s.expand(divided.subs(y,0))==5*a**4*x**8

out={'status':'all exact assertions and direct ideal certificates passed',
 'equations':[str(e) for e in E],
 'ideal_generators':[str(t) for t in targets],
 'bezout_rows':[[str(v) for v in row] for row in C],
 'complementary_chart_equations':[str(e) for e in E0],
 'survivors_all_support_four':survivors,
 'scope':'Characteristic zero, ten distinct roots, form span three, pure fifth-power span four, unique full-support-five relation, product in that span. Any shape involution whose permutation is a single transposition is impossible. The quotient-basis normalization is not asserted to lift to a PGL2 reparametrization.'}
Path(__file__).with_name('single_transposition_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: single-transposition exclusion; both normalization charts; direct Bezout certificates; every survivor has support four.')
