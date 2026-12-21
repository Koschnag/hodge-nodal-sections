"""Two split-fiber tests for the proposed next run. See research/next-run.md."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import prod

import sympy as sp

from horizontal import BASIS, canonical, check
from plane_periods import A, SEED, hermitian, intersection, orbit


def compositions(d):
    for indices in combinations_with_replacement(range(6), d):
        yield tuple(indices.count(i) for i in range(6))


def shift(e, i, j):
    f = list(e)
    f[i] -= 3
    f[j] += 3
    return tuple(f)


def trace_table():
    # Supplement S fixes these values up to a common nonzero factor.
    table = dict(zip(BASIS[4:9], (-2, -sp.I/2, -sp.Rational(1, 2), -2*sp.I, sp.I)))
    keys = [e for e in compositions(12) if len({j % 3 for j in e}) == 1]
    pos = {e: i for i, e in enumerate(keys)}
    check(len(pos) == 148, "trace table size")
    matrix, rhs = sp.eye(len(keys)), sp.zeros(len(keys), 1)
    for e, i in pos.items():
        j = e.index(max(e))
        if e[j] <= 4:
            rhs[i, 0] = table[canonical(e)]
        else:
            for k in range(6):
                if k != j and k//3 == j//3:
                    matrix[i, pos[shift(e, j, k)]] -= 5
    val = dict(zip(keys, matrix.inv()*rhs))
    for e in keys:
        for j in range(6):
            if e[j] >= 5:
                check(val[e] == 5*sum(val[shift(e, j, k)] for k in range(6)
                                      if k != j and k//3 == j//3), "Jacobian relation")
    return val


def tangent():
    values = trace_table()
    for bound, size in [(4, 426), (6, 462)]:
        groups = defaultdict(list)
        for e in compositions(6):
            if max(e) <= bound:
                groups[tuple((x-e[0]) % 3 for x in e)].append(e)
        profile = Counter()
        for key, a in groups.items():
            b = groups[tuple(-x % 3 for x in key)]
            mat = sp.Matrix([[values[tuple(x+y for x, y in zip(e, f))] for f in b]
                             for e in a])
            profile[len(a), mat.rank()] += 1
        check(len(groups) == 81 and sum(n*c for (n, _), c in profile.items()) == size,
              "block count")
        check(sum(rank*c for (_, rank), c in profile.items()) == 423, "split period rank")
    t = sp.Symbol("t")
    values = []
    for degrees in combinations_with_replacement(range(1, 4), 3):
        h = prod(sum(t**j for j in range(d))*sum(t**j for j in range(6-d))
                 for d in degrees)
        values.append(sp.expand(h).coeff(t, 6))
    check(max(values) == 141, "complete intersection rank bound")


def pairs():
    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    blocks = [orbit(m) for m in roots]
    planes = set.union(*blocks)
    check(len(planes) == 405, "specialization")
    check(sum(len(block)*sum(intersection(m, n) for n in planes)
              for m, block in zip(roots, blocks)) == 45927, "square")
    tests = [((0, 0, 2, 1, 5, 0, 5, 1, 0), {0: 327, 1: 75, -4: 3}, 63),
             ((0, 17, 11, 18, 12, 7, 5, 10, 2), {0: 339, 1: 66}, 66)]
    for q, expected, number in tests:
        check(hermitian(q), "test plane on Fermat reduction")
        hist = Counter(intersection(q, m) for m in planes)
        check(hist == expected and sum(k*v for k, v in hist.items()) == number, "pairing")
    check((45927-423)//2 == 22752, "virtual dimension threshold")


if __name__ == "__main__":
    tangent()
    pairs()
    print("Split rank 423, complete intersection bound 141 and pairings 63, 66 verified.")
