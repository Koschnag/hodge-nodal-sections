#!/usr/bin/env python3
"""Exact polynomial and rank-360 certificates for the second CI(2,2,3) family.

Uses elementary finite-field linear algebra from hodge_r13_zykluspruefung.py.
The nonzero minor is a characteristic-zero certificate by reduction of
Z[c,zeta_6]/(c^3-2,zeta_6^2-zeta_6+1) at c=4,zeta_6=6 modulo 31.
"""

import argparse
import hashlib
import itertools
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

import sympy as sp
from hodge_r13_zykluspruefung import (
    add_echelon_row, determinant_mod, canonical_character,
    character_pattern, permutation_sign,
)


def main(certificate_path=None):
    x = sp.symbols('x0:6')
    c, psi = sp.symbols('c psi')
    tau = sp.I*sp.sqrt(3)
    R, U = x[1]*x[2], x[1]**3+x[2]**3
    T, V = x[0]*x[1]*x[2], x[3]*x[4]*x[5]
    q0 = x[0]**2-c*R
    g0 = x[0]**4+c*x[0]**2*R+c*c*R*R-3*psi*psi*R*R
    q1 = sum(y*y for y in x[3:])
    g1 = sum(y**4 for y in x[3:])-sum(x[i]**2*x[j]**2
                                      for i in range(3,6) for j in range(i+1,6))
    q2, g2 = U+tau*(V-psi*T), U-tau*(V-psi*T)
    F = sum(y**6 for y in x)-6*psi*sp.prod(x)
    cover = c**3-3*psi**2*c-2
    assert sp.expand(F-q0*g0-q1*g1-q2*g2-cover*R**3) == 0
    discriminant = sp.discriminant(cover,c)
    assert sp.expand(discriminant-108*(psi**6-1)) == 0
    assert cover.subs(c,0) == -2

    fs = [q0,g0.subs(psi,0),q1,g1,q2.subs(psi,0),g2.subs(psi,0)]
    jac = sp.Matrix([[sp.diff(form,y) for y in x] for form in fs])
    p = sp.Poly(jac.det(method='domain-ge').expand(),x)
    vand = sp.prod(x[j]**2-x[i]**2 for i in range(3,6) for j in range(i+1,6))
    factored = 432*tau*c*x[0]*(x[0]**2+c*R)*(x[1]**3-x[2]**3)*vand
    assert sp.expand(p.as_expr()-factored) == 0
    assert len(p.terms()) == 24
    assert all(max(m) <= 4 for m,_ in p.terms())
    base = {}
    for m,coefficient in p.terms():
        reduced = sp.Poly(sp.simplify(coefficient/(432*tau)),c)
        assert len(reduced.terms()) == 1
        (power,),sign = reduced.terms()[0]
        assert power in (1,2) and sign in (-1,1)
        base[m] = (int(sign),power)
    assert {character_pattern(m) for m in base} == {(0,0,1,3,3,5)}
    base_groups = defaultdict(list)
    for m,(sign,power) in base.items():
        base_groups[canonical_character(m)].append((m,sign,power))
    assert len(base_groups) == 12
    assert all(sorted(v[2] for v in group)==[1,2] for group in base_groups.values())

    permutations = []
    for special in range(6):
        for pair in itertools.combinations([j for j in range(6) if j!=special],2):
            I = (special,)+pair
            J = tuple(j for j in range(6) if j not in I)
            perm = I+J
            parity = permutation_sign(perm)
            polynomial = {}
            for m,(sign,power) in base.items():
                new = [0]*6
                for src,dst in enumerate(perm):
                    new[dst] = m[src]
                polynomial[tuple(new)] = (parity*sign,power)
            permutations.append((I,J,perm,polynomial))
    assert len(permutations) == 60
    columns = sorted(set().union(*(set(p) for _,_,_,p in permutations)))
    assert len(columns) == 360
    column_index = {m:j for j,m in enumerate(columns)}
    groups = defaultdict(list)
    for m in columns:
        groups[canonical_character(m)].append(m)
    assert len(groups) == 180
    assert Counter(map(len,groups.values())) == {2:180}

    omega = sp.symbols('omega')
    two_branch_det = sp.det(sp.Matrix([[c,c**2],[omega*c,omega**2*c**2]]))
    assert sp.expand(two_branch_det-c**3*(omega**2-omega)) == 0

    prime, root, cube_root = 31, 6, 4
    assert (root**2-root+1)%prime == 0
    assert pow(root,3,prime) == prime-1
    assert pow(cube_root,3,prime) == 2
    omega_mod = pow(root,2,prime)
    assert omega_mod != 1 and pow(omega_mod,3,prime)==1
    branch_roots = [cube_root,cube_root*omega_mod%prime]

    rng = random.Random(120360)
    echelon, selected, matrix, union = {}, [], [], set()
    for I,J,perm,polynomial in permutations:
        union.update(polynomial)
        for attempt in range(3000):
            if len(echelon)==len(union):
                break
            four = tuple(rng.randrange(6) for _ in range(4))
            phases = four+((-sum(four))%6,0)
            assert sum(phases)%6 == 0
            branch = attempt%2
            cv = branch_roots[branch]
            row = [0]*len(columns)
            for m,(sign,power) in polynomial.items():
                exponent = -sum(u*(e+1) for u,e in zip(phases,m))%6
                row[column_index[m]] = sign*pow(cv,power,prime)*pow(root,exponent,prime)%prime
            if add_echelon_row(row,echelon,prime):
                selected.append({'left':I,'right':J,'permutation':perm,
                                 'diagonal_exponents':phases,'c_branch':branch})
                matrix.append(row)
        assert len(echelon)==len(union),(I,len(echelon),len(union))
    assert len(selected)==360
    det_mod=determinant_mod(matrix,prime)
    assert det_mod != 0

    summary={
        'polynomial_identity':True,
        'parameter_cover':'c^3-3*psi^2*c-2=0',
        'cover_discriminant':str(sp.factor(discriminant)),
        'fermat_determinant':'432*i*sqrt(3)*c*x0*(x0^2+c*x1*x2)*(x1^3-x2^3)*product_{3<=i<j<=5}(xj^2-xi^2)',
        'base_monomials':len(base),'base_dwork_characters':len(base_groups),
        'coordinate_choices':len(permutations),
        'fermat_eigenlines':len(columns),'dwork_characters':len(groups),
        'character_multiplicity':2,'rank':len(selected),
        'prime':prime,'zeta6_image':root,'c_image':cube_root,
        'certificate_determinant_mod_prime':det_mod,
        'extra_surface_singularities_possible':True,
        'limits':'No simultaneous smooth resolution is assumed. The geometric proof uses flat relative complete intersections and cycle-class compatibility with regular Gysin restriction.'
    }
    if certificate_path:
        certificate=dict(summary)
        certificate.update({
            'columns_exponents':columns,'selected_cycles':selected,'matrix_mod_31':matrix,
            'base_coefficients_after_division_by_432tau':[
                {'exponents':m,'sign':sign,'c_power':power}
                for m,(sign,power) in sorted(base.items())],
            'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        })
        Path(certificate_path).write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--certificate')
    main(parser.parse_args().certificate)
