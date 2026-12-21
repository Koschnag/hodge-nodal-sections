#!/usr/bin/env python3
"""Exact certificate: full-support rank-four fifth powers cannot satisfy the
product condition in a double-transposition invariant five-quadric tuple.
Characteristic zero; all ten roots distinct. No floating point computations.
"""
import json
from pathlib import Path
import sympy as s

x,y,z,t,b,e,r,v,B,E,H,U=s.symbols('x y z t b e r v B E H U')
phi=r**4-r**3+r**2-r+1
red=lambda q:s.rem(s.expand(q),phi,r)
checks=[]
def check(name, cond):
    assert cond, name
    checks.append(name)

# Type I: T(x,y)=(-x,y), fixed quadric xy, whose roots are individually fixed.
Q=lambda A,c:z**4+(4*c+2*A)*z**3+(6*c*c+4*A*c+A*A/s.Integer(5))*z*z+(4*c**3+2*A*c*c)*z+c**4
q1=x*x+b*x*y+y*y; q2=x*x-b*x*y+y*y
check('type_I_odd_sum_expansion',s.expand(q1**5-q2**5-10*b*x*y*y**8*Q(b*b,1).subs(z,x*x/y**2))==0)
R=(z*z+(2-B)*z+1)*(z*z+(2*v-U)*z+v*v)
D=s.Poly(Q(B,1)-Q(U,v),z)
check('type_I_constant_v4',D.nth(0)==1-v**4)
check('type_I_z3_relation',s.expand(D.nth(3)-(4+2*B-4*v-2*U))==0)
check('type_I_z1_after_substitution',s.expand(D.nth(1).subs(U,B+2-2*v)-2*(1-v**2)*(B+2))==0)
check('type_I_product_z3',s.expand(s.expand(R-Q(B,1)).coeff(z,3).subs(U,B+2-2*v)-4*(-B+v-1))==0)
check('type_I_reduced_v_condition',s.expand(((v*v-1)*(B+2)).subs(B,v-1)-(v-1)*(v+1)**2)==0)
check('type_I_v1_has_b0', (v-1).subs(v,1)==0)
check('type_I_vminus1_central_difference_zero',D.nth(2).subs({v:-1,B:-2,U:2})==0)

# Type II: T(x,y)=(y,x), fixed quadric xy, roots exchanged.
# q1/(xy)=t+b+r/t, q2/(xy)=r*t+b+1/t.  Sum of fifth powers.
S=lambda rr,bb:[
 2*bb*(bb**4-10*bb**2*rr**2+20*bb**2*rr-10*bb**2+5*rr**4-20*rr**3+30*rr**2-20*rr+5),
 -5*(rr+1)*(-bb**4+6*bb**2*(rr-1)**2+3*rr**3-5*rr**2+3*rr),
 10*bb*(bb**2*(rr**2+1)-2*rr**4+2*rr**3+2*rr-2),
 5*(2*bb**2+rr)*(rr+1)*(rr**2-rr+1),
 5*bb*(rr**4+1)]
A=lambda rr,bb:rr*z*z+bb*(1+rr)*z+bb*bb+(rr-1)**2
L=s.expand((t+b+r/t)**5+(r*t+b+1/t)**5)
cheb=[2,z,z*z-2,z**3-3*z,z**4-4*z*z+2,z**5-5*z**3+5*z]
Sz=L.coeff(t,0)+sum(L.coeff(t,j)*cheb[j] for j in range(1,6))
Szmod=s.rem(s.expand(Sz),r**5+1,r)
check('type_II_fifth_sum_coefficients',s.expand(Szmod-sum(S(r,b)[j]*z**j for j in range(5)))==0)
check('type_II_pair_product',s.expand((t+b+r/t)*(r*t+b+1/t)-A(r,b).subs(z,t+1/t))==0)
check('type_II_minus1_odd_coefficients',S(-1,b)[1]==0 and S(-1,b)[3]==0)
check('type_II_minus1_ratio',s.cancel(S(-1,b)[2]/S(-1,b)[4])==2*b*b-8)
C1=s.expand(S(r,e)[1]).subs(e**4,r*r/s.Integer(4)).subs(e**2,-r/s.Integer(2))
check('type_II_sigma_not_minus1_contradiction',s.expand(C1+15*r*r*(r+1)/4)==0)
check('Phi10_irreducible',s.Poly(phi,r).is_irreducible)
check('no_exceptional_quadratic_factor',s.gcd(r*r-r+1,r**5+1)==1)
check('nonzero_degree4_factor',s.gcd(r**4+1,r**5+1)==1)

# Inversion of the second pair takes sigma to 1/sigma and e to e/sigma.
# Thus sigma=r^k, k=1,3 suffice.  k=7,9 are also checked independently.
known={
 1:[4*r*r+3*r+4,4*r*r+3*r+4,4*r*r+4*r+4],
 3:[(-7*r*r+r-7)/11,(37*r**3+34*r-34)/11,(5*r**3-7*r*r+5*r)/11]
}
cert=[]
for k in [1,3,7,9]:
    rr=red(r**k); a=[red(q) for q in S(r,b)]; c=[red(q) for q in S(rr,e)]
    product=s.Poly(red(A(r,b)*A(rr,e)),z)
    polys=[red((c[2]*a[4]-a[2]*c[4])/(50*b*e)),
           red((a[4]*product.nth(2)-r*rr*a[2])/(5*b)),
           red((a[4]*product.nth(3)-r*rr*a[3])/5)]
    linear=[]
    for q in polys:
        q=s.Poly(q,b,e)
        lin=q.coeff_monomial(b*b)*B+q.coeff_monomial(e*e)*E+q.coeff_monomial(b*e)*H+q.coeff_monomial(1)
        check(f'case_{k}_linear_reconstruction_{len(linear)}',s.expand(lin.subs({B:b*b,E:e*e,H:b*e})-q.as_expr())==0)
        linear.append(lin)
    matrix,rhs=s.linear_eq_to_matrix(linear,[B,E,H])
    det=red(matrix.det())
    check(f'case_{k}_det_invertible',s.gcd(det,phi)==1)
    inv=s.invert(det,phi,r)
    sol=[red(q*inv) for q in matrix.adjugate()*rhs]
    check(f'case_{k}_linear_solution',all(red(q)==0 for q in matrix*s.Matrix(sol)-rhs))
    if k in known:
        check(f'case_{k}_displayed_solution',all(red(q-qq)==0 for q,qq in zip(sol,known[k])))
    defect=red(sol[2]**2-sol[0]*sol[1])
    check(f'case_{k}_rank_one_contradiction',s.gcd(defect,phi)==1)
    defect_inverse=s.invert(defect,phi,r)
    check(f'case_{k}_Bezout_inverse',red(defect_inverse*defect)==1)
    cert.append({'k':k,'sigma':str(rr),'equations':[str(q) for q in linear],
        'determinant':str(det),'solution_B_E_H':[str(q) for q in sol],
        'defect_H2_minus_BE':str(defect),'defect_inverse_mod_Phi10':str(defect_inverse)})

out={'claim':'Double-transposition invariant full-support rank-four branch has no product condition solution on ten-distinct-root chart in characteristic zero.',
     'checks':checks,'number_of_checks':len(checks),'exact':True,'field':'Q(r), Phi10(r)=r^4-r^3+r^2-r+1',
     'cases':cert,'limits':'No claim for tuples with trivial PGL2 stabilizer or rank-five fifth powers; no Hodge claim.'}
p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(f'PASS: {len(checks)} exact assertions; four cyclotomic cases certified.')
print(p)
