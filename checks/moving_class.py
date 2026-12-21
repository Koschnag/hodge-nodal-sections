"""Exact tangent tests on the three-parameter Hodge germ, with all phase translates."""
from collections import Counter
from functools import lru_cache
from itertools import product

import sympy as sp

from fermat_five import check
from hodge_germ import basis_and_kernel, gram, multiply, value
from hodge_inverse import diagonal, period
from nodal_quadric import exponents
from three_parameters import PARAMETERS, equations_of_family

CENTER = (2,)*6
BASE = period(CENTER)
Z = sp.Symbol("z")
TESTS = [(0, 0, 0, 0, 3, 3), (0, 0, 0, 1, 1, 4), (0, 0, 0, 2, 2, 2)]


def matchings(indices):
    if not indices:
        yield ()
        return
    for i in range(1, len(indices)):
        for rest in matchings(indices[1:i]+indices[i+1:]):
            yield (indices[0], indices[i])+rest


PAIRS = list(matchings(tuple(range(6))))
PHASES = [(a, b, (-a-b) % 6) for a in range(2) for b in range(6)]


def reduced(poly):
    return sp.rem(sp.expand(poly), Z**2-Z+1, Z)


def individual(ker):
    # Rows are test numerators, columns are T, A, B' in that order.
    def entry(m, f, sigma, phase):
        answer = 0
        for b, c in f.items():
            a = tuple(m[i]+b[i] for i in sigma)
            power = sum(i*j for i, j in zip(a[1::2], phase)) % 6
            answer += c*period(a)*Z**power
        return reduced(answer/BASE)

    dets = Counter()
    for sigma in PAIRS:
        for phase in PHASES:
            mat = sp.Matrix([[entry(m, f, sigma, phase) for f in ker] for m in TESTS])
            dets[reduced(mat.det())] += 1
    check((len(PAIRS), len(PHASES), sum(dets.values())) == (15, 12, 180), "phase count")
    check(0 not in dets and len(dets) == 13 and min(map(abs, dets)) == sp.Rational(440, 27),
          "individual nonzero determinants")
    print("All 180 individual minors nonzero in Q(zeta_6), 13 determinant values.")


@lru_cache(None)
def character_value(e):
    # Pair equal residues. All compatible matchings give the same base moment.
    sigma = sorted(range(6), key=lambda i: e[i] % 6)
    return period(tuple(e[i] for i in sigma))/BASE


def support():
    # A character is a six-tuple modulo 6 and common shift.
    chars = set()
    for e in exponents(6, 12):
        expected = character_value(e)
        found = False
        for sigma in PAIRS:
            a = tuple(e[i] for i in sigma)
            compatible = all((u-v) % 6 == 0 for u, v in zip(a[::2], a[1::2]))
            if compatible:
                found = True
                check(period(a)/BASE == expected, "matching independence")
        if expected:
            check(found, "matching exists")
            chars.add(diagonal(e))
    middle = [e for e in product(range(5), repeat=6) if sum(e) == 12]
    hits = [e for e in middle if character_value(e)]
    check(len(middle) == 1751 and len(hits) == 211 and len(chars) == 136,
          "character and monomial counts")
    check(set(map(diagonal, hits)) == chars, "all characters on the bounded basis")
    return sorted(chars), middle


def kind(c):
    if len(set(c)) == 1:
        return "center"
    if len(set(c)) == 2:
        return "pair"
    if not all(i % 2 == 0 for i in c):
        return "012"
    if len(set(c[:3])) == len(set(c[3:])) == 3:
        return "024-mixed"
    return "024-other"


def transported(c):
    if kind(c) == "center":
        return 1
    if kind(c) != "pair":
        return 0
    i, j = [i for i, k in enumerate(c) if c.count(k) == 2]
    return 1 if i//3 == j//3 else -sp.Rational(1, 3)


