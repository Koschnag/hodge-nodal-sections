#!/usr/bin/env python3
"""Exakte Kontrollrechnungen fuer den quartischen Scroll-Fall R03.

Nur Standardbibliothek. Geometrische Beweise und Grenzen stehen im
Forschungsstand. Insbesondere werden KEINE hoeheren Hodge-Periodenterme
und KEINE Glattheit der unten ausgewaehlten konkreten Quartik behauptet.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement
import json


def exact_rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        lead = a[r][c]
        a[r] = [x / lead for x in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][c]:
                factor = a[i][c]
                a[i] = [x - factor * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def modular_rank(matrix, p):
    a = [[x % p for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(x * inv) % p for x in a[r]]
        for i in range(r + 1, len(a)):
            factor = a[i][c]
            if factor:
                a[i] = [(x - factor * y) % p
                        for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def image_exponents(e):
    """s1- und t1-Exponent unter
    (x0,...,x5)=(s0*t0^2,s0*t0*t1,s0*t1^2,
                 s1*t0^2,s1*t0*t1,s1*t1^2).
    """
    return sum(e[3:]), e[1] + 2 * e[2] + e[4] + 2 * e[5]


unit = [tuple(int(i == j) for i in range(6)) for j in range(6)]
quadratics = [plus(unit[i], unit[j])
              for i, j in combinations_with_replacement(range(6), 2)]
pairs = [
    ((0, 2), (1, 1)), ((0, 4), (1, 3)),
    ((0, 5), (1, 4)), ((1, 4), (2, 3)),
    ((1, 5), (2, 4)), ((3, 5), (4, 4)),
]
for positive, negative in pairs:
    assert image_exponents(plus(unit[positive[0]], unit[positive[1]])) == (
        image_exponents(plus(unit[negative[0]], unit[negative[1]])))

restriction2 = [[0] * 21 for _ in range(15)]
for j, e in enumerate(quadratics):
    a, b = image_exponents(e)
    restriction2[5 * a + b][j] = 1
rank2 = exact_rank(restriction2)
assert rank2 == 15

# F=sum_i q_i*C_i, with explicit integer quadratic coefficient rows.
C = [
 [0,1,-3,-1,-2,2,-1,1,-1,2,1,1,-3,-2,1,3,0,1,-1,2,-2],
 [3,-3,1,-1,2,-2,-1,-1,3,1,2,1,3,-1,2,-2,2,-2,0,2,-3],
 [-1,-3,1,1,-2,-3,0,-2,-3,0,-2,3,1,0,-2,-2,1,-1,0,0,-3],
 [-3,-3,-2,1,3,1,2,0,-2,-1,2,-2,0,0,3,-1,0,3,-3,-1,-3],
 [3,-3,0,-1,0,2,0,-2,0,3,3,0,2,1,2,0,0,0,0,-1,3],
 [-1,-3,-3,-3,-2,1,-1,0,-1,0,-1,-3,2,1,-3,2,0,-3,-2,-3,2],
]
F = defaultdict(int)
for coefficients, (positive, negative) in zip(C, pairs):
    for coefficient, monomial in zip(coefficients, quadratics):
        F[plus(plus(unit[positive[0]], unit[positive[1]]), monomial)] += coefficient
        F[plus(plus(unit[negative[0]], unit[negative[1]]), monomial)] -= coefficient
F = {e: c for e, c in F.items() if c}
restricted_F = defaultdict(int)
for e, c in F.items():
    restricted_F[image_exponents(e)] += c
assert not any(restricted_F.values())

# Columns x_j * dF/dx_i restricted to the scroll, bidegree (4,8).
normal_matrix = [[0] * 36 for _ in range(45)]
for i in range(6):
    for j in range(6):
        for e, c in F.items():
            if e[i]:
                derivative = list(e)
                derivative[i] -= 1
                derivative[j] += 1
                a, b = image_exponents(derivative)
                normal_matrix[9 * a + b][6 * i + j] += c * e[i]
rank_mod = modular_rank(normal_matrix, 1009)
rank_Q = exact_rank(normal_matrix)
assert rank_mod == rank_Q == 29

# Independent numerical Chern/adjunction and surface Riemann-Roch check.
# On S: H=(1,2), K=(-2,-2), c2(S)=4, H^2=4, H*K=-6.
degree, HK, K2, c2S = 4, -6, 8, 4
self_intersection = 7 * degree + 2 * HK + K2 - c2S
assert self_intersection == 20
gram_determinant = 4 * self_intersection - degree ** 2
primitive_square = self_intersection - 2 * degree + 4
# c1(N)=(0,2), so c1(N)^2=0 and c1(N)*K=-4.
chi_normal = 2 * 1 + (0 - (-4)) // 2 - self_intersection
assert (gram_determinant, primitive_square, chi_normal) == (64, 16, -16)

print(json.dumps({
    "scope": "Exakte Kontrollrechnungen; geometrische Folgerungen im Forschungsstand.",
    "quadric_restriction": {"rows": 15, "columns": 21, "rank_Q": rank2},
    "normal_restriction_example": {
        "rows": 45, "columns": 36,
        "rank_Q": rank_Q, "rank_mod_1009": rank_mod,
        "F_restricts_to_zero": True,
        "smoothness_of_this_specific_F_certified": False,
    },
    "intersection_checks": {
        "degree_S": degree, "S_squared": self_intersection,
        "det_generated_lattice": gram_determinant,
        "primitive_class_squared": primitive_square,
        "chi_normal": chi_normal,
    },
    "second_order_Hodge_obstruction_computed": False,
}, indent=2))
