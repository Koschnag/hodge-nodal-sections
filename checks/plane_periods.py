"""Supplements N and O. Run with Python 3 and SymPy. All arithmetic is exact."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import factorial
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from fermat_five import (A, B, C, bar, check, dot, field, gram_entry, group, hermitian,
                         inverse, mu, mul, rank, sub, times)


def conjugate(t):
    return tuple(bar[x] for x in t)


def phase(t, r):
    return tuple(mul[r][i] for i in t[:3])+t[3:]


D = phase(B, 13)
BASIS = (A, B, C, conjugate(C), D)
GRAM = sp.Matrix([[216, 120, -24, -24, -120], [120, 200, -30, -30, 0],
                  [-24, -30, 56, 21, -20], [-24, -30, 21, 56, 30],
                  [-120, 0, -20, 30, 200]])
U = (14, 14, 14, 11, 14, 5, 14, 11, 5)
V = (11, 14, 5, 5, 5, 5, 14, 11, 5)
SEED = (A, U, conjugate(U), V, conjugate(V))
WEIGHTS = (7, -6, 3, 3, 0)
TARGET = (216, -180, 81, 81, -270)


def pair(t):
    return tuple(gram_entry(t, y) for y in BASIS)


def add(x, y):
    return sub[x][sub[0][y]]


def determinant(t):
    return dot(t[:3], [sub[mul[t[3+(i+1)%3]][t[6+(i+2)%3]]]
                          [mul[t[3+(i+2)%3]][t[6+(i+1)%3]]] for i in range(3)])


def ternary(d):
    return [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)
            if max(i, j, d-i-j) < 5]


def obstruction(t):
    """F_10(x,Mx)/5 modulo (5,x_i^5). All relevant multinomials divide by 5."""
    result = {}
    for a in ternary(6):
        n = factorial(6)//5
        for i in a:
            n //= factorial(i)
        value = 0
        for j in (0, 3, 6):
            v = times(t[j+i] for i in range(3) for _ in range(a[i]))
            value = add(value, mul[n % 5][v])
        for f in product(range(3), repeat=3):
            if all(1+f.count(i) == a[i] for i in range(3)):
                value = sub[value][mul[2][times(t[3*j+f[j]] for j in range(3))]]
        result[a] = value
    return result


def quadratic(t):
    o = obstruction(t)
    return mul[inverse[bar[determinant(t)]]][dot(o.values(), [
        o[tuple(4-i for i in a)] for a in o])]


def linear(t):
    """On all 462 sextics, by multiplication in k[x]/(x_0^5,x_1^5,x_2^5)."""
    o = obstruction(t)
    inv = inverse[bar[determinant(t)]]
    rows = ((1, 0, 0), (0, 1, 0), (0, 0, 1), t[:3], t[3:6], t[6:])
    values = {}

    def visit(start, left, e, poly):
        if not left:
            tr = dot(poly.values(), [o[tuple(4-i for i in f)] for f in poly])
            values[e] = mul[inv][tr]
            return
        for i in range(start, 6):
            nxt = tuple(x+int(j == i) for j, x in enumerate(e))
            terms = {}
            for f, c in poly.items():
                for j, b in enumerate(rows[i]):
                    if b and f[j] < 4:
                        g = tuple(x+int(h == j) for h, x in enumerate(f))
                        terms[g] = add(terms.get(g, 0), mul[c][b])
            visit(i, left-1, nxt, terms)

    visit(0, 6, (0,)*6, {(0,)*3: 1})
    check(len(values) == 462, "full sextic basis")
    return values


def rank_field(matrix):
    rows = [list(row) for row in matrix]
    r = 0
    for j in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if p is None:
            continue
        rows[p], rows[r] = rows[r], rows[p]
        for i in range(r+1, len(rows)):
            u = mul[rows[i][j]][inverse[rows[r][j]]]
            rows[i] = [sub[x][mul[u][y]] for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def cubic_rank(t):
    o = obstruction(t)
    return rank_field([[o.get(tuple(i-j for i, j in zip(x, y)), 0)
                        for y in ternary(3)] for x in ternary(9)])


def chart_check():
    """Swap one input with one output, checking all monomials and orientation."""
    count = 0
    for t in sorted(set(BASIS+SEED)):
        values, top = linear(t), quadratic(t)
        for pivot, entry in enumerate(t):
            if not entry:
                continue
            i, j = divmod(pivot, 3)
            rows = [list(t[k:k+3]) for k in (0, 3, 6)]
            d = inverse[entry]
            r = [d if k == j else sub[0][mul[d][rows[i][k]]] for k in range(3)]
            for h in range(3):
                if h != i:
                    rows[h] = [mul[rows[h][j]][d] if k == j else
                               add(rows[h][k], mul[rows[h][j]][r[k]]) for k in range(3)]
            rows[i] = r
            other = tuple(x for row in rows for x in row)
            check(hermitian(other) and add(top, quadratic(other)) == 0, "top chart sign")
            for e, v in linear(other).items():
                swapped = list(e)
                swapped[j], swapped[3+i] = swapped[3+i], swapped[j]
                check(add(v, values[tuple(swapped)]) == 0, "linear chart sign")
            count += 1
    check(count == 75, "all available pivots")
    print("All 463 traces in 75 alternate charts verified.")


def signs():
    check(all(hermitian(t) for t in BASIS + SEED), "graph matrices")
    check(sp.Matrix([pair(t) for t in BASIS]) == GRAM, "five pairings")
    check(GRAM.det() == 4374000000, "independence")
    prod = (1,)*6
    first = [linear(t)[prod] for t in BASIS[:4]]
    second = [quadratic(t) for t in BASIS[:4]]
    check(first == [4, 0, 22, 7] and second == [2, 3, 4, 4], "divided periods")
    answers = {}
    for e, h in product((1, -1), repeat=2):
        numer = (12-15*e+h, 27*e+3*h, 12*h, 12*h)
        coeff = [x % 5 for x in numer]
        answers[e, h] = (dot(coeff, first), dot(coeff, second))
    check(answers == {(1, 1): (0, 2), (1, -1): (1, 3),
                      (-1, 1): (0, 0), (-1, -1): (1, 1)}, "sign obstruction")
    w = sp.Matrix(WEIGHTS)
    check(tuple(GRAM*w/3) == TARGET, "target vector")
    check((w.T*GRAM*w)[0]/(9*1296) == Q(19, 24), "target norm")
    print("Two necessary period tests select (-1,+1).")


def normalize(t):
    """Multiply rows/columns by sixth roots along a fixed spanning forest."""
    z = [None]*6
    for i in range(6):
        if z[i] is not None:
            continue
        z[i] = 1
        todo = [i]
        while todo:
            j = todo.pop()
            for k in range(3):
                dest = k+3 if j < 3 else k
                v = t[3*j+k if j < 3 else j-3+3*k]
                if v and z[dest] is None:
                    goal = min(mul[v][r] for r in mu)
                    z[dest] = mul[goal][inverse[mul[v][z[j]]]]
                    todo.append(dest)
    return tuple(times([t[3*i+j], z[i], z[j+3]]) for i, j in product(range(3), repeat=2))


def representatives():
    rows = [x for x in product(field, repeat=3) if dot(conjugate(x), x) == 4]
    first = {tuple(sorted(min(mul[x][r] for r in mu) for x in row)) for row in rows}
    found = set()
    for x in first:
        for y in rows:
            if dot(conjugate(x), y):
                continue
            cross = [sub[mul[x[i-2]][y[i-1]]][mul[x[i-1]][y[i-2]]] for i in range(3)]
            t = x+y+tuple(mul[2][bar[f]] for f in cross)
            check(hermitian(t), "orthogonal completion")
            found.add(normalize(t))
    return sorted({min(normalize([t[3*i+j] for i in p for j in q])
                       for p, q in product(permutations(range(3)), repeat=2))
                   for t in found})


def plane_lattice():
    reps = representatives()
    check(len(reps) == 20, "row/column representatives")
    types = {}
    hist = Counter()
    for rep in reps:
        for r in mu:
            t = phase(rep, r)
            check(hermitian(t), "phase normalization")
            vector, k = pair(t), cubic_rank(t)
            hist[k] += 1
            for sign in (-1, 1):
                key = tuple(sign*x for x in vector)
                types.setdefault(key, set()).add(k)
    check(hist == {7: 6, 8: 12, 10: 102}, "multiplication ranks")
    vectors = sorted(types)
    check(len(vectors) == 40, "number of vectors")
    exceptions = {v: s for v, s in types.items() if s != {10}}
    expected = {}
    for sign in (-1, 1):
        expected[tuple(sign*x for x in GRAM.row(0))] = {7}
        expected[tuple(sign*x//3 for x in GRAM.row(0))] = {8, 10}
    check(exceptions == expected, "rank sets by vector")
    hermite = hermite_normal_form(sp.Matrix(vectors).T)
    check(hermite == sp.Matrix([[3240, 360, 480, 2880, 1152],
                                [0, 150, 50, 100, 140], [0, 0, 15, 0, 2],
                                [0, 0, 0, 5, 2], [0, 0, 0, 0, 10]]), "column lattice")
    check(tuple(hermite.inv()*sp.Matrix(TARGET)) == (-16, 3, 9, 27, -27), "divisibility")
    print("20 graph representatives, 120 phases, 40 vectors and their lattice verified.")
    return vectors, types


def small_sums(vectors, types):
    pairs = {}
    for i, j in combinations_with_replacement(range(len(vectors)), 2):
        s = tuple(x+y for x, y in zip(vectors[i], vectors[j]))
        pairs.setdefault(s, []).append((i, j))
    hits = []
    for n in (1, 3, 5):
        val = tuple(x*n for x in TARGET)
        check(val not in vectors, "one plane")
        for i, t in enumerate(vectors):
            check(tuple(x-y for x, y in zip(val, t)) not in pairs, "three planes")
        for i, j, k in combinations_with_replacement(range(len(vectors)), 3):
            missing = tuple(x-a-b-c for x, a, b, c in zip(val, vectors[i],
                                                           vectors[j], vectors[k]))
            for p, q in pairs.get(missing, []):
                if p >= k:
                    hits.append((n, (i, j, k, p, q)))
    check(len(hits) == 7 and all(n == 1 for n, _ in hits), "five-plane sums")
    for _, ids in hits:
        check(sum(types[vectors[i]] == {10} for i in ids) >= 4, "at least four full ranks")
    print("Seven five-term patterns (zero-based)", [t for _, t in hits])


def orbit(t):
    """All distinct translates by the product-one diagonal cube roots."""
    return {tuple(times([g[3+i], t[3*i+j], inverse[g[j]]])
                  for i, j in product(range(3), repeat=2)) for g in group
            if all(times([x]*3) == 1 for x in g)}


def intersection(t, w):
    rows = [[sub[t[3*i+j]][w[3*i+j]] for j in range(3)] for i in range(3)]
    return (21, -4, 1, 0)[rank(rows)]


def candidate():
    profiles = [pair(t) for t in SEED]
    check(tuple(map(sum, zip(*profiles))) == TARGET, "seed projection")
    seed = [linear(t) for t in SEED]
    signal = {e: dot([1]*5, [a[e] for a in seed]) for e in seed[0]}
    check(sum(v != 0 for v in signal.values()) == 307, "seed fails")
    fixed = {e for e in signal if len(set(j % 3 for j in e)) == 1}
    check(len(fixed) == 22 and all(signal[e] == 0 for e in fixed), "invariant directions")
    # Replace the three copies of the monomial orbit by three different matchings.
    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    blocks = [orbit(t) for t in roots]
    check(list(map(len, blocks)) == [27, 81, 81, 81, 81, 27, 27], "block sizes")
    cycle = sorted(set.union(*blocks))
    check(len(cycle) == 405 and set(map(conjugate, cycle)) == set(cycle), "reduced and rational")
    check(all(hermitian(t) for t in cycle), "all planes")
    profiles = [pair(t) for t in roots]
    nums = [sum(len(b)*r[i] for r, b in zip(profiles, blocks)) for i in range(5)]
    check(nums == [81*x for x in TARGET], "expanded projection")
    # Recompute on every plane, independently of the character argument.
    total = {e: 0 for e in signal}
    top = 0
    for t in cycle:
        for e, v in linear(t).items():
            total[e] = add(total[e], v)
        top = add(top, quadratic(t))
    check(not any(total.values()) and not top, "462 linear tests and one quadratic test")
    square = sum(len(b)*sum(intersection(t, w) for w in cycle) for t, b in zip(roots, blocks))
    check(square == 45927 and nums[0]//24 == 729, "self-intersection and D")
    print("405 distinct planes, full first tests, second top test and norm verified.")


if __name__ == "__main__":
    signs()
    chart_check()
    small_sums(*plane_lattice())
    candidate()
