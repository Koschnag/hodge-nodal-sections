import numpy as np
import random
from hashlib import sha256
p = 17
N = 600
base = [9,2,2,1,12,3,15,6]

def series(k):
    z=np.zeros(N,dtype=np.int64); z[0]=k; return z

def mul(q,r,n): return np.convolve(q[:n],r[:n])[:n]%p

def forms(params,s):
    a,e,d,c,g,f,i,h=params
    one=np.zeros_like(a); one[0]=1
    return [a+(s+s*s)*one, a+(-s+s*s)*one,e+d*s+c*s*s,e-d*s+c*s*s,g+f*s*s,i+h*s*s]

def evaluate(params,s,n):
    qs=forms(params,s)
    terms=[]; prod=[1]
    for q in qs:
        q2=mul(q,q,n); q3=mul(q,q2,n); terms.append(mul(q3,q3,n)); prod=mul(prod,q,n)
    return (sum(terms)-10*prod)%p

def solve(mat, rhs):
    M=np.concatenate([mat,rhs],axis=1).copy()%p
    for j in range(len(mat)):
        i=next(i for i in range(j,len(mat)) if M[i,j]); M[[i,j]]=M[[j,i]]; M[j]=M[j]*pow(int(M[j,j]),-1,p)%p
        for i in range(len(mat)):
            if i!=j:M[i]=(M[i]-M[i,j]*M[j])%p
    return M[:,len(mat):]

def jacobian(s):
    a,e,d,c,g,f,i,h=base
    q=[a+s+s*s,a-s+s*s,e+d*s+c*s*s,e-d*s+c*s*s,g+f*s*s,i+h*s*s]
    z=[(6*x**5-10*int(np.prod([y%p for k,y in enumerate(q) if k!=j])))%p for j,x in enumerate(q)]
    return [(z[2]+z[3])%p,(s*(z[2]-z[3]))%p,(s*s*(z[2]+z[3]))%p,z[4],s*s*z[4]%p,z[5],s*s*z[5]%p]

Jinv=solve(np.array([jacobian(s) for s in range(7)]),np.eye(7,dtype=np.int64))
params=[series(k) for k in base];params[0][1]=1
for j in range(1,N):
    rhs=np.array([evaluate(params,s,j+1)[j] for s in range(7)])
    x=-Jinv@rhs%p
    for q,u in zip(params[1:],x):q[j]=u
assert all(not any(evaluate(params,s,N)) for s in range(17))
a,e,d,c,g,f,i,h=params;one=series(1)
A=[a,e,g,i];C=[one,c,f,h];U=[one,d]
rng=random.Random(20261207)
formspec=[];rows=[]
for j in range(160):
    l=[rng.randrange(p) for _ in range(4 if j<70 else 2)];m=[rng.randrange(p) for _ in range(4)]
    def dot(l,v):return sum(u*w for u,w in zip(l,v))%p
    if j<70:
        b=(mul(dot(l,A),dot(m,C),N)-mul(dot(m,A),dot(l,C),N))%p;val=mul(b,b,N)
    else:
        u=dot(l,U);val=mul(mul(u,u,N),mul(dot(m,A),dot(m,C),N),N)
    rows.append(val);formspec.append((l,m))

degreeone=rows
picks=list(range(20))+list(range(70,99))+[100]
rows=[mul(degreeone[i],degreeone[j],N) for i in picks for j in picks if i<=j]
pivots=[];pivcols=[];basis=[]
for i,r in enumerate(rows):
    if len(basis)==N:break
    v=r.copy()%p
    for b,col in zip(basis,pivcols):v=(v-v[col]*b)%p
    if not any(v):continue
    j=next(j for j in range(N) if v[j]);v=v*pow(int(v[j]),-1,p)%p
    basis.append(v);pivcols.append(j);pivots.append(i)
M=np.array(rows)[pivots,:][:,pivcols]%p
print('rank',len(pivots),'last row',pivots[-1], 'largest col',max(pivcols),'index hashes',sha256(bytes().join(int(v).to_bytes(2,'little') for v in pivots)).hexdigest(),sha256(bytes().join(int(v).to_bytes(2,'little') for v in pivcols)).hexdigest())
print('selected square matrix hash',sha256(bytes(M.flatten().tolist())).hexdigest())
M=M.copy();det=1
for j in range(len(M)):
    i=next(i for i in range(j,len(M)) if M[i,j]);
    if i!=j:M[[i,j]]=M[[j,i]];det=-det
    piv=int(M[j,j]);det=det*piv%p
    for i in range(j+1,len(M)):M[i]=(M[i]-M[i,j]*pow(piv,-1,p)*M[j])%p
print('det',det%p)
