#!/usr/bin/env python3
"""Exact finite checks for r15_invariante_zyklen.md.

The geometric arguments are proved in the note. Finite checks are not a
formalization of the geometric proofs and do not test the Hodge conjecture.
Only Python standard-library arithmetic is used.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod
from pathlib import Path
import json


def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    answer = Fraction(1)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            answer *= -1
        q = a[j][j]
        answer *= q
        for i in range(j + 1, n):
            ratio = a[i][j] / q
            for k in range(j + 1, n):
                a[i][k] -= ratio * a[j][k]
            a[i][j] = 0
    return answer


def partitions(n, minimum=1):
    if not n:
        yield ()
    for first in range(minimum, n + 1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


def matchings(indices):
    if not indices:
        yield ()
        return
    a = indices[0]
    for j in range(1, len(indices)):
        b = indices[j]
        rest = indices[1:j] + indices[j + 1:]
        for matching in matchings(rest):
            yield ((a, b),) + matching


def main():
    out = {}

    # These are finite reproducibility checks. Equation (3) proves the
    # determinant formula for arbitrary distinct parameters.
    vandermonde = []
    for k in range(1, 8):
        parameters = list(range(k))
        matrix = [[comb(6, r) * t**r for t in parameters]
                  for r in range(k)]
        expected = prod(comb(6, r) for r in range(k))
        expected *= prod(parameters[j] - parameters[i]
                         for i in range(k) for j in range(i + 1, k))
        actual = determinant(matrix)
        assert actual == expected and actual != 0
        vandermonde.append({"k": k, "determinant": str(actual)})
    out["vandermonde_test_values"] = vandermonde

    fermat_partitions = [p for p in partitions(6, 2) if len(p) >= 3]
    assert fermat_partitions == [(2, 2, 2)]
    assert all(len(p) <= 2 for n in range(1, 6)
               for p in partitions(n, 2))
    possible_nonpencils = [(n, m) for n in range(3, 7)
                          for m in range(3, n)
                          if n - m - 1 >= m]
    assert possible_nonpencils == []
    out["multiplicity_partition_rank_at_least_three"] = fermat_partitions
    out["nonpencil_count_pairs_n_at_most_six"] = possible_nonpencils

    pairing_list = list(matchings(tuple(range(6))))
    assert len(pairing_list) == len(set(pairing_list)) == 15
    out["perfect_matchings"] = len(pairing_list)
    out["phases_per_matching"] = 6**3
    out["geometric_fermat_planes"] = len(pairing_list) * 6**3
    assert out["geometric_fermat_planes"] == 3240

    # Representatives of G: g_5=0, g_4=-(g_0+...+g_3), modulo six.
    group = [a + ((-sum(a)) % 6, 0)
             for a in product(range(6), repeat=4)]
    assert len(group) == len(set(group)) == 1296
    shifts = {((g[0]-g[1]) % 6, (g[2]-g[3]) % 6,
               (g[4]-g[5]) % 6) for g in group}
    phases = list(product(range(6), repeat=3))
    even = {a for a in phases if sum(a) % 2 == 0}
    odd = set(phases) - even
    assert shifts == even and len(even) == len(odd) == 108
    odd_orbit = {((a[0]+1) % 6, a[1], a[2]) for a in shifts}
    assert odd_orbit == odd
    overlap_counts = Counter(sum(x == 0 for x in a) for a in even)
    assert overlap_counts == {0: 62, 1: 39, 2: 6, 3: 1}
    intersection_by_overlap = {0: 0, 1: 1, 2: -4, 3: 21}
    p_dot_z = sum(overlap_counts[k] * intersection_by_overlap[k]
                  for k in overlap_counts)
    z_squared = 108 * p_dot_z
    alpha_squared = Fraction(z_squared, 108**2) - Fraction(2, 6) + Fraction(6, 36)
    integral_primitive_squared = z_squared - 2*18*108 + 18**2*6
    assert p_dot_z == 36 and z_squared == 3888
    assert alpha_squared == Fraction(1, 6)
    assert integral_primitive_squared == 1944
    out["known_R05_orbit_check"] = {
        "group_order": len(group),
        "orbit_sizes": [len(even), len(odd)],
        "overlap_counts": dict(sorted(overlap_counts.items())),
        "P_dot_Z": p_dot_z,
        "Z_squared": z_squared,
        "alpha_squared": str(alpha_squared),
        "Z_minus_18h2_squared": integral_primitive_squared,
    }

    # Test the G character using its four explicit exponent generators,
    # rather than assuming in the enumeration that all coordinates agree.
    generators = []
    for j in range(4):
        g = [0]*6
        g[j], g[4] = 1, -1
        generators.append(tuple(g))
    invariant_residues = []
    primitive_residue_count = 0
    for beta in product(range(5), repeat=6):
        if sum(beta) % 6:
            continue
        primitive_residue_count += 1
        character = tuple(x+1 for x in beta)
        if all(sum(a*b for a, b in zip(character, g)) % 6 == 0
               for g in generators):
            invariant_residues.append(beta)
    expected_residues = [(k,)*6 for k in range(5)]
    assert invariant_residues == expected_residues
    assert primitive_residue_count == 2605
    jet_coefficients = [6**k * factorial(k) for k in range(5)]
    assert jet_coefficients == [1, 6, 72, 1296, 31104]
    jet_matrix = [[jet_coefficients[i] if i == j else 0
                   for j in range(5)] for i in range(5)]
    assert determinant(jet_matrix) == prod(jet_coefficients) != 0
    # Macaulay trace of a product is the coefficient of M^4. This is a
    # ring-pairing check, not a normalization of the rational Betti pairing.
    macaulay_matrix = [[int(i+j == 4) for j in range(5)] for i in range(5)]
    assert determinant(macaulay_matrix) == 1
    out["invariant_jets"] = {
        "primitive_fermat_residue_count": primitive_residue_count,
        "invariant_monomials": invariant_residues,
        "hodge_grades": [[4-k, k] for k in range(5)],
        "jet_coefficients": jet_coefficients,
        "jet_matrix_determinant": str(determinant(jet_matrix)),
        "macaulay_trace_pairing_determinant": str(determinant(macaulay_matrix)),
        "no_rational_Betti_marking_inferred": True,
    }
    out["all_exact_assertions_passed"] = True
    out["scope"] = "Finite arithmetic checks; geometric proofs are in the note."
    output = Path(__file__).with_name("r15_invariante_zyklen_output.json")
    output.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "all_exact_assertions_passed": True,
        "geometric_fermat_planes": out["geometric_fermat_planes"],
        "invariant_jets_rank": len(invariant_residues),
        "known_R05_alpha_squared": str(alpha_squared),
        "output": str(output),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
