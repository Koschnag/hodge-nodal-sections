"""Exact rank and second/third-order residue checks for a projected plane class.
Requires Python 3 and numpy. Geometry and period identifications are separate.
"""
from itertools import product, permutations, combinations
from collections import defaultdict, Counter
import numpy as np


def basis(d):
    return [e for e in product(range(5), repeat=4) if sum(e)==d]

Q=basis(6)
E=sorted(set(permutations((4,3,0,0))))
def D(e):
    return {q for q in Q if all(a+b<=4 for a,b in zip(e,q))}
S={e:D(e)|D(tuple(4-x for x in e)) for e in E}
assert all(len(s)==9 for s in S.values())
hist=Counter(len(S[e]|S[f]) for e,f in combinations(E,2))
assert hist=={14:18,17:12,18:36}
print('Union histogram:',dict(sorted(hist.items())))

# P has two last-pair characters. Their complementary target polynomials
# have support (3,2,i,4-i) and (1,2,i,4-i), all coefficients equal.
# We work with signs +++- on the four A variables, so x2=x3 is a plane factor.
rows=[]
for t in [(3,2),(1,2)]:
    for h in basis(sum(t)-2):
        row=tuple(int(h[0]+q[0]==t[0] and h[1]+q[1]==t[1]
                      and h[2]+q[2]+h[3]+q[3]==4) for q in Q)
        rows.append((t,h,row))
G=defaultdict(list)
for i,q in enumerate(Q):G[q[:2]].append(i)
active={Q[r.index(1)][:2] for t,h,r in rows if any(r)}
T=[]
for g,ids in G.items():
    if g in active:
        for i in ids[1:]:T.append({i:1,ids[0]:-1})
    else:
        for i in ids:T.append({i:1})
assert (len(Q),len(active),len(T),len(rows))==(68,9,59,24)
L=np.array([[v.get(i,0) for v in T] for i in range(len(Q))],dtype=np.int64)

# Scaled Griffiths reductions. A pole reduction in variable i contributes
# (reduced exponent+1) / (6*(pole order-1)*sign_i), iterated as needed.
# Raw order 2 denominator 18; raw order 3 denominator 432.
q=np.array(Q,dtype=np.int64)
u2=q[:,None,:]+q[None,:,:]
u3=u2[:,:,None,:]+q[None,None,:,:]
def raw(u,t,h,n):
    w=u+np.array(h); r=w%6; k=w//6
    ok=(r.max(axis=-1)<=4)&(k.sum(axis=-1)==n-1)&(r[...,0]==t[0])&(r[...,1]==t[1])&(r[...,2]+r[...,3]==4)
    factors=np.ones(ok.shape,dtype=np.int64)
    for i in range(4):
        for j in range(n-1):
            factors*=np.where(k[...,i]>j,(r[...,i]+1+6*j)*(-1 if i==3 else 1),1)
    return factors*ok

raw2=[raw(u2,t,h,2) for t,h,r in rows]
seen={}; obs=[]
for i,(t,h,r) in enumerate(rows):
    if not any(r):obs.append((i,None))
    elif r in seen:obs.append((i,seen[r]))
    else:seen[r]=i
assert len(obs)==15

def diff(a,i,j):return a[i] if j is None else a[i]-a[j]
for i,j in obs:assert not np.any(L.T@diff(raw2,i,j)@L)
print('Second order: all 15 cokernel quadrics vanish identically on the 59-dimensional tangent space.')

# For F+t*A+t^2*B/12, choose B with linear periods equal to raw2(A,A).
# Each distinct nonzero first-order row is the indicator of one disjoint group.
# This fixes a particular B(A); adding any tangent vector does not affect the
# third-order cokernel, by the already verified quadratic vanishing.
reps=[(r.index(1),L.T@raw2[i]@L) for r,i in seen.items()]
# sparse restriction of a 3-tensor: each tangent basis vector has <=2 terms.
ind=np.array([[next(iter(t)),list(t)[-1]] for t in T]); val=np.array([[1,-1 if len(t)==2 else 0] for t in T])
def restrict3(a):
    out=np.zeros((len(T),)*3,dtype=np.int64)
    for i,j,k in product(range(2),repeat=3):
        out+=a[ind[:,i,None,None],ind[None,:,j,None],ind[None,None,:,k]]*val[:,i,None,None]*val[None,:,j,None]*val[None,None,:,k]
    return out

for i,j in obs:
    t,h,_=rows[i]; C=raw(u3,t,h,3)
    if j is not None:
        t,h,_=rows[j]; C-=raw(u3,t,h,3)
    # scaled third-order cokernel: -raw3 + 3*raw2(A,B).
    # symmetrize using three cyclic permutations (raw2 is symmetric in B's inputs).
    M=diff(raw2,i,j); sym=-restrict3(C)
    for k,B in reps:
        v=L.T@M[:,k]
        U=v[:,None,None]*B[None,:,:]
        sym+=U+U.transpose(1,2,0)+U.transpose(2,0,1)
    assert not np.any(sym), (i,j,np.count_nonzero(sym))
print('Third order: all 15 corrected cokernel cubics vanish identically.')
print('All exact finite checks passed. No statement about order four or convergence.')
