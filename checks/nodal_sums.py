"""Fourier inversion and sharp support counts in the nodal orbit at F_10."""
from collections import Counter, defaultdict
from itertools import combinations, product

import sympy as sp

from fermat_five import check
from fermat_sum import ROOTS, add, mul
from hodge_inverse import TABLE, diagonal, period
from nodal_quadric import exponents


def pairings(labels):
    if not labels:
        yield ()
        return
    for j in range(1, len(labels)):
        for tail in pairings(labels[1:j]+labels[j+1:]):
            yield ((labels[0], labels[j]),)+tail


MATCH = list(pairings(tuple(range(6))))
GROUP = [(i, j, (-i-j) % 6) for i, j in product(range(2), range(6))]
TRIVIAL = (0,)*6
EDGES = {diagonal(tuple(3*int(i not in e) for i in range(6))): e
         for e in combinations(range(6), 2)}
MONOMIALS = list(exponents(6, 12))


def phase(m, g, key):
    return sum(t*key[a] for t, (a, _) in zip(g, m)) % 6


def dictionary():
    # Coefficients of each frequency on ALL monomials, including unbounded ones.
    blocks, owners = {}, defaultdict(list)
    for m in MATCH:
        perm = tuple(x for edge in m for x in edge)
        local = defaultdict(dict)
        for e in MONOMIALS:
            value = period(tuple(e[i] for i in perm))
            if value:
                local[diagonal(e)][e] = value
        check(len(local) == 12, "one full character basis")
        phases = {tuple(phase(m, g, k) for g in GROUP) for k in local}
        check(len(phases) == 12, "distinct characters")
        for key, block in local.items():
            check(blocks.setdefault(key, block) == block, "common block normalization")
            owners[key].append(m)
            for u, v in m:
                check(key[u] == key[v], "pair invariant")
            for g in GROUP:
                check(all(phase(m, g, key) == sum(r*e[v] for r, (_, v) in zip(g, m)) % 6
                          for e in block), "direct diagonal substitution")
    check(len(MATCH) == 15 and len(GROUP) == 12 and len(MONOMIALS) == 6188,
          "dictionary sizes")
    check(len(blocks) == 136 and len(owners[TRIVIAL]) == 15, "rank and constant")
    check(Counter(map(len, owners.values())) == {1: 120, 3: 15, 15: 1}, "overlaps")
    for k, edge in EDGES.items():
        check(owners[k] == [m for m in MATCH if edge in m], "edge frequency")
    return blocks, owners


def spectrum(weights, owners):
    return {k: add(*(mul((weights.get((m, g), 0), 0), ROOTS[phase(m, g, k)])
                     for m in ms for g in GROUP)) for k, ms in owners.items()}


def moments(coeffs, blocks):
    return {e: mul((value, 0), coeffs[k]) for k, block in blocks.items()
            if coeffs[k] != (0, 0) for e, value in block.items()}


def recover(values, blocks, owners):
    # Choose the first matching on overlaps, then apply the inverse transform.
    weights = defaultdict(lambda: (0, 0))
    for k, block in blocks.items():
        e, unit = next(iter(block.items()))
        c = mul((1/unit, 0), values.get(e, (0, 0)))
        m = owners[k][0]
        for g in GROUP:
            weights[m, g] = add(weights[m, g], mul(c, ROOTS[-phase(m, g, k) % 6]))
    check(all(b == 0 for a, b in weights.values()), "rational reconstruction")
    out = {t: sp.Rational(a, 12) for t, (a, b) in weights.items() if a}
    check(moments(spectrum(out, owners), blocks) == values, "all coefficients")
    return out


def packets(owners):
    out = []
    for m in MATCH:
        for i, j in product(range(2), repeat=2):
            gs = [g for g in GROUP if (g[0] % 2, g[1] % 2) == (i, j)]
            check(len(gs) == 3, "packet size")
            freq = spectrum({(m, g): sp.Rational(1, 3) for g in gs}, owners)
            row = {k: a for k, (a, b) in freq.items() if a or b}
            check(all(b == 0 for a, b in freq.values()), "real packet")
            check(row.pop(TRIVIAL) == 1, "packet mass")
            signs = {EDGES[k]: v for k, v in row.items()}
            check(signs == dict(zip(m, ((-1)**i, (-1)**j, (-1)**(i+j)))),
                  "edge signs")
            out.append((m, signs))
    return out


