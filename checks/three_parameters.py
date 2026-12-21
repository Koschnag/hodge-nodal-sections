"""Supplement W. Exact test of the second derivatives of the period equations.

Run from the repository root with Python, SymPy, NumPy, a C17 compiler and GMP.
The finite-field pivot search only chooses rows. The inverse and the full
polynomial identity, including unused rows and high coefficients, are exact.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from math import comb
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
import sympy as sp

from hodge_germ import basis_and_kernel, multiply
from horizontal import check, ONE

HERE = Path(__file__).resolve().parent
h, b, w = PARAMETERS = sp.symbols("h b w")
CENTER = {h: 1, b: 0, w: 0}


def canonical(e):
    return tuple(sorted(e[:3])+sorted(e[3:]))


def plus(x, y):
    return canonical(tuple(a+c for a, c in zip(x, y)))


def lower(e, j):
    return tuple(a-6*int(i == j) for i, a in enumerate(e))


def orbits(r):
    triples = [t for i in range(3)
               for t in combinations_with_replacement(range(i, 6*r+1, 3), 3)]
    return [x+y for x, y in product(triples, repeat=2) if sum(x)+sum(y) == 6*r]


SLOTS = [orbits(r) for r in range(4)]
BASIS = [[e for e in group if max(e) <= 4] for group in SLOTS]
INDEX = [{e: i for i, e in enumerate(row)} for row in SLOTS]
J = INDEX[2][(2,)*6]


def equations_of_family():
    # F = sum X_i^6 - G. Work with explicit sextics in the six original variables.
    x = sp.symbols("x:6")
    s, t = sum(v**3 for v in x[:3]), sum(v**3 for v in x[3:])
    p, q = sp.prod(x[:3]), sp.prod(x[3:])
    U = sum(x[i]**3*x[j]**3 for i, j in combinations(range(6), 2) if i//3 == j//3)
    c, d = h*w, b*w
    u = h-d
    G = ((1-u**2)*U+d*s*t+3*b*s*q+3*c*t*p
         + ((u-d)*b-c**2)*t*q + ((u-d)*c-b**2)*s*p
         - (6*u*c+3*(b**2+c*d))*q**2 - (6*u*b+3*(c**2+b*d))*p**2
         + (h**3+b**3+c**3+d**3+9*h)*p*q)
    coeff = sp.Poly(G, *x).as_dict()
    check(all(canonical(e) in BASIS[1] for e in coeff), "invariant sextic support")
    check(sp.expand(G.subs(CENTER)-10*p*q) == 0, "target member")
    derivatives = [{e: sp.diff(y, v) for e, y in coeff.items()} for v in PARAMETERS]
    return coeff, derivatives


@lru_cache(None)
def graded_reduce(e):
    # At the center x_j^6 = (5/3)M in the Jacobian ring. A cycle of
    # positive length has zero class because (5/3)^length differs from 1.
    seen = set()
    while max(e) > 4:
        if e in seen:
            return None, 0
        seen.add(e)
        e = plus(lower(e, e.index(max(e))), ONE)
    return e, sp.Rational(5, 3)**len(seen)


def ranks(derivatives):
    ker, _, _ = basis_and_kernel()
    maps = []
    for dr, ref, scale in zip(derivatives, ker, (-2, 1, 1)):
        direction = {e: f.subs(CENTER) for e, f in dr.items() if f.subs(CENTER)}
        check(direction == {e: scale*k for e, k in ref.items()}, "prescribed tangent")
        mat = sp.zeros(19, 10)
        for j, e in enumerate(BASIS[1]):
            for f, m in direction.items():
                a, z = graded_reduce(plus(e, f))
                if z:
                    mat[BASIS[2].index(a), j] += m*z
        maps.append(mat)
    check([m.rank() for m in maps] == [10, 10, 10], "injective Higgs maps")
    check(sp.Matrix.hstack(*maps).rank() == 18, "one middle annihilator")
    wedge = sp.zeros(57, 30)
    for k, (i, j) in enumerate(combinations(range(3), 2)):
        wedge[19*k:19*k+19, 10*j:10*j+10] = maps[i]
        wedge[19*k:19*k+19, 10*i:10*i+10] = -maps[j]
    check(wedge.rank() == 29, "one-dimensional prolongation")
    print("Center ranks 10, 10, 10, 18 and 29 verified over Q.", flush=True)


def matrix(coeff, derivatives):
    rows = []
    # Every relation is linear in the unknown values in pole orders 3 and 4.
    def add(row):
        rows.append({j: sp.expand(v) for j, v in row.items() if v != 0})

    def reductions(r, offset):
        for e in SLOTS[r]:
            if max(e) <= 4:
                continue
            j = e.index(max(e))
            z = lower(e, j)
            row = defaultdict(int)
            row[offset+INDEX[r][e]] = 6
            for f, a in coeff.items():
                if f[j]:
                    row[offset+INDEX[r][plus(z, f)]] -= a*f[j]
            if r == 3 and e[j] > 5:
                row[INDEX[2][canonical(z)]] -= e[j]-5
            add(row)

    reductions(2, 0)
    for dr in derivatives:
        for e in BASIS[1]:
            row = defaultdict(int)
            for f, a in dr.items():
                row[INDEX[2][plus(e, f)]] += a
            add(row)
    reductions(3, 58)
    for i, dr in enumerate(derivatives):
        for j in range(i+1):
            second = {f: sp.diff(a, PARAMETERS[j]) for f, a in dr.items()}
            mixed = multiply({f: a for f, a in dr.items() if a},
                             {f: a for f, a in derivatives[j].items() if a})
            for e in BASIS[1]:
                row = defaultdict(int)
                for f, a in second.items():
                    row[INDEX[2][plus(e, f)]] += a
                for f, a in mixed.items():
                    row[58+INDEX[3][plus(e, f)]] += a
                add(row)
    check(len(rows) == 307, "equation count")
    return rows


def tables(rows):
    center = sp.MutableSparseMatrix.zeros(len(rows), 246)
    blocks = defaultdict(list)

    @lru_cache(None)
    def terms(q):
        return sp.Poly(q.subs(h, h+1), *PARAMETERS, domain=sp.ZZ).terms()

    for i, row in enumerate(rows):
        for j, q in row.items():
            for e, value in terms(sp.sympify(q)):
                if not value:
                    continue
                blocks[e].append((i, j, int(value)))
                if e == (0, 0, 0):
                    center[i, j] = value

    # Row zero of the augmented matrix specifies the normalization.
    aug = sp.eye(246)[J, :].col_join(center)
    prime = 1000003
    a = np.asarray(aug.tolist(), dtype=np.int64) % prime
    indices = np.arange(len(a))
    for j in range(246):
        i = j+np.flatnonzero(a[j:, j])[0]
        a[[i, j]] = a[[j, i]]
        indices[[j, i]] = indices[[i, j]]
        a[j, j:] = a[j, j:]*pow(int(a[j, j]), -1, prime) % prime
        ids = np.flatnonzero(a[j+1:, j])+j+1
        a[ids, j:] = (a[ids, j:]-np.outer(a[ids, j], a[j, j:])) % prime
    selected = list(map(int, indices[:246]))
    sq = sp.SparseMatrix(aug[selected, :])
    inverse = sq.inv()
    check(sq*inverse == sp.eye(246), "exact pivot inverse")
    den = int(sp.ilcm(*(t.q for t in inverse.todok().values())))
    iv = {(i, selected[j]): int(v*den) for (i, j), v in inverse.todok().items()}
    check(len(blocks) == 118 and sum(map(len, blocks.values())) == 40905, "integer matrix")
    return den, iv, blocks


def anchor():
    parts = json.loads((HERE/"family_anchor.json").read_text())

    def prod(x, y):
        out = defaultdict(int)
        for (i, j, k), a in x.items():
            for (p, q, r), c in y.items():
                out[i+p, j+q, k+r] += a*c
        return {key: a for key, a in out.items() if a}

    check(list(map(len, parts)) == [933, 2047, 4, 4], "factor sizes")
    factors = [{(i, j, k): a for i, j, k, a in terms} for terms in parts]
    f, g, r, t = factors
    q = prod(prod(g, g), f)
    for v in [r]*3+[t]*4:
        q = prod(q, v)
    check(max(i+j for i, j, k in q) == 109 and max(k for i, j, k in q) == 109,
          "normalizing degree")
    out = defaultdict(int)
    for (i, j, k), a in q.items():
        for m in range(i+1):
            out[m, j, k] += a*comb(i, m)
    check(out[0, 0, 0] != 0, "nonzero initial middle value")
    return {key: z for key, z in out.items() if z}


def write_input(path, den, iv, blocks, q):
    with path.open("w") as stream:
        print(den, J, len(iv), file=stream)
        for (i, j), k in iv.items():
            print(i, j, k, file=stream)
        print(len(blocks), file=stream)
        for (a, b0, c), rows in sorted(blocks.items()):
            print(a, b0, c, len(rows), file=stream)
            for i, j, x in sorted(rows, key=lambda r: r[1]):
                print(i, j, x, file=stream)
        print(len(q), file=stream)
        for (i, j, k), value in sorted(q.items()):
            print(i, j, k, value*2**10*3**9*7**4, file=stream)


def main():
    check(list(map(len, SLOTS)) == [1, 12, 58, 188], "monomial counts")
    check(list(map(len, BASIS)) == [1, 10, 19, 10], "graded dimensions")
    coeff, derivatives = equations_of_family()
    ranks(derivatives)
    den, iv, blocks = tables(matrix(coeff, derivatives))
    with TemporaryDirectory() as work:
        path, binary = Path(work)/"input", Path(work)/"checker"
        write_input(path, den, iv, blocks, anchor())
        flags = ["-fopenmp"] if os.environ.get("FAMILY_OPENMP") == "1" else []
        subprocess.run(["cc", "-std=c17", "-O3", "-Wall", "-Wextra", "-Werror",
                        *flags, str(HERE/"family_kernel.c"), "-lgmp", "-o", str(binary)], check=True)
        with path.open() as stream:
            subprocess.run([str(binary)], stdin=stream, check=True)


if __name__ == "__main__":
    main()
