#!/usr/bin/env python3
"""Independent affine-residue audit for the c5=0 invariant-plane chart."""
import json
from pathlib import Path
import sympy as s
t,A,B,z,w,u,v=s.symbols('t A B z w u v')
P=u+v*t+w*t*t
# T=1; this identity is equivalent to the original homogeneous degree-five residue.
# A=a²/r, B=ar²; the t^5 coefficient has already forced eta*r=16/(5w²).
F=1-A*A*B-10*(1-A*B)*P+5*(1-B)*P*P+16*t**5-16*t*(A+P)*(1+P)/w**2
E=[s.expand(F).coeff(t,i) for i in range(6)]
assert E[5]==0
v0=-5*(B-1)*w**3/32
u0=-(A+1)/2+75*(B-1)**2*w**5/2048
assert s.cancel(E[4].subs(v,v0))==0
assert s.cancel(E[3].subs({u:u0,v:v0}))==0
D=[s.factor(e.subs({u:u0,v:v0})) for e in E]
L=125*(B-1)**3*z-2048*((3*B-1)*A+B-3)
assert s.cancel(D[2]+5*w*L.subs(z,w**5)/2048)==0
assert L.subs(B,1)==-4096*(A-1)
assert all(s.cancel(e.subs({A:1,B:1}))==0 for e in D)
# Express the two other identities using z=w^5, with only w!=0 divided.
D0=s.Poly(D[0],w)
D1=s.Poly(s.cancel(w*w*D[1]),w)
assert all(power[0]%5==0 for power,_ in D0.terms()+D1.terms())
f0=sum(coef*z**(power[0]//5) for power,coef in D0.terms())
f1=sum(coef*z**(power[0]//5) for power,coef in D1.terms())
z0=2048*((3*B-1)*A+B-3)/(125*(B-1)**3)
H0=s.cancel(20*(B-1)*f0.subs(z,z0)).expand()
H1=s.cancel(-5*(B-1)**2*f1.subs(z,z0)/4).expand()
resultant=s.factor(s.resultant(H0,H1,A))
assert resultant==-102400*(B-1)**4*(B+1)**2*(B*B-18*B+1)
lc0=s.Poly(H0,A).LC();lc1=s.Poly(H1,A).LC()
assert s.gcd(lc0,lc1)==1
assert resultant.subs(B,0)!=0
assert s.gcd(s.Poly(resultant,B).sqf_part(),s.Poly(B,B))==s.Poly(1,B)
# Neither r nor a can vary once A,B are fixed and nonzero.
a,r=s.symbols('a r')
assert s.cancel((A*A*B).subs({A:a*a/r,B:a*r*r})-a**5)==0
assert s.cancel((B*B/A).subs({A:a*a/r,B:a*r*r})-r**5)==0
eta5=(s.Rational(16,5)**5)*A/(B*B*z*z)
assert s.cancel(eta5.subs({A:a*a/r,B:a*r*r,z:w**5})-(s.Rational(16,5)/(r*w*w))**5)==0
# B=1,A=1 is the isolated-line branch. No claim that these conics do not exist.
assert s.cancel(u0.subs({A:1,B:1})+1)==0
assert v0.subs(B,1)==0
output={'status':'all independent exact assertions passed','method':'dehomogenized residue, separate exact derivation','resultant':str(resultant),'leading_coefficient_gcd':str(s.gcd(lc0,lc1)),'eta5':str(eta5),'scope':'All B!=1 solutions have finite eta. B=1 means A=1 and a plane through an isolated boundary line; use prior R24 for Galois-invariants. Plane eigen-types(3,0),(2,1),(1,2) covered as detailed in audit note.'}
Path(__file__).with_name('projective_boundary_independent_certificate.json').write_text(json.dumps(output,indent=2)+'\n')
print('all independent exact assertions passed')
