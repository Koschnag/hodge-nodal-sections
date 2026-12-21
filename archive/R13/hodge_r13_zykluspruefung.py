#!/usr/bin/env python3
"""Exact certificate for the CI(2,2,3) Dwork cycle family and its rank-90 span.

No numerical period recognition. SymPy derives the polynomial identity and
the Fermat Jacobian determinant. A full-rank minor modulo 7 proves linear
independence in characteristic zero for 90 actual signed cycle classes.
The geometric transport argument is written separately in the R13 report.
"""

import argparse
import hashlib
import itertools
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

import sympy as sp


def canonical_character(exponents):
    a = tuple(e + 1 for e in exponents)
    return tuple((v - a[0]) % 6 for v in a)


def character_pattern(exponents):
    a = tuple(e + 1 for e in exponents)
    return min(tuple(sorted((v + j) % 6 for v in a)) for j in range(6))


def permutation_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(6) for j in range(i + 1, 6))


def add_echelon_row(v, echelon, prime):
    v = [a % prime for a in v]
    for pivot in sorted(echelon):
        factor = v[pivot]
        if factor:
            v = [(a - factor * b) % prime for a, b in zip(v, echelon[pivot])]
    pivot = next((i for i, a in enumerate(v) if a), None)
    if pivot is None:
        return False
    inv = pow(v[pivot], -1, prime)
    echelon[pivot] = [(a * inv) % prime for a in v]
    return True


