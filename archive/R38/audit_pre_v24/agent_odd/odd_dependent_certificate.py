#!/usr/bin/env python3
"""Exact R38 proof checks for a vanishing/degenerate odd-power component.

No numerical sampling and no Groebner computation. Saved membership
identities are checked by rational polynomial expansion only.
"""
from pathlib import Path
import json
import sympy as z

ROOT=Path(__file__).resolve().parent
x,y,U,V,a,b,c,d,e,h,B,C,E,T,q,k=z.symbols('x y U V a b c d e h B C E T q k')
r0,r1,r2,r3,r4=z.symbols('r0 r1 r2 r3 r4')
checks=[]
def zero(name,expr):
    assert z.expand(z.cancel(expr))==0,(name,z.factor(expr))
    checks.append(name)
def check(name,value):
    assert value,name
    checks.append(name)
def D(v,Q):
    return z.Matrix([1,4*v+2*Q,6*v*v+4*v*Q+Q*Q/5,4*v**3+2*v*v*Q,v**4])
def coefficients(F,degree=10):
    F=z.Poly(z.expand(F),x,y)
    return z.Matrix([F.coeff_monomial(x**(degree-j)*y**j) for j in range(degree+1)])
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
power=[coefficients(g**5) for g in forms]
odd_rows=[1,3,5,7,9]
expected=[z.zeros(5,1),5*b*D(1,b*b),-5*b*D(1,b*b),
          5*c*D(d,c*c),5*e*D(h,e*e)]
for i in range(5):
    for j,row in enumerate(odd_rows):zero(f'odd_power_{i}_{row}',power[i][row]-expected[i][j])

# e=0 on the current pivot: two odd coefficient rows suffice.
relation=sum((R*p for R,p in zip([r0,r1,r2,r3,r4],power)),z.zeros(11,1))
L=B-C-2*d+2
zero('e_zero_obstruction',
     (relation[3]-2*(b*b+2)*relation[1]).subs(e,0)
     +10*c*(b*b-c*c-2*d+2)*r3)
odd_minor=z.Matrix([[5*b,5*c],[10*b*(b*b+2),10*c*(c*c+2*d)]]).det()
zero('odd_head_minor',odd_minor+50*b*c*(b*b-c*c-2*d+2))
zero('full_pivot_factor',500*b*c*(a-2*b*b-1)*(b*b-c*c-2*d+2)
     +10*(a-2*b*b-1)*odd_minor)

# If two nonzero odd vectors are dependent, their normalized first entries
# make them equal. With h!=d their next two differences classify the case.
left=D(d,T-2*d);right=D(h,T-2*h)
zero('common_second_coordinate',left[1]-right[1])
zero('third_difference_classification',
     left[2]-right[2]-(d-h)*(16*T-6*(d+h))/5)
zero('fourth_difference_classification',left[3]-right[3]-2*T*(d-h)*(d+h))
zero('sum_parameters_square_consequence',
     3*(d+h)**2-(8*T*(d+h)-(d+h)*(8*T-3*(d+h))))
for j,value in enumerate(D(d,-2*d)-D(-d,2*d)):
    zero('classified_odd_vectors_equal_'+str(j),value)
classified=D(d,-2*d)
zero('classified_second_zero',classified[1])
zero('classified_fourth_zero',classified[3])
zero('first_vs_last_second',D(1,B)[1]-classified[1]-2*(B+2))
zero('first_vs_last_third_at_Bminus2',
     D(1,-2)[2]-classified[2]-z.Rational(6,5)*(d*d-1))

# Boundary collisions in the possible dependence of D(1,B) and D(d,-2d).
zero('collision_d1_cplusb',forms[3].subs({d:1,c:b})-forms[1])
zero('collision_d1_cminusb',forms[3].subs({d:1,c:-b})-forms[2])
zero('collision_h1_eplusb',forms[4].subs({h:1,e:b})-forms[1])
zero('collision_h1_eminusb',forms[4].subs({h:1,e:-b})-forms[2])

# q=e/c satisfies q^2=-1, k=q*d.  Reduce exact coefficient identities in
# QQ[x,y,b,c,d,q]/(c^2+2d,q^2+1); d!=0 and q!=0 imply k!=0.
def reduce_qc(poly):
    return z.rem(z.rem(z.expand(poly),c*c+2*d,c),q*q+1,q)
zero('q_inverse',z.rem(q*(-q)-1,q*q+1,q))
zero('one_plus_q_is_unit',z.rem((1+q)*(1-q)/2-1,q*q+1,q))
special=[g.subs({e:q*c,h:-d}) for g in forms]
even0=z.Matrix([1,5*a,10*a*a,10*a**3,5*a**4,a**5])
even1=z.Matrix([1,5+10*B,10+30*B+5*B*B,10+30*B+5*B*B,5+10*B,1])
evenF=z.Matrix([1,15*k,30*k*k,-30*k**3,-15*k**4,-k**5])
Fpoly=sum(evenF[j]*x**(10-2*j)*y**(2*j) for j in range(6))
zero('pure_even_combination',reduce_qc(special[3]**5+q*special[4]**5
                                      -(1+q)*Fpoly.subs(k,q*d)))
