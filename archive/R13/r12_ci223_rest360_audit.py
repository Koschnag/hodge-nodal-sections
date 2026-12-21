#!/usr/bin/env python3
"""Independent exact Fermat-character and root-branch audit for the 360 block."""
from pathlib import Path
from itertools import combinations
from collections import defaultdict, Counter
import json
import sympy as sp

ROOT=Path(__file__).resolve().parent
x=sp.symbols("x0:6")
c,psi=sp.symbols("c psi")
eps=sp.sqrt(3)*sp.I
U=x[1]**3+x[2]**3
T=x[0]*x[1]*x[2]
V=x[3]*x[4]*x[5]
Q0=x[0]**2-c*x[1]*x[2]
Q1=sum(t*t for t in x[3:])
G0=x[0]**4+c*x[0]**2*x[1]*x[2]+c*c*x[1]**2*x[2]**2
G1=sum(t**4 for t in x[3:])-sum(x[i]**2*x[j]**2 for i,j in combinations(range(3,6),2))
Q2=U+eps*(V-psi*T)
R0=G0-3*psi**2*x[1]**2*x[2]**2
R2=U-eps*(V-psi*T)
F=sum(t**6 for t in x)-6*psi*sp.prod(x)
parameter=c**3-3*psi**2*c-2
assert sp.expand(F-Q0*R0-Q1*G1-Q2*R2-parameter*x[1]**3*x[2]**3)==0
assert sp.discriminant(parameter,c)==108*(psi**6-1)

def vand(ind):
    a,b,d=[x[i] for i in ind]
    return (a*a-b*b)*(a*a-d*d)*(b*b-d*d)
first_jac=sp.Matrix([[sp.diff(f,t) for t in x[:3]] for f in (Q0,G0,U)]).det()
first_expected=-18*c*x[0]*(x[0]**2+c*x[1]*x[2])*(x[1]**3-x[2]**3)
assert sp.expand(first_jac-first_expected)==0
H=[Q0,G0,Q1,G1,U+eps*V,U-eps*V]
Jac=sp.Matrix([[sp.diff(f,t) for t in x] for f in H])
det=sp.expand(Jac.det(method="domain-ge"))
expected=-432*eps*c*x[0]*(x[0]**2+c*x[1]*x[2])*(x[1]**3-x[2]**3)*vand((3,4,5))
assert sp.expand(det-expected)==0
terms=sp.Poly(det,*x).terms()
assert len(terms)==24 and all(max(m)<5 for m,k in terms)

# Sixty unordered-triple/distinguished-variable choices generate the S6 orbit
# up to global signs. Coefficients remain in Q[c], so no numerical roots enter.
polys=[]
support=set()
for ind in combinations(range(6),3):
    last=tuple(i for i in range(6) if i not in ind)
    for distinguished in ind:
        others=tuple(i for i in ind if i!=distinguished)
        u,v,w=x[distinguished],x[others[0]],x[others[1]]
        poly=sp.Poly(sp.expand(c*u*(u*u+c*v*w)*(v**3-w**3)*vand(last)),*x)
        pd=dict(poly.terms())
        polys.append(pd)
        support.update(pd)
assert len(polys)==60 and len(support)==360
def g_char(mon):
    a=tuple((u+1)%6 for u in mon)
    return min(tuple((u+j)%6 for u in a) for j in range(6))
def g_pattern(mon):
    a=tuple((u+1)%6 for u in mon)
    return min(tuple(sorted((u+j)%6 for u in a)) for j in range(6))
assert {g_pattern(m) for m in support}=={(0,0,1,3,3,5)}
groups=defaultdict(list)
for mon in sorted(support):
    groups[g_char(mon)].append(mon)
assert len(groups)==180 and {len(ms) for ms in groups.values()}=={2}
omega=(-1+sp.sqrt(3)*sp.I)/2
rank_hist=Counter()
two_branch_hist=Counter()
for char, mons in groups.items():
    columns=[sp.Matrix([p.get(m,0) for m in mons]) for p in polys]
    seed=next(v for v in columns if v!=sp.zeros(2,1))
    assert all(t!=0 for t in seed)
    assert sorted(sp.degree(t,c) for t in seed)==[1,2]
    # All S6/G columns lie on the same line for one c-branch.
    assert all(sp.expand(sp.Matrix.hstack(seed,v).det())==0 for v in columns)
    rank_hist[1]+=1
    shifted=seed.subs(c,omega*c)
    det2=sp.simplify(sp.Matrix.hstack(seed,shifted).det()/c**3)
    assert det2!=0
    two_branch_hist[2]+=1
    assert all(sp.simplify(v)==0 for v in seed+shifted+seed.subs(c,omega**2*c))
assert sum(k*v for k,v in rank_hist.items())==180
assert sum(k*v for k,v in two_branch_hist.items())==360

# Three compactified-cover partial derivatives have no projective common zero:
# d/dz forces z=0; d/dpsi then psi*c=0; d/dc then c^2=psi^2,
# forcing all coordinates zero. Check the derivative formulas exactly.
z=sp.symbols("z")
homogeneous=c**3-3*psi**2*c-2*z**3
assert sp.diff(homogeneous,c)==3*(c*c-psi*psi)
assert sp.diff(homogeneous,psi)==-6*psi*c
assert sp.diff(homogeneous,z)==-6*z*z

result={
    "all_exact_assertions_passed":True,
    "Fermat_Jacobian_terms":len(terms),
    "Fermat_Jacobian_factorization":"-432*i*sqrt(3)*c*x0*(x0^2+c*x1*x2)*(x1^3-x2^3)*Vandermonde(x3^2,x4^2,x5^2)",
    "S6_seed_polynomials_up_to_sign":len(polys),
    "full_Fermat_character_count":len(support),
    "G_character_count":len(groups),
    "full_Fermat_lines_per_G_character":2,
    "one_c_branch_rank":180,
    "two_c_branches_rank":360,
    "one_branch_rank_histogram":dict(rank_hist),
    "two_branch_rank_histogram":dict(two_branch_hist),
    "three_branch_primitive_sum_zero_at_Fermat":True,
    "new_G_pattern":[0,0,1,3,3,5],
    "c_cover_discriminant":"108*(psi^6-1)",
    "monodromy_statement_proved_in_note":"S3, rational standard representation with multiplicity 180",
    "scope":"Exact symbolic and character checks; flat transport, irreducibility of the cover, and monodromy proof are in the accompanying note."
}
(ROOT/"r12_ci223_rest360_audit_output.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
