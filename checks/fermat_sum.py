"""Recover a minimal sum of three sextic CI classes from its period tensor."""
from itertools import combinations, product
from math import prod

import sympy as sp

from fermat_five import check

# Pairs (a,b) denote a+b*z with z^2=z-1. All transforms are integral before
# the single division by 6^3. Indices of the observable tensor start at zero.
ROOTS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
INDICES = list(product(range(5), repeat=3))
SETS = [a for a in combinations(range(6), 3) if 0 in a]


def add(*values):
    return tuple(map(sum, zip(*values)))


def mul(p, q):
    a, b = p
    c, d = q
    return a*c-b*d, a*d+b*c+b*d


def point(a):
    return sp.Matrix([int(i in a)-int(5 in a) for i in range(5)])


def synthesize(data):
    # Direct sum over all planes, independently of the inverse Fourier code.
    result = {}
    for e in INDICES:
        result[e] = add(*(mul((w, 0), ROOTS[sum((i+1)*s for i, s in zip(e, r)) % 6])
                          for w, a, b, c in data for r in product(a, b, c)))
    return result


def decode(values):
    for axis in range(3):
        def term(e, j):
            row = e[axis]
            src = e[:axis]+(j,)+e[axis+1:]
            factor = add(ROOTS[-row*(j+1) % 6], mul((-1, 0), ROOTS[-5*(j+1) % 6]))
            return mul(factor, values[src])
        values = {e: add(*(term(e, j) for j in range(5))) for e in INDICES}
    check(all(b == 0 for a, b in values.values()), "rational decoded tensor")
    return {e: sp.Rational(a, 216) for e, (a, b) in values.items()}


def recover(values):
    t = decode(values)
    slices = [sp.Matrix(5, 5, lambda i, j: t[i, j, k]) for k in range(5)]
    a, b = [sum((d**k*m for k, m in enumerate(slices)), sp.zeros(5)) for d in (2, 3)]
    rows, cols = a.T.rref()[1], a.rref()[1]
    check(len(rows) == len(cols) == 3, "rank-three pencil")
    # On im(a), L carries a column of a to the corresponding column of b.
    left = b[:, cols]*a.extract(rows, cols).inv()
    candidates = []
    for s in SETS:
        v = point(s)
        y = left*v.extract(rows, [0])
        if y != sp.zeros(5, 1) and v.row_join(y).rank() == 1:
            candidates.append(s)
    check(len(candidates) == 3, "three distinguished eigenlines")
    x = sp.Matrix.hstack(*(point(s) for s in candidates))
    inverse = x.extract(rows, range(3)).inv()
    parts = [inverse*m.extract(rows, range(5)) for m in slices]
    result = []
    for n, s in enumerate(candidates):
        m = sp.Matrix.hstack(*(p[n, :].T for p in parts))
        i, j = next((i, j) for i in range(5) for j in range(5) if m[i, j])
        v, = [v for v in SETS if point(v).row_join(m[:, j]).rank() == 1]
        w, = [w for w in SETS if point(w).row_join(m[i, :].T).rank() == 1]
        factor = m[i, j]/(point(v)[i]*point(w)[j])
        check(m == factor*point(v)*point(w).T, "second and third factors")
        result.append((factor, s, v, w))
    check(synthesize(result) == values, "all 125 input moments")
    return result


def rank_mod(rows, p):
    basis = {}
    for row in rows:
        v = [i % p for i in row]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in basis:
                scale = pow(v[j], -1, p)
                basis[j] = [i*scale % p for i in v]
                break
            v = [(i-v[j]*a) % p for i, a in zip(v, basis[j])]
    return len(basis)


def middle(values):
    # Reduce the integral moments, not the output of the decomposition.
    p, z = 97, 36
    check((z*z-z+1) % p == 0, "sixth root")
    t = {e: (a+z*b) % p for e, (a, b) in values.items()}
    lower = upper = 0
    for ds in INDICES:
        if sum(ds) != 6:
            continue
        left = list(product(*(range(d+1) for d in ds)))
        right = list(product(*(range(5-d) for d in ds)))
        block = [[t[tuple(a+b for a, b in zip(x, y))] for y in right] for x in left]
        lower += rank_mod(block, p)
        upper += min(len(left), len(right), 3*prod(min(d+1, 5-d) for d in ds))
    check(lower == upper == 297 and lower > 2*141, "minimum length certificate")
    print("Middle rank, modular lower and characteristic-zero upper:", lower, upper)


if __name__ == "__main__":
    fixture = [(1, (0, 2, 5), (0, 2, 5), (0, 1, 4)),
               (7, (0, 1, 4), (0, 1, 4), (0, 2, 5)),
               (-11, (0, 3, 4), (0, 1, 2), (0, 3, 5))]
    observed = synthesize(fixture)
    recovered = recover(observed)
    check(sorted(recovered) == sorted(fixture), "recovered factors and weights")
    print("Recovered weighted cubic intersections:", recovered)
    middle(observed)
    print("Fermat three-summand recovery and minimal length verified.")
