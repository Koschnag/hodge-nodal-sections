"""Exact search for a circuit on (P^1)^4 and checks of its normal derivatives."""
from collections import defaultdict
from itertools import combinations_with_replacement, permutations, product
from math import factorial, prod

import sympy as sp

from fermat_five import check

BOX = list(product(range(3), repeat=4))
x, y, z, t = coords = sp.symbols("x y z t")


def character(a, weights, k):
    return tuple(sum(e*w[i] for e, w in zip(a, weights)) % d
                 for i, d in enumerate((2, k)))


def frequency_blocks(weights, k):
    grouped = defaultdict(list)
    for a in BOX:
        centered = tuple(i-1 for i in a)
        grouped[character(centered, weights, k)].append(a)
    return grouped


def directions(blocks):
    # The five rows impose the value and four logarithmic first derivatives.
    for c, exps in sorted(blocks.items()):
        u = sp.Matrix(exps)
        for coeff in sp.ones(1, u.rows).col_join(u.T).nullspace():
            h = u.T*sp.diag(*coeff)*u
            f = sum(v*prod(X**a for X, a in zip(coords, e))
                    for v, e in zip(coeff, exps) if v)
            yield c, h, f


def minors(h):
    return sp.Matrix([h[:2, 2:].det(), h[[0, 2], [1, 3]].det()])


def add(c, d, k):
    return (c[0]+d[0]) % 2, (c[1]+d[1]) % k


