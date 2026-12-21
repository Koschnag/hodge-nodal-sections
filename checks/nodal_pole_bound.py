"""Small independent positive and negative tests of the projective pole bound."""
from itertools import combinations

import sympy as sp

from horizontal import check


def run(weights):
    # F = sum x_i^2. Work in y_i=x_i^2, projecting the scalar equation
    # to the even sector before eliminating y_5 using F.
    y = sp.symbols("y:6")
    q = sum(a*t for a, t in zip(weights, y))

    def apply(t):
        return sum(a*x*t.diff(x) for a, x in zip(weights, y))

    # A_i = weights[i]*x_i/2 has A(F)=Q.
    def div_A(t):
        return sp.Rational(sum(weights), 2)*t+apply(t)

    g = q*div_A(sp.Integer(1))-apply(q)
    f = sp.expand((q*div_A(g)-3*g*apply(q))/2)
    check(f != 0, "nontrivial numerator before reduction")

    def reduce(t):
        return sp.Poly(t.subs(y[5], -sum(y[:5])), *y[:5]).as_dict()

    columns = []
    for i, j in combinations(range(6), 2):
        # C_ij=x_i*x_j is the only quadratic parity contributing to this row block.
        columns.append(reduce(2*q*(y[j]-y[i])-12*(weights[i]-weights[j])*y[i]*y[j]))
    target = reduce(f)
    keys = sorted(set(target).union(*columns))
    A = sp.Matrix([[col.get(e, 0) for col in columns] for e in keys])
    b = sp.Matrix([target.get(e, 0) for e in keys])
    check(any(b), "nonzero target")
    r, s = A.rank(), A.row_join(b).rank()
    if r == s:
        sol, params = A.gauss_jordan_solve(b)
        check(A*sol.subs(dict.fromkeys(params, 0)) == b, "positive identity")
    return r, s


if __name__ == "__main__":
    for j in range(4):
        weights = tuple(a for a in range(1, j+1) for _ in range(2))+tuple(range(j+1, 7-j))
        ranks = run(weights)
        check(ranks == (10, 11-int(j == 3)), "rank and augmented rank")
        print(2*j, "nodes", weights, ranks)
    print("Four nodal-support tests on the quadric fourfold verified.")
