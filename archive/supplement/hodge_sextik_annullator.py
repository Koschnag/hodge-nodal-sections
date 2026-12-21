"""Exact combinatorial checks of the restricted annihilator at the Fermat sextic.
No external libraries. The Hodge-theoretic support symmetry and cycle-class
formula are mathematical inputs, not verified by this script.
"""
from itertools import product
from collections import defaultdict
E=list(product(range(5),repeat=4))
bydeg={d:[e for e in E if sum(e)==d] for d in range(17)}
unit=[tuple(int(i==j) for i in range(4)) for j in range(4)]
def add(a,b):
    z=tuple(x+y for x,y in zip(a,b))
    return z if max(z)<=4 else None
def shift(e,i,k):
    return add(e,tuple(k*x for x in unit[i]))
# A spanning set for I_6, I=(x2-x3,x0^4,x1^3) in the truncated ring.
Q=[]
for m in bydeg[5]:
    a,b=shift(m,2,1),shift(m,3,1)
    q={a:1,b:-1}; q.pop(None,None)
    if q: Q.append(q)
for i,k in [(0,4),(1,3)]:
    Q += [{a:1} for m in bydeg[6-k] if (a:=shift(m,i,k)) is not None]
# All matrix equations have one or two terms: variable =0 or variable=variable.
# Union-find gives the exact kernel, including its monomial support.
def kernel(deg,qs):
    mons=bydeg[deg]; parent={m:m for m in mons}; parent[None]=None
    def root(a):
        while a!=parent[a]:
            parent[a]=parent[parent[a]]; a=parent[a]
        return a
    def join(a,b):
        a,b=root(a),root(b)
        if a!=b: parent[a]=b
    for q in qs:
        rows=defaultdict(list)
        for m in mons:
            for k,c in q.items():
                if (a:=add(m,k)) is not None: rows[a].append((m,c))
        for row in rows.values():
            if len(row)==1: join(row[0][0],None)
            else:
                assert len(row)==2 and row[0][1]==-row[1][1]
                join(row[0][0],row[1][0])
    groups=defaultdict(set)
    for m in mons:
        if root(m)!=root(None): groups[root(m)].add(m)
    return list(groups.values())
ks={s:kernel(12-s,Q) for s in range(9)}
print('s : dimension of common kernel before rationality')
for s,k in ks.items(): print(s,len(k))
assert [len(ks[s]) for s in range(9)]==[35,52,9,6,3,1,0,0,0]
# A rational Hodge class has support stable under character inversion.
star=lambda e:tuple(4-i for i in e)
assert len(ks[5])==1
hi=ks[5][0]
assert hi=={(1,2,j,4-j) for j in range(5)}
lo={star(e) for e in hi}
assert lo in ks[3]
# For s=3 and s=5, support pairing leaves one line in each A-block.
# For s=0,1,2, its opposite s=8,7,6 has zero kernel.
T={s:set().union(*ks[s]) for s in range(9)}
assert all(not (T[s] & {star(e) for e in T[8-s]}) for s in [0,1,2,6,7,8])
assert T[3]&{star(e) for e in T[5]}==lo
assert T[5]&{star(e) for e in T[3]}==hi
# Four binary monomials for each of degrees 3 and 5.
assert sum(sum(1 for a,b in product(range(5),repeat=2) if a+b==s) for s in (3,5))==8
# Quotient by I has basis x0^i x1^j x2^k, i<4,j<3,k<5.
assert len(bydeg[6])==68
assert sum(i+j+k==6 for i,j,k in product(range(4),range(3),range(5)))==9
print('Restricted tangent dimension: 59; codimension: 9.')
print('All exact checks passed.')
