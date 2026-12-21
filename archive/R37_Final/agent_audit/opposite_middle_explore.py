#!/usr/bin/env python3
import sympy as s,json,time
from pathlib import Path
a,B,C,d,h,t=s.symbols('a B C d h t'); U,V=s.symbols('U V');q=B-C-2*d+2
H=lambda j,p:s.expand((U+j*V)**4+2*p*(U+j*V)**2*U*V+s.Rational(1,5)*p*p*U*U*V*V)
Q=U*U+(2-B)*U*V+V*V;K=s.expand(V*(U+a*V)*Q)
A=s.Poly(H(1,B)-H(d,C)-2*q*K,U,V)
D=s.Poly(s.cancel((H(h,C)-H(d,C))/(h-d))-4*K,U,V)
F=[s.Poly(A.coeff_monomial(U**(4-j)*V**j),a,B,C,d,h).clear_denoms()[1].primitive()[1].as_expr()for j in [2,3,4]]
F +=[s.Poly(D.coeff_monomial(U**(4-j)*V**j),a,B,C,d,h).clear_denoms()[1].primitive()[1].as_expr()for j in [2,3,4]]
print('F',list(map(str,F)),flush=True)
start=time.time();G=s.groebner(F,a,B,C,h,d,order='grevlex',method='f5b');print('time',time.time()-start,'n',len(G.polys),flush=True)
for p in G.polys:print(s.factor(p.as_expr()),flush=True)
Path(__file__).with_name('opposite_middle_gb.json').write_text(json.dumps({'F':list(map(str,F)),'basis':list(map(str,[p.as_expr()for p in G.polys])),'variables':['a','B','C','h','d']},indent=2)+'\n')
