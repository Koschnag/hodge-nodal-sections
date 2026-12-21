#!/usr/bin/env python3
"""Exact parity reconstruction and completed exceptional branches for R37.

The fourteen reduced equations are prepared, not globally solved here.
The h=d, c+e!=0 subcase and the coordinate transformation for a=1 are
checked symbolically.  See parity_reconstruction.md for the logical proof.
"""
from pathlib import Path
import json
import sympy as s

U,V,x,y,a,b,c,d,e,h,B,C,E=s.symbols('U V x y a b c d e h B C E')

def zero(p):
    assert s.cancel(s.expand(p))==0, s.factor(p)

def even(t,A):
    S=U+t*V
    return s.expand(S**5+10*A*S**3*U*V+5*A*A*S*U*U*V*V)

def odd(t,A):
    S=U+t*V
    return s.expand(5*S**4+10*A*S*S*U*V+A*A*U*U*V*V)

def coeffs(p,n):
    p=s.Poly(p,U,V)
    return s.Matrix([p.coeff_monomial(U**(n-j)*V**j) for j in range(n+1)])

Bs,Cs,Es=b*b,c*c,e*e
S=Bs+2
T=Cs+2*d
R=Es+2*h
gap=T-S
Z1=1+2*Bs
Zd=d+2*Cs
Zh=h+2*Es
H1,Hd,Hh=[coeffs(F,4) for F in (odd(1,Bs),odd(d,Cs),odd(h,Es))]
E0,E1,Ed,Eh=[coeffs(F,5) for F in ((U+a*V)**5,even(1,Bs),even(d,Cs),even(h,Es))]
alpha=(T-R)/gap
beta=(R-S)/gap
r3=-e*beta/c
diff=-e*alpha/b
r0=-(Zh-Z1+r3*(Zd-Z1))/(a-Z1)
summ=-r0-r3-1
r=s.Matrix([r0,(summ+diff)/2,(summ-diff)/2,r3,1])
odd_power=(Hh-alpha*H1-beta*Hd).applyfunc(s.factor)
even_power=(r0*E0+summ*E1+r3*Ed+Eh).applyfunc(s.factor)
assert odd_power[0]==odd_power[1]==0
assert even_power[0]==even_power[1]==0

Q=(U+V)**2-Bs*U*V
L=c+e
K=c*h+e*d
PO=coeffs((U+a*V)*Q*(L*U+K*V),4)
PE=coeffs((U+a*V)*Q*((U+d*V)*(U+h*V)+c*e*U*V),5)
eta3=(PO[1]-2*S*PO[0])/(10*gap)
eta1=PO[0]/5-eta3
l3=eta3/c
ldiff=eta1/b
l0=(PE[1]/5-Z1-l3*(Zd-Z1))/(a-Z1)
lsumm=1-l0-l3
lam=s.Matrix([l0,(lsumm+ldiff)/2,(lsumm-ldiff)/2,l3,0])
odd_product=(PO-eta1*H1-eta3*Hd).applyfunc(s.factor)
even_product=(PE-l0*E0-lsumm*E1-l3*Ed).applyfunc(s.factor)
assert odd_product[0]==odd_product[1]==0
assert even_product[0]==even_product[1]==0

forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
def col(F):
    p=s.Poly(F,x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
M=s.Matrix.hstack(*(col(f**5) for f in forms))
P=col(s.prod(forms))
delta=s.factor(M.extract(range(4),range(4)).det())
zero(delta-500*b*c*(a-2*b*b-1)*(b*b-c*c-2*d+2))
pr=M*r
pp=P-M*lam
for j in range(4):
    zero(pr[j]);zero(pp[j])
for k in range(2,6):
    zero(pr[2*k]-even_power[k]);zero(pp[2*k]-even_product[k])
for k in range(2,5):
    zero(pr[2*k+1]-e*odd_power[k]);zero(pp[2*k+1]-odd_product[k])

# The general product-odd divisibility obstruction.
z=s.symbols('z')
QB=(z+1)**2-B*z
remainders=[s.Poly(s.rem(odd(t,A).subs({U:z,V:1}),QB,z),z)
            for t,A in [(1,B),(d,C)]]
remdet=s.factor(s.det(s.Matrix([[rr.nth(j) for rr in remainders] for j in [0,1]])))
Td=B*(d*d+1)+2*C-2*(d-1)**2
zero(remdet+80*B*B*(d*d-1)*Td)

# Exact h=d minors.  If c+e!=0 and the forms are distinct, E-C!=0.
hd_matrix=s.Matrix.hstack(coeffs(odd(1,B),4),coeffs(odd(d,C),4),coeffs(odd(d,E),4))
hd014=s.factor(hd_matrix.extract([0,1,4],[0,1,2]).det())
hd013=s.factor(hd_matrix.extract([0,1,3],[0,1,2]).det())
hd012_d1=s.factor(hd_matrix.extract([0,1,2],[0,1,2]).det().subs(d,1))
zero(hd014-250*(C-E)*(d**4-1))
zero(hd013-500*(B+2)*(C-E)*(d*d-1))
zero(hd012_d1+50*(B-C)*(B-E)*(C-E))
zero(s.rem(Td.subs(B,-2)-2*(C+2*d),d*d+1,d))

# At d=h=-1, the odd product endpoints force a=-1 when L!=0.
zero(PO[0].subs({d:-1,h:-1})-L)
zero(PO[4].subs({d:-1,h:-1})+a*L)
for A in [B,C,E]:
    assert s.expand(even(1,A).xreplace({U:V,V:U})-even(1,A))==0
    assert s.expand(even(-1,A).xreplace({U:V,V:U})+even(-1,A))==0
zero(even(-1,C)/(U-V)-((U-V)**4+10*C*(U-V)**2*U*V+5*C*C*U*U*V*V))
zero(s.det(s.Matrix([[C,E],[C*C,E*E]]))-C*E*(E-C))

# At a=1 a different involution gives exactly the already excluded R36 family.
ss,tt=s.symbols('s t')
inverse={x:(ss-s.I*tt)/2,y:(tt-s.I*ss)/2}
transformed=[s.expand(f.subs(a,1).subs(inverse,simultaneous=True)) for f in forms]
zero(transformed[0]+s.I*ss*tt)
zero(transformed[1]+s.I*b*(ss*ss+4*ss*tt/b+tt*tt)/4)
zero(transformed[2]-s.I*b*(ss*ss-4*ss*tt/b+tt*tt)/4)
zero(transformed[3]-((1-d-s.I*c)*ss*ss-2*s.I*(1+d)*ss*tt+(d-1-s.I*c)*tt*tt)/4)

out={
 'status':'exact reconstruction and stated branch identities verified; whole six-parameter chart not solved here',
 'variables':list(map(str,[a,b,c,d,e,h])),
 'delta':str(delta),
 'notation':{'S':str(S),'T':str(T),'R':str(R),'alpha':str(alpha),'beta':str(beta)},
 'normalized_pure_relation':list(map(lambda z:str(s.factor(z)),r)),
 'particular_product_representation':list(map(lambda z:str(s.factor(z)),lam)),
 'three_odd_power_equations':list(map(str,odd_power[2:5,0])),
 'four_even_power_equations':list(map(str,even_power[2:6,0])),
 'three_odd_product_equations':list(map(str,odd_product[2:5,0])),
 'four_even_product_equations':list(map(str,even_product[2:6,0])),
 'odd_remainder_determinant':str(remdet),
 'h_equal_d_minors':[str(hd014),str(hd013),str(hd012_d1)],
 'completed_subcases':['a=1, using the proved R36 family exclusion and the ten-root condition',
                      'h=d with c+e!=0, under the stated open pivot and full support'],
 'limits':'No claim about arbitrary remaining parameters or the general Hodge conjecture.'
}
Path(__file__).with_name('compact_reconstruction_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: all fourteen parity equations reconstruct original coefficients exactly.')
print('PASS: four-by-four pivot determinant and reconstructed coefficients.')
print('PASS: product-odd remainder determinant and all h=d exceptional minors.')
print('PASS: d=h=-1 even coefficient obstruction.')
print('PASS: a=1 transformation to the excluded R36 family.')
