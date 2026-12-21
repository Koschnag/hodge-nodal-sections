"""Root's exact certificates for Hodge research round R11.

The finite node calculation uses only integers and rational combinatorics.
SymPy checks the symbolic period-jet identities. The accompanying proof
explains why these calculations imply the stated geometric/analytic results.
Run: python hodge_r11_pruefung.py [--certificate path.json]
"""
import argparse
from collections import defaultdict, Counter
from itertools import product
from math import comb
from pathlib import Path
import json
import sympy as sp


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total-first, length-1):
            yield (first,)+tail


def eliminated_exponents(m):
    return (m[0]-m[1], m[1]+m[2]-2*m[4], m[1]+m[3]-2*m[4])


def node_certificate():
    chars = set(product(range(6), repeat=3))
    one_orbit = {}
    two_orbits = defaultdict(dict)
    monomials = list(compositions(8, 6))
    assert len(monomials) == comb(13, 5) == 1287
    for m in monomials:
        quotients, remainders = zip(*(divmod(v, 6)
                                     for v in eliminated_exponents(m)))
        one_orbit.setdefault(remainders, m)
        ratio_power = (quotients[0]-quotients[1]-quotients[2]) % 4
        two_orbits[remainders].setdefault(ratio_power, m)
    assert set(one_orbit) == chars
    rank_distribution = Counter(min(2, len(v)) for v in two_orbits.values())
    assert rank_distribution == {1: 8, 2: 208}
    rank_double = sum(min(2, len(v)) for v in two_orbits.values())
    assert rank_double == 424
    raw_defect = sorted(r for r in chars if len(two_orbits[r]) == 1)
    assert raw_defect == [(2,1,3),(2,3,1),(2,3,5),(2,5,3),
                          (4,1,5),(4,3,5),(4,5,1),(4,5,3)]
    twisted = {(a, (b-1)%6, (c-1)%6) for a,b,c in raw_defect}
    assert {tuple(-x % 6 for x in r) for r in twisted} == twisted

    # Completeness of the polynomial evaluation space for the upper bound.
    h0_bundle = sum((j+1)**2*(9-j) for j in range(9))
    h0_quadric = comb(13,5)-comb(11,5)
    assert h0_bundle == h0_quadric == 825

    boundary_witnesses = []
    boundary_signatures = set()
    for i,j in product(range(6), repeat=2):
        k = min(i,j)
        m = (8-max(i,j), k, i-k, j-k, 0, 0)
        assert min(m) >= 0 and sum(m) == 8
        # x0=1, x1=lambda*x2*x3: eigencharacter is (i,j).
        exponent = (m[1]+m[2], m[1]+m[3])
        assert exponent == (i,j)
        boundary_signatures.add(exponent)
        boundary_witnesses.append({"character":exponent, "monomial":m})
    assert len(boundary_signatures) == 36

    return {
        "degree_eight_monomials":len(monomials),
        "global_section_dimension":h0_bundle,
        "single_orbit_rank":len(one_orbit),
        "boundary_rank":len(boundary_signatures),
        "double_orbit_rank":rank_double,
        "double_orbit_defect":432-rank_double,
        "double_orbit_character_ranks":dict(sorted(rank_distribution.items())),
        "raw_defect_signatures":raw_defect,
        "adjunction_shifted_signatures":sorted(twisted),
        "one_orbit_witnesses":[{"character":r,"monomial":one_orbit[r]}
                               for r in sorted(chars)],
        "two_orbit_witnesses":[
            {"character":r,
             "phase_witnesses":[{"power_of_i":k, "monomial":m}
                                for k,m in sorted(two_orbits[r].items())]}
            for r in sorted(chars)],
        "boundary_witnesses":boundary_witnesses,
    }


def period_certificate():
    n = sp.symbols("n", nonnegative=True)
    ur = ((3*n+2)*(6*n+7)**6
          / ((3*n+5)*(6*n+5)**5*(6*n+11)))
    vr = ((3*n+1)**5*(3*n+4)*(6*n+7)
          / ((3*n+2)**6*(6*n+1)))
    up = sp.Poly(sp.together(ur-1).as_numer_denom()[0], n)
    vp = sp.Poly(sp.together(1-vr).as_numer_denom()[0], n)
    assert all(c > 0 for c in up.all_coeffs())
    assert all(c > 0 for c in vp.all_coeffs())

    U, V, Ud, Vd = sp.symbols("U V Uprime Vprime")
    J = sp.Matrix([[sp.sqrt(3)*(V-U),sp.sqrt(3)*(V+U)],
                   [sp.sqrt(3)*(Vd-Ud),sp.sqrt(3)*(Vd+Ud)]])
    assert sp.expand(J.det()+6*(U*Vd-Ud*V)) == 0

    zeta = (1+sp.sqrt(3)*sp.I)/2
    Vandermonde = sp.Matrix([[sp.expand(zeta**((2-m)*j))
                             for j in range(4)] for m in [0,1,3,4]])
    assert sp.simplify(Vandermonde.det()) == -12

    P, Pd, B, Bd, R, Rd = sp.symbols("P Pd B Bd R Rd")
    W = P*Bd-Pd*B
    A = (B*Rd-Bd*R)/W
    C = (R*Pd-Rd*P)/W
    assert sp.cancel(A*P+C*B+R) == 0
    assert sp.cancel(A*Pd+C*Bd+Rd) == 0
    return {
        "positive_u_difference_numerator":str(up.as_expr()),
        "positive_v_difference_numerator":str(vp.as_expr()),
        "imaginary_jet_determinant":str(sp.expand(J.det())),
        "cyclotomic_vandermonde_determinant":-12,
        "remaining_two_equations":"both vanish identically",
        "scope":"coefficient limits and global analytic implications are proved in the report",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate")
    args = parser.parse_args()
    nodes = node_certificate()
    periods = period_certificate()
    certificate = {"nodes":nodes, "periods":periods,
                   "sympy_version":sp.__version__,
                   "status":"all exact checks passed"}
    if args.certificate:
        Path(args.certificate).write_text(
            json.dumps(certificate, indent=2, ensure_ascii=False)+"\n")
    short_nodes = {k:v for k,v in nodes.items() if not k.endswith("witnesses")}
    print(json.dumps({**certificate, "nodes":short_nodes},
                     indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
