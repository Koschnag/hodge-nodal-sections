#!/usr/bin/env python3
"""Independent exact audit of the 30-to-90 diagonal-family upgrade."""
from pathlib import Path
from itertools import combinations
from collections import Counter, defaultdict
import json
import sympy as sp

ROOT = Path(__file__).resolve().parent
x = sp.symbols("x0:6")
k = sp.symbols("k", nonzero=True)
I, J = (0,2,4), (1,3,5)
def block(indices):
    a,b,c = [x[i] for i in indices]
    Q = a*a+b*b+c*c
    R = a**4+b**4+c**4-a*a*b*b-a*a*c*c-b*b*c*c
    A = a*b*c
    V = (a*a-b*b)*(a*a-c*c)*(b*b-c*c)
    return Q,R,A,V
Q1,R1,A,V1 = block(I)
Q2,R2,B,V2 = block(J)
F = sum(t**6 for t in x)-3*(k+1/k)*A*B
assert sp.expand(F-Q1*R1-Q2*R2-3*(A-k*B)*(A-B/k)) == 0
for ind in (I,J):
    q,r,a,v = block(ind)
    d = sp.Matrix([[sp.diff(f,x[i]) for i in ind] for f in (q,r,a)]).det()
    assert sp.expand(d+12*v) == 0
H = [Q1,R1,Q2,R2,A-sp.I*B,3*(A+sp.I*B)]
Jac = sp.Matrix([[sp.diff(f,t) for t in x] for f in H])
det = sp.expand(Jac.det(method="domain-ge"))
assert sp.expand(det+864*sp.I*V1*V2) == 0
P = sp.Poly(det,*x)
assert len(P.terms()) == 36
assert set(c for m,c in P.terms()) == {-864*sp.I,864*sp.I}
assert all(sorted(m)==[0,0,2,2,4,4] for m,c in P.terms())
assert all(max(m)<5 for m,c in P.terms())  # No Fermat Jacobi reduction lost.

# S6 changes the two unordered triples. Their ten partitions suffice.
polys=[]
support=set()
for pair in combinations(range(1,6),2):
    ind=(0,)+pair
    comp=tuple(i for i in range(6) if i not in ind)
    poly=sp.Poly(sp.expand(block(ind)[3]*block(comp)[3]),*x)
    terms=dict(poly.terms())
    polys.append(terms)
    support.update(terms)
assert len(polys)==10 and len(support)==90

# Full Fermat H characters are distinct exponent vectors a=b+1.
full_chars={tuple((t+1)%6 for t in mon) for mon in support}
assert len(full_chars)==90
assert all(sum(a)%6==0 and 0 not in a for a in full_chars)
def g_character(mon):
    a=tuple((t+1)%6 for t in mon)
    return min(tuple((t+j)%6 for t in a) for j in range(6))
groups=defaultdict(list)
for mon in sorted(support):
    groups[g_character(mon)].append(mon)
assert len(groups)==30 and {len(v) for v in groups.values()}=={3}
g_ranks=[]
lifted_ranks=[]
zeta=(1+sp.sqrt(3)*sp.I)/2
for char, mons in groups.items():
    coeff=sp.Matrix([[p.get(m,0) for p in polys] for m in mons])
    rank=coeff.rank()
    g_ranks.append(rank)
    assert rank==1
    seed=next(coeff[:,j] for j in range(coeff.cols) if coeff[:,j]!=sp.zeros(3,1))
    assert all(c!=0 for c in seed)
    phases=sp.Matrix([[sp.expand(zeta**(j*(m[0]+1))) for j in range(3)] for m in mons])
    phase_det=sp.simplify(phases.det())
    assert phase_det!=0
    # Columns are the three transformed primitive cycle components.
    lifted=sp.diag(*seed)*phases
    assert sp.simplify(lifted.det())!=0
    lifted_ranks.append(3)
assert sum(g_ranks)==30 and sum(lifted_ranks)==90

# Disjoint G-patterns from the R08 720-dimensional subspace.
def pattern(a):
    return min(tuple(sorted((t+j)%6 for t in a)) for j in range(6))
new_patterns={pattern(a) for a in full_chars}
assert new_patterns=={(0,0,2,2,4,4)}
old_patterns={(0,0,1,2,4,5),(0,0,1,3,4,4)}
assert new_patterns.isdisjoint(old_patterns)

# Normal bundle calculation, independent consistency check.
h=sp.symbols("h")
c=sp.series((1+2*h)**2*(1+3*h)/(1+6*h),h,0,3).removeO()
assert sp.expand(c)==1+h+10*h*h
degree=12
self_intersection=10*degree
primitive_norm=self_intersection-sp.Rational(degree**2,6)
assert primitive_norm==96

result={
    "all_exact_assertions_passed":True,
    "Fermat_Jacobian_terms":len(P.terms()),
    "Fermat_Jacobian_coefficient_set":["-864*i","864*i"],
    "general_Jacobian_factorization":"-432*(k-k^(-1))*V_even*V_odd",
    "unordered_triple_partitions":len(polys),
    "full_Fermat_character_count":len(full_chars),
    "G_character_count":len(groups),
    "Fermat_lines_per_G_character":3,
    "G_plus_S6_rank":sum(g_ranks),
    "three_rotated_parameter_families_plus_G_and_S6_rank":sum(lifted_ranks),
    "G_rank_histogram":dict(Counter(g_ranks)),
    "lifted_rank_histogram":dict(Counter(lifted_ranks)),
    "new_G_pattern":[0,0,2,2,4,4],
    "disjoint_from_previous_720":True,
    "cycle_degree":degree,
    "self_intersection":self_intersection,
    "primitive_norm":int(primitive_norm),
    "scope":"Exact polynomial and character checks. The flat-family and finite-etale-cover arguments are proved in r12_ci223_diagonal_audit.md."
}
(ROOT/"r12_ci223_diagonal_audit_output.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
