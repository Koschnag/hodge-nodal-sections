"""Finite controls for the arbitrary-dimensional Fermat transfer argument."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import factorial, prod

from fermat_five import check


@lru_cache(None)
def matchings(indices):
    if not indices:
        return ((),)
    result = []
    for j in range(1, len(indices)):
        for t in matchings(indices[1:j]+indices[j+1:]):
            result.append(((indices[0], indices[j]),)+t)
    return tuple(result)


def phase_test(d):
    # A complete one-pair change must eliminate exactly the wrapped exponents.
    for a, b in product(range(d), repeat=2):
        c = (a+b) % d
        if c == d-1:
            continue
        tests = [t for t in range(d-1-c) if (1+b+t) % d == 0]
        check(bool(tests) == (a+b >= d), "phase transfer")
        if tests:
            check(tests == [d-1-b], "unique phase exponent")


def switch_test(d):
    # The two rulings of ZW = c XY share a coefficient test exactly when
    # a compatible assignment exists for all four pairs across the partition.
    D = d-2
    count = 0
    for a, b, c, e in product(range(D+1), repeat=4):
        if max(a+c, a+e, b+c, b+e) > D:
            continue
        t = max(c, e)
        inc = (D-t-a, D-t-b, t-c, t-e)
        check(min(inc) >= 0 and sum(inc) == 2*D-a-b-c-e, "common monomial")
        check(a+inc[0] == b+inc[1] == D-t and c+inc[2] == e+inc[3] == t,
              "both ruling phases cancel internally")
        count += 1
    return count


def connected(weights, D):
    def allowed(pair):
        i, j = pair
        return weights[i]+weights[j] <= D

    schemes = [m for m in matchings(tuple(range(len(weights)))) if all(map(allowed, m))]
    greedy = all(weights[j]+weights[-1-j] <= D for j in range(len(weights)//2))
    check(greedy == bool(schemes), "pairability")
    if not schemes:
        return False

    # Neighbors have all but two pairs in common. Verify connectivity via
    # an independent walk through shared partial matchings.
    buckets = {}
    parent = list(range(len(schemes)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for j, pairs in enumerate(schemes):
        for a in range(len(pairs)):
            for b in range(a+1, len(pairs)):
                key = pairs[:a]+pairs[a+1:b]+pairs[b+1:]
                i = buckets.setdefault(key, j)
                parent[find(j)] = find(i)
    check(len({find(j) for j in range(len(schemes))}) == 1, "quadric connectivity")
    return True


def dimensions(r, d):
    D = d-2
    level = r*D-d
    total = available = 0
    for w in combinations_with_replacement(range(D+1), 2*r):
        if sum(w) != level:
            continue
        mult = factorial(2*r)//prod(factorial(k) for k in Counter(w).values())
        total += mult
        if connected(w, D):
            available += mult
    return total, available


def main():
    for d in range(3, 17):
        phase_test(d)
        check(switch_test(d) > 0, "quadric test")
    rows = [(2, 3), (2, 4), (3, 3), (3, 4), (3, 5), (3, 6), (3, 7), (3, 9),
            (4, 3), (4, 4), (4, 8), (5, 5)]
    values = [dimensions(r, d) for r, d in rows]
    expected = [(0, 0), (1, 1), (1, 1), (21, 21), (120, 120), (426, 426),
                (1161, 1161), (5432, 5426), (8, 8), (266, 266),
                (154645, 153973), (44803, 44803)]
    check(values == expected, "total and pairable monomials")
    print("Twelve cases including 426/426 in (r,d)=(3,6) and 5426/5432 in (3,9).")
    print("Fermat phase, quadric and matching controls verified.")


if __name__ == "__main__":
    main()
