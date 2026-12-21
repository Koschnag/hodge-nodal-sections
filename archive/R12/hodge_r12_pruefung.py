"""R12: exact identities and character counts, no numerical period test."""
from itertools import product, permutations
from collections import Counter
from math import factorial
import sympy as s
x=s.symbols('x0:6'); t=s.symbols('t', nonzero=True)
A=s.prod(x[:3]); B=s.prod(x[3:]); M=A*B
P=[]; Q=[]
for triple in (x[:3],x[3:]):
    u,v,w=[y**2 for y in triple]
    P.append(u+v+w)
    Q.append(u*u+v*v+w*w-u*v-u*w-v*w)
F=sum(y**6 for y in x)-3*(t+1/t)*M
p3=A-t*B; q3=3*(A-B/t)
assert s.expand(F-P[0]*Q[0]-P[1]*Q[1]-p3*q3)==0
D=[]
for i in range(2):
    y=x[3*i:3*i+3]; a=s.prod(y)
    d=s.Matrix([[s.diff(f,z) for z in y] for f in (P[i],Q[i],a)]).det()
    v=s.prod(y[j]**2-y[k]**2 for j,k in ((0,1),(0,2),(1,2)))
    assert s.expand(d+12*v)==0
    D.append(d)
# Verify the full determinant independently at t=i (Fermat), with the exact field Q(i).
J=s.Matrix([[s.diff(f,z) for z in x] for f in (P[0],Q[0],P[1],Q[1],p3.subs(t,s.I),q3.subs(t,s.I))])
# The block determinant expansion has only 72 potentially nonzero permutation terms.
full=s.expand(sum((-1)**sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))*s.prod(J[i,p[i]] for i in range(6)) for p in permutations(range(6))))
assert s.expand(full-6*s.I*D[0]*D[1])==0 or s.expand(full+6*s.I*D[0]*D[1])==0
pol=s.Poly(full,*x); terms=dict(pol.terms())
expected=set(product(permutations((0,2,4)),repeat=2))
assert set(terms)=={a+b for a,b in expected}
assert len(terms)==36 and set(terms.values())=={864*s.I,-864*s.I}
# Every coordinate exponent is <=4, so the Fermat Jacobian quotient preserves every term.
all_support={tuple(e[i] for i in p) for e in terms for p in permutations(range(6))}
assert all_support==set(permutations((0,0,2,2,4,4))) and len(all_support)==90
# Enumerate all Fermat lifts of the relevant G characters, using a=e+1.
def key(a): return min(tuple((v+k)%6 for v in a) for k in range(6))
def pattern(a): return min(tuple(sorted((v+k)%6 for v in a)) for k in range(6))
keys={key(tuple(v+1 for v in e)) for e in all_support}
assert len(keys)==30
lifts=Counter(); hodge=Counter(); all_pure={}
for a in product(range(1,6),repeat=6):
    if sum(a)%6: continue
    k=key(a); all_pure.setdefault(k,set()).add(sum(a)//6)
    if k in keys:
        lifts[k]+=1; hodge[sum(a)//6]+=1
assert set(lifts.values())=={3} and hodge=={3:90}
assert {pattern(k) for k in keys}=={(0,0,2,2,4,4)}
pure=Counter(); ranks=Counter()
for k,v in all_pure.items():
    if v!={3}: continue
    p=pattern(k); pure[p]+=1
    ranks[p]+=sum(all(1<=((a+j)%6)<=5 for a in k) for j in range(6))
assert sum(ranks.values())==1170
assert ranks[(0,0,2,2,4,4)]==90
assert ranks[(0,0,1,3,3,5)]==360
print('Polynomial identity: exact, all t != 0')
print('Jacobian determinant at t=i:',len(terms),'nonzero terms, coefficients +/-864i')
print('Full permutation support:',len(all_support),'distinct monomials')
print('G characters:',len(keys),'ranks:',dict(Counter(lifts.values())))
print('Hodge types by sum(a)/6:',dict(hodge))
print('All pure patterns:')
for p in sorted(pure): print(''.join(map(str,p)),pure[p],ranks[p])
print('PASS')
# Independent intersection-theoretic scalar check (normal bundle sequence).
h=s.symbols('h')
c=s.series((1+2*h)**2*(1+3*h)/(1+6*h),h,0,3).removeO().expand()
assert c==1+h+10*h*h
assert 12*c.coeff(h,2)==120
assert 120-2*2*12+4*6==96
print('Self-intersection Z^2=120; ([Z]-2h^2)^2=96')