def second_order(chars, ker):
    """Use the curve (h,b,w)=(1+t,t,0) in the marked family."""
    pure = [c for c in chars if kind(c) == "024-mixed"]
    index = {c: i for i, c in enumerate(pure)}

    check(len(index) == 12, "second-order candidate count")

    @lru_cache(None)
    def pole_four(e, reverse=False):
        # Factorial-normalized reduction. A bounded exponent of this character
        # and degree 18 cannot occur. Sum the affine recurrence around its cycle.
        ratio = sp.Rational(5, 3)
        v, scale = sp.S.Zero, sp.S.One
        seen = {}
        while e not in seen:
            seen[e] = v, scale
            check(max(e) >= 5, "unexpected bounded degree-18 monomial")
            i = next(i for i in (range(5, -1, -1) if reverse else range(6)) if e[i] >= 5)
            lower = tuple(x-6*int(i == j) for j, x in enumerate(e))
            if e[i] > 5:
                v += scale*sp.Rational(e[i]-5, 6)*character_value(lower)
            e = tuple(x+1 for x in lower)
            scale *= ratio
        base, power = seen[e]
        return base+(v-base)/(1-scale/power)

    coeff, _ = equations_of_family()
    t = sp.Symbol("t")
    curve = {e: f.subs(dict(zip(PARAMETERS, (1+t, t, 0)))) for e, f in coeff.items()}

    def derivative(n):
        values = {e: f.diff(t, n).subs(t, 0) for e, f in curve.items()}
        return {e: v for e, v in values.items() if v}
    first, second = derivative(1), derivative(2)
    expected = {e: -2*v for e, v in ker[0].items()}
    expected.update(ker[1])  # the two supports are disjoint
    check(expected == first, "first derivative of G")
    matrix = sp.zeros(12)
    for row, c in enumerate(pure):
        m = tuple(x % 3 for x in c)
        check(sum(m) == 6 and max(m) == 2, "degree-six test monomial")
        for poly, functional in [(multiply(first, first), pole_four), (second, character_value)]:
            for e, a in poly.items():
                if not a:
                    continue
                exp = tuple(x+y for x, y in zip(e, m))
                col = index.get(diagonal(exp))
                if col is not None:
                    v = functional(exp)
                    if sum(exp) == 18:
                        check(v == pole_four(exp, True), "two reduction orders")
                    matrix[row, col] += a*v
    scaled = 288*matrix
    check(Counter(scaled) == {0: 108, -140: 12, -63: 12, 196: 12},
          "second-order entries")
    check(scaled.det() == 7**16*271**4, "second-order minor")
    print("Second order on (1+t,t,0): scaled determinant 7^16 * 271^4. Unique line verified.")


def joint(ker, mons):
    chars, middle = support()
    check(Counter(map(kind, chars)) ==
          {"center": 1, "pair": 15, "012": 90, "024-mixed": 12, "024-other": 18},
          "character groups")
    index = {c: i for i, c in enumerate(chars)}
    for e in middle:
        hit = character_value(e)
        got = hit*transported(diagonal(e)) if hit else 0
        check(got == value(e)/value(CENTER),
              "independent transported moments")

    def matrix(k):
        vals = Counter()
        for i, m in enumerate(mons):
            for e, coeff in k.items():
                a = tuple(x+y for x, y in zip(m, e))
                v = character_value(a)
                if v:
                    vals[i, index[diagonal(a)]] += coeff*v
        return sp.MutableSparseMatrix(len(mons), len(chars), dict(vals))

    blocks = [matrix(k) for k in ker]
    action = sp.SparseMatrix.vstack(*blocks)
    target = sp.Matrix([transported(c) for c in chars])
    check(action.shape == (1278, 136) and (action*target).is_zero_matrix,
          "common target in tangent kernel")
    left = [i for i, c in enumerate(chars) if not kind(c).startswith("024")]
    singles = [i for i, c in enumerate(chars) if kind(c) == "024-mixed"]
    check([i for i in range(136) if action[:, i].is_zero_matrix] == singles,
          "twelve zero columns")
    for cols, ranks in [(left, [105, 97, 97, 105]), (list(range(136)), [105, 115, 115, 123])]:
        check([len(m[:, cols].rref()[1]) for m in blocks+[action]] == ranks,
              "individual and joint tangent ranks")
    line = -2*blocks[0]+blocks[1]
    check(len(line.rref()[1]) == 123 and (line*target).is_zero_matrix,
          "rank on the mixed curve")
    print("Joint ranks 105/106 and 123/136. Transported line and 12 extra columns verified.")
    second_order(chars, ker)


if __name__ == "__main__":
    directions, invariant_sums, monomials = basis_and_kernel()
    check(len(invariant_sums) == 10 and gram(invariant_sums, invariant_sums).rank() == 7,
          "ten-parameter invariant slice and seven transverse directions")
    print("Invariant tangent rank 7 on the ten-dimensional slice.")
    individual(directions)
    joint(directions, monomials)
