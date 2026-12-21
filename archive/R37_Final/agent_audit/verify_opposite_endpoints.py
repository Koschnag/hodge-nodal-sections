#!/usr/bin/env python3
"""Exact branch checks for h=-d, T_d=T_h=0, on the R37 chart.
Uses direct polynomial identities; no Groebner computation.
"""
from pathlib import Path
import json
import sympy as s
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
ROOT=Path(__file__).parent
U,V,a,B,C,E,d,k,r,t=s.symbols('U V a B C E d k r t')
H=lambda j,p:s.expand((U+j*V)**4+2*p*(U+j*V)**2*U*V+s.Rational(1,5)*p*p*U*U*V*V)
Even=lambda j,p:s.expand((U+j*V)**5+10*p*(U+j*V)**3*U*V+5*p*p*(U+j*V)*U*U*V*V)
Ck=k*(d*d+1)-2*d;Ek=k*(d*d+1)+2*d
Diff=s.Poly(H(-d,Ek)-H(d,Ck),U,V)
assert s.expand(Diff.coeff_monomial(U*U*V*V)+s.Rational(32,5)*k*d*(d*d+1))==0
assert all(Diff.coeff_monomial(U**(4-j)*V**j)==0 for j in [0,1,3,4])
Hd=H(d,-2*d);Hh=H(-d,2*d)
assert s.expand(Hd-Hh)==0
assert s.Poly(Hd,U,V).coeff_monomial(U**3*V)==0
# Reduction r=e/c, r^2=-1, d=-r*t; all relations are exact in QQ[r]/(r^2+1).
def red(f):return s.rem(s.Poly(s.expand(f),r),s.Poly(r*r+1,r)).as_expr()
F=red((Even(-d,2*d)-r*Even(d,-2*d)).subs(d,-r*t))
Ft=[1,15*t,30*t*t,-30*t**3,-15*t**4,-t**5]
expected=(1-r)*sum(Ft[j]*U**(5-j)*V**j for j in range(6))
assert s.expand(F-expected)==0
# Product odd quotient normalized by c(1+r) gives K.
assert red((r-1)-r*(1+r))==0
# On d^2=-1, t^2=1; last coefficient of K=at and of either H vector=1.
u,v=s.symbols('u v')
lead=u+v+1;last=u*a**5+v-t**5
assert s.expand((last-lead).subs({a:1,t:1}))==-2
assert s.expand((last-lead).subs({a:-1,t:-1}))==-2*u
# B=2 reduction: construct all four necessary even equations without division.
Ga=[1,5*a,10*a*a,10*a**3,5*a**4,a**5]
E1=[1,25,90,90,25,1]
numu=5-3*t;numv=-(a-3*t);den=a-5
pure=[s.expand(numu*Ga[j]+numv*E1[j]+den*Ft[j])for j in range(2,6)]
product=[s.expand(8*a*t-8*t**4-(a+t)*(1-t**4)),
         s.expand(20+20*a*t-(a+t)*(37-3*t*t)-24*t*t)]
# Independently verify the two product equations from K in the odd span.
Hbase=H(1,2)
Htail=red(H(-r*t,2*r*t))
Kprod=s.expand((U+a*V)*(U+t*V)*(U*U+V*V))
alpha=(a+t)/8
Pres=s.Poly(Kprod-alpha*Hbase-(1-alpha)*Htail,U,V)
assert s.expand(8*Pres.coeff_monomial(V**4)-product[0])==0
assert s.expand(20*Pres.coeff_monomial(U*U*V*V)-product[1])==0
assert all(s.expand(Pres.coeff_monomial(U**(4-j)*V**j))==0 for j in [0,1,3])
# First two rows imply den*u=numu, den*v=numv even when den=0.
row0=u+v+1;row1=5*a*u+25*v+15*t
assert s.expand(row1/5-5*row0-(den*u-numu))==0
assert s.expand(den*row0-(den*u-numu)-(den*v-numv))==0
# Check source and complete direct QQ certificates.
R,aa,tt=ring('a,t',QQ,order='grevlex')
checks={}
for name,source,target in [('pure',pure,aa-3*tt),('unit',pure+product,R.one)]:
 cert=json.loads((ROOT/f'opposite_endpoints_{name}_bezout.json').read_text())
 gen=[R.from_expr(x)for x in source]
 assert gen==[R.from_expr(s.sympify(vv))for vv in cert['generators']]
 mult=[R.from_expr(s.sympify(vv))for vv in cert['multipliers']]
 assert sum((mi*gi for mi,gi in zip(mult,gen)),R.zero)==target
 checks[name]={'target':str(target),'multiplier_terms':sum(len(z)for z in mult)}
# Small human-readable unit certificate via univariate Euclidean identity.
L=a-3*t;G=t*t*(3*t-5);f=3*t**3+9*t*t-37*t+5
QF=s.cancel((pure[0]+60*G)/L);QP=s.cancel((product[1]-4*f)/L)
assert s.denom(QF)==1 and s.denom(QP)==1
Eu=(3921*t*t+12378*t-46289)/4000
Ev=(-3921*t*t+5920*t+800)/4000
assert s.expand(Eu*G+Ev*f)==1
compact={'L':'a - 3*t','G':str(G),'f':str(f),'QF':str(QF),'QP':str(QP),'Eu':str(Eu),'Ev':str(Ev),
 'identities':['F_even_2 + 60*G = L*QF','P_odd_middle - 4*f = L*QP','Eu*G + Ev*f = 1'],
 'L_certificate':'opposite_endpoints_pure_bezout.json'}
(ROOT/'opposite_endpoints_compact_certificate.json').write_text(json.dumps(compact,indent=2)+'\n')
out={'status':'PASS','branch':'h=-d, T_d=T_h=0, on the prepared R37 open chart',
 'split':'d=0 forbidden by a common root of g3,g4; k=0 or d^2=-1',
 'd_squared_minus_one':'pure endpoint equations contradict full support after odd product forces a=t=+/-1',
 'B2':'six necessary equations generate unit ideal over QQ[a,t]; explicit exact certificates checked',
 'checks':checks,'R34_dependency':False,
 'no_division_by_a_minus_5_needed_for_unit_certificate':True,
 'coverage_limit':'No conclusion for other h/d branches or coefficient-boundary charts'}
(ROOT/'opposite_endpoints_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: exact h=-d branch split from normalized odd quartics.')
print('PASS: d^2=-1 endpoint contradiction with full support.')
print('PASS: B=2, pure target a-3t (49 terms) and unit certificate (92 terms).')
print('PASS: compact Euclidean unit identity; no R34 dependency.')
