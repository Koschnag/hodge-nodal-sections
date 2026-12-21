#!/usr/bin/env python3
"""Independent exact audit of all Fermat F^3 jets through order five."""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import product
from math import factorial, prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
def char(a):
    return tuple((v-a[0])%6 for v in a)
def pattern(a):
    return min(tuple(sorted((v+j)%6 for v in a)) for j in range(6))
def reduction(a,k):
    q=sum(a)//6
    e=[v-1+k for v in a]
    p=q+k
    coeff=Fraction(6**k*prod(range(q,q+k)))
    while max(e)>=5:
        i=next(i for i,v in enumerate(e) if v>=5)
        assert p>=2
        if e[i]==5:
            return None,Fraction(0)
        coeff*=Fraction(e[i]-5,6*(p-1))
        e[i]-=6
        p-=1
    result=tuple(v+1 for v in e)
    assert sum(result)==6*p and all(1<=v<=5 for v in result)
    return result,coeff

fermat=[a for a in product(range(1,6),repeat=6) if sum(a)%6==0]
blocks=defaultdict(list)
for a in fermat:
    blocks[char(a)].append(a)
assert len(fermat)==2605 and len(blocks)==1296
pure={c for c,L in blocks.items() if {sum(a)//6 for a in L}=={3}}
mixed={c for c in blocks if c not in pure}
pure_vectors={a for c in pure for a in blocks[c]}
mixed_vectors={a for c in mixed for a in blocks[c]}
assert len(pure_vectors)==1170 and len(mixed_vectors)==1435
seeds=[a for a in fermat if sum(a)//6<=2]
assert len(seeds)==427
D=set()
nonzero=zero=0
seed_cyclic_checks=0
coefficient_examples=[]
for a in seeds:
    reached=set()
    q=sum(a)//6
    for k in range(6):
        b,coef=reduction(a,k)
        valid=all((v+k)%6!=0 for v in a)
        if not valid:
            assert b is None and coef==0
            zero+=1
            continue
        r=sum(v+k>6 for v in a)
        qnew=q+k-r
        closed=Fraction(6)**(k-r)*Fraction(factorial(qnew-1),factorial(q-1))*prod(v+k-6 for v in a if v+k>6)
        assert coef==closed and coef>0
        assert b==tuple((v+k-1)%6+1 for v in a)
        assert char(a)==char(b)
        reached.add(b)
        D.add(b)
        nonzero+=1
    assert reached==set(blocks[char(a)])
    seed_cyclic_checks+=1
barD={tuple(6-v for v in a) for a in D}
assert D.isdisjoint(pure_vectors)
assert barD.isdisjoint(pure_vectors)
assert len(D)==1195 and len(barD)==1195
assert D|barD==mixed_vectors
assert len(D&barD)==955
rows={}
for c in mixed:
    L=blocks[c]
    key="".join(map(str,pattern(L[0])))
    if key not in rows:
        h=Counter(sum(a)//6-1 for a in L)
        rows[key]={"characters":0,"rank_each":len(L),
                   "Hodge_numbers_40_to_04":[h.get(i,0) for i in range(5)],
                   "D_rank_each":len(set(L)&D),
                   "D_plus_conjugate_rank_each":len(set(L)&(D|barD))}
    rows[key]["characters"]+=1
assert len(rows)==10
result={
    "all_exact_assertions_passed":True,
    "primitive_rank":len(fermat),
    "pure_middle_rank":len(pure_vectors),
    "mixed_rank":len(mixed_vectors),
    "F3_seeds":len(seeds),
    "jets_tested":6*len(seeds),
    "nonzero_jets":nonzero,
    "zero_jets":zero,
    "every_seed_reaches_all_valid_lifts":seed_cyclic_checks,
    "D_rank":len(D),
    "conjugate_D_rank":len(barD),
    "intersection_rank":len(D&barD),
    "D_plus_conjugate_D_rank":len(D|barD),
    "mixed_patterns":dict(sorted(rows.items())),
    "scope":"Exact Fermat residue reductions; analytic continuation and very-general conclusion are proved in r14_generic_monodromy.md."
}
(ROOT/"r14_generic_jets_audit_output.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