def determinant_mod(matrix, prime):
    m = [[a % prime for a in row] for row in matrix]
    n = len(m)
    assert all(len(row) == n for row in m)
    det = 1
    for j in range(n):
        pivot = next((k for k in range(j, n) if m[k][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            m[j], m[pivot] = m[pivot], m[j]
            det = -det
        p = m[j][j]
        det = det * p % prime
        inv = pow(p, -1, prime)
        for k in range(j + 1, n):
            factor = m[k][j] * inv % prime
            if factor:
                for l in range(j, n):
                    m[k][l] = (m[k][l] - factor * m[j][l]) % prime
    return det % prime


def main(certificate_path=None):
    x = sp.symbols('x0:6')
    kappa, h = sp.symbols('kappa h', nonzero=True)
    left, right = (0, 2, 4), (1, 3, 5)

    def quadric(ind):
        a, b, c = (x[j] ** 2 for j in ind)
        return a + b + c, a*a + b*b + c*c - a*b - a*c - b*c

    q1, g1 = quadric(left)
    q2, g2 = quadric(right)
    a, b = sp.prod(x[j] for j in left), sp.prod(x[j] for j in right)
    f = sum(y ** 6 for y in x) - 3 * (kappa + 1/kappa) * a * b
    decomposition = q1*g1 + q2*g2 + 3*(a-kappa*b)*(a-b/kappa)
    assert sp.expand(f-decomposition) == 0

    fs = [q1, g1, q2, g2, a-sp.I*b, 3*(a+sp.I*b)]
    jac = sp.Matrix([[sp.diff(form, y) for y in x] for form in fs])
    determinant = sp.Poly(jac.det(method='domain-ge').expand(), x)

    def vand(ind):
        return sp.prod(x[ind[j]]**2-x[ind[i]]**2
                       for i in range(3) for j in range(i+1, 3))

    assert sp.expand(determinant.as_expr() + 864*sp.I*vand(left)*vand(right)) == 0
    assert len(determinant.terms()) == 36
    assert all(max(m) <= 4 for m, _ in determinant.terms())
    # Drop the same nonzero scalar 864*i from every row.
    base = {m: int(sp.simplify(c/(864*sp.I))) for m, c in determinant.terms()}
    assert set(base.values()) == {-1, 1}
    assert {character_pattern(m) for m in base} == {(0, 0, 2, 2, 4, 4)}

    columns = sorted(set(itertools.permutations((0, 0, 2, 2, 4, 4))))
    assert len(columns) == 90
    col_index = {m: j for j, m in enumerate(columns)}
    partitions = []
    for two in itertools.combinations(range(1, 6), 2):
        I = (0,) + two
        J = tuple(j for j in range(6) if j not in I)
        perm = [None] * 6
        for src, dst in zip(left+right, I+J):
            perm[src] = dst
        sign = permutation_sign(perm)
        polynomial = {}
        for m, c in base.items():
            new = [0]*6
            for src, dst in enumerate(perm):
                new[dst] = m[src]
            polynomial[tuple(new)] = sign*c
        partitions.append((I, J, tuple(perm), polynomial))
    assert len(partitions) == 10
    assert set().union(*(set(p) for _, _, _, p in partitions)) == set(columns)

    groups = defaultdict(list)
    for m in columns:
        groups[canonical_character(m)].append(m)
    assert len(groups) == 30
    assert Counter(map(len, groups.values())) == {3: 30}

    # G alone cannot separate the three Fermat eigenlines within a G-character.
    # These first ten cycles give rank one in each such block, hence rank 30.
    untwisted_ranks = []
    for char, monomials in sorted(groups.items()):
        block = sp.Matrix([[p.get(m, 0) for m in monomials]
                           for _, _, _, p in partitions])
        untwisted_ranks.append(block.rank())
    assert set(untwisted_ranks) == {1}

    # H = (mu_6)^6 / mu_6 is the full Fermat diagonal group. Every member is
    # realized by an actual family g S_kappa in X_psi, with
    # kappa+kappa^-1 = 2*eta*psi and eta=product(diagonal entries of g).
    # Reduce Z[zeta_6] at the prime (7, zeta_6-3). Phi_6(3)=0 mod 7.
    prime, root = 7, 3
    assert (root*root-root+1) % prime == 0
    assert {pow(root, j, prime) for j in range(6)} == set(range(1, 7))
    rng = random.Random(120090)
    echelon, selected, matrix, union = {}, [], [], set()
    for I, J, perm, polynomial in partitions:
        union.update(polynomial)
        for attempt in range(2000):
            phases = tuple(rng.randrange(6) for _ in range(5)) + (0,)
            row = [0]*90
            for m, coeff in polynomial.items():
                exponent = -sum(u*(e+1) for u, e in zip(phases, m)) % 6
                row[col_index[m]] = coeff*pow(root, exponent, prime) % prime
            if add_echelon_row(row, echelon, prime):
                selected.append({'left': I, 'right': J, 'permutation': perm,
                                 'diagonal_exponents': phases,
                                 'eta_exponent': sum(phases) % 6})
                matrix.append(row)
            if len(echelon) == len(union):
                break
        assert len(echelon) == len(union)
    assert len(selected) == 90
    det_mod = determinant_mod(matrix, prime)
    assert det_mod != 0

    normal_c2 = sp.series((1+2*h)**2*(1+3*h)/(1+6*h), h, 0, 3).removeO().coeff(h, 2)
    assert normal_c2 == 10
    degree = 2*2*3
    self_intersection = degree*normal_c2
    primitive_norm = self_intersection-sp.Rational(degree**2, 6)
    assert (self_intersection, primitive_norm) == (120, 96)

    z = sp.symbols('z')
    phase_matrix = sp.Matrix([[z**(-j*a) for a in (1, 3, 5)] for j in range(3)])
    phase_det = sp.rem(sp.expand(phase_matrix.det()*z**18), z*z-z+1, z)
    assert sp.expand(phase_det + 3*(2*z-1)) == 0

    summary = {
        'polynomial_identity': True,
        'fermat_determinant': '-864*i*Vandermonde(x0^2,x2^2,x4^2)*Vandermonde(x1^2,x3^2,x5^2)',
        'base_monomials': len(base), 'partitions': len(partitions),
        'fermat_eigenlines': len(columns), 'dwork_characters': len(groups),
        'rank_without_parameter_twists': sum(untwisted_ranks),
        'rank_with_parameter_twists': len(selected),
        'prime': prime, 'zeta6_image': root, 'certificate_determinant_mod_prime': det_mod,
        'degree': degree, 'self_intersection': int(self_intersection),
        'primitive_norm': int(primitive_norm),
        'phase_vandermonde_determinant': str(phase_det),
        'limits': 'The exact matrix verifies characteristic-zero independence. Flat algebraic families, cycle-class formula and geometric hypotheses are proved in the report, not by this program.'
    }
    if certificate_path:
        certificate = dict(summary)
        certificate.update({
            'columns_exponents': columns,
            'selected_cycles': selected,
            'matrix_mod_7': matrix,
            'base_coefficients_after_division_by_864i': [{'exponents':m, 'coefficient':c} for m,c in sorted(base.items())],
            'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        })
        Path(certificate_path).write_text(json.dumps(certificate, indent=2)+'\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificate')
    main(parser.parse_args().certificate)
