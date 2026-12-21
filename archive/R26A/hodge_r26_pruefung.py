#!/usr/bin/env python3
"""Exact polynomial checks for R26-A. No floating-point computations."""
import sympy as s
import json
from pathlib import Path
z,a,x,r,A,B,p,u,v,w,D,S,T,b,k,t=s.symbols('z a x r A B p u v w D S T b k t')
m=s.cyclotomic_poly(5,z)
def red(f):
    n,d=s.cancel(f).as_numer_denom()
    return s.rem(n*s.invert(d,m,z),m,z).expand()
def zero(f): assert s.cancel(f)==0, f

def nz(f): assert red(f)!=0, f

# Direct quintic restriction, with independent original plane coordinates.
a1,a2,c,eta=s.symbols('a1 a2 c eta',nonzero=True)
coords=[(S-c*D)/(2*a1),(S+c*D)/(2*a1),(T+D)/(2*a2),(T-D)/(2*a2),-S-T]
F=A*(S**5+10*r*S**3*D**2+5*r**2*S*D**4)+B*(T**5+10*T**3*D**2+5*T*D**4)-16*(S+T)**5+5*p*(S+T)*(S**2-r*D**2)*(T**2-D**2)
zero(16*(sum(q**5 for q in coords)-5*eta*s.prod(coords))-F.subs({A:a1**-5,B:a2**-5,r:c**2,p:eta/(a1**2*a2**2)}))
Fx=s.Poly(F.subs({S:1,T:x-1}).expand(),D)
F0=A+B*(x-1)**5-16*x**5+5*p*x*(x-1)**2
F2=10*A*r+10*B*(x-1)**3-5*p*x*(1+r*(x-1)**2)
F4=5*(A*r*r-B)+5*(B+p*r)*x
for i,f in [(0,F0),(2,F2),(4,F4)]:zero(Fx.nth(i)-f)
print('original restriction and F0/F2/F4: OK')

# Finite W-monic chart, r=0, including A=0 or B=0.
W=s.symbols('W')
Fmon=F.subs(D**2,W).subs(W,-u*S**2-v*S*T-w*T**2).expand()
f=[Fmon.coeff(S,5-i).coeff(T,i) for i in range(6)]
L=5*w*w-10*w+1
solB=16/L; solv=L/(2*(w-1)); solu=2*(w-1)-p*(7*w*w-10*w-1)/32
sub={B:solB,v:solv,u:solu}
zero(f[3].subs(r,0).subs(sub,simultaneous=True)+10*(w-3)**2*(p*w*(w-1)**2-2*(w+1)**2)/((w-1)**2*L))
q4=w**4-92*w**3+134*w*w-28*w+1
solp=2*(w+1)**2/(w*(w-1)**2); U=L**2/(16*w*(w-1)**2); AA=16-5*solp*U
zero(f[1].subs(r,0).subs({B:solB,v:solv,u:U,p:solp},simultaneous=True)+5*(w-3)*(w+1)*q4/(16*w*w*(w-1)**4))
assert s.degree(s.gcd(s.cancel(AA).as_numer_denom()[0],q4),w)==0
assert AA.subs(w,-1)==16
AA0=5*p*p-20*p+16
J=s.Matrix(f).jacobian([A,B,u,v,w,r]).subs({r:0,w:3,B:1,v:4,u:4-p,A:AA0},simultaneous=True)
Jdet=s.factor(J.det())
zero(Jdet-480000*(p-1)*(3*p-8)*(p*p-12*p+16))
assert s.degree(s.gcd(AA0,Jdet),p)==0
print('finite monic chart: no horizontal branch at r=0, AB=0')

# New binary-conic boundary: q=(x-a)(x-z*a), residual cubic C.
q=(x-a)*(x-z*a); A0=16*a**5
C=s.div(A0-16*x**5,s.expand(q),x)[0]
assert red(s.rem(A0-16*x**5,s.expand(q),x))==0
C=red(C)
ss=a*(1+z)
B1=-4*z*z-2*z-4 # b/r divided by a^2
P1=-32*z**3-64*z*z-32*z # p/r divided by a^4
bb=B1*a*a; pp=P1*a**4
ell=16*bb*(x+2*ss)
# Check the entire polynomial identity independently of root evaluations.
assert red(10*A0-5*pp*x-bb*C-q*ell)==0
# Check root evaluation system and its invertibility.
C1=red(C.subs(x,a)); C2=red(C.subs(x,z*a))
assert red(C1+80*a**3/(1-z))==0
assert red(C2-80*a**3*z**4/(1-z))==0
nz((5*a*C2-5*z*a*C1)/a**4)
# residual after eliminating B/r^2 using coefficient of x in F4.
BB=16*bb**2/5-pp
g=red((32*ss+16)*bb**2-5*(A0+pp))
g1=640*z**3+640*z*z-80; g0=160*z**3+640*z*z+160*z
assert red(g-a**4*(g1*a+g0))==0
nz(g1); nz(g0)
alpha=red(-g0/g1)
assert red(alpha-(46*z**3+8*z*z+46*z)/55)==0
assert red(g.subs(a,alpha))==0
nz(s.diff(g,a).subs(a,alpha)); nz(alpha)
# independent check of full leading F2 and F4 at special point
assert red((5*(A0-BB)+5*(BB+pp)*x-bb*ell).subs(a,alpha))==0
# Units, nondegenerate conic, and exclusion of three elementary factors.
values={name:red(expr.subs(a,alpha)) for name,expr in {'A0':A0,'b1':bb,'p1':pp,'B2':BB,'eta5_over_r':pp**5/(A0**2*BB**2),'qS2':(1-a)*(1-z*a),'qST':2-(1+z)*a}.items()}
for value in values.values():nz(value)
q0=values['qS2']; q1=values['qST']
for value in [4*q0-3*q1,4-3*q1,q0-1,4*q0-q1*q1]:nz(value)
assert red(alpha.subs(z,z**4)-z*alpha)==0
assert red(values['A0'].subs(z,z**2)-values['A0'])!=0
# exact check that the base change is unramified above eta=0
eta_s=(k*t**5-1)/(5*t**6)
zero(s.diff(eta_s,t)-(-k*t**5+6)/(5*t**7))
zero(s.rem((-k*t**5+6)-5,k*t**5-1,t))
h=s.symbols('h')
zero(eta_s.subs(t,1/h)-(k*h-h**6)/5)
print('binary boundary: simple residual root, two unordered boundary types, all units verified')
print('all exact assertions passed, SymPy',s.__version__)
result={'sympy':s.__version__,'alpha':str(alpha),'residual':str(g),'units':{k:str(v) for k,v in values.items()},'valuations_on_normalized_signless_branch':{'r':1,'B':2,'p':1,'b':1,'eta^5':1},'valuations_after_fifth_roots':{'r':5,'a2':-2,'eta':1},'base_change_eta_zero_unramified':True,'all_assertions_passed':True,'scope':'polynomial checks, not formal verification of analytic or Chow arguments'}
Path(__file__).with_name('hodge_r26_zertifikat.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
