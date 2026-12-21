"""Finite checks for Note IV. No geometry is inferred from these tests."""

from fractions import Fraction
from itertools import combinations
from math import comb, prod

from sympy import Poly, expand, symbols

# The multidegrees and counts of independent directions are inputs from Note III.
# Each row also supplies the predicted (e, a, C, q) and the count at m = 5851.
FAMILIES = (
    ("B", (3, 2, 3), 360, (18, 4, 9, 36), 1_231_589_016),
    ("U", (2, 2, 3), 90, (12, 5, 10, 48), 1_641_837_888),
    ("W", (2, 2, 3), 360, (12, 5, 10, 48), 1_641_837_888),
    ("V", (3, 2, 1), 360, (6, 6, 11, 60), 2_051_946_360),
)


def check_polynomials():
    m, t = symbols("m t")
    d = 6
    r = sum(row[2] for row in FAMILIES)
    m0 = 1 + sum((2 * d - sum(u)) * count for _, u, count, _, _ in FAMILIES)
    assert (r, m0) == (1170, 5851)
    nodes, lengths, degrees = {}, [], []
    for name, u, _, expected, at_start in FAMILIES:
        e, s = prod(u), sum(u)
        a = 2 * d - s
        # Coefficient in the normal sequence of the original intersection.
        normal = prod(1 + ui * t for ui in u) * (1 - d * t + d**2 * t**2)
        C = expand(normal).coeff(t, 2)
        q = d * C - e
        assert (e, a, C, q) == expected
        assert q == prod(d - ui for ui in u)
        square = d * C**2 - 2 * C * e + C * e
        assert square == q * C
        norm = square - Fraction(int(q)**2, d)
        assert norm == Fraction(e * int(q), d)
        lengths.append(norm)
        degrees.append(q)
        n = q * m**2 - a * q * m + square
        nodes[name] = n
        assert n.subs(m, m0) == at_start
        print(f"{name}   {n}   n({m0}) = {at_start}")

    crossing_bound = max(degrees)**2 / d + max(lengths)
    assert max(lengths) == 108 and crossing_bound == 708
    possible_shared = (r - 1) * crossing_bound
    assert possible_shared == 827_652
    gap = expand(2 * (nodes["B"] - possible_shared) - nodes["V"])
    assert gap == 12 * m**2 + 72 * m - 1_655_316
    assert gap.subs(m, m0) == 409_576_368
    assert nodes["U"] == nodes["W"]
    # Strict inequalities on the entire half-line, by shifting m to m0 + t.
    for polynomial in (nodes["U"] - nodes["B"], nodes["V"] - nodes["U"], gap):
        shifted = Poly(polynomial.subs(m, m0 + t), t)
        assert shifted.nth(0) > 0 and min(shifted.all_coeffs()) >= 0
    print(f"Lower bound for the gap at m = {m0} is {gap.subs(m, m0)}.")


def exact_rank(rows, size):
    """Row reduction over the rationals, independent of graph traversal."""
    basis = {}
    for row in rows:
        a = list(map(Fraction, row))
        for k in range(size):
            if not a[k]:
                continue
            if k not in basis:
                basis[k] = [x / a[k] for x in a]
                break
            a = [x - a[k] * y for x, y in zip(a, basis[k])]
    return len(basis)


def surviving_components(size, edges, marks, even):
    neighbors = [set() for _ in range(size)]
    for i, j in edges:
        neighbors[i].add(j)
        neighbors[j].add(i)
    visited = set()
    for start in range(size):
        if start in visited:
            continue
        vector = [0] * size
        vector[start] = 1
        pending = [start]
        valid = True
        while pending:
            i = pending.pop()
            visited.add(i)
            if i in marks:
                valid = False
            sign = -vector[i] if even else vector[i]
            for j in neighbors[i]:
                if not vector[j]:
                    vector[j] = sign
                    pending.append(j)
                elif vector[j] != sign:
                    valid = False
        if valid:
            yield vector


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def check_graphs():
    # A finite check of the sign formula and every marked simple graph on four
    # labeled vertices. Parallel edges repeat an equation and do not affect rank.
    for p in range(2, 33):
        intersection = sum(comb(p, k) * (-2)**(p - 1 - k) for k in range(p))
        assert intersection == (1 - (-1)**p) // 2

    count = 0
    size = 4
    vertices = range(size)
    for p in (2, 3):
        for edges in subsets(list(combinations(vertices, 2))):
            for marks in subsets(vertices):
                matrix = [[int(v == i) for v in vertices] for i in marks]
                for i, j in edges:
                    row = [0] * size
                    row[i], row[j] = 1, (-1)**p
                    matrix.append(row)
                vectors = list(surviving_components(size, edges, marks, p % 2 == 0))
                assert len(vectors) == exact_rank(vectors, size)
                assert len(vectors) + exact_rank(matrix, size) == size
                for vector in vectors:
                    assert all(sum(a * b for a, b in zip(row, vector)) == 0
                               for row in matrix)
                count += 1
    assert count == 2048
    print(f"Verified the graph rule in {count} cases by rational row reduction.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that verification is enabled.")
    check_polynomials()
    check_graphs()
