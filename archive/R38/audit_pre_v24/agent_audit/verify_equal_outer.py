#!/usr/bin/env python3
"""Independent exact h=d exclusion audit, including zero middle coefficients.

No numerical approximation, rank-pivot division, Hodge assumption, or
Groebner computation. All identities are reconstructed from the forms.
"""
from pathlib import Path
import json
import sympy as s

ROOT=Path(__file__).resolve().parent
x,y,a,b,c,d,e,B,C,E,u,v,Z=s.symbols('x y a b c d e B C E u v Z')
r0,r1,r2,r3,r4=s.symbols('r0 r1 r2 r3 r4')
checks=[]
def zero(name,f):
    assert s.expand(f)==0,(name,s.factor(f))
    checks.append(name)
def check(name,predicate):
    assert predicate,name
    checks.append(name)
def D(t,Q):
    return s.Matrix([1,4*t+2*Q,6*t*t+4*t*Q+Q*Q/5,
                     4*t**3+2*t*t*Q,t**4])
def odd_coefficients(F):
    P=s.Poly(s.expand(F),x,y)
    return s.Matrix([P.coeff_monomial(x**(10-j)*y**j) for j in [1,3,5,7,9]])
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+d*y*y]
P=s.prod(forms)
expected=[s.zeros(5,1),5*b*D(1,b*b),-5*b*D(1,b*b),
          5*c*D(d,c*c),5*e*D(d,e*e)]
for i,f in enumerate(forms):
    for j,z in enumerate(odd_coefficients(f**5)-expected[i]):
        zero(f'odd_power_{i}_{j}',z)
Q=(x*x+y*y)**2-b*b*x*x*y*y
odd=s.expand((P-P.subs(x,-x))/2)
zero('odd_product_factorization',odd-(c+e)*x*y*(x*x+a*y*y)*(x*x+d*y*y)*Q)
W=s.Matrix([1,a+d+2-B,a*d+(a+d)*(2-B)+1,
            a*d*(2-B)+a+d,a*d])
for j,z in enumerate(odd_coefficients(P)-(c+e)*W.subs(B,b*b)):
    zero('odd_product_coefficient_'+str(j),z)
zero('last_two_independence',s.Matrix.hstack(D(d,C)[:2,0],D(d,E)[:2,0]).det()-2*(E-C))
zero('equal_square_factorization',e*e-c*c-(e-c)*(e+c))
zero('structural_last_coordinate',D(d,Z)[4]-d**4*D(d,Z)[0])
zero('structural_fourth_coordinate',D(d,Z)[3]-d*d*D(d,Z)[1])

F1=d**4-1
F2=(1-d*d)*(B+2)
F3=a*d-1
F4=W[3]-d*d*W[1]
zero('pure_last_constraint',D(1,B)[4]-d**4*D(1,B)[0]+F1)
zero('pure_fourth_constraint',D(1,B)[3]-d*d*D(1,B)[1]-2*F2)
zero('product_last_constraint',W[4]-d**4*W[0]-F3+F1)
z=1-d*d
zero('direct_reduction_identity',F1+d*(F2+F4)-(z+d*(2-B))*F3-4*d*z)
zero('a_equals_d_identity',d*(a-d)-F3-(1-d*d))

# a=d=1: independent powers in the quadratic pencil.
parameters=[0,b,-b,c,e]
VM=s.Matrix([[s.binomial(5,k)*t**k for t in parameters] for k in range(5)])
vandermonde=s.prod(parameters[j]-parameters[i] for i in range(5) for j in range(i+1,5))
zero('pencil_vandermonde',VM.det()-2500*vandermonde)
zero('pencil_minor_factorization',VM.det()+5000*b**3*c*e*(b-c)*(b+c)*(b-e)*(b+e)*(c-e))

# a=d=-1: outer coefficients force r1+r2=0. The remaining even part
# then has independent S^5, S^3*w^2, S*w^4 coefficients.
minus=[s.expand(f.subs({a:-1,d:-1})) for f in forms]
relation=sum(r*f**5 for r,f in zip([r0,r1,r2,r3,r4],minus))
poly=s.Poly(s.expand(relation),x,y)
outer0=poly.coeff_monomial(x**10)
outer10=poly.coeff_monomial(y**10)
zero('outer_sum_forces_pair_sum',outer0+outer10-2*(r1+r2))
zero('outer_difference',outer0-outer10-2*(r0+r3+r4))
S=x*x-y*y;w=x*y
even=s.expand((relation+relation.subs(x,-x))/2).subs(r2,-r1)
target=(r0+r3+r4)*S**5+10*(r3*c*c+r4*e*e)*S**3*w*w+5*(r3*c**4+r4*e**4)*S*w**4
zero('minus_one_even_relation',even-target)
ep=s.Poly(s.expand(target.subs(r0,-r3-r4)),x,y)
zero('even_first_nonzero_row',ep.coeff_monomial(x**8*y*y)-10*(r3*c*c+r4*e*e))
zero('even_final_coefficient_after_elimination',
     target.subs(r0,-r3-r4)-10*(r3*c*c+r4*e*e)*S**3*w*w-5*(r3*c**4+r4*e**4)*S*w**4)
zero('minus_one_coefficient_determinant',s.det(s.Matrix([[C,E],[C*C,E*E]]))-C*E*(E-C))
zero('zero_e_form_collision',minus[4].subs(e,0)-minus[0])
zero('zero_c_form_collision',minus[3].subs(c,0)-minus[0])

out={'research_date':'2026-12-06','status':'all exact assertions passed',
     'claim':'In the stated monic family with h=d, pairwise distinct forms, c+e!=0, a fifth-power relation with nonzero last two coefficients, and product-span cannot coexist.',
     'not_required':['ten simple roots','form rank three','power rank four','unique relation','full support of the other three relation coefficients','Delta!=0'],
     'hypotheses':['characteristic zero','all five form lines distinct','h=d','c+e!=0','r3*r4!=0 in a fifth-power relation','product belongs to the fifth-power span'],
     'forms':list(map(str,forms)),
     'necessary_polynomials':[str(F1),str(F2),str(F3),str(F4)],
     'key_identity':'F1+d*(F2+F4)-(1-d^2+d*(2-B))*F3=4*d*(1-d^2)',
     'consequence':'d^2=1 and a=d; both remaining signs are excluded in the written proof',
     'number_of_checks':len(checks),'checks':checks,'sympy_version':s.__version__,
     'limits':'No claim about h!=d or the general Hodge conjecture. The c+e=0 family is outside this lemma and belongs to R37.'}
(ROOT/'equal_outer_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} exact assertions; h=d,c+e!=0 is excluded without a pivot assumption.')
