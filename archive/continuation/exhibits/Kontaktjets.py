"""Exact finite checks for the contact budgets and Hermite conditions in a sextic.

The analytic period and globalization arguments are proved in the accompanying
note. This independent script only checks integer and rational linear algebra.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb
import json


def rank(rows):
    a = [list(map(Fraction, row)) for row in rows]
    if not a:
        return 0
    pivot = 0
    for col in range(len(a[0])):
        pos = next((i for i in range(pivot, len(a)) if a[i][col]), None)
        if pos is None:
            continue
        a[pivot], a[pos] = a[pos], a[pivot]
        lead = a[pivot][col]
        a[pivot] = [v / lead for v in a[pivot]]
        for i in range(pivot+1, len(a)):
            factor = a[i][col]
            a[i] = [v-factor*w for v,w in zip(a[i],a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def contact_checks():
    result = {"patterns": 0, "max_jets": 0, "max_ramification": 0,
              "rank_tests": 0, "monodromy_fixed_dimensions": {}}
    for m in range(2,7):
        # (T^m-(-1)^m)/(T+1), evaluated and differentiated at T=1.
        coefficients = [(-1)**(m-1-k) for k in range(m)]
        constant_at_one = sum(coefficients)
        derivative_at_one = sum(k*v for k,v in enumerate(coefficients))
        dimension = int(constant_at_one == 0)
        assert not dimension or derivative_at_one != 0
        assert dimension == int(m%2 == 0)
        result["monodromy_fixed_dimensions"][m] = dimension
    for n in range(8):
        for orders in combinations_with_replacement(range(2,7),n):
            ram = sum(m-1 for m in orders)
            if ram > 7:
                continue
            rows = []
            for point,m in enumerate(orders,1):
                if m%2:
                    continue
                for j in range(m//2):
                    rows.append([comb(k,j)*point**(k-j) if k>=j else 0 for k in range(8)])
            assert len(rows) <= ram <= 7
            assert rank(rows) == len(rows)
            result["patterns"] += 1
            result["rank_tests"] += 1
            result["max_jets"] = max(result["max_jets"],len(rows))
            result["max_ramification"] = max(result["max_ramification"],ram)
    return result


if __name__ == "__main__":
    print(json.dumps(contact_checks(),sort_keys=True))
