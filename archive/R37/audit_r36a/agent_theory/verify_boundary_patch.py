#!/usr/bin/env python3
"""Exact coefficient certificate for the missing boundary patches, R36."""
from pathlib import Path
import json
import sympy as s

x,y,b,c,d,e,h=s.symbols('x y b c d e h')
a0,a1,a2,a3,a4=s.symbols('a0 a1 a2 a3 a4')
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
coeff=lambda f,j:s.Poly(s.expand(f),x,y).coeff_monomial(x**(10-j)*y**j)
powers=[f**5 for f in forms]
P=s.prod(forms)
checks=[]
def zero(name,f):
    assert s.expand(f)==0,(name,s.factor(f))
    checks.append(name)

# d=1: all first four forms are invariant under x/y exchange.
swap=lambda f:f.xreplace({x:y,y:x})
for i in range(4):
    zero('swap_fixed_form_'+str(i),swap(forms[i].subs(d,1))-forms[i].subs(d,1))
invariance=s.Poly(s.expand(powers[4]-swap(powers[4])),x,y)
G=s.groebner(invariance.coeffs(),e,h,domain=s.QQ)
assert list(G)==[h-1]
checks.append('fifth_power_invariance_ideal_is_h_minus_one')

row0=[coeff(f,0) for f in powers]
row2=[coeff(f,2) for f in powers]
assert row0==[0,1,1,1,1]
checks.append('power_row_zero')
expected=[0,5+10*b*b,5+10*b*b,5*d+10*c*c,5*h+10*e*e]
for i in range(5):zero('power_row_two_'+str(i),row2[i]-expected[i])
zero('product_row_zero',coeff(P,0))
zero('product_row_two',coeff(P,2)-c-e)

delta0=d+2*c*c-1-2*b*b
delta1=h+2*e*e-1-2*b*b
relation0=sum(a*z for a,z in zip([a0,a1,a2,a3,a4],row0))
relation2=sum(a*z for a,z in zip([a0,a1,a2,a3,a4],row2))
zero('row_elimination_identity',relation2-(5+10*b*b)*relation0-5*a3*delta0-5*a4*delta1)
zero('h_equals_d_after_middle_opposition',(delta1-delta0).subs(e,-c)-(h-d))

# After e=-c,h=d, T interchanges each pair and negates f0.
T=lambda f:f.subs(x,-x)
spec=[s.expand(f.subs({e:-c,h:d})) for f in forms]
for i,j,sign in [(0,0,-1),(1,2,1),(2,1,1),(3,4,1),(4,3,1)]:
    zero('T_action_'+str(i),T(spec[i])-sign*spec[j])
relation=a0*spec[0]**5+a1*(spec[1]**5-spec[2]**5)+a3*(spec[3]**5-spec[4]**5)
R1=coeff(relation,1);R3=coeff(relation,3)
zero('odd_row_one',R1-10*b*a1-10*c*a3)
zero('odd_row_three',R3-20*b*(b*b+2)*a1-20*c*(c*c+2*d)*a3)
zero('odd_elimination',R3-2*(b*b+2)*R1-20*c*a3*(c*c+2*d-b*b-2))
odd=b*b+2-c*c-2*d
zero('linear_boundary_contradiction',delta0+2*odd-3*(1-d))

# Explicit tiny ideal certificate for the final conclusion.
B,C=s.symbols('B C')
final_basis=s.groebner([d+2*C-1-2*B,B+2-C-2*d],C,d,B,domain=s.QQ)
assert list(final_basis)==[-B+C,d-1]
checks.append('final_boundary_ideal')

out={'research_date':'2026-12-05','status':'all exact assertions passed',
     'claim':'All admissible full-five-support points of the partial reflection chart have (d-1)*(h-1)*Delta nonzero.',
     'hypotheses':['algebraically closed characteristic zero','ten distinct projective roots',
                   'forms rank three','fifth powers rank four','unique relation full support','product in fifth-power span'],
     'number_of_checks':len(checks),'checks':checks,'sympy_version':s.__version__,
     'swap_invariance_groebner_basis':list(map(str,G)),
     'final_boundary_groebner_basis':list(map(str,final_basis)),
     'limitations':'Does not decide the remaining open patch; does not cover all five-quadric configurations.'}
Path(__file__).with_name('boundary_patch_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
