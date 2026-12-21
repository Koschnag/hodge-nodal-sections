"""Supplement AD. Exhaustive search on the split sextic in graph coordinates.

Optional replay. Regenerate the catalogue using --emit. All arithmetic
is integral, in F_25, or over the rational numbers after restriction of
scalars. No numerical rank decisions are used.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from math import prod
from pathlib import Path
import sys

import numpy as np
from sympy.polys.matrices import DomainMatrix

from fermat_five import bar, check, dot, inverse, mul, sub
from plane_periods import add, intersection
from split_minimum import frames

E = (1, 0, 0, 0, 1, 0, 0, 0, 1)
G = sorted({tuple(mul[3][a] for a in t) for t in frames()})  # remove the factor i
TRIPLES = list(combinations_with_replacement(range(3), 3))
CUBICS = list(combinations_with_replacement(range(6), 3))


def normalize(x):
    scale = inverse[next(v for v in x if v)]
    return tuple(mul[scale][v] for v in x)


def action(x, g):
    return normalize([dot(x, g[k::3]) for k in range(3)])


def cross(x, y):
    return normalize([sub[mul[x[j]][y[k]]][mul[x[k]][y[j]]]
                      for j, k in ((1, 2), (2, 0), (0, 1))])


def fixed(g, p):
    return all(dot(g[j:j+3], p) == p[j//3] for j in (0, 3, 6))


def contact_line(g):
    delta = [sub[x][y] for x, y in zip(g, E)]
    return normalize(next(delta[i:i+3] for i in (0, 3, 6) if any(delta[i:i+3])))


EDGES = defaultdict(list)
for matrix in G:
    if intersection(matrix, E) == -4:
        EDGES[contact_line(matrix)].append(matrix)
LINES = sorted(EDGES)
CAP = [len(EDGES[e]) for e in LINES]


def shapes():
    """One six-line multiset per orbit, before the point counts."""
    perms = sorted({tuple(LINES.index(action(x, g)) for x in LINES) for g in G})
    check(len(G) == 1296 and len(perms) == 216 and Counter(CAP) == {1: 9, 2: 12},
          "reflection data")
    check(all(sorted(p) == list(range(21)) and [CAP[i] for i in p] == CAP for p in perms),
          "line action")
    seen = set()
    for h in combinations_with_replacement(range(21), 6):
        if h in seen or any(k > CAP[i] for i, k in Counter(h).items()):
            continue
        images = {tuple(sorted(g[i] for i in h)) for g in perms}
        check(not seen.intersection(images), "orbit overlap")
        seen.update(images)
        yield h
    check(len(seen) == 123910, "line multisets")


def points(h):
    meet = defaultdict(set)
    for i, j in combinations(sorted(set(h)), 2):
        meet[cross(LINES[i], LINES[j])].update((i, j))
    return meet


@lru_cache(None)
def local_choices(p):
    """Enumerate possible reduced complete-intersection cones at p."""
    elements = [g for g in G if fixed(g, p)]
    contact = [g for g in elements if intersection(g, E) == -4]
    other = [g for g in elements if intersection(g, E) == 1]
    near = {g: {u for u in elements if intersection(g, u) == -4} for g in elements}
    out = defaultdict(list)
    for t, r in [(2, 1), (3, 2), (4, 4)]:
        for a in combinations(contact, t):
            if len(set(map(contact_line, a))) < 2:
                continue
            for b in combinations(other, r):
                local = set(a+b+(E,))
                if all(len(near[u] & local) == t for u in local):
                    out[a].append(b)
    return out


def neighborhoods():
    tally = Counter()
    for h in shapes():
        tally["orbits"] += 1
        meet = points(h)
        counts = Counter(sum(h.count(j) for j in indices) for indices in meet.values())
        if set(counts)-{2, 3, 4} or counts[2]+2*counts[3]+4*counts[4] != 12:
            continue
        tally["profiles"] += 1
        choices = [combinations(EDGES[LINES[i]], m) for i, m in sorted(Counter(h).items())]
        for selected in product(*choices):
            tally["stars"] += 1
            near = sum(selected, ())
            tabs = []
            for p in meet:
                a = tuple(sorted(t for t in near if fixed(t, p)))
                options = local_choices(p).get(a)
                if not options:
                    break
                tabs.append(options)
            else:
                tally["nonempty"] += 1
                tally["partial"] += prod(map(len, tabs))
                yield (E,)+near, sorted(tabs, key=len)
    check(tally == dict(orbits=648, profiles=139, stars=1325, nonempty=347, partial=86657),
          ("neighborhood counts", tally))
    print("Line and point counts", dict(tally), file=sys.stderr)


def kernel(rows, n):
    """Nullspace basis, allowing arbitrary pivot order in the input."""
    a = [list(r) for r in rows]
    pivots = []
    for j in range(n):
        h = len(pivots)
        k = next((k for k in range(h, len(a)) if a[k][j]), None)
        if k is None:
            continue
        pivots.append(j)
        a[h], a[k] = a[k], a[h]
        scale = mul[inverse[a[h][j]]]
        a[h] = [scale[z] for z in a[h]]
        for k, r in enumerate(a):
            if k != h and r[j]:
                factor = mul[r[j]]
                a[k] = [sub[x][factor[y]] for x, y in zip(r, a[h])]
    basis = []
    for j in range(n):
        if j not in pivots:
            z = [0]*n
            z[j] = 1
            for k, i in enumerate(pivots):
                z[i] = sub[0][a[k][j]]
            basis.append(z)
    return basis


@lru_cache(None)
def restriction(g):
    """Rows for a cubic vanishing on (x,gx) over the residue field."""
    linear = [t[k:k+3] for t in (E, g) for k in (0, 3, 6)]
    support = [[(i, v) for i, v in enumerate(row) if v] for row in linear]
    out = [[0]*56 for _ in TRIPLES]
    for j, col in enumerate(CUBICS):
        for a, b, c in product(*(support[i] for i in col)):
            r = out[TRIPLES.index(tuple(sorted((a[0], b[0], c[0]))))]
            r[j] = add(r[j], mul[mul[a[1]][b[1]]][c[1]])
    return out


def push(basis, row):
    r = list(row)
    for j, u in basis:
        if r[j]:
            scale = mul[r[j]]
            r = [sub[x][scale[y]] for x, y in zip(r, u)]
    j = next((k for k, x in enumerate(r) if x), None)
    if j is not None:
        scale = mul[inverse[r[j]]]
        basis.append((j, [scale[x] for x in r]))


def partials(star, tabs):
    forms = kernel([r for t in star for r in restriction(t)], 56)
    n = len(forms)
    check(n >= 3, "star alone")
    matrices = {u: [[dot(r, w) for w in forms] for r in restriction(u)]
                for tab in tabs for cell in tab for u in cell}

    def extend(fixed, pivots, layer):
        if layer == len(tabs):
            check(len(set(fixed)) == len(fixed) == 19, "distinct partial planes")
            coeffs = kernel([u for j, u in pivots], n)
            yield fixed, [[dot(r, c) for c in zip(*forms)] for r in coeffs]
            return
        for cell in tabs[layer]:
            new = pivots.copy()
            for u in cell:
                for row in matrices[u]:
                    push(new, row)
                if len(new) > n-3:
                    break
            if len(new) <= n-3:
                yield from extend(fixed+cell, new, layer+1)
    yield from extend(star, [], 0)


def condition(forms, g):
    """A zero restriction, one projective condition, or an impossibility."""
    first = None
    for row in restriction(g):
        v = tuple(dot(row, w) for w in forms)
        if not any(v):
            continue
        if len(forms) == 3:
            return False
        v = normalize(v)
        if first is not None and first != v:
            return False
        first = v
    return first


def configurations():
    skew = [g for g in G if intersection(g, E) == 0]
    check(len(skew) == 935, "skew planes")
    dims, completed, valid = Counter(), Counter(), []
    for star, tabs in neighborhoods():
        for v, forms in partials(star, tabs):
            d = len(forms)
            check(d in (3, 4), "larger cubic space needs a new search")
            dims[d] += 1
            bins = defaultdict(list)
            for g in skew:
                key = condition(forms, g)
                if key is not False:
                    bins[key].append(g)
            free = bins.pop(None, [])
            check(len(free) <= 8, "free subset needs further enumeration")
            candidates = [free] if len(free) == 8 else []
            candidates += [free+part for part in bins.values() if len(free)+len(part) >= 8]
            for extra in candidates:
                check(len(extra) == 8, "skew subset needs further enumeration")
                full = tuple(sorted(v+tuple(extra)))
                completed[d] += 1
                if all(Counter(intersection(t, u) for u in full) ==
                       {21: 1, -4: 6, 1: 12, 0: 8} for t in full):
                    valid.append(full)
    check(dims == {3: 324, 4: 379} and completed == {3: 320, 4: 77},
          ("cubic filter", dims, completed))
    check(len(set(valid)) == len(valid) == 365, "complete configurations")
    print("Cubic dimensions", dims, "completions", completed, "regular", len(valid),
          file=sys.stderr)
    return valid


def group_table():
    """Build the group product as exact base-25 matrix indices."""
    raw = np.array(G, dtype=np.int64).reshape(-1, 3, 3)
    a, b = raw % 5, raw//5
    def key(m):
        return m.reshape(-1, 9) @ np.array([25**i for i in range(9)], dtype=np.int64)
    order = np.argsort(key(raw))
    keys = key(raw)[order]

    def encode(m):
        v = key(m)
        positions = np.searchsorted(keys, v)
        check(np.all(keys[positions] == v), "multiplication closure")
        return order[positions]

    table = np.array([encode((u@a+2*v@b) % 5+5*((u@b+v@a) % 5)) for u, v in zip(a, b)])
    index = {x: j for j, x in enumerate(G)}
    center = (1, 4, 12, 17, 13, 18)
    reps = np.array([index[x] for x in G
                     if x == min(tuple(mul[c][u] for u in x) for c in center)])
    inv = np.array([index[tuple(bar[x[3*j+i]] for i, j in product(range(3), repeat=2))]
                    for x in G])
    check(len(reps) == 216 and np.all(table[np.arange(len(G)), inv] == index[E]),
          "unitary group")
    return index, table, inv, table[table[reps], inv[reps, None]]


def canonical(configs):
    index, table, inv, conj = group_table()
    result = set()
    for v in configs:
        vi = np.array([index[t] for t in v])
        normalized = table[inv[vi, None], vi]
        arrays = np.sort(conj[:, normalized].reshape(-1, 27), axis=1).astype(">u2")
        smallest = min(r.tobytes() for r in arrays)
        result.add(tuple(int(i) for i in np.frombuffer(smallest, dtype=">u2")))
    check(len(result) == 42, "number of orbits")
    return [tuple(G[i] for i in k) for k in sorted(result)]


# Work in Z[omega] with omega^2+omega+1=0. The output block is scaled
# by delta = 1+2*omega, so that no denominators are needed.
def multiply(p, q):
    a, b = p
    c, d = q
    return a*c-b*d, a*d+b*c-b*d


def digits():
    out = {0: (0, 0)}
    for code, z in zip((1, 12, 17), ((1, 0), (0, 1), (-1, -1))):
        for sign in (1, -1):
            j = mul[sign % 5][code]
            pair = tuple(sign*a for a in z)
            out[j] = pair
            out[mul[mul[2][10]][j]] = multiply((1, 2), pair)
    check(len(out) == 13, "integral graph alphabet")
    return out


LIFT = digits()


def scaled(g):
    return [LIFT[mul[mul[2][10]][v]] for v in g]


def exact_restriction(g):
    vals = [LIFT[int(i == j)] for i, j in product(range(3), repeat=2)]+scaled(g)
    support = [[(i, v) for i, v in enumerate(vals[j:j+3]) if v != (0, 0)]
               for j in range(0, 18, 3)]
    result = [[(0, 0)]*56 for _ in TRIPLES]
    for j, col in enumerate(CUBICS):
        for a, b, c in product(*(support[i] for i in col)):
            r = result[TRIPLES.index(tuple(sorted((a[0], b[0], c[0]))))]
            v, w = multiply(multiply(a[1], b[1]), c[1])
            r[j] = (r[j][0]+v, r[j][1]+w)
    for row in result:
        yield [x for a, b in row for x in (a, -b)]
        yield [x for a, b in row for x in (b, a-b)]


def equations(v):
    rows = [r for g in v for r in exact_restriction(g)]
    m = DomainMatrix.from_list_sympy(len(rows), 112, rows)
    # Canonical rational row space, with a pivot on both coordinates
    # of each of the three free field variables.
    reduced, pivots = m.nullspace().to_field().rref()
    check(len(pivots) == 6 and all(pivots[i] % 2 == 0 and pivots[i]+1 == pivots[i+1]
                                   for i in (0, 2, 4)), "cubic net")
    rows = reduced.clear_denoms_rowwise()[1].to_Matrix().tolist()
    return [[[int(a), int(b)] for a, b in zip(row[::2], row[1::2])] for row in rows[::2]]


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="write catalogue to stdout")
    args = parser.parse_args()
    reps = canonical(configurations())
    data = [{"graphs": [list(g) for g in v], "cubics": equations(v)} for v in reps]
    if args.emit:
        print("[\n"+",\n".join(json.dumps(obj, separators=(",", ":")) for obj in data)+"\n]")
    else:
        saved = json.loads(Path(__file__).with_name("split_cubics.json").read_text())
        check(data == saved, "catalogue differs")
        print("All 42 split cubic complete-intersection orbits reproduced.")
