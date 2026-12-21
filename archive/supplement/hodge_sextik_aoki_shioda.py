"""Exact checks for the split sextic Aoki-Shioda example (requires SymPy)."""
from itertools import product
from collections import Counter, defaultdict
import sympy as sp

Q = [q for q in product(range(5), repeat=4) if sum(q)==6]
assert len(Q)==68

def dec(e):
    n=Counter(e)
    return min(n[0],n[4])+min(n[1],n[3])+n[2]//2

def D(e):
    return {q for q in Q if all(a+b<=4 for a,b in zip(e,q))}

def star(e): return tuple(4-x for x in e)

E=[e for e in product(range(5),repeat=6) if sum(e)==12]
assert Counter(map(dec,E))=={3:1001,1:720,0:30}
R=defaultdict(Counter)
for e in E:
    if sum(e[4:])>4:
        R[dec(e)][len(D(e[:4])|D(star(e[:4])))]+=1
assert {k:(sum(v.values()),min(v)) for k,v in R.items()}=={3:(348,9),1:(300,9),0:(15,14)}
print('Single character pairs:',dict(R))
# Pure indecomposable blocks: arbitrary leading and trailing exponents.
for a,b in product(range(5),repeat=2):
    if a+b<=4: continue
    es=[e[:4] for e in E if e[4:]==(a,b) and dec(e)==0]
    if es:
        m=min(len(D(e)|D(star(f))) for e in es for f in es)
        assert m>=14
        print('Indecomposable block', (a,b), 'uniform lower bound',m)

x,y,z,w,V,v,c=sp.symbols('x y z w V v c')
q=x**2-c*V*v
q2=x**4+c*x**2*V*v+c**2*V**2*v**2
f=V**3+v**3+sp.I*y**3
f2=V**3+v**3-sp.I*y**3
B=sum(z**j*w**(4-j) for j in range(5))
F=x**6+y**6+z**6-w**6+V**6+v**6
assert sp.rem(sp.expand(q*q2+f*f2+(z-w)*sum(z**j*w**(5-j) for j in range(6))-F),c**3-2,c)==0
P=sp.expand(sp.Matrix([q,q2,f,f2]).jacobian([x,y,V,v]).det())
expected=108*sp.I*c*x*y**2*(x**2+c*V*v)*(V**3-v**3)
assert sp.expand(P-expected)==0
print('Aoki-Shioda determinant:',sp.factor(P))
# Distinct (V,v) blocks have nonzero scalar coefficients, removable for rank.
blocks=[(1,2,4,1),(1,2,1,4),(3,2,3,0),(3,2,0,3)]
rows=[]
for i,j,a,b in blocks:
    terms=[(i,j,k,4-k) for k in range(5)]
    assert all(dec(t+(a,b))==1 for t in terms)
    targets={}
    for col,d in enumerate(Q):
        for t in terms:
            u=tuple(s+r for s,r in zip(t,d))
            if max(u)<=4:
                targets.setdefault(u,[0]*len(Q))[col]+=1
    rows.extend(targets.values())
assert sp.Matrix(rows).rank()==9
assert sum(1 for i,j,k in product(range(4),range(3),range(5)) if i+j+k==6)==9
# Incidence space tangent rank for ternary restriction.
mon=lambda d:[e for e in product(range(d+1),repeat=3) if sum(e)==d]
def shift(es,v):return {tuple(a+b for a,b in zip(e,v)) for e in es}
sets=[shift(mon(3),(0,3,0)),shift(mon(2),(4,0,0)),shift(mon(1),(0,0,5))]
assert list(map(len,sets))==[10,6,3]
assert len(set.union(*sets))==19
assert len(mon(6))==28
print('Aoki-Shioda tangent rank: 9; incidence restriction rank: 19/28; all checks passed.')
