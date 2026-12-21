"""Supplement AB. All split planes, the third of the class and its minimum."""
from collections import Counter
from itertools import permutations, product

import sympy as sp

from fermat_five import bar, check, hermitian, inverse, mul, sub, times
from plane_periods import A, SEED, cubic_rank, intersection, orbit
from split_planes import I, R, X, ZETA, sextic

MU = (1, 12, mul[12][12])
# The first column phase selects one of the three non-coordinate triangles.
# The alternative T acts by the normalized Fourier transformation.
def frames():
    for perm in permutations(range(3)):
        for phase in product(MU, repeat=3):
            for i in (2, 3):
                yield tuple(times([i, phase[j]])*int(perm[j] == k)
                            for j, k in product(range(3), repeat=2))
                for u in MU:
                    yield tuple(times([i, inverse[mul[2][10]], phase[j],
                                       MU[(perm[j]*k) % 3], u if k == 0 else 1])
                                for j, k in product(range(3), repeat=2))


def cubic_forms(v):
    return sum(t**3 for t in v), sp.prod(v)


def geometry():
    x = sp.Matrix(X)
    s, p = cubic_forms(x)
    check(sp.expand(sp.hessian(sextic(x), X).det()-108000*p*(s**3-27*p**3)) == 0,
          "Hessian")
    T = sp.Matrix(3, 3, lambda j, k: ZETA**((j*k) % 3))/(I*R)
    r = I/R
    b, d = cubic_forms(T*x)
    check(T.det() != 0 and sp.expand(sextic(T*x)-sextic(x)) == 0 and
          sp.expand(b-r*(s+6*p)) == 0 and sp.expand(d-r*(s-3*p)/3) == 0,
          "Fourier transformation")
    # The p^2 coefficient on a graph, up to i/2. Test an over-set
    # containing the coefficient pairs of all R-preserving frames.
    units = [sp.expand(ZETA**a) for a in range(3)]
    rows = {(0, e*u) for e in (1, -1) for u in units}
    rows |= {(sp.expand(6*e*r*u), sp.expand(-e*r*v))
             for e in (1, -1) for u in units for v in units}
    check(len(rows) == 24 and all(sp.expand(b*b-c*c-36*h*k) != 0
                                  for (b, h), (c, k) in product(rows, repeat=2)),
          "27-plane tangent test")


# Digits specify the exact lifts in AB, with i=2 and sqrt(3)=10 in F_25.
MATRICES = (
    (16, 16, 16, 16, 19, 20, 20, 19, 16),
    (5, 5, 5, 5, 14, 11, 5, 11, 14),
    (16, 16, 16, 16, 20, 19, 16, 19, 20),
    (5, 5, 5, 5, 14, 11, 11, 14, 5),
)


def third():
    # Verify the lifts without using the enumeration of the frame group.
    check(mul[10][10] == 3 and mul[2][2] == 4 and
          mul[sub[mul[2][10]][1]][inverse[2]] == 12, "specialization")
    digits = {}
    for j in range(3):
        value = sp.expand(-ZETA**j/R)
        code = times([sub[0][inverse[10]], MU[j]])
        digits[code] = value
        digits[bar[code]] = value.subs(R, -R)
    check(len(digits) == 6, "six codes")
    for t in MATRICES:
        m = sp.Matrix(3, 3, [digits[c] for c in t])
        check(sp.expand(m.det()) != 0 and sp.expand(sextic(m*sp.Matrix(X))+sextic(X)) == 0,
              "plane lift")

    def coset(t, k):
        out = set()
        for a, b, c, d in product(range(3), repeat=4):
            if (a+b) % 3 != k:
                continue
            e = (0, a, b, c, d, -a-b-c-d)
            out.add(tuple(mul[MU[(e[3+i]-e[j]) % 3]][t[3*i+j]]
                          for i, j in product(range(3), repeat=2)))
        check(len(out) == 27, "coset size")
        return out
    m, n, u, v = MATRICES
    blocks = [coset(m, 0), coset(n, 0), coset(n, 1), coset(u, 2), coset(v, 0)]
    gamma = set.union(*blocks)
    check(len(gamma) == 135, "distinct graphs")
    return gamma


