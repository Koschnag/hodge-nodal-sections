"""Exact necessary conditions on a sum giving the invariant primitive line."""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd, isqrt

from fermat_five import check
from nodal_quadric import exponents
from three_summands import hilbert


def top_quotient():
    # Modulo the 321 monomials, reduce x_i^5 to (5/3) times the other variables.
    def killed(t):
        a, b, c = sorted(t, reverse=True)[:3]
        return a >= 3 and b >= 2 and c >= 1

    def reduce_row(t):
        seen = set()
        while not killed(t) and max(t) >= 5:
            check(t not in seen, "terminating selected path")
            seen.add(t)
            i = t.index(max(t))
            t = tuple(n-5 if j == i else n+1 for j, n in enumerate(t))
        return None if killed(t) else t

    rows = list(exponents(6, 12))
    check(len(rows) == 6188 and {reduce_row(t) for t in rows} == {None, (2,)*6},
          "degree-twelve spanning calculation")
    # Relations are e_t - (5/3)e_u. Check the surviving component is consistent.
    weights = {(2,)*6: 0}
    todo = list(weights)
    while todo:
        t = todo.pop()
        check(not killed(t), "surviving component misses the monomial ideal")
        for i, step in product(range(6), (-1, 1)):
            u = tuple(n+step*(-5 if i == j else 1) for j, n in enumerate(t))
            if min(u) < 0:
                continue
            value = weights[t]-step
            if u in weights:
                check(weights[u] == value, "Jacobian ratio")
            else:
                weights[u] = value
                todo.append(u)
    print("Degree-twelve quotient dimension 1, nonzero monomials:", len(weights))


def types():
    data = {}
    for a, b, c in combinations_with_replacement((1, 2, 3), 3):
        h = hilbert((a, b, c, 6-a, 6-b, 6-c))
        deg = a*b*c
        normal = a*b+b*c+a*c-6*(a+b+c)+36
        square = 24*deg*normal-4*deg*deg
        bound = isqrt(square//19)
        # Reversing the primitive part preserves the integral degree-d lift
        # precisely when 3 divides d. Keep BOTH signs in every other case.
        indices = tuple(n for n in range(-bound, bound+1)
                        if (n-deg) % 2 == 0 and (deg % 3 or n >= 0))
        data[f"{a}{b}{c}"] = (deg, square, indices, h)
    return data


DATA = types()


def candidates():
    ranks = (1, 6, 21, 56, 126, 246, 306)
    caps = {}
    for t in combinations_with_replacement(DATA, 3):
        if sorted(i[0] for i in t) == ["1", "2", "2"]:
            continue
        if all(sum(DATA[i][3][k] for i in t) >= r for k, r in enumerate(ranks)):
            caps[t] = (sum(DATA[i][3][6] for i in t)-306)//2
    check(len(caps) == 27 and {t: r for t, r in caps.items() if r < 2} ==
          {("222", "222", "233"): 0, ("123", "223", "333"): 1}, "small images")
    return [t for t, r in caps.items() if r >= 2]


@lru_cache(None)
def mixed(i, j):
    d, q, n = i
    e, r, m = j
    limit = isqrt((q-19*n*n)*(r-19*m*m)-1)
    return range(-limit+((limit-4*d*e-19*n*m) % 24), limit+1, 24)


def records(t):
    for ns in product(*(DATA[i][2] for i in t)):
        if not any(ns) or any(t[i] == t[i+1] and ns[i] > ns[i+1] for i in (0, 1)):
            continue
        x, y, z = [DATA[i][:2]+(n,) for i, n in zip(t, ns)]
        a, b, c = [q-19*n*n for _, q, n in (x, y, z)]
        if min(a, b, c) <= 0:
            continue
        for d in mixed(x, y):
            for e in mixed(x, z):
                disc = (a*b-d*d)*(a*c-e*e)
                k = isqrt(disc)
                if k*k != disc:
                    continue
                for num in (d*e+k, d*e-k):
                    if num % a:
                        continue
                    f = num//a
                    if f not in mixed(y, z):
                        continue
                    cof = (d*f-b*e, d*e-a*f, a*b-d*d)
                    if not all(cof):
                        continue
                    common = gcd(*cof)
                    p = tuple(v//common for v in cof)
                    s = sum(i*j for i, j in zip(p, ns))
                    degree = sum(i*DATA[j][0] for i, j in zip(p, t))
                    if not s or s % 144 or degree % 6:
                        continue
                    check(all(sum(i*j for i, j in zip(p, row)) == 0
                              for row in ((a, d, e), (d, b, f), (e, f, c))), "kernel")
                    yield ns, (a, b, c, d, e, f), p, s//144


def main():
    top_quotient()
    remaining = candidates()
    check(len(remaining) == 25, "remaining types")
    check(max(max(r[2]) for r in DATA.values()) == 11 and 13*11 < 144, "weight bound")
    heights = {}
    for t in remaining:
        rows = list(records(t))
        heights[t] = min(max(map(abs, row[2])) for row in rows)
        print(" ".join(t), "records", len(rows), "minimum height", heights[t], flush=True)
    check(min(heights.values()) == 7 and [t for t in remaining if heights[t] == 7] ==
          [("223", "223", "223"), ("223", "333", "333")], "coefficient height")
    print("Invariant triple and integral coefficient arithmetic verified.")


if __name__ == "__main__":
    main()
