"""Supplement AG. Pair stabilizers on the split planes and normal actions."""
from collections import Counter
from itertools import combinations, permutations, product

from fermat_five import bar, check, dot, inverse, mul, sub, times
from plane_periods import determinant, intersection
from split_incidence import Table
from split_minimum import MU
from split_verify import tests

BLOCKS = (2, 3, 4, 5, 6, 13)
I = (1, 0, 0, 0, 1, 0, 0, 0, 1)


def action(t, move):
    a, b, swap, h = move
    # In the physical graph coordinates t inverse equals minus its
    # conjugate transpose at the chosen prime.
    mat = tuple(sub[0][bar[t[i+3*j]]] for i, j in product(range(3), repeat=2)) if swap else t
    return tuple(times([mat[3*b[i]+a[j]], h[i+3], inverse[h[j]]])
                 for i, j in product(range(3), repeat=2))


def stabilizer(t):
    for a, b, swap in product(permutations(range(3)), permutations(range(3)), range(2)):
        if (swap+sum(p[i] > p[j] for p in (a, b) for i, j in combinations(range(3), 2))) % 2:
            continue
        for ph in product(MU, repeat=4):
            h = (1,)+ph+(inverse[times(ph)],)
            move = (a, b, swap, h)
            if action(t, move) == t:
                yield move


def orbits(table, j):
    t = table.by_type[j][0]
    group = list(stabilizer(t))
    check(len(group)*len(table.by_type[j]) == 2916, "transitive type")
    if j % 7:
        check(len({s[:3] for s in group}) == 36, "isomorphic projection")
    todo = set(table.label)
    todo.remove(t)
    while todo:
        u = min(todo)
        orb = {action(u, s) for s in group}
        g = [s for s in group if action(u, s) == u]
        check(orb <= todo and len(orb)*len(g) == len(group), "pair orbit")
        check({table.label[v] for v in orb} == {table.label[u]}, "second label")
        todo -= orb
        yield table.label[u], t, u, g, intersection(t, u)


def transform(u, s):
    a, _, swap, h = s
    base = u if swap else I
    return tuple(mul[h[i]][base[3*a[i]+j]] for i, j in product(range(3), repeat=2))


def cross(x, y):
    return tuple(sub[mul[x[i-2]][y[i-1]]][mul[x[i-1]][y[i-2]]] for i in range(3))


def difference(t, u):
    return [tuple(sub[x][y] for x, y in zip(t[i:i+3], u[i:i+3])) for i in (0, 3, 6)]


def trivial_point(t, u, g):
    v = next(x for a, b in combinations(difference(t, u), 2) if any(x := cross(a, b)))
    j = next(j for j in range(3) if v[j])
    for s in g:
        mat = transform(u, s)
        y = tuple(dot(mat[k:k+3], v) for k in (0, 3, 6))
        lam = mul[y[j]][inverse[v[j]]]
        check(y == tuple(mul[lam][z] for z in v), "point eigenline")
        if determinant(mat) != times([lam]*3):
            return False
    return True


def line_matrices(t, u, g):
    n = next(w for w in difference(t, u) if any(w))
    j = next(j for j in range(3) if n[j])
    indices = [k for k in range(3) if k != j]
    for s in g:
        mat = transform(u, s)
        e = tuple(dot(n, mat[k::3]) for k in range(3))
        lam = mul[e[j]][inverse[n[j]]]
        check(e == tuple(mul[lam][z] for z in n), "line equation")
        # Action on the two-dimensional kernel, divided by the quotient
        # eigenvalue. This is the dual of the space of normal sections.
        entries = []
        for k in indices:
            f = mat[3*k:3*k+3]
            d = mul[f[j]][inverse[n[j]]]
            entries.extend(mul[inverse[lam]][sub[f[l]][mul[d][n[l]]]] for l in indices)
        yield tuple(entries)


def compose(a, b):
    return tuple(dot(a[k:k+2], b[l::2]) for k, l in product((0, 2), (0, 1)))

def main():
    table = Table()
    hist = Counter()
    facts = Counter()
    for j in range(14):
        values = {tests(t) for t in table.by_type[j]}
        check(len(values) == 1 and any(next(iter(values))), "nonzero type derivative")
        for k, t, u, g, incidence in orbits(table, j):
            if incidence == -4:
                mats = list(line_matrices(t, u, g))
                noncommuting = any(compose(a, b) != compose(b, a) for a, b in combinations(mats, 2))
                hist[j % 7 == k % 7, len(g), noncommuting] += 1
                if len(g) == 4:
                    check({m for m in mats if compose(m, m) == (4, 0, 0, 4)} ==
                          {m for m, s in zip(mats, g) if s[2]}, "order four squares")
                    check(sum(s[2] for s in g) == 2 and
                          all(sub[m[0]][sub[0][m[3]]] == 0 for m, s in zip(mats, g) if s[2]),
                          "opposite type characters")
                if len(g) == 2:
                    check(set(mats) == {(1, 0, 0, 1), (4, 0, 0, 4)}, "monomial signs")
            if j in BLOCKS and k in BLOCKS and incidence:
                if j == k:
                    check(incidence == 1 and trivial_point(t, u, g), "same type point")
                facts[j, k, incidence, len(g)] += 1
    check(hist == {(False, 6, True): 60, (True, 6, True): 4,
                   (True, 4, False): 12, (True, 2, False): 2}, "line actions")
    edges = {(2, 13), (3, 4), (3, 5), (4, 6)}
    for j in BLOCKS:
        check(facts[j, j, 1, 3] == 2 and facts[j, j, 1, 2] == 1, "same type point counts")
        for k in BLOCKS:
            pair = tuple(sorted((j, k)))
            check(facts[j, k, -4, 6] == int(pair in edges) and
                  facts[j, k, -4, 4] == int(pair == (6, 13)) and
                  sum(v for (a, b, i, _), v in facts.items() if (a, b, i) == (j, k, -4)) ==
                  int(pair in edges or pair == (6, 13)), "line orbit counts")
            if pair in edges:
                check(facts[j, k, 1, 4] == 1, "order four point")
            if pair in {(2, 6), (4, 13)}:
                check(facts[j, k, 1, 2] == 2, "order two points")
    print("78 ordered line orbits and the six-type obstruction inputs verified.")


if __name__ == "__main__":
    main()
