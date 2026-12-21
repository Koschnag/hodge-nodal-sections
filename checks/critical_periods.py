"""Supplements R and S. Recover the periods from intersection squares and signs.

The independent variable here is t=k/5. All coefficients are taken modulo
5^60. No root at t=2 is inferred from this finite calculation.
"""
from fractions import Fraction as Q
from math import factorial
from itertools import product
from five_period import N, M, check, residue
from pair_periods import factor


def lift_root(square, first):
    """The unique square root in the specified unit class, one digit at a time."""
    check((first**2-square) % 5 == 0 and first % 5, "simple square root")
    r, modulus = first, 5
    for _ in range(1, N):
        r += ((square-r*r)//modulus*pow(2*r, -1, 5) % 5)*modulus
        modulus *= 5
        check((square-r*r) % modulus == 0, "root precision")
    return r


def central_and_pair():
    f = [factor(i) for i in range(5)]
    a0, a1 = pow(f[0], 6, M), pow(f[1], 6, M)
    A0, A1 = (f[3]**2*f[0]**4) % M, (f[4]**2*f[1]**4) % M
    # From the projected norms. The two central rows fix both signs mod 5.
    solutions = [(x, y) for x, y in product(range(5), repeat=2)
                 if (2*x+4*y-3) % 5 == (x-3) % 5 == 0]
    check(solutions == [(3, 3)], "central signs")
    b3 = lift_root(-a1*pow(16, -1, M) % M, 3)
    b4 = lift_root(-a0*pow(16, -1, M) % M, 3)
    ratio = lift_root(A0*pow(9*A1, -1, M) % M, 2)
    # Store b0/25 and b1/5 in the first two slots of the central list,
    # and B0/(5 B3) in the first slot of the pair list.
    center = [-b4*pow(a0, -1, M), b3*pow(a1, -1, M), 1, b3, b4, 0]
    pair = [ratio*pow(A0, -1, M), -pow(A1, -1, M), 0, 1, ratio, 0]
    return center, pair


def divided_series(values, mixed):
    coeffs = []
    for n in range(96):
        j = n % 6
        if not values[j]:
            coeffs.append(0)
            continue
        if mixed:
            exponents = (3, 3, 0, 0, 0, 0)
            lost = 1 if j != 0 else 0
        else:
            exponents = (0,)*6
            lost = min(j, 2)
        scale = Q(5**(n-lost), factorial(n))
        for a in exponents:
            for index in range(a+n, 5, -6):
                scale *= Q(index-5, 6)
        coeffs.append(residue(scale)*values[j] % M)
    return coeffs


def derivative(poly):
    return [i*poly[i] % M for i in range(1, len(poly))]


def value(poly, t):
    out = 0
    for a in reversed(poly):
        out = (out*t+a) % M
    return out


def root(poly):
    """Lift from the reduction, checking every intermediate zero and its uniqueness."""
    t, power = 0, 1
    for _ in range(N):
        roots = [t+j*power for j in range(5) if value(poly, t+j*power) % (5*power) == 0]
        check(len(roots) == 1, "unique next digit")
        t, power = roots[0], 5*power
    return t


def main():
    check(N == 60 and M == 5**N and 3*96 > 4*(N+2), "precision")
    c, p = central_and_pair()
    g, h = divided_series(c, False), divided_series(p, True)
    dg = derivative(g)
    check([x % 5 for x in g] == [2, 3, 3]+[0]*93, "central reduction")
    check([x % 5 for x in h] == [2, 4]+[0]*94, "pair reduction")
    check(all(value(poly, 2) == 0 for poly in (g, dg, h)), "target congruences")
    check(root(dg) == root(h) == 2, "two finite roots")
    check(value(dg, 7) % 25 and value(h, 7) % 25, "nearby negative control")
    check((45927 % 5, 729 % 5) == (2, 4), "nondivisibility")
    check(11*10**41 < 5**61, "rational height bound")
    print("Both simple roots reduce to 2 modulo 5^60. The critical value passes to the same precision.")
    print("Three normalized series, 60 lifts each of two roots and negative control verified.")


if __name__ == "__main__":
    main()
