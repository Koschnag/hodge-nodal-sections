"""Exact ranks, Hessian symbols and deformation tests on a product of curves."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb

import sympy as sp

from fermat_five import check

x, y, X, Y, z, t = sp.symbols("x y X Y z t")
I = sp.I
roots = (sp.S.One, -sp.S.One, I, -I)
A = x**4-3*x**2
B = 3*x**2-1
f = x**3-x
R = A**2-4*B**2
levels = (1, -1)


def monomials(n):
    # Functions with a pole of order at most n at the point at infinity.
    return [(i, j) for j in (0, 1) for i in range((n-3*j)//2+1)]


@lru_cache(None)
def power(d, a, b):
    # x^a y^b in the basis x^i y^j with i<4, j<2 in level d.
    p = sp.Poly(sp.rem(x**a*f**(b//2), A+2*d*B, x), x)
    return tuple(p.nth(i) if j == b % 2 else 0
                 for j in range(2) for i in range(4))


def evaluation(n, phases):
    # z=0. Columns containing a positive power of z are all zero.
    cols = []
    for (a, b), (u, v), k in product(monomials(n), monomials(n), range(3)):
        values = []
        for d, r in zip(levels, phases):
            scalar = r**(2*u+v)*d**(k//2)
            line = [scalar*w for w in power(d, a+u, b+v)]
            values += line+[0]*8 if k % 2 == 0 else [0]*8+line
        cols.append(values)
    return sp.Matrix(cols).T


def rank(m):
    return m.to_DM().to_field().rank()


def phase_search():
    check(sp.gcd(R, R.diff(x)*f) == 1, "distinct roots away from branch")
    ranks = {}
    for pair in product(roots, repeat=2):
        m = evaluation(8, pair)
        check(m.shape == (32, 192), "two-level evaluation")
        ranks[pair] = rank(m)
    check(Counter(ranks.values()) == {31: 4, 32: 12}, "rank distribution")
    hits = [pair for pair, k in ranks.items() if k == 31]
    check(hits == [(r, r) for r in roots], "common phase forced")
    # The functional sum r/(4*t*y*R'(x)) picks the y*t coefficient,
    # then the x^7 coefficient of its CRT lift to the full root set.
    functional = []
    for d in levels:
        h, other = A+2*d*B, A-2*d*B
        projector = other*sp.invert(other, h)
        functional.extend([0]*12)
        for k in range(4):
            q = sp.Poly(sp.rem(projector*x**k, R, x), x)
            functional.append(q.nth(7))
    covector = sp.Matrix([functional])
    check(not covector.is_zero_matrix, "CRT functional")
    for pair in hits:
        check((covector*evaluation(8, pair)).is_zero_matrix, "all evaluation columns")
    print("All 16 phase pairs: four rank-31 circuits and twelve rank-32 controls.")
    return [a for a, _ in hits]


def deriv(g, i):
    if i == 0:
        return 2*y*g.diff(x)+B*g.diff(y)
    if i == 1:
        return 2*Y*g.diff(X)+(3*X**2-1)*g.diff(Y)
    return g.diff(z if i == 2 else t)


def symbols(h):
    return sp.Matrix([h[0, 2]*h[1, 3]-h[0, 3]*h[1, 2],
                      h[0, 1]*h[2, 3]-h[0, 3]*h[1, 2],
                      h[0, 0]*h[2, 3]-h[0, 2]*h[0, 3],
                      h[1, 1]*h[2, 3]-h[1, 2]*h[1, 3]])


def equation(r):
    a, b = X/r**2, Y/r
    w = y*a**2-x**2*b+2*t**2*(b-y)
    g = t**2*(x**2*a**2-3*x*a)+2*(3*x*a-1)
    return sp.expand(w+z*g)


def check_phase(r, s=None):
    if s is None:
        s = equation(r)
    allowed = set(monomials(4))
    check(all((a, b) in allowed and (u, v) in allowed and k <= 2 and l <= 2
              for a, b, u, v, k, l in sp.Poly(s, x, y, X, Y, z, t).monoms()),
          "global section")
    first = [deriv(s, i) for i in range(4)]
    raw = sp.Matrix(4, 4, lambda i, j: deriv(first[i], j))
    sub = {X: r**2*x, Y: r*y, z: 0}
    expected = sp.Matrix([-16, -8, -24*r, 24/r])
    columns = [[], []]
    for d in levels:
        h = A+2*d*B
        ideal = sp.groebner([y**2-f, t**2-d, h], t, y, x, domain=sp.QQ_I)

        def red(g):
            return ideal.reduce(sp.expand(g.subs(sub)))[1]

        check(all(red(g) == 0 for g in [s]+first), "marked double points")
        jdet = 4*t*y*R.diff(x)
        mat = raw.applyfunc(red)
        check(red(mat.det(method="berkowitz")-(jdet/r)**2) == 0, "ordinary Hessian")
        check(all(red(v) == 0 for v in 32*r*symbols(mat)-jdet*expected),
              "four pointwise identities before summation")
        # First-order perturbations y^2=x^3-x+b_1, Y^2=X^3-X+b_2.
        inv = sp.invert(2*f, h)
        for k, g in enumerate((s.diff(y)*y*inv, s.diff(Y)*y*inv/r)):
            b = red(g)
            check(red(2*y*b-(-r**-2 if k else 1)*(x**2-2*d)) == 0,
                  "first-order motion")
            poly = sp.Poly(b, t, y, x, domain=sp.QQ_I)
            columns[k].extend(poly.nth(a, b0, c) for a in range(2)
                              for b0 in range(2) for c in range(4))
    v = evaluation(4, (r, r))
    b1, b2 = map(sp.Matrix, columns)
    check(rank(v) == 22 and rank(v.row_join(b1).row_join(b2)) == 23,
          "value obstruction rank")
    check((b1+r**2*b2).is_zero_matrix, "tangent relation")
    return expected, v, b1, b2


def combined():
    # The two local representatives are one equation in the z and 1/z charts.
    avg = (x**2+X**2)/2
    g = t**2*(x**2*X**2-3*avg)+2*(3*avg-1)
    s = equation(sp.S.One).subs(z, 0)+z*g+z**2*equation(I).subs(z, 0)
    reciprocal = sp.cancel(z**2*s.subs(z, 1/z))
    first = check_phase(sp.S.One, s)
    second = check_phase(I, reciprocal)
    v = sp.diag(first[1], second[1])
    motion = sp.Matrix.vstack(*(a[2].row_join(a[3]) for a in (first, second)))
    check(rank(v) == 44 and rank(v.row_join(motion)) == 46, "joint motion")
    m = sp.diag(evaluation(8, (sp.S.One,)*2), evaluation(8, (I,)*2))
    check(rank(m) == 62, "joint evaluation")
    print("One equation, 64 marked nodes, rank 62, joint motion rank 44 to 46.")


def catalan(p):
    return comb(2*p, p)//(p+1)


def primitive_count(p):
    # Incidence of cup product from degree p-1 to p in the square-free ring.
    a = tuple(map(frozenset, combinations(range(2*p), p-1)))
    b = tuple(map(frozenset, combinations(range(2*p), p)))
    m = sp.Matrix([[int(u < v) for u in a] for v in b])
    check(len(b)-rank(m) == catalan(p), "primitive square-free count")


def main():
    hits = phase_search()
    columns = {r: check_phase(r)[0] for r in hits}
    combined()
    print("32 nodes each. The two infinitesimal columns increase rank 22 to 23.")
    # The two inherited columns use the independently checked fourfold
    # scores of marked_circuits.py and the four sheets of the quotient map.
    check(sp.gcd((2*x)**3-2*x, x**10-1, x) == 1, "rescaled lift unramified")
    check(sum(u*v for u, v in product((1, -1), repeat=2)) == 0, "deck cancellation")
    base = 4*sp.Matrix([[-160, -80], [-80, -160], [0, 0], [0, 0]])
    mat = base.row_join(columns[1]).row_join(columns[I])
    check(mat.det() == 353894400*I, "rank-four witness")
    for p in range(1, 5):
        primitive_count(p)
    print("Four-column determinant", mat.det())
    print("Mixed elliptic symbols, first-order obstructions and primitive counts verified.")


if __name__ == "__main__":
    main()