def discover():
    # No equation for a supporting surface or divisor is input to this search.
    r = sp.Symbol("r")
    trials = circuits = 0
    for k in (2, 4, 6, 8, 10):
        group = set(product(range(2), range(k)))
        choices = sorted(w for w in group if w != (0, 0) and w[1] <= k//2)
        for weights in combinations_with_replacement(choices, 4):
            trials += 1
            blocks = frequency_blocks(weights, k)
            missing = group.difference(blocks)
            if len(missing) != 1:
                continue
            target, = missing
            circuits += 1
            candidates = [(c, h, f) for c, h, f in directions(blocks)
                          if not h.is_zero_matrix]
            for i, (c, a, p) in enumerate(candidates):
                for d, b, q in candidates[i:]:
                    if add(c, d, k) != target:
                        continue
                    mixed = minors(a+b)-minors(a)-minors(b)
                    if mixed.is_zero_matrix:
                        continue
                    # Quotients of phase factors have order dividing k.
                    if sp.gcd((a+r*b).det(), r**k-1, r) != 1:
                        continue
                    print(f"Search reached {trials} weight lists and {circuits} circuits.")
                    return k, weights, target, p, q
    raise ArithmeticError("no witness")


def check_discovery():
    k, weights, target, p, q = discover()
    check((k, weights, target) == (10, ((0, 1), (0, 1), (0, 2), (1, 2)), (0, 5)),
          "discovered orbit")
    check(sp.expand(p-(t**2*(z+y**2-2*x*y)+x**2*y**2*z-y**2*z**2)) == 0,
          "first frequency")
    check(sp.expand(q-(x-y)*(t**2*x*y*z**2-1)) == 0, "second frequency")
    f = p+q
    blocks = frequency_blocks(weights, k)
    check(len(blocks) == 19 and sum(map(len, blocks.values())) == 81, "evaluation rank")
    basis = list(directions(blocks))
    check(len(basis) == 23, "first-jet kernel")

    # Independent check on the whole kernel after the search, by substitution.
    sub = {y: x, z: x**2}
    def normal(g):
        restrict = lambda u: sp.expand(u.subs(sub, simultaneous=True))
        check(restrict(g) == 0, "contains graph")
        a, b = [restrict(g.diff(v)) for v in (y, z)]
        la = a.subs({x: 0, t: 0})
        mu = b.subs({x: 0, t: 1})
        r = (a-la*(1-x**6*t**2)).coeff(t, 2)
        check(sp.degree(r, x) <= 2 and
              sp.expand(a-la*(1-x**6*t**2)-r*(t**2-x**4)) == 0 and
              sp.expand(b-mu*(t**2-x**4)) == 0, "normal derivatives")
        return sp.Matrix([la, mu])

    scalars = [normal(g) for _, _, g in basis]
    check(normal(f) == sp.Matrix([1, 1]), "two transverse parameters")
    # Polarize the two quadratic symbol tests on the full kernel.
    for i, (c, a, _) in enumerate(basis):
        for j in range(i, len(basis)):
            d, b, _ = basis[j]
            got = sp.zeros(2, 1)
            if add(c, d, k) == target:
                got = 20*(minors(a+b)-minors(a)-minors(b))
            factor = scalars[i][0]*scalars[j][1]+scalars[j][0]*scalars[i][1]
            check(got == factor*sp.Matrix([-160, -80]), "polarized symbol")

    # Work in the quotient by epsilon^2 = u^10 = 1, using raw affine coordinates.
    u, eps = sp.symbols("u eps")
    ideal = sp.groebner([eps**2-1, u**10-1], eps, u)
    def grid(g):
        return ideal.reduce(sp.expand(g.subs({x: u, y: u, z: u**2, t: eps*u**2})))[1]

    check(all(grid(v) == 0 for v in [f]+[f.diff(w) for w in coords]), "double points")
    h = sp.hessian(f, coords).applyfunc(grid)
    check(grid(h.det()) == 400*u**2, "ordinary Hessians")
    check(grid(eps**2*u**18*h.det()) == 400, "normalized Hessians")
    def score(a):
        return minors(a).applyfunc(lambda g: 20*grid(eps*u**9*g).subs({eps: 0, u: 0}))

    swap = [0, 2, 1, 3]
    scores = score(h).row_join(score(h[swap, swap]))
    check(scores == sp.Matrix([[-160, -80], [-80, -160]]) and scores.det() == 19200,
          "two independent tests")
    # Compute the normalized rank-one tensor for every factor permutation.
    # The first marked point has contracted half-Hessian determinant 25.
    distribution = defaultdict(int)
    for order in permutations(range(4)):
        row = score(h[list(order), list(order)])
        matrix = row*row.T/25
        distribution[tuple(matrix)] += 1
    check(dict(distribution) == {(1024, 512, 512, 256): 8,
                                 (256, 512, 512, 1024): 8,
                                 (256, -256, -256, 256): 8}, "normalized tensors")
    print("All 24 factor permutations give three score lines, eight of each.")
    # Reciprocal z chart. The compactified divisor is singular along y=1/z=t=0.
    w = sp.Symbol("w")
    g = sp.cancel(w**2*f.subs(z, 1/w))
    check(all(v.subs({y: 0, w: 0, t: 0}) == 0 for v in
              [g]+[g.diff(a) for a in (x, y, w, t)]), "residual line")
    print("20 marked nodes, rank 19, kernel 23, 276 polarizations and a singular line.")
    print("Two evaluation columns have determinant 19200.")


def elliptic_lift():
    # Coordinates of the two elliptic quotients are x and y. Both are
    # tenth roots of unity on the initial and exchanged configurations.
    check(all(sp.gcd(poly, x**10-1, x) == 1 for poly in (x**3-2*x, x**3-3)),
          "unramified at every marked point")
    for weights in (((0, 1), (0, 1), (0, 2), (1, 2)),
                    ((0, 1), (0, 2), (0, 1), (1, 2))):
        ranks = []
        for i, j in product(range(2), repeat=2):
            box = product(range(3+2*i), range(3+2*j), range(3), range(3))
            chars = {character(e, weights, 10) for e in box}
            ranks.append(len(chars))
        check(ranks == [19, 20, 20, 20] and sum(ranks) == 79, "deck eigenspaces")
    print("Both elliptic pullbacks have 80 marked nodes and evaluation rank 79.")


def permutation_grid(p, m):
    # Split the evaluation map over the fibers y_j^m = lambda_(pi(j)).
    # The character of each exponent modulo m either has p allowed
    # powers of lambda, or p-1 when the residue is m-1.
    labels = range(1, p+1)
    rows = list(permutations(labels))
    check(len(rows) == factorial(p), "permutation count")
    missing = 0
    for short in range(p+1):
        # Only the number of short columns matters, by permutation.
        powers = list(product(*(range(p-(j < short)) for j in range(p))))
        matrix = sp.Matrix([[prod(a**b for a, b in zip(row, col))
                             for col in powers] for row in rows])
        target_rank = factorial(p)-int(short == p)
        check(matrix.rank() == target_rank, "permutation interpolation")
        if short == p:
            signs = sp.Matrix([(-1)**sum(a > b for i, a in enumerate(row)
                                          for b in row[i+1:]) for row in rows])
            check((signs.T*matrix).is_zero_matrix, "alternating obstruction")
            missing += len(rows)-target_rank
    check(missing == 1, "unique missing value")
    size = factorial(p)*m**p
    print(f"Product of {2*p} lines, m={m}: {size} marked points, rank {size-1}.")


if __name__ == "__main__":
    check_discovery()
    elliptic_lift()
    for params in ((2, 2), (3, 3), (4, 2)):
        permutation_grid(*params)
    print("Marked-circuit arithmetic and independent Hessian checks verified.")
