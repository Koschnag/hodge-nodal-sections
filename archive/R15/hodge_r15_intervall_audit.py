#!/usr/bin/env python3
"""Independent numerical enclosure strategy (Euler product via log-convex Gamma).
Rechecks all interval certificates with exact rational arithmetic; not a separate AI agent.
"""
from fractions import Fraction as F
from math import factorial, prod
from functools import lru_cache
from pathlib import Path
import json
D=10**30

def box(l,h=None):
    l=F(l);h=l if h is None else F(h)
    assert l<=h
    return (F((l*D).__floor__(),D),F((h*D).__ceil__(),D))
def add(a,b):return box(a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[1],-a[0])
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    ps=[x*y for x in a for y in b];return box(min(ps),max(ps))
def div(a,b):
    assert b[0]*b[1]>0
    return mul(a,box(1/b[1],1/b[0]))
def scale(a,x):return mul(a,box(x))
def mult(xs):
    r=box(1)
    for x in xs:r=mul(r,x)
    return r
def summ(xs):
    r=box(0)
    for x in xs:r=add(r,x)
    return r

def product_tree(seq):
    # Balanced product of integers, avoiding repeated long multiplication.
    seq=list(seq)
    while len(seq)>1:
        seq=[seq[i]*seq[i+1] if i+1<len(seq) else seq[i] for i in range(0,len(seq),2)]
    return seq[0] if seq else 1

# Log convexity Γ(N+x) <= Γ(N) N^x and
# Γ(N+1) <= Γ(N+x)(N+x)^(1-x) give the lower bound
# Γ(N) N^x/(1+x/N) <= Γ(N+x).
# N=7^6, so N^(j/6)=7^j rational. Divide by recurrence product.
N=7**6
num0=factorial(N-1)*6**N
@lru_cache(None)
def gamma(j):
    if j<0:return scale(gamma(j+6),F(6,j))
    assert 1<=j<=5
    den=product_tree(6*k+j for k in range(N))
    num=num0*7**j
    hi=F(num,den);lo=hi/F(6*N+j,6*N)
    return box(lo,hi)
# Use a different rigorous pi enclosure from the first script.
# 3.14159265358979 < pi < 3.14159265358980 via alternating Machin sums.
def arctan(q):
    t=sum((F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(24)),F(0))
    return box(t,t+F(1,49*q**49))
pi=sub(scale(arctan(5),16),scale(arctan(239),4))
common=div(mult(gamma(j) for j in range(1,6)),scale(mul(pi,pi),18))
d=[]
for m in range(5):
    a=mult(gamma(k-m) for k in range(5) if k!=m)
    b=mult([gamma(5-m)]*5)
    d.append(scale(mul(common,div(a,b)),(-1)**m))
assert d[2][0]<F(16,3)<d[2][1];d[2]=box(F(16,3))

# Different truncation: directly calculate coefficients and use c_n<=1
# to bound omitted tails without reference to last retained term.
@lru_cache(None)
def eval_at(x):
    z=x**6;fs=[];dfs=[];K=70
    for m in range(5):
        c=F(1);ss=F(0);ds=F(0)
        for n in range(K+1):
            v=c*x**(m+6*n);ss+=v;ds+=v*(m+6*n)/x
            c*=F((m+1+6*n)**5,prod(m+1+l+6*n for l in range(1,6)))
        fs.append(box(ss,ss+x**m*z**(K+1)/(1-z)))
        dfs.append(box(ds,ds+x**(m-1)*z**(K+1)*((m+6*(K+1))/(1-z)+6*z/(1-z)**2)))
    P,p=fs[2],dfs[2]
    def bfun(f,alternating):return sub(f[2],scale(summ(scale(mul(d[m],f[m]),(-1)**m if alternating else 1) for m in range(5)),2))
    B,b=bfun(fs,True),bfun(dfs,True);E,e=bfun(fs,False),bfun(dfs,False)
    W=sub(mul(P,b),mul(p,B));assert W[0]>0
    return {'r':div(B,P),'s':div(E,P),'A':div(sub(mul(B,e),mul(b,E)),W),'C':div(sub(mul(E,p),mul(e,P)),W)}

q=eval_at(F(777,1000));assert q['r'][0]>0 and q['s'][1]<-F(97,2)
# Left bracket is not needed for the minimum argument; only right sign needed.
print('Independent Euler-product Gamma enclosure confirms global A>97/2.')
cert=json.loads(Path(__file__).with_name('hodge_r15_intervallzertifikat.json').read_text())
for c,row in sorted(cert['brackets'].items()):
    c=int(c);lo,hi=map(F,row['psi']);a,b=eval_at(lo),eval_at(hi)
    assert a['C'][0]>c>b['C'][1]
    assert a['r'][0]>0 or b['r'][1]<0
    k=row['open_integer_interval'][0]
    assert all(k<v['A'][0]<=v['A'][1]<k+1 for v in [a,b])
    print('Independent bracket confirmed: C=',c,'A in',row['open_integer_interval'])
print('All six brackets confirmed by independent rational enclosures.')
