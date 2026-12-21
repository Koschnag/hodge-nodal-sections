"""Exact diagonal-invariant period test for a supplied complete-intersection surface.

The caller supplies a genuine codimension-three complete intersection in P5
with its defining ideal and a smooth degree-six Dwork equation in characteristic
zero. These geometric hypotheses must be certified for new inputs.
"""
from itertools import product
from math import prod

import sympy as sp

X = sp.symbols("x0:6")
M = prod(X)


def period_remainder(k, generators, partners, field=sp.QQ):
    if len(generators) != 3 or len(partners) != 3:
        raise ValueError("three defining equations and three partners required")
    if k ** 6 == 6 ** 6:
        raise ValueError("singular Dwork member")
    sextic = sum(x ** 6 for x in X) - k * M
    if sp.expand(sextic - sum(g * h for g, h in zip(generators, partners))) != 0:
        raise ValueError("factorization does not give the specified Dwork member")
    for g, h in zip(generators, partners):
        gp, hp = (sp.Poly(p, *X, domain=field) for p in (g, h))
        if (not gp.is_homogeneous or not hp.is_homogeneous
                or not 1 <= gp.total_degree() <= 5
                or gp.total_degree() + hp.total_degree() != 6):
            raise ValueError("invalid homogeneous factor degrees")
    basis = sp.groebner([*generators, *partners], *X, order="grevlex", domain=field)
    if not basis.is_zero_dimensional:
        raise ValueError("period ideal must be Artinian")
    return basis.reduce(M ** 2)[1]


def ternary_quartic(x, y, z):
    return sum(t ** 4 for t in (x, y, z)) - (x*y)**2 - (x*z)**2 - (y*z)**2


def controls():
    x, y, z, u, v, w = X
    p, q = x*y*z, u*v*w
    equations = [x*x+y*y+z*z, u*u+v*v+w*w, p-3*q]
    partners = [ternary_quartic(x, y, z), ternary_quartic(u, v, w), 3*p-q]
    first = period_remainder(10, equations, partners)
    second = period_remainder(10, [*equations[:2], partners[2]],
                              [*partners[:2], equations[2]])
    assert first == second == 0
    pairs = list(zip(X[::2], X[1::2]))
    equations = [a-sp.I*b for a, b in pairs]
    partners = [sum(a**(5-j) * (sp.I*b)**j for j in range(6)) for a, b in pairs]
    positive = period_remainder(0, equations, partners, sp.QQ.algebraic_field(sp.I))
    assert sp.expand(positive + (y*u*w)**4) == 0
    # The size of an intersection of pairing planes is controlled by how
    # many of their three ratios coincide. Sum over the diagonal group orbit.
    counts = [0, 0, 0, 0]
    for exponents in product(range(6), repeat=3):
        if sum(exponents) % 2 == 0:
            counts[exponents.count(0)] += 1
    intersection = [0, 1, -4, 21]
    orbit_pairing = sp.Rational(sum(a*b for a, b in zip(counts, intersection)), sum(counts))
    norm = orbit_pairing - sp.Rational(1, 6)
    assert counts == [62, 39, 6, 1] and norm == sp.Rational(1, 6)
    return first, second, positive, counts, norm


if __name__ == "__main__":
    print("X10, both surfaces; Fermat plane remainder; orbit counts; primitive norm")
    print(controls())
