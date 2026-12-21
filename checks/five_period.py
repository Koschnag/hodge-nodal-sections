"""Supplement K. Exact finite part of the 5-adic period restriction.

Uses rational arithmetic until reduction of integral combinations. The cited
comparison, pole reduction and Frobenius results are inputs to the manuscript.
"""
from fractions import Fraction as Q
from math import factorial

N = 60
M = 5**N


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def residue(x):
    x = Q(x)
    check(x.denominator % 5 != 0, "nonintegral reduction")
    return x.numerator * pow(x.denominator, -1, M) % M


def alpha(j):
    # Pancratz–Tuitman, Definition 4.1. Equal factor in each of six slots.
    # For 64 digits the bound on m is <=443. Use all r up to 100.
    check(64+3 < 5**3 and 25*(64+3+4) <= 4*444, "Frobenius tail")
    acc, rising = Q(0), Q(1)
    for r in range(101):
        coeff = sum(Q(5**i, factorial(j+5*i)*factorial(r-i)) for i in range(r+1))
        acc += rising*coeff
        rising *= Q(6*r+j+1, 6)
    return residue(acc**6)


def transport(j, h):
    # Keep n=6r+j, r=0,...,15. After division by 25, even the
    # lower bound 3(n-h)/4-2 on the discarded valuation exceeds N.
    check(3*(6*16-1) > 4*(N+2), "Taylor tail")
    total, red = Q(0), Q(1)
    for r in range(16):
        n = 6*r+j
        if n >= h:
            total += red*Q(10**(n-h), factorial(n-h))
        red *= Q(n+1, 6)**6
    return total


def periods():
    al = [alpha(j) for j in range(5)]
    check(al[2] == M-1 and all(al[j]*al[4-j] % M == 1 for j in range(5)),
          "central coefficient and paired Frobenius")
    c0, c1 = Q(-25, al[0]), Q(5, al[1])
    rows = []
    for h in range(2):
        t = [transport(j, h) for j in range(5)]
        row = (t[3]+c1*t[1], t[4]+c0*t[0], -t[2])
        rows.append([residue(q/5**(2-h)) for q in row])
    (a, b, u), (c, d, v) = rows
    print("scaled system mod 5", [[z % 5 for z in row] for row in rows])
    check((a*d-b*c) % 5 != 0, "invertible scaled minor")
    det_inv = pow(a*d-b*c, -1, M)
    b3, b4 = (u*d-b*v)*det_inv % M, (a*v-c*u)*det_inv % M
    check((a*b3+b*b4-u) % M == 0 and (c*b3+d*b4-v) % M == 0, "solved rows")
    r6, r3 = residue(2*c0*b4**2), residue(-2*c1*b3**2)
    check((8*r6-25) % M == 0 and (8*r3-5) % M == 0, "two plane ratios")
    check((4*(1+r6+r3)-19) % M == 0, "total ratio")
    print(f"r6, r3 modulo 5^{N}", r6, r3)
    print(f"b3, b4 modulo 5^{N}", b3, b4)


def heights():
    # Coordinates of R=19440 times the special projection as linear
    # combinations of the integral sums q(S,1296 P*plane).
    R = 19440
    coeffs = ((6, 0, 0), (-3, Q(27, 5), 0), (1, 3, 12))
    for row, norm in zip(coeffs, (6, 3, 15)):
        check(all((Q(R, 1296*norm)*z).denominator == 1 for z in row),
              "integral coordinate scale")
    check(R//1296 == 15 and (R//1296) % 5 == 0, "A absorbs precision loss")
    check(Q(4, 3)+Q(25, 6) < 6 and Q(4, 15)+Q(1, 6) < 6, "quadratic bound")
    check(6*R**2*29*(10**15)**2 < M, "strict height bound")
    check(6+3*Q(25, 4)+15*Q(1, 4) == Q(6*19, 4), "line norm")
    check(Q(6*19, 4*54**2) == Q(19, 1944), "signal coefficient")
    check(1296*Q(19, 1944) == Q(38, 3), "divisibility by three")
    print("Integral coordinates and height bound through degree 10^15 verified.")


if __name__ == "__main__":
    periods()
    heights()
