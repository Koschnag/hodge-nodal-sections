#!/usr/bin/env python3
"""Exact checks for research/product-grid-circuits.md.

Run from the repository root:

    python3 -B checks/grid_sections.py                # about ten seconds
    python3 -B checks/grid_sections.py --exhaustive4  # adds the m=4 enumeration,
                                                      # about eight more minutes

Coefficient fields.  Parts A, B, C and E are exact integer and rational
arithmetic.  Ranks of integer matrices are computed modulo the prime
p = 2147483629.  A rank modulo p is a lower bound for the rank over Q.  Where
an upper bound is also needed it comes from an explicit nonzero kernel vector
checked over Z.  Part D works with integral data and matrices over Z_(p); the
rank modulo p is again a lower bound for the rank over Q, which is the
direction that bounds h^1 from above.

Model.  For m >= 2 the grid section is D = X cap V(f_1...f_m + g_1...g_m).
Its link lattice is the image of the m x m integer matrices c under the
rectangle forms
    R(i,i';j,j')(c) = c[i][j] - c[i'][j] - c[i][j'] + c[i'][j'],
one for each pair of rows i<i' and pair of columns j<j'; each value is the
entry at three nodes.  Additive matrices r_i + s_j are the kernel, so one
normalizes c by a zero border (row 0 and column 0) and keeps a = m-1 free
rows and columns.  A circuit is a primitive integral border-zero c whose zero
rectangles span a hyperplane of the a^2-dimensional space.

Expected output: five part headers, 29 lines starting with "ok", 8 lines
starting with "info", and "all checks passed".  With --exhaustive4 there are
30 "ok" lines and 9 "info" lines.  The script exits with status 1 if any
check fails.

The enumerations of Part C are done modulo p.  They are exact over Q: every
maximal minor of the rectangle forms has absolute value at most 2^(a^2)
(Hadamard, each form has norm at most 2), which is 16 for m=3 and 512 for
m=4, both below p.  So the F_p and Q matroids coincide.
"""

import sys
import random
from fractions import Fraction
from math import comb, gcd
from itertools import combinations, product

P = 2147483629
FAILED = []


def ok(cond, msg):
    if cond:
        print("ok   ", msg)
    else:
        print("FAIL ", msg)
        FAILED.append(msg)


# ---------------------------------------------------------------------------
# linear algebra helpers

def rank_mod(rows, ncols, p=P):
    rows = [[x % p for x in r] for r in rows]
    rank = 0
    for c in range(ncols):
        piv = None
        for i in range(rank, len(rows)):
            if rows[i][c]:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][c], p - 2, p)
        rows[rank] = [(x * inv) % p for x in rows[rank]]
        pr = rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][c]:
                f = rows[i][c]
                ri = rows[i]
                rows[i] = [(x - f * y) % p for x, y in zip(ri, pr)]
        rank += 1
    return rank


