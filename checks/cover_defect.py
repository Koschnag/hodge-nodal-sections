"""Finite graded pullbacks. Test shifts, section counts and a two-block evaluation."""
from itertools import product
from math import comb

import numpy as np

from fermat_five import check


def coefficients(m):
    c = [1]
    for _ in range(6):
        result = [0]*(len(c)+m-1)
        for i, count in enumerate(c):
            for j in range(m):
                result[i+j] += count
        c = result
    return c


def dimension(a):
    return comb(a+5, 5) if a >= 0 else 0


def shifts():
    for m in range(1, 13):
        c = coefficients(m)
        check(c == c[::-1] and sum(c) == m**6, "symmetric regular sequence")
        for t in range(m):
            check(sum(c[t::m]) == m**5 and c[t] > 0, "projective rank")
            for b in range(-2, 15):
                a = m*b+t
                check(sum(k*dimension(b-j) for j, k in enumerate(c[t::m])) == dimension(a),
                      "graded pushforward")
                check(12*m**2*a+54*m**3 == m**3*(12*b+54)+12*m**2*t,
                      "degree with remainder")
        # Downstairs evaluation ranks 431 and 432 are checked in nodal_rank.py.
        for degree in (8, 4, 12):
            for j, k in enumerate(c[::m]):
                r = 6*(m-1)-m*j
                check(c[r] == k and m*(degree+6)-6-r == m*(degree+j),
                      "common block shift")
        check(431*c[0]+432*sum(c[m::m]) == 432*m**5-1, "one surviving defect")
    check(coefficients(2)[::2] == [1, 15, 15, 1], "double cover shifts")
    check((432*2**5, 54*2**3) == (13824, 432), "degree twelve")
    print("Pushforward dimensions and degree corrections verified through m=12.")


P = 1009


def rank(columns):
    matrix = np.array(columns, dtype=np.int64).T.copy()
    row = 0
    for j in range(matrix.shape[1]):
        pivots = np.flatnonzero(matrix[row:, j])
        if not len(pivots):
            continue
        i = row+int(pivots[0])
        matrix[[i, row]] = matrix[[row, i]]
        matrix[row] = (matrix[row]*pow(int(matrix[row, j]), -1, P)) % P
        matrix[row+1:] = (matrix[row+1:]-matrix[row+1:, j:j+1]*matrix[row]) % P
        row += 1
        if row == matrix.shape[0]:
            break
    return row


def example():
    # An evaluation fixture only. No claim that these are nodes of a CI.
    base = [(a*a, 1, 1, 1, 1) for a in range(1, 9)]
    lifts = [(a*s, *signs) for a in range(1, 9) for s in (-1, 1)
             for signs in product((-1, 1), repeat=4)]
    check(set(tuple(x*x for x in p) for p in lifts) == set(base), "squaring fibers")

    def blocks(points, degrees, upstairs):
        scale = np.array([(p[0]**(6 if upstairs else 3)+1) % P for p in points])
        check(bool(np.all(scale)), "multipliers are units")
        inverses = np.array([pow(int(x), -1, P) for x in scale])
        cols = []
        ranks = []
        for degree, weight in zip(degrees, (np.ones_like(scale), scale, inverses)):
            # x0=1, x2^2=...=x5^2=1. These reduced monomials span all evaluations.
            for bits in product((0, 1), repeat=4):
                signs = [(-1)**sum(b for b, x in zip(bits, p[1:]) if x == -1) for p in points]
                for k in range(degree-sum(bits)+1):
                    power = np.array([pow(p[0], k, P) for p in points])
                    cols.append((power*weight*signs) % P)
            ranks.append(rank(cols))
        return len(points)-ranks[1], ranks[2]-ranks[1]

    # Degree pattern d=3, e=2. Compare the direct 256-row matrix with the
    # shifted small ones. Both blocks matter and some positive shifts contribute.
    small = [blocks(base, (2+j, 1+j, 3+j), False) for j in range(4)]
    large = blocks(lifts, (10, 8, 12), True)
    predicted = tuple(sum(a*b for a, b in zip(coefficients(2)[::2], col))
                      for col in zip(*small))
    check([d for d, _ in small] == [3, 2, 1, 0] and large == predicted,
          "direct two-block and three-block pullback")
    print(f"Shifted pairs {small}, full pair {large}. Direct evaluation verified.")


if __name__ == "__main__":
    shifts()
    example()
