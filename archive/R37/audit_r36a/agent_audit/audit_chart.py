#!/usr/bin/env python3
"""Independent exact audit of the R35 prepared chart and R36 primitive-five branch.

No numerical examples and no Hodge/Chow input.  The e=-c branch uses the
explicitly named, previously proved R34/R35 shape-stabilizer theorem.
"""
from pathlib import Path
import hashlib
import json
import sympy as s

source=Path(__file__).with_name('next_test_system_input.json')
data=json.loads(source.read_text())
x,y,b,c,d,e,h,B,C,t,D,w=s.symbols('x y b c d e h B C t D w')
phi=d**4+d**3+d**2+d+1
red=lambda q:s.rem(s.expand(q),phi,d)
inv=lambda q:s.invert(red(q),phi,d)
checks=[]
def check(name,condition):
    assert condition,name
    checks.append(name)
def zero(name,q):check(name,s.cancel(s.expand(q))==0)
forms=[x*y,x*x+b*x*y+y*y,x*x-b*x*y+y*y,
       x*x+c*x*y+d*y*y,x*x+e*x*y+h*y*y]
def coefficients(F):
    p=s.Poly(F,x,y)
    return s.Matrix([p.coeff_monomial(x**(10-j)*y**j) for j in range(11)])
M=s.Matrix.hstack(*(coefficients(f**5) for f in forms))
P=coefficients(s.prod(forms))
rows=[0,1,2]
J=M.extract(rows,[1,2,3])
delta=s.factor(J.det())
zero('pivot_determinant',delta+50*b*(d+2*c*c-1-2*b*b))
u=J.adjugate()*M.extract(rows,[4])
v=J.adjugate()*P.extract(rows,[0])
power=delta*M[:,4]-M[:,1:4]*u
product=delta*P-M[:,1:4]*v
remaining=[3,4,6,7,8,9,10]
for j,expr in zip(remaining,data['seven_power_equations']):
    zero(f'power_equation_{j}',power[j]-s.sympify(expr))
for j,expr in zip(remaining,data['seven_product_equations']):
    zero(f'product_equation_{j}',product[j]-s.sympify(expr))
for j in rows:
    zero(f'power_pivot_row_{j}',power[j]);zero(f'product_pivot_row_{j}',product[j])
c0=power[5]
kernel=s.Matrix([-c0,-u[0],-u[1],-u[2],delta])
particular=s.Matrix([product[5],v[0],v[1],v[2],0])
for j,z in enumerate(data['power_relation_coefficients']):zero(f'kernel_coefficient_{j}',kernel[j]-s.sympify(z))
for j,z in enumerate(data['particular_product_coefficients_numerators']):zero(f'product_coefficient_{j}',particular[j]-s.sympify(z))
quad=[]
for j,f in enumerate(forms):
    qf=s.Poly(f,x,y)
    aa,bb,cc=[qf.coeff_monomial(z) for z in [x*x,x*y,y*y]]
    quad.append((aa,bb,cc))
    zero(f'discriminant_{j}',bb*bb-4*aa*cc-s.sympify(data['discriminants'][j]))
for i in range(5):
    for j in range(i+1,5):
        aa,bb,cc=quad[i];AA,BB,CC=quad[j]
        resultant=(aa*CC-cc*AA)**2-(aa*BB-bb*AA)*(bb*CC-cc*BB)
        zero(f'homogeneous_resultant_{i}{j}',resultant-s.sympify(data['homogeneous_resultants'][f'{i}{j}']))
expected_open=[delta,d-1,c0,*u,*[s.sympify(z) for z in data['discriminants']],
               *[s.sympify(data['homogeneous_resultants'][f'{i}{j}']) for i in range(5) for j in range(i+1,5)]]
check('open_factor_count',len(expected_open)==len(data['nonzero_factors']))
for j,(left,right) in enumerate(zip(expected_open,data['nonzero_factors'])):
    zero(f'open_factor_{j}',left-s.sympify(right))
zero('form_rank_three_minor',s.Matrix([quad[0],quad[1],quad[3]]).det()-(1-d))
zero('kernel_middle_row',(M*kernel)[5])
zero('product_middle_row',(M*particular-delta*P)[5])
zero('branch_factor',product[10]-10*b*(c+e)*(d-1)*phi)

# Branch e=-c: P has odd parity, hence c(h-d)=0.
zero('sum_particular_pair_coefficients',v[0]+v[1]-10*b*(c+e))
zero('third_particular_coefficient',v[2]+10*b*(c+e))
prod=s.prod(forms).subs(e,-c)
zero('odd_product_forces_pair_condition',
     prod+prod.subs(x,-x)-2*c*(h-d)*x*x*y**4*forms[1]*forms[2])

