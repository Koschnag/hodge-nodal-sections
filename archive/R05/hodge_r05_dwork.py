"""Exact checks supporting R05. Python 3 standard library only.
No numerical periods or assertion of a counterexample.
"""
from fractions import Fraction as Q
from math import factorial, prod
from itertools import product

def poch(a,n):
    return prod((a+i for i in range(n)), start=Q(1))

def a(j,n):
    p=Q(j+1,6)
    return prod((poch(p,n)/poch(p+Q(i,6),n) for i in range(1,6)),start=Q(1))

def reduce_monomial(k):
    # Normalized F0=sum x_i^6; monomial M^k, pole k+1.
    es=[k]*6; pole=k+1; coeff=Q(6)**k
    while max(es)>=5:
        i=next(i for i,e in enumerate(es) if e>=5)
        if es[i]==5:return None,Q(0)
        coeff*=Q(es[i]-5,6*(pole-1));es[i]-=6;pole-=1
    assert len(set(es))==1 and pole==es[0]+1
    return es[0],coeff

for j in range(5):
    for n in range(9):
        k=j+6*n
        jj,c=reduce_monomial(k)
        assert jj==j and c/Q(6)**j==a(j,n)
        if n:
            assert prod(range(k-4,k+1))*a(j,n)==(k-5)**5*a(j,n-1)
for n in range(9):
    assert reduce_monomial(5+6*n)[1]==0
print('45 exact residue/Picard-Fuchs recurrence checks, 9 zero character checks: passed')
# Wronskian bound for |psi|<=1/2, rho=|psi|^6<=1/64.
rho=Q(1,64); eps=rho/(1-rho); deriv=rho/(1-rho)**2
err=2*eps+eps**2+12*(1+eps)*deriv
assert err<1
print('uniform relative Wronskian error bound:',err,'< 1')
# Fermat invariant graded dimensions, and full rank of multiplication by M^2 R_6 -> R_18.
count={k:0 for k in range(5)}; full6=0; rk=0;full18=0
for e in product(range(5), repeat=6):
    if len(set(e))==1:count[e[0]]+=1
    if sum(e)==6:
        full6+=1
        if max(e)<=2:rk+=1
    if sum(e)==18:full18+=1
assert list(count.values())==[1]*5 and full6==full18==426 and rk==141
print('invariant graded dimensions:',list(count.values()))
print('full deformation dimension:',full6,'multiplication rank at Fermat:',rk)
# Complete rational G-character decomposition; e+1 is the residue character.
# On ker(product) exponents differing by common shift give the same character.
from collections import Counter, defaultdict
blocks=defaultdict(Counter)
for e in product(range(5),repeat=6):
    if sum(e)%6:continue
    c=tuple((a-e[0])%6 for a in e)
    c=min(c,tuple(-a%6 for a in c)) # Gal(Q(zeta6)/Q) orbits
    blocks[c][sum(e)//6]+=1
stats=Counter(tuple(c[i] for i in range(5)) for c in blocks.values())
expected={(1,1,1,1,1):1,(0,0,2,0,0):180,(0,0,4,0,0):180,(0,0,6,0,0):15,(0,1,2,1,0):135,(0,2,2,2,0):135,(0,2,4,2,0):10}
assert stats==expected
pure=sum(sum(p)*c for p,c in stats.items() if p[1]==p[3]==0)
assert pure==1170
assert sum(sum(p)*c for p,c in stats.items())==2605
print('rational character blocks:',sorted(stats.items()))
print('pure (2,2) rank:',pure)
# self-inverse level-2 character; exact Higgs multiplication at psi=0
char=(0,0,0,0,3,3)
allowed=[e for e in product(range(5),repeat=6) if tuple((a-e[0])%6 for a in e)==char]
assert sorted(allowed)==[(0,0,0,0,3,3),(1,1,1,1,4,4),(3,3,3,3,0,0),(4,4,4,4,1,1)]
A=(1,1,1,1,4,4); B=(3,3,3,3,0,0)
assert tuple(4-e for e in A)==B
assert max(e+1 for e in A)==5 and tuple(e+1 for e in B)==(4,4,4,4,1,1)
print('order-two block: h=(0,1,2,1,0), multiplication M: A->0, B->nonzero')
# Exact check of the rank-four block's period recurrence using direct reduction.
def reduce_block(k):
    es=[k]*4+[k+3]*2; pole=k+2; coeff=Q(k+1)*Q(6)**k
    while max(es)>=5:
        i=next(i for i,e in enumerate(es) if e>=5)
        if es[i]==5:return None,Q(0)
        coeff*=Q(es[i]-5,6*(pole-1));es[i]-=6;pole-=1
    return tuple(es),coeff
for j in [0,1,3,4]:
    for n in range(1,9):
        k=j+6*n
        e,c=reduce_block(k);e0,c0=reduce_block(k-6)
        assert e==e0 and c*k*(k-1)*(k-3)*(k-4)==c0*(k-5)**3*(k-2)
for j in [2,5]:
    for n in range(9):assert reduce_block(j+6*n)[1]==0
print('rank-four period recurrence: 32 exact checks; 18 zero character checks passed')
