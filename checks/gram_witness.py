"""Verify three products of cubics in the original coordinates over a number field."""
import json
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import re
import sys

import sympy as sp


def need(test, message):
    if not test:
        raise ValueError(message)


def rational(v):
    need(type(v) is int or (type(v) is str and re.fullmatch(r"-?\d+(?:/[1-9]\d*)?", v)),
         "Use an integer or an exact rational string")
    return Fraction(v)


def unique_pairs(items):
    result = {}
    for key, value in items:
        need(key not in result, "Duplicate JSON key")
        result[key] = value
    return result


def compare(doc, coefficient):
    need(isinstance(doc, dict) and set(doc) == {"modulus", "cubics"}, "Unexpected fields")
    need(type(doc["modulus"]) is list and len(doc["modulus"]) >= 2, "Bad modulus")
    f = [rational(v) for v in doc["modulus"]]
    n = len(f)-1
    need(f[-1] == 1, "The modulus must be monic")
    t = sp.Symbol("t")
    need(sp.Poly.from_list(f[::-1], t, domain=sp.QQ).is_irreducible, "Reducible modulus")
    need(type(doc["cubics"]) is list and len(doc["cubics"]) == 6, "Six cubics required")
    forms = []
    for form in doc["cubics"]:
        need(isinstance(form, dict), "A cubic must be a sparse object")
        terms = {}
        for key, values in form.items():
            need(re.fullmatch(r"[0-3]{6}", key) and sum(map(int, key)) == 3, "Bad exponent")
            need(type(values) is list and 1 <= len(values) <= n, "Bad field element")
            terms[tuple(map(int, key))] = list(map(rational, values))
        forms.append(terms)
    # Multiply in Q[t], then reduce each of the 462 coefficients by the monic modulus.
    residual = {}
    for ix in combinations_with_replacement(range(6), 6):
        exponent = tuple(ix.count(i) for i in range(6))
        target = 1 if max(exponent) == 6 else -coefficient if min(exponent) == 1 else 0
        residual[exponent] = [-target]+[0]*(2*n-2)
    need(len(residual) == 462, "Monomial count")
    for a, b in zip(forms[::2], forms[1::2]):
        for left, u in a.items():
            for right, v in b.items():
                dest = residual[tuple(i+j for i, j in zip(left, right))]
                for i, x in enumerate(u):
                    for j, y in enumerate(v):
                        dest[i+j] += x*y
    errors = {}
    for e, v in residual.items():
        for k in range(2*n-2, n-1, -1):
            if v[k]:
                for j, value in enumerate(f[:-1]):
                    v[k-n+j] -= v[k]*value
        if any(v[:n]):
            errors["".join(map(str, e))] = tuple(map(str, v[:n]))
    return errors


def controls():
    forms = []
    for j in (0, 2, 4):
        keys = ["0"*k+"3"+"0"*(5-k) for k in (j, j+1)]
        for sign in (1, -1):
            forms.append({keys[0]: [1], keys[1]: [0, sign]})
    fixture = {"modulus": [1, 0, 1], "cubics": forms}
    need(compare(fixture, 0) == {}, "Fermat control")
    need(compare(fixture, 10) == {"111111": ("10", "0")}, "Reject a missing product")
    forms[1]["300000"] = ["3/2"]
    need("600000" in compare(fixture, 0), "Reject a changed coefficient")
    print("All 462 positions and positive and negative Gram controls verified.")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        controls()
    else:
        need(len(sys.argv) == 2, "Supply one candidate JSON file")
        data = json.loads(Path(sys.argv[1]).read_text(), object_pairs_hook=unique_pairs)
        bad = compare(data, 10)
        need(not bad, f"{len(bad)} wrong coefficients, first three {list(bad.items())[:3]}")
        print("Exact three-product identity on X_10 verified at 462 positions.")