def minimal_averages(packs):
    # A vertex of degree one in the edge-vs-packet incidence forces weight 0.
    masks = [sum(1 << list(EDGES.values()).index(e) for e in m) for m, _ in packs]
    counts = Counter()
    for n in range(1, 5):
        for indices in combinations(range(60), n):
            once = many = 0
            for j in indices:
                many |= once & masks[j]
                once ^= masks[j]
            if once & ~many:
                continue
            chosen = [packs[j] for j in indices]
            mat = sp.Matrix([[1]*n]+[[row.get(e, 0) for _, row in chosen]
                                     for e in set().union(*(set(m) for m, _ in chosen))])
            solutions = sp.linsolve((mat, sp.eye(mat.rows)[:, 0]))
            for sol in solutions:
                if all(t != 0 for t in sol):
                    check(n == 4 and set(sol) == {sp.Rational(1, 4)}, "equal weights")
                    counts[tuple(sorted(Counter(m for m, _ in chosen).values()))] += 1
    check(counts == {(4,): 15, (2, 2): 90}, "all shortest averages")
    print("Minimum averaged support 12. All 105 choices:", dict(counts))


def marked(blocks, owners):
    # Use one matching per cross edge of the identity bijection, completed
    # within each side. Then correct using the three cyclic cross matchings.
    from horizontal import BASIS, INITIAL, canonical
    weights = {}
    for m in MATCH:
        cross = [(a, b-3) for a, b in m if a < 3 <= b]
        factor = 0
        if len(cross) == 1:
            factor = int(cross[0][0] == cross[0][1])
        elif len({(b-a) % 3 for a, b in cross}) == 1:
            factor = sp.Rational(-4 if cross[0][0] == cross[0][1] else -1, 3)
        if factor:
            for g in GROUP:
                if g[0] % 2 == g[1] % 2 == 0:
                    weights[m, g] = sp.Rational(factor, 3)
    spec = spectrum(weights, owners)
    check(len(weights) == 18 and spec[TRIVIAL] == (1, 0), "marked support")
    for k in blocks:
        expected = int(k == TRIVIAL)
        if k in EDGES:
            a, b = EDGES[k]
            expected = 1 if a//3 == b//3 else -sp.Rational(1, 3)
        check(spec[k] == (expected, 0), "all marked characters")
    values = moments(spec, blocks)
    table = {e: sp.Rational(t.numerator, t.denominator)
             for e, t in zip(BASIS, INITIAL) if sum(e) == 12}
    for e in MONOMIALS:
        if max(e) <= 4:
            target = table.get(canonical(e), 0)*TABLE[2, 2, 2]
            check(values.get(e, (0, 0)) == (target, 0), "independent marked table")
    # Any five packets covering 15 edges must be disjoint.
    partitions = [t for t in combinations(MATCH, 5) if len(set().union(*t)) == 15]
    check(partitions and all(any(len({a//3 == b//3 for a, b in m}) == 2 for m in t)
                             for t in partitions), "five packets cannot fit both magnitudes")
    print("Minimum marked support 18. Five-matching partitions excluded:", len(partitions))


if __name__ == "__main__":
    blocks, owners = dictionary()
    trial = {(m, g): (i*i+3*i-7) % 17-8 for i, (m, g) in enumerate(product(MATCH, GROUP))}
    observed = moments(spectrum(trial, owners), blocks)
    result = recover(observed, blocks, owners)
    print("Orbit rank 136. Exact reconstruction of mixed example with", len(result), "terms.")
    avg = {e: (period(e), 0) for e in MONOMIALS if not any(diagonal(e)) and period(e)}
    check(recover(avg, blocks, owners) == {(MATCH[0], g): sp.Rational(1, 12) for g in GROUP},
          "explicit average")
    minimal_averages(packets(owners))
    marked(blocks, owners)
    print("Nodal orbit inversion and shortest supports verified.")
