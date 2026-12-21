"""Verify an order-seven lift and the obstruction for the fixed-line conditions.

All rows use integer arithmetic in the basis (1, sqrt(2)) or (1, i).
The final right and left matrix products use arbitrary-precision integers.
"""
from collections import Counter
import json
from math import comb, prod
from pathlib import Path

import numpy as np

from coupled_nodes import P, PAIRS, PERMS, check, exponents, incidence

# Signed 2 denotes twice sqrt(2) on the torus, i on the boundary.
# These are the cubes of the six coordinates.
REPS = [
    (1, -1, -2, 1, -1, -2), (1, -1, -1, 2, 2, 1),
    (1, -1, -1, -2, -2, 1), (1, 1, 0, -2, -2, 0),
    (0, 0, 1, 2, 2, 1), (0, 0, 1, -2, -2, 1),
    (1, -1, 0, 2, -2, 0), (0, 0, 1, 2, -2, -1),
    (1, 1, -2, -1, -1, -2), (1, 0, -2, 1, 0, -2),
    (1, 0, 2, -1, 0, -2), (1, 1, -2, -1, -2, -1),
    (1, -1, -2, 1, -2, -1), (1, -1, 2, 1, 2, -1),
    (1, 0, -2, 0, -2, 1), (1, 0, 2, 0, -2, -1),
]
TURNS = (1, 2, -1, -2)


def normalized(v):
    a = next(z for z in v if z)
    if 0 not in v:
        return v if a > 0 else tuple(-z for z in v)
    return tuple(TURNS[(TURNS.index(z)-TURNS.index(a)) % 4] if z else 0 for z in v)


def mixed_derivative(v):
    x, y = prod(v[:3]), prod(v[3:])
    a, b = sum(z**3 for z in v[:3]), sum(z**3 for z in v[3:])
    u = sum(v[i]**3*v[j]**3 for i in range(6) for j in range(i) if i//3 == j//3)
    return (2*u-12*x*y-(3*a+b)*y+6*x*x) % P


def verify_orbits():
    _, owned, reduced = incidence()
    lookup = {normalized(tuple(w[i] for i in p)): j for j, w in enumerate(REPS) for p in PERMS}
    seen, transverse = set(), set()
    for x, v in reduced.items():
        if len(owned[x]) != 1:
            continue
        row = []
        for t in x:
            if t is None:
                row.append(0)
            else:
                h, k = t
                check(k % 2 == 0, "cube phase")
                a = TURNS[k//2 % 4]
                if None not in x:
                    check(abs(a) == 1, "real torus cubes")
                    a *= 2**h
                row.append(a)
        j = lookup[tuple(row)]
        seen.add(j)
        if mixed_derivative(v):
            transverse.add(j)
    check(seen == set(range(16)), "complete endpoint list")
    check(transverse == seen-{3, 6}, "mixed displacement witnesses modulo 97")
    return transverse


def decode(v):
    torus = 0 not in v
    u = [(s if torus or abs(s) < 2 else s//2, int(abs(s) == 2)) for s in v]
    m, r = (2, 2) if torus else (0, -1)  # M and square of the field generator
    h = [j for j, s in enumerate(v) if abs(s) == (2 if torus else 1)]
    check(len(h) == 2 and sum(x*x*r**k for x, k in u) == 10*m, "central sextic")
    check(6*sum(u[j][0]**2*r**u[j][1] for j in h)-20*m != 0, "line transverse")
    return u, m, r, h


def add(e, f):
    return tuple(x+y for x, y in zip(e, f))


def columns():
    cols = []
    for a in range(3):
        reps = {min(tuple(e[i] for i in p) for p in PERMS) for e in exponents(6, 10-2*a)}
        for e in reps:
            cols.append(sorted({tuple(3*e[i]+a for i in p) for p in PERMS}))
    cols.sort(key=lambda col: (len(col), max(col[0]), col[0]))
    check(len(cols) == 456, "all invariant polynomials of degree 30")
    return cols


def equations():
    M = (1,)*6
    F = {tuple(6*int(i == j) for i in range(6)): 1 for j in range(6)}
    F[M] = -10
    Q = {(0,)*6: 1}
    for matching in PAIRS:
        packet = {tuple(3*int(i in edge) for i in range(6)): 1 for edge in matching}
        packet[M] = -3
        z = Counter()
        for e, v in Q.items():
            for f, w in packet.items():
                z[add(e, f)] += v*w
        Q = z
    return F, Q


def matrix():
    F, Q = equations()
    cols = columns()
    # Along each line the two selected coordinates are scaled by (1+t).
    # At our representatives |X_i^3| <= 3. Absolute coefficient sums after
    # evaluation are <= 33^6 for Q and <= 12*3^10*(6*9+20) for a column.
    check(max(33**6, 12*3**10*74)*36*comb(36, 7) < 2**63, "int64 bound")
    parts = []
    for v in REPS:
        u, m, r, h = decode(v)
        A = np.zeros((37, 2, 6, len(cols)+1), dtype=np.int64)
        # Each entry is a coefficient of a power of (1+t) in X_i partial_i.
        factors = []
        for f, c in F.items():
            if f == (1,)*6:
                y = m
            else:
                a, k = u[f.index(6)]
                y = a*a*r**k
            if y:
                factors.append((np.array(f), sum(f[i] for i in h), c*y))
        for j, col in enumerate(cols+[Q]):
            for e in col:
                b = e[0] % 3
                val = m**b
                z = 0
                for d, (a, k) in zip(e, u):
                    val *= a**(d//3)
                    z += (d//3)*k
                if not val:
                    continue
                val *= r**(z//2)
                weight = sum(e[i] for i in h)
                if j == len(cols):
                    A[weight, z % 2, :, j] += np.array(e)*(val*Q[e])
                else:
                    for f, w, c in factors:
                        A[weight+w, z % 2, :, j] += (np.array(e)+f)*(val*c)
        parts.append(A)
    expand = np.array([[comb(i, j) for i in range(37)] for j in range(8)], dtype=np.int64)
    raw = np.stack(parts, axis=1)
    H = (expand @ raw.reshape(37, -1)).reshape(8, 16, 2, 6, len(cols)+1)
    # The last rows sum the selected order-seven log derivatives.
    # This gives the order-seven term of (1+t) times the derivative on the line.
    tail = [H[7, i][:, decode(v)[3], :].sum(axis=1) for i, v in enumerate(REPS)]
    return np.vstack([H[:7].reshape(-1, len(cols)+1), *tail])


def read_vector(data, n):
    vals = np.zeros(n, dtype=object)
    for k, v in data["entries"].items():
        check(0 <= int(k) < n and type(v) is int, "integer certificate entry")
        vals[int(k)] = v
    check(data["scale"] > 0, "nonzero scale")
    return vals, data["scale"]


if __name__ == "__main__":
    active = verify_orbits()
    H = matrix().astype(object)
    N = 7*16*2*6
    check(H.shape == (N+32, 457), "full augmented system")
    data = json.loads(Path(__file__).with_name("coupled_jet_vectors.json").read_text())
    x, a = read_vector(data["seventh"], 456)
    check(np.all(H[:N, :-1] @ x == a*H[:N, -1]), "every order-seven condition")
    y, b = read_vector(data["eighth"], len(H))
    used = {((i % 192)//12 if i < N else (i-N)//2) for i, t in enumerate(y) if t}
    check(used <= active, "only orbits with nonzero mixed displacements")
    check(np.all(y @ H[:, :-1] == 0) and y @ H[:, -1] == b, "order-eight obstruction")
    print("Fixed-line order-seven certificate and order-eight obstruction verified.")
