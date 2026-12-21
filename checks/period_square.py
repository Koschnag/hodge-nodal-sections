from functools import lru_cache
from itertools import combinations, product
from math import prod

import sympy as sp

from fermat_five import check

w = sp.symbols("w0:6")
t = w[3:]


def smooth_pullback(F):
    # A singular point with support J would give a projective critical point
    # of the cubic on the corresponding coordinate subspace in w_i=x_i^2.
    for size in range(1, 7):
        for js in combinations(w, size):
            f = F.subs({x: 0 for x in w if x not in js})
            grads = [sp.diff(f, x) for x in js]
            gb = sp.groebner(grads, *js, modulus=101, order='grevlex')
            if not gb.is_zero_dimensional:
                return False
    return True


def sample():
    mat = sp.Matrix([[1, 1, 1], [1, 2, 4], [1, 3, 9]])
    forms = sp.Matrix(w[:3])+mat*sp.Matrix(t)
    f = sum(q*(t[i]**2+(i+1)*q**2) for i, q in enumerate(forms))
    return mat, sp.expand(f)


@lru_cache(None)
def monomials(k, n=6):
    if n == 1:
        return [(k,)]
    return [(a,)+m for a in range(k, -1, -1) for m in monomials(k-a, n-1)]


def fixture():
    # Build period data of a known complete intersection. The recovery
    # routine below receives only the cubic in w and its top-degree moments.
    matrix, F = sample()
    subst = list(-matrix*sp.Matrix(t))+list(t)
    moments = {}
    for e in monomials(3):
        value = sp.Poly(prod(g**k for g, k in zip(subst, e)), *t).coeff_monomial(t[0]*t[1]*t[2])
        if value:
            moments[tuple(2*a+1 for a in e)] = value
    return F, moments


def catalecticant(moments, degree):
    # Sparse columns indexed by the monomials of the given degree.
    columns = monomials(degree)
    rows = {e: k for k, e in enumerate(monomials(12-degree))}
    entries = {}
    for j, e in enumerate(columns):
        for exps, coeff in moments.items():
            idx = tuple(a-b for a, b in zip(exps, e))
            if idx in rows:
                entries[rows[idx], j] = coeff
    return sp.SparseMatrix(len(rows), len(columns), entries)


def recover(F, moments):
    matrices = [catalecticant(moments, k) for k in range(7)]
    ranks = [m.to_DM().to_field().rank() for m in matrices]
    check(ranks == [1, 6, 18, 38, 63, 84, 92], "moment ranks")
    basis = matrices[2].nullspace()
    check(len(basis) == 3, "three quadrics")
    squares = [monomials(2).index(tuple(2*(i == j) for j in range(6)))
               for i in range(6)]
    check(all(col[k] == 0 for col in basis for k in range(21) if k not in squares),
          "diagonal quadrics recovered")
    C = sp.Matrix([[col[k] for k in squares] for col in basis]).rref()[0]
    check(C[:, :3] == sp.eye(3), "pivot block")
    check(all(C[:, js].det() != 0 for js in combinations(range(6), 3)),
          "smooth intersection by all maximal minors")
    quadrics = C*sp.Matrix(w)
    # Write the cubic in the recovered coordinates and split each term
    # by its first pivot. Test the complementary forms independently.
    shifted = sp.Poly(F.subs(dict(zip(w[:3], sp.Matrix(w[:3])-C[:, 3:]*sp.Matrix(t))),
                            simultaneous=True), *w)
    coeffs = [sp.S.Zero]*3
    for exps, value in shifted.terms():
        j = next((i for i in range(3) if exps[i]), None)
        check(j is not None, "equation in recovered ideal")
        coeffs[j] += value*prod(a**(k-int(j == i)) for i, (a, k)
                                in enumerate(zip([*quadrics, *t], exps)))
    check(sp.expand(F-sum(a*b for a, b in zip(quadrics, coeffs))) == 0,
          "three-product identity")
    for g in coeffs:
        c = dict(sp.Poly(g, *w).terms())
        col = sp.Matrix([c.get(tuple(i//2 for i in e), 0) if all(i % 2 == 0 for i in e)
                         else 0 for e in monomials(4)])
        check((matrices[4]*col).is_zero_matrix, "complementary quartic in period ideal")
    print("Inverse moment ranks", ranks, "and 20 nonzero minors.")
    return C


def fake_plane():
    # Exact arithmetic in Q(sqrt(-3)), using the basis 1, sqrt(-3).
    def mul(a, b):
        return a[0]*b[0]-3*a[1]*b[1], a[0]*b[1]+a[1]*b[0]

    def power(a, k):
        if k < 0:
            check(a[0]**2+3*a[1]**2 == 1, "unit norm")
            return power((a[0], -a[1]), -k)
        return (1, 0) if k == 0 else mul(a, power(a, k-1))

    zeta = sp.Rational(1, 2), sp.Rational(1, 2)
    a = sp.Rational(11, 14), sp.Rational(5, 14)
    roots = [power(zeta, j) for j in range(6)]
    check(len(set(roots)) == 6 and power(zeta, 6) == (1, 0), "six roots")
    check(power(a, 6) != (1, 0), "nonzero remainder in the plane restriction")
    weights = []
    for r in roots:
        pairs = [mul(power(a, j-3), power(r, -j)) for j in range(1, 6)]
        check(sum(v for _, v in pairs) == 0, "rational Fourier weight")
        weights.append(sum(u for u, _ in pairs)/sp.Integer(6))
    for j in range(1, 6):
        result = tuple(sum(c*power(r, j)[i] for c, r in zip(weights, roots))
                       for i in range(2))
        check(result == power(a, j-3), "fake linear moments")
    print("Six rational plane coefficients", weights)


def sextic_ceiling():
    x = sp.Symbol("x")
    values = []
    for a in product(range(1, 4), repeat=3):
        h = prod(sum(x**k for k in range(i))*sum(x**k for k in range(6-i)) for i in a)
        values.append(sp.Poly(h, x).nth(6))
    check(max(values) == 141 and values[0] == 19, "single complete intersection ceiling")
    print("Single complete-intersection rank at most", max(values))


if __name__ == "__main__":
    polynomial, data = fixture()
    check(smooth_pullback(polynomial), "smooth sextic on all coordinate strata")
    recovered = recover(polynomial, data)
    check(recovered[:, 3:] == sample()[0], "independent input comparison")
    fake_plane()
    sextic_ceiling()
    print("Period-ideal recovery, smoothness and negative controls verified.")
