"""Exact rank checks for a split sextic fourfold at the Fermat point.
Requires Python 3 and sympy. Does not verify the geometric Hodge-theoretic steps.
"""
from itertools import product
from collections import Counter
from sympy import Matrix

def basis(n, d):
    return [a for a in product(range(5), repeat=n) if sum(a) == d]

R = {d: basis(4, d) for d in range(17)}
assert len(R[6]) == 68
h = [len(basis(6, d)) for d in (0, 6, 12, 18, 24)]
inv = [sum((a[-2]+a[-1]+2) % 6 == 0 for a in basis(6,d))
       for d in (0, 6, 12, 18, 24)]
assert h == [1,426,1751,426,1] and inv == [0,50,425,50,0]
print('Primitive Hodge numbers:', h, 'invariants:', inv)
for s in range(9):
    ranks = Counter(sum(all(x+y <= 4 for x,y in zip(a,b)) for b in R[6])
                    for a in R[12-s])
    print('s=',s,'min=',min(ranks),'max=',max(ranks))

# P_ab = x0^(4-a) x1^(4-b) (sum_{i=0}^4 x2^i x3^(4-i)).
def multiplication_block(a,b):
    support = {(4-a,4-b,i,4-i) for i in range(5)}
    rows = R[18-a-b]
    return Matrix([[int(tuple(x-y for x,y in zip(r,c)) in support)
                    for c in R[6]] for r in rows])
A = multiplication_block(3,2)
B = multiplication_block(1,2)
assert A.rank() == 9 and B.rank() == 3
assert A.col_join(B).rank() == 9
print('Projected plane block ranks:', A.rank(),B.rank(), 'stacked:', A.col_join(B).rank())
