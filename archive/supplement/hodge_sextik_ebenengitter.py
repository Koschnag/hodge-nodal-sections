"""Exact combinatorial checks for a fixed 6 x 6 grid of planes.
No external dependencies. Geometric arguments are not machine verified.
"""
from itertools import product
from collections import Counter

def D(a,b):
    return {(i,j) for i in range(a+1) for j in range(b+1) if 2 <= i+j <= 6}

pairs = [((a,b),(4-a,4-b)) for a,b in product(range(5), repeat=2) if a+b>4]
assert len(pairs)==10
regions=[D(*p)|D(*q) for p,q in pairs]
counts=Counter(); minima=[]
for mask in range(1,1<<len(pairs)):
    ids=[i for i in range(len(pairs)) if mask>>i&1]
    rank=len(set().union(*(regions[i] for i in ids)))
    counts[rank]+=1
    if rank==9: minima.append(tuple(pairs[i] for i in ids))
assert min(counts)==9 and len(minima)==4
assert all(len(p)==1 for p in minima)
assert {p[0][0] for p in minima}=={(1,4),(2,3),(3,2),(4,1)}
assert sum(counts.values())==1023
print('Rank histogram:',dict(sorted(counts.items())))
print('Rank-nine supports:',minima)

# Geometry: tangent image of f_3^2+g_2^3, and varying hyperplane.
def monomials(n,d):
    return [p for p in product(range(d+1),repeat=n) if sum(p)==d]
def add(a,b): return tuple(x+y for x,y in zip(a,b))
blocks=[{add((0,3,0),m) for m in monomials(3,3)},
        {add((4,0,0),m) for m in monomials(3,2)},
        {add((0,0,5),m) for m in monomials(3,1)}]
assert [len(b) for b in blocks]==[10,6,3]
assert len(set.union(*blocks))==19
assert len(monomials(3,6))==28
print('Geometric tangent codimension:',28-19)

# Quadratic obstruction for the pair (a,b)=(4,1),(0,3).
# Variable order x0,x1,x2,x3,V,v.
B=[(0,0,i,4-i,0,0) for i in range(5)]
P_hi=[add((0,3,0,0,4,1),b) for b in B]
P_lo=[add((4,1,0,0,0,3),b) for b in B]
Q=(2,2,2,0,0,0); H=(0,3,0,0,0,3)
assert sum(Q)==sum(H)==6
assert all(max(add(p,Q))>=5 for p in P_hi+P_lo)
assert all(max(add(p,H))>=5 for p in P_hi+P_lo)
HQ2=add(H,add(Q,Q)); assert HQ2==(4,7,4,0,0,3)
red=add(HQ2,(0,-6,0,0,0,0))
assert red==(4,1,4,0,0,3)
socle=(4,)*6
assert sum(add(p,red)==socle for p in P_hi)==1
assert sum(add(p,red)==socle for p in P_lo)==0
print('Quadratic obstruction monomials: verified; nonzero reduction factor 2/(3*6)=1/9.')
print('All combinatorial checks passed.')
