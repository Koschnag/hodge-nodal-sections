"""Two marked circuits with identical support classes and different liftability."""
from itertools import product

import sympy as sp

from fermat_five import check

u, v, a, b, c, d = variables = sp.symbols("u v a b c d")
t, x, y = sp.symbols("t x y")
A = a*b-b**2+c**2+2*d**2
B = c**2+d**2
C = a*c+c**2+d**2+b*d
F = u**2*A+u*v*B+v**2*C


def monomials(m, n):
    return [(i, m-i, j, k, l, n-j-k-l) for i in range(m+1)
            for j in range(n+1) for k in range(n-j+1) for l in range(n-j-k+1)]


def ambient():
    M = sp.hessian(F, (a, b, c, d))
    h = M.det().subs(v, 1)
    check(sp.degree(h, u) == 8 and sp.discriminant(h, u) == -2316568528093184,
          "square-free pencil determinant")
    rows = {e: k for k, e in enumerate(monomials(3, 3))}
    data, col = {}, 0
    for j, variable in enumerate(variables):
        partial = sp.Poly(F.diff(variable), *variables).terms()
        for e in monomials(1+int(j < 2), 1+int(j >= 2)):
            for q, coeff in partial:
                data[rows[tuple(i+k for i, k in zip(e, q))], col] = coeff
            col += 1
    matrix = sp.SparseMatrix(len(rows), col, data)
    check(matrix.shape == (80, 104) and matrix.to_DM().to_field().rank() == 80,
          "ambient Jacobian surjection")
    print("Eight simple discriminant roots, ambient Jacobian rank 80.")


def supports():
    # A and C eliminate b and c formally near each point, leaving d.
    for j in [0, 1]:
        point = {a: 1, b: j, c: 0, d: 0}
        check(all(g.subs(point) == 0 for g in (A, B, C)), "support")
        m = sp.Matrix([A, B, C]).jacobian([b, c, d]).subs(point)
        check(m.rank() == 2 and m[1, :].is_zero_matrix, "normal matrix")
        check(m[:, :2].rank() == 2, "independent A and C")
        motion = sp.Matrix([0, 1-j, 0])
        check(m.row_join(motion).rank() == 3-j, "base obstruction")
        slope = m.nullspace()[0]
        check(slope[1] == -j and slope[2] == 1, "implicit derivative")
        check(sp.expand(B.subs(c, slope[1]*d)) == (1+j)*d**2, "leading term")
    # H^4(Y x E) product sector in the basis AB, B^2, Ae, Be,
    # here A and B in this comment denote projective point/hyperplane classes.
    L = sp.Matrix([[3, 1, 0], [0, 3, 0], [4, 0, 1], [0, 4, 3]])
    check(L.row_join(sp.Matrix([-1, 1, 0, 0])).rank() == 4, "primitive line")


class Grid:
    def __init__(self):
        self.parts = []
        for g, k, n in [(t**3-1, 9, 3), (t-2, 4, 1)]:
            basis = list(product(range(n), range(2), range(2)))
            gb = sp.groebner([g, x**2-k, y**2-x**3+x], t, y, x, domain=sp.QQ)
            self.parts.append((gb, basis))

    def column(self, f):
        values = []
        for gb, basis in self.parts:
            p = sp.Poly(gb.reduce(sp.expand(f))[1], t, y, x)
            values.extend(p.nth(*e) for e in basis)
        return sp.Matrix(values)

    def evaluate(self, entries):
        return sp.Matrix.hstack(*(self.column(f) for f in entries))


def circuits():
    grid = Grid()
    h, k = x**2-4, x**2-9
    P, Q = (t**3-1)*h, (t-2)*k
    J = 2*y*(P.diff(t)*Q.diff(x)-Q.diff(t)*P.diff(x))
    check(grid.column(P).is_zero_matrix and grid.column(Q).is_zero_matrix, "zero set")
    # Directly check multiplication by J is invertible on the reduced algebra.
    basis = [t**i*y**j*x**k0 for i in range(4) for j in range(2) for k0 in range(2)]
    check(grid.evaluate([J*g for g in basis]).rank() == 16, "simple normal zeros")
    sections = [t**i*g for i in range(2) for g in (1, x, x**2, y)]
    adjoints = [t**i*g for i in range(3)
                for g in (1, x, x**2, x**3, x**4, y, x*y, x**2*y)]
    V, M = grid.evaluate(sections), grid.evaluate(adjoints)
    check((V.rank(), M.rank()) == (7, 15), "two evaluation ranks")
    relation, = M.T.nullspace()
    # Our quotient basis is not a point basis. Nondegeneracy of the
    # multiplication pairing tests nonzero weights on every geometric point.
    mult = sp.Matrix(16, 16, lambda i, j: relation.dot(grid.column(basis[i]*basis[j])))
    check(mult.rank() == 16, "full support of the relation")
    obs = t**2*h
    check(V.row_join(grid.column(obs)).rank() == 8, "obstruction at the first support")
    check(V.row_join(grid.column(0)).rank() == 7, "motion at the second support")
    # Here both complementary evaluation spaces restrict to the same functions.
    short = [-t*h*t**i for i in range(3)]
    check(V.row_join(grid.evaluate(short)).rank() == 8, "short map mod ambiguity")
    def pair(g, f):
        return relation.dot(grid.column(g*f))

    check(all(pair(g, f) == 0 for g in sections+[obs] for f in sections+short),
          "isotropy and invisibility")
    check(any(pair(obs, g) != 0 for g in basis), "obstruction not zero")
    print("16 marked points per set, adjoint rank 15, value rank 7.")
    print("Reduced space dimension 2, short image dimension 1, motion ranks 8 and 7.")


def positive():
    # A smooth sextic with a plane. On x0=1 write x1=r^18, x2=r^23.
    n = 439

    def chars(d):
        return {(18*i+23*j) % n for i in range(d+1) for j in range(d-i+1)}

    V = chars(19)
    missing = set(range(n))-chars(38)
    check(len(V) == 210 and missing == {373}, "two character boxes")
    # The normalized motion is -x1^18 times the restriction of the perturbation.
    exps = [(6-i-j, i, j) for i in range(7) for j in range(7-i)]
    active = {e: (324+18*e[1]+23*e[2]) % n for e in exps}
    active = {e: k for e, k in active.items() if k not in V}
    check(len(set(active.values())) == n-2*len(V) == 19, "full obstruction image")
    check(set(active) == {e for e in exps if max(e) <= 4}, "normal quotient")
    for e, i in active.items():
        for f0, j in active.items():
            check(((i+j) % n in missing) == all(a0+b0 == 4 for a0, b0 in zip(e, f0)),
                  "perfect motion pairing")
    check([(12-i-j, i, j) for i in range(13) for j in range(13-i)
           if (648+18*i+23*j) % n in missing] == [(4, 4, 4)], "unique top moment")
    print("439 nodes, ranks 210 and 438, perfect pairing on 19 obstructions.")


if __name__ == "__main__":
    ambient()
    supports()
    circuits()
    positive()
    print("Marked obstruction and perfect pairing arithmetic verified.")
