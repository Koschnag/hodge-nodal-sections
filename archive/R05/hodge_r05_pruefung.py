"""Exakte arithmetische Kontrollen zur Dwork-Sextik, Forschungsrunde R05.

Nur Python-Standardbibliothek. Die allgemeinen geometrischen und analytischen
Beweise stehen im Bericht; dieses Programm kontrolliert ihre endlichen
Koeffizienten- und Schnittrechnungen, nicht die allgemeine Hodge-Vermutung.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial, prod
import json


def sign(p):
    inversions = sum(p[i] > p[j] for i in range(len(p))
                     for j in range(i + 1, len(p)))
    return (-1) ** inversions


def rising(a, n):
    return prod((a + j for j in range(n)), start=Q(1))


def orbit_checks():
    # Quotienten der sechs Koordinatenskalare, als Exponenten modulo 6.
    # Durch Quotientieren der Diagonale darf der letzte Exponent null sein.
    group = [a + (0,) for a in product(range(6), repeat=5)
             if sum(a) % 6 == 0]
    orbit = {tuple((a[i] - a[i + 1]) % 6 for i in (0, 2, 4))
             for a in group}
    even = {a for a in product(range(6), repeat=3) if sum(a) % 2 == 0}
    assert len(group) == 1296
    assert orbit == even and len(orbit) == 108
    matches = Counter(sum(x == 0 for x in a) for a in orbit)
    assert matches == {3: 1, 2: 6, 1: 39, 0: 62}
    intersections = {3: 21, 2: -4, 1: 1, 0: 0}
    # Formula for two linear planes in a degree-six fourfold, with
    # intersection dimension k-1 (k=0 means empty intersection).
    for k in range(4):
        assert Q(1 - (-5) ** k, 6) == intersections[k]
    LZ = sum(n * intersections[k] for k, n in matches.items())
    Z2 = len(orbit) * LZ
    Zh2 = len(orbit)
    h4 = 6
    alpha2 = Q(Z2, 108 ** 2) - 2 * Q(Zh2, 108 * 6) + Q(h4, 36)
    assert LZ == 36 and Z2 == 3888 and alpha2 == Q(1, 6)
    assert Q(Zh2, 108) - Q(h4, 6) == 0
    # Independent full 216-by-216 pair enumeration for the orbit difference.
    planes = list(product(range(6), repeat=3))
    delta2 = 0
    all2 = 0
    for a in planes:
        for b in planes:
            k = sum(x == y for x, y in zip(a, b))
            s = intersections[k]
            all2 += s
            delta2 += (-1) ** (sum(a) + sum(b)) * s
    assert all2 == 36 ** 2 * 6
    assert delta2 == 7776
    assert Q(delta2, 216 ** 2) == alpha2
    return {"group_order": len(group), "orbit_size": len(orbit),
            "matching_counts": dict(sorted(matches.items())),
            "Z_square": Z2, "delta_square": delta2,
            "alpha_square": str(alpha2)}


def hessian_checks():
    # Expand all 720 determinant terms. For m moved indices, m>=2, the
    # monomial reduces to psi^(6-m)*M^4 before its coefficient psi^m.
    reduced = Counter()
    by_moved = Counter()
    for p in permutations(range(6)):
        m = sum(i != p[i] for i in range(6))
        exponent = [0] * 6
        coeff = sign(p)
        for i, j in enumerate(p):
            if i == j:
                coeff *= 5
                exponent[i] += 4
            else:
                coeff *= -1
                for k in range(6):
                    if k != i and k != j:
                        exponent[k] += 1
        psi_power = m
        # For these permutation monomials, xi^6=psi*M reduces each
        # fixed index once; the resulting exponent vector is (4,...,4).
        for i in range(6):
            while exponent[i] >= 6:
                exponent[i] -= 6
                exponent = [e + 1 for e in exponent]
                psi_power += 1
        assert exponent == [4] * 6
        assert psi_power == (0 if m == 0 else 6)
        reduced[psi_power] += coeff
        by_moved[m] += coeff
    assert reduced == {0: 15625, 6: -15625}
    assert sum(comb(6, m) * 5 ** (6 - m) * (m - 1)
               for m in range(2, 7)) == 5 ** 6
    # At the Fermat point R=C[x]/(xi^5). Trivial G character means
    # all exponents agree modulo 6, giving M^q for q=0,...,4.
    invariant = Counter()
    for a in product(range(5), repeat=6):
        if all((e - a[0]) % 6 == 0 for e in a):
            invariant[sum(a)] += 1
    assert invariant == {0: 1, 6: 1, 12: 1, 18: 1, 24: 1}
    return {"determinant_terms": factorial(6),
            "jacobian_determinant_over_M4": dict(sorted(reduced.items())),
            "coefficients_by_moved_indices": dict(sorted(by_moved.items())),
            "invariant_graded_dimensions_at_Fermat": dict(sorted(invariant.items()))}


def period_checks():
    # (psi*d/dpsi+1)^5=sum_j c_j psi^j d^j/dpsi^j.
    op = {0: 1}
    for _ in range(5):
        nxt = Counter()
        for j, a in op.items():
            nxt[j] += (j + 1) * a
            nxt[j + 1] += a
        op = dict(nxt)
    assert [op[j] for j in range(6)] == [1, 31, 90, 65, 15, 1]
    lower = [Q(2, 3), Q(5, 6), Q(7, 6), Q(4, 3)]
    beta_second = [b - Q(1, 2) for b in lower]
    assert beta_second == [Q(1, 6), Q(1, 3), Q(2, 3), Q(5, 6)]
    coefficients = []
    for k in range(31):
        hyper = rising(Q(1, 2), k) ** 5 / (
            prod((rising(b, k) for b in lower), start=Q(1)) * factorial(k))
        residue = Q(2 * 6 ** (6 * k), factorial(6 * k + 2)) * rising(Q(1, 2), k) ** 6
        assert hyper == residue
        coefficients.append(hyper)
    for k in range(30):
        n = 6 * k + 2
        ode_ratio = Q((n + 1) ** 5, prod(range(n + 2, n + 7)))
        assert coefficients[k + 1] == coefficients[k] * ode_ratio
    # Full formal-series identity for the normalized seed to degree 181.
    series = {6 * k + 2: a for k, a in enumerate(coefficients)}
    for degree in range(182):
        d5 = series.get(degree + 5, Q(0)) * prod(range(degree + 1, degree + 6))
        other = series.get(degree - 1, Q(0)) * degree ** 5
        assert d5 == other
    # Fundamental period at z=0 with z=psi^(-6).
    fundamental = [Q(factorial(6 * n), 6 ** (6 * n) * factorial(n) ** 6)
                   for n in range(21)]
    for n in range(1, len(fundamental)):
        assert n ** 5 * fundamental[n] == fundamental[n - 1] * prod(
            (n - 1 + Q(j, 6) for j in range(1, 6)), start=Q(1))
    return {"euler_operator_coefficients": [op[j] for j in range(6)],
            "seed_hypergeometric_coefficients_checked": len(coefficients),
            "seed_first_coefficients": [str(a) for a in coefficients[:4]],
            "beta_second_parameters": [str(a) for a in beta_second],
            "fundamental_coefficients_checked": len(fundamental)}


def matrix_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(col) for col in zip(*a)]


def matrix_power(a, n):
    result = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    while n:
        if n % 2:
            result = matrix_mul(result, a)
        a = matrix_mul(a, a)
        n //= 2
    return result


def determinant(a):
    a = [[Q(x) for x in row] for row in a]
    result = Q(1)
    for k in range(len(a)):
        nonzero = next((i for i in range(k, len(a)) if a[i][k]), None)
        if nonzero is None:
            return Q(0)
        if nonzero != k:
            a[k], a[nonzero] = a[nonzero], a[k]
            result *= -1
        pivot = a[k][k]
        result *= pivot
        for i in range(k + 1, len(a)):
            ratio = a[i][k] / pivot
            for j in range(k, len(a)):
                a[i][j] -= ratio * a[k][j]
    return result


def monodromy_basis_checks():
    A = [[0, 0, 0, 0, -1], [1, 0, 0, 0, -1], [0, 1, 0, 0, -1],
         [0, 0, 1, 0, -1], [0, 0, 0, 1, -1]]
    B = [[0, 0, 0, 0, 1], [1, 0, 0, 0, -5], [0, 1, 0, 0, 10],
         [0, 0, 1, 0, -10], [0, 0, 0, 1, 5]]
    form = [[265, 151, -119, -329, -119], [151, 265, 151, -119, -329],
            [-119, 151, 265, 151, -119], [-329, -119, 151, 265, 151],
            [-119, -329, -119, 151, 265]]
    I = matrix_power(A, 0)
    C = matrix_mul(matrix_power(A, 5), B)
    assert matrix_power(A, 6) == I and matrix_mul(C, C) == I
    for T in (A, B, C):
        assert matrix_mul(matrix_mul(transpose(T), form), T) == form
    v = [[1], [0], [1], [0], [1]]
    assert matrix_mul(A, v) == [[-x[0]] for x in v]
    norm = matrix_mul(matrix_mul(transpose(v), form), v)[0][0]
    assert norm == 81 and Q(1, 6) / norm == Q(1, 486)
    T = [matrix_mul(matrix_mul(matrix_power(A, j), C),
                    matrix_power(A, (-j) % 6)) for j in range(6)]
    images = [matrix_mul(t, v) for t in T]
    K = transpose([[a[0] for a in col] for col in [v] + images[:4]])
    assert determinant(K) == 243
    K_alt = transpose([[a[0] for a in col] for col in images[:5]])
    assert determinant(K_alt) == -7047
    power_dets = {}
    for stride in (1, 6):
        cols = [matrix_mul(matrix_power(B, stride * j), v) for j in range(5)]
        power_basis = transpose([[a[0] for a in col] for col in cols])
        power_dets[stride] = int(determinant(power_basis))
        assert power_dets[stride] == 243 * stride ** 10
    gram = matrix_mul(matrix_mul(transpose(K), form), K)
    gram = [[str(Q(x, 486)) for x in row] for row in gram]
    return {"conifold_orbit_basis": K, "conifold_basis_determinant": 243,
            "alternative_conifold_basis_determinant": -7047,
            "unipotent_orbit_determinants": power_dets,
            "invariant_form_determinant": int(determinant(form)),
            "geometric_polarization_scale": "1/486", "geometric_Gram": gram}


if __name__ == "__main__":
    result = {"orbit_and_intersections": orbit_checks(),
              "jacobian_determinant": hessian_checks(),
              "periods": period_checks(),
              "geometrically_anchored_monodromy_basis": monodromy_basis_checks(),
              "status": "all exact arithmetic assertions passed",
              "scope": "finite arithmetic checks; geometric and analytic proofs in report; no general Hodge proof"}
    print(json.dumps(result, ensure_ascii=False, indent=2))
