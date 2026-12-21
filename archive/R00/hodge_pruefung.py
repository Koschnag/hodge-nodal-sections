#!/usr/bin/env python3
"""Exact certificate for a KNOWN special case of the rational Hodge conjecture.

This is not a proof of the general Hodge conjecture and is not a Lean proof.
Only Python's standard library is required. Run:
    python hodge_pruefung.py

Geometry used (not formalized by this program):
  * For planes in a smooth cubic fourfold, intersection dimensions
    -1, 0, 1, 2 give intersection numbers 0, 1, -1, 3.
  * For a smooth cubic fourfold, h^(2,2) = 21 (Griffiths residue theorem).
The report explains the mathematical derivation and the scope of the result.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def matchings(vertices):
    """All perfect matchings, each with a canonical order and orientation."""
    if not vertices:
        yield ()
        return
    a = vertices[0]
    for j in range(1, len(vertices)):
        b = vertices[j]
        rest = vertices[1:j] + vertices[j + 1:]
        for tail in matchings(rest):
            yield ((a, b),) + tail


def make_planes():
    # Each edge (a,b,k) means x_a + omega^k x_b = 0, omega^3=1, omega!=1.
    return [tuple((a, b, k) for (a, b), k in zip(pairs, exponents))
            for pairs in matchings(tuple(range(6)))
            for exponents in product(range(3), repeat=3)]


def intersection_vector_dimension(plane, other):
    """Exact dimension over C of the affine cones' intersection.

    Ratios are sixth roots of unity: -omega^k = zeta_6^(3+2k).
    A graph component has one free scalar if its phase constraints agree;
    otherwise every coordinate in that component is zero.
    """
    graph = [[] for _ in range(6)]
    for a, b, k in plane + other:
        exponent = (3 + 2 * k) % 6
        graph[a].append((b, -exponent % 6))
        graph[b].append((a, exponent))
    phases = {}
    free = 0
    for start in range(6):
        if start in phases:
            continue
        phases[start] = 0
        stack = [start]
        consistent = True
        while stack:
            a = stack.pop()
            for b, shift in graph[a]:
                candidate = (phases[a] + shift) % 6
                if b not in phases:
                    phases[b] = candidate
                    stack.append(b)
                elif phases[b] != candidate:
                    consistent = False
        free += int(consistent)
    return free


def intersection_number(plane, other):
    return (0, 1, -1, 3)[intersection_vector_dimension(plane, other)]


def rank_and_pivots_mod(matrix, prime):
    """Exact Gaussian elimination over F_prime, retaining pivot columns."""
    a = [[value % prime for value in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    r = 0
    pivots = []
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, prime)
        a[r] = [value * inv % prime for value in a[r]]
        pivot_row = a[r]
        for i in range(r + 1, rows):
            multiplier = a[i][c]
            if multiplier:
                a[i] = [(x - multiplier * y) % prime
                        for x, y in zip(a[i], pivot_row)]
        pivots.append(c)
        r += 1
        if r == rows:
            break
    return r, pivots


def determinant_bareiss(matrix):
    """Exact integer determinant by fraction-free elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    previous, sign = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                quotient, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError('Bareiss exact division failed')
                a[i][j] = quotient
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def determinant_fraction(matrix):
    """Independent exact determinant using rational Gaussian elimination."""
    a = [[Fraction(x) for x in row] for row in matrix]
    result = Fraction(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            result = -result
        value = a[k][k]
        result *= value
        for i in range(k + 1, len(a)):
            multiplier = a[i][k] / value
            for j in range(k + 1, len(a)):
                a[i][j] -= multiplier * a[k][j]
            a[i][k] = Fraction(0)
    return result


def equation_rank_mod7(plane, other):
    """Independent coordinate calculation, with omega=2 in F_7.

    The six complex sixth roots map bijectively to F_7^*, so the graph's
    consistency tests are unchanged. This check compares two algorithms.
    """
    equations = []
    for a, b, k in plane + other:
        row = [0] * 6
        row[a] = 1
        row[b] = pow(2, k, 7)
        equations.append(row)
    return rank_and_pivots_mod(equations, 7)[0]


def main():
    planes = make_planes()
    assert len(planes) == len(set(planes)) == 405
    gram = [[intersection_number(p, q) for q in planes] for p in planes]
    assert all(gram[i][i] == 3 for i in range(405))
    assert all(gram[i][j] == gram[j][i]
               for i in range(405) for j in range(i))

    rank_mod101, pivots = rank_and_pivots_mod(gram, 101)
    assert rank_mod101 == 21
    minor = [[gram[i][j] for j in pivots] for i in pivots]
    determinant = determinant_bareiss(minor)
    assert determinant != 0
    assert determinant == determinant_fraction(minor)

    # Recheck all pairs in the small certificate using coordinate equations.
    for i in pivots:
        for j in pivots:
            assert intersection_vector_dimension(planes[i], planes[j]) == (
                6 - equation_rank_mod7(planes[i], planes[j]))

    # Griffiths: primitive H^(2,2) is degree 3 in C[x0,...,x5]/(x0^2,...,x5^2).
    monomials = [bits for bits in product(range(2), repeat=6) if sum(bits) == 3]
    assert len(monomials) == 20

    # Small independent example: X=P^2 x P^2, h=a+b, v=a^2-ab+b^2.
    h_map = [[1, 1, 0], [0, 1, 1]]
    primitive_vector = [1, -1, 1]
    assert all(sum(x * y for x, y in zip(row, primitive_vector)) == 0
               for row in h_map)
    h_times_H2_and_primitive = [[1, 0, 1], [1, 1, -1], [0, 1, 1]]
    product_example_det = determinant_bareiss(h_times_H2_and_primitive)
    assert product_example_det == 3

    data = {
        'scope': 'Known special case ONLY: Fermat cubic fourfold over C',
        'general_hodge_conjecture_proved': False,
        'lean_kernel_verified': False,
        'plane_equation_convention': 'Each [a,b,k] means x_a + omega^k*x_b=0; omega^3=1, omega!=1',
        'plane_count': len(planes),
        'rank_mod101': rank_mod101,
        'certificate_indices_zero_based': pivots,
        'certificate_planes': [planes[i] for i in pivots],
        'certificate_gram_matrix': minor,
        'certificate_determinant': determinant,
        'independent_fraction_determinant_matches': True,
        'independent_incidence_checks': len(pivots) ** 2,
        'h22_primitive_monomials': len(monomials),
        'h22_including_hyperplane_square': len(monomials) + 1,
        'full_gram_entry_counts': dict(sorted(Counter(v for row in gram for v in row).items())),
        'p2_times_p2_primitive_class': primitive_vector,
        'p2_times_p2_direct_sum_determinant': product_example_det,
        'mathematical_inputs_not_formalized': [
            'Intersection-number formula for two planes in a smooth cubic fourfold',
            'Griffiths residue description and Lefschetz decomposition',
            'Algebraic cycle classes have Hodge type (p,p)',
            'Rational descent from an invertible rational Gram matrix',
            'Lefschetz (1,1) and hard Lefschetz for remaining codimensions'
        ],
    }
    output = Path(__file__).with_name('hodge_zertifikat.json')
    output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({
        'planes': len(planes),
        'gram_rank_mod101': rank_mod101,
        'certificate_size': len(pivots),
        'determinant_exact': determinant,
        'h22': len(monomials) + 1,
        'independent_incidence_checks': len(pivots) ** 2,
        'pivots': pivots,
        'certificate': str(output),
        'general_conjecture_solved': False,
    }, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
