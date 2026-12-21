"""Fermat sextic, independent exact characteristic-zero orbit count for Supplement D."""
from itertools import permutations, product
from collections import Counter

import sympy as sp

from dwork import require


X = sp.symbols("x:6")
a, b, c, d, e, f = X
r = sp.Symbol("r")
I = sp.I


def red(v):
    # T^3-2 is irreducible over Q(i) by degree, hence gives a field.
    return sp.expand(sp.rem(sp.expand(v), r**3-2, r))


def pair(u, v):
    l = u-I*v
    return l, sp.div(u**6+v**6, l, u)[0]


def block(u, v, w):
    h = r*v*w
    return (u**2-h, u**4+u**2*h+h**2), v**3+w**3


def squares(u, v):
    return u+I*v, u-I*v


q, B = block(a, b, c)
q2, B2 = block(d, e, f)
models = {
    "planes": [pair(a, b), pair(c, d), pair(e, f)],
    "Aoki-Shioda": [q, squares(B, d**3), pair(e, f)],
    "type 3": [q, q2, squares(B, B2)],
}


def main():
    target = {m for m in product(range(5), repeat=6) if sum(m) == 12}
    require(len(target) == 1751, "Hilbert function")
    covered = set()
    budget = 1
    for (name, data), count in zip(models.items(), (1001, 720, 30)):
        require(red(sum(u*v for u, v in data)-sum(x**6 for x in X)) == 0,
                "Fermat identity "+name)
        jac = sp.Matrix([v for p in data for v in p]).jacobian(X)
        det = jac.det(method="domain-ge")
        support = {m for m, k in sp.Poly(det, *X).terms() if max(m) < 5 and red(k) != 0}
        require(support <= target, "residue degrees")
        patterns = Counter("".join(map(str, sorted(m))) for m in support)
        orbit = {v for m in {tuple(sorted(w)) for w in support} for v in permutations(m)}
        fresh = len(orbit-covered)
        print(name, "support", len(support), "orbit", len(orbit), "new", fresh)
        print(" ", sorted(patterns.items()))
        require(fresh == count, "orbit size "+name)
        covered.update(orbit)
        # Triple incidence applied separately in every binary slot.
        degrees = [sp.Poly(u, *X).total_degree() for u, _ in data]
        grouped = [3 if degree == 1 else degree for degree in degrees]
        require(all(2 <= j <= 3 for j in grouped), "grouped multidegree")
        budget += (6-min(grouped))*fresh
    require(covered == target, "all monomials")
    require(budget == 6004, "Fermat degree")
    print(f"All {len(target)} primitive (2,2) monomials, sufficient degree {budget}.")


if __name__ == "__main__":
    main()
