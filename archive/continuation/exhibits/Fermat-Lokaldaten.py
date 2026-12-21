"""Finite checks for the fixed local surface singularity at a Fermat tangency.

All counts are exact. The nonzero invariant torus and its period, Seifert
duality, Sebastiani-Thom and the globalization are proved in the note.
"""
from collections import Counter
import json


def finite_checks():
    roots = range(6)
    group = [(i,j,(-i-j)%6) for i in roots for j in roots]
    fixed_axes = Counter(sum(k == 0 for k in g) for g in group)

    # Work in phases of 108th or 18th roots as necessary. For each of the
    # three values w=(5/3)*zeta there are 36 triples of sixth-root choices.
    # A sixth root of h=(5/3)^2*zeta has phase zeta_18^z; multiplying three
    # chosen roots leaves the phase congruence i+j+k = z (mod 6).
    by_product = []
    for z in range(3):
        # If base phase exp(2*pi*i*z/18) is used for each variable, the
        # product has base phase exp(2*pi*i*z/6), wanted exp(2*pi*i*z/3).
        count = sum((i+j+k-z)%6 == 0 for i in roots for j in roots for k in roots)
        by_product.append(count)
    mu = 5**3 - sum(by_product)
    euler = {0:0,1:6,3:1+mu}
    sum_fixed_euler = sum(count*euler[n] for n,count in fixed_axes.items())
    assert sum_fixed_euler % len(group) == 0
    invariant_h2 = sum_fixed_euler//len(group)-1
    assert (by_product,mu,invariant_h2) == ([36,36,36],17,2)
    return {"phase_group_order":len(group),"elements_by_number_of_fixed_axes":dict(fixed_axes),
            "nonzero_critical_points_per_product":by_product,"milnor_number":mu,
            "sum_fixed_euler":sum_fixed_euler,"dimension_invariant_H2":invariant_h2}


if __name__ == "__main__":
    print(json.dumps(finite_checks(),sort_keys=True))
