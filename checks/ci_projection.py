"""Projection bounds and diagonal symmetry tests for candidate CI classes."""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt, prod

import sympy as sp

from fermat_five import check
from nodal_separator import TAU, plus, top

Z = sp.symbols("z1:7")
M = sp.prod(Z)
F = sum(x**6 for x in Z)-10*M


def determinant_trace(forms):
    """Trace of M^2 times the Jacobian determinant in the F_10 ring."""
    det = sp.Matrix(forms).jacobian(Z).det(method="domain-ge")
    return sum(c*top(plus(e, (2,)*6)) for e, c in sp.Poly(det, *Z).terms() if c)


def projection_controls():
    # The U family in Note III at t=5/3, with rho=3.
    def pieces(row):
        q = sum(x*x for x in row)
        return q, (3*sum(x**4 for x in row)-q*q)/2, sp.prod(row)
    q, a, u = pieces(Z[:3])
    r, b, v = pieces(Z[3:])
    forms = [q, a, r, b, u-3*v, 3*u-v]
    check(sp.expand(sum(f*g for f, g in zip(forms[::2], forms[1::2]))-F) == 0,
          "actual 223 splitting")
    check(determinant_trace(forms) == 0, "moving class has zero invariant projection")
    # The arithmetic constraint is necessary only. Manufacture a false positive
    # to make sure it cannot replace the independent equation test.
    cubes = sp.Matrix([x**3 for x in Z])
    matrix = sp.diag(-sp.Rational(266, 729)**2, 1, 1, 1, 1, 1)
    trace = determinant_trace(cubes)
    check(trace == 729 and -matrix.det()*trace**2 == 266**2, "numerical control")
    check(sp.expand((cubes.T*matrix*cubes)[0]-F) != 0, "false positive rejected")
    change = sp.eye(6)
    change[0, 0], change[1, 4] = -3, 5
    new = change.inv().T*matrix*change.inv()
    check(-new.det()*determinant_trace(change*cubes)**2 == 266**2, "basis change")


def possibilities():
    # These are consequences of the earlier integral normalization, not
    # an independent verification of the crystalline or geometric inputs.
    norm = -sp.Rational(6*5**6, 4)/(30**6*(1-TAU**6))
    period_factor = 5**6/(2*30**6*(1-TAU**6))
    check(sp.cancel(period_factor**2/norm) == sp.Rational(19, 24*2128**2),
          "normalized invariant square")
    limits = {}
    for a, b, c in combinations_with_replacement((1, 2, 3), 3):
        d = a*b*c
        normal = a*b+b*c+a*c-6*(a+b+c)+36
        square = d*normal-sp.Rational(d*d, 6)
        bound = isqrt(int(square*24/19))
        limits[f"{a}{b}{c}"] = tuple(range(d % 2, bound+1, 2))
    check([max(v) for v in limits.values()] == [5, 6, 5, 8, 8, 9, 10, 10, 10, 11],
          "maximum magnitude by type")
    values = limits["333"]
    check(values == (1, 3, 5, 7, 9, 11), "odd-degree possibilities")
    residues = [(266*n)**2 % 256 for n in values]
    check(residues == [100, 132, 196, 36, 164, 68] and len(set(residues)) == 6,
          "eight bits separate six possibilities")
    check(len({x % 128 for x in residues}) < 6, "seven bits collide")
    print("Maximum projection indices:", {k: max(v) for k, v in limits.items()})
    print("Gram residues modulo 256 by absolute index:", dict(zip(values, residues)))
    return values


def symmetry(values):
    # Scalar diagonal actions are divided out by fixing the first exponent.
    order = 6**4
    for n in values:
        total = order*(sp.Rational(27**2, 6)+sp.Rational(19*n*n, 24))
        check(total.is_integer and total % 4 == 2, "orbit total mod four")
    signs = [v for v in product(range(2), repeat=6) if not v[0] and sum(v) % 2 == 0]
    check(len(signs) == 16 and {sum(v) for v in signs[1:]} == {2, 4},
          "nontrivial sign changes")
    for s in signs[1:]:
        def coset(v):
            return min(v, tuple((a+b) % 2 for a, b in zip(v, s)))
        check(len({coset(v) for v in signs}) == 8, "eight self-inverse cosets")
    # Every rank-three subgroup of the 3-part contains a forbidden triple.
    vectors = [v for v in product(range(3), repeat=6) if not v[0] and sum(v) % 3 == 0]
    triples = list(combinations(range(6), 3))
    check(len(vectors) == 81, "3-primary order")
    for functional in vectors[1:]:
        check(any(sum(functional[i] for i in t) % 3 == 0 for t in triples),
              "triple in every hyperplane")
    check(order//9 == 144, "diagonal orbit lower bound")


if __name__ == "__main__":
    projection_controls()
    symmetry(possibilities())
    print("Complete-intersection projection and symmetry arithmetic verified.")
