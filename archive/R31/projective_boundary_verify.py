#!/usr/bin/env python3
"""Exact R31 verifier for missing c5=0 chart of double-transposition invariant planes.
No Groebner computation: direct original-coordinate identity, substitutions, and degree-2 resultant.
"""
import json
from pathlib import Path
import sympy as s
T,W,E=s.symbols('T W E')
a,c,r,u,v,w,eta=s.symbols('a c r u v w eta')
A,B,z=s.symbols('A B z')
coords=[(-a*T-c*E)/2,(-a*T+c*E)/2,(T+E)/2,(T-E)/2,W]
original=16*(sum(x**5 for x in coords)-5*eta*s.prod(coords))
F=(1-a**5)*T**5+10*(1-a**3*r)*T**3*E**2+5*(1-a*r**2)*T*E**4+16*W**5-5*eta*W*(a*a*T*T-r*E*E)*(T*T-E*E)
assert s.expand(original-F.subs(r,c*c))==0
q=u*T*T+v*T*W+w*W*W
R=s.Poly(s.rem(F,E*E+q,E),T,W)
co=[s.factor(R.coeff_monomial(T**(5-i)*W**i)) for i in range(6)]
assert co[5]==16-5*eta*r*w*w
# Re-express a^5=A²B, a³r=AB, ar²=B, eta*r=e and eta*a²=eA.
e=s.Rational(16,5)/w**2
cs=[1-A*A*B+10*(A*B-1)*u+5*(1-B)*u*u,
 -5*(-2*A*B*v+e*A*(u+1)+2*B*u*v+e*u*(u+1)-2*u*v+2*v),
 -5*(-2*A*B*w+e*A*v+2*B*u*w+B*v*v+2*e*u*v+e*v-2*u*w-v*v+2*w),
 -5*(e*A*w+2*B*v*w+2*e*u*w+e*v*v+e*w-2*v*w),
 -5*w*(B*w+2*e*v-w),s.Integer(0)]
for j in range(6):
 actual=co[j].subs(eta,s.Rational(16,5)/(r*w*w))
 predicted=cs[j].subs({A:a*a/r,B:a*r*r})
 assert s.cancel(actual-predicted)==0
vf=-s.Rational(5,32)*(B-1)*w**3
uf=-(A+1)/2+s.Rational(75,2048)*(B-1)**2*w**5
assert s.cancel(cs[4].subs(v,vf))==0
assert s.cancel(cs[3].subs({v:vf,u:uf}))==0
reduced=[]
for i in range(3):
 p=s.factor(cs[i].subs({u:uf,v:vf}))
 p=s.cancel(p*w*w if i==1 else p/w if i==2 else p)
 p=s.expand(p).subs(w**5,z).subs(w**10,z*z)
 reduced.append(s.factor(p))
L=125*(B-1)**3*z-2048*((3*B-1)*A+B-3)
assert s.expand(reduced[2]+s.Rational(5,2048)*L)==0
# B=1 exceptional denominator: L=-4096(A-1).
assert s.expand(L.subs(B,1)+4096*(A-1))==0
assert all(s.expand(p.subs({A:1,B:1}))==0 for p in reduced)
# Other branch; exact small resultant, with no numerical sampling.
zf=2048*((3*B-1)*A+B-3)/(125*(B-1)**3)
H1=31*A*A*B*B-14*A*A*B-A*A+34*A*B*B-100*A*B+34*A-B*B-14*B+31
H0=71*A*A*B*B+26*A*A*B-A*A-6*A*B*B-180*A*B-6*A-B*B+26*B+71
assert s.cancel(reduced[0].subs(z,zf)-H0/(20*(B-1)))==0
assert s.cancel(reduced[1].subs(z,zf)+4*H1/(5*(B-1)**2))==0
res=s.factor(s.resultant(H0,H1,A))
expected=-102400*(B-1)**4*(B+1)**2*(B*B-18*B+1)
assert s.expand(res-expected)==0
lead0=s.Poly(H0,A).LC(); lead1=s.Poly(H1,A).LC()
assert s.expand(lead0-lead1-40*B*(B+1))==0
assert s.gcd(lead0,lead1)==1
# eta^5 reconstruction from w^5=z and r^5=B²/A, valid once B !=0.
eta5=s.Rational(16,5)**5*A/(B*B*z*z)
assert s.cancel(eta5.subs({A:a*a/r,B:a*r*r,z:w**5})-(s.Rational(16,5)/(r*w*w))**5)==0
# B=A=1 entails r=a², a⁵=1; plane contains the isolated boundary line
# z1=-a*z3,z2=-a*z4,z5=0 (or reversed pairing when c=-a).
line_sub={c:a,W:0}
assert s.expand((coords[0]+a*coords[2]).subs(line_sub))==0
assert s.expand((coords[1]+a*coords[3]).subs(line_sub))==0
# c=-a yields cross pairing.
assert s.expand((coords[0]+a*coords[3]).subs({c:-a,W:0}))==0
assert s.expand((coords[1]+a*coords[2]).subs({c:-a,W:0}))==0
# Direct factorization on A=B=1: u=-1,v=0,w²=16/(5eta a²).
Fspecial=s.rem(s.expand(F.subs(r,a*a)),a**5-1,a)
Q=E*E-T*T+w*W*W
Rspecial=s.rem(Fspecial,Q,E)
assert s.cancel(Rspecial.subs(eta,s.Rational(16,5)/(a*a*w*w)))==0
result={
 'status':'all exact assertions passed',
 'sympy_version':s.__version__,
 'residue_coefficients':[str(x) for x in co],
 'u':str(uf),'v':str(vf), 'L':str(L),'H0':str(H0),'H1':str(H1),
 'resultant':str(res),'eta_fifth_power':str(eta5),
 'generic_conclusion':'Every horizontal smooth invariant conic in c5=0 lies in a plane through an isolated boundary line; R24 applies.',
 'scope':'Uses eta nonconstant, r != 0; all other chart normalization exceptions are treated geometrically in scope note.'}
Path(__file__).with_name('projective_boundary_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
