"""Supplement R. Construct and check the horizontal functional over Q(u).

No numerical tolerances. The finite Taylor recursion only generates a candidate.
The verifier checks polynomial identities over Z with a degree bound.
"""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import lcm
import sympy as sp

ONE = (1,)*6
PAIRS = [tuple(3*int(k in (i, j)) for k in range(6))
         for i, j in combinations(range(6), 2) if i//3 == j//3]


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def canonical(w):
    a, b = tuple(sorted(w[:3])), tuple(sorted(w[3:]))
    return min(a+b, b+a)


def plus(w, v):
    return canonical(tuple(x+y for x, y in zip(w, v)))


def exponents(r):
    for j in range(3):
        triples = list(combinations_with_replacement(range(j, 6*r+1, 3), 3))
        for a, b in product(triples, repeat=2):
            if a <= b and sum(a)+sum(b) == 6*r:
                yield a+b


GROUPS = [list(exponents(r)) for r in range(6)]
BASIS = [w for row in GROUPS for w in row if max(w) <= 4]
INITIAL = [0, 0, 0, 0, Q(1, 9), Q(-1, 27), 1, Q(-1, 3), 1,
           Q(-741, 1568), Q(-1469, 14112), Q(1469, 42336), Q(585707, 2458624)]


def relations():
    """Each sextic partial derivative times a monomial gives a reduction."""
    for row in GROUPS:
        for w in row:
            for i, q in enumerate(w):
                if q < 5:
                    continue
                b = tuple(x-6*int(i == j) for j, x in enumerate(w))
                same = [plus(b, pair) for pair in PAIRS if pair[i]]
                yield w, tuple(sorted(same)), plus(b, ONE), canonical(b) if q > 5 else None, q-5


def series(initial, count):
    # Series in s=u-1. Pick a single relation for each nonbasis monomial.
    # At s=0 each equation is L_w=(5/3)L_v + known terms. Cycles are harmless.
    steps = {w: (pair, v, b, q) for w, pair, v, b, q in relations()}
    values = {w: [] for row in GROUPS for w in row}

    def term(w, n):
        if w is None or n < 0:
            return 0
        return values[w][n]

    def fill(t, n):
        w, path, rhs = t, [], []
        while len(values[w]) == n and w not in path:
            path.append(w)
            pair, v, b, q = steps[w]
            z = -sum(6*term(x, n-1)+3*term(x, n-2) for x in pair)
            z += 12*term(v, n-1)+3*term(v, n-2)+term(v, n-3)+q*term(b, n)
            rhs.append(Q(z, 6))
            w = v
        ratio = Q(5, 3)
        if w in path:
            start = path.index(w)
            result = sum(ratio**i*z for i, z in enumerate(rhs[start:]))
            result /= 1-ratio**(len(path)-start)
        else:
            result = values[w][n]
        for w, z in reversed(list(zip(path, rhs))):
            result = z+ratio*result
            values[w].append(result)

    for w, x in zip(BASIS, initial):
        values[w].append(Q(x))
    for n in range(count):
        for row in GROUPS:
            for t in row:
                if len(values[t]) == n:
                    fill(t, n)
        for t in BASIS:
            v = plus(t, ONE)
            z = 12*term(v, n)+6*term(v, n-1)+3*term(v, n-2)
            z -= 2*sum(term(plus(t, y), n)+term(plus(t, y), n-1) for y in PAIRS)
            values[t].append(Q(z, n+1))

    return values


def uniqueness():
    # Necessity only. A horizontal functional has these jets for its initial data.
    columns = []
    for j in range(len(BASIS)):
        vals = series([int(i == j) for i in range(len(BASIS))], 3)
        columns.append([vals[t][n] for n in range(4) for t in BASIS[:4]])
    mat = sp.Matrix(columns).T
    ranks = [mat[:4*n, :].rank() for n in range(1, 5)]
    check(ranks == [4, 7, 10, 12], "successive jet ranks")
    check(mat*sp.Matrix(INITIAL) == sp.zeros(16, 1), "line of initial values")
    print("Exact ranks for jets of orders zero to three verified:", ranks)


def generate():
    values = series(INITIAL, 82)
    s = sp.Symbol("s")
    u = 1+s
    poly = 27*u**9*((u**2-3)*(u**2+1))**4
    poly *= ((u**2-9)*((u**3+9*u)**2-(9*u**2+9)**2))**7
    den = list(map(int, sp.Poly(poly, s).all_coeffs()[::-1]))
    nums = {}
    for w, row in values.items():
        scale = lcm(*(x.denominator for x in row))
        v = [x.numerator*(scale//x.denominator) for x in row]
        coeff = [sum(v[i-j]*den[j] for j in range(i+1)) for i in range(82)]
        check(all(x % scale == 0 for x in coeff), "integral numerators")
        nums[w] = [x//scale for x in coeff]
    return den, nums


def evaluate(poly, x):
    value = 0
    for a in reversed(poly):
        value = value*x+a
    return value


def derivative(poly):
    return [i*poly[i] for i in range(1, len(poly))]


def verify(den, nums):
    check(list(map(len, GROUPS)) == [1, 4, 14, 39, 93, 196], "orbit counts")
    check(len(BASIS) == 13 and len(nums) == 347, "basis and table")
    check(set(nums) == {w for row in GROUPS for w in row}, "full set of slots")
    check(den[0] % 5 != 0 and len(den) == 82, "denominator and special value")
    check(all(len(p) == 82 and all(isinstance(z, int) for z in p)
              for p in list(nums.values())+[den]), "integer coefficients and degrees")
    check(all(not any(nums[w]) for w in BASIS[:4]), "annihilate Fil3")
    check(nums[(2,)*6][0] == den[0], "normalization at u=1")
    check(all(Q(nums[w][0], den[0]) == z for w, z in zip(BASIS, INITIAL)), "initial data")
    rules = set(relations())
    check(len(rules) == 589, "all reductions")
    # Independent expansion of each ordered triple for the derivative.
    def terms(w):
        result = []
        for offset in (0, 3):
            for i in range(3):
                x = list(w)
                x[offset+i] += 3
                x[offset+(i+1) % 3] += 3
                result.append(canonical(x))
        return result

    for s in range(165):
        u = 1+s
        a, k = 1-u*u, u**3+9*u
        d, dp = evaluate(den, s), evaluate(derivative(den), s)
        table = {w: evaluate(p, s) for w, p in nums.items()}
        table[None] = 0
        for w, (y, z), v, b, q in rules:
            check(6*table[w]-3*a*(table[y]+table[z])-k*table[v] == q*table[b],
                  ("reduction", s, w, b))
        for w in BASIS:
            left = evaluate(derivative(nums[w]), s)*d-table[w]*dp
            right = -2*u*sum(table[v] for v in terms(w))
            right += (3*u*u+9)*table[tuple(x+1 for x in w)]
            check(left == d*right, ("derivative", s, w))
    print("347 polynomials, 589 reductions and 13 derivatives verified over the integers.")


if __name__ == "__main__":
    uniqueness()
    verify(*generate())
