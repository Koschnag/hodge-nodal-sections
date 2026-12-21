#!/usr/bin/env python3
"""Exact R36 primitive-fifth-root branch certificate.

No numerical root search.  All identities are over QQ, or modulo Phi_5.
The companion proof states the necessary nonzero factors and case coverage.
"""
from pathlib import Path
import json
import sympy as s

x,y,b,c,d,e,h,r,C,q=s.symbols('x y b c d e h r C q')
phi=r**4+r**3+r*r+r+1
red=lambda H:s.rem(s.expand(H),phi,r)
checks=[]
def check(name,value):
    assert value,name
    checks.append(name)
def zero(name,H):check(name,s.cancel(s.expand(H))==0)
def cz(H,j):return s.Poly(s.expand(H),x,y).coeff_monomial(x**(10-j)*y**j)
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+r*y*y,x*x+e*x*y+h*y*y]
power=[s.expand(f**5) for f in forms]
P=s.expand(s.prod(forms))
anti=lambda F:s.expand(F-F.subs({x:y,y:x},simultaneous=True))

# S(x,y)=(y,x) fixes the first three forms exactly.
for i in range(3):zero(f'first_three_fixed_{i}',anti(forms[i]))
expected=[5*c*(1-r**4),5*(r+2*c*c)*(1-r**3),
          10*c*(2*r+c*c)*(1-r*r),
          5*(2*r*r+6*c*c*r+c**4)*(1-r)]
for j,a in enumerate(expected,1):zero(f'anti_power_coefficient_{j}',cz(anti(power[3]),j)-a)
K=c*(1-h)+e*(1-r)
zero('anti_product_outer',cz(anti(P),1)-(1-r*h))
zero('anti_product_second',cz(anti(P),2)-K)
zero('product_x8y2',cz(P,2)-(c+e))
R0,R1,R2,R3,R4=s.symbols('R0 R1 R2 R3 R4')
relation=sum(a*f for a,f in zip([R0,R1,R2,R3,R4],power))
zero('outer_power_relation',cz(relation,10)-cz(relation,0)-(R3*(r**5-1)+R4*(h**5-1)))
check('Phi5_irreducible',s.Poly(phi,r).is_irreducible)
check('h1_second_anticoefficient_nonzero',s.gcd(5*r*(1-r**3),phi)==1)

# The cases c=e=0 are incompatible with a full relation: x^9 y gives
# R1=R2, and then the x^5 y^5 coefficient of its odd part gives R0=0.
rel0=relation.subs({c:0,e:0})
odd=s.expand((rel0-rel0.subs(x,-x))/2)
zero('c_e_zero_first_odd',cz(odd,1)-5*b*(R1-R2))
zero('c_e_zero_remaining_odd',odd.subs(R2,R1)-R0*(x*y)**5)

# h=r: eliminate the ratio from anti-power coefficients 1 and 3.
zero('equal_h_difference',s.expand(c*(2*r+c*c)-c*(2*r+e*e))-c*(c*c-e*e))

# h=r^-1: product anti-part forces e=c/r. This gives an S-pair.
zero('inverse_h_K',K.subs(h,1/r)-(r-1)*(c/r-e))
zero('inverse_h_pair',forms[3].subs({x:y,y:x},simultaneous=True)
     -r*forms[4].subs({h:1/r,e:c/r}))

# h=r^2. The ratio of the two remaining power columns is -T/q.
hh=r*r
T=red((1-r**4)*s.invert(red(1-hh**4),phi,r))
check('T_is_well_defined',s.gcd(red(1-hh**4),phi)==1)
a=-2*r**3+r+1
beta=r**3+2*r*r+2*r+1
q_expression=a+beta/C
product_equation=red(C*((1-hh)+q*(1-r))*(1-r**4)
                     -(1-r*hh)*(r+2*C)*(1-r**3))
