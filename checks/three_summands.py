"""Exact necessary conditions on three projective complete intersections."""
from itertools import combinations_with_replacement, product
from math import comb, prod

from fermat_five import check
from hodge_inverse import diagonal, moment_ranks, period
from nodal_quadric import exponents


def hilbert(degrees):
    h = [1]
    for d in degrees:
        out = [0]*(len(h)+d-1)
        for i, v in enumerate(h):
            for j in range(d):
                out[i+j] += v
        h = out
    return h


def triples():
    ranks = list(zip(*(moment_ranks(k) for k in range(7))))
    check(ranks == [(1, 6, 20, 50, 105, 190, 300),
                    (1, 6, 21, 56, 126, 246, 306)], "target ranks")
    h = {''.join(map(str, a)): hilbert(a+tuple(6-j for j in a))
         for a in combinations_with_replacement((1, 2, 3), 3)}
    check([v[6] for v in h.values()] == [19, 32, 37, 54, 62, 71, 92, 106, 122, 141],
          "individual bounds")
    choices = list(combinations_with_replacement(h, 3))
    check(len(choices) == 220, "unordered types")
    full, avg = [[t for t in choices if all(sum(h[i][k] for i in t) >= r
                                           for k, r in enumerate(target))]
                 for target in ranks]
    check((len(full), len(avg)) == (34, 29), "all catalecticants")
    # These auxiliary regular sequences require the geometric argument in the log.
    degrees = {"333": (2, 3, 3, 3, 3, 3), "233": (2, 2, 3, 3, 3, 4),
               "223": (2, 2, 2, 3, 4, 4)}
    lower = {i: h[i][6]-hilbert(ds)[6] for i, ds in degrees.items()}
    check(lower == {"333": 45, "233": 39, "223": 34}, "multiplication by q")
    cap = {t: (sum(h[i][6] for i in t)-300)//2 for t in full}
    keep = {t: cap[t] for t in full if max(lower.get(i, 0) for i in t) <= cap[t]}
    check(keep == {("233", "333", "333"): 52, ("333",)*3: 61}, "radical bound")
    print("Full: 220 -> 34 ->", keep)
    forbidden = [t for t in avg if sorted(int(i[0]) for i in t) == [1, 2, 2]]
    check(forbidden == [("123", "233", "233"), ("133", "233", "233")],
          "linear times two quadrics")
    print("Average: 220 -> 29 ->", len(avg)-len(forbidden), "after the polar test")
    # The complete intersection of points would have just one missing value at 8.
    for a, b in product((1, 2, 3), repeat=2):
        ds = (2, a, 6-a, b, 6-b)
        check(sum(hilbert(ds)[:9]) == prod(ds)-1 and prod(ds) <= 162,
              "degree-eight evaluation defect")


def common_linear_form():
    # A nonzero leftover cubic in a (2,3^5) ring would add at least 17.
    expanded = [(6, 5), (5, 4), (4, 3), (2, 2)]
    check(sum(comb(a, b) for a, b in expanded) == 16 and
          sum(comb(a+1, b+1) for a, b in expanded) == 19 < 20, "Macaulay growth")
    check(hilbert((2, 3, 3, 3, 3))[4]-hilbert((2, 3, 3, 3))[4] == 22,
          "embedding dimension five")
    check(hilbert((2, 2, 3, 3, 3, 3))[5]-hilbert((2, 2, 2, 3, 3, 3))[5] == 22,
          "second independent quadric")
    check(45+17 > 61, "a cubic multiple of q is necessary")
    check(2*hilbert((3,)*5)[4]-hilbert((3,)*4)[4] == 71 > 61,
          "distinct hyperplanes impossible")
    check(3**5 == 243 and 2*4*3**3 == 216, "lengths of critical schemes")


def average_kernel():
    # Normalized leading monomials of z_j times the partials are all distinct.
    rows = list(exponents(6, 6))
    mono = [a for a in rows if sorted(a) == [0, 0, 0, 1, 2, 3]]
    check(len(mono) == 120 and sum(max(a) >= 5 for a in rows) == 36,
          "disjoint monomials and Jacobian pivots")
    for a in mono:
        for b in rows:
            e = tuple(i+j for i, j in zip(a, b))
            check(any(diagonal(e)) or period(e) == 0, "annihilating monomial")
    check(len(rows)-306 == 36+len(mono), "entire degree-six averaged kernel")


if __name__ == "__main__":
    triples()
    common_linear_form()
    average_kernel()
    print("Three-summand inequalities and averaged kernel arithmetic verified.")
