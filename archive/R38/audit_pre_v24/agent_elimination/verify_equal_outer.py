#!/usr/bin/env python3
"""Exact R38 exclusion for h=d,c+e!=0, without any rank-pivot assumption.

All polynomial identities are over QQ; no Groebner basis or numerical search.
Logical nonvanishing and case coverage are in equal_outer_exclusion.md.
"""
from pathlib import Path
import json
import sympy as s

ROOT=Path(__file__).resolve().parent
x,y,a,b,c,d,e,B,C,E,Z=s.symbols('x y a b c d e B C E Z')
r0,r1,r2,r3,r4=s.symbols('r0 r1 r2 r3 r4')
forms=[x*x+a*y*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+d*y*y]
checks=[]
def zero(name,f):
    assert s.expand(f)==0,(name,s.factor(f))
    checks.append(name)
def check(name,predicate):
    assert predicate,name
    checks.append(name)
def col(F):
    p=s.Poly(s.expand(F),x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
def D(t,Q):
    return s.Matrix([1,4*t+2*Q,6*t*t+4*t*Q+Q*Q/5,
                     4*t**3+2*t*t*Q,t**4])
def odd(F):return col(F).extract([1,3,5,7,9],[0])
expected=[s.zeros(5,1),5*b*D(1,b*b),-5*b*D(1,b*b),
          5*c*D(d,c*c),5*e*D(d,e*e)]
for i,f in enumerate(forms):
    for j,z in enumerate(odd(f**5)-expected[i]):zero(f'odd_power_{i}_{j}',z)
zero('last_two_odd_independence',
     s.Matrix.hstack(D(d,C)[:2,0],D(d,E)[:2,0]).det()-2*(E-C))

P=s.prod(forms)
W=s.Matrix([1,a+d+2-B,a*d+(a+d)*(2-B)+1,
            a*d*(2-B)+a+d,a*d])
for j,z in enumerate(odd(P)-(c+e)*W.subs(B,b*b)):
    zero('odd_product_'+str(j),z)
zero('odd_product_factorization',
     s.expand((P-P.subs(x,-x))/2)-(c+e)*x*y*(x*x+a*y*y)*
     (x*x+d*y*y)*((x*x+y*y)**2-b*b*x*x*y*y))

L=lambda v:v[4]-d**4*v[0]
N=lambda v:v[3]-d*d*v[1]
zero('L_annihilates_last_odd_vectors',L(D(d,Z)))
zero('N_annihilates_last_odd_vectors',N(D(d,Z)))
zero('L_of_first_odd_vector',L(D(1,B))-(1-d**4))
zero('N_of_first_odd_vector',N(D(1,B))-2*(1-d*d)*(B+2))
zero('L_of_product',L(W)-(a*d-d**4))
zero('N_of_product',N(W)-((1-d*d)*(a+d+2-B)+(a*d-1)*(2-B)))
zero('d_fourth_root_case_split',d**4-1-(d*d-1)*(d*d+1))

# The d²=-1 case is an exact unit contradiction. Its necessary equations
# include d²+1=0, ad-1=0, B+2=0, and a+d+2-B=0.
unit=((a+d+2-B)+(B+2)-a*(d*d+1)+d*(a*d-1))/4
zero('explicit_unit_certificate_for_d2_minus1',unit-1)

# d=1 forces a=1; five distinct pencil forms have independent fifth powers.
special=[f.subs({a:1,d:1}) for f in forms]
M=s.Matrix.hstack(*(col(f**5) for f in special))
minor=s.factor(M.extract([0,1,2,3,4],list(range(5))).det(method='domain-ge'))
expected_minor=5000*b**3*c*e*(c*c-b*b)*(e*e-b*b)*(e-c)
zero('pencil_vandermonde_minor',minor-expected_minor)
for name,condition,pair in [
    ('b0',{b:0},(1,2)),('c0',{c:0},(3,0)),('e0',{e:0},(4,0)),
    ('c_b',{c:b},(3,1)),('c_minus_b',{c:-b},(3,2)),
    ('e_b',{e:b},(4,1)),('e_minus_b',{e:-b},(4,2)),
    ('e_c',{e:c},(4,3))]:
    zero('d1_collision_'+name,(special[pair[0]]-special[pair[1]]).subs(condition))

# d=-1 forces a=-1. The endpoint sum isolates r1+r2.
special=[f.subs({a:-1,d:-1}) for f in forms]
relation=sum(r*f**5 for r,f in zip([r0,r1,r2,r3,r4],special))
R=col(relation)
zero('dminus1_endpoint_sum',R[0]+R[10]-2*(r1+r2))
A=x*x-y*y
basis=[A**5,A**3*x*x*y*y,A*x**4*y**4]
BM=s.Matrix.hstack(*(col(f) for f in basis))
zero('even_basis_independence',BM.extract([0,2,4],[0,1,2]).det()-1)
even=lambda f:s.expand((f+f.subs(x,-x))/2)
for i,z in [(3,c),(4,e)]:
    zero('even_last_power_'+str(i),even(special[i]**5)-
         (basis[0]+10*z*z*basis[1]+5*z**4*basis[2]))
zero('even_relation_reconstruction',even(relation.subs(r2,-r1))-
     ((r0+r3+r4)*basis[0]+10*(c*c*r3+e*e*r4)*basis[1]+
      5*(c**4*r3+e**4*r4)*basis[2]))
zero('even_vandermonde_determinant',s.det(s.Matrix([[C,E],[C*C,E*E]]))-C*E*(E-C))
zero('dminus1_czero_collision',(special[3]-special[0]).subs(c,0))
zero('dminus1_ezero_collision',(special[4]-special[0]).subs(e,0))
zero('c_e_square_difference',e*e-c*c-(e-c)*(e+c))

out={'research_date':'2026-12-06','status':'all exact assertions passed',
     'claim':'For h=d and c+e!=0, pairwise distinct monic form lines cannot admit a fifth-power relation with r3*r4!=0 together with product-span.',
     'field':'Characteristic zero; all identities over QQ',
     'hypotheses':['the five displayed monic form lines are pairwise distinct',
                   'h=d','c+e!=0','a fifth-power relation exists with r3*r4!=0',
                   'the product belongs to the fifth-power span'],
     'not_required':['ten disjoint roots','squarefreeness','form rank three',
                     'power rank four','uniqueness or full support of the relation',
                     'Delta6!=0'],
     'universal_necessary_equations':['d^4-1','a*d-1','(1-d^2)*(B+2)',
                                     '(1-d^2)*(a+d+2-B)'],
     'd2_minus1_unit_certificate':str(unit),
     'd1_pencil_minor':str(minor),
     'dminus1_even_determinant':'C*E*(E-C)',
     'number_of_checks':len(checks),'checks':checks,'sympy_version':s.__version__,
     'limits':'Only the h=d branch is excluded. No conclusion for the full six-parameter complement or the general Hodge conjecture.'}
(ROOT/'equal_outer_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} exact assertions; h=d,c+e!=0 excluded without a pivot assumption.')
print('The excluded cases are d^2=-1, d=1, and d=-1; no numeric search or Groebner computation.')
