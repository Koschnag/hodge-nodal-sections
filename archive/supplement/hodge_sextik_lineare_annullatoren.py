"""Exact checks for restricted linear annihilators of Fermat sextic classes.
Requires SymPy. This verifies finite algebraic ingredients, not the Hodge theorem.
"""
from itertools import product
import sympy as sp

def basis(n, d):
    return [a for a in product(range(5), repeat=n) if sum(a) == d]

def mult(n, d, p):
    src = basis(n, d)
    dst = basis(n, d + sum(next(iter(p))))
    index = {a:i for i,a in enumerate(dst)}
    M = sp.zeros(len(dst), len(src))
    for j,a in enumerate(src):
        for b,c in p.items():
            target = tuple(x+y for x,y in zip(a,b))
            if target in index:
                M[index[target],j] += c
    return M

kernels = {}
for k in range(1,4):
    L = {tuple(int(i==j) for i in range(k)):1 for j in range(k)}
    for d in range(2*k):
        assert mult(k,d,L).rank() == len(basis(k,d))
    N = mult(k,2*k,L).nullspace()
    kernels[k] = N
    print('support', k, 'middle kernel dimension', len(N))
assert not kernels[1]
assert len(kernels[2]) == len(kernels[3]) == 1
for k,expected in [(2,[1]*5),(3,[1,2,3,4,3,2,1])]:
    p = {a:c for a,c in zip(basis(k,2*k),kernels[k][0]) if c}
    ranks = [mult(k,d,p).rank() for d in range(2*k+1)]
    assert ranks == expected
    print('middle kernel generator ranks for', k, 'variables:', ranks)
    if k==3:
        for s in (5,6):
            # Remaining variable has exponent 6-s. Split source degree 6.
            rank = sum(ranks[6-q] for q in range(5-(6-s)))
            assert rank == {5:10,6:13}[s]
            print('three-variable annihilator, s=', s, 'rank=',rank)

# A two-variable annihilator factors out a quartic with rank 1 in degrees 0..4.
# Leading monomials of remaining binary forms give these lower bounds.
for s,expected in [(5,7),(6,12),(7,16),(8,19)]:
    minrank = min(sum(2<=sum(q)<=6 and all(a+b<=4 for a,b in zip(e,q))
                      for q in product(range(5),repeat=2))
                  for e in basis(2,8-s))
    assert minrank == expected
    print('two-variable annihilator, s=',s,'minimum monomial bound=',minrank)

# Restricted annihilator of a single conjugate character pair.
e=(4,3,0,0)
f=tuple(4-a for a in e)
allowed={q for q in product(range(5),repeat=4)
         if any(all(a+b<=4 for a,b in zip(q,p)) for p in (e,f))}
socle={q for q in allowed if all(tuple(a+int(i==j) for i,a in enumerate(q))
                                 not in allowed for j in range(4))}
assert socle == {e,f}
assert len([q for q in allowed if sum(q)==1]) == 4
assert len([q for q in allowed if sum(q)==6]) == 9
print('rank-nine example: no linear annihilator; two socle monomials', sorted(socle))
print('All exact checks passed.')