zero('linear_q_coefficient',s.diff(product_equation,q)-C*(r**3+r*r+3))
check('linear_q_unit',s.gcd(r**3+r*r+3,phi)==1)
check('q_reconstruction',red(s.cancel(product_equation.subs(q,q_expression)))==0)

power_equation_2=red(q*(1-r**3)*(r+2*C)-T*(1-hh**3)*(hh+2*q*q*C))
power_equation_3=red((1-r*r)*(C+2*r)-T*(1-hh*hh)*(q*q*C+2*hh))
g2=red(s.cancel(C*power_equation_2.subs(q,q_expression)))
g3=red(s.cancel(C*power_equation_3.subs(q,q_expression)))
displayed_g2=(6*r**3+2*r*r-2*r+4)*C*C-(6*r**3+12*r*r+6*r+6)*C-2*r**3-r*r+r+2
displayed_g3=(6-6*r*r)*C*C+(-10*r**3+10*r)*C+2*r**3+4*r*r+3*r+1
zero('displayed_g2',g2-displayed_g2)
zero('displayed_g3',g3-displayed_g3)

# Explicit Sylvester/Bezout certificate. Columns are C*g2,g2,C*g3,g3.
a2,b2,c2=[s.Poly(g2,C).nth(k) for k in [2,1,0]]
a3,b3,c3=[s.Poly(g3,C).nth(k) for k in [2,1,0]]
matrix=s.Matrix([[a2,0,a3,0],[b2,a2,b3,a3],
                 [c2,b2,c3,b3],[0,c2,0,c3]])
resultant=red(matrix.det())
zero('resultant_display',resultant-20*(7*r**3+7*r*r+1))
check('same_as_resultant_function',red(s.resultant(g2,g3,C))==resultant)
multipliers=[red(v) for v in matrix.adjugate()*s.Matrix([0,0,0,1])]
bezout=(multipliers[0]*C+multipliers[1])*g2+(multipliers[2]*C+multipliers[3])*g3
check('explicit_bezout',red(bezout-resultant)==0)
inverse=(7*r**3+7*r*r+6)/s.Integer(1100)
check('explicit_inverse',red(resultant*inverse)==1)
check('full_unit_certificate',red(bezout*inverse)==1)
norm=s.resultant(resultant,phi,r)
check('norm',norm==484000000)

out={'claim':'The primitive fifth-root branch d^5=h^5=1, d!=1, c+e!=0 is empty under the stated full-relation and product conditions.',
     'field':'QQ[r]/(r^4+r^3+r^2+r+1)',
     'assumptions':['characteristic zero','all ten projective roots distinct','forms span dimension 3',
                    'fifth powers span dimension 4','unique fifth-power relation has all five coefficients nonzero',
                    'product belongs to fifth-power span','d has order 5','c+e!=0'],
     'h_cases':['h=1 impossible by anti-power coefficients','h=d forces e=+/-c',
                'h=d^4 gives invariant product contradiction','h=d^2 impossible by explicit unit certificate',
                'h=d^3 reduces to h=d^2 by exchanging the last two forms'],
     'q_reconstruction':str(q_expression),'g2':str(g2),'g3':str(g3),
     'sylvester_matrix':[[str(a) for a in row] for row in matrix.tolist()],
     'resultant_mod_Phi5':str(resultant),'resultant_norm':str(norm),
     'bezout_multiplier_for_g2':str(multipliers[0]*C+multipliers[1]),
     'bezout_multiplier_for_g3':str(multipliers[2]*C+multipliers[3]),
     'resultant_inverse_mod_Phi5':str(inverse),
     'number_of_checks':len(checks),'checks':checks,'status':'all exact assertions passed',
     'limits':'No claim about arbitrary seven-parameter full-support configurations; no Hodge proof.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} exact checks; primitive-fifth branch has an explicit polynomial unit certificate.')
print('Resultant =',s.factor(resultant))
print('Resultant norm =',norm)
