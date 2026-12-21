#!/usr/bin/env python3
"""Prepare R37's six-parameter pencil chart; do not solve it.

All formulae are exact over QQ.  The three chosen quadratic forms share a
pencil, but a+b is nonzero: the R36 partial-reflection locus is removed.
The boundary Delta=0 is NOT asserted empty and is not covered by this file.
"""
from pathlib import Path
import json
import sympy as s

x,y,a,b,c,d,e,h=s.symbols('x y a b c d e h')
forms=[x*y,x*x+b*x*y+y*y,x*x+a*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
def zero(name,f):check(name,s.expand(f)==0)
def col(F):
    p=s.Poly(F,x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
M=s.Matrix.hstack(*(col(f**5) for f in forms))
P=col(s.prod(forms))
J=M.extract([0,1,2],[1,2,3])
delta=s.factor(J.det())
zero('pivot_determinant',delta-25*(a-b)*(d-1+2*c*c-2*c*(a+b)+2*a*b))
zero('R36_specialization',delta.subs(a,-b)+50*b*(d+2*c*c-1-2*b*b))
u=(J.adjugate()*M.extract([0,1,2],[4])).applyfunc(s.expand)
v=(J.adjugate()*P.extract([0,1,2],[0])).applyfunc(s.expand)
power=delta*M[:,4]-M[:,1:4]*u
product=delta*P-M[:,1:4]*v
for j in [0,1,2]:
    zero('power_pivot_'+str(j),power[j])
    zero('product_pivot_'+str(j),product[j])
remaining=[3,4,6,7,8,9,10]
kernel=s.Matrix([-power[5],-u[0],-u[1],-u[2],delta])
weights=s.Matrix([product[5],v[0],v[1],v[2],0])
zero('power_middle_reconstruction',(M*kernel)[5])
zero('product_middle_reconstruction',(M*weights-delta*P)[5])
for j in remaining:
    zero('power_equivalence_'+str(j),(M*kernel)[j]-power[j])
    zero('product_equivalence_'+str(j),(M*weights-delta*P)[j]+product[j])
discriminants=[]
for f in forms:
    p=s.Poly(f,x,y)
    A,Q,R=[p.coeff_monomial(m) for m in [x*x,x*y,y*y]]
    discriminants.append(s.factor(Q*Q-4*A*R))
def resultant(f,g):
    f=s.Poly(f,x,y);g=s.Poly(g,x,y)
    A,Q,R=[f.coeff_monomial(m) for m in [x*x,x*y,y*y]]
    U,V,W=[g.coeff_monomial(m) for m in [x*x,x*y,y*y]]
    return s.factor(s.det(s.Matrix([[A,Q,R,0],[0,A,Q,R],
                                    [U,V,W,0],[0,U,V,W]])))
resultants={f'{i}{j}':str(resultant(forms[i],forms[j]))
            for i in range(5) for j in range(i+1,5)}
out={'status':'prepared only; not solved or saturated',
     'research_date':'2026-12-05',
     'field':'QQ; geometric points in algebraic closure of characteristic zero',
     'variables':['a','b','c','d','e','h'],
     'forms':list(map(str,forms)),
     'pivot_rows':[0,1,2],'pivot_columns':[1,2,3],
     'delta':str(delta),'remaining_rows':remaining,
     'seven_power_equations':[str(s.factor(power[j])) for j in remaining],
     'seven_product_equations':[str(s.factor(product[j])) for j in remaining],
     'power_relation_coefficients':list(map(lambda z:str(s.factor(z)),kernel)),
     'particular_product_coefficients_numerators':list(map(lambda z:str(s.factor(z)),weights)),
     'particular_product_coefficients_denominator':str(delta),
     'nonzero_factors':[str(delta),'d - 1','a + b']+
                      list(map(lambda z:str(s.factor(z)),kernel))+
                      list(map(str,discriminants))+list(resultants.values()),
     'discriminants':list(map(str,discriminants)),
     'homogeneous_resultants':resultants,
     'next_test':'Determine the saturation of these 14 equations by all listed nonzero factors over QQ. Prove it is the unit ideal or produce an exact admissible point/component. Do not infer the result from finite searches.',
     'scope':'The normalized three-form pencil locus on Delta!=0 and a+b!=0. The a+b=0 locus is excluded by R36. Delta=0 and the general seven-parameter locus remain open.',
     'checks':checks,'number_of_checks':len(checks),'sympy_version':s.__version__}
Path(__file__).with_name('next_test_system.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(f'PASS: {len(checks)} exact construction assertions; prepared 14 equations in six variables.')
print('No elimination, saturation or existence/nonexistence result for the new system.')
