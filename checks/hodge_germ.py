"""Supplement V. Tangent ranks and the first reduced Taylor terms over Q."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product
import sympy as sp

from horizontal import INITIAL, ONE, PAIRS, canonical, check, series

ZERO = (0,)*6
VALUES = series(INITIAL, 1)


def character(e):
    return tuple((j-e[0]) % 3 for j in e)


def value(e):
    return 0 if character(e) != ZERO else VALUES[canonical(e)][0]


def multiply(a, b):
    out = defaultdict(int)
    for u, m in a.items():
        for v, n in b.items():
            out[tuple(x+y for x, y in zip(u, v))] += m*n
    return dict(out)


def evaluate(poly):
    return sum(c*value(e) for e, c in poly.items())


def pair(a, b):
    return evaluate(multiply(a, b))


def gram(rows, cols):
    return sp.Matrix([[pair(a, b) for b in cols] for a in rows])


def basis_and_kernel():
    monomials = [e for e in product(range(5), repeat=6) if sum(e) == 6]
    groups = defaultdict(list)
    for e in monomials:
        groups[character(e)].append(e)
    check(len(monomials) == 426 and len(groups) == 81, "slice and characters")
    sizes = Counter()
    for c, terms in groups.items():
        opposite = groups[tuple(-x % 3 for x in c)]
        check(len(terms) == len(opposite), "paired block sizes")
        b = gram([{e: 1} for e in terms], [{e: 1} for e in opposite])
        sizes[len(terms), b.rank()] += 1
    check(sizes == {(6, 6): 30, (3, 3): 30, (7, 7): 18,
                    (7, 6): 2, (16, 15): 1}, "block ranks")
    check(sum(n*r for (_, r), n in sizes.items()) == 423, "full rank")

    # Use the same scale on the two nontrivial characters.
    a = {(2, 2, 2, 0, 0, 0): -6}
    for i in range(6):
        w = tuple(int(j >= 3)+3*int(j == i) for j in range(6))
        a[w] = 3 if i < 3 else 1
    b = {e[3:]+e[:3]: c for e, c in a.items()}
    t = dict.fromkeys(PAIRS, 1)
    t[ONE] = -6
    kernel = [t, a, b]
    check(all(set(v) <= set(monomials) for v in kernel), "slice directions")
    check(len(set.union(*map(set, kernel))) == sum(map(len, kernel)), "independence")
    check(all(pair({e: 1}, v) == 0 for e in monomials for v in kernel), "radical")

    # Invariants under the kernel of the block-product character and S3 x S3.
    reduced = defaultdict(dict)
    for e in monomials:
        if len(set(j % 3 for j in e[:3])) == len(set(j % 3 for j in e[3:])) == 1:
            label = tuple(sorted(e[:3])+sorted(e[3:]))
            reduced[label][e] = 1
    return kernel, list(reduced.values()), monomials


def reduced_terms():
    ker, h, monomials = basis_and_kernel()
    g = gram(h, h)
    pivots = g.rref()[1]
    check(len(h) == 10 and len(pivots) == 7, "fixed slice")
    complement = [h[i] for i in pivots]
    inverse = g.extract(pivots, pivots).inv()

    @lru_cache(None)
    def powers(ids):
        out = {ZERO: 1}
        for j in ids:
            out = multiply(out, ker[j])
        return out

    @lru_cache(None)
    def covector(i, j):
        return sp.Matrix([pair(v, powers((i, j))) for v in complement])

    for ids in combinations_with_replacement(range(3), 3):
        check(evaluate(powers(ids)) == 0, ("cubic", ids))

    second = sp.Matrix.hstack(*(covector(i, j)
                                for i, j in combinations_with_replacement(range(3), 2)))
    check(second.rank() == 6, "independent quadratic displacements")
    for i, j in combinations_with_replacement(range(3), 2):
        sol = inverse*covector(i, j)
        correction = {e: f*c for f, v in zip(sol, complement) for e, c in v.items()}
        # Check the solved equations in the entire 426-dimensional slice.
        check(all(pair({e: 1}, correction) == pair({e: 1}, powers((i, j)))
                  for e in monomials), ("quadratic correction", i, j))

    def contraction(i, j, k, l):
        return (covector(i, j).T*inverse*covector(k, l))[0]

    for i, j, k, l in combinations_with_replacement(range(3), 4):
        correction = (contraction(i, j, k, l)+contraction(i, k, j, l)
                      + contraction(i, l, j, k))
        check(evaluate(powers((i, j, k, l))) == correction, ("quartic", i, j, k, l))
    print("Ranks 423, 15 and 6, three kernel vectors, 10 cubic and 15 corrected quartic terms verified.")


if __name__ == "__main__":
    reduced_terms()
