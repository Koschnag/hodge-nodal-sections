#!/usr/bin/env python3
"""Verify the e=-c exceptional-branch proof by exact coefficient identities.
Does not call a Groebner-basis algorithm. Reconstructs all six generators.
The paired endpoint invokes the previously completed R34 theorem, as recorded.
"""
from pathlib import Path
import json
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
ROOT=Path(__file__).parent
a,B,C,d,h,U,V,x,y,b,c=s.symbols('a B C d h U V x y b c')
q=B-C-2*d+2
H=lambda j,p:s.expand((U+j*V)**4+2*p*(U+j*V)**2*U*V+s.Rational(1,5)*p*p*U*U*V*V)
H1=H(1,B); Hd=H(d,C); Hh=H(h,C)
Q=U*U+(2-B)*U*V+V*V;K=s.expand(V*(U+a*V)*Q)
A=s.Poly(H1-Hd-2*q*K,U,V)
D=s.Poly(s.cancel((Hh-Hd)/(h-d))-4*K,U,V)
for p in [A,D]:
 assert p.coeff_monomial(U**4)==0
 assert p.coeff_monomial(U**3*V)==0
F=[]
for p in [A,D]:
 for j in [2,3,4]:
  F.append(s.Poly(p.coeff_monomial(U**(4-j)*V**j),a,B,C,d,h).clear_denoms()[1].primitive()[1].as_expr())
# Directly reconstruct P_odd from the actual forms, independently of Schur data.
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x-c*x*y+h*y*y]
P=s.prod(forms);Podd=s.expand((P-P.subs(x,-x))/2)
expected=c*(h-d)*x*y*y*y*(x*x+a*y*y)*((x*x+y*y)**2-b*b*x*x*y*y)
assert s.expand(Podd-expected)==0
# Exact source linkage and polynomial Bezout identity, using QQ sparse arithmetic.
cert=json.loads((ROOT/'opposite_middle_bezout.json').read_text())
R,aa,BB,CC,hh,dd=ring('a,B,C,h,d',QQ,order='grevlex')
g=[R.from_expr(f)for f in F]
assert g==[R.from_expr(s.sympify(v))for v in cert['generators']]
m=[R.from_expr(s.sympify(v))for v in cert['multipliers']]
target=CC*(dd-1)*(hh-1)
assert R.from_expr(s.sympify(cert['target']))==target
assert sum((u*f for u,f in zip(m,g)),R.zero)==target
# End coefficient of the first polynomial identity: 1-d^4=2qa.
assert s.expand(A.coeff_monomial(V**4)-(1-d**4-2*q*a))==0
# Pure odd relation gives the stated endpoint identity.
r1,r2,r3,r4=s.symbols('r1 r2 r3 r4')
odd=s.Poly(b*(r1-r2)*H1+c*r3*Hd-c*r4*Hh,U,V)
assert s.expand(odd.coeff_monomial(V**4)-odd.coeff_monomial(U**4)-c*(r3*(d**4-1)-r4*(h**4-1)))==0
# Involution of the fully paired case h=d is actual and nontrivial.
paired=[s.expand(f.subs(h,d))for f in forms]
assert s.expand(paired[0].subs(x,-x)-paired[0])==0
for i,j in [(1,2),(2,1),(3,4),(4,3)]:
 assert s.expand(paired[i].subs(x,-x)-paired[j])==0
# The paired a=d=1 boundary has five different slopes, hence no pure relation.
slopes=[0,b,-b,c,-c]
Vm=s.Matrix([[v**j for v in slopes]for j in range(5)])
assert s.expand(Vm.det()-4*b**3*c**3*(b*b-c*c)**2)==0
out={
 'status':'PASS: exact QQ expansion certificate and endpoint proof identities',
 'branch':'e=-c in the monic six-parameter even-fixed family on Delta6!=0',
 'opposite_middle_conclusion':'h!=d is impossible; h=d has a nontrivial shape involution and is excluded by R34 under its recorded ten-root, rank4, full-support assumptions',
 'bezout_target':'C*(d-1)*(h-1)',
 'bezout_generators':6,
 'bezout_multiplier_terms':sum(len(v)for v in m),
 'minimal_hypotheses_for_h_ne_d':'a!=0, c!=0, q=B-C-2d+2!=0, nonzero pure coefficients r3,r4, P in span of powers; pure relation implies Hh in span H1,Hd',
 'rank4_link':'Delta6!=0 gives independence of the first four fifth-power columns; the full-support pure relation then gives rank exactly4',
 'external_dependency':'R34-M shape-group-triviality theorem for the h=d endpoint only; no new literature theorem used',
 'not_claimed':'No exclusion of e+c!=0, no conclusion outside the chart, no general Hodge result'
}
(ROOT/'opposite_middle_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: six generators reconstructed from normalized odd quartics.')
print('PASS: exact QQ Bezout identity C*(d-1)*(h-1),',out['bezout_multiplier_terms'],'multiplier terms.')
print('PASS: product parity, endpoint contradiction, and paired involution verified.')
print('LIMIT: h=d uses the previously established R34 theorem with its hypotheses.')
