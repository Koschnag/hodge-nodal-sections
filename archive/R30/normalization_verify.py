#!/usr/bin/env python3
"""Independent original-coordinate normalization and next-boundary coefficient check."""
import sympy as s,json
from pathlib import Path
S,T,Z,a1,a2,c,eta=s.symbols('S T Z a1 a2 c eta',nonzero=True)
zz=[(S-c*Z)/(2*a1),(S+c*Z)/(2*a1),(T+Z)/(2*a2),(T-Z)/(2*a2),-S-T]
assert s.cancel(a1*(zz[0]+zz[1])+a2*(zz[2]+zz[3])+zz[4])==0
assert s.cancel(zz[0]-zz[1]+(c*a2/a1)*(zz[2]-zz[3]))==0
A=a1**-5;B=a2**-5;p=eta/(a1*a1*a2*a2);r=c*c
F=A*(S**5+10*r*S**3*Z**2+5*r*r*S*Z**4)+B*(T**5+10*T**3*Z**2+5*T*Z**4)-16*(S+T)**5+5*p*(S+T)*(S*S-r*Z*Z)*(T*T-Z*Z)
assert s.cancel(16*(sum(z**5 for z in zz)-5*eta*s.prod(zz))-F)==0
assert s.cancel(p**5-eta**5*A*A*B*B)==0
b1,b2,b3,b4=s.symbols('b1 b2 b3 b4',nonzero=True)
Qold=b1*(zz[0]+zz[1])**2+b2*(zz[0]+zz[1])*(zz[2]+zz[3])+b3*(zz[2]+zz[3])**2+b4*(zz[2]-zz[3])**2
x=b1*a2/(b2*a1);y=b3*a1/(b2*a2);b=b4*a1/(b2*a2)
assert s.cancel(a1*a2*Qold/b2-(x*S*S+S*T+y*T*T+b*Z*Z))==0
# Exact proposed next-test reduction only; no boundary classification asserted.
u,v,w,rr,alpha,tau,W=s.symbols('u v w rr alpha tau W')
Fb=S**5+10*rr*S**3*W+5*rr**2*S*W**2+(1-16*alpha)*T**5+10*T**3*W+5*T*W**2+5*tau*T*(S*S-rr*W)*(T*T-W)
rem=s.Poly(Fb.subs(W,-u*S*S-v*S*T-w*T*T),S,T)
assert s.expand(rem.coeff_monomial(S**5)-(5*(rr*u)**2-10*rr*u+1))==0
assert s.expand(rem.coeff_monomial(T**5)-(1-16*alpha-10*w+5*w*w+5*tau*rr*w*(1+w)))==0
cert={'status':'all exact assertions passed','original_quintic':'sum(z_i^5)-5*eta*product(z_i)',
 'normalization':'16 times original restricted quintic equals the stated F exactly',
 'parameter_relation':'p^5=eta^5*A^2*B^2',
 'conic_coordinate_map':{'x':str(x),'y':str(y),'b':str(b)},
 'next_boundary_S5':'5*(r*u)^2-10*r*u+1',
 'next_boundary_T5':'1-16*alpha-10*w+5*w^2+5*tau*r*w*(1+w)',
 'scope':'Verifies our normalization independently; does not decide the origin of the discrepancy with the terse published x=3/4 identification.'}
out=Path(__file__).with_name('normalization_certificate.json');out.write_text(json.dumps(cert,indent=2)+'\n')
print(json.dumps(cert,indent=2))
