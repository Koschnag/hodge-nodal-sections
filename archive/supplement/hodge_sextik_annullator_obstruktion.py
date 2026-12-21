"""Exact restricted annihilator and second-order certificate for 12 character subspaces.
Requires Python 3 and numpy. All rank calculations use integer arithmetic modulo
primes. This script checks the finite algebra, not the Griffiths-Dwork formula
or the geometric identification of periods.
"""
from itertools import product, combinations_with_replacement
import random
import numpy as np


def basis(d):
    return [e for e in product(range(5), repeat=4) if sum(e) == d]


e = (4, 3, 0, 0)
f = tuple(4-i for i in e)
Q = basis(6)

def surviving(a):
    return {q for q in Q if all(x+y <= 4 for x,y in zip(a,q))}

D1, D2 = surviving(e), surviving(f)
assert (len(D1), len(D2), len(D1 & D2)) == (7, 2, 0)
T = sorted(set(Q) - D1 - D2)
assert len(Q) == 68 and len(T) == 59
print('Deformation dimension:', len(Q), 'linear tangent dimension:', len(T))

# For a row H whose first derivative vanishes identically, its second-order
# equation is (up to a nonzero common row scalar)
# sum_{q,p} t_q t_p (target_i+1) if H+q+p=target+6*unit_i.
# Reduction of the single extra pole gives (target_i+1)/18.
# The last two variables in H are the complement of the chosen residue
# character; this isolates one character from the other.
rows = []
labels = []
for target in (e, f):
    for h in basis(sum(target)-6):
        if all(x <= y for x,y in zip(h,target)):
            continue  # nonzero first derivative; not used in this certificate
        M = np.zeros((len(T),len(T)), dtype=np.int64)
        for i,q in enumerate(T):
            for j,p in enumerate(T):
                diff = tuple(a+b+c-d for a,b,c,d in zip(h,q,p,target))
                if sorted(diff) == [0,0,0,6]:
                    M[i,j] = target[diff.index(6)]+1
        labels.append((target,h))
        rows.append(M)
assert len(rows) == 15 and sum(np.any(M) for M in rows) == 14
print('Identically zero linear rows:', len(rows), 'nonzero quadratic rows:', sum(np.any(M) for M in rows))
# Direct obstruction for Q=x1^2*x2^2*x3^2 and H=x1^3 (times last pair).
q = (0,2,2,2)
assert rows[labels.index((f,(0,3,0,0)))][T.index(q),T.index(q)] == 2


def rank_mod(M, p):
    A = np.array(M, dtype=np.int64) % p
    r = 0
    for c in range(A.shape[1]):
        nz = np.flatnonzero(A[r:,c])
        if not len(nz):
            continue
        i = r+int(nz[0])
        A[[r,i]] = A[[i,r]]
        A[r] = A[r]*pow(int(A[r,c]),-1,p) % p
        A[r+1:] = (A[r+1:]-A[r+1:,c,None]*A[r,None,:]) % p
        r += 1
        if r == A.shape[0]:
            break
    return r

# A fixed, reproducible integral 9-dimensional slice of the tangent space.
# The random-number generator is only used to specify its coordinates;
# correctness rests on exact full-rank certificates, not probability.
k = 9
rng = random.Random(44)
L = np.array([[rng.randrange(-2,3) for _ in range(k)] for q in T], dtype=np.int64)
assert rank_mod(L,101) == k
print('Slice dimension:', k)

# Macaulay matrix: all 15 restricted quadrics times all degree-2 monomials.
# Surjectivity onto degree 4 proves the common affine zero set is {0}.
m2 = list(combinations_with_replacement(range(k),2))
m4 = list(combinations_with_replacement(range(k),4))
idx = {m:i for i,m in enumerate(m4)}
mat = []
for M in rows:
    B = L.T @ M @ L
    coeff = [int(B[i,j])*(1 if i == j else 2) for i,j in m2]
    for m in m2:
        row = [0]*len(m4)
        for mon,c in zip(m2,coeff):
            row[idx[tuple(sorted(mon+m))]] = c
        mat.append(row)
mat = np.array(mat, dtype=np.int64)
assert mat.shape == (675,495)
for p in (101,103):
    r = rank_mod(mat,p)
    print('Macaulay matrix:', mat.shape, 'rank mod',p,':',r)
    assert r == len(m4)
print('All degree-4 monomials lie in the ideal over Q (and C).')
print('The quadratic zero cone has no nonzero vector on the slice.')
print('Dimension bound: 59-9=50, codimension in 68-dimensional slice >=18.')
print('All exact finite checks passed.')

# Extension: all nonempty subsets of the four conjugate binary pairs share
# the same restricted monomial annihilator. Distinct binary components
# cannot cancel in multiplication by a polynomial in the first four variables.
from itertools import permutations, combinations
from collections import Counter

def survives(q, a):
    return all(x+y<=4 for x,y in zip(q,a))

monomials=list(product(range(5), repeat=4))
binary=[(a,b) for a,b in product(range(5),repeat=2) if a+b==5]
assert len(binary)==4
assert {tuple(4-i for i in p) for p in binary}=={(a,b) for a,b in product(range(5),repeat=2) if a+b==3}
ann={q for q in monomials if not survives(q,e) and not survives(q,f)}
gens=[q for q in ann if all(tuple(a-int(i==j) for i,a in enumerate(q)) not in ann for j in range(4) if q[j]) ]
expected={(0,4,0,0),(1,0,1,0),(1,0,0,1),(0,2,1,0),(0,2,0,1)}
assert set(gens)==expected
quot=set(monomials)-ann
hilbert=[sum(sum(q)==i for q in quot) for i in range(17)]
assert hilbert==[1,4,8,11,13,12,9,6,3,1]+[0]*7
socle={q for q in quot if all(tuple(a+int(i==j) for i,a in enumerate(q)) not in quot for j in range(4))}
assert socle=={tuple(4-i for i in e),tuple(4-i for i in f)}
print('Minimal restricted annihilator generators:', sorted(gens))
print('Hilbert function:',hilbert[:10], 'socle:',sorted(socle))
count=0
for ee in set(permutations(e)):
    ff=tuple(4-i for i in ee)
    for k in range(1,5):
        for pairs in combinations(binary,k):
            support=[(ee,p) for p in pairs]+[(ff,tuple(4-i for i in p)) for p in pairs]
            assert len({p for _,p in support})==2*k
            assert all(sum(a)+sum(p)==12 for a,p in support)
            # All coordinates of the binary labels are unchanged by multiplication.
            survive={q for q in Q if any(survives(q,a) for a,_ in support)}
            assert len(survive)==9
            count+=1
assert count==180
print('Checked all 180 nonempty conjugation-stable support patterns in the 12 subspaces.')
print('Scope: exact finite algebra only; geometric and period arguments are in the accompanying proof.')
