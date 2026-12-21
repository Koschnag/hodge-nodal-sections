"""Independent exact evaluation ranks for R11 quadratic sections.

Only Python's standard library. The geometric defect formula, including its
vanishing hypotheses, is proved in r11_quadratic_defect_note.md.
"""
from collections import Counter, defaultdict
from itertools import product
import json


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for j in range(n + 1):
        for rest in compositions(n - j, k - 1):
            yield (j,) + rest


def exponent(m):
    return (m[0] - m[1],
            m[1] + m[2] - 2*m[4],
            m[1] + m[3] - 2*m[4])


def single_orbit(degree):
    representatives = {}
    for m in compositions(degree, 6):
        signature = tuple(e % 6 for e in exponent(m))
        representatives.setdefault(signature, m)
    return representatives


def double_orbit():
    phases = defaultdict(set)
    representatives = defaultdict(dict)
    for m in compositions(8, 6):
        E = exponent(m)
        r = tuple(e % 6 for e in E)
        q = tuple((e-s)//6 for e, s in zip(E, r))
        phase = (q[0] - q[1] - q[2]) % 4
        phases[r].add(phase)
        representatives[r].setdefault(phase, m)
    rank_distribution = Counter(min(2, len(v)) for v in phases.values())
    assert rank_distribution == {2: 208, 1: 8}
    bad = sorted(r for r, v in phases.items() if len(v) == 1)
    shifted = sorted((r[0], (r[1]-1) % 6, (r[2]-1) % 6) for r in bad)
    assert set(shifted) == {tuple(-x % 6 for x in r) for r in shifted}
    return rank_distribution, bad, shifted


def boundary_grid():
    signatures = set()
    for i, j in product(range(6), repeat=2):
        k = min(i, j)
        m = (8-max(i, j), k, i-k, j-k, 0, 0)
        assert sum(m) == 8 and min(m) >= 0
        # x0=1, x1=lambda*x2*x3; lambda is a nonzero common scalar.
        signatures.add(((m[1]+m[2]) % 6, (m[1]+m[3]) % 6))
    assert signatures == set(product(range(6), repeat=2))
    return len(signatures)


def h0(k, twist):
    """H0(W,O(k*xi + twist*f)), via Sym^k(E*) on P1."""
    return sum((i+1)*(k-i+1)*max(i+twist+1, 0) for i in range(k+1))


if __name__ == "__main__":
    ranks = {d: len(single_orbit(d)) for d in (6, 7, 8)}
    assert ranks == {6: 188, 7: 210, 8: 216}
    dist, bad, shifted = double_orbit()
    assert h0(2,0) == 20 and h0(8,0) == 825
    tangent_sections = 2*h0(3,-1) + 2*h0(3,0) - h0(2,0) + h0(2,2)
    assert tangent_sections == 180
    h21 = h0(8,0)-h0(2,0)-tangent_sections
    assert h21 == 625 and 2*(h21+h0(2,0)) == 1290
    print(json.dumps({
        "single_216_node_orbit_evaluation_ranks": ranks,
        "boundary_36_node_grid_rank": boundary_grid(),
        "double_432_node_evaluation_rank": sum(k*v for k,v in dist.items()),
        "double_orbit_defect": 432-sum(k*v for k,v in dist.items()),
        "raw_defect_signatures": bad,
        "adjunction_shifted_signatures": shifted,
        "H0_2xi": h0(2,0), "H0_8xi": h0(8,0),
        "H0_TW_2xi": tangent_sections,
        "smooth_h30": 20, "smooth_h21": h21, "smooth_b3": 1290,
        "status": "all exact checks passed"
    }, indent=2))