def compare(gamma, old):
    def pair(a, b):
        return sum(intersection(t, u) for t in a for u in b)
    # Count every pair directly, without replacing an orbit by one graph.
    check(len(old) == 405 and len(old & gamma) == 108, "comparison support")
    hist = Counter(intersection(t, u) for t in gamma for u in gamma)
    check(hist == {0: 12582, 1: 4860, -4: 648, 21: 135}, "ordered incidences")
    square = sum(k*v for k, v in hist.items())
    mixed = pair(gamma, old)
    total = pair(old, old)
    check((square, mixed, total) == (5103, 15309, 45927) and
          9*square-6*mixed+total == 0, "Hodge norm")
    tests = [(0, 0, 2, 1, 5, 0, 5, 1, 0), (0, 17, 11, 18, 12, 7, 5, 10, 2)]
    check(all(hermitian(t) for t in tests) and
          [pair([t], gamma) for t in tests] == [21, 22], "saturation away from five")
    check(6*square-135**2 == 12393 and 12393 % 5 != 0, "saturation at five")
    check((square-423)//2 == 2340 and (square-423) % 2 == 0, "pair threshold")
    return hist


def projection(graphs, blocks):
    rest = graphs.difference(*blocks)
    while rest:
        one = orbit(min(rest))
        check(one <= rest, "orbit partition")
        blocks.append(one)
        rest -= one
    check(Counter(map(len, blocks)) == {27: 12, 81: 12} and
          sum(map(len, blocks)) == len(graphs) and set.union(*blocks) == graphs,
          "all orbits")
    reps = list(map(min, blocks))
    where = {t: j for j, block in enumerate(blocks) for t in block}
    # Six times the primitive Gram matrix of orbit averages.
    G = sp.Matrix([[sp.Rational(sum(6*intersection(t, u)-1 for u in block), len(block))
                    for block in blocks] for t in reps])
    check(G == G.T and G.rank() == 5 and G[:5, :5].det() != 0, "orbit span")
    C = G[:5, :5].inv()*G[:5, :]
    check(G == C.T*G[:5, :5]*C, "coordinate recovery")
    e = [sp.eye(5)[:, j] for j in range(5)]
    types = e+[e[0]+e[1]-e[3], e[0]+e[2]-e[4]]
    counts = Counter({tuple(v*s): count for v, count in zip(types, [162]+[81]*6)
                      for s in (1, -1)})
    check(Counter(tuple(C[:, where[t]]) for t in graphs) == counts, "signed table")
    check(sum((len(blocks[j])*C[:, j] for j in range(7)), sp.zeros(5, 1)) ==
          81*sp.ones(5, 1), "old class")
    for j, t in enumerate(reps[:5]):
        # A block exchange acts by matrix inversion, which is -conjugate transpose.
        moves = [tuple(sub[0][bar[t[i+3*k]]] for i, k in product(range(3), repeat=2))]
        for p in [(1, 0, 2), (0, 2, 1)]:
            moves.append(tuple(t[p[i]*3+k] for i, k in product(range(3), repeat=2)))
            moves.append(tuple(t[i*3+p[k]] for i, k in product(range(3), repeat=2)))
        check(all(C[:, where[u]] == -e[j] for u in moves), "permutation signs")

    # Exact contact bounds in the positive half of the table.
    positive = [j for j in range(len(blocks)) if sum(C[:, j]) == 1]
    core = [j for j in positive if C[:, j] in e[1:3]]
    mono = [j for j in positive if C[:, j] == e[0]]
    check(len(core) == 2 and len(mono) == 6, "core and monomial orbits")
    for j in core:
        check(cubic_rank(reps[j]) == 10, "injectivity")
        for k in positive:
            check(sum(intersection(reps[j], t) == -4 for t in blocks[k]) == int(k in mono),
                  "core line contacts")
    for j in mono:
        check(sum(intersection(reps[j], t) == -4 for k in core for t in blocks[k]) == 6,
              "monomial incidence cap")
    return {t: tuple(C[:, where[t]]) for t in graphs}, types


if __name__ == "__main__":
    geometry()
    graphs = set(frames())
    check(len(graphs) == 1296 and all(hermitian(t) for t in graphs), "all frames")
    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    start = [orbit(t) for t in roots]
    small = third()
    check(small <= graphs, "new planes in the classification")
    print("Ordered pair counts", dict(compare(small, set.union(*start))))
    projection(graphs, start)
    print("135 planes, third of the 405 class, 1296-plane table and contact bounds verified.")
