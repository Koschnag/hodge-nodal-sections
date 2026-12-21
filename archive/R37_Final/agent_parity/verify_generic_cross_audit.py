#!/usr/bin/env python3
"""Independent exact identities for the generic R37 reduction.

No assertion of emptiness is made.  The hypotheses and denominator arguments
are in generic_reduction_cross_audit.md.
"""
from pathlib import Path
import json
import sympy as s
d,h,k,z,rho,ss,pp,U,V,a,r=s.symbols('d h k z rho s p U V a r')
D,H=d*d,h*h
A=D+H
Z=(D+1)*(H+1)
K=D*H+3*D+3*H+1
sm=d+h
p=d*h
m=(d+1)*(h+1)
G=3*sm*K*K*m+8*sm*A*Z*m-32*A*Z*K
kv=4*A/K
B=2*(1-k)
C=k*(D+1)-2*d
E=k*(H+1)-2*h
S=4-2*k
T=k*(D+1)
R=k*(H+1)

def zero(poly):
    assert s.cancel(poly)==0

zero((T-S)*(h**4-1)-(R-S)*(d**4-1)+(D-H)*(k*K-4*A))
zero((T-S).subs(k,kv)-4*(d**4-1)/K)
zero((R-S).subs(k,kv)-4*(h**4-1)/K)
zero(S.subs(k,kv)-4*Z/K)
zero(((T-S)*H*R-(T-R)*S-(R-S)*D*T).subs(k,kv))

def middle(t,q):
    return q*q+16*t*q-6*t*t
mid=(T-S)*middle(h,R)-(T-R)*middle(1,S)-(R-S)*middle(d,T)
zero(mid.subs(k,kv)+8*(d-1)*(d-h)*(h-1)*G/K**3)

def kap(t):
    return (k*k-5)*(t**4+1)-(18*k*k+6)*t*t+16*k*(t**3+t)
N=64*(1-k)**2
W=sm*((k*k-5)*A-18*k*k-6)+16*k*(sm*sm-p+1)
zero(kap(d)-(5*(D-1)**2*(k*k-1)-4*C*C))
zero(kap(d)-kap(h)-(d-h)*W)
zero(((d**4-1)*W+sm*A*(N-kap(d))).subs(k,kv)
     -2*(d-1)*(h-1)*G/K**2)
zero((K*(2*k*D-rho*(3*B+2))-8*(d**4-rho)-8*p*p*(1-rho)).subs(k,kv))

Fz=(k*sm-2)*z*z+2*k*(1-p)*z+2*p-k*sm
zero(C*(h-z)**2-E*(z-d)**2-(d-h)*Fz)

# The eight remaining even equations can use this short coefficient list.
q=2*k
t=sm+r*C
v=[1,a+q+t,p+q*t+1+a*(q+t),q*p+t+a*(p+q*t+1),
   p+a*(q*p+t),a*p]
poly=s.Poly((U+a*V)*(U*U+q*U*V+V*V)*(U*U+t*U*V+p*V*V),U,V)
for j in range(6):
    zero(poly.coeff_monomial(U**(5-j)*V**j)-v[j])

Asp=ss*ss-2*pp
Zsp=pp*pp+ss*ss-2*pp+1
Ksp=pp*pp+3*ss*ss-6*pp+1
msp=pp+ss+1
Gsp=3*ss*Ksp*Ksp*msp+8*ss*Asp*Zsp*msp-32*Asp*Zsp*Ksp
Wsp=ss*((k*k-5)*Asp-18*k*k-6)+16*k*(ss*ss-pp+1)
out={
 'status':'all listed generic reduction identities verified exactly; no emptiness claim',
 'symmetric_notation':{'A':str(Asp),'Z':str(Zsp),'K':str(Ksp),'m':str(msp)},
 'odd_middle_G_compact':str(Gsp),
 'k':str(4*Asp/Ksp),
 'kappa':str(kap(d)),
 'N':str(N),
 'W':str(Wsp),
 'pi':str(1-N*ss*Asp/Wsp),
 'sigma':'8*(pi+p^2)/K',
 'ratio_polynomial':str(Fz.subs({h:ss-d})),
 'ratio_polynomial_symmetric':'(k*s-2)*z^2+2*k*(1-p)*z+2*p-k*s',
 'remaining_even_product_coefficients':list(map(str,v)),
 'limits':'Only the generic branch after excluding L=0,d^2=1,h^2=1,h=+/-d; all denominator and open-condition arguments must be retained.'
}
Path(__file__).with_name('generic_cross_audit_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: endpoint reduction, pivot gaps, and odd middle G.')
print('PASS: symmetric kappa, W, pi and sigma identities.')
print('PASS: ratio quadratic, with its possible leading-coefficient zero retained.')
print('PASS: compact coefficients for all remaining even product equations.')
