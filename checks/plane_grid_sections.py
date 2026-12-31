#!/usr/bin/env python3
"""Exact checks for research/plane-grid-circuits.md.

Run from the repository root:

    python3 -B checks/plane_grid_sections.py     # about thirty seconds

It imports helpers from checks/grid_sections.py (same directory).

Coefficient fields.  Parts A-D are exact integer and rational arithmetic.
Ranks of integer matrices are computed modulo the prime p = 2147483629; a rank
modulo p is a lower bound for the rank over Q, and every corank-one claim
comes with an explicit integral kernel vector, so those ranks are exact.
Part D enumerates the m = 3 circuits from exact rational kernels; skipping
4-subsets of rank < 4 modulo p is exact because every 4 x 4 minor of these
forms with entries 0, +-1 is at most 2^4 < p (Hadamard).
Part E works with integral data on the Fermat cubic and with polynomials over
F_p.  A rank modulo p is a lower bound for the rank over Q, which is the
direction that bounds h^1 and the defect from above.  A polynomial over Z
that is coprime to the node polynomial modulo p (with the leading coefficient
of the node polynomial a unit mod p) is coprime to it over Q.

Model.  X is a smooth cubic fourfold containing a plane P.  The plane-grid
section is D = X cap V(f_1...f_m + g_1...g_m) with f_1, g_1 vanishing on P and
the other forms general.  The cell (1,1) of the grid surface S_11 = X cap
V(f_1,g_1) splits as P + Q with Q a quadric surface.  Coordinates: the m x m
matrix c with cell (1,1) read as c_P, plus one extra coordinate c_Q.  Link
entries:
    rectangle not through (1,1):   R(c)            at 3 nodes,
    rectangle through (1,1):       R with c_P      at 1 node (on P),
                                   R with c_Q      at 2 nodes (on Q),
    conic form:                    c_P - c_Q       at 2m+2 nodes (on P cap Q).
In the code the border-zero normalization uses index 0 as border, and the
special cell is the free cell (1,1); the extra coordinate c_Q is the last one.

Expected output: five part headers, 35 lines starting with "ok", 3 lines
starting with "info", and "all checks passed".  The script exits with status
1 if any check fails.
"""

import sys
import random
from math import comb, gcd
from itertools import combinations

import grid_sections as gs

P = gs.P
FAILED = []


def ok(cond, msg):
    if cond:
        print("ok   ", msg)
    else:
        print("FAIL ", msg)
        FAILED.append(msg)


# ---------------------------------------------------------------------------
# the extended forms

def ext_forms(a):
    """Forms on the a*a free border-zero cells plus c_Q (index a*a).
    The free cell (1,1) has index 0 and carries c_P.
    Returns a list of (label, sparse dict, number of nodes)."""
    n = a * a
    out = []
    pairs = [(i, ip) for i in range(a + 1) for ip in range(i + 1, a + 1)]
    for (i, ip) in pairs:
        for (j, jp) in pairs:
            corners = ((i, j, 1), (ip, j, -1), (i, jp, -1), (ip, jp, 1))
            special = any((x, y) == (1, 1) for x, y, _ in corners)

            def build(useQ):
                v = {}
                for (x, y, s) in corners:
                    if x > 0 and y > 0:
                        k = (x - 1) * a + (y - 1)
                        if (x, y) == (1, 1) and useQ:
                            k = n
                        v[k] = v.get(k, 0) + s
                return v
            if special:
                out.append((("P", i, ip, j, jp), build(False), 1))
                out.append((("Q", i, ip, j, jp), build(True), 2))
            else:
                out.append((("R", i, ip, j, jp), build(False), 3))
    return out


def conic_form(a):
    return {0: 1, a * a: -1}


def ext_data(a, c):
    """Values of all forms at c (length a*a+1), the conic value t,
    |n|^2 and the largest entry."""
    m = a + 1
    forms = ext_forms(a)
    vals = [sum(s * c[k] for k, s in v.items()) for _, v, _ in forms]
    t = c[0] - c[a * a]
    norm2 = sum(mult * x * x for (_, _, mult), x in zip(forms, vals)) + (2 * m + 2) * t * t
    E = max([abs(x) for x in vals] + [abs(t)])
    return forms, vals, t, norm2, E


