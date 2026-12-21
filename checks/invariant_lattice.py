"""Integral saturation test on the five-dimensional invariant primitive space."""
from itertools import product
from math import isqrt

import sympy as sp

from fermat_five import B, C, bar, check, gram_entry, group, hermitian, times


def plane_form():
    planes = [B, C, tuple(bar[x] for x in C), (9, 23, 19)+C[3:], (3, 8, 5)+C[3:]]
    check(len(set(group)) == 1296 and all(times(g) == 1 for g in group), "group")
    check(all(hermitian(m) for m in planes), "isotropic graphs")
    gram = sp.Matrix([[gram_entry(v, w) for w in planes] for v in planes])
    check(gram == sp.Matrix([[200, -30, -30, 30, 20], [-30, 56, 21, 34, -24],
                             [-30, 21, 56, 24, 21], [30, 34, 24, 56, -21],
                             [20, -24, 21, -21, 56]]), "scaled plane Gram matrix")
    check([gram[:i, :i].det() for i in range(1, 6)] ==
          [200, 10300, 476000, 8122500, 30375000], "positive definite")
    q = 25*1296*gram.inv()
    check(all(x.is_Integer for x in q), "integral scaled inverse")
    return gram, q


def shell(gram, q, norm):
    # The last four diagonal entries coincide. Solve for the first coordinate.
    bound = isqrt(56*norm//1296)
    (a, ab, ac, ad, ae), (_, bb, bc, bd, be), (_, _, cc, cd, ce), \
        (_, _, _, dd, de), (_, _, _, _, ee) = [list(map(int, row)) for row in q.tolist()]
    found, nonnegative = set(), 0
    for b, c, d, e in product(range(-bound, bound+1), repeat=4):
        linear = ab*b+ac*c+ad*d+ae*e
        const = bb*b*b+cc*c*c+dd*d*d+ee*e*e-25*norm
        const += 2*(bc*b*c+bd*b*d+be*b*e+cd*c*d+ce*c*e+de*d*e)
        disc = linear**2-a*const
        if disc < 0:
            continue
        nonnegative += 1
        root = isqrt(disc)
        if root**2 == disc:
            for t in {root, -root}:
                if (t-linear) % a == 0:
                    found.add(((t-linear)//a, b, c, d, e))
    for k in found:
        col = sp.Matrix(k)
        check((col.T*q*col)[0] == 25*norm, "shell equation")
        check(all(1296*x*x <= norm*gram[i, i] for i, x in enumerate(k)), "bounds")
    stats = (bound, (2*bound+1)**4, nonnegative, len(found))
    print("square, bound, tuples, nonnegative discriminants, solutions:", norm, *stats)
    return stats, found


def main():
    gram, q = plane_form()
    norm = (12//2)**2*456
    check(norm == 16416 and sp.factorint(6*norm) == {2: 6, 3: 4, 19: 1}, "index primes")
    for p in (2, 3):
        check(all((6*r*r+norm*s*s) % (p*p) != 0
                  for r in range(1, p) for s in range(p)), "mixed fractions")
    check(shell(gram, q, norm//4)[0] == (13, 531441, 68147, 0), "halves")
    check(shell(gram, q, norm//9)[0] == (8, 83521, 13443, 0), "thirds")
    stats, control = shell(gram, q, norm)
    check(stats[0] == 26 and len(control) == 144 and
          (10, -25, -15, -20, 10) in control, "positive arithmetic control")
    print("Five-plane saturation arithmetic verified.")


if __name__ == "__main__":
    main()
