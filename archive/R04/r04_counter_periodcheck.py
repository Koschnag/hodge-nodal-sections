"""Independent exact Griffiths reduction, through third order, at the central fibre."""
from functools import lru_cache
from fractions import Fraction as Q
import json
import r04_counter_fermatscroll_Q as m

@lru_cache(None)
def iper(e,k):
    # Overall nonzero normalization of the middle pairing is immaterial.
    assert sum(e)==4*k-6
    for i,a in enumerate(e):
        if a>=3:
            if a==3: return Q(0)
            f=list(e); f[i]-=4
            s=-1 if i%2==0 else 1
            return Q(a-3,4*s*(k-1))*iper(tuple(f),k-1)
    if k!=3: return Q(0)
    return m.P.get(tuple(2-a for a in e),Q(0))

B2=m.monomials(2)
def periods(P,k):
    return [sum((c*iper(m.addex(e,b),k) for e,c in P.items()),Q(0)) for b in B2]

A=[[-2*iper(m.addex(b,e),3) for e in m.B4] for b in B2]
_,cols=m.rref(A)
_,rows=m.rref(list(map(list,zip(*A))))
assert len(cols)==len(rows)==15
C=[[A[i][j] for j in cols] for i in rows]
aug=[r+[Q(i==j) for j in range(15)] for i,r in enumerate(C)]
red,_=m.rref(aug)
inv=[r[15:] for r in red]

def lift(v):
    x=[sum((c*v[j] for c,j in zip(r,rows)),Q(0)) for r in inv]
    return {m.B4[j]:c for j,c in zip(cols,x) if c}

def image(P):
    v=periods(P,3)
    return [-2*c for c in v]

def residual(v):
    w=image(lift(v))
    return [c-d for c,d in zip(v,w)]

def second_correction(G):
    b=[3*c for c in periods(m.mul(G,G),4)]
    assert not any(residual(b)), ('nonzero quadratic',G,b)
    return lift([-c for c in b])

def cubic(G):
    K=second_correction(G)
    p=periods(m.mul(G,K),4)
    q=periods(m.mul(m.mul(G,G),G),5)
    c=[6*x-4*y for x,y in zip(p,q)]
    return residual(c),K

if __name__=='__main__':
    nonzero=[]
    for i,G in enumerate(m.kernel):
        value,K=cubic(G)
        if any(value):
            nonzero.append({'index':i,'G':[[list(e),str(c)] for e,c in G.items()],
                            'K':[[list(e),str(c)] for e,c in K.items()],
                            'cubic_residual':[str(c) for c in value]})
    print(json.dumps({'field':'Q','rank_linear':len(cols),
        'kernels_tested':len(m.kernel),'nonzero_pure_cubic':nonzero},indent=2))