def is_ext_circuit(a, c):
    n = a * a + 1
    forms, vals, t, norm2, E = ext_data(a, c)
    zero = [gs.dense(v, n) for (_, v, _), x in zip(forms, vals) if x == 0]
    if t == 0:
        zero.append(gs.dense(conic_form(a), n))
    g = 0
    for x in vals + [t]:
        g = gcd(g, x)
    return any(c) and g == 1 and gs.rank_mod(zero, n) == n - 1


def extend(a, c):
    """Transfer of a grid circuit c (border-zero, length a*a) with c[0] != 0:
    c_P = c_11 and c_Q chosen so that the Q-version of the border rectangle
    R(0,1;0,1), whose value is c_11, vanishes, i.e. c_Q = 0."""
    return list(c) + [0]


# ---------------------------------------------------------------------------
# Part A: rank of the extended lattice and the bookkeeping of the proof

def part_A():
    print("Part A: rank of the plane-grid lattice and the counts of Theorem 1")
    for m in range(2, 9):
        a = m - 1
        # full coordinates: m*m cells (cell (0,0) is c_P) plus c_Q
        N = m * m + 1
        rows = []
        mults = []
        for i, ip in combinations(range(m), 2):
            for j, jp in combinations(range(m), 2):
                corners = ((i, j, 1), (ip, j, -1), (i, jp, -1), (ip, jp, 1))
                special = any((x, y) == (0, 0) for x, y, _ in corners)
                for useQ in ((False, True) if special else (False,)):
                    row = [0] * N
                    for x, y, s in corners:
                        k = x * m + y
                        if (x, y) == (0, 0) and useQ:
                            k = m * m
                        row[k] += s
                    rows.append(row)
                    mults.append(2 if useQ else (1 if special else 3))
        crow = [0] * N
        crow[0], crow[m * m] = 1, -1
        rows.append(crow)
        mults.append(2 * m + 2)
        rk = gs.rank_mod(rows, N)
        # kernel: additive matrices r_i + s_j with c_P = c_Q = r_1 + s_1
        kern = []
        for i in range(m):
            v = [1 if r == i else 0 for r in range(m) for _ in range(m)] + [1 if i == 0 else 0]
            kern.append(v)
        for j in range(1, m):
            v = [1 if col == j else 0 for _ in range(m) for col in range(m)] + [0]
            kern.append(v)
        kern_ok = all(sum(x * y for x, y in zip(r, v)) == 0 for r in rows for v in kern)
        kern_ok &= gs.rank_mod(kern, N) == 2 * m - 1
        mu = sum(mults)
        on_P = (m - 1) ** 2 + 2 * m + 2
        ok(rk == (m - 1) ** 2 + 1 and kern_ok and mu == 3 * comb(m, 2) ** 2 + 2 * m + 2
           and on_P == m * m + 3,
           f"m={m}: rank {(m-1)**2+1} = (m-1)^2+1 (kernel = additive matrices with c_P = c_Q, "
           f"2m-1 independent); mu = 3 C(m,2)^2 + 2m+2 = {mu}; nodes on P = m^2+3")

    # residual sweep, piece on S_11 = P + Q: Hilbert-Burch value on P and the
    # Koszul value on Q, as Hilbert-function arithmetic
    def h0P2(e):
        return comb(e + 2, 2) if e >= 0 else 0

    def h0Q(e):
        return (e + 1) ** 2 if e >= 0 else 0
    hb = True
    kq = True
    for m in range(2, 41):
        e = 2 * m - 3
        # 0 -> O(-2m) + O(-m-3) -> O(-m-1)^3 -> I -> 0 on P^2:
        # h^0(I(e)) = 3 h^0(O(e-m-1)) - h^0(O(e-2m)) - h^0(O(e-m-3)) when
        # H^1 of the kernel vanishes (always on P^2); h^1(I(e)) = |Sigma_P| - h^0(O(e)) + h^0(I(e))
        h0I = 3 * h0P2(e - m - 1) - h0P2(e - 2 * m) - h0P2(e - m - 3)
        # Serre duality on P^2: h^2(O(k)) = h^0(O(-3-k))
        h2 = lambda k: h0P2(-3 - k)
        h1_resolution = (h2(e - 2 * m) + h2(e - m - 3)) - 3 * h2(e - m - 1) \
            if h2(e - m - 1) == 0 else None
        h1 = (m * m + 3) - h0P2(e) + h0I
        expected = 1 + h0P2(3 - m)
        hb &= h1 == expected and h1_resolution == expected
        # complete intersection of type (m-1,m-1) on a smooth quadric, degree 2m-4
        h0IQ = 2 * h0Q(m - 3) - h0Q(-2)
        kq &= 2 * (m - 1) ** 2 - h0Q(2 * m - 4) + h0IQ == 1
    ok(hb, "m=2..40: Hilbert-Burch on P gives h^1(I_{Sigma_P}(2m-3)) = 1 + h^0(O(3-m)), "
           "i.e. 1 for m >= 4 and 2 for m = 3")
    ok(kq, "m=2..40: Koszul on Q gives h^1(I_Gamma(2m-4)) = 1 for the CI of type (m-1,m-1)")
    # total sweep: 2 (or 3) on S_11 plus 1 on each other S_ij, 1 <= i,j <= m-1
    ok(all((1 + 1 + (1 if m == 3 else 0)) + ((m - 1) ** 2 - 1) ==
           (m - 1) ** 2 + 1 + (1 if m == 3 else 0) for m in range(3, 41)),
       "sweep total: delta_B <= (m-1)^2+1 for m >= 4 and <= 6 for m = 3")


