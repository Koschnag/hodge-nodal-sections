"""Arithmetic cross-check against the node-count formulas of Note IV.

The inputs here are the degrees of the moving residual complete intersections.
This checks polynomials and inequalities, independently of any topology.
"""
from fractions import Fraction
from itertools import combinations
from math import prod
from sympy import Poly, expand, symbols

x = symbols("x")


def check_counts(rank, bound, degrees, expected, crossing_limit):
    m = bound+x
    polynomials, norms = [], []
    for row in degrees:
        q = prod(row)
        a = sum(row)-6
        C = 36-6*sum(row)+sum(u*v for u, v in combinations(row, 2))
        polynomials.append(expand(q*(m*m-a*m+C)))
        norms.append(q*C-Fraction(q*q, 6))
    counts = [p.subs(x, 0) for p in polynomials]
    crossings = int(Fraction(max(map(prod, degrees))**2, 6)+max(norms))
    if counts != expected or crossings != crossing_limit:
        raise ArithmeticError((counts, crossings))
    gap = expand(2*(polynomials[0]-(rank-1)*crossings)-polynomials[-1])
    for v in [gap]+[u-v for u, v in zip(polynomials[1:], polynomials)]:
        if min(Poly(v, x).all_coeffs()) <= 0:
            raise ArithmeticError(v)
    print(f"m={bound}+x, counts at x=0 {counts}, crossing bound {crossings}, gap {gap}")


if __name__ == "__main__":
    check_counts(1170, 4681, [(3, 4, 3), (4, 4, 3)],
                 [788149656, 1050641568], 492)
    check_counts(1751, 6004, [(3, 3, 3), (3, 4, 3), (4, 4, 3)],
                 [972810351, 1296864324, 1728864288], 505)
