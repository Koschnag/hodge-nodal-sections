"""Recover the primal residue line from the marked family by exact linear solves."""
from functools import lru_cache

import sympy as sp

from horizontal import check
from three_parameters import (BASIS, SLOTS, b, canonical, equations_of_family,
                              h, lower, plus, w)
from sextic_primitive import certificate, marked, primal

ROWS = sum(SLOTS, [])
COLS = sum(BASIS, [])
IND = {e: i for i, e in enumerate(ROWS)}
S = sp.Symbol("s")
ORDER = 3


def series_matrix(n, m):
    return [sp.MutableSparseMatrix.zeros(n, m) for _ in range(ORDER+1)]


def linear_solve(A, Y):
    # Taylor coefficients here and below include the 1/j!.
    n = len(Y)
    check(len(A) >= n and n > 0, "orders")
    chosen = tuple(range(A[0].rows)) if A[0].is_square else A[0].T.to_DM().rref()[1]
    check(len(chosen) == A[0].cols, "injectivity")
    inv = A[0][list(chosen), :].to_DM().to_field().inv()
    out = []
    for k in range(n):
        rhs = Y[k]-sum((A[j]*out[k-j] for j in range(1, k+1)), sp.zeros(*Y[k].shape))
        x = (inv*rhs[list(chosen), :].to_DM().to_field()).to_Matrix()
        check(A[0]*x == rhs, "all rows, including unused rows")
        out.append(x)
    return out


def connection(point):
    g, directions = equations_of_family()
    if point in (0, 5):
        check(all(z.subs({h: 1+point, b: point, w: 0}) % 5 == 0 for z in g.values()),
              "smooth Fermat reduction")

    @lru_cache(None)
    def coeff(v):
        t = sp.Poly(v.subs({h: 1+point+S, b: point+S, w: 0}), S)
        return tuple(t.nth(j) for j in range(ORDER+1))

    R = series_matrix(len(ROWS), len(ROWS))
    Y = series_matrix(len(ROWS), len(COLS))
    for i, e in enumerate(ROWS):
        if max(e) <= 4:
            R[0][i, i] = 1
            Y[0][i, COLS.index(e)] = 1
            continue
        j = e.index(max(e))
        z = lower(e, j)
        R[0][i, i] = 6
        if e[j] > 5:
            R[0][i, IND[canonical(z)]] = 5-e[j]
        for f, v in g.items():
            if f[j]:
                pos = IND[plus(z, f)]
                for k, a in enumerate(coeff(v)):
                    if a:
                        R[k][i, pos] -= a*f[j]
    # At the two test points these are 259 x 40 solution matrices.
    reductions = linear_solve(R, Y)
    output = []
    for deriv in directions:
        D = series_matrix(30, len(ROWS))
        for i, e in enumerate(COLS[:30]):
            for f, v in deriv.items():
                pos = IND[plus(e, f)]
                for k, a in enumerate(coeff(v)):
                    if a:
                        D[k][i, pos] += a
        output.append([sum((D[j]*reductions[k-j] for j in range(k+1)),
                           sp.zeros(30, 40)).T for k in range(ORDER+1)])
    return output


def solve(point):
    directions = connection(point)
    T = [sp.Matrix.vstack(*(d[k][30:, 11:] for d in directions))
         for k in range(ORDER+1)]
    check(T[0].to_DM().rank() == 18, "common middle kernel")
    # Normalize the W_2(M^2) coefficient to the value from the central witness.
    units = [sp.zeros(31, 1) for _ in T]
    units[0][-1] = -2128
    for k in range(len(T)):
        T[k] = T[k].col_join(sp.eye(19)[-1, :] if k == 0 else sp.zeros(1, 19))
    a = linear_solve(T, units)
    d = [x+y for x, y in zip(directions[0], directions[1])]
    L = [z[11:30, 1:11].row_join(-u) for z, u in zip(d, a)]
    y = [-(k+1)*a[k+1]-sum((d[j][11:30, 11:]*a[k-j] for j in range(k+1)),
                            sp.zeros(19, 1)) for k in range(ORDER)]
    sol = linear_solve(L, y)
    lam = [v[-1] for v in sol]
    mid = [v[:-1, :] for v in sol]
    U = [z[1:11, :1] for z in d]
    y = [-(k+1)*mid[k+1]+sum((lam[j]*mid[k-j]-d[j][1:11, 11:]*a[k-j]
                              -d[j][1:11, 1:11]*mid[k-j] for j in range(k+1)),
                             sp.zeros(10, 1)) for k in range(ORDER-1)]
    low = linear_solve(U, y)
    v = [sp.Matrix.vstack(*terms) for terms in zip(low, mid, a)]
    check(v[1].col_join(sp.zeros(10, 1))+d[0]*v[0] ==
          (lam[0]*v[0]).col_join(sp.zeros(10, 1)), "full horizontal line")
    if point in (0, 5):
        scalars = {0: (-sp.Rational(648, 133), -4),
                   5: (-sp.Rational(14571043579588063116846531321, 10664809730487039005042697176),
                       sp.Rational(10957340299074176, 635854810339051921))}
        check((lam[0], v[0][0]) == scalars[point], "normalization and lower pole")
    print("At", point, "lambda", lam[0], "W_0", v[0][0], flush=True)
    return v[0]


if __name__ == "__main__":
    check(solve(0) == primal(marked(certificate())), "30 coordinates agree")
    # At both samples the sextic reduces to Fermat modulo 5.
    solve(5)
    print("Mixed-curve residue line and all horizontal equations at two points verified.")
