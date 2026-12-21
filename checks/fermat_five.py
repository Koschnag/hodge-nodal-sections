"""Supplement J. Explicit graph planes on the Fermat fiber in characteristic 5.

Integers a+5*b encode a+b*u with u^2=2, with a,b in {0,...,4}.
All group elements, ranks and intersection coefficients are checked exactly.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

import sympy as sp


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


field = range(25)
mul = [[(x%5*(y%5)+2*(x//5)*(y//5))%5 + 5*((x%5*(y//5)+x//5*(y%5))%5)
        for y in field] for x in field]
sub = [[(x%5-y%5)%5 + 5*((x//5-y//5)%5) for y in field] for x in field]
inverse = {x: mul[x].index(1) for x in field if x}
bar = [x%5 + 5*(-(x//5)%5) for x in field]


def times(xs):
    z = 1
    for x in xs:
        z = mul[z][x]
    return z


def dot(a, b):
    z = 0
    for x, y in zip(a, b):
        z = sub[z][sub[0][mul[x][y]]]
    return z


def hermitian(A):
    return all(dot([bar[x] for x in A[i::3]], A[j::3]) == 4*(i == j)
               for i, j in product(range(3), repeat=2))


def rank(rows):
    a = [list(row) for row in rows]
    r = 0
    for j in range(3):
        pivot = next((i for i in range(r, 3) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        lead = inverse[a[r][j]]
        for k in range(r+1, 3):
            factor = mul[a[k][j]][lead]
            a[k] = [sub[x][mul[factor][y]] for x, y in zip(a[k], a[r])]
        r += 1
    return r


mu = [x for x in field if times([x]*6) == 1]
group = [(1,)+z+(inverse[times(z)],) for z in product(mu, repeat=4)]
A = (2, 0, 0, 0, 2, 0, 0, 0, 2)
B = (1, 2, 2, 2, 1, 3, 2, 3, 1)
C = (21, 7, 11, 7, 21, 19, 14, 16, 14)
planes = [A, B, C, tuple(bar[x] for x in C)]


def gram_entry(X, Y):
    hist = Counter()
    for g in group:
        # Rank of X diag(g_x) - diag(g_y) Y.
        rows = [[sub[mul[X[3*i+j]][g[j]]][mul[g[3+i]][Y[3*i+j]]]
                 for j in range(3)] for i in range(3)]
        hist[3-rank(rows)] += 1
    return hist[1]-4*hist[2]+21*hist[3]-216


def rational_planes():
    # Norm-4 orthogonal frames over the prime field. A signed permutation
    # either preserves or negates the projection of both tested types.
    from itertools import permutations

    def orbit(mat):
        result = set()
        for perm in permutations(range(3)):
            for signs in product((1, -1), repeat=6):
                result.add(tuple(mat[3*perm[i]+j]*signs[i]*signs[3+j] % 5
                                 for i, j in product(range(3), repeat=2)))
        return result

    rows = [r for r in product(range(5), repeat=3) if dot(r, r) == 4]
    frames = {x+y+z for x in rows for y in rows if dot(x, y) == 0
              for z in rows if dot(x, z) == dot(y, z) == 0}
    oa, ob = orbit(A), orbit(B)
    check((len(oa), len(ob), len(frames)) == (48, 192, 240), "prime-field types")
    check(oa.isdisjoint(ob) and oa | ob == frames, "prime-field coverage")
    print("All 240 prime-field graph matrices reduce to the two stated types.")


def main():
    rational_planes()
    check(all(times([x]*5) == bar[x] for x in field), "conjugation")
    check(len(mu) == 6 and len(set(group)) == 1296, "group size")
    check(all(times(g) == 1 for g in group), "product one")
    check(all(hermitian(m) for m in planes), "isotropic graphs")
    raw = sp.Matrix([[gram_entry(X, Y) for Y in planes] for X in planes])
    check(raw == sp.Matrix([[216, 120, -24, -24], [120, 200, -30, -30],
                            [-24, -30, 56, 21], [-24, -30, 21, 56]]), "four planes")
    merge = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1]])
    gram = merge*raw*merge.T/1296
    change = sp.Matrix([[6, 0, 0], [-3, Q(27, 5), 0], [1, 3, 12]])
    diag = sp.diag(6, 3, 15)
    check(change*gram*change.T == diag, "orthogonal basis")
    check(gram.det() == Q(125, 69984), "rank three")
    # Change sign on the first y-coordinate.
    neg = [tuple(sub[0][x] for x in m[:3])+m[3:] for m in planes]
    signed = sp.Matrix([[gram_entry(X, Y) for Y in neg] for X in planes])
    check(change*merge*signed*merge.T*change.T/1296 == sp.diag(-6, -3, 15),
          "order-two action")
    check(pow(-5, 9, 19) == 18 and 38 % 19**2 == 38, "binary obstruction")
    check(9**2*6 == 486 and Q(3*486*114, 7).denominator == 7, "cube test")
    # Two degree-12 controls. On each plane the last equation is xyz=0.
    mu3 = [x for x in mu if times([x]*3) == 1]
    for lam, scale in [(3, 2), (pow(3, -1, 5), 3)]:
        distribution = Counter()
        for z in product(mu3, repeat=3):
            check(mul[lam][mul[pow(scale, 3, 5)][times(z)]] != 1, "product gate")
            # For each zero coordinate the other two must have equal phases.
            distribution[2*sum(z[i] == z[(i+1)%3] for i in range(3))] += 1
        check(distribution == {0: 6, 2: 18, 6: 3}, "intersection lengths")
        check(2*sum(k*n for k, n in distribution.items()) == 9*12, "zero signal")
    print("1296 group elements, four graph planes and orthogonal basis verified.")
    print("Both degree-12 controls give intersection 54 and signal zero.")


if __name__ == "__main__":
    main()
