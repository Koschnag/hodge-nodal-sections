"""Exact combinatorial rank calculations for single rational character orbits.
No external dependencies. Does not verify Hodge-theoretic identifications.
"""
from itertools import product
from collections import Counter

def basis(n,d):
    return [a for a in product(range(5), repeat=n) if sum(a)==d]

Q=basis(4,6)
assert len(Q)==68

def surviving(e):
    return {q for q in Q if all(a+b<=4 for a,b in zip(e,q))}

hist=Counter()
minimal=[]
for s in range(5,9):
    table=Counter()
    for a,b in product(range(5),repeat=2):
        if a+b!=s: continue
        for e in basis(4,12-s):
            f=tuple(4-i for i in e)
            rank=len(surviving(e)|surviving(f))
            table[rank]+=1
            if rank==9: minimal.append((e,a,b))
    hist.update(table)
    print(f's={s}: total={sum(table.values())}, minimum={min(table)}, histogram={dict(sorted(table.items()))}')
assert sum(hist.values())==663 and min(hist)==9 and len(minimal)==48
assert all(sorted(e)==[0,0,3,4] and a+b==5 for e,a,b in minimal)
print('All 663 rational character orbits tested; 48 minimal rank-9 orbits.')
print('Example: ', minimal[0])
