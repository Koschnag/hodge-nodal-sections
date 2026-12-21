#!/usr/bin/env python3
"""Independent exact e=-c exclusion on the stated Delta*(d-1)!=0 patch."""
from pathlib import Path
import json
import sympy as s
x,y,b,c,d,h=s.symbols('x y b c d h')
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x-c*x*y+h*y*y]
checks=[]
def check(name,predicate):
    assert predicate,name
    checks.append(name)
def zero(name,H):check(name,s.expand(H)==0)
def col(F):
    p=s.Poly(F,x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
M=s.Matrix.hstack(*(col(f**5) for f in forms))
P=col(s.prod(forms))
J=M.extract([0,1,2],[1,2,3])
D=2*b*b-2*c*c-d+1
delta=s.factor(J.det())
zero('pivot_determinant',delta-50*b*D)
u=J.adjugate()*M.extract([0,1,2],[4])
v=J.adjugate()*P.extract([0,1,2],[0])
pow_res=delta*M[:,4]-M[:,1:4]*u
prod_res=delta*P-M[:,1:4]*v
zero('product_row3',prod_res[3]+50*b*D*(3*b*b+c*c-d-h+2))
zero('product_row4',prod_res[4]+50*b*c*D*(d-h))
zero('product_row9',prod_res[9]-50*b*D*(d*h-1))

# c=0 branch, checked directly on the full relation.
a0,a1,a2,a3,a4=s.symbols('a0 a1 a2 a3 a4')
R=sum(a*f**5 for a,f in zip([a0,a1,a2,a3,a4],forms)).subs(c,0)
odd=s.expand((R-R.subs(x,-x))/2)
zero('c0_first_odd_coefficient',col(odd)[1]-5*b*(a1-a2))
zero('c0_relation_requires_a0_zero',odd.subs(a2,a1)-a0*(x*y)**5)

# c!=0 gives h=d; d*h=1 and d!=1 then give d=h=-1.
reduced=s.factor(pow_res[3].subs({d:-1,h:-1}))
zero('power_row3_at_d_h_minus1',reduced-2000*b*c*(b*b-c*c+1)*(b*b-c*c+4))
zero('D_at_d_minus1',D.subs(d,-1)-2*(b*b-c*c+1))
B,C=s.symbols('B C')
G=s.groebner([3*B+C+4,C-B-4],C,B,domain=s.QQ)
check('B_C_solution',list(G)==[C-2,B+2])

def mod_bc(H):
    return s.rem(s.rem(s.expand(H),b*b+2,b),c*c-2,c)
four_relation=s.expand(c*(forms[1]**5-forms[2]**5)
                     -b*(forms[3]**5-forms[4]**5)).subs({d:-1,h:-1})
check('explicit_four_support_relation',mod_bc(four_relation)==0)
check('canonical_full_relation_coefficient_f0_zero',mod_bc(pow_res[5].subs({d:-1,h:-1}))==0)
O1=s.cancel((forms[1]**5-forms[2]**5)/(10*b))
O2=s.cancel((forms[3]**5-forms[4]**5)/(10*c)).subs({d:-1,h:-1})
check('normalized_O_equality',mod_bc(s.cancel(O1-O2))==0)
target=x**9*y-s.Rational(6,5)*x**5*y**5+x*y**9
check('normalized_O_value',s.rem(s.expand(O1-target),b*b+2,b)==0)
out={'claim':'The e=-c branch on Delta*(d-1)!=0 has no full-five-support solution.',
     'field':'QQ; final exceptional coefficient field has b^2=-2,c^2=2',
     'product_consequences':['3b^2+c^2-d-h+2=0','c(d-h)=0','dh=1'],
     'nonzero_factors_used':['b','D=2b^2-2c^2-d+1','d-1','c in second branch'],
     'exception':['d=h=-1','b^2=-2','c^2=2'],
     'four_support_relation':'c(f1^5-f2^5)-b(f3^5-f4^5)=0',
     'O_value':str(target),'number_of_checks':len(checks),'checks':checks,
     'status':'all exact assertions passed',
     'limits':'No claim for Delta=0 or d=1 in this certificate; no use of earlier Hodge or symmetry results.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} exact checks; e=-c branch excluded by an explicit four-support relation.')
