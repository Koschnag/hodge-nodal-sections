"""First-order transfers for the 1,296 and 729 plane configurations."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

import numpy as np

from fermat_five import check, mul
from plane_periods import intersection
from split_minimum import MU, frames


# A place of Q(i, sqrt(3)) over 61. The digit codes label the exact
# characteristic-zero matrices of AB via a *different* place above five.
PRIME = 61
I = next(t for t in range(PRIME) if (t*t+1) % PRIME == 0)
D = next(t for t in range(PRIME) if (t*t-3) % PRIME == 0)
Z = (I*D-1)*pow(2, -1, PRIME) % PRIME
ROOTS = np.array([1, Z, Z*Z % PRIME], dtype=np.int64)
DIGITS = {0: 0}
for exponent, unit in enumerate(MU):
    for code, value in ((2, I), (3, -I), (5, -pow(D, -1, PRIME)), (20, pow(D, -1, PRIME))):
        DIGITS[mul[code][unit]] = int(value*ROOTS[exponent] % PRIME)
check(len(set(DIGITS.values())) == 13 and Z**3 % PRIME == 1, "digit lift")


def matrix(t):
    return np.array([DIGITS[c] for c in t], dtype=np.int64).reshape(3, 3)


def reduce_rows(data, complete=False):
    """Integer row reduction. Return a basis of the row space and pivot indices."""
    a = data.copy() % PRIME
    pivots = []
    for j in range(a.shape[1]):
        k = len(pivots)
        nz = np.flatnonzero(a[k:, j])+k
        if not len(nz):
            continue
        a[[k, nz[0]]] = a[[nz[0], k]]
        a[k, j:] = a[k, j:]*pow(int(a[k, j]), -1, PRIME) % PRIME
        rows = nz[1:]
        if complete:
            rows = np.concatenate((np.flatnonzero(a[:k, j]), rows))
        a[rows, j:] = (a[rows, j:]-a[rows, j, None]*a[k, j:]) % PRIME
        pivots.append(j)
    return a[:len(pivots)], pivots


def rank(a):
    return len(reduce_rows(a)[1])


def quotient(a):
    """Rows killing the columns of a."""
    b, piv = reduce_rows(a.T, complete=True)
    out = np.eye(a.shape[0], dtype=np.int64)
    out[piv] -= b
    rows = out[:, [j for j in range(a.shape[0]) if j not in piv]].T % PRIME
    check(not np.any(rows@a % PRIME), "quotient matrix")
    return rows


BASIS = [[(i, j, n-i-j) for i in range(n+1) for j in range(n+1-i)] for n in range(7)]
INDEX = [{b: j for j, b in enumerate(row)} for row in BASIS]
X = np.eye(3, dtype=np.int64)
EXP = np.array(BASIS[6])
PICKS = np.flatnonzero(EXP.max(axis=1) <= 4)


@lru_cache(None)
def multiplication(line, n):
    m = np.zeros((len(BASIS[n+1]), len(BASIS[n])), dtype=np.int64)
    for k, b in enumerate(BASIS[n]):
        for h in range(3):
            m[INDEX[n+1][tuple(b+X[h])], k] = line[h]
    return m


def polynomial(factors):
    v = np.ones(1, dtype=np.int64)
    for k, line in enumerate(factors):
        v = multiplication(tuple(line), k)@v % PRIME
    return v


def jacobian():
    # The nine linear multiples of (1/6) times the partials of R.
    return np.column_stack([
        polynomial([x]*5+[y])-5*sum(polynomial([x]*2+[y]+[z]*3)
                                     for z in X if np.any(z != x))
        for x, y in product(X, X)]) % PRIME


J = jacobian()
PROJ = quotient(J)
check(PROJ.shape == (19, 28) and rank(PROJ[:, PICKS]) == 19, "bounded basis")


def diagmove(t, g):
    return tuple(mul[mul[t[3*a+b]][MU[g[3+a]]]][MU[-g[b] % 3]]
                 for a, b in product(range(3), repeat=2))


def canonical(c):
    x, y = sorted((tuple(sorted(c[:3])), tuple(sorted(c[3:]))))
    return x+y


def orbit_data(graphs, group, reduced):
    seeds, who = [], {}
    for t in graphs:
        if t in who:
            continue
        orbit = defaultdict(list)
        for h in group:
            orbit[diagmove(t, h)].append(h)
        for q, maps in orbit.items():
            check(q not in who, "disjoint orbits")
            who[q] = (len(seeds), np.array(maps[0]))
        seeds.append((t, np.array(orbit[t])))
    check(len(graphs) == len(set(graphs)) and set(graphs) == set(who), "all planes")
    profile = {3: 9, 1: 6} if reduced else {9: 12, 1: 4}
    check(Counter(len(g) for t, g in seeds) == profile, "stabilizers")
    return seeds, who


def determinant(t):
    (a, b, c), (d, e, f), (g, h, k) = matrix(t)
    return int((a*(e*k-f*h)-b*(d*k-f*g)+c*(d*h-e*g)) % PRIME)


def lines(t, graphs, reduced):
    groups = {}
    t0 = matrix(t)
    for q in graphs:
        if intersection(t, q) != -4:
            continue
        diff = (matrix(q)-t0) % PRIME
        check(rank(diff) == 1, "line after reduction")
        v = next(row for row in diff if any(row))
        line = tuple(v*pow(int(v[np.flatnonzero(v)[0]]), -1, PRIME) % PRIME)
        groups.setdefault(line, [t]).append(q)
    if not reduced:
        check(Counter(map(len, groups.values())) == {2: 9, 3: 12}, "contact counts")
        scale = pow(determinant(t), -1, PRIME)
        for group in groups.values():
            ratios = {determinant(q)*scale % PRIME for q in group[1:]}
            target = {PRIME-1} if len(group) == 2 else {Z, Z*Z % PRIME}
            check(ratios == target, "orders of the relative reflections")
    check(all(len(g) in (2, 3) for g in groups.values()), "sizes of groups")
    return groups


def conditions(seeds, graphs, reduced):
    eqs = []
    for t, _ in seeds:
        for line, planes in lines(t, graphs, reduced).items():
            m = multiplication(line, 5)
            first = quotient(np.column_stack([J, m]))
            check(len(first) == 3, "line quotient")
            for q in planes[1:]:
                eqs.append((1, [(t, 1), (q, -1)], first))
            if len(planes) == 3:
                _, q, o = planes
                col = np.flatnonzero(line)[0]
                v = (matrix(q)-matrix(t))[:, col] % PRIME
                w = (matrix(o)-matrix(t))[:, col] % PRIME
                j = np.flatnonzero(v)[0]
                b = int(w[j])*pow(int(v[j]), -1, PRIME) % PRIME
                check(b not in (0, 1) and not np.any((w-b*v) % PRIME), "three graph parameters")
                second = quotient(np.column_stack([J, m@multiplication(line, 4)]))
                check(len(second) == 7, "double line quotient")
                eqs.append((2, [(o, 1), (q, -b), (t, b-1)], second))
    return eqs


def restrict(t, exp):
    forms = np.vstack([X, matrix(t)])
    return polynomial([row for n, row in zip(exp, forms) for _ in range(n)])


def mode(c, seeds, who, eqs, monomials):
    """Columns are seed monomials compatible with stabilizers in character c."""
    ch = np.array(c)
    cols = []
    for _, gs in seeds:
        diff = (gs[:, :3]@EXP[PICKS].T-gs@ch[:, None]) % 3
        cols.append(PICKS[np.all(diff == 0, axis=0)])
    pos = np.cumsum([0]+[len(a) for a in cols])
    lengths = [sum(len(f) for stage, _, f in eqs if stage == level) for level in (1, 2)]
    delta = [np.zeros((n, pos[-1]), dtype=np.int64) for n in lengths]
    at = [0, 0]
    for stage, terms, f in eqs:
        j = stage-1
        block = delta[j][at[j]:at[j]+len(f)]
        at[j] += len(f)
        for t, b in terms:
            index, g = who[t]
            ind = cols[index]
            fac = ROOTS[(g@ch-EXP[ind]@g[:3]) % 3]
            block[:, pos[index]:pos[index+1]] += b*f[:, ind]*fac
    pair = rank(delta[0])
    joint = rank(np.vstack(delta))
    glob = np.column_stack([np.concatenate([PROJ@restrict(t, b) for t, _ in seeds])
                            for b in monomials]) if monomials else np.empty((0, 0), dtype=np.int64)
    independent = rank(glob)
    check(pos[-1]-joint == independent == len(monomials), "upper and lower bounds coincide")
    return np.array([pos[-1], pos[-1]-pair, pos[-1]-joint, independent])


def reduced_graphs():
    """The nine 81-element sets in the marked reduced example."""
    from extension_bounds import action
    from orbit_euler import moves
    from split_incidence import Table

    table = Table()
    cycles = {(0, 1, 2), (1, 2, 0), (2, 0, 1)}
    group = [g for g in moves() if not g[2] and g[0] in cycles and g[1] in cycles]
    extra = {action(table.by_type[7][0], g) for g in group}
    check(len(group) == 729 and len(extra) == 81 and
          {table.label[t] for t in extra} == {7}, "negative monomial block")
    check(table.by_type[7][0] == (0, 0, 2, 0, 2, 0, 2, 0, 0), "negative seed")
    types = (0, 1, 2, 3, 4, 5, 12)
    planes = {t for t in table.label if table.label[t] in types} | extra
    check(len(planes) == 729 and Counter(table.label[t] for t in planes) ==
          {0: 162, 1: 81, 2: 81, 3: 81, 4: 81, 5: 81, 7: 81, 12: 81}, "reduced cycle")
    # Verify invariance under the two cyclic permutations used to group characters.
    for a, b in product(cycles, repeat=2):
        check({action(t, (a, b, 0, (1,)*6)) for t in planes} == planes, "cyclic actions")
    return sorted(planes)


def rotate(c):
    return min(tuple((c[h]-c[a]) % 3 for h in (a, (a+1) % 3, (a+2) % 3,
                                              3+b, 3+(b+1) % 3, 3+(b+2) % 3))
               for a, b in product(range(3), repeat=2))


def verify(reduced):
    if reduced:
        graphs = reduced_graphs()
        group = [(0,)+s+((-sum(s)) % 3,) for s in product(range(3), repeat=4)]
        counts = Counter(rotate(c) for c in group)
        check(len(counts) == 17 and sum(counts.values()) == 81, "reduced characters")
    else:
        graphs = sorted(frames())
        group = [(0,)+s for s in product(range(3), repeat=5)]
        counts = Counter(canonical(c) for c in product(range(3), repeat=6) if sum(c) % 3 == 0)
        check(len(counts) == 19 and sum(counts.values()) == 243, "full characters")
    seeds, who = orbit_data(graphs, group, reduced)
    eqs = conditions(seeds, graphs, reduced)
    sextics = defaultdict(list)
    for e in product(range(5), repeat=6):
        if sum(e) == 6:
            c = tuple((q-(e[0] if reduced else 0)) % 3 for q in e)
            sextics[c].append(e)
    total = sum(size*mode(c, seeds, who, eqs, sextics[c]) for c, size in sorted(counts.items()))
    expected = [13851, 594, 426, 426] if reduced else [24624, 430, 426, 426]
    check(list(total) == expected, "all diagonal characters")
    print(f"{len(graphs)} planes, {total[0]} local dimensions, "
          f"{total[1]} after pairs modulo {PRIME}, {total[2]} after triples.")


if __name__ == "__main__":
    verify(False)
    verify(True)
    print("Both split transfer ranks and both restriction lower bounds verified.")
