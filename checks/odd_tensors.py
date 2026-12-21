"""Supplement I. Arithmetic checks only, no assumed determinant character."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt, prod

import numpy as np


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def trace(p, degree):
    # A row for each of the q possible sums, indexed by nonzero product.
    # Work in blocks of at most 32 sums or first entries.
    q = p**degree
    nu = next(k for k in range(2, p) if pow(k, (p-1)//2, p) == p-1)
    elements = np.arange(q, dtype=np.int64)
    lo, hi = elements % p, elements // p
    units = elements[1:]

    def mul(x, y):
        return ((lo[x]*lo[y]+nu*hi[x]*hi[y]) % p
                + p*((lo[x]*hi[y]+hi[x]*lo[y]) % p))

    def sub(x, y):
        return (lo[x]-lo[y]) % p + p*((hi[x]-hi[y]) % p)

    def blocks(a):
        for start in range(0, len(a), 32):
            yield a[start:start+32, None]

    # Inversion by conjugation and prime-field norm.
    reciprocal = np.array([0]+[pow(i, -1, p) for i in range(1, p)], dtype=np.int64)
    norm_inv = reciprocal[(lo**2-nu*hi**2) % p]
    inverse = (lo*norm_inv) % p + p*((-hi*norm_inv) % p)
    check(np.all(mul(units, inverse[units]) == 1), "field inverses")

    hist = np.zeros((2, q), dtype=np.int64)
    for x in blocks(units):
        xy = mul(x, units)
        for h in (0, 1):
            values = mul(xy, sub(sub(h, x), units))
            hist[h] += np.bincount(values.ravel(), minlength=q)
    hist[:, 0] = 0
    check(tuple(hist.sum(axis=1)) == ((q-1)*(q-2), (q-1)**2-(q-2)), "mass")
    scale = mul(mul(inverse, inverse), inverse)
    scale[0] = 1

    def rows(sums, products):
        return hist[(sums != 0).astype(np.int64), mul(scale[sums], products)]

    total = 0
    for s in blocks(elements):
        left = rows(s, units)
        right = rows(sub(10 % p, s), inverse[units])
        # Each histogram entry is at most (q-1)^2. This loose block
        # bound is not used for the sum. Each completed triple pair
        # gives a distinct choice of its first five entries.
        check((q-1)**5 < 2**63, "nonnegative partial sums fit int64")
        total += int(np.sum(left*right))
    return total-((q-1)**5+1)//q


def frobenius():
    traces = {17: (154, 219794), 31: (637, 1727237), 59: (4804, 39960794),
              61: (2569, 39636629), 73: (9874, 51386594)}
    basis = (-1, 2, 3, 5, 7, 19)
    remaining = {prod(b**e for b, e in zip(basis, bits))
                 for bits in product(range(2), repeat=len(basis))}
    for p, expected in traces.items():
        check((6*(10**6-6**6)) % p != 0, "good prime")
        A, B = (trace(p, d) for d in (1, 2))
        check((A, B) == expected, "point count")
        s = p*p
        a = A-s
        n = s*s+a*a-B
        check(n < 0 and n % 2 == 0, "positive determinant")
        f_pos = 2*s**4-2*a*s**3+(n//2)*s*s
        f_neg = 2*s**4+2*a*s**3+(n//2)*s*s
        check(f_pos > 0 and f_neg > 0, "both evaluations")
        check(f_pos*f_neg == 19*isqrt(f_pos*f_neg//19)**2, "complement determinant")
        signs = tuple(1 if pow(x, (p-1)//2, p) == 1 else -1 for x in basis)
        remaining = {d for d in remaining if pow(d, (p-1)//2, p) == 1}
        print(p, A, B, n, f_pos, f_neg, signs, len(remaining), flush=True)
    check(remaining == {1, 19}, "character sieve")


def fermat():
    orbit = [v for v in product(range(6), repeat=3) if sum(v) % 2 == 0]
    check(len(orbit) == 108, "plane orbit")
    counts = Counter(v.count(0) for v in orbit)
    check(counts == {0: 62, 1: 39, 2: 6, 3: 1}, "common coordinates")
    numbers = [(1-(-5)**r)//6 for r in range(4)]
    check(numbers == [0, 1, -4, 21], "excess intersections")
    norm = Fraction(sum(numbers[r]*n for r, n in counts.items()), 108)-Fraction(1, 6)
    check(norm == Fraction(1, 6) and norm*3*3 == 6*Fraction(1, 2)**2, "det V")


def nodes():
    p = 19
    roots = [r for r in range(p) if pow(r, 6, p) == 1]
    require = 6*pow(10, -1, p) % p
    units = list(product(roots, repeat=5))
    singular = {x for x in units if prod(x) % p == require}
    diagonal = [x for x in units if prod(x) % p == 1]
    x = next(iter(singular))
    orbit = {tuple(a*b % p for a, b in zip(x, g)) for g in diagonal}
    check(orbit == singular and len(singular) == len(diagonal) == 1296, "node orbit")
    check(6*36**4 % p == 1 and require == 12, "Hessian and product")
    lifts = [r for r in range(require, p*p, p) if pow(r, 6, p*p) == 1]
    check(len(lifts) == 1 and (6-10*lifts[0]) % (p*p) != 0, "regularity")
    check(10**6-6**6 == 19*224**2, "bad primes")
    squares = {i*i % 5 for i in range(1, 5)}
    check(114 % 5 in squares and 2*len(orbit) % 5 not in squares, "reflection line")


def cube():
    # Coordinates of e0^3 and the three placements of e0 times the W metric.
    basis = np.zeros((4, 5, 5, 5), dtype=np.int64)
    basis[0, 0, 0, 0] = 1
    for j in range(1, 5):
        basis[1, 0, j, j] = basis[2, j, 0, j] = basis[3, j, j, 0] = 1
    traces = np.stack([np.einsum(rule, basis) for rule in
                       ("aijj->ai", "ajij->ai", "ajji->ai")])
    check(not traces[:, :, 1:].any(), "line-valued traces")
    check(traces[:, :, 0].tolist() == [[1, 4, 0, 0], [1, 0, 4, 0], [1, 0, 0, 4]],
          "three linear contractions")
    # The unique trace-free direction. Homogeneity gives every scalar multiple.
    T = 4*basis[0]-basis[1:].sum(axis=0)
    B = np.einsum("ikl,jkl->ij", T, T)
    u = np.einsum("ijk,jk->i", T, B)
    b = int((T*T).sum())
    check(np.array_equal(B, np.diag([20, 2, 2, 2, 2])), "quadratic contraction")
    check(u.tolist() == [72, 0, 0, 0, 0] and b == 28, "cubic contraction")
    check(343*int(u @ u) == 81*b**3, "cubic norm identity")


if __name__ == "__main__":
    cube()
    fermat()
    nodes()
    frobenius()
    print("Cube contractions, plane orbit, 19-inertia inputs, five trace pairs and character sieve passed.")