# ---------------------------------------------------------------------------
# Part B: signs against the polarized norm identity

def part_B():
    print("Part B: ruling signs against the norm identity of nodal link norms, Theorem 1")
    rng = random.Random(31)

    def check(m, conic_same):
        good = True
        for _ in range(25):
            C = [[rng.randint(-5, 5) for _ in range(m)] for _ in range(m)]
            cP, cQ = rng.randint(-5, 5), rng.randint(-5, 5)
            sq = 0
            lin_ = 0
            for i, ip in combinations(range(m), 2):
                for j, jp in combinations(range(m), 2):
                    corners = [(i, j, 1), (ip, j, -1), (i, jp, -1), (ip, jp, 1)]
                    if any((x, y) == (0, 0) for x, y, _ in corners):
                        def val(z):
                            return sum(s * (z if (x, y) == (0, 0) else C[x][y])
                                       for x, y, s in corners)
                        sq += val(cP) ** 2 + 2 * val(cQ) ** 2
                        lin_ += val(cP) + 2 * val(cQ)
                    else:
                        v = sum(s * C[x][y] for x, y, s in corners)
                        sq += 3 * v * v
                        lin_ += 3 * v
            t = cP + cQ if conic_same else cP - cQ
            sq += (2 * m + 2) * t * t
            lin_ += (2 * m + 2) * t
            items = [(("S", i, j), C[i][j]) for i in range(m) for j in range(m)
                     if (i, j) != (0, 0)] + [(("P",), cP), (("Q",), cQ)]

            def inter(u, w):
                # intersection numbers of the curves u cap D' on B_s = D cap D'
                if u[0] == "S" and w[0] == "S":
                    if u == w:
                        return 6 * m - 3 * m * m
                    return 3 * m if (u[1] == w[1] or u[2] == w[2]) else 0
                if u[0] == "S":
                    u, w = w, u
                if w[0] == "S":
                    if w[1] != 0 and w[2] != 0:
                        return 0
                    return m if u[0] == "P" else 2 * m
                if u == w:
                    return -m * m if u[0] == "P" else 2 * m - 2 * m * m
                return 2 * m
            Bs = sum(cu * cw * inter(u, w) for u, cu in items for w, cw in items)
            A = sum(C[i][j] for i in range(m) for j in range(m) if (i, j) != (0, 0)) + cQ
            tt = cP - cQ
            v2 = 3 * A * A + 2 * A * tt + 3 * tt * tt   # (A h^2 + tt P)^2
            good &= v2 == Bs + sq
            # parity rule of nodal link norms, Proposition 6: sum n = (m+1) deg v mod 2
            good &= (lin_ - (m + 1) * (3 * A + tt)) % 2 == 0
        return good
    opp = all(check(m, False) for m in range(2, 9))
    same = any(check(m, True) for m in range(2, 9))
    ok(opp and not same,
       "m=2..8: (f_*y)^2 = (y|B_s)^2 + |n|^2 holds with opposite rulings for P and Q at "
       "the conic nodes and fails with equal rulings")
    # the curve self-intersections used above, from c_1(N_{S/X}) and adjunction:
    # deg N_{C/B_s} = (c_1(N_{S/X}) - m h).(m h)|_S
    good = all((0 - m) * m * 1 == -m * m and (1 - m) * m * 2 == 2 * m - 2 * m * m and
               (2 - m) * m * 3 == 6 * m - 3 * m * m for m in range(1, 50))
    ok(good, "curve self-intersections -m^2, 2m-2m^2, 6m-3m^2 from c_1(N) = 0, h, 2h "
             "for the plane, the quadric and the cubic surfaces")
    # P^2 = 3, Q^2 = 4, P.Q = -2 and the plane numbers through the norm identity
    ok(all(3 == -m * m + (m * m + 3) for m in range(1, 50)) and
       all(4 == (2 * m - 2 * m * m) + 2 * (m - 1) ** 2 + 2 * m + 2 for m in range(1, 50)),
       "P^2 = C_P^2 + (m^2+3) and Q^2 = C_Q^2 + 2(m-1)^2 + 2m+2 for all m")


