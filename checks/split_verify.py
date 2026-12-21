"""Supplement AD. Check the supplied cubic triples and the obstruction.

This program reads the saved catalogue directly. It does not import the
search program or certify completeness of the enumeration.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from fermat_five import A, bar, check, dot, inverse, mul, sub, times
from plane_periods import SEED, add, determinant, orbit
from split_minimum import MU, frames, projection, third
from split_planes import X, sextic

ONE = (1, 0)
ZERO = (0, 0)
CUBICS = list(combinations_with_replacement(range(6), 3))
E = (1, 0, 0, 0, 1, 0, 0, 0, 1)


def multiply(p, q):
    a, b = p
    c, d = q
    return a*c-b*d, (a-b)*d+b*c


def lift():
    # The entries of sqrt(3)*L for physical graphs y=Lx are either zero,
    # sixth roots of unity or i*sqrt(3) times such a root. Decode by reduction.
    out = {0: ZERO}
    w = (0, 1)
    for scale in [ONE, (1, 2)]:
        for s in (1, -1):
            v = tuple(s*a for a in scale)
            for _ in range(3):
                j = add(v[0] % 5, mul[v[1] % 5][12])
                out[j] = v
                v = multiply(v, w)
    check(len(out) == 13, "lift ambiguity")
    return out


DIGITS = lift()


def substitute(forms, g):
    linear = [[(int(i == j), 0) for i in range(3)] for j in range(3)]
    y = [DIGITS[times([10, 2, t])] for t in g]
    linear += [y[i:i+3] for i in (0, 3, 6)]

    @lru_cache(None)
    def monomial(code):
        if not code:
            return {(): ONE}
        out = {}
        for j, a in enumerate(linear[code[-1]]):
            if a == ZERO:
                continue
            for b, c in monomial(code[:-1]).items():
                key = tuple(sorted(b+(j,)))
                u, v = multiply(a, c)
                i, k = out.get(key, ZERO)
                out[key] = (u+i, v+k)
        return out

    for f in forms:
        result = Counter()
        for code, a in zip(CUBICS, f):
            if a == ZERO:
                continue
            for b, c in monomial(code).items():
                u, v = multiply(a, c)
                result[b, 0] += u
                result[b, 1] += v
        check(not any(result.values()), "cubic misses a graph")


def finite_projection(forms):
    # Rows are f(0,z) times quartic monomials, and their omega multiples.
    monomials = list(combinations_with_replacement((3, 4, 5), 7))
    rows = []
    for quartic in combinations_with_replacement((3, 4, 5), 4):
        for f in forms:
            row = [ZERO]*36
            for indices, c in zip(CUBICS, f):
                if indices[0] >= 3:
                    row[monomials.index(tuple(sorted(indices+quartic)))] = c
            rows.append([x for pair in row for x in pair])
            rows.append([x for a, b in row for x in (-b, a-b)])
    check(DomainMatrix.from_list_sympy(90, 72, rows).rank() == 72, "projection center")


def diamond():
    triples = list(combinations_with_replacement(X, 3))
    r = sextic(X)
    mat = sp.Matrix([[sp.diff(r, *a, *b) for a in triples] for b in triples])
    check(mat.rank() == 8, "third catalecticant")


def matmul(a, b):
    return tuple(dot(a[3*i:3*i+3], b[j::3]) for i, j in product(range(3), repeat=2))


def inv(g):
    return tuple(bar[g[j*3+i]] for i, j in product(range(3), repeat=2))


def orientations():
    ts = [E]
    for k in MU:
        ts.append(tuple(times([inverse[mul[2][10]], MU[(i*j) % 3], k if j == 0 else 1])
                        for i, j in product(range(3), repeat=2)))
    for r, s, sign, k in product(ts, ts, (1, 4), MU):
        a = tuple(times([sign, x, k if j < 3 else 1]) for j, x in enumerate(r))
        yield a, inv(s)


def term_on_graph(t, indices):
    """Expand a sextic after restriction in F_25[x]/(x_0^5,x_1^5,x_2^5)."""
    linear = E+t
    poly = {(0, 0, 0): 1}
    for i in indices:
        nxt = {}
        for e, v in poly.items():
            for j in range(3):
                c = linear[3*i+j]
                if c and e[j] < 4:
                    a = tuple(r+int(k == j) for k, r in enumerate(e))
                    nxt[a] = add(nxt.get(a, 0), mul[v][c])
        poly = nxt
    return poly


def tests(t):
    # U sums within blocks, W across blocks, M is the product.
    u, w, m = {}, {}, term_on_graph(t, range(6))
    for j, k in combinations(range(6), 2):
        dest = u if j//3 == k//3 else w
        for e, v in term_on_graph(t, [j, k]*3).items():
            dest[e] = add(dest.get(e, 0), v)
    h = {e: mul[2][sub[u.get(e, 0)][m.get(e, 0)]] for e in set(u) | set(m)}
    return tuple(mul[determinant(t)][dot(h.values(), [p.get(tuple(4-r for r in e), 0)
                                                       for e in h])]
                 for p in (u, w, m))


def total(rows):
    vals = [0, 0, 0]
    for row in rows:
        vals = [add(x, y) for x, y in zip(vals, row)]
    return tuple(vals)


def main():
    diamond()
    gs = set(frames())
    data = json.loads(Path(__file__).with_name("split_cubics.json").read_text())
    check(len(data) == 42 and len(gs) == 1296, "input size")
    configs = []
    for obj in data:
        graphs = [tuple(g) for g in obj["graphs"]]
        forms = [[tuple(c) for c in f] for f in obj["cubics"]]
        check(len(set(graphs)) == len(graphs) == 27 and
              len(forms) == 3 and all(len(f) == 56 for f in forms) and
              all(len(z) == 2 and all(type(v) is int for v in z) for f in forms for z in f),
              "catalogue shape")
        for g in graphs:
            check(tuple(mul[2][x] for x in g) in gs, "graph outside classified set")
            substitute(forms, g)
        finite_projection(forms)
        configs.append([tuple(mul[2][x] for x in g) for g in graphs])
    print("42 nets, 1134 graph substitutions and 42 degree-seven ranks verified.")

    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    start = [orbit(t) for t in roots]
    old = set.union(*start)
    coords, _ = projection(gs, start)
    # Check all plane values directly, including constancy on each H3 orbit.
    periods = {g: tests(g) for g in gs}
    check(all(len({periods[g] for g in block}) == 1 for block in start), "orbit traces")
    check(total(periods[g] for g in old) == total(periods[g] for g in third()) == (0, 0, 0),
          "flat controls")
    hist = Counter()
    vectors = set()
    for a, b in orientations():
        for fixed in configs:
            mapped = [matmul(matmul(a, g), b) for g in fixed]
            check(any(total(periods[g] for g in mapped)), "period zero requires further study")
            vector = tuple(map(sum, zip(*(coords[g] for g in mapped))))
            vectors.add(vector)
            hist[abs(sum(vector))] += 1
    check(hist == {1: 2790, 3: 1086, 9: 150, 27: 6} and len(vectors) == 26,
          ("projection totals", hist, len(vectors)))
    print("All 4032 orientations, two flat controls and the rank-eight obstruction verified.")


if __name__ == "__main__":
    main()
