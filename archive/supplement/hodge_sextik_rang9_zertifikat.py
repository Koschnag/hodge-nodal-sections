"""Exact finite certificate for a Newton-polytope rank bound.
The geometric/Hodge-theoretic hypotheses are explained in the report.
Python standard library only.
"""
from itertools import permutations, product
from collections import Counter
from math import gcd
from fractions import Fraction

def basis(d): return [a for a in product(range(5), repeat=4) if sum(a)==d]
Q=basis(6); T=basis(13)
D=lambda e: {q for q in Q if all(x+y<=4 for x,y in zip(e,q))}
star=lambda e:tuple(4-x for x in e)
E=sorted(set(permutations((4,3,0,0))))
assert {tuple(sorted(e, reverse=True)):len(D(e)) for e in basis(7)} == {(4,3,0,0):7,(4,2,1,0):9,(4,1,1,1):10,(3,3,1,0):12,(3,2,2,0):14,(3,2,1,1):15,(2,2,2,1):17}
for s in range(6,9):
    assert min(len(D(e)) for e in basis(12-s))>=9

def rank(M):
    M=[list(map(Fraction,row)) for row in M]; r=0
    for c in range(len(M[0])):
        k=next((k for k in range(r,len(M)) if M[k][c]),None)
        if k is None:continue
        M[r],M[k]=M[k],M[r]
        for k in range(r+1,len(M)):
            if M[k][c]:
                f=M[k][c]/M[r][c]
                for j in range(c,len(M[0])):M[k][j]-=f*M[r][j]
        r+=1
        if r==len(M):break
    return r

def two_rank(e,f):
    return rank([[int(tuple(a-b for a,b in zip(t,q)) in (e,f)) for q in Q] for t in T])

weights=[(0,*w) for w in product(range(-7,8),repeat=3)]
values=[tuple(sum(x*y for x,y in zip(e,w)) for e in E) for w in weights]
lex={tuple(sorted(range(12),key=lambda j:tuple(E[j][i] for i in p))) for p in permutations(range(4))}
orders=lex|{tuple(sorted(range(12),key=lambda j:v[j])) for v in values if len(set(v))==12}
# Ranks of the common row space under a single order: D(e_max) U D(e_min*).
union=[[len(D(e)|D(star(f))) for f in E] for e in E]
assert all(union[i][j]==(9 if any(x and y for x,y in zip(e,f)) else 7) for i,e in enumerate(E) for j,f in enumerate(E))

def fails(J,orders):
    return all(union[next(i for i in o[::-1] if i in J)][next(i for i in o if i in J)]<9 for o in orders)

sets=[{i for i in range(12) if m>>i&1} for m in range(1,1<<12)]
badlex=[J for J in sets if fails(J,lex)]
bad=[J for J in badlex if fails(J,orders)]
print('Lexicographic orders:',len(lex),'unresolved:',len(badlex))
print('Combined weight orders:',len(orders),'unresolved:',len(bad))
# An exposed edge with primitive difference contains no other lattice point.
# Its binomial degeneration is rank-invariant under independent nonzero scaling
# of its two coefficients, by a diagonal variable rescaling and scalar.
good_edges=set()
for i in range(12):
    for j in range(i+1,12):
        if gcd(*(abs(x-y) for x,y in zip(E[i],E[j])))==1 and two_rank(E[i],E[j])>=9:
            good_edges.add((i,j))

def has_edge(J):
    for v in values:
        mx=max(v[i] for i in J)
        face=tuple(sorted(i for i in J if v[i]==mx))
        if face in good_edges:return True
    return False
left=[J for J in bad if not has_edge(J)]
print('Primitive binomial edge certificates:',len(good_edges))
print('Remaining after edge test:',len(left),dict(sorted(Counter(map(len,left)).items())))
assert (len(badlex),len(bad))==(41,26)
assert all(not len(J)==2 for J in left)
for J in left:print('Unresolved vertices:',[E[i] for i in sorted(J)])
# Coordinate permutations preserve every rank condition.
perms=list(permutations(range(4)))
def canonical(J):
    return min(tuple(sorted(tuple(E[i][k] for k in p) for i in J)) for p in perms)
orbits=Counter(canonical(J) for J in left)
assert sorted(orbits.values())==[1,3,4,6]
print('Remaining up to coordinate permutation:',len(orbits))
for rep,n in sorted(orbits.items(),key=lambda z:len(z[0])):
    print('Vertices:',len(rep),'orbit size:',n,'representative:',rep)

# Arithmetic edge certificates: if two vertices have exponent 4 on the
# same variable i, expose the edge between them by weights 10,1,1,0.
# The exposed polynomial is x_i^4 times a binary cubic with both end
# coefficients nonzero. The analytic lemma in the report proves rank >=9
# over every coefficient field of characteristic zero not containing sqrt(5).
for J in left:
    found = False
    for i in range(4):
        js = [j for j in range(4) if j != i and any(E[k][i]==4 and E[k][j]==3 for k in J)]
        for j,k in __import__('itertools').combinations(js,2):
            w=[0]*4; w[i]=10; w[j]=w[k]=1
            vals={p:sum(a*b for a,b in zip(w,E[p])) for p in J}
            face=[E[p] for p in J if vals[p]==max(vals.values())]
            assert len(face)==2 and all(e[i]==4 and e[j]+e[k]==3 for e in face)
            found=True
    assert found
print('Arithmetic binary-cubic edge certificate for every one of the',len(left),'remaining polytopes.')
# Verify the sharp upper bound using a rational conjugate-character projection
# of a plane class. After nonzero diagonal rescalings the binary factor is
# the sum of all monomials of degree 4 in x2,x3. Scalar factors do not affect rank.
def block(a,b):
    support={(4-a,4-b,i,4-i) for i in range(5)}
    return [[int(tuple(x-y for x,y in zip(r,c)) in support) for c in Q] for r in basis(18-a-b)]
A,B=block(3,2),block(1,2)
assert (rank(A),rank(B),rank(A+B))==(9,3,9)
print('Sharp upper bound: projected plane ranks 9,3; stacked rank 9.')
print('All finite checks passed. Field exclusion and geometric hypotheses are proved in the accompanying explanation, not by this script.')
