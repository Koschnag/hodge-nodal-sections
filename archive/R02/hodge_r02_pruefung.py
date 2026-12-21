#!/usr/bin/env python3
"""Exakte Kontrollen zu R02; kein Beweis der allgemeinen Hodge-Vermutung.

Nur Python-Standardbibliothek. Symbolischer Schnittkalkuel in
Q[a,b,t]/(a^3,b^3), Hirzebruch-Riemann-Roch fuer das Normalbuendel
der Flaeche Z_t, unabhaengige Kohomologie-Dimensionskontrolle und
Rang der Fermat-Normalabbildung. Geometrische Voraussetzungen und
Beweise stehen in R02.md.
"""
from fractions import Fraction as Q
from itertools import product
import json


def add(*polys):
    out = {}
    for poly in polys:
        for powers, coefficient in poly.items():
            out[powers] = out.get(powers, Q(0)) + coefficient
    return {powers: c for powers, c in out.items() if c}


def scale(poly, coefficient):
    return {powers: c * Q(coefficient) for powers, c in poly.items()
            if c * Q(coefficient)}


def mul(left, right):
    out = {}
    for u, cu in left.items():
        for v, cv in right.items():
            w = tuple(x + y for x, y in zip(u, v))
            if w[0] <= 2 and w[1] <= 2:
                out[w] = out.get(w, Q(0)) + cu * cv
    return {powers: c for powers, c in out.items() if c}


def integrate(poly):
    """Integral ueber P2 x P2: Koeffizient von a^2 b^2."""
    return {k: c for (i, j, k), c in poly.items() if i == 2 and j == 2}


def eval_t(poly, t):
    return sum(c * t ** k for k, c in poly.items())


def p2_cohomology(k):
    return (
        (k + 1) * (k + 2) // 2 if k >= 0 else 0,
        0,
        (-k - 1) * (-k - 2) // 2 if k <= -3 else 0,
    )


def product_cohomology(u, v):
    left, right = p2_cohomology(u), p2_cohomology(v)
    return tuple(sum(left[i] * right[j]
                     for i in range(3) for j in range(3) if i + j == k)
                 for k in range(5))


def exact_rank(matrix):
    work = [[Q(x) for x in row] for row in matrix]
    pivot_row = 0
    for col in range(len(work[0])):
        pivot = next((r for r in range(pivot_row, len(work))
                      if work[r][col]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        divisor = work[pivot_row][col]
        work[pivot_row] = [x / divisor for x in work[pivot_row]]
        for r in range(len(work)):
            if r != pivot_row:
                factor = work[r][col]
                work[r] = [x - factor * y
                           for x, y in zip(work[r], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


one = {(0, 0, 0): Q(1)}
a = {(1, 0, 0): Q(1)}
b = {(0, 1, 0): Q(1)}
t = {(0, 0, 1): Q(1)}
h = add(a, b)
h2 = mul(h, h)
T = add(mul(t, t), scale(t, 3))
A = add(mul(add(t, scale(one, 3)), a), mul(t, b))
B = add(mul(t, a), mul(add(t, scale(one, 3)), b))
cycle = mul(A, B)
alpha = add(scale(mul(a, a), -1), mul(a, b), scale(mul(b, b), -1))
assert not mul(h, alpha), "Die gewaehlte Klasse muss primitiv sein."
assert not add(cycle, scale(alpha, -3),
               scale(mul(add(T, scale(one, 3)), h2), -1))

# Riemann-Roch, unabhaengig von der Koszul-Dimensionsrechnung:
c1X = scale(h, 3)
c2X = add(scale(mul(a, a), 3), scale(mul(a, b), 9),
          scale(mul(b, b), 3))
c1N, c2N = add(A, B), cycle
c1Z = add(c1X, scale(c1N, -1))
c2Z = add(c2X, scale(mul(c1X, c1N), -1),
          mul(c1N, c1N), scale(c2N, -1))
rr2 = add(scale(add(mul(c1Z, c1Z), c2Z), Q(1, 6)),
          scale(mul(c1N, c1Z), Q(1, 2)),
          scale(mul(c1N, c1N), Q(1, 2)), scale(c2N, -1))
chi = integrate(mul(cycle, rr2))
expected = {k: c for (i, j, k), c
            in mul(T, add(T, scale(one, 13))).items()}
assert chi == expected

examples = []
for value in (1, 2, 3, 7, 50):
    degrees = ((value + 3, value), (value, value + 3))
    for u, v in degrees:
        assert product_cohomology(u, v)[1:4] == (0, 0, 0)
        assert product_cohomology(-u, -v)[1:4] == (0, 0, 0)
    h0 = sum(product_cohomology(u, v)[0] - 1 for u, v in degrees)
    h1 = product_cohomology(3, -3)[2] + product_cohomology(-3, 3)[2]
    h2 = sum(product_cohomology(-u, -v)[4] for u, v in degrees)
    assert h1 == 20
    assert h0 - h1 + h2 == eval_t(chi, value)
    examples.append({"t": value, "h0_N": h0, "h1_N": h1,
                     "h2_N": h2, "chi_N": h0 - h1 + h2})

# Fermat-P2: (l0,l1,l2) -> 3(u^2*l0+v^2*l1+w^2*l2).
cubics = [m for m in product(range(4), repeat=3) if sum(m) == 3]
columns = []
for squared in range(3):
    for linear in range(3):
        monomial = tuple(2 * (i == squared) + (i == linear) for i in range(3))
        columns.append(monomial)
matrix = [[3 if monomial == column else 0 for column in columns]
          for monomial in cubics]
rank = exact_rank(matrix)
missing = [m for m in cubics if m not in columns]
assert rank == 9 and missing == [(1, 1, 1)]

print(json.dumps({
    "scope": "Exakte Kontrollrechnungen; geometrischer Beweis im Forschungsstand.",
    "primitive_identity": "h*alpha=0",
    "cycle_identity": "[Z_t]=3*alpha+(t^2+3*t+3)*h^2",
    "rr_chi_N": {str(k): str(c) for k, c in sorted(chi.items(), reverse=True)},
    "rr_chi_N_factored": "(t^2+3*t)*(t^2+3*t+13)",
    "normal_cohomology_examples": examples,
    "fermat_normal_matrix_rank": rank,
    "fermat_cokernel_monomials": missing,
}, indent=2))
