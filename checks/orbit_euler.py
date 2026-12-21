"""Equivariant endomorphism cohomology for all signed split-plane orbits."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product

import numpy as np
from pathlib import Path

from extension_bounds import (action, cross, difference, line_matrices, orbits,
                              stabilizer, transform)
from fermat_five import check, dot, inverse, mul, rank, sub, times
from plane_periods import determinant
from split_incidence import Table
from split_minimum import MU

# Use actual lifts of the projective action, then divide by the first
# nonzero entry when multiplying in K. Row i is h[i]*X[p[i]].
def lift(s):
    a, b, swap, h = s
    return tuple(i+3*swap for i in a)+tuple(j+3*(1-swap) for j in b), h


def combine(g, f):
    p, h = g
    q, d = f
    coords = tuple(q[i] for i in p)
    phase = tuple(mul[t][d[i]] for i, t in zip(p, h))
    return coords, tuple(mul[t][inverse[phase[0]]] for t in phase)


def invert(g):
    p, h = g
    q = tuple(p.index(i) for i in range(6))
    return q, tuple(mul[inverse[h[i]]][h[q[0]]] for i in q)


def moves():
    for a, b, swap in product(permutations(range(3)), permutations(range(3)), range(2)):
        if (swap+sum(p[i] > p[j] for p in (a, b) for i, j in combinations(range(3), 2))) % 2:
            continue
        for ph in product(MU, repeat=4):
            h = (1,)+ph+(inverse[times(ph)],)
            yield a, b, swap, h


ID = (tuple(range(6)), (1,)*6)


def conjugate(s, g):
    return combine(invert(g), combine(s, g))


def pairing(a, b, weights):
    ar, ai = a[:, :, 0], a[:, :, 1]
    br, bi = b[:, :, 0], b[:, :, 1]
    w = np.array(weights, dtype=np.int64)
    check(np.array_equal((ar.T*w) @ bi, (ai.T*w) @ br), "real pairing")
    return (ar.T*w) @ br+(ai.T*w) @ bi


def character_table(group):
    # N is the subgroup of order nine. The complement acts freely
    # on the nontrivial characters, whose kernels are lines in N.
    r = len(group)//9
    check(r in (2, 4), "complement")
    n = {x for x in group if combine(combine(x, x), x) == ID}
    check(len(n) == 9 and all(combine(x, y) in n and combine(x, y) == combine(y, x)
                              for x in n for y in n), "elementary abelian subgroup")
    a = min(x for x in group if x not in n and (r == 2 or combine(x, x) not in n))
    power = ID
    coset = {}
    for j in range(r):
        for x in n:
            coset[combine(power, x)] = j
        power = combine(a, power)
    check(power == ID and set(coset) == group and
          all(conjugate(x, a if r == 2 else combine(a, a)) == combine(x, x) for x in n),
          "split complement and inversion")
    lines = sorted({tuple(sorted((x, combine(x, x)))) for x in n-{ID}})
    blocks = sorted({tuple(sorted({tuple(sorted(conjugate(x, g) for x in line))
                                  for g in group})) for line in lines})
    check(len(blocks) == 6-r and all(len(b) == r//2 for b in blocks), "kernel orbits")
    result = {}
    for x, j in coset.items():
        linear = [((1, 0), (0, 1), (-1, 0), (0, -1))[(i*j*4//r) % 4] for i in range(r)]
        induced = [r if x == ID else 0 if j else
                   sum(2 if x in line else -1 for line in b) for b in blocks]
        result[x] = np.array(linear+[(v, 0) for v in induced], dtype=np.int64)
    values = np.array(list(result.values()))
    check(np.array_equal(pairing(values, values, [1]*len(group)), len(group)*np.eye(6, dtype=int)),
          "characters")
    return result


# A twelfth root z = i*omega. Store eigenvalues by exponent modulo 12.
ROOTS = [times([mul[2][12]]*i) for i in range(12)]
check(len(set(ROOTS)) == 12, "roots")
# Expansion of z^j on 1,z,z^2,z^3 uses z^4=z^2-1.
POW = [np.eye(4, dtype=int)[i] for i in range(4)]
for j in range(4, 12):
    POW.append(POW[j-2]-POW[j-4])


def rational_trace(exponents):
    v = sum((POW[e % 12] for e in exponents), np.zeros(4, dtype=int))
    check(v[1] == v[2] == v[3] == 0, "rational character")
    return int(v[0])


@lru_cache(None)
def spectrum(a):
    spec = []
    for i, z in enumerate(ROOTS):
        rows = [[sub[a[3*j+k]][int(j == k)*z] for k in range(3)] for j in range(3)]
        spec.extend([i]*(3-rank(rows)))
    check(len(spec) == 3, "three eigenvalues")
    return spec


def self_trace(t, s):
    v = spectrum(transform(t, s))
    a, b, swap, h = s
    # On the quotient C^6/P use y-tx. The swap gives -t*A on y,
    # where A is the first three rows acting on y.
    if swap:
        wmat = tuple(sub[0][dot(t[3*i:3*i+3], [h[k]*int(a[k] == j) for k in range(3)])]
                     for i, j in product(range(3), repeat=2))
    else:
        wmat = tuple(h[i+3]*int(b[i] == j) for i, j in product(range(3), repeat=2))
    w = spectrum(wmat)
    poly = [-sum(e) for e in combinations_with_replacement(v, 6)]
    end = [b-a for a in v for b in w]
    chars = sum((POW[j % 12] for j in poly), np.zeros(4, dtype=int))
    chars -= sum((POW[j % 12] for j in end), np.zeros(4, dtype=int))
    check(not any(chars[1:]), "self character")
    return int(chars[0])


def point_trace(t, u, s):
    v = next(x for a, b in combinations(difference(t, u), 2) if any(x := cross(a, b)))
    j = next(j for j in range(3) if v[j])
    mat = transform(u, s)
    lam = mul[dot(mat[3*j:3*j+3], v)][inverse[v[j]]]
    return rational_trace([ROOTS.index(determinant(mat))-3*ROOTS.index(lam)])


def normal_trace(mat):
    a, b, c, d = mat
    roots = []
    for i, x in enumerate(ROOTS):
        if mul[sub[a][x]][sub[d][x]] == mul[b][c]:
            roots.append(i)
    if len(roots) == 1:
        roots *= 2
    check(len(roots) == 2, "line eigenvalues")
    return rational_trace([-i for i in roots])

def blocks():
    table = Table()
    mv = list(moves())
    tr = {}
    chars = []
    for j in range(14):
        t = table.by_type[j][0]
        rep = {action(t, g): lift(g) for g in mv}
        check(set(rep) == set(table.by_type[j]), "transporters")
        tr.update(rep)
        chars.append(character_table({lift(s) for s in stabilizer(t)}))
    m1 = np.zeros((84, 84), dtype=np.int64)
    m2 = np.zeros_like(m1)
    for j in range(14):
        t = table.by_type[j][0]
        for k, p, q, group, incidence in [(j, t, t, list(stabilizer(t)), 21), *orbits(table, j)]:
            if not incidence:
                continue
            if incidence == 21:
                traces = [self_trace(p, s) for s in group]
            elif incidence == -4:
                traces = [normal_trace(m) for m in line_matrices(p, q, group)]
            else:
                traces = [point_trace(p, q, s) for s in group]
            a = np.array([chars[j][lift(s)] for s in group])
            b = np.array([chars[k][conjugate(lift(s), tr[q])] for s in group])
            num = pairing(a, b, traces)
            check(np.all(num % len(group) == 0) and np.all(num >= 0), "integral multiplicities")
            dest = m1 if incidence == -4 else m2
            dest[j*6:j*6+6, k*6:k*6+6] += num//len(group)
    check(np.array_equal(m2, m2.T), "Serre duality")
    return m1, m2

def positive_definite(matrix):
    # Fraction-free Schur complements. The successive pivots are
    # precisely the leading principal minors, including their signs.
    rows = matrix.tolist()
    last = 1
    while rows:
        pivot = rows[0][0]
        check(pivot > 0, "positive leading minor")
        new = []
        for r in rows[1:]:
            row = []
            for x, y in zip(r[1:], rows[0][1:]):
                q, rem = divmod(pivot*x-r[0]*y, last)
                check(rem == 0, "fraction-free step")
                row.append(q)
            new.append(row)
        last, rows = pivot, new
    return last


def main():
    m1, m2 = blocks()
    q = m2-m1-m1.T
    check(np.array_equal(m1, m1.T), "symmetric first Ext dimensions in this table")
    check(set(np.diag(q)) == {5, 10, 19, 25, 31}, "diagonal")
    # Use integer input even on machines where a double could represent it.
    test = np.loadtxt(Path(__file__).with_name("orbit_minor.txt"), dtype=np.int64)
    check(test.shape == q.shape and np.array_equal(test, test.T), "symmetric minorant")
    check(np.all(test <= 48*q-132*np.eye(84, dtype=int)), "entrywise lower bound")
    positive_definite(test)
    print("All 84 orbit factors, invariant Ext pairings and positive minorant verified.")


if __name__ == "__main__":
    main()
