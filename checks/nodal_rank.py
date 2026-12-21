"""Exact checks for the rank criterion and the weighted quadric calculation."""
from collections import defaultdict
from itertools import combinations, permutations, product
from math import comb, prod

import sympy as sp

from fermat_five import check
from nodal_quadric import COEFF, JINV, LAM, TYPES, evaluate, exponents


def sextic():
    # The character of simultaneous negation must equal the degree parity.
    reps = [(j, d) for j, data in enumerate(TYPES) for d in sorted(set(permutations(data)))
            if j == 0 or next(p for p, _ in d if p) == 1]
    check(len(reps) == 9, "representatives")
    for degree, expected in ((8, 431), (9, 432), (12, 432)):
        groups = defaultdict(list)
        for e in exponents(6, degree):
            char = tuple((a-b) % 6 for a, b in zip(e[::2], e[1::2]))
            groups[char].append(e)
        check(len(groups) == 108 and all((sum(c)-degree) % 2 == 0 for c in groups),
              "character parity")
        rank = boundary = 0
        for cols in groups.values():
            matrix = sp.Matrix([[evaluate(e, d) for e in cols] for _, d in reps])
            rank += matrix.rank()
            boundary += matrix[3:, :].rank()
        check((rank, boundary) == (expected, 108), "sextic Hilbert functions")
        print(f"degree {degree}: {rank} on all nodes and {boundary} on boundary nodes")

    a = sp.Symbol("a")
    total = 0
    for data, lam, c, den in zip(TYPES, LAM, COEFF, JINV):
        p = [u for u, _ in data]
        s2 = sum(x*y for x, y in combinations(p, 2))
        size = 3*6**sum(t != 0 for t in p)//2
        total += c*size*sp.prod(p)**2/(den*(lam+a*s2))
    check(sp.cancel(total-3/(2*(14-3*a))) == 0, "pencil of extensions")
    check(comb(4+5, 5) == 126, "quartic dimension")


def cubic_quartic():
    # Evaluate on the grid x^3 = 1, y^3 = 1, z^3 = -3 in the chart w=1.
    # Work in the quotient ring over Q, using multiplication by x+2 for lambda.
    basis = list(product(range(3), repeat=3))
    identity = sp.eye(27)
    times_x = sp.zeros(27)
    for j, (i, k, l) in enumerate(basis):
        times_x[basis.index(((i+1) % 3, k, l)), j] = 1
    lam = times_x+2*identity
    check(times_x**3 == identity and lam.det() != 0, "invertible multiplier")

    def ev(degree):
        return identity[:, [j for j, m in enumerate(basis) if sum(m) <= degree]]

    check([ev(deg).cols for deg in (3, 4, 5, 6)] == [17, 23, 26, 27], "grid ranks")
    for d, e, mult, expected in ((4, 3, lam, 1), (3, 4, lam.inv(), 0)):
        a = ev(2*d+e-6).row_join(mult*ev(d+2*e-6))
        b = mult.inv()*ev(3*d-6)
        check(a.rank() == 26 and a.row_join(b).rank() == 26+expected,
              "defect one with different images")
        print(f"target degree {d}: defect 1, primitive rank {expected}")


def blowup():
    # Intrinsic class with the full-circle parametrization in AI.
    counts = [3*6**sum(t != 0 for t, _ in data)//2 for data in TYPES]
    link = sum(n*(2*c)**2 for n, c in zip(counts, COEFF))
    dual = sum(sp.Rational(n*c*lam**2, j)
               for n, c, lam, j in zip(counts, COEFF, LAM, JINV))
    check((link, dual) == (2376, -48), "link norm and quadric sum")
    hessian = sp.diag(*([sp.Matrix([[0, 1], [1, 0]])]*3))
    norm = -sp.Rational(2, 4)/hessian.det()
    q_square = (dual/4)**2/norm
    hl2 = (q_square-link)/6
    x_square = 2*hl2+link
    check((norm, q_square, hl2, x_square) == (sp.Rational(1, 2), 288, -348, 1680),
          "two ambient squares")
    check(6*x_square-2*q_square == 4*link, "blowup identity")
    # Cubic surface in the quartic of AJ, using the normal bundle sequence.
    h = sp.Symbol("h")
    total = (1+h)**2*(1+3*h)/(1+4*h)
    quartic_square = 3*total.series(h, 0, 3).removeO().coeff(h, 2)
    check(quartic_square == 9 and 4*quartic_square-9 == 27, "27 simple links")
    print(f"link sum {link}, quadric square {q_square}, sextic square {x_square}")


def pairing_matrix():
    # Pair-product invariant part of the middle Jacobian ring.
    t = sp.Rational(5, 3)

    def top(m):
        seen = set()
        factor = sp.Integer(1)
        while max(m) > 4:
            if m in seen:
                return 0  # a nonempty loop multiplies the class by t^(2k) != 1
            seen.add(m)
            j = next(i for i in range(3) if m[i] >= 5)
            m = tuple(a+(-4 if i == j else 2) for i, a in enumerate(m))
            factor *= t**2
        check(m == (4, 4, 4), "socle exponent")
        return factor

    def value(m, p):
        return prod(w**k for w, k in zip(p, m))

    def functional(m):
        torus = sum(value(m, p) for p in set(permutations((-2, 1, 1))))
        boundary = sum(value(m, p) for p in set(permutations((0, -1, 1))))/sp.Integer(2)
        return -sp.Rational(1, 32)*(torus/sp.Integer(14)-8*boundary/6+boundary/6)

    basis = [m for m in product(range(5), repeat=3) if sum(m) == 6]
    gram = sp.Matrix([[top(tuple(a+b for a, b in zip(u, v))) for v in basis] for u in basis])
    gram *= -sp.Rational(6*5**6, 4)/(30**6*(1-t**6))
    v = sp.Matrix([functional(m) for m in basis])
    check(gram.rank() == len(basis) == 19, "pair-product Gram rank")
    i = basis.index((2, 2, 2))
    check((v.T*gram.inv()*v)[0] == 1680 and v[i]**2/gram[i, i] == 456,
          "independent primitive squares")
    print("Both squares reproduced from the 19 by 19 residue pairing matrix.")


def weighted():
    # A full square face is impossible. The two missing vertices in any
    # surviving six-vertex set must therefore be opposite.
    cube = set(product((0, 1), repeat=3))
    faces = [{t for t in cube if t[i] == j} for i in range(3) for j in (0, 1)]
    pairs = []
    for n in (6, 7, 8):
        for choices in combinations(sorted(cube), n):
            if any(face.issubset(choices) for face in faces):
                continue
            missing = sorted(cube.difference(choices))
            check(len(missing) == 2 and all(u+v == 1 for u, v in zip(*missing)),
                  "opposite vertices")
            pairs.append(missing)
    check(len(pairs) == 4, "body diagonals")

    x, k = sp.symbols("x k")
    check(sp.expand(((1+x)**2-4)*((1-x)**2-4) - (x*x-1)*(x*x-9)) == 0,
          "equal-pair alternatives")
    check(sp.Rational(1, 4)+sp.Rational(1, 16) != 1+sp.Rational(1, 9),
          "incompatible reciprocal sums")
    for sign in (-1, 1):
        eq = 4*(6*sign-k)-(-6*sign-k)
        check(sp.solve(eq, k) == [10*sign], "unweighted torus parameter")


if __name__ == "__main__":
    sextic()
    cubic_quartic()
    blowup()
    pairing_matrix()
    weighted()
    print("Hilbert ranks, ambient images, blowup squares and weighted-quadric arithmetic verified.")
