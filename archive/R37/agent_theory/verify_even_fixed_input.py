#!/usr/bin/env python3
"""Reconstruct and audit the R36 even-fixed input over QQ, without elimination.

Run from any working directory. Requires Python and SymPy only. The default
input is the byte-preserved copy shipped in ../inputs. No old generator is
imported: coefficients are reconstructed by polynomial convolution, the
reconstruction numerators by Cramer's rule, and all fourteen Schur equations
also by bordered determinants.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parent
DEFAULT_INPUT = PACKAGE / "inputs" / "r36_next_even_fixed_system.json"
DEFAULT_OUTPUT = HERE / "input_verification_certificate.json"
x, y, a, b, c, d, e, h = sp.symbols("x y a b c d e h")
PARAMETERS = (a, b, c, d, e, h)
SYMBOLS = {str(z): z for z in (x, y) + PARAMETERS}


def parse(expression: str) -> sp.Expr:
    return sp.sympify(expression, locals=SYMBOLS)


def convolution(left: list[sp.Expr], right: list[sp.Expr]) -> list[sp.Expr]:
    result = [sp.S.Zero] * (len(left) + len(right) - 1)
    for i, u in enumerate(left):
        for j, v in enumerate(right):
            result[i + j] += u * v
    return [sp.expand(z) for z in result]


def homogeneous_power(coefficients: list[sp.Expr], exponent: int) -> list[sp.Expr]:
    result = [sp.S.One]
    for _ in range(exponent):
        result = convolution(result, coefficients)
    return result


def determinant(matrix: sp.Matrix) -> sp.Expr:
    return sp.expand(matrix.det(method="domain-ge"))


def cramer_numerators(matrix: sp.Matrix, column: sp.Matrix) -> sp.Matrix:
    values = []
    for j in range(matrix.cols):
        replaced = matrix.copy()
        replaced[:, j] = column
        values.append(determinant(replaced))
    return sp.Matrix(values)


def verify_input(input_path: Path = DEFAULT_INPUT) -> tuple[dict, dict]:
    raw = input_path.read_bytes()
    data = json.loads(raw)
    checks: list[dict] = []

    def check(group: str, label: str, condition: bool) -> None:
        if not bool(condition):
            raise AssertionError(f"{group}: {label}")
        checks.append({"group": group, "name": label, "passed": True})

    def equal(group: str, label: str, lhs: sp.Expr, rhs: sp.Expr) -> None:
        zero = sp.Poly(sp.expand(lhs - rhs), x, y, *PARAMETERS, domain=sp.QQ).is_zero
        check(group, label, zero)

    quadratic_coefficients = [
        [sp.S.One, sp.S.Zero, a],
        [sp.S.One, b, sp.S.One],
        [sp.S.One, -b, sp.S.One],
        [sp.S.One, c, d],
        [sp.S.One, e, h],
    ]
    forms = [A*x*x + B*x*y + D*y*y for A, B, D in quadratic_coefficients]
    check("shape", "six variables in specified order", data["variables"] == list(map(str, PARAMETERS)))
    check("shape", "five forms", len(data["forms"]) == 5)
    for i, form in enumerate(forms):
        equal("forms", f"g_{i}", form, parse(data["forms"][i]))

    powers = [homogeneous_power(q, 5) for q in quadratic_coefficients]
    matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in powers))
    product_coefficients = [sp.S.One]
    for q in quadratic_coefficients:
        product_coefficients = convolution(product_coefficients, q)
    product = sp.Matrix(product_coefficients)
    check("shape", "power matrix is 11 by 5", matrix.shape == (11, 5))
    check("shape", "product vector has eleven rows", product.shape == (11, 1))

    pivot_rows = [0, 1, 2, 3]
    pivot_columns = [0, 1, 2, 3]
    remaining = list(range(4, 11))
    check("shape", "pivot rows", data["pivot_rows"] == pivot_rows)
    check("shape", "pivot columns", data["pivot_columns"] == pivot_columns)
    check("shape", "remaining rows", data["remaining_rows"] == remaining)
    check("shape", "seven power equations", len(data["seven_power_equations"]) == 7)
    check("shape", "seven product equations", len(data["seven_product_equations"]) == 7)

    J = matrix.extract(pivot_rows, pivot_columns)
    delta = determinant(J)
    expected_delta = 500*b*c*(a - 2*b*b - 1)*(b*b - c*c - 2*d + 2)
    equal("pivot", "closed determinant formula", delta, expected_delta)
    equal("pivot", "stored determinant", delta, parse(data["delta"]))
    u = cramer_numerators(J, matrix.extract(pivot_rows, [4]))
    v = cramer_numerators(J, product.extract(pivot_rows, [0]))
    first_four = matrix[:, :4]
    power_residual = (delta*matrix[:, 4] - first_four*u).applyfunc(sp.expand)
    product_residual = (delta*product - first_four*v).applyfunc(sp.expand)

    for j in pivot_rows:
        equal("pivot", f"power pivot row {j}", power_residual[j], 0)
        equal("pivot", f"product pivot row {j}", product_residual[j], 0)

    stored_power = list(map(parse, data["seven_power_equations"]))
    stored_product = list(map(parse, data["seven_product_equations"]))
    for index, j in enumerate(remaining):
        power_border = J.row_join(matrix.extract(pivot_rows, [4])).col_join(matrix.extract([j], list(range(5))))
        product_border = J.row_join(product.extract(pivot_rows, [0])).col_join(
            first_four.extract([j], pivot_columns).row_join(sp.Matrix([[product[j]]]))
        )
        equal("schur", f"power bordered determinant row {j}", determinant(power_border), power_residual[j])
        equal("schur", f"product bordered determinant row {j}", determinant(product_border), product_residual[j])
        equal("equations", f"stored power equation row {j}", power_residual[j], stored_power[index])
        equal("equations", f"stored product equation row {j}", product_residual[j], stored_product[index])

    relation = sp.Matrix(list(-u) + [delta])
    particular = sp.Matrix(list(v) + [sp.S.Zero])
    check("shape", "five relation coefficients", len(data["power_relation_coefficients"]) == 5)
    check("shape", "five product numerators", len(data["particular_product_coefficients_numerators"]) == 5)
    stored_relation = sp.Matrix(list(map(parse, data["power_relation_coefficients"])))
    stored_particular = sp.Matrix(list(map(parse, data["particular_product_coefficients_numerators"])))
    for i in range(5):
        equal("reconstruction", f"relation coefficient {i}", relation[i], stored_relation[i])
        equal("reconstruction", f"product numerator {i}", particular[i], stored_particular[i])
    equal("reconstruction", "product denominator", delta, parse(data["particular_product_coefficients_denominator"]))

    for j in range(11):
        power_rhs = sp.S.Zero if j in pivot_rows else stored_power[j - 4]
        product_rhs = sp.S.Zero if j in pivot_rows else stored_product[j - 4]
        equal("reconstruction", f"full relation residual row {j}", (matrix*stored_relation)[j], power_rhs)
        equal("reconstruction", f"full product residual row {j}", (delta*product - matrix*stored_particular)[j], product_rhs)

    discriminants = [sp.expand(B*B - 4*A*D) for A, B, D in quadratic_coefficients]
    check("shape", "five discriminants", len(data["discriminants"]) == 5)
    for i, discriminant in enumerate(discriminants):
        equal("roots", f"discriminant {i}", discriminant, parse(data["discriminants"][i]))

    # Homogeneous resultant of A*x²+B*x*y+D*y² and E*x²+F*x*y+H*y².
    # This coefficient formula does not discard roots at infinity.
    resultants = {}
    for i in range(5):
        A, B, D = quadratic_coefficients[i]
        for j in range(i + 1, 5):
            E, F, H = quadratic_coefficients[j]
            result = sp.expand((A*H - D*E)**2 - (A*F - B*E)*(B*H - D*F))
            key = f"{i}{j}"
            resultants[key] = result
            equal("roots", f"homogeneous resultant {key}", result, parse(data["homogeneous_resultants"][key]))
    check("shape", "exact ten resultant labels", set(data["homogeneous_resultants"]) == set(resultants))

    expected_open = [delta] + list(u) + discriminants + list(resultants.values())
    check("shape", "exactly twenty open factors", len(data["nonzero_factors"]) == len(expected_open) == 20)
    for i, expected in enumerate(expected_open):
        equal("open_factors", f"open factor {i}", expected, parse(data["nonzero_factors"][i]))
        check("open_factors", f"open factor {i} is not the zero polynomial", not sp.Poly(expected, *PARAMETERS, domain=sp.QQ).is_zero)

    certificate = {
        "status": "PASS: exact reconstruction of the current input; no elimination or saturation performed",
        "date": "2026-12-05",
        "sympy_version": sp.__version__,
        "input_name": input_path.name,
        "input_bytes": len(raw),
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "independent_construction": "Polynomial convolution, Cramer determinants, fourteen bordered determinants, homogeneous resultant coefficient formula; no historical generator imported",
        "equation_count": 14,
        "open_factor_count": 20,
        "delta": str(sp.factor(delta)),
        "checks_passed": len(checks),
        "checks_by_group": dict(Counter(item["group"] for item in checks)),
        "checks": checks,
        "logical_implications_not_encoded_as_new_equations": [
            "delta!=0 makes the first four fifth-power columns independent; the seven power equations therefore give power rank exactly four.",
            "The four Cramer numerators and delta are the five relation coefficients up to signs; their nonvanishing gives full support.",
            "The seven product equations give P=sum(v_i/delta)*g_i^5 for i=0,...,3.",
            "The five discriminants and ten homogeneous resultants give ten distinct projective roots.",
            "Form rank three follows from distinct form lines and power rank four by the pencil/Vandermonde lemma in input_audit.md; it is not asserted from delta alone.",
        ],
        "coverage": "Only the stated monic six-parameter even-fixed chart on delta!=0; delta=0, coefficient-boundary charts and other rank patches remain open.",
    }
    return data, certificate


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    _, certificate = verify_input(args.input)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2, ensure_ascii=False) + "\n")
    print(f"PASS: {certificate['checks_passed']} exact checks; 14 equations; 20 open factors.")
    print("No elimination, saturation, or existence assertion was performed.")
    print(f"Certificate: {args.output}")


if __name__ == "__main__":
    main()
