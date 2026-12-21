#!/usr/bin/env python3
"""Exact specialization and complete cubic data for the R19 #11 Hodge point."""

from __future__ import annotations

from itertools import combinations_with_replacement, permutations
import json
from pathlib import Path

import sympy as sp


def main() -> None:
    cert: dict[str, object] = {
        "method": "exact symbolic arithmetic and complete finite enumeration",
    }

    def zero(name: str, expr: sp.Expr) -> None:
        remainder = sp.simplify(sp.expand_complex(expr))
        if remainder != 0:
            raise AssertionError((name, remainder))
        cert[name] = "0 (exact)"

    p, m, f0 = sp.symbols("p m f0", real=True, nonzero=True)
    F = f0-6*p*m
    for order, factor in [(1, 6), (2, 72), (3, 1296)]:
        zero(f"residue_derivative_{order}", sp.diff(1/F,p,order)-factor*m**order/F**(order+1))

    z0 = -sp.Rational(729,4096)
    K0 = 1/(1-z0)
    b = sp.Rational(549,384)
    d = sp.Rational(1930,384)
    u = -b/d+z0/(2*(1-z0))
    zero("theta_ratio", u+sp.Rational(9,25))
    r2 = 24*sp.pi**2*d*K0
    r3 = r2*u
    zero("theta_second", r2-512*sp.pi**2/5)
    zero("theta_third", r3+4608*sp.pi**2/125)

    # W^(j) = C*p^(-j-1)*p_j(theta)r, so p_(j+1)=-(j+1+6theta)*p_j.
    th = sp.symbols("th", real=True)
    pol = sp.Integer(1)
    expected = [
        1,
        -1-6*th,
        2+18*th+36*th**2,
        -6-66*th-216*th**2-216*th**3,
    ]
    for order in range(1,4):
        pol = sp.expand(-(order+6*th)*pol)
        zero(f"psi_derivative_polynomial_{order}", pol-expected[order])

    psi0 = sp.Rational(2,3)*(sp.sqrt(3)+sp.I)
    tau = (sp.sqrt(3)-sp.I)/2
    Cbarnes = -sp.I/(48*sp.pi**2)
    W2 = sp.simplify(36*Cbarnes/psi0**3*r2)
    W3 = sp.simplify(-216*Cbarnes/psi0**4*(r2+r3))
    zero("W_second", W2+sp.Rational(162,5))
    zero("W_derivative_ratio", W3/W2+96/(25*psi0))
    A_c = W2/72
    B_c = W3/1296
    D_c = psi0**3*B_c+psi0**2*A_c/3
    zero("A_over_c", A_c+sp.Rational(9,20))
    zero("B_over_c", B_c-12/(125*psi0))
    zero("D_over_c", D_c+27*psi0**2/500)
    zero("B_over_A", B_c/A_c+16/(75*psi0))
    zero("D_over_A", D_c/A_c-3*psi0**2/25)
    zero("D_over_B", D_c/B_c+4*sp.I/3)

    zero("rational_model_tau6", tau**6+1)
    zero("rational_model_mixed_coefficient", psi0*tau-sp.Rational(4,3))
    zero("C3_coordinate_phase", tau**(-3)-sp.I)
    zero("C6_coordinate_phase", tau**(-6)+1)
    AQ_c = tau**(-3)*A_c
    BQ_c = tau**(-4)*B_c
    DQ0_c = tau**(-1)*D_c
    DQ1_c = -tau**(-1)*D_c
    zero("rational_BQ_over_AQ", BQ_c/AQ_c+sp.Rational(4,25))
    zero("rational_DQ_without_over_AQ", DQ0_c/AQ_c-sp.Rational(16,75))
    zero("rational_DQ_with_over_AQ", DQ1_c/AQ_c+sp.Rational(16,75))

    basis = sorted(set(permutations((3,2,1,0,0,0))))
    if len(basis) != 120:
        raise AssertionError("wrong tangent-basis size")
    terms: list[dict] = []
    counts = {"C3": 0, "C6_without_5": 0, "C6_with_5": 0}
    c6_occurrences = [0]*120
    for triple in combinations_with_replacement(range(120),3):
        exponent = tuple(sum(basis[i][j] for i in triple) for j in range(6))
        if len({a % 6 for a in exponent}) != 1:
            continue
        if len(set(triple)) != 3:
            raise AssertionError(("invariant repeated factor", triple))
        if exponent == (3,3,3,3,3,3):
            family = "C3"
            coefficient = 3
            if exponent[5] != 3:
                raise AssertionError("C3 phase mismatch")
        elif sorted(exponent) == [0,0,0,6,6,6]:
            family = "C6_without_5" if exponent[5] == 0 else "C6_with_5"
            coefficient = -4 if exponent[5] == 0 else 4
            for idx in triple:
                c6_occurrences[idx] += 1
        else:
            raise AssertionError(("unclassified invariant triple", triple, exponent))
        counts[family] += 1
        terms.append({"coefficient": coefficient, "variables": triple, "family": family})

    if counts != {"C3":240,"C6_without_5":20,"C6_with_5":20}:
        raise AssertionError(counts)
    if c6_occurrences != [1]*120:
        raise AssertionError("C6 triples fail to partition the tangent variables")
    cert["tangent_dimension"] = len(basis)
    cert["complete_invariant_triple_counts"] = counts
    cert["C6_partition"] = "each of 120 variables occurs in exactly one C6 triple"
    cert["unclassified_or_repeated_invariant_triples"] = 0
    cert["residue_ratios_at_psi0"] = {
        "B/A": "-16/(75*psi0)",
        "D/A": "3*psi0^2/25",
        "D/B": "-4*I/3",
        "A/c": "-9/20",
    }
    cert["rational_model_normalized_ratios"] = {
        "BQ/AQ": "-4/25",
        "DQ_without_5/AQ": "16/75",
        "DQ_with_5/AQ": "-16/75",
    }
    cert["all_checks_passed"] = True

    out = Path(__file__).with_name("r19_spezialisierte_obstruktion_zertifikat.json")
    out.write_text(json.dumps(cert, ensure_ascii=False, indent=2)+"\n")
    cubic = {
        "field": "QQ",
        "variables": [{"index":i,"name":f"s{i:03d}","geometric_exponent":a}
                      for i,a in enumerate(basis)],
        "terms": terms,
        "polynomial": "3*C3 - 4*C6_without_5 + 4*C6_with_5",
        "meaning": "gradient vanishing is the complete second-jet Hodge condition; higher orders are not settled",
    }
    Path(__file__).with_name("r19_obstruktion_kubik.json").write_text(
        json.dumps(cubic, ensure_ascii=False, indent=2)+"\n"
    )
    print(json.dumps(cert, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
