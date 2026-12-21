"""Separate the full nodal functional by explicit Jacobian-ring arithmetic."""
from functools import lru_cache
from itertools import permutations

import sympy as sp

from fermat_five import check
from hodge_inverse import compare_nodes, period
from nodal_quadric import exponents

TAU = sp.Rational(5, 3)
COEFFICIENTS = {(0, 2, 4): -9, (0, 3, 3): 9, (1, 1, 4): -99,
                (1, 2, 3): 133, (2, 2, 2): -266}
SEPARATOR = {tuple(i for i in m for _ in range(2)): c
             for row, c in COEFFICIENTS.items() for m in set(permutations(row))}


def plus(e, f):
    return tuple(i+j for i, j in zip(e, f))


@lru_cache(None)
def top(e):
    """Coefficient of M^4. A loop multiplying by a power of 5/3 forces zero."""
    check(len(e) == 6 and sum(e) == 24 and min(e) >= 0, "socle degree")
    seen = set()
    while max(e) >= 5:
        if e in seen:
            return 0
        seen.add(e)
        j = next(i for i in range(6) if e[i] >= 5)
        e = tuple(x+(-5 if i == j else 1) for i, x in enumerate(e))
    check(e == (4,)*6, "unique terminal monomial")
    return TAU**len(seen)


def separator():
    check(len(SEPARATOR) == 19, "symmetric sum convention")
    count = 0
    for e in exponents(6, 12):
        value = sum(c*top(plus(e, b)) for b, c in SEPARATOR.items())
        check(3*value == 29792*period(e), "pairing on every monomial")
        count += 1
    score = sum(c*period(b) for b, c in SEPARATOR.items())
    check(count == 6188 and score == sp.Rational(105, 4), "separation")
    print("All", count, "degree-twelve tests, full nodal value", score)
    # Check every monomial in degree 24, including every possible first move
    # at a branching reduction. This tests that top kills J_F in degree 24.
    moves = 0
    for e in exponents(6, 19):
        for j in range(6):
            a = tuple(x+5*(i == j) for i, x in enumerate(e))
            b = tuple(x+(i != j) for i, x in enumerate(e))
            check(top(a) == TAU*top(b), "degree-24 Jacobian multiple")
            moves += 1
    check(moves == 255024, "number of Jacobian relations")
    print("All", moves, "degree-24 monomial multiples of the six partials vanish.")


if __name__ == "__main__":
    compare_nodes()
    separator()
    print("Nodal separator, trace and moment identities verified.")
