#!/usr/bin/env python3
"""Exact checks for the R20-A torus isogenies and pair-sum irreducibility.
Not a formal verification of the Picard/Chow arguments in the report.
"""
import itertools, json, math
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

out = {}
for m in range(2,7):
    # m=6 is the original Dwork quotient; all others are auxiliary covers.
    a = m-1
    E = m*sp.eye(5)
    for i in range(a):
        for j in range(5):
            E[i,j] -= 1
    # y0 = inverse of all other y; this must equal 1/(Z*S).
    assert list(-sp.ones(1,5)*E) == [-1]*5
    assert E.det() == m**4
    smith = [abs(int(x)) for x in smith_normal_form(E,domain=ZZ).diagonal()]
    assert smith == [1]+[m]*4
    # independent finite root-of-unity kernel enumeration
    root_vectors = list(itertools.product(range(m), repeat=5))
    kernel = [r for r in root_vectors if all(sum(int(E[i,j])*r[j] for j in range(5)) % m == 0 for i in range(5))]
    expected = [r for r in root_vectors if sum(r)%m == 0]
    assert kernel == expected and len(kernel)==m**4
    pa, pb = {r[:a] for r in kernel}, {r[a:] for r in kernel}
    if m<6:
        assert len(pa)==m**a and len(pb)==m**(6-m)
    out[str(m)] = {'matrix': [[int(x) for x in row] for row in E.tolist()], 'determinant': int(E.det()), 'smith':smith,
                   'kernel_count':len(kernel),'projection_sizes':[len(pa),len(pb)],
                   'source_dimensions':[m-2,5-m] if m<6 else None}

# For m=2..5 all 56 support equations (indexed subsets), not necessarily
# distinct as subsets of special fibers; no enumeration of algebraic surfaces.
assert sum(math.comb(6,m) for m in range(2,6)) == 56
# Formal identities in the rational-function field for the auxiliary covers.
for m in range(2,6):
    z=sp.symbols('z1:'+str(m))
    s=sp.symbols('s'+str(m)+':6')
    p=sp.prod(z)*sp.prod(s)
    yy=[1/p]+[x**m/p for x in z]+[x**m for x in s]
    assert sp.cancel(sp.prod(yy)-1)==0
    assert sp.cancel(p*sum(yy[:m])-(1+sum(x**m for x in z)))==0
    assert sp.expand(sum(yy[m:])-sum(x**m for x in s))==0

# Pair-sum surface, after a permutation with a != 0.
u,v,w,a,b,c,k=sp.symbols('u v w a b c k')
P=u*(a-u)*v*(b-v)
delta=c**2-4/P
# simple pole at u=0 in C(v)(u) if a != 0; nonzero residue also b=0
assert sp.simplify(sp.limit(u*delta,u,0)+4/(a*v*(b-v)))==0
assert sp.simplify(sp.limit(u*delta.subs(b,0),u,0)-4/(a*v**2))==0
# Intermediate divisor y0+y1=a: pole at v=0 irrespective of a (even a=0).
delta_D=(k-a-v-w)**2-4/(u*(a-u)*v*w)
assert sp.simplify(sp.limit(v*delta_D,v,0)+4/(u*(a-u)*w))==0
assert sp.simplify(sp.limit(v*delta_D.subs(a,0),v,0)-4/(u**2*w))==0
out['partial_sum_support_count']=56
out['pair_sum_checks']='exact discriminant pole residues nonzero in the stated rational function fields; no numerical sampling'
path=Path(__file__).with_name('hodge_r20a_zertifikat.json')
path.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('PASS: all five lattice maps, all finite kernels, projection surjectivity (m=2..5), formal substitutions, and four discriminant identities.')
print('Certificate:',path.name)
