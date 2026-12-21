"""R08 exact character calculations, Python standard library only.
Geometric support and algebraicity are proved in the accompanying report.
"""
from itertools import product, combinations
from collections import defaultdict, Counter
from math import prod
M=6
Z=range(M); POS=range(1,M)
pairs=list(combinations(range(6),2))
w=(2,1,1,1,1)
def canon(a,weights):
    return min(tuple((x+k*y)%M for x,y in zip(a,weights)) for k in Z)
def restrict(a,i,j):
    return ((a[i]+a[j])%M, *(a[k] for k in range(6) if k not in (i,j)))
def valid(n):
    return (a for a in product(POS,repeat=n) if sum(a)%M==0)
# Method 1: quotient by the annihilator of the diagonal subgroup.
Kchars={canon(a,w) for a in product(Z,repeat=5) if sum(a)%M==0}
Ksmooth={canon(a,w) for a in valid(5)}
missing=Kchars-Ksmooth
assert len(Kchars)==216 and len(Ksmooth)==204 and len(missing)==12
assert (0,)*5 not in missing
assert {canon(tuple(-x for x in a),w) for a in missing}==missing
D=defaultdict(list)
for a in valid(6): D[canon(a,(1,)*6)].append(a)
pure={a for a,L in D.items() if all(sum(b)==18 for b in L)}
good={a:{(i,j) for i,j in pairs if canon(restrict(a,i,j),w) in missing} for a in D}
covered={a for a in D if good[a]}
assert covered <= pure
assert len(D)==1296 and sum(map(len,D.values()))==2605
assert (len(pure),sum(len(D[a]) for a in pure))==(750,1170)
assert (len(covered),sum(len(D[a]) for a in covered))==(540,720)
assert Counter(len(D[a]) for a in covered)=={1:360,2:180}
assert Counter(len(D[a]) for a in pure-covered)=={2:180,3:30}
assert all(sum(len(D[a]) for a in covered if p in good[a])==120 for p in pairs)
a=(1,2,3,3,4,5)
for b in (a,tuple(-x%6 for x in a)):
    assert good[canon(b,(1,)*6)]=={(2,3)}
# Method 2: evaluate characters on actual independent generators in gauge s=1.
# Group K: (x,y,z,-2x-y-z,0); group G: (x,y,z,t,-x-y-z-t,0).
def ksig(b): return tuple((b[k]-(2 if k==0 else 1)*b[3])%M for k in range(3))
def gsig(a): return tuple((a[k]-a[4])%M for k in range(4))
f={ksig(a) for a in valid(5)}
miss2=set(product(Z,repeat=3))-f
assert len(miss2)==12
assert {ksig(a) for a in missing}==miss2
D2=defaultdict(list)
for b in valid(6):D2[gsig(b)].append(b)
assert len(D2)==len(D)
for L in D2.values():
    b=L[0]; a=canon(b,(1,)*6)
    assert sorted(L)==sorted(D[a])
    assert {p for p in pairs if ksig(restrict(b,*p)) in miss2}==good[a]
# Degree-seven evaluation on the affine node torsor (independent of residue theory).
# Four exponents m have sum <=7. Volume dt du dv dw adds (1,1,1,1).
E=set()
for m in product(range(8),repeat=4):
    if sum(m)<=7:E.add(ksig((*m,0)))
assert len(E)==204
assert {tuple((x+y)%6 for x,y in zip(r,ksig((1,1,1,1,0)))) for r in set(product(Z,repeat=3))-E}==miss2
# Count by unordered multiplicity pattern up to common shift.
def pattern(a): return min(tuple(sorted((x+k)%M for x in a)) for k in Z)
print('K characters / smooth support / defect support:',len(Kchars),len(Ksmooth),len(missing))
print('Missing K signatures:',sorted(miss2))
print('Pure G characters / total dimension:',len(pure),sum(len(D[a]) for a in pure))
print('Covered G characters / total dimension:',len(covered),sum(len(D[a]) for a in covered))
print('Covered patterns:',sorted(Counter(pattern(a) for a in covered).items()))
print('Remaining pure patterns:',sorted(Counter(pattern(a) for a in pure-covered).items()))
print('One pencil: 120 primitive dimensions; target pair:',good[canon((1,2,3,3,4,5),(1,)*6)])
print('All exact tests passed.')
