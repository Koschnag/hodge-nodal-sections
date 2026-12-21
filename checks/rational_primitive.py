"""Exact controls for rational primitives and two-coordinate pencils."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb

import sympy as sp

from fermat_five import check


def spheres():
    t = sp.Symbol("t")
    for p in range(1, 13):
        b = sp.integrate((1-t**2)**(p-1), t)
        g = sp.cancel((b-b.subs(t, 1))/(1-t**2)**p)
        den = sp.denom(g)
        check(sp.degree(den, t) == p and sp.degree(sp.gcd(den, (1+t)**p), t) == p,
              "only the tangent section occurs in the affine chart")
        check(sp.cancel((1-t**2)*sp.diff(g, t)-2*p*t*g) == 1, "sphere divergence")
        if p == 2:
            check(sp.cancel(g+(t+2)/(3*(1+t)**2)) == 0, "quadric fourfold")
    # Independently clear the ten-derivation equation on the affine fourfold.
    x = sp.symbols("x0:5")
    t = x[-1]
    f = sum(u*u for u in x)-1
    den = 6*(1+t)**2
    total = 0
    for u in x[:-1]:
        def apply(h):
            return sp.diff(f, u)*sp.diff(h, t)-sp.diff(f, t)*sp.diff(h, u)
        a = -u*(t+2)
        total += den*apply(a)-a*apply(den)
    check(sp.rem(total-den**2, f, x[0]) == 0, "cleared certificate on the quadric")


def pencils():
    # Normalized characters of the product-one group on four coordinates.
    degrees = {}
    for a in product(range(6), repeat=4):
        key = tuple((h-a[-1]) % 6 for h in a[:-1])
        degrees[key] = min(degrees.get(key, 99), sum(a))
    check(len(degrees) == 216 and sum(v <= 7 for v in degrees.values()) == 204,
          "degree-seven coverage on the entire orbit")
    for k in (2, 3, 6):
        part = [v for a, v in degrees.items() if not any(h % k for h in a)]
        check(len(part) == (6//k)**3 and max(part) <= 7, "fixed sextic characters")
    t = sp.Symbol("t")
    eq = 6**6*(1+t**6)**2-4*(10*t)**6
    check(sp.degree(eq, t) == 12 and sp.degree(sp.gcd(eq, sp.diff(eq, t)), t) == 0 and
          sp.gcd(eq, t*(1+t**6)) == 1, "twelve distinct nodal parameters")
    for p in range(2, 7):
        n = 2*p
        d = n+2
        check((d*sp.eye(n)-sp.ones(n)).det() == 2*d**(n-1), "log Hessian")
        for k in range(2, d+1):
            if d % k:
                continue
            r = d//k
            for b in combinations_with_replacement(range(r), n):
                masses = [k*sum((v+j) % r for v in b) for j in range(r)]
                check(2*sum(masses) == r*n*(d-k) and min(masses) <= 2*p*p-1,
                      "translated character bound")


def matching_data():
    # A_i and B_i have indices i and i+3. Order of edges is immaterial.
    for i in range(3):
        j, k = sorted({0, 1, 2}-{i})
        yield ((i, i+3), (j, k), (j+3, k+3)), 3
    for s in range(3):
        yield tuple((i, 3+(i+s) % 3) for i in range(3)), -4 if s == 0 else -1


def support():
    x, y, z, w = sp.symbols("x y z w")
    packet = (x+y+z)*(x+w*y+w**2*z)*(x+w**2*y+w*z)
    check(sp.rem(packet, w*w+w+1, w) == x**3+y**3+z**3-3*x*y*z,
          "rational sextic product")
    data = list(matching_data())
    totals = Counter()
    seen = set()
    for m, weight in data:
        check(sorted(i for edge in m for i in edge) == list(range(6)), "matching")
        seen.add(frozenset(m))
        for edge in m:
            totals[edge] += weight
    check(len(seen) == 6 and sum(wt for m, wt in data) == 3, "six packets")
    for i, j in combinations(range(6), 2):
        check(totals[i, j] == (3 if i//3 == j//3 else -1), "edge totals")
    for perm in permutations(range(3)):
        renumber = [perm[i % 3]+3*(i//3) for i in range(6)]
        moved = {frozenset(tuple(sorted((renumber[i], renumber[j]))) for i, j in m)
                 for m, _ in data}
        check(moved == seen, "simultaneous permutations")


def weak_compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for i in range(total+1):
        for v in weak_compositions(total-i, length-1):
            yield (i,)+v


def count(degree):
    # The two triples have constant residues a and b modulo three.
    # An orbit under simultaneous permutations is a multiset of three columns.
    classes = set()
    for a, b in product(range(3), repeat=2):
        for v in weak_compositions(degree//3-a-b, 6):
            classes.add((a, b, tuple(sorted(zip(v[:3], v[3:])))))
    return len(classes)


if __name__ == "__main__":
    spheres()
    pencils()
    support()
    check((count(36), count(30)) == (5291, 2409), "invariant dimensions")
    check(comb(41, 5)-comb(35, 5) == 424766, "full dimension")
    print("Quadric controls, pencil arithmetic and 2882 invariant sections verified.")