# ---------------------------------------------------------------------------
# Part C: the transfer of grid circuits (Theorem 3)

def part_C():
    print("Part C: grid circuits transferred to circuits with nonzero class")
    for a in range(3, 14):
        m = a + 1
        _, c = gs.scheme(a)
        forms = gs.rect_forms(a)
        circ, vals = gs.is_circuit(a, forms, c)
        Eg = max(abs(x) for x in vals)
        ce = extend(a, c)
        circ2 = is_ext_circuit(a, ce)
        _, v2, t, norm2, E = ext_data(a, ce)
        target = 2 ** ((a // 2) * (a // 3))
        ok(c[0] == 1 and circ and circ2 and t == 1 and E >= Eg >= target,
           f"m={m}: stacked circuit, c_P = 1, c_Q = 0, class (sum c - 1) h^2 + P; "
           f"largest entry {E} >= 2^{(a//2)*(a//3)}, |n|^2 = {norm2}")
    for a, rows in gs.RECORDS.items():
        m = a + 1
        c = [x for row in rows for x in row]
        forms = gs.rect_forms(a)
        circ, vals = gs.is_circuit(a, forms, c)
        Eg = max(abs(x) for x in vals)
        # move a cell with c != 0 to (1,1): permute rows and columns 1..a
        r0, j0 = next((r, j) for r in range(a) for j in range(a) if c[r * a + j] != 0)
        rperm = [r0] + [r for r in range(a) if r != r0]
        jperm = [j0] + [j for j in range(a) if j != j0]
        cp = [c[rperm[r] * a + jperm[j]] for r in range(a) for j in range(a)]
        circp, valsp = gs.is_circuit(a, forms, cp)
        ce = extend(a, cp)
        circ2 = is_ext_circuit(a, ce)
        _, v2, t, norm2, E = ext_data(a, ce)
        ok(circ and circp and circ2 and t != 0 and E >= Eg == gs.RECORD_E[a],
           f"m={m}: search record (entry {Eg}) transferred: circuit with nonzero class, "
           f"t = {t}, largest entry {E}")


# ---------------------------------------------------------------------------
# Part D: exhaustive m = 3

def part_D():
    print("Part D: all circuits of the plane-grid model for m = 3")
    a = 2
    n = a * a + 1
    forms = ext_forms(a)
    V = [gs.dense(v, n) for _, v, _ in forms] + [gs.dense(conic_form(a), n)]
    normals = set()
    for S in combinations(range(len(V)), n - 1):
        rows = [V[i] for i in S]
        if gs.rank_mod(rows, n) == n - 1:
            c = gs.exact_normal(rows, n)
            for x in c:
                if x:
                    if x < 0:
                        c = [-y for y in c]
                    break
            normals.add(tuple(c))
    dist = {}
    good = True
    for c in normals:
        good &= is_ext_circuit(a, list(c))
        _, vals, t, norm2, E = ext_data(a, list(c))
        key = (E, t != 0)
        dist[key] = dist.get(key, 0) + 1
    print("info  m=3: circuits by (largest entry, nonzero class):", sorted(dist.items()))
    ok(good and len(normals) == 39 and dist.get((2, True)) == 10 and
       dist.get((2, False)) is None and max(k[0] for k in dist) == 2,
       "m=3: 39 circuits; largest entry 2, attained by 10 circuits, all with c_P != c_Q")
    c = [1, 1, 1, 2, 0]
    _, vals, t, norm2, E = ext_data(a, c)
    ok(is_ext_circuit(a, c) and E == 2 and t == 1 and norm2 == 38,
       "m=3: (c_11, c_12, c_21, c_22; c_Q) = (1, 1, 1, 2; 0) is a circuit with entry 2 "
       "at the three nodes of a line off the 3-space, t = 1, |n|^2 = 38")


# ---------------------------------------------------------------------------
# Part E: an explicit plane-grid section on the Fermat cubic

def utrim(f):
    f = [x % P for x in f]
    while f and f[-1] == 0:
        f.pop()
    return f


def uadd(f, g):
    n = max(len(f), len(g))
    return utrim([(f[i] if i < len(f) else 0) + (g[i] if i < len(g) else 0) for i in range(n)])


def uscale(f, c):
    return utrim([x * c for x in f])


def umul(f, g):
    if not f or not g:
        return []
    out = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g):
                out[i + j] = (out[i + j] + x * y) % P
    return utrim(out)


def udivmod(f, g):
    f = list(utrim(f))
    g = utrim(g)
    q = [0] * max(0, len(f) - len(g) + 1)
    inv = pow(g[-1], P - 2, P)
    for i in range(len(f) - len(g), -1, -1):
        cf = f[i + len(g) - 1] * inv % P
        q[i] = cf
        if cf:
            for j, y in enumerate(g):
                f[i + j] = (f[i + j] - cf * y) % P
    return utrim(q), utrim(f[:len(g) - 1])


def urem(f, g):
    return udivmod(f, g)[1]


def ugcd(f, g):
    f, g = utrim(f), utrim(g)
    while g:
        f, g = g, urem(f, g)
    return f


def coprime(f, g):
    return len(ugcd(f, g)) == 1


def uinv_mod(a_, phi):
    r0, r1 = utrim(phi), urem(a_, phi)
    s0, s1 = [], [1]
    while r1:
        q, r = udivmod(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, uadd(s0, uscale(umul(q, s1), -1))
    if len(r0) != 1:
        return None
    return urem(uscale(s0, pow(r0[0], P - 2, P)), phi)


def uderiv(f):
    return utrim([i * f[i] for i in range(1, len(f))])


def ueval(f, t):
    r = 0
    for cf in reversed(f):
        r = (r * t + cf) % P
    return r


def interpolate(xs, ys):
    res = []
    for i in range(len(xs)):
        num = [1]
        den = 1
        for j in range(len(xs)):
            if j != i:
                num = umul(num, [(-xs[j]) % P, 1])
                den = den * (xs[i] - xs[j]) % P
        res = uadd(res, uscale(num, ys[i] * pow(den, P - 2, P)))
    return res


def det_mod(M):
    M = [[x % P for x in r] for r in M]
    n = len(M)
    d = 1
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c]), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d = d * M[c][c] % P
        inv = pow(M[c][c], P - 2, P)
        for i in range(c + 1, n):
            if M[i][c]:
                f = M[i][c] * inv % P
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[c])]
    return d % P


