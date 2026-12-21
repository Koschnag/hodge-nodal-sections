#!/usr/bin/env python3
"""Exact assembly checks for the R13 pure Dwork summand.

Enumerates the entire primitive Fermat character set, checks the four pure
summands and the separate Fermat-plane bridge for the old rank 720.
Geometric and Hodge-theoretic arguments remain written mathematical proofs.
"""

import hashlib
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path

import sympy as sp


def canonical(a):
    return tuple((v-a[0]) % 6 for v in a)


def pattern(a):
    return min(tuple(sorted((v+j) % 6 for v in a)) for j in range(6))


def main():
    groups = defaultdict(list)
    hodge = Counter()
    for a in itertools.product(range(1, 6), repeat=6):
        if sum(a) % 6 == 0:
            groups[canonical(a)].append(a)
            hodge[sum(a)//6-1] += 1
    assert sum(map(len, groups.values())) == 2605
    assert len(groups) == 1296
    assert [hodge[q] for q in range(5)] == [1, 426, 1751, 426, 1]

    pure = {g: lifts for g, lifts in groups.items()
            if all(sum(a) == 18 for a in lifts)}
    counts = Counter((pattern(g), len(v)) for g, v in pure.items())
    expected = {((0,0,1,2,4,5), 1):360,
                ((0,0,1,3,4,4), 2):180,
                ((0,0,1,3,3,5), 2):180,
                ((0,0,2,2,4,4), 3):30}
    assert counts == expected
    assert len(pure) == 750
    assert sum(map(len, pure.values())) == 1170
    assert all(canonical(tuple(-x % 6 for x in g)) in pure for g in pure)

    old_patterns = {(0,0,1,2,4,5), (0,0,1,3,4,4)}
    old_lifts = [a for g, lifts in pure.items()
                 if pattern(g) in old_patterns for a in lifts]
    assert len(old_lifts) == 720
    for a in old_lifts:
        ordered = sorted(range(6), key=lambda j:a[j])
        assert all(a[ordered[j]]+a[ordered[5-j]] == 6 for j in range(3))

    x, y, rho, h, zeta, psi, c = sp.symbols('x y rho h zeta psi c')
    f = x-rho*y
    g = sum(rho**k*x**(5-k)*y**k for k in range(6))
    assert sp.rem(sp.expand(x**6+y**6-f*g), rho**6+1, rho) == 0
    jac = sp.det(sp.Matrix([[sp.diff(f,x),sp.diff(f,y)],
                           [sp.diff(g,x),sp.diff(g,y)]]))
    plane_factor = 6*sum(rho**(k+1)*x**(4-k)*y**k for k in range(5))
    assert sp.expand(jac-plane_factor) == 0

    c2 = sp.series((1+2*h)**2*(1+3*h)/(1+6*h),h,0,3).removeO().coeff(h,2)
    assert c2 == 10
    self_intersection = int(c2*12)
    primitive_square = self_intersection-4*12+4*6
    gram = sp.Matrix([[primitive_square,-primitive_square//2],
                      [-primitive_square//2,primitive_square]])
    assert self_intersection == 120 and primitive_square == 96
    assert gram.det() == 6912
    cover = c**3-3*psi**2*c-2
    assert sp.discriminant(cover,c) == 108*(psi**6-1)
    product = sp.prod(zeta**(2*j)*psi**2-1 for j in range(3))
    assert sp.rem(sp.expand(product-(psi**6-1)),zeta**2-zeta+1,zeta) == 0

    certificates = []
    for dimension, prime, script in [
        (90,7,'hodge_r13_zykluspruefung.py'),
        (360,31,'hodge_r13_rest360_pruefung.py')]:
        file = Path(f'hodge_r13_{dimension}klassen_zertifikat.json')
        data = json.loads(file.read_text())
        rank_key = 'rank_with_parameter_twists' if dimension == 90 else 'rank'
        assert data[rank_key] == dimension
        assert data['prime'] == prime
        assert data['certificate_determinant_mod_prime'] != 0
        assert data['source_sha256'] == hashlib.sha256(Path(script).read_bytes()).hexdigest()
        certificates.append({'file':file.name,'rank':dimension,
                             'prime':prime,'sha256':hashlib.sha256(file.read_bytes()).hexdigest()})

    summary = {
        'primitive_rank':2605, 'hodge_numbers':[hodge[q] for q in range(5)],
        'dwork_characters':len(groups),'pure_characters':len(pure),'pure_rank':1170,
        'pure_blocks':[{'pattern':''.join(map(str,p)),'characters':n,
                        'multiplicity':m,'rank':n*m} for (p,m),n in sorted(counts.items())],
        'old_720_fermat_lifts_all_paired':True,
        'fermat_plane_pair_determinant':str(plane_factor),
        'cycle_degree':12,'cycle_self_intersection':self_intersection,
        'primitive_square':primitive_square,'two_branch_gram_determinant':int(gram.det()),
        'shared_quadratic_subcover':'product_j(zeta6^(2j)*psi^2-1)=psi^6-1',
        'certificates':certificates,
        'limits':'Exact finite checks support the separately written geometry; no formal proof assistant and no general Hodge-conjecture proof.'
    }
    Path('hodge_r13_gesamtzertifikat.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__ == '__main__':
    main()
