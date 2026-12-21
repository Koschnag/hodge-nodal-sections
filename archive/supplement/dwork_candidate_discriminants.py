"""Exact rational linear algebra for candidate period ratios on the Dwork sextic.
Requires SymPy. This verifies candidate vectors and square classes, NOT that
numerically suggested period identities hold exactly or that cycles exist.
The monodromy model uses the Levelt companion convention (A at infinity,
B inverse monodromy at zero); the B-fixed line is the holomorphic period line.
"""
from sympy import Matrix, eye, ilcm, igcd, factorint
from math import prod

A = Matrix([[0,0,0,0,-1],[1,0,0,0,-1],[0,1,0,0,-1],
            [0,0,1,0,-1],[0,0,0,1,-1]])
B = Matrix([[0,0,0,0,1],[1,0,0,0,-5],[0,1,0,0,10],
            [0,0,1,0,-10],[0,0,0,1,5]])
Q = Matrix([[265,151,-119,-329,-119],[151,265,151,-119,-329],
            [-119,151,265,151,-119],[-329,-119,151,265,151],
            [-119,-329,-119,151,265]])
assert A.T*Q*A == B.T*Q*B == Q
assert A**6 == eye(5)
assert Q.det() == 2**20*3**10
c = (B-eye(5)).nullspace()[0]
C = Matrix.hstack(*(A**k*c for k in range(6)))
assert C.rank() == 5 and C*Matrix([1]*6) == Matrix.zeros(5,1)
G = C.T*Q*C
print('B-fixed vector:', list(c))
print('Gram matrix / 864:', G/864)
print('Gram eigenvalues / 864:', (G/864).eigenvals())

def squarefree(n):
    return prod(p for p,e in factorint(n).items() if e%2)

candidates = [
    ('Fermat', [1,-1,1,-1,1,-1], 81, 1),
    ('4i sqrt(5)', [1,-59,221,-325,221,-59], 29025, 129),
    ('4i/3', [1,-5,15,-21,15,-5], 1737, 193),
    ('5/3', [1,-6,24,-39,31,-11], 10944, 19),
]
for name, ratios, expected_norm, expected_sf in candidates:
    r = Matrix(ratios)
    assert sum(r) == 0
    w = (C[:,:5].T*Q).inv()*r[:5,0]
    assert C.T*Q*w == r
    w *= ilcm(*(x.q for x in w))
    w /= igcd(*w)
    d = (w.T*Q*w)[0]
    assert d == expected_norm and squarefree(d) == expected_sf
    H = Matrix.hstack(*(w.T*Q).nullspace())
    det = (H.T*Q*H).det()
    # The discriminant of the orthogonal complement equals d modulo squares.
    frac = det*d/Q.det()
    from sympy import sqrt
    assert sqrt(frac).is_Rational
    print(name, ': vector', list(w), '; norm', d, '; square class', squarefree(d))
print('All rational identities verified.')
