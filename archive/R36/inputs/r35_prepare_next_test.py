#!/usr/bin/env python3
"""Prepare, but do not solve, the exact next partial-reflection chart.

Output is a localized necessary and sufficient coefficient system on the
explicitly stated open chart.  No assertion that its solution set is empty.
"""
from pathlib import Path
import json
import sympy as s

x,y,b,c,d,e,h=s.symbols('x y b c d e h')
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
def col(F):
    p=s.Poly(F,x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
M=s.Matrix.hstack(*(col(f**5) for f in forms))
P=col(s.prod(forms))
rows=[0,1,2]
J=M.extract(rows,[1,2,3])
delta=s.factor(J.det())
assert s.expand(delta+50*b*(d+2*c*c-1-2*b*b))==0
adj=J.adjugate()
u=(adj*M.extract(rows,[4])).applyfunc(s.expand)
v=(adj*P.extract(rows,[0])).applyfunc(s.expand)
power=delta*M[:,4]-M[:,1:4]*u
product=delta*P-M[:,1:4]*v
assert all(s.expand(power[j])==0 and s.expand(product[j])==0 for j in rows)
remaining=[3,4,6,7,8,9,10]
power_equations=[s.factor(power[j]) for j in remaining]
product_equations=[s.factor(product[j]) for j in remaining]
c0=s.factor(power[5])
lambda0=s.factor(product[5])
discriminants=[]
for f in forms:
    p=s.Poly(f,x,y)
    a=p.coeff_monomial(x*x);q=p.coeff_monomial(x*y);r=p.coeff_monomial(y*y)
    discriminants.append(s.factor(q*q-4*a*r))
def resultant(f,g):
    f=s.Poly(f,x,y);g=s.Poly(g,x,y)
    a,b0,c0=[f.coeff_monomial(z) for z in [x*x,x*y,y*y]]
    d0,e0,f0=[g.coeff_monomial(z) for z in [x*x,x*y,y*y]]
    return s.factor(s.det(s.Matrix([[a,b0,c0,0],[0,a,b0,c0],
                                   [d0,e0,f0,0],[0,d0,e0,f0]])))
resultants={f'{i}{j}':str(resultant(forms[i],forms[j]))
            for i in range(5) for j in range(i+1,5)}
out={'status':'prepared only; no elimination or existence/nonexistence result',
     'field':'QQ, geometric points in algebraic closure of characteristic zero',
     'variables':['b','c','d','e','h'], 'forms':list(map(str,forms)),
     'pivot_rows':rows,'pivot_columns':[1,2,3],'delta':str(delta),
     'remaining_rows':remaining,
     'seven_power_equations':list(map(str,power_equations)),
     'seven_product_equations':list(map(str,product_equations)),
     'power_relation_coefficients':list(map(str,[-c0,-u[0],-u[1],-u[2],delta])),
     'particular_product_coefficients_numerators':list(map(str,[lambda0,v[0],v[1],v[2],0])),
     'particular_product_coefficients_denominator':str(delta),
     'nonzero_factors':[str(delta),'d - 1',str(c0)]+list(map(str,u))+list(map(str,discriminants))+list(resultants.values()),
     'discriminants':list(map(str,discriminants)), 'homogeneous_resultants':resultants,
     'next_test':'Compute the saturation of the 14-equation ideal by the listed open factors over QQ; certify emptiness by ideal membership or produce an exact admissible point/component.',
     'limits':'Only this partial-reflection subchart with delta*(d-1)!=0; no coverage claim for the other charts.'}
Path(__file__).with_name('next_test_system.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('Prepared 14 exact equations; pivot determinant and pivot reconstruction verified.')
print('No saturation, emptiness claim, or characteristic-zero solution computed for this system.')
