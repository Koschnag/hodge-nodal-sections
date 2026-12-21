"""Small exact linear algebra checks for Supplement H. No cycle is constructed."""
from collections import Counter
from itertools import combinations, product

import sympy as sp


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def roots():
    # Order is 0, e1, e2, -e1, -e2. The 4-cycle fixes 0.
    weights = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)]
    sums = Counter(tuple(a+b for a, b in zip(weights[i], weights[j]))
                   for i, j in combinations(range(5), 2))
    check(sums.pop((0, 0)) == 2, "Cartan subalgebra")
    for x, y in ((1, 0), (1, 1)):
        for _ in range(4):
            check(sums.pop((x, y)) == 1, "full weight orbit")
            x, y = -y, x
    check(not sums, "no remaining weight")
    Q = sp.eye(5)[:, [0, 3, 4, 1, 2]]
    e = sp.eye(5)
    def wedge(i, j):
        return (e[:, i]*e[:, j].T-e[:, j]*e[:, i].T)*Q
    for i, j in combinations(range(1, 5), 2):
        u, v = wedge(0, i), wedge(0, j)
        check(u*v-v*u == -wedge(i, j), "bracket")
    print("Two orbits and all six brackets passed.")


def contraction():
    # An orthonormal model suffices for the tensor identities after scalar extension.
    n = 5
    pairs = list(product(range(n), repeat=2))
    eye = sp.eye(n)
    swap = sp.zeros(n*n)
    for i, j in pairs:
        swap[n*j+i, n*i+j] = 1
    E = sp.diag(1, 0, 0, 0, 0)
    F = eye-E
    proj = (sp.eye(25)-swap)*(sp.kronecker_product(E, F)+sp.kronecker_product(F, E))/2
    check(proj**2 == proj and proj.rank() == 4, "alternating mixed projector")
    def phi(tensor):
        columns = []
        for i, j in pairs:
            A = eye[:, i]*eye[:, j].T-eye[:, j]*eye[:, i].T
            columns.append((A*tensor+tensor*A.T).reshape(25, 1))
        return sp.Matrix.hstack(*columns)
    check(phi(eye) == sp.zeros(25), "invariant metric")
    for target in (E, 2*E-3*F):
        m = phi(target)
        R = m.T*m
        gamma = R.trace()/4
        check(gamma != 0 and R == gamma*proj, "contraction")
        A = sp.Matrix(n, n, lambda i, j: sum(R[n*i+k, n*j+k] for k in range(n)))
        check(A == gamma*(4*E+F)/2, "partial trace")
        check(5*(A*A).trace()-A.trace()**2 == 9*gamma**2, "positive trace test")
    print("Invariant control and two non-invariant partial traces passed.")


if __name__ == "__main__":
    roots()
    contraction()
