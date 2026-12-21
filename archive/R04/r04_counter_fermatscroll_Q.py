"""Exact rational Maclean-form check for the four-plane scroll degeneration.

F = -x0^4+x1^4-x2^4+x3^4-x4^4+x5^4.
The four planes have pair slopes +++, -++, --+, ---.
Only this special central fibre is certified by this calculation.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json

ZERO=(0,)*6
def addex(a,b): return tuple(x+y for x,y in zip(a,b))
def clean(P): return {e:Q(c) for e,c in P.items() if c}
def add(P,R,scale=1):
    out=defaultdict(Q,P)
    for e,c in R.items(): out[e]+=scale*c
    return clean(out)
def mul(P,R):
    out=defaultdict(Q)
    for e,c in P.items():
        for f,d in R.items(): out[addex(e,f)]+=c*d
    return clean(out)
def deriv(P,i):
    out={}
    for e,c in P.items():
        if e[i]:
            f=list(e); f[i]-=1
            out[tuple(f)]=c*e[i]
    return clean(out)
def reduce(P): return {e:c for e,c in P.items() if max(e)<3}
def monomials(d): return [e for e in product(range(3),repeat=6) if sum(e)==d]

def plane(signs):
    # Omit the same nonzero factor (-4)^3 for all four planes.
    ans={ZERO:Q(1)}
    for i,c in enumerate(signs):
        f={}
        for k in range(3):
            e=[0]*6; e[2*i]=2-k; e[2*i+1]=k
            f[tuple(e)]=Q(c**(k+1))
        ans=mul(ans,f)
    return ans

P={}
for signs in [(1,1,1),(-1,1,1),(-1,-1,1),(-1,-1,-1)]:
    P=add(P,plane(signs))
# A common scalar has no effect on any rank or vanishing statement.
P={e:c/2 for e,c in P.items()}

def rref(M):
    M=[[Q(x) for x in r] for r in M]
    piv=[]; k=0
    for j in range(len(M[0])):
        i=next((i for i in range(k,len(M)) if M[i][j]),None)
        if i is None: continue
        M[k],M[i]=M[i],M[k]
        z=M[k][j]; M[k]=[x/z for x in M[k]]
        for i in range(len(M)):
            if i!=k and M[i][j]:
                z=M[i][j]; M[i]=[x-z*y for x,y in zip(M[i],M[k])]
        piv.append(j); k+=1
        if k==len(M): break
    return M,piv

B4=monomials(4); B10=monomials(10); I10={e:i for i,e in enumerate(B10)}
M=[[Q(0)]*len(B4) for _ in B10]
for j,e in enumerate(B4):
    for f,c in reduce(mul(P,{e:Q(1)})).items(): M[I10[f]][j]=c
R,pivs=rref(M)
kernel=[]
for j in range(len(B4)):
    if j in pivs: continue
    v={B4[j]:Q(1)}
    for i,k in enumerate(pivs):
        if R[i][j]: v[B4[k]]=-R[i][j]
    kernel.append(v)

IM,ipiv=rref(list(map(list,zip(*M))))
IM=IM[:len(ipiv)]
def quotient(R):
    v=[R.get(e,Q(0)) for e in B10]
    for row,j in zip(IM,ipiv):
        if v[j]:
            z=v[j]; v=[x-z*y for x,y in zip(v,row)]
    return {e:c for e,c in zip(B10,v) if c}

def divide_jacobian(R):
    S=[defaultdict(Q) for _ in range(6)]
    for e,c in R.items():
        i=next(i for i in range(6) if e[i]>=3)
        f=list(e); f[i]-=3
        derivative_coefficient=Q(-4 if i%2==0 else 4)
        S[i][tuple(f)]+=c/derivative_coefficient
    return [clean(s) for s in S]

def maclean(G,H=None):
    if H is None: H=G
    GP=mul(G,P); HP=mul(H,P)
    assert not reduce(GP) and not reduce(HP)
    QS,RS=divide_jacobian(GP),divide_jacobian(HP)
    out={}
    for i in range(6):
        out=add(out,mul(H,deriv(QS[i],i)))
        out=add(out,mul(RS[i],deriv(G,i)),scale=-1)
    return quotient(reduce(out))

if __name__=='__main__':
    assert len(pivs)==15 and len(kernel)==75
    tested=0; nonzero=[]
    for i,G in enumerate(kernel):
        for j in range(i+1):
            value=maclean(G,kernel[j]); tested+=1
            if value: nonzero.append((i,j,value))
    print(json.dumps({
        'field':'Q','F_coefficients':[-1,1,-1,1,-1,1],
        'plane_signs':[[1,1,1],[-1,1,1],[-1,-1,1],[-1,-1,-1]],
        'P_terms':[[list(e),str(c)] for e,c in P.items()],
        'R4_dim':len(B4),'R10_dim':len(B10),
        'rank_mult_P':len(pivs),'kernel_dim':len(kernel),
        'symmetric_basis_pairs_tested':tested,
        'nonzero_q_values':len(nonzero),
        'scope':'central smooth diagonal quartic and sum of four planes only; no transfer of vanishing',
    },indent=2))
    assert not nonzero