def exact_normal(rows, n):
    """Primitive integral generator of the kernel of rows (must be 1-dim)."""
    M = [[Fraction(x) for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(n):
        p_ = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                p_ = i
                break
        if p_ is None:
            continue
        M[r], M[p_] = M[p_], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1:
        return None
    fc = free[0]
    x = [Fraction(0)] * n
    x[fc] = Fraction(1)
    for i, c in enumerate(piv):
        x[c] = -M[i][fc]
    L = 1
    for q in x:
        L = L * q.denominator // gcd(L, q.denominator)
    xi = [int(q * L) for q in x]
    g = 0
    for q in xi:
        g = gcd(g, q)
    return [q // g for q in xi]


# ---------------------------------------------------------------------------
# the rectangle forms on the border-zero (a+1) x (a+1) grid

def rect_forms(a):
    """List of (label, sparse vector) on the a*a free cells (r,j), 1<=r,j<=a."""
    out = []
    pairs = [(i, ip) for i in range(a + 1) for ip in range(i + 1, a + 1)]
    for (i, ip) in pairs:
        for (j, jp) in pairs:
            v = {}
            for (x, y, s) in ((i, j, 1), (ip, j, -1), (i, jp, -1), (ip, jp, 1)):
                if x > 0 and y > 0:
                    k = (x - 1) * a + (y - 1)
                    v[k] = v.get(k, 0) + s
            out.append(((i, ip, j, jp), v))
    return out


def dense(v, n):
    row = [0] * n
    for k, s in v.items():
        row[k] = s
    return row


def values(forms, c):
    return [sum(s * c[k] for k, s in v.items()) for _, v in forms]


def full_matrix_values(m, C):
    """Rectangle values of an arbitrary m x m matrix C (no normalization)."""
    vals = []
    for i, ip in combinations(range(m), 2):
        for j, jp in combinations(range(m), 2):
            vals.append(C[i][j] - C[ip][j] - C[i][jp] + C[ip][jp])
    return vals


def is_circuit(a, forms, c):
    """c border-zero integral, primitive; zero rectangles span a hyperplane."""
    n = a * a
    vals = values(forms, c)
    zero_rows = [dense(v, n) for (lab, v), val in zip(forms, vals) if val == 0]
    g = 0
    for x in c:
        g = gcd(g, x)
    nonzero = any(c)
    # rank <= n-1 because c != 0 annihilates them; rank mod p >= n-1 certifies.
    return nonzero and g == 1 and rank_mod(zero_rows, n) == n - 1, vals


# ---------------------------------------------------------------------------
# Part A: the model lattice

def part_A():
    print("Part A: rank of the grid lattice and the residual bookkeeping")
    for m in range(2, 9):
        a = m - 1
        # rank of all rectangle values on m x m matrices: (m-1)^2
        n = m * m
        rows = []
        for i, ip in combinations(range(m), 2):
            for j, jp in combinations(range(m), 2):
                row = [0] * n
                row[i * m + j] += 1
                row[ip * m + j] -= 1
                row[i * m + jp] -= 1
                row[ip * m + jp] += 1
                rows.append(row)
        rk = rank_mod(rows, n)
        # upper bound: the 2m-1 additive matrices e_i (row i all ones), i < m,
        # and f_j (column j all ones), 1 <= j < m, are independent and are
        # killed by every rectangle form, so rank <= m^2-(2m-1) = (m-1)^2.
        add_basis = [[[1 if r == i else 0 for _ in range(m)] for r in range(m)]
                     for i in range(m)]
        add_basis += [[[1 if col == j else 0 for col in range(m)] for _ in range(m)]
                      for j in range(1, m)]
        add_ok = all(all(x == 0 for x in full_matrix_values(m, C)) for C in add_basis)
        add_ok &= rank_mod([[x for row in C for x in row] for C in add_basis], n) == 2 * m - 1
        mu = 3 * comb(m, 2) ** 2
        per_surface = 3 * (m - 1) ** 2
        # residual sweep: surface S_ij (1<=i,j<=m-1) keeps a complete intersection
        # of type (m-i, m-j) in degree 2m-3-(i-1)-(j-1) = (m-i)+(m-j)-1
        sweep = sum(3 * (m - i) * (m - j) for i in range(1, m) for j in range(1, m))
        degs = all(2 * m - 3 - (i - 1) - (j - 1) == (m - i) + (m - j) - 1
                   for i in range(1, m) for j in range(1, m))
        ok(rk == (m - 1) ** 2 and add_ok and
           m * m * per_surface == 4 * mu and sweep == mu and degs,
           f"m={m}: rank {(m-1)**2}; arithmetic of the counts: {mu} nodes, "
           f"{per_surface} per surface, sweep total 3*sum(m-i)(m-j) = mu, e_ij = p+q-1")
    # cross-check of the ruling signs with the norm identity of nodal link norms,
    # Theorem 1, polarized: n.n' = v.v' - (C.C')_{B_s}, where v = (sum c) h^2,
    # h^2.h^2 = 3, and on B_s = D cap D' one has C_ij^2 = 6m-3m^2, C_ij.C_kl = 3m
    # if exactly one index agrees and 0 otherwise.  Also the parity rule of
    # nodal link norms, Proposition 6: sum n_x = (m+1) deg v mod 2, deg v = 3 sum c.
    rng = random.Random(5)
    norm_ok = parity_ok = True
    for m in range(2, 9):
        for _ in range(20):
            C = [[rng.randint(-6, 6) for _ in range(m)] for _ in range(m)]
            vals = full_matrix_values(m, C)
            lhs = 3 * sum(x * x for x in vals)
            cells = [(i, j) for i in range(m) for j in range(m)]
            tot = sum(C[i][j] for i, j in cells)
            cc = 0
            for (i, j) in cells:
                for (k, l) in cells:
                    if (i, j) == (k, l):
                        w = 6 * m - 3 * m * m
                    elif i == k or j == l:
                        w = 3 * m
                    else:
                        w = 0
                    cc += C[i][j] * C[k][l] * w
            norm_ok &= lhs == 3 * tot * tot - cc
            parity_ok &= (3 * sum(vals)) % 2 == ((m + 1) * 3 * tot) % 2
    ok(norm_ok and parity_ok,
       "ruling signs agree with the polarized norm identity, m <= 8 (parity rule "
       "also holds; it is insensitive to signs)")
    # h^1(I_Z(p+q-1)) = 1 for a complete intersection Z of type (p,q) on a cubic
    # surface, via Koszul: 3pq = h0(O_S(p+q-1)) - h0(O_S(p-1)) - h0(O_S(q-1)) + 1
    h0 = lambda e: comb(e + 3, 3) - comb(e, 3) if e >= 0 else 0
    good = all(3 * p_ * q_ == h0(p_ + q_ - 1) - h0(p_ - 1) - h0(q_ - 1) + 1
               for p_ in range(1, 30) for q_ in range(1, 30))
    ok(good, "Koszul count gives h^1 = 1 for every CI of type (p,q), p,q < 30, on a cubic surface")


# ---------------------------------------------------------------------------
# Part B: the stacked doubling scheme

def scheme(a):
    """Return the list of forms (as labels (i,i',j,j')) of the stacked scheme and
    the value matrix computed by forward substitution."""
    C = {}
    for t in range(a + 1):
        C[(0, t)] = 0
        C[(t, 0)] = 0
    chosen = []

    def setcell(cell, label, value):
        assert cell not in C, cell
        C[cell] = value
        chosen.append((cell, label))

    passes = a // 2
    q_max = a // 3
    for p_ in range(1, passes + 1):
        r, rr = 2 * p_ - 1, 2 * p_
        cols = list(range(1, a + 1)) if p_ % 2 == 1 else list(range(a, 0, -1))
        for pos in range(1, a + 1):
            col = cols[pos - 1]
            if pos == 1:
                if p_ == 1:
                    C[(r, col)] = 1  # the free parameter t = 1
                else:
                    rp = 2 * p_ - 3
                    setcell((r, col), (rp, r, 0, col), C[(rp, col)])
                setcell((rr, col), (0, rr, 0, col), 0)
                continue
            prev = cols[pos - 2]
            kind = pos % 3  # 1: w-provider, 2: z-provider, 0: doubler
            if pos > 3 * q_max:
                kind = 1
            if kind == 1:
                setcell((r, col), (0, r, min(prev, col), max(prev, col)), C[(r, prev)])
                setcell((rr, col), (0, rr, 0, col), 0)
            elif kind == 2:
                setcell((r, col), (0, r, min(prev, col), max(prev, col)), C[(r, prev)])
                setcell((rr, col), (r, rr, 0, col), C[(r, col)])
            else:
                cz = cols[pos - 2]  # z-provider
                cw = cols[pos - 3]  # w-provider
                setcell((rr, col), (0, rr, min(cz, col), max(cz, col)), C[(rr, cz)])
                w = C[(r, cw)] - C[(rr, cw)]
                setcell((r, col), (r, rr, min(cw, col), max(cw, col)), C[(rr, col)] + w)
    if a % 2 == 1:
        for col in range(1, a + 1):
            setcell((a, col), (0, a, 0, col), 0)
    c = [C[(r, j)] for r in range(1, a + 1) for j in range(1, a + 1)]
    return chosen, c


def part_B():
    print("Part B: the stacked doubling circuits")
    for a in range(2, 14):
        forms = rect_forms(a)
        idx = {lab: v for lab, v in forms}
        chosen, c = scheme(a)
        n = a * a
        # every chosen form vanishes at c and has coefficient +-1 at its new cell
        vanish = all(sum(s * c[k] for k, s in idx[lab].items()) == 0 for _, lab in chosen)
        coeff = all(abs(idx[lab].get((cell[0] - 1) * a + cell[1] - 1, 0)) == 1
                    for cell, lab in chosen)
        rk = rank_mod([dense(idx[lab], n) for _, lab in chosen], n)
        circ, vals = is_circuit(a, forms, c)
        E = max(abs(x) for x in vals)
        target = 2 ** ((a // 2) * (a // 3))
        cellmax = max(abs(x) for x in c)
        norm2 = 3 * sum(x * x for x in vals)
        ok(len(chosen) == n - 1 and vanish and coeff and rk == n - 1 and circ and
           cellmax == target and E >= target,
           f"m={a+1}: {n-1} triangular forms, primitive circuit, largest cell 2^{(a//2)*(a//3)}"
           f" = {target}, largest entry {E}, |n|^2 = {norm2}")


# ---------------------------------------------------------------------------
# Part C: exhaustive m = 3 and certified search records for m = 4, 5, 6

RECORDS = {
    3: [[2, 0, 2], [2, 1, 1], [3, 1, 2]],
    4: [[-1, -1, 0, -1], [0, -2, -1, -1], [-1, -3, 4, -1], [3, 0, 4, 2]],
    5: [[-10, -10, -5, -9, -8], [0, -13, -8, -11, -11], [-9, -4, -8, -8, -8],
        [-5, 0, 0, -11, 0], [-9, 0, -4, -9, 2]],
}
RECORD_E = {3: 3, 4: 7, 5: 22}


def all_hyperplanes(a):
    """All hyperplanes spanned by rectangle forms, by closing flats rank by rank.
    The closure of a flat is computed from a basis of its annihilator mod p."""
    forms = rect_forms(a)
    n = a * a
    V = [[x % P for x in dense(v, n)] for _, v in forms]
    N = len(V)

    def rref(rows):
        rows = [list(r) for r in rows]
        piv = []
        r = 0
        for c in range(n):
            p_ = None
            for i in range(r, len(rows)):
                if rows[i][c]:
                    p_ = i
                    break
            if p_ is None:
                continue
            rows[r], rows[p_] = rows[p_], rows[r]
            inv = pow(rows[r][c], P - 2, P)
            rows[r] = [(x * inv) % P for x in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][c]:
                    f = rows[i][c]
                    rows[i] = [(x - f * y) % P for x, y in zip(rows[i], rows[r])]
            piv.append(c)
            r += 1
        return rows[:r], piv

    def closure(idxs):
        rows, piv = rref([V[i] for i in idxs])
        free = [c for c in range(n) if c not in piv]
        ann = []
        for fc in free:
            x = [0] * n
            x[fc] = 1
            for i, c in enumerate(piv):
                x[c] = (-rows[i][fc]) % P
            ann.append(x)
        return frozenset(i for i in range(N)
                         if all(sum(u * w for u, w in zip(V[i], z)) % P == 0 for z in ann))

    def basis_of(fl):
        basis = []
        for i in sorted(fl):
            if len(rref([V[j] for j in basis] + [V[i]])[1]) > len(basis):
                basis.append(i)
        return basis

    level = {closure([i]) for i in range(N)}
    for rk in range(2, n):
        nxt = set()
        for fl in level:
            basis = basis_of(fl)
            for i in range(N):
                if i not in fl:
                    nxt.add(closure(basis + [i]))
        level = nxt
    out = []
    for fl in level:
        out.append(exact_normal([dense(forms[i][1], n) for i in basis_of(fl)], n))
    return forms, out


def part_C(exhaustive4=False):
    print("Part C: small grids")
    forms, normals = all_hyperplanes(2)
    E = max(max(abs(x) for x in values(forms, c)) for c in normals)
    ok(len(normals) == 15 and E == 1,
       "m=3: all 15 grid circuits enumerated; every entry is 0 or +-1")
    for a, rows in RECORDS.items():
        forms = rect_forms(a)
        c = [x for row in rows for x in row]
        circ, vals = is_circuit(a, forms, c)
        E = max(abs(x) for x in vals)
        ok(circ and E == RECORD_E[a],
           f"m={a+1}: search record is a primitive circuit with largest entry {E}")
    if exhaustive4:
        forms, normals = all_hyperplanes(3)
        dist = {}
        for c in normals:
            e = max(abs(x) for x in values(forms, c))
            dist[e] = dist.get(e, 0) + 1
        print("info  m=4: number of grid circuits by largest entry:", sorted(dist.items()))
        ok(len(normals) == 4501 and max(dist) == 3,
           f"m=4: exhaustive enumeration of {len(normals)} circuits, maximum entry 3")


# ---------------------------------------------------------------------------
# Part D: the node scheme of an explicit grid section and h^1(I_Sigma(2m-3))

def kernel_2(rows):
    """Integral basis of the 2-dim kernel of a 4x6 integer matrix of rank 4."""
    M = [[Fraction(x) for x in r] for r in rows]
    n = 6
    piv = []
    r = 0
    for c in range(n):
        p_ = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                p_ = i
                break
        if p_ is None:
            continue
        M[r], M[p_] = M[p_], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    assert len(free) == 2
    out = []
    for fc in free:
        x = [Fraction(0)] * n
        x[fc] = Fraction(1)
        for i, c in enumerate(piv):
            x[c] = -M[i][fc]
        L = 1
        for q in x:
            L = L * q.denominator // gcd(L, q.denominator)
        out.append([int(q * L) for q in x])
    return out


def bin_mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g):
                out[i + j] += x * y
    return out


def monomials(deg, nvar=6):
    out = []

    def rec(i, left, cur):
        if i == nvar - 1:
            out.append(tuple(cur + [left]))
            return
        for e in range(left, -1, -1):
            rec(i + 1, left - e, cur + [e])
    rec(0, deg, [])
    return out


def restrict(poly, P0, P1):
    """poly: dict exponent-tuple -> coeff.  Returns coefficients in s of
    poly(s*P0 + P1) (t = 1), lowest degree first."""
    lin = [[P1[k], P0[k]] for k in range(6)]
    cache = {}

    def power(k, e):
        if (k, e) not in cache:
            out = [1]
            for _ in range(e):
                out = bin_mul(out, lin[k])
            cache[(k, e)] = out
        return cache[(k, e)]
    total = [0]
    for mon, coef in poly.items():
        term = [coef]
        for k, e in enumerate(mon):
            if e:
                term = bin_mul(term, power(k, e))
        if len(term) > len(total):
            total += [0] * (len(term) - len(total))
        for i, x in enumerate(term):
            total[i] += x
    return total


def poly_rem_mod(f, g, p=P):
    """Remainder of f modulo g (lists, lowest degree first) over F_p."""
    f = [x % p for x in f]
    g = [x % p for x in g]
    while g and g[-1] == 0:
        g.pop()
    dg = len(g) - 1
    inv = pow(g[-1], p - 2, p)
    for i in range(len(f) - 1, dg - 1, -1):
        if f[i]:
            q = f[i] * inv % p
            for j in range(dg + 1):
                f[i - dg + j] = (f[i - dg + j] - q * g[j]) % p
    return (f[:dg] + [0] * dg)[:dg]


def resultant_int(f, g):
    """Resultant of two integer polynomials (lowest degree first) via Sylvester."""
    while f and f[-1] == 0:
        f = f[:-1]
    while g and g[-1] == 0:
        g = g[:-1]
    df, dg = len(f) - 1, len(g) - 1
    N = df + dg
    rows = []
    for i in range(dg):
        row = [0] * N
        for j, x in enumerate(reversed(f)):
            row[i + j] = x
        rows.append(row)
    for i in range(df):
        row = [0] * N
        for j, x in enumerate(reversed(g)):
            row[i + j] = x
        rows.append(row)
    M = [[Fraction(x) for x in r] for r in rows]
    det = Fraction(1)
    for c in range(N):
        p_ = None
        for i in range(c, N):
            if M[i][c] != 0:
                p_ = i
                break
        if p_ is None:
            return 0
        if p_ != c:
            M[c], M[p_] = M[p_], M[c]
            det = -det
        det *= M[c][c]
        for i in range(c + 1, N):
            if M[i][c] != 0:
                f_ = M[i][c] / M[c][c]
                M[i] = [x - f_ * y for x, y in zip(M[i], M[c])]
    return int(det)


def part_D(ms=(3, 4, 5)):
    print("Part D: explicit grid sections on the Fermat cubic fourfold")
    rng = random.Random(20261230)
    F = {}
    for k in range(6):
        e = [0] * 6
        e[k] = 3
        F[tuple(e)] = 1
    for m in ms:
        # general-looking integral linear forms f_1..f_m, g_1..g_m
        while True:
            fs = [[rng.randint(-4, 4) for _ in range(6)] for _ in range(m)]
            gs = [[rng.randint(-4, 4) for _ in range(6)] for _ in range(m)]
            if all(rank_mod(list(S), 6) == len(S) for S in combinations(fs + gs, 5)) and \
               all(rank_mod(list(S), 6) == 6 for S in combinations(fs + gs, 6)):
                break
        dot = lambda l, x: sum(u * v for u, v in zip(l, x))
        d = 2 * m - 3
        mons = monomials(d)
        rows = []
        lines = 0
        generic = True
        for (i, ip) in combinations(range(m), 2):
            for (j, jp) in combinations(range(m), 2):
                P0, P1 = kernel_2([fs[i], fs[ip], gs[j], gs[jp]])
                # make F(P0) != 0 mod p so that F|_L has degree 3 in s
                if sum(x ** 3 for x in P0) % P == 0:
                    P0 = [x + y for x, y in zip(P0, P1)]
                FL = restrict(F, P0, P1)
                assert len(FL) == 4 and FL[3] % P != 0
                # transversality: F|_L has three distinct roots
                dFL = [FL[1], 2 * FL[2], 3 * FL[3]]
                generic &= resultant_int(FL, dFL) != 0
                # the other forms do not vanish at the nodes on L: U(x)V(x) != 0
                for k in range(m):
                    if k not in (i, ip):
                        generic &= resultant_int(FL, [dot(fs[k], P1), dot(fs[k], P0)]) != 0
                    if k not in (j, jp):
                        generic &= resultant_int(FL, [dot(gs[k], P1), dot(gs[k], P0)]) != 0
                lines += 1
                block = [[0] * len(mons) for _ in range(3)]
                for col, mon in enumerate(mons):
                    rem = poly_rem_mod(restrict({mon: 1}, P0, P1), FL)
                    for t in range(3):
                        block[t][col] = rem[t]
                rows.extend(block)
        mu = 3 * lines
        rk = rank_mod(rows, len(mons))
        h1 = mu - rk
        ok(generic and lines == comb(m, 2) ** 2 and h1 == (m - 1) ** 2,
           f"m={m}: {mu} nodes on {lines} lines, all transverse with U V != 0; "
           f"h^1(I_Sigma({d})) <= {mu} - rank = {h1} = (m-1)^2 (rank mod p over S_{d})")


# ---------------------------------------------------------------------------
# Part E: the Cauchy-Binet bound and the growth table

def part_E():
    print("Part E: Cauchy-Binet bound and growth table")
    rng = random.Random(7)
    good = True
    for trial in range(60):
        N = rng.randint(4, 8)
        dlt = rng.randint(2, N - 1)
        B = [[rng.randint(-3, 3) for _ in range(N)] for _ in range(dlt)]
        if rank_mod(B, N) < dlt:
            continue
        gram = [[sum(x * y for x, y in zip(u, v)) for v in B] for u in B]
        G = [[Fraction(x) for x in r] for r in gram]
        det = Fraction(1)
        for c in range(dlt):
            p_ = next(i for i in range(c, dlt) if G[i][c] != 0)
            if p_ != c:
                G[c], G[p_] = G[p_], G[c]
                det = -det
            det *= G[c][c]
            for i in range(c + 1, dlt):
                f_ = G[i][c] / G[c][c]
                G[i] = [x - f_ * y for x, y in zip(G[i], G[c])]
        # every circuit: choose dlt-1 coordinates forced to vanish
        for Z in combinations(range(N), dlt - 1):
            # vectors x^T B vanishing on Z: kernel of B restricted to columns Z
            sub = [[B[r][z] for r in range(dlt)] for z in Z]
            coef = exact_normal(sub, dlt)
            if coef is None:
                continue
            v = [sum(coef[r] * B[r][k] for r in range(dlt)) for k in range(N)]
            g = 0
            for x in v:
                g = gcd(g, x)
            if g == 0:
                continue
            nrm = sum((x // g) ** 2 for x in v)
            maxminor = 0
            for J in combinations(range(N), dlt):
                sub = [[Fraction(B[r][k]) for k in J] for r in range(dlt)]
                dd = Fraction(1)
                for cc in range(dlt):
                    p2 = next((i for i in range(cc, dlt) if sub[i][cc] != 0), None)
                    if p2 is None:
                        dd = Fraction(0)
                        break
                    if p2 != cc:
                        sub[cc], sub[p2] = sub[p2], sub[cc]
                        dd = -dd
                    dd *= sub[cc][cc]
                    for i in range(cc + 1, dlt):
                        f2 = sub[i][cc] / sub[cc][cc]
                        sub[i] = [x - f2 * y for x, y in zip(sub[i], sub[cc])]
                maxminor = max(maxminor, abs(dd))
            good &= nrm <= det and max(abs(x // g) for x in v) <= maxminor
    ok(good, "random lattices: every circuit vector satisfies |n|^2 <= det Gram and "
       "|n_x| <= max |maximal minor|")
    print("info  log2 lower bounds: this note floor((m-1)/2)*floor((m-1)/3);"
          " predecessor (degenerate interpolation, Cor. 9) log2 of its bound")
    import math
    for m in (4, 7, 10, 21, 40, 100, 1000):
        new = ((m - 1) // 2) * ((m - 1) // 3)
        old = float("nan")
        if m >= 10:
            b = m // 2
            old = math.log2(b * (b - 2))
        if m >= 21:
            t = (m + 3) // 8
            old = max(old, math.log2(2 * t + 1) + (t - 2) * math.log2(2 * t))
        print(f"info  m={m}: new {new}, predecessor {old:.1f}")


def main():
    exhaustive4 = "--exhaustive4" in sys.argv
    random.seed(1)
    part_A()
    part_B()
    part_C(exhaustive4)
    part_D()
    part_E()
    if FAILED:
        print(f"{len(FAILED)} check(s) FAILED")
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