def pmul(a_, b_):
    out = {}
    for k1, v1 in a_.items():
        for k2, v2 in b_.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v}


def padd(a_, b_):
    out = dict(a_)
    for k, v in b_.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def lin(l):
    return {tuple(1 if i == k else 0 for i in range(6)): c for k, c in enumerate(l) if c}


def pdiff(a_, i):
    out = {}
    for k, v in a_.items():
        if k[i]:
            kk = list(k)
            kk[i] -= 1
            out[tuple(kk)] = out.get(tuple(kk), 0) + v * k[i]
    return out


def prod(ls):
    out = {tuple([0] * 6): 1}
    for l in ls:
        out = pmul(out, lin(l))
    return out


def restrict_param(poly, X):
    cache = {}

    def pw(k, e):
        if (k, e) not in cache:
            out = [1]
            for _ in range(e):
                out = umul(out, X[k])
            cache[(k, e)] = out
        return cache[(k, e)]
    total = []
    for mon, cf in poly.items():
        term = [cf % P]
        for k, e in enumerate(mon):
            if e:
                term = umul(term, pw(k, e))
        total = uadd(total, term)
    return total


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def det_int(M):
    from fractions import Fraction
    M = [[Fraction(x) for x in r] for r in M]
    n = len(M)
    d = Fraction(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            if M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return d


def plane_grid_example(m, seed):
    """Fermat cubic, plane P = V(x0+x1, x2+x3, x4+x5), f_1 = alpha.l, g_1 = beta.l."""
    rng = random.Random(seed)
    F = {}
    for k in range(6):
        e = [0] * 6
        e[k] = 3
        F[tuple(e)] = 1
    L = [[1, 1, 0, 0, 0, 0], [0, 0, 1, 1, 0, 0], [0, 0, 0, 0, 1, 1]]
    while True:
        ystar = [rng.randint(1, 6) for _ in range(3)]
        w = [y * y for y in ystar]
        r = [rng.randint(-5, 5) for _ in range(3)]
        gam = cross(w, r)
        if all(gam):
            break
    a0, b0 = cross(gam, [1, 2, 3]), cross(gam, [3, -1, 2])
    alpha = [2 * x + y for x, y in zip(a0, b0)]
    beta = [-x + 3 * y for x, y in zip(a0, b0)]
    gam = cross(alpha, beta)
    f1 = [sum(alpha[k] * L[k][i] for k in range(3)) for i in range(6)]
    g1 = [sum(beta[k] * L[k][i] for k in range(3)) for i in range(6)]
    while True:
        fs = [f1] + [[rng.randint(-4, 4) for _ in range(6)] for _ in range(m - 1)]
        gs_ = [g1] + [[rng.randint(-4, 4) for _ in range(6)] for _ in range(m - 1)]
        if all(gs.rank_mod(list(S), 6) == 4 for S in combinations(fs + gs_, 4)):
            break
    return F, L, ystar, gam, alpha, beta, fs, gs_


def part_E(cases=((3, 1013), (4, 1004), (5, 2005))):
    print("Part E: explicit plane-grid sections on the Fermat cubic (over F_p)")
    for m, seed in cases:
        F, L, ystar, gam, alpha, beta, fs, gs_ = plane_grid_example(m, seed)
        G = padd(prod(fs), prod(gs_))
        gradF = [pdiff(F, i) for i in range(6)]
        gradG = [pdiff(G, i) for i in range(6)]
        HF = [[pdiff(gradF[i], j) for j in range(6)] for i in range(6)]
        HG = [[pdiff(gradG[i], j) for j in range(6)] for i in range(6)]
        # the 3-space V(f_1,g_1): residual quadric Q = V(gamma.q) restricted to it
        # basis of V(f_1,g_1): the plane P (3 vectors) and one more vector
        Pb = [[1, -1, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0], [0, 0, 0, 0, 1, -1]]
        # a vector u with l(u) = gamma (then alpha.l(u) = beta.l(u) = 0)
        ub = [gam[0], 0, gam[1], 0, gam[2], 0]
        basis = Pb + [ub]
        qpolys = []
        for k in range(3):
            i0, i1 = 2 * k, 2 * k + 1
            q = {}
            for (e0, e1, cf) in ((2, 0, 1), (1, 1, -1), (0, 2, 1)):
                e = [0] * 6
                e[i0] += e0
                e[i1] += e1
                q[tuple(e)] = cf
            qpolys.append(q)
        gq = {}
        for k in range(3):
            gq = padd(gq, {kk: gam[k] * v for kk, v in qpolys[k].items()})
        # Gram matrix of gamma.q on the basis (symmetric bilinear form 2x2 trick)
        def evalp(poly, x):
            tot = 0
            for mon, cf in poly.items():
                term = cf
                for k, e in enumerate(mon):
                    term *= x[k] ** e
                tot += term
            return tot
        Gm = [[0] * 4 for _ in range(4)]
        for i in range(4):
            for j in range(4):
                s = [x + y for x, y in zip(basis[i], basis[j])]
                Gm[i][j] = evalp(gq, s) - evalp(gq, basis[i]) - evalp(gq, basis[j])
        # spot check at five points: F restricted to V(f_1,g_1) is t_3 * (gamma.q),
        # so the residual quadric is gamma.q
        Fres = True
        for coef in ([1, 2, 3, 1], [2, -1, 1, 3], [0, 1, -2, 5], [1, 1, 1, -1], [3, 0, 2, 7]):
            x = [sum(t * basis[b][k] for b, t in enumerate(coef)) for k in range(6)]
            Fres &= evalp(F, x) == coef[3] * evalp(gq, x)
            Fres &= sum(fs[0][k] * x[k] for k in range(6)) == 0 == sum(gs_[0][k] * x[k] for k in range(6))
        Qsmooth = det_int(Gm) != 0
        Csmooth = all(gam)
        groups = []
        for (i, ip) in combinations(range(m), 2):
            for (j, jp) in combinations(range(m), 2):
                P0, P1 = gs.kernel_2([fs[i], fs[ip], gs_[j], gs_[jp]])
                X = [utrim([P1[k], P0[k]]) for k in range(6)]
                phi = restrict_param(F, X)
                if len(phi) != 4:
                    P0 = [x + y for x, y in zip(P0, P1)]
                    X = [utrim([P1[k], P0[k]]) for k in range(6)]
                    phi = restrict_param(F, X)
                groups.append((("L", i, ip, j, jp), X, phi, 1))
        # conic parametrization y(u) = -Qf(d) ystar + 2 B(ystar, d) d, d = u e1 + e2
        e1, e2 = [2, -1, 3], [1, 3, -2]
        d = [utrim([e2[k], e1[k]]) for k in range(3)]
        Qd, Bd = [], []
        for k in range(3):
            Qd = uadd(Qd, uscale(umul(d[k], d[k]), gam[k]))
            Bd = uadd(Bd, uscale(d[k], gam[k] * ystar[k]))
        y = [uadd(uscale(Qd, -ystar[k]), umul(uscale(Bd, 2), d[k])) for k in range(3)]
        X = [y[0], uscale(y[0], -1), y[1], uscale(y[1], -1), y[2], uscale(y[2], -1)]
        on_conic = all(restrict_param(lin(l), X) == [] for l in L) and \
            restrict_param(gq, X) == []
        qs = [restrict_param(q, X) for q in qpolys]
        U = restrict_param(prod(fs[1:]), X)
        V = restrict_param(prod(gs_[1:]), X)
        Wv = [uadd(uscale(U, alpha[k]), uscale(V, beta[k])) for k in range(3)]
        cr = [uadd(umul(Wv[1], qs[2]), uscale(umul(Wv[2], qs[1]), -1)),
              uadd(umul(Wv[2], qs[0]), uscale(umul(Wv[0], qs[2]), -1)),
              uadd(umul(Wv[0], qs[1]), uscale(umul(Wv[1], qs[0]), -1))]
        rho = cr[0]
        para = all(uadd(uscale(cr[k], gam[0]), uscale(cr[0], -gam[k])) == [] for k in range(3))
        groups.append((("C",), X, rho, 2))
        degs_ok = all(len(phi) - 1 == 3 for nm, _, phi, _ in groups if nm[0] == "L") and \
            len(rho) - 1 == 2 * m + 2
        mu = sum(len(phi) - 1 for _, _, phi, _ in groups)
        sqf = all(coprime(phi, uderiv(phi)) for _, _, phi, _ in groups)
        # the other forms do not vanish at the nodes of a group (U V != 0 there)
        others = True
        for nm, X, phi, _ in groups:
            if nm[0] == "L":
                _, i, ip, j, jp = nm
                idx_f = [k for k in range(m) if k not in (i, ip)]
                idx_g = [k for k in range(m) if k not in (j, jp)]
            else:
                idx_f = idx_g = list(range(1, m))
            for k in idx_f:
                others &= coprime(restrict_param(lin(fs[k]), X), phi)
            for k in idx_g:
                others &= coprime(restrict_param(lin(gs_[k]), X), phi)
        # node test: G = 0, grad G = c grad F, bordered Hessian of rank 6
        ell = [1, 2, 3, 5, 7, 11]
        nodes_ok = True
        cvals = {}
        for nm, X, phi, e in groups:
            gF = [restrict_param(g, X) for g in gradF]
            gG = [restrict_param(g, X) for g in gradG]
            kk = next((k for k in range(6) if coprime(gF[k], phi)), None)
            if kk is None:
                nodes_ok = False
                break
            dl_, nu = gF[kk], gG[kk]
            par = all(urem(uadd(umul(gG[k], dl_), uscale(umul(nu, gF[k]), -1)), phi) == []
                      for k in range(6))
            Gv = urem(restrict_param(G, X), phi)
            unit_l = coprime(restrict_param(lin(ell), X), phi)
            hG = [[restrict_param(HG[i][j], X) for j in range(6)] for i in range(6)]
            hF = [[restrict_param(HF[i][j], X) for j in range(6)] for i in range(6)]
            # degree bound for det(M_s + w w^T): the parametrization has degree e,
            # block entries delta*HessG - nu*HessF have degree <= e*m, border entries
            # grad F have degree 2e, and every nonzero term of the determinant uses
            # one border entry of the last row, one of the last column and five
            # block entries
            bound = 4 * e + 5 * e * m
            Npts = bound + 1
            xs = list(range(1, Npts + 1))
            ys = []
            for t0 in xs:
                d0, n0 = ueval(dl_, t0), ueval(nu, t0)
                M = [[(d0 * ueval(hG[i][j], t0) - n0 * ueval(hF[i][j], t0) + ell[i] * ell[j]) % P
                      for j in range(6)] + [ueval(gF[i], t0)] for i in range(6)]
                M.append([ueval(gF[j], t0) for j in range(6)] + [0])
                ys.append(det_mod(M))
            Dt = interpolate(xs, ys)
            nodes_ok &= par and Gv == [] and unit_l and coprime(Dt, phi)
            cvals[nm] = urem(umul(nu, uinv_mod(dl_, phi)), phi)
        ok(Qsmooth and Csmooth and Fres and on_conic and para and degs_ok and sqf and others
           and nodes_ok and mu == 3 * comb(m, 2) ** 2 + 2 * m + 2,
           f"m={m}: Q smooth, C smooth; {mu} = 3 C(m,2)^2 + 2m+2 distinct points "
           f"({3*comb(m,2)**2} on {comb(m,2)**2} lines, {2*m+2} on the conic), none on the "
           f"other hyperplanes, each an ordinary node of D (bordered Hessian of rank 6)")
        # h^1(I_Sigma(2m-3)) and the defect formula of cubic link defect, Theorem 2
        dd = 2 * m - 3
        monsd = gs.monomials(dd)
        monsm = gs.monomials(m)
        rowsB, rowsT = [], []
        for nm, X, phi, _ in groups:
            k = len(phi) - 1
            colsd = [urem(restrict_param({mon: 1}, X), phi) for mon in monsd]
            colsm = [urem(umul(cvals[nm], restrict_param({mon: 1}, X)), phi) for mon in monsm]
            for r in range(k):
                rowB = [(cl[r] if r < len(cl) else 0) for cl in colsd]
                rowsB.append(rowB)
                rowsT.append(rowB + [(cl[r] if r < len(cl) else 0) for cl in colsm])
        h1 = mu - gs.rank_mod(rowsB, len(monsd))
        dT = mu - gs.rank_mod(rowsT, len(monsd) + len(monsm))
        expB = (m - 1) ** 2 + 1 + (1 if m == 3 else 0)
        ok(h1 == expB and dT == (m - 1) ** 2 + 1,
           f"m={m}: h^1(I_Sigma({dd})) <= {h1} = sweep bound; "
           f"mu - dim(ev(S_{dd}) + c.ev(S_{m})) <= {dT} = (m-1)^2+1")
        if m == 3:
            print("info  m=3: the computed bound delta_B <= 6 exceeds the Theorem 2 "
                  "value 5 by one; delta_B in {5, 6} is not decided here")
    print("info  global nodality of the explicit sections (no singular points off the "
          "listed ones) is not checked")


def main():
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    if FAILED:
        print(f"{len(FAILED)} checks FAILED")
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
