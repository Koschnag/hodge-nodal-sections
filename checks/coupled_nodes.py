"""Exact endpoint incidences and modular lower bounds for the mixed curve.

Usage from the repository root, python3 -B checks/coupled_nodes.py.
The geometric specialization and Hilbert function arguments are in the note.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod

import numpy as np
import sympy as sp

from horizontal import check
from nodal_quadric import TYPES, exponents
from rational_primitive import matching_data

P = 97
Z = pow(5, 4, P)  # primitive 24th root
SQRT2 = (Z**3+pow(Z, -3, P)) % P
PAIRS = [m for m, _ in matching_data()]
FACTORS = [(m, (0, 8*b, -8*b)) for m in PAIRS for b in range(3)]


@lru_cache(None)
def basis(k):
    # z^8=z^4-1 in the 24th cyclotomic field.
    if k < 8:
        return tuple(int(i == k) for i in range(8))
    return tuple(a-b for a, b in zip(basis(k-4), basis(k-8)))


@lru_cache(None)
def term(a, k):
    # (sqrt(2))^a z^k, with sqrt(2)=z^3+z^(-3).
    if a == 1:
        return tuple(x+y for x, y in zip(basis((k+3) % 24), basis((k-3) % 24)))
    return tuple((2**(a//2))*x for x in basis(k % 24))


def vanishes(q, x):
    m, phases = q
    v = [term(x[i][0]+x[j][0], (x[i][1]+x[j][1]+t) % 24)
         for (i, j), t in zip(m, phases) if x[i] is not None and x[j] is not None]
    return all(sum(row) == 0 for row in zip(*v))


def mod_point(x):
    return tuple(0 if y is None else SQRT2**y[0]*pow(Z, y[1], P) % P for y in x)


def normalize(x):
    t = pow(next(a for a in x if a), -1, P)
    return tuple(a*t % P for a in x)


def nodes(q):
    # Values of each pair product, including its phase, are those of TYPES.
    # Retain this scaling for the local tube calculation.
    m, phases = q
    out = {}
    for typ, data in enumerate(TYPES):
        for d in sorted(set(permutations(data))):
            if typ and next(a for a, _ in d if a) < 0:
                continue
            for roots in product(*(range(6) if a else [0] for _, a in d)):
                x = [None]*6
                for (i, j), t, (a, v), k in zip(m, phases, d, roots):
                    if v:
                        h = int(v == -8)
                        b = 4*k+2*int(v < 0)
                        x[i] = (h, b)
                        x[j] = (h, (12*int(a < 0)-b-t) % 24)
                # All vectors have minimum nonzero sqrt(2)-exponent zero.
                # Remove the common root of unity for a projective key.
                b = next(u[1] for u in x if u is not None)
                key = tuple(None if u is None else (u[0], (u[1]-b) % 24) for u in x)
                out[key] = (typ, mod_point(x))
    check(Counter(a for a, _ in out.values()) == {0: 324, 1: 54, 2: 54}, "factor nodes")
    return out


def incidence():
    check(pow(Z, 12, P) == P-1 and pow(Z, 8, P) != 1 and SQRT2**2 % P == 2,
          "cyclotomic reduction")
    data = [nodes(q) for q in FACTORS]
    owned = defaultdict(list)
    for i, d in enumerate(data):
        for x in d:
            owned[x].append(i)
    for x, indices in owned.items():
        check(indices == [i for i, q in enumerate(FACTORS) if vanishes(q, x)],
              "no additional smooth factor through a marked node")
    reduced = {x: normalize(mod_point(x)) for x in owned}
    check(len(set(reduced.values())) == len(owned) == 7290, "distinct reductions")
    hist = Counter(tuple(i//3 for i in ids) for ids in owned.values() if len(ids) > 1)
    check(hist == {(0, 3): 162, (1, 3): 162, (2, 3): 162}, "collision pattern")
    sizes = [sum(len(owned[x]) == 1 for x in d) for d in data]
    check(sizes == [378]*9+[270]*3+[432]*6, "exclusive counts")
    for d in data:
        for x, (typ, v) in d.items():
            check(normalize(v) == reduced[x], "same projective reduction")
            if len(owned[x]) > 1:
                check(typ == 0, "only torus collisions")
    print("6804 exclusive nodes and 486 double collisions on 18 factors.")
    return data, owned, reduced


def rank(A):
    A = A.copy() % P
    r = 0
    for j in range(A.shape[1]):
        hits = np.flatnonzero(A[r:, j])
        if not len(hits):
            continue
        i = r+hits[0]
        A[[i, r]] = A[[r, i]]
        A[r, j:] = A[r, j:]*pow(int(A[r, j]), -1, P) % P
        ids = np.flatnonzero(A[r+1:, j])+r+1
        A[ids, j:] = (A[ids, j:]-np.outer(A[ids, j], A[r, j:])) % P
        r += 1
        if r == A.shape[0]:
            break
    return r


def hilbert(sites, degree):
    # The full product-one cube-root group acts on this endpoint set.
    # A character column is determined by one value per orbit.
    groups = defaultdict(list)
    for x in sites:
        groups[tuple(pow(a, 3, P) for a in x), prod(x) % P].append(x)
    for values in groups.values():
        check(len(values) == (27 if 0 in values[0] else 81), "full diagonal orbit")
    V = np.array([v[0] for v in groups.values()], dtype=np.int64)
    powers = [np.ones_like(V)]
    for _ in range(degree):
        powers.append(powers[-1]*V % P)
    powers = np.array(powers)
    cols = defaultdict(list)
    for e in exponents(6, degree):
        cols[tuple((a-e[0]) % 3 for a in e)].append(e)
    total = 0
    for es in cols.values():
        ee = np.array(es)
        A = np.ones((len(es), len(V)), dtype=np.int64)
        for j in range(6):
            A = A*powers[ee[:, j], :, j] % P
        total += rank(A.T)
    return total


def orbit_key(x):
    # Product-one scalings within each block, with simultaneous permutations.
    def key(perm):
        v = tuple(x[i] for i in perm)+tuple(x[i+3] for i in perm)
        t = pow(next(y for y in v if y), -3, P)
        return tuple(pow(y, 3, P)*t % P for y in v)+(prod(v[:3])*t % P, prod(v[3:])*t % P)
    return min(key(p) for p in permutations(range(3)))


def interpolation(owned, reduced):
    E = [v for x, v in reduced.items() if len(owned[x]) == 1]
    T = [v for x, v in reduced.items() if len(owned[x]) == 2]
    check(Counter(Counter(map(orbit_key, E)).values()) == {162: 33, 27: 12, 81: 10, 54: 6},
          "61 exclusive orbits")
    check(Counter(Counter(map(orbit_key, T)).values()) == {162: 3}, "3 collision orbits")
    a, b, c = hilbert(E, 13), hilbert(E, 14), hilbert(E+T, 15)
    check((a, b, c) == (6471, 6795, 7290), "evaluation ranks modulo 97")
    check((14+1)*4+(13+1) == 72+2 and 4*b+a == 33651, "degree budget")
    print("Modular ranks", a, b, c, "and node bound", 4*b+a)


# Simultaneously permute the two triples and optionally interchange the triples.
PERMS = [tuple(j+3*i for i in [b, 1-b] for j in p)
         for p in permutations(range(3)) for b in (0, 1)]
# (power of M, exponents in X_i^3, coefficient multiplied by 384).
# Sum over all 12 group elements, including repeated monomials.
CORRECTION = [
    (5, "000000", 1511), (4, "000011", 2208), (4, "001001", 1566),
    (3, "001111", 5388), (3, "000112", 84), (3, "001012", 10464),
    (3, "001021", -120), (0, "001333", -96), (0, "022303", 96),
    (0, "023032", 96),
]


@lru_cache(None)
def correction(u, m):
    # All input cube coordinates are in Q(i) or Q(sqrt(2)).
    result = 0
    for a, code, coeff in CORRECTION:
        powers = list(map(int, code))
        check(sum(powers)+2*a == 10, "degree-30 correction")
        if a and not m:
            continue
        result += coeff*m**a*sum(prod(u[j]**n for j, n in zip(p, powers) if n)
                                 for p in PERMS)
    return sp.expand(result/sp.Integer(384))


def check_lift(owned, reduced):
    # In the chosen projective representatives the torus cubes are +/-1,
    # +/-2 sqrt(2). On the boundary they are 0, +/-1, +/-i.
    seen = set()
    nonzero = 0
    for x, v in reduced.items():
        if len(owned[x]) == 1:
            a = (3*sum(y**3 for y in v[:3])+sum(y**3 for y in v[3:]))*prod(v[3:])
            nonzero += int((a-6*prod(v[:3])**2) % P != 0)
        cubes = tuple(None if t is None else (t[0], (3*t[1]) % 24) for t in x)
        if cubes in seen:
            continue
        seen.add(cubes)
        u = []
        for t in cubes:
            if t is None:
                u.append(sp.Integer(0))
            else:
                h, k = t
                check(k % 6 == 0, "quarter turn")
                u.append((2*sp.sqrt(2))**h*sp.I**(k//6))
        m = sp.expand(sum(y*y for y in u)/10)
        check(m == (0 if None in x else 2), "product from F=0")
        packets = [sp.expand(sum(u[i]*u[j] for i, j in p)-3*m) for p in PAIRS]
        c = correction(tuple(u), m)
        for j in range(6):
            if not u[j]:
                # At least two zeros on the boundary, so both true partials vanish.
                check(u.count(0) == 2, "boundary type")
                continue
            total = 0
            for i, p in enumerate(PAIRS):
                k = next(l+r-j for l, r in p if j in (l, r))
                total += 3*(u[j]*u[k]-m)*prod(packets[:i]+packets[i+1:])
            check(sp.expand(total-c*(6*u[j]**2-10*m)) == 0, "ambient normal correction")
    check(nonzero == 5508, "visible symmetry breaking modulo 97")
    print("Exact gradient correction on all cube patterns and", nonzero, "nonzero tests.")


def collision_forms(data, owned):
    mon = list(combinations(range(6), 2))+[(i, i) for i in range(6)]
    ranks = []
    for d in data:
        pts = [x for x in d if len(owned[x]) > 1]
        A = np.array([[d[x][1][i]*d[x][1][j] % P for i, j in mon] for x in pts],
                     dtype=np.int64).reshape(-1, 21)
        # In this scaling the node relation has constant weight on the torus.
        ranks.append(rank(A.T @ A))
    check(ranks == [19]*9+[20]*3+[0]*6, "collision Gram matrices")
    print("Collision ranks", ranks, "with sum", sum(ranks))


if __name__ == "__main__":
    data, owned, reduced = incidence()
    check_lift(owned, reduced)
    interpolation(owned, reduced)
    collision_forms(data, owned)
    print("Endpoint incidence, interpolation and collision ranks verified.")
