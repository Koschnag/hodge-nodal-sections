#!/usr/bin/env python3
"""Exact identities for the remaining c=0/e=0 and zero-odd-gap boundaries.
No division by either pivot. Global-involution endpoints invoke R34 explicitly.
"""
from pathlib import Path
import json
import sympy as s
ROOT=Path(__file__).parent
U,V,x,y,a,b,c,d,e,h,B,C,E,t,r,tau=s.symbols('U V x y a b c d e h B C E t r tau')
H=lambda j,p:s.expand(5*(U+j*V)**4+10*p*(U+j*V)**2*U*V+p*p*U*U*V*V)
Even=lambda j,p:s.expand((U+j*V)**5+10*p*(U+j*V)**3*U*V+5*p*p*(U+j*V)*U*U*V*V)
vec=lambda f,n:s.Matrix([s.Poly(f,U,V).coeff_monomial(U**(n-j)*V**j)for j in range(n+1)])
Q=(U+V)**2-B*U*V
assert s.expand(H(1,B)-(5*Q**2+20*B*Q*U*V+16*B**2*U*U*V*V))==0
assert s.expand(Q.subs(U,0)-V*V)==0 and s.expand(Q.subs(V,0)-U*U)==0
# Reconstruct the general odd product directly from actual binary quadratics.
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
P=s.prod(forms);Podd=s.expand((P-P.subs(x,-x))/2)
PO=(U+a*V)*Q*((c+e)*U+(c*h+e*d)*V)
assert s.expand(Podd-x*y*PO.subs({U:x*x,V:y*y,B:b*b}))==0
assert s.expand(PO.subs(c,0)-e*(U+a*V)*Q*(U+d*V))==0
assert s.expand(PO.subs(e,-c)-c*(h-d)*V*(U+a*V)*Q)==0
# q=0 forces the common next coefficient t=B+2=C+2d=E+2h.
H1=vec(H(1,t-2),4);Hd=vec(H(d,t-2*d),4);Hh=vec(H(h,t-2*h),4)
assert Hd==s.Matrix([5,10*t,t*t+16*d*t-6*d*d,10*d*d*t,5*d**4])
assert H1==Hd.subs(d,1)
r1,r2,r3,r4=s.symbols('r1 r2 r3 r4')
odd=b*(r1-r2)*vec(H(1,t-2),4)+c*r3*vec(H(d,t-2*d),4)+e*r4*vec(H(h,E),4)
assert s.expand(odd[1]-2*t*odd[0]-10*e*r4*(E+2*h-t))==0
# Divisibility determinant specializes without any division by the gap.
Td=B*(d*d+1)+2*C-2*(d-1)**2
z=s.symbols('z');Qz=Q.subs({U:z,V:1})
rem1=s.Poly(s.rem(H(1,B).subs({U:z,V:1}),Qz,z),z)
remd=s.Poly(s.rem(H(d,C).subs({U:z,V:1}),Qz,z),z)
Rdet=s.Matrix([[rem1.nth(1),remd.nth(1)],[rem1.nth(0),remd.nth(0)]]).det()
assert s.expand(Rdet-80*B*B*(d*d-1)*Td)==0
assert s.expand(Td.subs({B:t-2,C:t-2*d})-((t-4)*d*d+3*t-4))==0
assert s.expand(((t-4)*d*d+3*t-4).subs(t,4))==8
assert s.expand(((t-4)*d*d+3*t-4).subs(t,0)+4*(d*d+1))==0
Dd=Hd-H1;Dh=Hh-H1
assert Dd.subs(d,-1)==s.Matrix([0,0,-32*t,0,0])
assert s.expand(Dd[3]-10*t*(d*d-1))==0
assert s.expand(Dh[3].subs(h,-d)-Dd[3])==0
assert s.expand((Hh[2]-Hd[2]).subs(h,-d)+32*d*t)==0
# At t=0,d^2=-1, the odd vectors remain independent even though the gap is zero.
H1last=H1.subs(t,0)
Hdlast=Hd.subs(t,0).applyfunc(lambda q:s.rem(q,d*d+1,d))
assert H1last==s.Matrix([5,0,-6,0,5])
assert Hdlast==s.Matrix([5,0,6,0,5])
assert s.Matrix.hstack(H1last,Hdlast).extract([0,2],[0,1]).det()==60
# Fresh endpoint proof, independent of any nonzero-gap assumption.
def red(q):return s.rem(s.Poly(s.expand(q),r),s.Poly(r*r+1,r)).as_expr()
F=red((Even(-d,2*d)-r*Even(d,-2*d)).subs(d,-r*tau))
Fc=vec(F,5)
assert s.expand(Fc[0]-(1-r))==0
assert s.expand(Fc[5]+(1-r)*tau**5)==0
assert red((r-1)-r*(1+r))==0
# tau=rd and r^2=d^2=-1 force tau^2=1; product endpoints force a*tau=1.
u,v=s.symbols('u v');lead=u+v+1;last=u*a**5+v-tau**5
assert s.expand((last-lead).subs({a:1,tau:1}))==-2
assert s.expand((last-lead).subs({a:-1,tau:-1}))==-2*u
# Actual shape involutions in the explicitly R34-dependent endpoints.
for sub,permutation in [({c:0,e:0},[0,2,1,3,4]),({e:-c,h:d},[0,2,1,4,3])]:
 ff=[s.expand(f.subs(sub))for f in forms]
 for i,j in enumerate(permutation):assert s.expand(ff[i].subs(x,-x)-ff[j])==0
out={'status':'PASS: exact boundary identities verified',
 'completed_boundaries':['c=0 or e=0','C+2d=B+2, without either pivot assumption'],
 'nonzero_needed':'b!=0 from pairwise distinctness; after the first boundary, c,e!=0; no assumption on a-1-2B or the odd gap',
 'last_exception':'B=-2,d^2=-1,h=-d,C=-2d,E=2d; independent odd vectors and endpoint contradiction checked',
 'R34_dependencies':['c=e=0','P_odd=0, equivalently e=-c and h=d after c,e!=0'],
 'scope':'Together with the already completed nonzero-odd-gap proof, this closes the entire monic six-parameter family under the original ten-root, form-rank3, power-rank4, full-relation and product-span hypotheses.'}
(ROOT/'zero_odd_gap_boundary_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: nondivisibility of H1 by Q and exact odd product formula.')
print('PASS: zero-gap coefficients, determinant specialization, and all boundary splits.')
print('PASS: B=-2,d^2=-1 endpoint contradiction without a gap assumption.')
print('LIMIT: the two actual global-involution cases invoke R34 with its original hypotheses.')