# The power relation forces h^5=1 once d^5=1 and delta!=0.
zero('outer_power_relation',power[10]-delta*(h**5-1)+u[2]*(d**5-1))
check('Phi5_irreducible',s.Poly(phi,d).is_irreducible)
check('primitive_d_not_one',s.gcd(phi,d-1)==1)
check('primitive_d_nonzero',s.gcd(phi,d)==1)
check('primitive_d3_not_one',s.gcd(phi,d**3-1)==1)
check('primitive_d4_not_one',s.gcd(phi,d**4-1)==1)

# h=1: all other powers are palindromic. The two displayed coefficients
# of f3^5 then force c=0 and d(1-d^3)=0, impossible on Phi5(d)=0.
q=coefficients(forms[3]**5)
zero('h1_first_antipalindromic_coefficient',q[1]-q[9]-5*c*(1-d**4))
zero('h1_second_antipalindromic_coefficient',q[2]-q[8]-5*(d+2*c*c)*(1-d**3))

# Independent linear determinant certificate, using only P3,P7,P8,P9.
p=[s.cancel(z/(10*b)).subs(b*b,B) for z in product.extract(remaining,[0])]
check('product_reduction_has_no_b',all(b not in z.free_symbols for z in p))
zero('outer_product_identity',p[5]-5*((2*B-2*c*c-d+1)*(d*h-1)+c*(c+e)*(d**4-1)))
cert=[]
expected_det={1:-2*(43*d**3-14*d-14),
              2:6*d*(17*d*d+26*d+17),
              3:-2*(21*d*d+13*d+21)}
for k in [1,2,3]:
    alpha=red((d**(k+1)-1)*inv(1-d**4))
    check(f'case_{k}_alpha_nonzero',s.gcd(alpha,phi)==1)
    linear=[]
    for index in [0,3,4]:
        z=red(p[index].subs({h:d**k,e:t*c}))
        if index==4:z=s.cancel(z/c)
        z=s.Poly(z,c)
        check(f'case_{k}_parity_{index}',all(mon[0]%2==0 for mon in z.monoms()))
        z=sum(coef*C**(mon[0]//2) for mon,coef in z.terms())
        z=red(z.subs({B:C+(d-1+D)/2,t:w-1}))
        z=s.cancel(z.subs(w,alpha*D/C)/D)
        z=red(z*C/5) if index==4 else red(2*z/5)
        check(f'case_{k}_linear_degree_{index}',s.Poly(z,C,D).total_degree()<=1)
        linear.append(z)
    matrix=s.Matrix([[s.expand(z).coeff(C,1),s.expand(z).coeff(D,1),z.subs({C:0,D:0})] for z in linear])
    for j in range(3):zero(f'case_{k}_matrix_reconstruction_{j}',linear[j]-(matrix*s.Matrix([C,D,1]))[j])
    det=red(matrix.det())
    zero(f'case_{k}_displayed_determinant',det-expected_det[k])
    inverse=inv(det)
    check(f'case_{k}_inverse_certificate',red(det*inverse)==1)
    cert.append({'k':k,'alpha':str(alpha),'matrix':[[str(z) for z in row] for row in matrix.tolist()],
                 'determinant_mod_Phi5':str(det),'inverse_mod_Phi5':str(inverse)})

# k=4: outer product gives c(c+e)=0. On c+e!=0, c=0 and e!=0.
Q=red(p[0].subs({c:0,h:d**4}))/5
L=s.cancel(red(p[4].subs({c:0,h:d**4}))/(5*e))
res=red(s.resultant(Q,L,B))
zero('case4_resultant',res-(2*d**3+14*d+14))
res_inv=inv(res)
check('case4_resultant_inverse',red(res*res_inv)==1)

# Separate countercheck of the coordinating and elimination agents' equations.
Q_root=-3*B**2+3*B*(d-1)+d*d-d
L_root=2*(1-d)*B+d**3+2*d*d+2
zero('root_Q_from_P4',Q_root-red(p[1].subs({c:0,h:d**4}))/(5*e))
zero('root_L_from_P8',L_root+L)
root_res=red(s.resultant(Q_root,L_root,B))
zero('root_resultant',root_res-(-34*d**3+20*d*d-23*d+2))
g2=(6*d**3+2*d*d-2*d+4)*C*C-(6*d**3+12*d*d+6*d+6)*C-2*d**3-d*d+d+2
g3=(6-6*d*d)*C*C+(-10*d**3+10*d)*C+2*d**3+4*d*d+3*d+1
zero('elimination_agent_resultant',red(s.resultant(g2,g3,C))-20*(7*d**3+7*d*d+1))

out={'status':'all exact assertions passed','checks':checks,'number_of_checks':len(checks),
     'source_system_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
     'primitive_cases':cert,
     'case4_Q':str(Q),'case4_L':str(L),'case4_resultant':str(res),'case4_inverse':str(res_inv),
     'root_case4_resultant':str(root_res),
     'limits':'Only Delta*(d-1)!=0 chart; e=-c case additionally uses the explicitly named R34/R35 stabilizer theorem; no Hodge conclusion.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(f'PASS: {len(checks)} exact assertions; three determinant certificates and one resultant certificate.')
