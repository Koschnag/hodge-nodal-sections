"""Two orbits of 729 double contacts, computed over Q(sqrt(-3))."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import gcd, lcm, prod

from sympy.polys.matrices import DomainMatrix

from extension_bounds import action
from fermat_five import check, times
from plane_motion import (K, X, configuration, forms, gradient, local, mu,
                          normal, omega, packets, target)
from split_minimum import MU
from split_transfer import BASIS, INDEX, lines


ZERO = (0, 0, 0)
ALL = list(product(range(3), repeat=3))
PROJECTIVE = [v for v in ALL if any(v) and next(i for i in v if i) == 1]
N = 9*28
WIDTH = 192+9*9
# S has degree <= 2. T has at most 12 finite poles counted with multiplicity
# and grows at most linearly, so the first 14 Laurent coefficients suffice.
NS, NT = 3, 14
NO = NS+NT


def dot(u, v):
    return sum(a*b for a, b in zip(u, v)) % 3


def label(g):
    return g[0][0], g[1][0], MU.index(times(g[3][:3]))


@lru_cache(None)
def translates(t, group, marked):
    out = []
    for g in group:
        q = action(t, g)
        if q in marked:
            out.append((q, g[0], tuple(MU.index(v) for v in g[3][:3]), label(g)))
    return out


def contributors(group, graphs, seeds):
    # A column is one unsymmetrized motion. Each term specifies its original
    # graph, the left side of (1), and the data for V = c*n*x^e/l^d.
    j = 0
    for b, line in packets(group, graphs, seeds):
        l, n = normal(line)
        factor, scales, _ = local(b, line)
        for e in BASIS[len(b)]:
            f = factor*prod(t**k for t, k in zip(X, e))
            for t, scale in zip(b, scales):
                yield j, t, scale*f, -scale, n, e, l, len(b)-1
            j += 1
    check(j == 192, "all subcycles")
    for t in seeds:
        for i, h in product(range(3), repeat=2):
            n = tuple(K.convert(int(k == i)) for k in range(3))
            e = tuple(int(k == h) for k in range(3))
            yield j, t, -gradient(i)*X[h], K.one, n, e, None, 0
            j += 1
    check(j == WIDTH, "all linear corrections")


def build():
    group, graphs, seeds, _ = configuration()
    group, seeds = tuple(group), tuple(seeds)
    parts = list(packets(group, graphs, seeds))
    pairs = [parts[2][0], parts[20][0]]
    pair, label0 = parts[2]
    ell, _ = normal(label0)
    x, y, z = X
    check(forms(pair[0]) == [z, y, x] and forms(pair[1]) == [omega*y, omega**2*z, x]
          and ell == [K.zero, K.one, -omega**2], "contact pair and equation")
    check(pairs[1][0] == (5, 5, 5, 5, 11, 14, 11, 5, 14), "second seed")
    check(len(set(pairs[0]+pairs[1])) == 4, "distinct seeds")
    seen = set()
    for b in pairs:
        check(lines(b[0], graphs, True)[label0] == list(b), "isolated pair on this line")
        check(local(b, label0)[-1] == [K.one, -K.one], "reflection eigenvalue")
        seen.update(tuple(sorted(action(t, g) for t in b)) for g in group)
    check(len(seen) == 1458, "free and disjoint orbits")
    check(len(set(map(label, group))) == 27, "quotient order")
    marked = frozenset(seeds+pairs[0]+pairs[1])
    poles = [{}, {}]
    out = defaultdict(lambda: K.zero)
    for j, t, f, c, n, e, l, d in contributors(group, graphs, seeds):
        for q, a, phases, w in translates(t, group, marked):
            if q in seeds:
                offset = 28*seeds.index(q)
                for k, v in f.items():
                    r = tuple(k[h] for h in a)
                    out[j, offset+INDEX[6][r], w] += v*mu[-dot(phases, r) % 3]
            if q in pairs[0]:
                index = 0
            elif q in pairs[1]:
                index = 1
            else:
                continue
            pair = pairs[index]
            pos = N+index*NO
            k = tuple(e[h] for h in a)
            num = c*mu[(2*k[1]-dot(phases, k)) % 3]
            direction = [n[h]*mu[b] for h, b in zip(a, phases)]
            if d:
                form = [l[h]*mu[-b % 3] for h, b in zip(a, phases)]
                if all(u == v*form[1] for u, v in zip(form, ell)):
                    check(d == 1 and not direction[0], "simple pole")
                    if q == pair[0]:
                        out[j, pos+k[0], w] += num*direction[1]/form[1]
            if not direction[0]:
                continue
            num *= (1 if q == pair[0] else -1)*direction[0]
            if not d:
                out[j, pos+NS+1-k[0], w] += num
                continue
            u = -(form[1]*omega**2+form[2])/form[0]
            poles[index][u] = max(poles[index].get(u, 0), d)
            v = num/form[0]**d
            for h in range(NT):
                i = h+k[0]-d-1
                if i >= 0:
                    out[j, pos+NS+h, w] += v*u**i*(1 if d == 1 else i+1)
    check([sum(row.values()) for row in poles] == [12, 11], "degree bound for the denominator")
    rhs = {}
    for i, t in enumerate(seeds):
        for k, v in target(t).items():
            rhs[28*i+INDEX[6][k]] = -v
    rhs[N+2*NO] = K.one
    return [(j, r, w, v) for (j, r, w), v in out.items() if v], rhs


def echelon(rows, width):
    m = DomainMatrix.from_dod({j: row for j, row in enumerate(rows) if row},
                              (len(rows), width), K)
    rr, pivots = m.to_sparse().rref()
    return rr.to_dod(), pivots


def image(data, a):
    # Rows with pivots after the incidence coordinates span precisely
    # the attainable contact data and speed subject to incidence.
    terms, rhs = data
    rows = [defaultdict(lambda: K.zero) for _ in range(WIDTH)]
    roots = {v: mu[dot(a, v)] for v in ALL}
    for j, r, w, c in terms:
        rows[j][r] += roots[w]*c
    rows = [{r: v for r, v in row.items() if v} for row in rows]
    if a == ZERO:
        rows.append(rhs)
    rr, piv = echelon(rows, N+2*NO+1)
    return [[rr[i].get(j, K.zero) for j in range(N, N+2*NO+1)]
            for i, k in enumerate(piv) if k >= N]

def contact_space(images, chars, points, pairing):
    return [[[mu[pairing(a, v)]*c for c in row]
             for a in chars for row in images[a]] for v in points]


def fit(space, mask, offset):
    # A final pivot means that span contains the vector with zero selected
    # entries at all contacts and base speed one.
    rows = []
    for blocks in zip(*space):
        a = []
        for b, t in zip(blocks, mask):
            a.extend(b[offset:offset+NS] if t == 0 else b[offset+NS:offset+NO])
        a.append(blocks[0][-1])
        rows.append({j: v for j, v in enumerate(a) if v})
    _, piv = echelon(rows, len(a))
    return len(piv), piv[-1] == len(a)-1


def index_three(images):
    count = 0
    for a in PROJECTIVE:
        chars = [tuple(i*k % 3 for k in a) for i in range(3)]
        space = contact_space(images, chars, range(3), lambda b, v: chars.index(b)*v % 3)
        for mask in ((0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)):
            for offset in (0, NO):
                _, ok = fit(space, mask, offset)
                check(not ok, "index-three exclusion")
                count += 1
    check(count == 104, "all index-three cases")


@lru_cache(None)
def parts(v):
    # Constant term and coefficient of sqrt(-3).
    q = v.to_list()
    return ((q[-1] if q else 0), (q[0] if len(q) == 2 else 0))


def integral(row):
    q = [parts(v) for v in row]
    den = lcm(*(int(c.denominator) for pair in q for c in pair))
    return [int(c*den) for pair in q for c in pair]


def normalize(row):
    d = gcd(*row)
    return [a//d for a in row] if d > 1 else row


def lead(row):
    return next((i//2 for i, a in enumerate(row) if a), None)


def reduce_one(row, piv):
    # Pivots have real integer leads. Their second stored rows are
    # their multiples by sqrt(-3), so this is ordinary field elimination.
    while True:
        j = lead(row)
        if j not in piv:
            return j, row
        a, b = row[2*j:2*j+2]
        p, q = piv[j]
        d = p[2*j]
        if b:
            row = [d*x-a*y-b*z for x, y, z in zip(row, p, q)]
        else:
            row = [d*x-a*y for x, y in zip(row, p)]
        if (abs(d)+abs(a)+abs(b)).bit_length() > 25:
            row = normalize(row)


def times_root(row):
    return [v for a, b in zip(row[::2], row[1::2]) for v in (-3*b, a)]


def extend(piv, rows, last):
    out = piv.copy()
    for row in rows:
        j, v = reduce_one(row, out)
        if j is None:
            continue
        if j == last:
            return None
        a, b = v[2*j:2*j+2]
        if b:
            v = [a*x-b*y for x, y in zip(v, times_root(v))]
        v = normalize(v)
        check(v[2*j] and not v[2*j+1], "real nonzero pivot")
        out[j] = v, times_root(v)
    return out


def project(piv, row):
    # Eliminate every pivot before deleting those coordinates.
    for j in sorted(piv):
        a, b = row[2*j:2*j+2]
        if a or b:
            u, v = piv[j]
            d = u[2*j]
            row = normalize([d*x-a*y-b*z for x, y, z in zip(row, u, v)])
    return [x for i, x in enumerate(row) if i//2 not in piv]


def constraints(space, off):
    # Change variables so that the last coordinate is the base speed.
    speed = [r[-1] for r in space[0]]
    j = next(i for i, v in enumerate(speed) if v)
    width = len(speed)
    basis = [i for i in range(width) if i != j]
    out = []
    for block in space:
        conditions = []
        for indices in (range(off, off+NS), range(off+NS, off+NO)):
            rows = []
            for h in indices:
                c = block[j][h]/speed[j]
                rows.append(integral([block[i][h]-c*speed[i] for i in basis]+[c]))
            conditions.append(rows)
        out.append(conditions)
    return out



POINTS = list(product(range(3), repeat=2))


def canonical(mask):
    return all(mask <= tuple(mask[3*((i+a) % 3)+(j+b) % 3] for i, j in POINTS)
               for a, b in POINTS)


def search(left, right):
    accepted = []

    def patterns(todo, k=0, piv=None, mask=(), translate=False):
        if k == len(todo):
            yield piv, mask
            return
        if piv is None:
            piv = {}
        for bit, rows in enumerate(todo[k]):
            if translate and k == 8 and not canonical(mask+(bit,)):
                continue
            q = extend(piv, rows, len(rows[0])//2-1)
            if q is not None:
                yield from patterns(todo, k+1, q, mask+(bit,), translate)

    for piv, mask in patterns(left, translate=True):
        accepted.append(mask)
        rest = [[[project(piv, row) for row in rr] for rr in blocks] for blocks in right]
        # Once the first mask is fixed, no translation is used for the second.
        check(next(patterns(rest), None) is None, "two-orbit obstruction")
    return len(accepted)


def separate(images):
    # The pure phase subgroup. Direct echelon checks independent of the
    # integer elimination used for the larger search.
    chars = [(a, b, 0) for a, b in POINTS]
    space = contact_space(images, chars, POINTS, dot)
    for offset, word, rank, reduced in ((0, "000001010", 37, 32),
                                        (NO, "000001110", 44, 38)):
        mask = tuple(map(int, word))
        check(fit(space, mask, offset) == (rank, True), "separate lift")
        for i, b in enumerate(mask):
            if b:
                new = mask[:i]+(0,)+mask[i+1:]
                check(fit(space, new, offset) == (reduced, False), "nonzero smoothing")


def main():
    data = build()
    images = {a: image(data, a) for a in ALL}
    index_three(images)
    separate(images)
    counts = []
    for n in PROJECTIVE:
        u, v = [k for k in PROJECTIVE if dot(n, k) == 0][:2]
        chars = [tuple((a*i+b*j) % 3 for i, j in zip(u, v)) for a, b in POINTS]
        check(len(set(chars)) == 9, "two independent characters")
        space = contact_space(images, chars, POINTS, lambda a, w: dot(POINTS[chars.index(a)], w))
        counts.append(search(constraints(space, 0), constraints(space, NO)))
    check(counts == [10, 0, 11, 11, 0, 11, 11, 0, 2, 2, 0, 10, 10], "first orbit counts")
    print("First orbit masks up to translation", counts)
    print("Separate contact lifts and joint obstruction for 13 normal subgroups verified.")


if __name__ == "__main__":
    main()
