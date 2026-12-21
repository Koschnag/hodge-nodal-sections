"""Supplement P. Signed character projections and finite crystalline tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial
from fermat_five import bar, check, dot, inverse, mul, times
from plane_periods import A, SEED, add, determinant, intersection, orbit
from five_period import M, N, residue


def flip(t, s):
    return tuple(times([s[i+3], t[3*i+j], s[j]]) for i, j in product(range(3), repeat=2))


def projections():
    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    blocks = [orbit(t) for t in roots]
    cycle = sorted(set.union(*blocks))
    check(len(cycle) == 405, "support")
    sums = {}
    for s in product((1, 4), repeat=6):
        if s[0] != 1:
            continue
        sums[s] = sum(len(block)*sum(intersection(flip(t, s), w) for w in cycle)
                      for t, block in zip(roots, blocks))
    check(sums[(1,)*6] == 45927, "self-pairing")
    check(Q(sum(u for s, u in sums.items() if s.count(4) % 2 == 0), 16)
          == Q(405**2, 6)+Q(19*81**2, 24), "trivial sign character")
    norms = {}
    for i, j in combinations(range(6), 2):
        weighted = [(s, u if s[i] == s[j] else -u) for s, u in sums.items()]
        even = sum(u for s, u in weighted if s.count(4) % 2 == 0)
        odd = sum(u for s, u in weighted if s.count(4) % 2 == 1)
        norms[i, j] = Q(even-odd, 32), Q(even+odd, 32)
        scale = 9 if i//3 == j//3 else 1
        check(norms[i, j] == (Q(scale*1215, 16), Q(scale*2187, 16)), "two norms")
    check(sum(sum(v) for v in norms.values()) == Q(107163, 8), "residual square")
    print("Paired contributions", Counter(norms.values()))


def trace_of_monomial(t, powers):
    rows = ((1, 0, 0), (0, 1, 0), (0, 0, 1), t[:3], t[3:6], t[6:])
    poly = {(0,)*3: 1}
    for b, power in zip(rows, powers):
        for _ in range(power):
            nxt = {}
            for f, z in poly.items():
                for k, v in enumerate(b):
                    if f[k] >= 4 or not v:
                        continue
                    m = tuple(a+int(h == k) for h, a in enumerate(f))
                    nxt[m] = add(nxt.get(m, 0), mul[z][v])
            poly = nxt
    return mul[poly.get((4,)*3, 0)][inverse[bar[determinant(t)]]]


def units():
    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    weights = [len(orbit(t)) % 5 for t in roots]

    def value(powers):
        return dot(weights, [trace_of_monomial(t, powers) for t in roots])

    b2 = value((2,)*6)
    check(b2 != 0, "central unit")
    for i, j in combinations(range(6), 2):
        b3 = value(tuple(0 if k in (i, j) else 3 for k in range(6)))
        check(b3 == (2 if i//3 == j//3 else 1), "pair unit")
    print("Central trace factor", b2, "and pair factors 2 and 1")


def factor(j):
    acc, rising = Q(0), Q(1)
    for r in range(101):
        coeff = sum(Q(5**i, factorial(j+5*i)*factorial(r-i)) for i in range(r+1))
        acc += rising*coeff
        rising *= Q(6*r+j+1, 6)
    return residue(acc)


def coefficient(j):
    total = Q(0)
    for r in range(16):
        n = 6*r+j
        reduction = Q(1)
        for initial in (3, 3, 0, 0, 0, 0):
            for k in range(n+initial, 5, -6):
                reduction *= Q(k-5, 6)
        total += reduction*Q(10**n, factorial(n))
    return total


def transport():
    check(N == 60 and 25*(64+3+4) <= 4*444 and 3*96 > 4*(N+1), "tail bounds")
    f = [factor(j) for j in range(5)]
    al = [(f[(j+3) % 6]**2*f[j]**4) % M for j in (0, 1, 3, 4)]
    check(al[0]*al[3] % M == al[1]*al[2] % M == 1, "paired factors")
    check([x % 25 for x in al] == [6, 16, 11, 21], "units")
    c0, c1 = Q(5, al[0]), Q(-1, al[1])
    u = residue((coefficient(3)+c1*coefficient(1))/5)
    v = residue((coefficient(4)+c0*coefficient(0))/5)
    check(u % 5 and v % 5, "scaled row")
    r = (-u*pow(v, -1, M)) % M
    check(r % 25 == 7 and (u+r*v) % M == 0, "ratio and sign")
    check((9*al[1]*r*r-al[0]) % M == 0, "square before multiplying by 5")
    check(residue(-c0/c1*r*r-Q(5, 9)) == 0, "ratio of norms")
    print("Pair test modulo 5^60 passed. See Supplement T for the separate exact argument.")


if __name__ == "__main__":
    projections()
    units()
    transport()
