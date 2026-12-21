#!/usr/bin/env python3
"""Exakte, reproduzierbare Algebra-Kontrollen; Python + SymPy. Keine Periodennumerik."""
from itertools import product, permutations, combinations_with_replacement
from collections import Counter, defaultdict
import json
from math import factorial
import sympy as s
T=s.Symbol('psi'); xs=s.symbols('x0:6'); M=s.prod(xs)

def comps(d,n):
    if n==1: yield (d,); return
    for k in range(d+1):
        for a in comps(d-k,n-1): yield (k,)+a

def ch(a): return tuple((i-a[-1])%6 for i in a[:-1])
def add(*aa): return tuple(map(sum,zip(*aa)))
def inv(a): return len({i%6 for i in a})==1

def exponent(a,b):
    c=add(a,b)
    if not inv(c): return None
    assert sum(c)==12 and c[0]%6<=2
    return 2-c[0]%6

# Basis in degree 6: independent from proof using Hilbert series and degree 5 generators.
A=[a for a in product(range(5),repeat=6) if sum(a)==6]; aset=set(A)
assert len(A)==426 and len({ch(a) for a in A})==426
patterns=Counter(); K=[]
for a in A:
    # algorithm 1: enumerate modular complements
    bs=[(r,tuple((r-i)%6 for i in a)) for r in range(3)]
    hits=[r for r,b in bs if b in aset]
    assert len(hits)<=1
    patterns[(tuple(sorted(a,reverse=True)),tuple(hits))]+=1
    if not hits: K.append(a)
assert set(K)==set(permutations((3,2,1,0,0,0))) and len(K)==120
counts=Counter()
for (p,hits),n in patterns.items():
    counts[hits[0] if hits else None]+=n
    expected=factorial(6)
    for k in Counter(p).values(): expected//=factorial(k)
    assert expected==n
assert counts=={0:45,1:120,2:141,None:120}

# algorithm 2: full polynomial monomial spaces, no assumption about stable monomials.
# Block by character, use exact polynomial minors to rule out parameter-dependent cancellations.
hilbert=[]; fermat_hilbert=[]; block_summaries=[]
for d in range(7):
    G=defaultdict(list); H=defaultdict(list)
    for a in comps(d,6): G[ch(a)].append(a)
    for b in comps(12-d,6): H[ch(b)].append(b)
    ranks=Counter(); rank0=0
    for c,aa in G.items():
        bb=H.get(tuple(-k%6 for k in c),[])
        if not bb: continue
        mat=s.Matrix([[0 if (k:=exponent(a,b)) is None else T**k for b in bb] for a in aa])
        if not any(mat): continue
        i,j=next((i,j) for i in range(mat.rows) for j in range(mat.cols) if mat[i,j]!=0)
        pivot=mat[i,j]
        # Every 2x2 minor vanishes using the pivot; pivot is a nonzero monomial.
        assert all(s.expand(pivot*mat[k,l]-mat[k,j]*mat[i,l])==0 for k in range(mat.rows) for l in range(mat.cols))
        rank0+=int(any(mat.subs(T,0)))
        ranks[str(pivot)]+=1
    hilbert.append(sum(ranks.values())); fermat_hilbert.append(rank0); block_summaries.append(dict(ranks))
assert hilbert==[1,6,21,56,126,246,306]
assert fermat_hilbert==[1,6,21,50,90,126,141]

# CI Hilbert coefficient bound from the regular sequence degrees.
ci={}
for ds in combinations_with_replacement(range(1,4),3):
    p=s.Poly(s.prod(sum(T**j for j in range(k)) for k in (*ds,*(6-k for k in ds))),T)
    ci[str(ds)]=int(p.nth(6))
assert max(ci.values())==141 and 2*max(ci.values())<306

# Quadratic obstruction: exact character check for two test monomials.
g=(3,2,1,0,0,0); h=(0,0,2,0,1,3); k=(1,3,2,0,0,0)
q1=(0,1,0,3,2,0); q2=(2,1,3,0,0,0)
assert all(z in K for z in (g,h,k,q1,q2))
V=[g,h,k]; hits=[]
for q in (q1,q2):
    hits.append([(i,j,add(q,V[i],V[j])) for i,j in combinations_with_replacement(range(3),2) if inv(add(q,V[i],V[j]))])
assert hits==[[(0,1,(3,3,3,3,3,3))],[(0,2,(6,6,6,0,0,0))]]
F=sum(x**6 for x in xs)-6*T*M
S=[xs[1]**6*xs[2]**6,T*M*xs[2]**6,T**2*M**2]
assert s.expand(xs[0]**6*xs[1]**6*xs[2]**6-T**3*M**3-sum(xs[i]*s.diff(F,xs[i])*S[i]/6 for i in range(3)))==0
D=s.Poly(sum(s.diff(xs[i]*S[i],xs[i])/18 for i in range(3)),*xs)
coef=0
for a,c in D.terms():
    assert inv(a) and sum(a)==12
    coef+=c*T**(2-a[0]%6)
assert s.expand(coef-T**2/3)==0
# Full quadratic obstruction on the 120 tangent variables: by coordinate-permutation
# symmetry, fix one first factor, enumerate all remaining ordered pairs.
triples=Counter()
for hh in K:
    for qq in K:
        c=add(g,hh,qq)
        if inv(c):
            assert len({g,hh,qq})==3
            triples[tuple(sorted(c,reverse=True))]+=1
assert triples=={(3,3,3,3,3,3):12,(6,6,6,0,0,0):2}
assert all(v*len(K)%6==0 for v in triples.values())
triple_totals={str(k):v*len(K)//6 for k,v in triples.items()}
assert triple_totals=={'(3, 3, 3, 3, 3, 3)':240,'(6, 6, 6, 0, 0, 0)':40}
# Exact linear combination removes the unknown B coefficient.
B,AA=s.symbols('B A'); v1=2*B;v2=2*(T**3*B+T**2*AA/3)
assert s.expand(v2-T**3*v1-2*T**2*AA/3)==0

result={'status':'all assertions passed','rank6_nonzero':306,'rank6_zero':141,'kernel6':len(K),
'pattern_counts':[{'partition':p,'residues':r,'count':n} for (p,r),n in sorted(patterns.items())],
'apolar_hilbert_0_to_6_nonzero':hilbert,'apolar_hilbert_0_to_6_fermat':fermat_hilbert,
'ci_rank6':ci,'obstruction_products':hits,'obstruction_unordered_triples':triple_totals,'obstruction_residue_coefficient':str(s.expand(coef)),
'limit':'Checks combinatorial polynomial identities and ranks; not a rational Hodge point or algebraic cycle certificate.'}
print(json.dumps(result,indent=2))
