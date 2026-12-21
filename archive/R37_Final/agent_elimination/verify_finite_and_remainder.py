#!/usr/bin/env python3
"""Exact identity verification for R37 remainder and finite branches.
No Groebner basis is computed. The d=-1,h=±i certificate is verified by direct
QQ polynomial multiplication after reconstructing its four necessary equations.
"""
from pathlib import Path
import hashlib,json
import sympy as s
from finite_i_system import necessary_system
ROOT=Path(__file__).parent
U,V,z,a,B,C,E,d,h,c,e,j=s.symbols('U V z a B C E d h c e j')
Q=(U+V)**2-B*U*V
H=lambda k,t:5*(U+k*V)**4+10*t*(U+k*V)**2*U*V+t*t*U*U*V*V
r1=s.rem(H(1,B).subs({U:z,V:1}),Q.subs({U:z,V:1}),z)
rd=s.rem(H(d,C).subs({U:z,V:1}),Q.subs({U:z,V:1}),z)
rem_matrix=s.Matrix([[s.expand(r1).coeff(z),s.expand(rd).coeff(z)],
                     [r1.subs(z,0),rd.subs(z,0)]])
T=B*(d*d+1)+2*C-2*(d-1)**2
assert s.expand(rem_matrix.det()-80*B*B*(d*d-1)*T)==0
print('Remainder determinant verified: 80 B²(d²−1)T.')
# Mixed case d=1,h=-1: antisymmetric even pure equations.
phi=sum(a**k for k in range(5));q=3*a*a-2*a+3
F=phi*(2*E-1)-a*(1+a+a*a)
G=phi*(E*E-6*E+2)-2*a*a
N=phi+a*(1+a+a*a)
assert s.expand(4*phi*G-F*(2*phi*E+N-12*phi)+(a+1)**6*q)==0
assert s.expand(s.rem(F,q,a)-(4*a-6)*(E-8)/27)==0
assert s.rem(8*(a-1)**2+4*(a+1)**2,q,a)==0
HV=lambda k,t:s.Matrix([5,10*(t+2*k),t*t+20*t*k+30*k*k,10*k*k*(t+2*k),5*k**4])
mixed_det=s.factor(s.Matrix.hstack(HV(1,B),HV(1,-4),HV(-1,8)).extract([0,1,2],[0,1,2]).det())
assert s.expand(mixed_det-400*(B+4)*(B+20))==0
L=c+e;K=e-c
P1=K+(a+2-B)*L;P2=(a+2-B)*K+(1+a*(2-B))*L
product_det=s.Matrix([[5,5,L],[10*(B+2),10*(c*c+2),P1],[B*B+20*B+30,c**4+20*c*c+30,P2]]).det()
product_obstruction=B*(B+3*c*c)*(e*e-c*c)-4*c*c*(11*B+c*c)
assert s.cancel(K*product_det.subs(a,L/K)-5*(c*c-B)*product_obstruction)==0
assert product_obstruction.subs({B:-20,c*c:-4,e*e:8})==4096
print('Mixed d=1,h=-1 branch identities verified, final obstruction 4096.')
# d=1,h=±i: fixed elementary Bezout identity.
f=3*a**4+2*a**3+2*a*a+2*a+3
g=3*a**4+3*a**3+2*a*a+3*a+3
u=a**3/s.Integer(4)+a*a/s.Integer(4)+11*a/s.Integer(12)+1
v=-a**3/s.Integer(4)-a*a/s.Integer(6)-11*a/s.Integer(12)-s.Rational(2,3)
assert s.expand(u*f+v*g)==1
assert s.expand((a-1)*f-(a-a**4-3+3*a**5))==0
assert s.expand((a-1)*g-(a*a-a**3-3+3*a**5))==0
print('d=1,h=±i branch elementary unit identity verified.')
# d=-1,h=±i: direct rational unit certificate, no Groebner calls.
cert_path=ROOT/'finite_i_unit_certificate.json'
cert=json.loads(cert_path.read_text())
a2,B2,necess=necessary_system()
expected=[s.expand(p).xreplace({s.I:j}) for p in necess]+[j*j+1]
# xreplace is safe: coefficients are expanded linear polynomials in I.
recorded=list(map(s.sympify,cert['generators']))
assert len(recorded)==5
assert all(s.Poly(z-w,a,B,j).is_zero for z,w in zip(expected,recorded))
mult=list(map(s.sympify,cert['multipliers']))
assert len(mult)==5
assert s.Poly(s.Add(*(f*g for f,g in zip(mult,recorded)))-1,a,B,j).is_zero
print('d=-1,h=±i: explicit QQ[a,B,j] identity 1=sum multipliers*generators verified.')
out={'status':'all exact identities verified','field':'QQ',
 'remainder_determinant':str(80*B*B*(d*d-1)*T),
 'mixed_branch_final_obstruction':4096,
 'finite_i_certificate_sha256':hashlib.sha256(cert_path.read_bytes()).hexdigest(),
 'finite_i_multiplier_terms':cert['multiplier_terms'],
 'finite_i_max_multiplier_degree':cert['max_multiplier_total_degree'],
 'no_groebner_method_used_by_verifier':True}
(ROOT/'finite_remainder_verification_summary.json').write_text(json.dumps(out,indent=2)+'\n')
