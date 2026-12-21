#!/usr/bin/env python3
from pathlib import Path
import json
import sympy as s

x,y,b,c,e,r,ss,C,q=s.symbols('x y b c e r ss C q')
phi=r**4+r**3+r*r+r+1
red=lambda f:s.rem(s.expand(f),phi,r)
inv=lambda f:s.invert(red(f),phi,r)
checks=[]
def zero(name,f):
    assert s.expand(f)==0,(name,s.factor(f))
    checks.append(name)
def modzero(name,f):
    assert red(f)==0,(name,red(f))
    checks.append(name)
co=lambda F,j:s.Poly(s.expand(F),x,y).coeff_monomial(x**(10-j)*y**j)
swap=lambda f:f.xreplace({x:y,y:x})
g=x*x+c*x*y+r*y*y
anti=s.expand(g**5-swap(g)**5)
A=[5*c*(1-r**4),5*(r+2*c*c)*(1-r**3),
   10*c*(c*c+2*r)*(1-r*r),5*(2*r*r+6*c*c*r+c**4)*(1-r)]
for j in range(1,5):zero('antireciprocal_power_'+str(j),co(anti,j)-A[j-1])
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,g,x*x+e*x*y+ss*y*y]
P=s.prod(forms);Panti=s.expand(P-swap(P))
K=c*(1-ss)+e*(1-r)
expected=[1-r*ss,K,(2-b*b)*(1-r*ss),(1-b*b)*K]
for j in range(1,5):zero('antireciprocal_product_'+str(j),co(Panti,j)-expected[j-1])

s2=r*r
qexpr=red(((1-r*s2)*(r+2*C)*(1-r**3)*inv(1-r**4)/C-(1-s2))*inv(1-r))
qexpected=1+r-2*r**3+(1+2*r+2*r*r+r**3)/C
modzero('q_reconstruction',s.cancel(C*(qexpr-qexpected)))
F2=(s2+2*q*q*C)*(1-s2**3)*(1-r**4)-q*(r+2*C)*(1-r**3)*(1-s2**4)
F3=(q*q*C+2*s2)*(1-s2**2)*(1-r**4)-(C+2*r)*(1-r*r)*(1-s2**4)
G2=red(s.cancel(C*F2.subs(q,qexpr)))
G3=red(s.cancel(C*F3.subs(q,qexpr)))
expected_G2=10*r*C*C+(6*r**3+18*r*r+6*r)*C+3*r**3-4*r-4
expected_G3=(6*r**3+6*r*r-12)*C*C+(-10*r*r-30*r-10)*C-4*r**3-7*r*r-4*r
zero('G2_expansion',G2-expected_G2)
zero('G3_expansion',G3-expected_G3)
resultant=red(s.resultant(G2,G3,C))
zero('resultant',resultant+100*(13*r*r+19*r+13))
assert s.Poly(phi,r).is_irreducible
checks.append('Phi5_irreducible')
norm=s.resultant(phi,resultant,r)
assert norm==302500000000
checks.append('resultant_norm_nonzero')
inverse=s.invert(resultant,phi,r)
modzero('resultant_inverse',inverse*resultant-1)

other_G2=(6*r**3+2*r*r-2*r+4)*C*C-(6*r**3+12*r*r+6*r+6)*C-2*r**3-r*r+r+2
other_G3=(6-6*r*r)*C*C+(-10*r**3+10*r)*C+2*r**3+4*r*r+3*r+1
modzero('other_G2_unit_comparison',G2-(r**3-1)*other_G2)
modzero('other_G3_unit_comparison',G3-(r**3-1)*other_G3)
other_resultant=red(s.resultant(other_G2,other_G3,C))
modzero('other_resultant_comparison',resultant-(r**3-1)**4*other_resultant)
assert s.resultant(phi,other_resultant,r)==484000000
checks.append('other_resultant_norm')
assert s.resultant(phi,r**3-1,r)==5
checks.append('unit_norm_five')

out={'research_date':'2026-12-05','status':'all exact assertions passed',
     'claim':'Independent antireciprocal certificate excluding h=d^2 (and h=d^3 by pair exchange) on the primitive fifth-root branch.',
     'checks':checks,'number_of_checks':len(checks),'q':str(qexpr),
     'G2':str(G2),'G3':str(G3),'resultant':str(resultant),
     'resultant_norm':int(norm),'resultant_inverse_mod_Phi5':str(inverse),
     'comparison_factor':'r^3-1','sympy_version':s.__version__,
     'limitations':'The inverse branch h=d^-1 uses the separately proved R34/R35 stabilizer theorem; full coverage is explained in the accompanying proof.'}
Path(__file__).with_name('primitive_fifth_audit_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
