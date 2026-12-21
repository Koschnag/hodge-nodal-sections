"""Arithmetic of the uniform high-degree smoothing construction."""
from itertools import combinations
from math import comb, factorial, gcd, prod

from fermat_five import check


def root_bound(n, p):
    lo, hi = 0, 1
    while hi**p < n:
        hi *= 2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if mid**p < n:
            lo = mid
        else:
            hi = mid
    return hi


def elementary(weights, p):
    coeff = [1]+[0]*p
    for w in weights:
        for i in range(p, 0, -1):
            coeff[i] += w*coeff[i-1]
    return coeff


def correction(k, p, b):
    # Each row represents p integral degrees. A zero makes a zero K-class.
    digits = [(k//b**i) % b for i in range(p)]
    rows = [[b]*i+[digit]+[1]*(p-i-1) for i, digit in enumerate(digits)]
    check(sum(map(prod, rows)) == k and max(map(sum, rows)) <= p*b, "digit correction")
    return rows


def differences(row, t):
    p = len(row)
    weights = [(t-sum(z), (-1)**(p-1+j))
               for j in range(p+1) for z in combinations(row, j)]
    check(sum(sign == 1 for _, sign in weights) == 2**(p-1), "number of summands")
    moments = [sum(sign*a**i for a, sign in weights) for i in range(p+1)]
    check(moments == [0]*p+[(-1)**(p-1)*factorial(p)*prod(row)], "twisted character")


def test(p):
    q = factorial(p-1)
    # A numerical instance with extra free rank. No cohomological threshold
    # for an unspecified input cycle is inferred from this sample L.
    m = 3+p*2**(p-1)+2*p
    L = 2*q
    while True:
        coeff = elementary([L]*m+[1]*(p-1), p)
        C, D = coeff[p], coeff[p-1]
        b = root_bound(D, p)
        if 2*p*b < L:
            break
        L *= 2
    check((b-1)**p < D <= b**p and gcd(D, q) == 1, "coprime step")
    check(D == sum(comb(m, i)*comb(p-1, i)*L**i for i in range(p)), "step")
    start = C+q*(D-1)+D
    for offset in (0, 1, 2, q, D-1, D, 3*D+17, D**2+1):
        n = start+offset
        k = (n-C)*pow(q, -1, D) % D
        R = (n-C-q*k)//D
        check(R >= 1 and C+D*R+q*k == n, "positive last twist")
        check(elementary([L]*m+[1]*(p-1)+[R], p)[p]+q*k == n, "Chern coefficient")
        for row in correction(k, p, b):
            differences(row, L//2)
    for k in (0, 1, D-1):
        correction(k, p, b)


if __name__ == "__main__":
    for p in range(2, 8):
        test(p)
    print("Smoothing coefficients, digit expansions and Chern moments for p=2..7 verified.")
