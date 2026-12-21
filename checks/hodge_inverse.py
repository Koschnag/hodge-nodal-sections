"""Inverse period tests and product-space controls. All arithmetic is exact."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product, permutations
from math import comb, prod

import sympy as sp

from fermat_five import check
from nodal_quadric import COEFF, JINV, LAM, TYPES, evaluate, exponents

# The full class is specified by its period table in fixed coordinates.
# Group the exponents within pairs. We use no input quadric in the kernels.
Q = sp.Rational
TABLE = {(0, 2, 4): -Q(1, 96), (0, 3, 3): -Q(1, 336),
         (1, 1, 4): -Q(3, 112), (1, 2, 3): Q(3, 224), (2, 2, 2): -Q(3, 112)}


def char(e):
    return tuple((a-b) % 6 for a, b in zip(e[::2], e[1::2]))


def diagonal(e):
    return tuple((a-e[0]) % 6 for a in e)


@lru_cache(None)
def period(e):
    if any(char(e)):
        return sp.Integer(0)
    local = [min(a, b) for a, b in zip(e[::2], e[1::2])]
    shift = sum(abs(a-b)//6 for a, b in zip(e[::2], e[1::2]))
    m = [a+shift for a in local]
    check(sum(m) == 6, "total pair degree")
    if max(m) >= 5:
        i = m.index(max(m))
        m = [v+(-4 if i == j else 2) for j, v in enumerate(m)]
        shift += 2
    return Q(5, 3)**shift*TABLE[tuple(sorted(m))]


def compare_nodes():
    # Separate cross-check from the known 432-node construction.
    reps = [(j, d) for j, data in enumerate(TYPES) for d in set(permutations(data))
            if not j or next(p for p, _ in d if p) == 1]
    count = 0
    for e in exponents(6, 12):
        if any(char(e)):
            continue
        via_nodes = -sum(Q(COEFF[j]*(6**sum(t != 0 for t, _ in d)//2),
                           4*JINV[j]*LAM[j])*evaluate(e, d) for j, d in reps)
        check(period(e) == via_nodes, "moments agree")
        count += 1
    print(f"Checked {count} invariant degree-twelve monomial values against nodes.")


def blocks(k):
    groups = defaultdict(list)
    for e in exponents(6, k):
        groups[char(e)].append(e)
    return groups


def moment_ranks(k):
    left, right = blocks(k), blocks(12-k)
    ranks = [0, 0]
    recovered = []
    for c, rows in left.items():
        cols = right[tuple((-v) % 6 for v in c)]
        data = [[tuple(x+y for x, y in zip(a, b)) for b in cols] for a in rows]
        m = sp.Matrix([[period(e) for e in row] for row in data])
        g = sp.Matrix([[0 if any(diagonal(e)) else period(e) for e in row] for row in data])
        ranks[0] += m.rank()
        ranks[1] += g.rank()
        if k == 2:
            for v in m.T.nullspace():
                recovered.append({a: t for a, t in zip(rows, v) if t})
    if k == 2:
        expected = {tuple(int(j//2 == i) for j in range(6)): 1 for i in range(3)}
        check(recovered == [expected], "unique quadratic kernel")
        check(ranks == [20, 21], "projection loses quadratic kernel")
    if k == 6:
        check(ranks[0] == 300 and comb(11, 5)-36-ranks[0] == comb(9, 5),
              "full period tangent rank")
    return tuple(ranks)


def orbit():
    groups = defaultdict(list)
    for m in product(range(5), repeat=6):
        if sum(m) % 6 == 0:
            groups[diagonal(m)].append(sum(m)//6)
    pure = sum(len(v) for v in groups.values() if set(v) == {2})
    check(pure == 1170, "pure summands")
    hit = set()
    for m in TABLE:
        e = tuple(a for a in m for _ in range(2))
        check(period(e) != 0, "orbit seed")
        hit.update(diagonal(u) for u in set(permutations(e)))
    extra = {c for c in hit if set(groups[c]) != {2}}
    typ = Counter(tuple(sorted(groups[c])) for c in extra)
    check(typ == {(0, 1, 2, 3, 4): 1, (1, 2, 3): 90, (1, 2, 2, 3): 15},
          "additional character supports")
    check(pure+len(extra) == 1276, "primitive lower bound")
    print("Non-pure character hits 1 + 90 + 15. Combined lower bound 1276.")


def transport():
    from horizontal import BASIS, INITIAL, canonical
    table = {e: Q(r.numerator, r.denominator)
             for e, r in zip(BASIS, INITIAL) if sum(e) == 12}
    middle = [e for e in product(range(5), repeat=6) if sum(e) == 12]
    for e in middle:
        target = table.get(canonical(e), 0)
        if e == (2,)*6:
            got = sp.Integer(1)
        elif set(e) in ({0, 3}, {1, 4}):
            exceptional = 0 if 0 in e else 4
            i, j = [a for a, b in enumerate(e) if b == exceptional]
            coeff = 1 if i//3 == j//3 else -Q(1, 3)
            key = (0, 3, 3) if exceptional == 0 else (1, 1, 4)
            got = coeff*TABLE[key]/TABLE[2, 2, 2]
        else:
            got = sp.Integer(0)
        check(got == target, "transported moment")
    check(len(middle) == 1751 and len(table) == 5, "middle coverage")
    check(Q(41553, 8)/456 == Q(27, 8)**2, "relative square scale")
    print("All 1751 normalized middle values agree with the marked class in R.")


def product_grid(p, m):
    # The p equations f_i=y_i^m-y_0^m give a grid of m^p points.
    # Split the evaluation map by characters of (mu_m)^p.
    top = p*m-p-1
    chars = list(product(range(m), repeat=p))
    visible = [a for a in chars if sum(a) <= top]
    missing = (m-1,)*p
    check(set(chars).difference(visible) == {missing}, "single missing character")
    check(len(visible) == m**p-1, "adjoint rank")
    # At (1,y), the mixed derivative has first row zero and remaining
    # row i given by (-m,0,...,m*y_i^(m-1),...,0).
    # In the quotient by y_i^m=1, adj(B) should equal mu*y*x^T.
    ys = sp.symbols(f"y1:{p+1}")
    b = sp.zeros(p+1)
    for i, t in enumerate(ys, start=1):
        b[i, 0], b[i, i] = -m, m*t**(m-1)
    mu = m**p*prod(t**(m-1) for t in ys)
    diff = b.adjugate()-mu*sp.Matrix((1,)+ys)*sp.eye(p+1)[0, :]
    ideal = sp.groebner([t**m-1 for t in ys], *ys)
    check(all(ideal.reduce(a)[1] == 0 for a in diff), "normalized cofactors")
    print(f"P^{p} x P^{p}, m={m}: {m**p} nodes, rank {len(visible)}, extra rank 1.")


if __name__ == "__main__":
    pairs = [moment_ranks(k) for k in range(7)]
    check(pairs == [(1, 1), (6, 6), (20, 21), (50, 56), (105, 126), (190, 246), (300, 306)],
          "full and invariant ranks")
    print("Full and averaged moment ranks by degree:", pairs)
    compare_nodes()
    orbit()
    transport()
    for params in ((2, 3), (2, 5), (3, 3), (4, 3), (5, 3)):
        product_grid(*params)
    print("Inverse moment, tangent, orbit and product-grid arithmetic verified.")
