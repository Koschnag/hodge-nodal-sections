#!/usr/bin/env python3
"""Exact coordinate verification for order-3 / order-5 stabilizer arguments."""
import json
from pathlib import Path
import sympy as s
a,b,c,t,u,v,eta,o=s.symbols('a b c t u v eta o')
z=[a*t+u+v,a*t+o*u+o**2*v,a*t+o**2*u+o*v,b*t,c*t]
mod=o*o+o+1
red=lambda f:s.rem(s.expand(f),mod,o)
F=red(sum(x**5 for x in z)-5*eta*s.prod(z))
assert red(F-F.xreplace({u:v,v:u}))==0
assert s.expand(F.subs(t,0)-15*u*v*(u**3+v**3))==0
# Ambient involution (23) is exactly u<->v.
assert red(z[0]-z[0].xreplace({u:v,v:u}))==0
assert red(z[1]-z[2].xreplace({u:v,v:u}))==0
assert red(z[2]-z[1].xreplace({u:v,v:u}))==0
# The order-3 diagonal action permutes the first three ambient coords.
act=lambda f:f.subs({u:o*u,v:o**2*v}, simultaneous=True)
assert red(act(z[0])-z[1])==0
assert red(act(z[1])-z[2])==0
assert red(act(z[2])-z[0])==0
alpha,beta=s.symbols('alpha beta')
Q0=alpha*t*t+beta*u*v
Q1=alpha*t*u+beta*v*v
Q2=alpha*t*v+beta*u*u
assert red(act(Q0)-Q0)==0
assert red(act(Q1)-o*Q1)==0
assert red(act(Q2)-o**2*Q2)==0
assert s.expand(Q1.xreplace({u:v,v:u})-Q2)==0
assert red(act(Q1*Q2)-Q1*Q2)==0
# No even eigenquadric is missed: six monomials have exactly these weights.
weights={0:[],1:[],2:[]}
for i in range(3):
 for j in range(3-i):
  k=2-i-j
  weights[(j+2*k)%3].append(str(t**i*u**j*v**k))
assert sorted(weights[0])==sorted([str(t*t),str(u*v)])
assert sorted(weights[1])==sorted([str(t*u),str(v*v)])
assert sorted(weights[2])==sorted([str(t*v),str(u*u)])
# Any fixed eigenpoint of standard 5-cycle is (1,rho,...,rho^4), rho^5=1.
rho=s.symbols('rho')
z5=[rho**i for i in range(5)]
assert s.rem(sum(x**5 for x in z5)-5*eta*s.prod(z5),rho**5-1,rho)==5-5*eta
result={'status':'all exact assertions passed','sympy_version':s.__version__,
'order3_restricted_quintic':str(F),'order3_t0':str(F.subs(t,0)),
'quadratic_character_spaces':weights,'order5_fixed_point_value':'5 - 5*eta',
'proof_scope':'Geometric representation and finite-group arguments are explained in scope note, not formally verified by this script.'}
Path(__file__).with_name('permutation_symmetry_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
