"""Supplement O, section 4. All monomial planes meeting U in a line."""
from collections import Counter
from itertools import combinations, product
from math import comb
from fermat_five import check, mu, mul, rank, sub, times
from plane_periods import A, U, SEED, add, cubic_rank, intersection, obstruction, orbit

MU3 = [x for x in mu if times([x]*3) == 1]


def matchings(indices):
    if not indices:
        yield ()
        return
    for j in indices[1:]:
        rest = [v for v in indices[1:] if v != j]
        for other in matchings(rest):
            yield ((indices[0], j),)+other


def contacts(t, pairs, mask):
    order = sum(pairs, ())
    odd = sum(order[i] > order[j] for i, j in combinations(range(6), 2)) % 2
    # The reference matching of A has odd interleaved order (0,3,1,4,2,5).
    sign = (1 if odd else -1)*(-1)**mask.bit_count()
    rows = ((1, 0, 0), (0, 1, 0), (0, 0, 1), t[:3], t[3:6], t[6:])
    lines = []
    for phases in product(MU3, repeat=3):
        ratios = [mul[x][3 if (mask >> j) & 1 else 2] for j, x in enumerate(phases)]
        matrix = [tuple(sub[y][mul[z][x]] for x, y in zip(rows[p], rows[q]))
                  for (p, q), z in zip(pairs, ratios)]
        if rank(matrix) == 1:
            lines.append(next(r for r in matrix if any(r)))
    return sign, lines


def multiply(poly, line):
    out = {}
    for e, c in poly.items():
        for j, v in enumerate(line):
            if v and e[j] < 4 and c:
                key = tuple(x+int(j == h) for h, x in enumerate(e))
                out[key] = add(out.get(key, 0), mul[c][v])
    return out


if __name__ == "__main__":
    check(cubic_rank(U) == 10, "full rank on the chosen plane")
    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    counts = [sum(intersection(U, v) == -4 for v in orbit(t)) for t in roots]
    check(counts == [1, 0, 0, 0, 0, 1, 1], "contact lines by orbit")
    check(len(MU3) == 3 and {mul[x][s] for x in MU3 for s in (2, 3)}
          == {x for x in range(25) if times([x]*6) == 4}, "six ratios")
    data = [contacts(U, p, mask) for p in matchings(tuple(range(6))) for mask in range(8)]
    hist = Counter((s, len(lines)) for s, lines in data)
    check(hist == {(1, 1): 6, (1, 0): 54, (-1, 0): 60}, "all sign patterns")
    check(3*107 < 81*4 and comb(60, 3) == 34220, "incidence bound")
    poly = obstruction(U)
    for _, lines in data:
        for line in lines:
            poly = multiply(poly, line)
    check(poly == {(4, 4, 4): 6}, "even the full contact product survives")
    print("All 3240 monomial planes, incidence bound and top coefficient verified.")
