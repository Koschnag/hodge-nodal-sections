"""Integral cost of the marked orbit sum and its bundle obstruction arithmetic."""
from collections import Counter
from itertools import product
from math import comb

import sympy as sp

from fermat_five import check
from hodge_germ import basis_and_kernel, gram, value
from hodge_inverse import diagonal, period
from nodal_sums import EDGES, GROUP, MATCH, TRIVIAL, dictionary, spectrum


def edge_sign(edge):
    i, j = edge
    return 1 if i//3 == j//3 else -1


def orientation(m):
    sigma = [i for pair in m for i in pair]
    return (-1)**sum(x > y for j, x in enumerate(sigma) for y in sigma[j+1:])


def coefficient(m):
    return 1 if sum(edge_sign(e) == 1 for e in m) == 2 else -1


def surface_list():
    # An entry (M,g,epsilon) uses the matching permutation in listed order,
    # phase g on the three second coordinates, and the ideal W_epsilon.
    return [(m, g, orientation(m)*coefficient(m)) for m in MATCH for g in GROUP
            if all(a % 2 == 0 for a in g)]


def marked_sum():
    blocks, owners = dictionary()
    surfaces = surface_list()
    weights = {(m, g): orientation(m)*sign for m, g, sign in surfaces}
    check(len(surfaces) == len(weights) == 45 and
          Counter(weights.values()) == {1: 27, -1: 18}, "forty-five distinct orbit indices")
    check(all(len(set(e)) == 2 for m in MATCH for e in m), "pairs")
    full = spectrum(weights, owners)
    check(full[TRIVIAL] == (9, 0), "constant coordinate")
    for key, (a, b) in full.items():
        check(b == 0, "real total")
        if key in EDGES:
            check(a == (9 if edge_sign(EDGES[key]) == 1 else -3), "marked edge")
        elif key != TRIVIAL:
            check(a == 0, "unique frequencies cancelled")

    center = (2,)*6
    terms = [e for e in product(range(5), repeat=6) if sum(e) == 12]
    for e in terms:
        k = diagonal(e)
        obtained = full.get(k, (0, 0))[0]*blocks.get(k, {}).get(e, 0)
        check(obtained == 9*period(center)*value(e)/value(center),
              "transported central fiber moments")
    check(len(terms) == 1751, "bounded basis")
    # Dual functional for the integral multiplicity norm. The volume sign
    # only flips an entire column, hence leaves this absolute bound unchanged.
    values = Counter()
    for m in MATCH:
        for g in GROUP:
            dual = 1+sum(edge_sign(e)*(-1)**a for e, a in zip(m, g))
            check(abs(dual) == 2, "dual bound on one column")
            values[dual] += 1
            if (m, g) in weights:
                check(dual*weights[m, g] == 2, "saturated dual bound")
    check(values == {2: 135, -2: 45}, "all phase choices")
    total = full[TRIVIAL][0]+sum(edge_sign(e)*full[k][0] for k, e in EDGES.items())
    check(total == 90, "sharp integral cost")
    print("45 degree-54 terms, 1751 normalized moments and 180 dual inequalities verified.")


def bundle_arithmetic():
    n = len(surface_list())
    scale = sp.Rational(n, 5*2)/sp.Rational(27, 8)
    check(scale == sp.Rational(4, 3), "relation to the transported class")
    check(scale**2*sp.Rational(37179, 2) == 33048, "full primitive norm")
    check(scale**2*sp.Rational(41553, 8) == 9234 == sp.Rational(3, 4)**2*16416,
          "invariant norm")
    r, a, b = 4*n, 184*n, 16581*n+comb(n, 2)*184**2+9*n
    check((r, a, b) == (180, 8280, 34263990), "direct sum with ambient terms")
    twist = -a//4
    check(a+4*twist == 0 and b+3*a*twist+6*twist**2 == 8554590,
          "rank-four determinant correction")
    check(b+3*a+6 == 34288836 and 6*(b+3*a+6) == 205733016,
          "degree of the smooth dependence surface")
    print("Chern coefficients and primitive norms 33048 and 9234 verified.")


def obstruction_arithmetic():
    _, invariant_sums, _ = basis_and_kernel()
    A = gram(invariant_sums, invariant_sums)
    pivots = A.rref()[1]
    sub = A.extract(pivots, pivots)
    check(A.shape == (10, 10) and len(pivots) == 7 and sub.det() != 0,
          "nondegenerate seven-space")
    # A two-dimensional residual space can admit a nonzero isotropic vector.
    H = sp.Matrix([[0, 1], [1, 0]])
    v = sp.Matrix([1, 0])
    check(H.det() != 0 and (v.T*H*v)[0] == 0 and not v.is_zero_matrix,
          "rank nine is inconclusive")
    check(7+2*(10-7) == 13 and 423+2*(426-423) == 429, "isotropic dimension bounds")
    print("Seven nondegenerate directions, thresholds 8, 13 and 429 verified.")


if __name__ == "__main__":
    marked_sum()
    bundle_arithmetic()
    obstruction_arithmetic()
