#!/usr/bin/env python3
import itertools as it
import json
from pathlib import Path
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

# Nodes: projective chart z5=1, exponent sum = 0 mod 5.
nodes = [a + ((-sum(a)) % 5,) for a in it.product(range(5), repeat=3)]
assert len(set(nodes)) == 125
mon = [a for a in it.product(range(6), repeat=5) if sum(a) == 5]
chars = {tuple((a[i]-a[3]) % 5 for i in range(3)) for a in mon}
triv = [a for a in mon if all((a[i]-a[3]) % 5 == 0 for i in range(3))]
assert len(mon) == 126 and len(chars) == 101 and len(triv) == 6
# Explicit independent modular Fourier evaluation matrix; 11 has a fifth root of unity 3.
def rank_mod(rows,p):
    m=[r[:] for r in rows]; n=len(m[0]); k=0
    for j in range(n):
        i=next((i for i in range(k,len(m)) if m[i][j]%p),None)
        if i is None: continue
        m[k],m[i]=m[i],m[k]; z=pow(m[k][j],-1,p)
        m[k]=[(x*z)%p for x in m[k]]
        for i in range(k+1,len(m)):
            z=m[i][j]%p
            if z: m[i]=[(a-z*b)%p for a,b in zip(m[i],m[k])]
        k+=1
        if k==len(m): break
    return k
p=11; root=3
assert pow(root,5,p)==1 and root!=1
matrix=[[pow(root,sum(a[i]*v[i] for i in range(4))%5,p) for a in mon] for v in nodes]
assert rank_mod(matrix,p)==101
assert all(len({row[mon.index(a)] for row in matrix})==1 for a in triv)
# Critical point in chart for the smoothing and Hessian there.
psi=S.symbols('psi'); x=S.symbols('x1:5'); F=sum(z**5 for z in x)+1-5*psi*S.prod(x)
sub=dict.fromkeys(x,psi); assert all(S.expand(S.diff(F,z).subs(sub))==0 for z in x)
assert S.expand(F.subs(sub))==1-psi**5
H=S.hessian(F,x).subs(sub); assert H==psi**3*(25*S.eye(4)-5*S.ones(4))
assert S.factor(H.det())==78125*psi**12
# Projective torus map: 5I-J, group kernel = 125, no stabilizer at a torus point.
D=smith_normal_form(5*S.eye(4)-S.ones(4),domain=ZZ)
assert sorted(abs(int(D[i,i])) for i in range(4))==[1,5,5,5]
# v11 critical-value check (all six roots distinct).
r=S.symbols('r'); pol=r*(8-r)**5+3125
assert S.degree(pol,r)==6 and S.gcd(pol,S.diff(pol,r))==1
out={'nodes':len(nodes),'degree5_monomials':len(mon),'distinct_characters':len(chars),'evaluation_rank_mod_11':rank_mod(matrix,p),'defect_numerical_via_known_formula':125-len(chars),'trivial_monomials':[list(a) for a in triv],'evaluation_invariant_rank':1,'invariant_evaluation_cokernel_dimension':0,'hessian_at_critical_point':str(H),'hessian_determinant':str(S.factor(H.det())),'critical_value':str(F.subs(sub)),'torus_smith_diagonal':[abs(int(D[i,i])) for i in range(4)],'v11_critical_values_distinct':True,'note':'Exact algebraic checks, not a formal proof of topological or Chow statements.'}
Path(__file__).with_name('hodge_r22_zertifikat.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
# Additional van Geemen line trace test, symbolic in the generic base.
t,w,s,k,A,B=S.symbols('t w s k A B',nonzero=True)
cycl=w*w+w+1
lin=[1+t,1+w*t,1+w*w*t]
red=lambda f:S.rem(S.expand(f),cycl,w)
assert red(S.prod(lin))==1+t**3
assert red(sum(z**5 for z in lin))==30*t**3+3
# At ks^5=1 the numerator of the discriminant has no common factor with the denominator.
num=729*(k*s**5-1)**5-4*30**5*s**30
den=(k*s**5-1)**5
assert S.gcd(num, k*s**5-1,s)==1
assert S.gcd(k*s**5-1,S.diff(k*s**5-1,s),s)==1
out.update({'van_geemen_product':str(red(S.prod(lin))),'van_geemen_sum_fifth_powers':str(red(sum(z**5 for z in lin))), 'van_geemen_discriminant_numerator':str(num),'van_geemen_discriminant_denominator':str(den),'discriminant_pole_order_at_ks5_eq_1':5,'generic_line_trace_symbolic_checks':True})
Path(__file__).with_name('hodge_r22_zertifikat.json').write_text(json.dumps(out,indent=2)+'\n')
print('Additional van Geemen checks: OK')
