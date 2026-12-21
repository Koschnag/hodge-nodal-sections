#!/usr/bin/env python3
"""Exact identity audit for the Wronskian standard-chart covering lemma.

This verifies the algebraic identities used in the proof, not the existence
of any configuration satisfying the original Hodge research hypotheses.
"""
import itertools
import json
from pathlib import Path
import sympy as s

HERE=Path(__file__).resolve().parent
checks=[]

def check(name,expr):
    assert s.cancel(expr)==0,(name,s.factor(expr))
    checks.append(name)

m=s.symbols('m0:4')
falling=lambda z,j:s.prod(z-k for k in range(j))
vand=s.prod(m[j]-m[i] for i in range(4) for j in range(i+1,4))
check('Wronskian leading coefficient Vandermonde identity',
      s.det(s.Matrix([[falling(m[j],i) for j in range(4)] for i in range(4)]))-vand)

u0,u1,u2,u3,p1,p2,p3=s.symbols('u0 u1 u2 u3 p1 p2 p3')
T=s.Matrix([[u0,0,0,0],
            [u1,u0*p1,0,0],
            [u2,2*u1*p1+u0*p2,u0*p1**2,0],
            [u3,3*u2*p1+3*u1*p2+u0*p3,
             3*u1*p1**2+3*u0*p1*p2,u0*p1**3]])
check('Wronskian change-of-coordinate and trivialization determinant',T.det()-u0**4*p1**6)
check('Second jet change-of-coordinate and trivialization determinant',T[:3,:3].det()-u0**3*p1**3)
t=s.symbols('t')
u=s.Function('u')(t)
phi=s.Function('phi')(t)
F=s.Function('F')
for order in range(4):
    derivative=s.diff(u*F(phi),t,order)
    target=sum(T[order,j].subs({u0:u,u1:s.diff(u,t),u2:s.diff(u,t,2),u3:s.diff(u,t,3),
                               p1:s.diff(phi,t),p2:s.diff(phi,t,2),p3:s.diff(phi,t,3)})
               *s.Subs(s.diff(F(s.Symbol('z')),s.Symbol('z'),j),s.Symbol('z'),phi)
               for j in range(4))
    check(f'Chain rule row {order}',derivative-target.doit())

A,B,C,D=s.symbols('A B C D')
mobius=(A*t+B)/(C*t+D)
check('Degree-ten Mobius Wronskian covariance factor',
      (C*t+D)**40*s.diff(mobius,t)**6-(A*D-B*C)**6*(C*t+D)**28)

# The proof covers all distinct degree/vanishing-order tuples in [0,10].
# The inequalities are also elementary; the finite check records their range.
tuples=list(itertools.combinations(range(11),4))
assert max(sum(v)-6 for v in tuples)==28
checks.append('All 330 distinct degree quadruples give Wronskian degree at most 28')
root_tuples=[v for v in tuples if v[3]>=5]
bad_tuples=[v for v in root_tuples if v[2]>=3]
assert min(sum(v)-6 for v in root_tuples)==2
assert min(sum(v)-6 for v in bad_tuples)==3
checks.extend(['All relevant vanishing sequences have weight at least 2',
               'Every rank-defective second jet has weight at least 3'])
assert 10*2+8==28 and 10*2+9>28
checks.append('At most eight of ten roots can have a rank-defective second jet')

coefficients=s.symbols('z0:12')
J=s.Matrix(3,4,coefficients)
cofactors=s.Matrix([(-1)**j*J[:,[k for k in range(4) if k!=j]].det() for j in range(4)])
for i,entry in enumerate(J*cofactors):
    check(f'Generic 3 by 4 cofactor kernel row {i}',entry)

b1,b2,b3,b4,d1,d2,d3,d4,x,y=s.symbols('b1 b2 b3 b4 d1 d2 d3 d4 x y')
bs=(b1,b2,b3,b4); ds=(d1,d2,d3,d4)
jet=s.Matrix([[1]*4,[5*b for b in bs],[10*b*b+5*d for b,d in zip(bs,ds)]])
for j,(b,d) in enumerate(zip(bs,ds)):
    poly=s.Poly((x*x+b*x*y+d*y*y)**5,x,y)
    for i in range(3):
        check(f'Power coefficient jet {i},{j}',poly.coeff_monomial(x**(10-i)*y**i)-jet[i,j])
delta=25*(2*(b2-b1)*(b3-b1)*(b3-b2)+(b3-b2)*d1+(b1-b3)*d2+(b2-b1)*d3)
check('Explicit standard jet pivot determinant',jet[:,:3].det()-delta)

result={'date':'2026-12-06','status':'PASS','sympy_version':s.__version__,
        'assertion_count':len(checks),'checks':checks,
        'degree_quadruples_checked':len(tuples),
        'root_vanishing_sequences_checked':len(root_tuples),
        'bad_root_sequences_checked':len(bad_tuples),
        'wronskian_degree_upper_bound':28,'root_weight_lower_bound':2,
        'bad_root_weight_lower_bound':3,'good_root_count_lower_bound':2,
        'jet_pivot':str(s.factor(delta)),
        'scope':'Algebraic identities and finite integer inequalities supporting the full written proof. No search for target configurations and no Hodge claim.'}
(HERE/'wronskian_cover_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ('date','status','assertion_count','good_root_count_lower_bound')},indent=2))
