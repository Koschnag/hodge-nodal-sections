"""Two conjugate complete intersections on X_10 and their period trace."""
from collections import Counter
from itertools import permutations, product

import sympy as sp

from ci_projection import F, Z
from fermat_five import check
from nodal_quadric import exponents
from nodal_separator import plus, top


def factors():
    def block(row):
        q = sum(x**2 for x in row)
        return q, (3*sum(x**4 for x in row)-q**2)/2, sp.prod(row)
    q, a, u = block(Z[:3])
    r, b, v = block(Z[3:])
    return [q, a, r, b, u-3*v, 3*u-v]


def trace():
    h = factors()
    check(sp.expand(sum(f*g for f, g in zip(h[::2], h[1::2]))-F) == 0, "family U")
    det = sp.Matrix(h).jacobian(Z).det(method="domain-ge")
    terms = sp.Poly(det, *Z).terms()
    vandermonde = sp.prod(row[i]**2-row[j]**2 for row in (Z[:3], Z[3:])
                         for j in range(3) for i in range(j))
    check(sp.expand(det-1152*vandermonde) == 0, "Jacobian determinant")
    # The pairs represent 1, omega, omega^2 in Q[omega]/(omega^2+omega+1).
    roots = [(1, 0), (0, 1), (-1, -1)]
    visible = {}
    counts = Counter()
    for e in exponents(6, 12):
        value = sum(c*top(plus(e, b)) for b, c in terms)
        frequency = (e[0]-e[1]) % 3
        x, y = roots[frequency]
        u, v = roots[-frequency % 3]
        check(((1+x+u)*value, (y+v)*value) == (0, 0), "sum of three translates")
        if value:
            visible[e] = value
            counts[frequency] += 1
    triples = list(permutations((0, 2, 4)))
    check(set(visible) == {s+t for s, t in product(triples, repeat=2)}, "full support")
    check(counts == {1: 18, 2: 18}, "conjugate characters")
    check(set(map(abs, visible.values())) == {sp.Rational(119168, 9)},
          "absolute trace coefficient before residue scaling")
    print("Nonzero moments by cubic character:", dict(counts))


if __name__ == "__main__":
    trace()
    print("Two conjugate 223 translates and the rational trace identity verified.")