Epoly=sum(even1[j]*x**(10-2*j)*y**(2*j) for j in range(6))
zero('even_first_pair',forms[1]**5+forms[2]**5-2*Epoly.subs(B,b*b))
for j in range(6):
    zero('fixed_even_power_'+str(j),power[0][2*j]-even0[j])
special_relation=r0*special[0]**5+r1*(special[1]**5+special[2]**5)+r3*(special[3]**5+q*special[4]**5)
zero('even_relation_reconstruction',reduce_qc(special_relation-
     (r0*forms[0]**5+2*r1*Epoly.subs(B,b*b)+r3*(1+q)*Fpoly.subs(k,q*d))))

# Odd product: every vector in its odd span has coordinate 1 equal to 3.
Q=(U+V)**2-B*U*V
quartic=z.expand((U+a*V)*Q*(U+k*V))
W=z.Matrix([z.Poly(quartic,U,V).coeff_monomial(U**(4-j)*V**j) for j in range(5)])
P=z.prod(special)
Podd=z.expand((P-P.subs(x,-x))/2)
Peven=z.expand((P+P.subs(x,-x))/2)
zero('odd_product_factored',reduce_qc(Podd-c*(1+q)*x*y*
       quartic.subs({U:x*x,V:y*y,B:b*b,k:q*d})))
zero('even_product_factored',reduce_qc(Peven-
       ((U+a*V)*Q*(U-k*V)**2).subs({U:x*x,V:y*y,B:b*b,k:q*d})))
zero('first_odd_span_constraint',D(1,B)[1]-D(1,B)[3])
zero('last_odd_span_constraint',classified[1]-classified[3])
zero('product_branch_factor',W[3]-W[1]-(a*k-1)*(2-B))

# Four necessary even minors and two explicit rational membership identities.
matrix=z.Matrix.hstack(even0,even1,evenF)
rows=[(0,1,2),(0,1,3),(0,1,4),(0,2,3)]
minors=[z.factor(matrix.extract(list(row),[0,1,2]).det()) for row in rows]
data=json.loads((ROOT/'dependent_membership.json').read_text())
check('two_membership_cases',len(data['cases'])==2)
for index,case in enumerate(data['cases']):
    substitution={B:2} if index==0 else {a:1/k}
    variables=(a,k) if index==0 else (B,k)
    target=k*k if index==0 else B
    zero('membership_target_'+str(index),target-z.sympify(case['target']))
    check('membership_minor_rows_'+str(index),case['minor_rows']==[list(r) for r in rows])
    generators=[]
    for j,m in enumerate(minors):
        numerator,denominator=z.together(m.subs(substitution)).as_numer_denom()
        content,primitive=z.Poly(numerator,*variables,domain=z.QQ).primitive()
        g=primitive.as_expr();generators.append(g)
        zero(f'membership_generator_{index}_{j}',g-z.sympify(case['generators'][j]))
        zero(f'membership_content_{index}_{j}',content-z.sympify(case['rational_contents'][j]))
        zero(f'membership_denominator_{index}_{j}',denominator-z.sympify(case['denominators_after_substitution'][j]))
    multipliers=list(map(z.sympify,case['multipliers']))
    zero('explicit_membership_'+str(index),sum(u*g for u,g in zip(multipliers,generators))-target)

out={'date':'2026-12-06','status':'all exact assertions passed',
     'claim':'For pairwise distinct normalized forms, c*e*(h-d)!=0, a relation with nonzero last two coefficients and product-span cannot coexist with dependent last two odd fifth-power vectors.',
     'additional_pivot_observation':'On the current Delta6!=0 patch, full support forces e!=0.',
     'conditions':['characteristic zero','five pairwise distinct form lines',
                   'c*e*(h-d)!=0','power relation with r3*r4!=0','product lies in fifth-power span'],
     'no_pivot_used_in_main_lemma':True,'no_power_rank_assumption_in_main_lemma':True,
     'classification':['h=-d','c^2=-2*d','e^2=2*d','q=e/c, q^2=-1','k=q*d!=0'],
     'branch_obstruction':'The odd product gives (B-2)*(a*k-1)=0. Even minors force k^2=0 in B=2, or B=0 in a*k=1, contradicting nonzero parameters.',
     'number_of_checks':len(checks),'checks':checks,'sympy_version':z.__version__,
     'limits':'The h=d case and c or e zero outside the current pivot are not decided by this standalone main lemma. No general Hodge claim.'}
(ROOT/'odd_dependent_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} exact assertions, including two expanded rational ideal certificates.')
print('No Groebner computation or rank-pivot denominator in the main-lemma verifier.')

