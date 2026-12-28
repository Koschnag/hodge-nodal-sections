"""Checks for research/quadric-cone-residuals.md.

Setting.  X = V(F) is a smooth cubic fourfold containing a plane Pi.  For i = 1..t a
cone i consists of a line L_i, a rank-4 quadric K_i with vertex L_i and b >= 3
three-spaces Lambda_{i,1..b} through L_i in one ruling of V(K_i).  The cubic surfaces
X n Lambda_{i,k} are the b - 1 leaves and the apex of cone i.  T = Pi + all N = tb
cubic surfaces.  In the coordinates (a_Pi, a_V) of a_Pi n(Pi) + sum a_V n(V) the node
forms are: private nodes e_Pi, e_V; z_V = Pi n V: e_Pi + e_V; the three cone points of
cone i: the sum over the b surfaces of cone i; the three points of V n V' for V, V' in
different cones: e_V + e_V'.  The designed zero set is z at the leaves of cone 1, the
cone points of every cone, and the pair points of A_{i-1} with the leaves of cone i.

Part A (exact over Q / Z):
  * for t = 1..6 and 3 <= b <= 4t + 5 the designed zero set has rank tb, its kernel is
    spanned by w with a_Pi = 1, leaves of cone i equal to -(b-1)^(i-1) and apex of cone i
    equal to (b-1)^i; the zero set of the link vector is exactly the designed set; the
    largest entry is b (b-1)^(t-1); the cubic-surface coefficients sum to 0, so the class
    is [Pi];
  * for these (t, b) and m0(t, b) <= m <= m0(t, b) + 12: the node count mu, the norm
    identity of research/nodal-link-norms.md, Theorem 1, in the form
    |w|^2 = 3 + m^2 + (3m^2 - 6m) sum a_V^2 by direct count, the closed form of
    sum a_V^2, and the parity rule sum n_x = m + 1 mod 2 of its Proposition 6;
  * the threshold m0(t, b) of the note's Proposition 2 and the growth table of
    Corollary 9, with the comparison to research/chained-cone-circuits.md.

Part B (modulo p = 1000003, random data; tests of the note's lemmas over F_p, not
certificates of a characteristic-zero instance):
  * Lemma 3b of research/ruling-cone-circuits.md for b <= 13: b lines of one ruling of a
    smooth quadric surface have h^1(I(j)) = (b-1-j)(j+1) for j <= b-2 and 0 after;
  * Lemma 4 (cubic surface): for a random cubic surface S, r random smooth quadrics and
    b random lines in one ruling of each, the forms of degree 2r on S vanishing on the
    3rb points of S on the lines form a line (spanned by the product of the quadrics) for
    b >= 4r + 1, r = 1, 2, 3, 4; the dimensions for smaller b and the smallest b from which
    the dimension is 1 are printed;
  * Lemma 5 (plane): degree-2t forms on P^2 vanishing on b points of each of t random
    conics form a line for b >= 4t + 1, t = 1..5; the smallest such b is printed;
  * Lemma 6 for the plane end to end: random quadrics a_1, a_2, a_3 generating S_4,
    conics c_j with b points z each, a random g in S_{m-1}^3 with g(z) in C a(z), and the
    Hilbert-Burch ideal I of the 2 x 2 minors of (a; g).  The script checks that
    V(I) = Sigma has length m^2 + 3, h^1(I_Sigma(2m-3)) = 1,
    h^1(I_Sigma(2m-3-2t)) = C(2t+2, 2) and h^1(I_{Sigma - Z}(2m-3-2t)) = 1; the last uses
    f vanishes on Sigma - Z  <=>  f * prod c_j lies in I, which holds when Sigma is
    reduced and prod c_j does not vanish on Sigma - Z (generic, not certified);
  * Lemma 6 for a cubic surface end to end: random F, r quadrics with b lines each,
    alpha, beta in S_{m-1} vanishing on the points P of S on the lines, and the complete
    intersection Gamma = V(F, alpha, beta): length 3(m-1)^2, h^1(I_Gamma(2m-3)) = 1 and
    h^1(I_{Gamma - P}(2m-3-2r)) = 1, with the same caveat.

Not checked here: Bertini, generic smoothness, Kleiman transversality, the residual
argument of Proposition 7 in general, the cited inputs, and any explicit nodal section
in the range of Theorem 8 (the smallest case with two cones needs m = 19).

Run from the repository root:

    python3 -B checks/quadric_cone_residuals.py              # well under a minute
    python3 -B checks/quadric_cone_residuals.py --extended   # adds r = 3 at m = 11 and t = 3 at m = 12

Expected output: lines beginning with "ok" (twenty-five by default, twenty-seven with
--extended) and informational lines beginning with "info", then "all checks passed";
the exit status is 0.
"""
import itertools
import math
import random
import sys
from fractions import Fraction

import numpy as np

P = 1000003
FAILED = []


def ok(label, cond):
    print(("ok  " if cond else "FAIL") + "  " + label)
    if not cond:
        FAILED.append(label)


def info(label):
    print("info  " + label)


# ----------------------------------------------------------------------------------
# Part A: the lattice model, exact
# ----------------------------------------------------------------------------------

def comp(t, b, i, k):
    """Index of surface k (0..b-1; k = b-1 is the apex) of cone i (0..t-1)."""
    return 1 + i * b + k


def unit(n, j):
    v = [0] * n
    v[j] = 1
    return v


def vadd(u, v):
    return [x + y for x, y in zip(u, v)]


def node_types(t, b, m):
    """List of (label, node form, multiplicity) for the configuration."""
    n = t * b + 1
    shared = 3 + 3 * (t - 1) * b + 1
    types = [(("priv", 0), unit(n, 0), m * m + 3 - t * b)]
    for i in range(t):
        for k in range(b):
            V = comp(t, b, i, k)
            types.append((("priv", V), unit(n, V), 3 * (m - 1) ** 2 - shared))
            types.append((("z", V), vadd(unit(n, 0), unit(n, V)), 1))
    for i in range(t):
        s = [0] * n
        for k in range(b):
            s[comp(t, b, i, k)] = 1
        types.append((("cone", i), s, 3))
    for i, j in itertools.combinations(range(t), 2):
        for k in range(b):
            for l in range(b):
                V, W = comp(t, b, i, k), comp(t, b, j, l)
                types.append((("pair", V, W), vadd(unit(n, V), unit(n, W)), 3))
    return types


def designed(t, b):
    labels = [("z", comp(t, b, 0, k)) for k in range(b - 1)]
    labels += [("cone", i) for i in range(t)]
    for i in range(1, t):
        A = comp(t, b, i - 1, b - 1)
        labels += [("pair", A, comp(t, b, i, k)) for k in range(b - 1)]
    return labels


def expected_w(t, b):
    w = [0] * (t * b + 1)
    w[0] = 1
    for i in range(t):
        for k in range(b - 1):
            w[comp(t, b, i, k)] = -(b - 1) ** i
        w[comp(t, b, i, b - 1)] = (b - 1) ** (i + 1)
    return w


def rank_Q(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    rk, col = 0, 0
    ncol = len(M[0]) if M else 0
    while rk < len(M) and col < ncol:
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col] / M[rk][col]
                M[i] = [a - f * c for a, c in zip(M[i], M[rk])]
        rk += 1
        col += 1
    return rk


def m0(t, b):
    """Threshold of Proposition 2 (with the plane and gluing constraints)."""
    k = min(t, 3)
    base = 2 * (t - k) + k * b + 1
    return max(base, 2 * t + 4, 2 * t + b - 1)


def sum_squares(t, b):
    return sum((b - 1) * (b - 1) ** (2 * i) + (b - 1) ** (2 * i + 2) for i in range(t))


def part_A():
    print("Part A: lattice model (exact)")
    all_ok = True
    zero_ok = True
    norm_ok = True
    count = 0
    for t in range(1, 7):
        for b in range(3, 4 * t + 6):
            if t * b > 60:
                continue
            w = expected_w(t, b)
            n = t * b + 1
            ty = {lab: (vec, mult) for lab, vec, mult in node_types(t, b, 40)}
            rows = [ty[lab][0] for lab in designed(t, b)]
            dots = [sum(x * y for x, y in zip(r, w)) for r in rows]
            if rank_Q(rows) != t * b or any(dots):
                all_ok = False
            if math.gcd(*w) != 1 or sum(w[1:]) != 0:
                all_ok = False
            ent = {lab: sum(x * y for x, y in zip(vec, w)) for lab, (vec, mult) in ty.items()}
            if {lab for lab, e in ent.items() if e == 0} != set(designed(t, b)):
                zero_ok = False
            if max(abs(e) for e in ent.values()) != b * (b - 1) ** (t - 1):
                all_ok = False
            S2 = sum(x * x for x in w[1:])
            if S2 != sum_squares(t, b) or (b - 2) * S2 != (b - 1) * ((b - 1) ** (2 * t) - 1):
                norm_ok = False
            for m in range(m0(t, b), m0(t, b) + 13):
                types = node_types(t, b, m)
                if min(mult for _, _, mult in types) <= 0:
                    norm_ok = False
                mu = sum(mult for _, _, mult in types)
                mu_f = (3 * (m - 1) ** 2 * t * b + m * m + 3 - 3 * t * (b - 1)
                        - 3 * math.comb(t, 2) * b * b - t * b)
                vals = [(sum(x * y for x, y in zip(vec, w)), mult) for _, vec, mult in types]
                nrm = sum(mult * e * e for e, mult in vals)
                par = sum(mult * e for e, mult in vals)
                if mu != mu_f or nrm != 3 + m * m + (3 * m * m - 6 * m) * S2 or (par - m - 1) % 2:
                    norm_ok = False
            count += 1
    ok(f"designed zero set has rank tb, kernel spanned by w, w primitive, class [Pi], "
       f"largest entry b(b-1)^(t-1) ({count} pairs (t,b), t <= 6, 3 <= b <= 4t+5, tb <= 60)",
       all_ok)
    ok("the zero set of n(w) over all node types is exactly the designed set", zero_ok)
    ok("mu, |w|^2 = 3 + m^2 + (3m^2-6m) sum a_V^2 and parity sum n_x = m+1 (mod 2) by direct "
       "count for m0 <= m <= m0 + 12", norm_ok)
    # threshold table
    tab = [(t, 4 * t + 1, m0(t, 4 * t + 1)) for t in range(1, 8)]
    ok("thresholds m0(t, 4t+1): " + ", ".join(f"t={t}: {mm}" for t, _, mm in tab),
       [mm for _, _, mm in tab] == [6, 19, 40, 54, 68, 82, 96])
    # growth table: best admissible (t, b) per m, against the chained cones
    def best(m):
        bestv, arg = 0, None
        for t in range(1, m):
            bmin = 4 * t + 1
            if m0(t, bmin) > m:
                break
            bb = bmin
            while m0(t, bb + 1) <= m:
                bb += 1
            v = bb * (bb - 1) ** (t - 1)
            if v > bestv:
                bestv, arg = v, (t, bb)
        return bestv, arg

    def chained(m):
        tt = (m - 1) // 3
        return 3 * 2 ** (tt - 1) if tt >= 1 else 0

    rows = []
    for m in (40, 100, 200, 400, 1000, 2000):
        v, (t, bb) = best(m)
        rows.append((m, t, bb, math.log10(v), math.log10(chained(m)), math.log(v) / m))
    for m, t, bb, lv, lc, r in rows:
        info(f"m = {m}: t = {t}, b = {bb}, log10 entry {lv:.1f} (chained cones {lc:.1f}), "
             f"log(entry)/m = {r:.3f}")
    above = [m for m in range(6, 2001) if best(m)[0] > chained(m)]
    below = [m for m in range(6, 2001) if best(m)[0] <= chained(m)]
    early = [m for m in above if m <= max(below)]
    info(f"the quadric cones give a strictly larger entry than the chained cones at m = "
         f"{', '.join(str(m) for m in early)} and at every m from {max(below) + 1} to 2000")
    ratios = [r for *_, r in rows]
    ok("log(entry)/m increases along m = 40, 100, ..., 2000 and the quadric cones overtake the "
       "chained cones from m = 100 on in this table",
       all(x < y for x, y in zip(ratios, ratios[1:])) and all(lv > lc for _, _, _, lv, lc, _ in rows[1:]))
    ok("lower bound (4t+1)(4t)^(t-1) with t = floor((m+2)/14) is admissible for 40 <= m <= 3000",
       all(m0((m + 2) // 14, 4 * ((m + 2) // 14) + 1) <= m for m in range(40, 3001)))


# ----------------------------------------------------------------------------------
# modular linear algebra and polynomials
# ----------------------------------------------------------------------------------

def rref_mod(M):
    M = np.array(M, dtype=np.int64) % P
    if M.size == 0:
        return M.reshape(0, M.shape[1] if M.ndim == 2 else 0), []
    rows, cols = M.shape
    piv, r = [], 0
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, c]), P - 2, P)) % P
        col = M[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            M[nzr] = (M[nzr] - np.outer(col[nzr], M[r]) % P) % P
        piv.append(c)
        r += 1
    return M[:r], piv


def reduce_mod(R, piv, V):
    V = np.array(V, dtype=np.int64) % P
    if not piv:
        return V
    out = V.copy()
    for s in range(0, len(piv), 2000):
        sl = piv[s:s + 2000]
        out = (out - (out[:, sl] @ R[s:s + 2000]) % P) % P
    return out


def rank_mod(M):
    return len(rref_mod(M)[1])


def nullspace_mod(A):
    """Basis (rows) of the kernel of A (conditions x unknowns)."""
    A = np.array(A, dtype=np.int64)
    ncols = A.shape[1]
    R, piv = rref_mod(A)
    free = [c for c in range(ncols) if c not in set(piv)]
    basis = []
    for f in free:
        v = np.zeros(ncols, dtype=np.int64)
        v[f] = 1
        for j, c in enumerate(piv):
            v[c] = (-R[j, f]) % P
        basis.append(v)
    return basis


_MONOS = {}


def monos(n, d):
    key = (n, d)
    if key not in _MONOS:
        if d < 0:
            L = []
        else:
            L = [e for e in itertools.product(range(d + 1), repeat=n) if sum(e) == d]
            L.sort(reverse=True)
        _MONOS[key] = (L, {e: i for i, e in enumerate(L)})
    return _MONOS[key]


def pmul(f, g):
    h = {}
    for e1, c1 in f.items():
        for e2, c2 in g.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            h[e] = (h.get(e, 0) + c1 * c2) % P
    return {e: c for e, c in h.items() if c}


def pprod(L):
    out = L[0]
    for f in L[1:]:
        out = pmul(out, f)
    return out


def rnd_form(n, d, rng):
    return {e: rng.randrange(P) for e in monos(n, d)[0]}


def dense(f, n, d):
    L, idx = monos(n, d)
    v = np.zeros(len(L), dtype=np.int64)
    for e, c in f.items():
        v[idx[e]] = c % P
    return v


def from_dense(v, n, d):
    L, _ = monos(n, d)
    return {e: int(c) for e, c in zip(L, v) if c % P}


def linear_change(f, A):
    """f(A x) for a square matrix A (list of rows)."""
    n = len(A)
    rowpolys = [{tuple(1 if j == k else 0 for j in range(n)): A[i][k] % P for k in range(n) if A[i][k] % P}
                for i in range(n)]
    out = {}
    for e, c in f.items():
        term = {tuple([0] * n): c}
        for i, ei in enumerate(e):
            for _ in range(ei):
                term = pmul(term, rowpolys[i])
        for ee, cc in term.items():
            out[ee] = (out.get(ee, 0) + cc) % P
    return {e: c for e, c in out.items() if c}


def rnd_invertible(n, rng):
    while True:
        A = [[rng.randrange(P) for _ in range(n)] for _ in range(n)]
        if rank_mod(A) == n:
            return A


def mat_inv(A):
    n = len(A)
    M = np.array([list(A[i]) + [1 if j == i else 0 for j in range(n)] for i in range(n)], dtype=np.int64)
    R, piv = rref_mod(M)
    assert piv == list(range(n))
    return [[int(x) for x in R[i, n:]] for i in range(n)]


def mat_vec(A, v):
    return [sum(a * x for a, x in zip(row, v)) % P for row in A]


def peval(f, pt):
    s = 0
    for e, c in f.items():
        t = c
        for x, k in zip(pt, e):
            t = t * pow(x, k, P) % P
        s = (s + t) % P
    return s


# univariate polynomials mod P as lists of coefficients, constant term first
def upoly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % P
    return out


def upoly_mod(a, f):
    """a mod f, f monic of degree 3 given as [c0, c1, c2, 1]."""
    a = list(a)
    for i in range(len(a) - 1, 2, -1):
        c = a[i]
        if c:
            for j in range(3):
                a[i - 3 + j] = (a[i - 3 + j] - c * f[j]) % P
            a[i] = 0
    return (a + [0, 0, 0])[:3]


def restrict_cubic_to_line(F, p, q):
    """F(u p + q) as a univariate polynomial in u (degree <= 3)."""
    out = [0, 0, 0, 0]
    for e, c in F.items():
        term = [c]
        for i, k in enumerate(e):
            for _ in range(k):
                term = upoly_mul(term, [q[i] % P, p[i] % P])
        for j, x in enumerate(term):
            out[j] = (out[j] + x) % P
    return out


def cubic_disc(f):
    d, c, b, a = f
    return (18 * a * b * c * d - 4 * b ** 3 * d + b * b * c * c - 4 * a * c ** 3 - 27 * a * a * d * d) % P


def line_conditions(n, deg, lines, F):
    """Matrix (monomials of degree deg) x (3 per line): phi(u p + q) mod F(u p + q)."""
    L, _ = monos(n, deg)
    cols = []
    for p, q in lines:
        f = restrict_cubic_to_line(F, p, q)
        inv = pow(f[3], P - 2, P)
        fm = [x * inv % P for x in f]
        lin = [[q[i] % P, p[i] % P] for i in range(n)]
        powers = []
        for i in range(n):
            pw = [[1, 0, 0]]
            for _ in range(deg):
                pw.append(upoly_mod(upoly_mul(pw[-1], lin[i]), fm))
            powers.append(pw)
        block = []
        for e in L:
            val = [1]
            for i, k in enumerate(e):
                val = upoly_mod(upoly_mul(val, powers[i][k]), fm)
            block.append(val)
        cols.append(np.array(block, dtype=np.int64))
    return np.concatenate(cols, axis=1) if cols else np.zeros((len(L), 0), dtype=np.int64)


Q3 = {(1, 0, 0, 1): 1, (0, 1, 1, 0): P - 1}          # x0 x3 - x1 x2 on P^3
C2 = {(1, 0, 1): 1, (0, 2, 0): P - 1}                # x0 x2 - x1^2 on P^2


def random_quadric_lines(b, rng, F):
    """A random smooth quadric K = Q3(A x) on P^3 and b lines of one ruling, each meeting
    V(F) in three distinct points."""
    while True:
        A = rnd_invertible(4, rng)
        Ai = mat_inv(A)
        K = linear_change(Q3, A)
        lines, ss = [], set()
        while len(lines) < b:
            s = rng.randrange(1, P)
            if s in ss:
                continue
            p = mat_vec(Ai, [s, 1, 0, 0])
            q = mat_vec(Ai, [0, 0, s, 1])
            f = restrict_cubic_to_line(F, p, q)
            if f[3] and cubic_disc(f):
                ss.add(s)
                lines.append((p, q))
        return K, lines


def random_cubic_surface(rng):
    return rnd_form(4, 3, rng)


# ----------------------------------------------------------------------------------
# Part B
# ----------------------------------------------------------------------------------

def gluing_check():
    good = True
    for b in range(3, 14):
        ss = list(range(1, b + 1))
        for j in range(0, b + 1):
            L, _ = monos(4, j)
            M = np.zeros((len(L), b * (j + 1)), dtype=np.int64)
            for c, e in enumerate(L):
                for k, s in enumerate(ss):
                    M[c, k * (j + 1) + (e[2] + e[3])] = pow(s, e[0] + e[2], P)
            h1 = b * (j + 1) - rank_mod(M)
            exp = (b - 1 - j) * (j + 1) if j <= b - 2 else 0
            good &= (h1 == exp)
    ok("b lines of one ruling: h^1(I(j)) = (b-1-j)(j+1) for j <= b-2, 0 for j = b-1, b "
       "(b = 3..13), total C(b+1,3)", good)


def surface_division(r, b, rng):
    F = random_cubic_surface(rng)
    k = 2 * r
    quads, lines = [], []
    for _ in range(r):
        K, ls = random_quadric_lines(b, rng, F)
        quads.append(K)
        lines += ls
    M = line_conditions(4, k, lines, F)
    kern = len(monos(4, k)[0]) - rank_mod(M.T)
    prodK = pprod(quads)
    v = dense(prodK, 4, k)
    vanish = not np.any((v @ M) % P)
    return kern - math.comb(k, 3), vanish


def plane_division(t, b, rng):
    pts, conics = [], []
    for _ in range(t):
        A = rnd_invertible(3, rng)
        Ai = mat_inv(A)
        conics.append(linear_change(C2, A))
        ss = rng.sample(range(1, P), b)
        pts += [mat_vec(Ai, [s * s % P, s, 1]) for s in ss]
    L, _ = monos(3, 2 * t)
    E = np.array([[peval({e: 1}, z) for e in L] for z in pts], dtype=np.int64)
    kern = len(L) - rank_mod(E)
    return kern, conics, pts


def part_B_lemmas(rng):
    print("Part B: lemmas modulo p = 1000003 on random data")
    gluing_check()
    for r, bs in ((1, range(2, 8)), (2, range(3, 11)), (3, range(5, 15)), (4, range(7, 18))):
        res = {b: surface_division(r, b, rng) for b in bs}
        thr = next((b for b in bs if all(res[c][0] == 1 for c in bs if c >= b)), None)
        info(f"cubic surface, r = {r}: dim of degree-{2*r} forms on S through the points, by b: "
             + ", ".join(f"{b}:{res[b][0]}" for b in bs) + f"; equal to 1 from b = {thr}")
        ok(f"Lemma 4, r = {r}: the dimension is 1 for 4r+1 <= b <= {bs[-1]}, spanned by prod K_j",
           all(res[b][0] == 1 and res[b][1] for b in bs if b >= 4 * r + 1))
    for t in range(1, 6):
        bs = range(max(2 * t, 3), 4 * t + 3)
        res = {b: plane_division(t, b, rng)[0] for b in bs}
        thr = next((b for b in bs if all(res[c] == 1 for c in bs if c >= b)), None)
        info(f"plane, t = {t}: dim of degree-{2*t} forms through b points on each of {t} conics: "
             + ", ".join(f"{b}:{res[b]}" for b in bs) + f"; equal to 1 from b = {thr}")
        ok(f"Lemma 5, t = {t}: the dimension is 1 for b = 4t+1, 4t+2", res[4 * t + 1] == 1 and res[4 * t + 2] == 1)


def ideal_rref(gens, n, D):
    """RREF of the degree-D part of the ideal generated by the forms gens = [(f, deg f)]."""
    rows = []
    for f, df in gens:
        for e in monos(n, D - df)[0]:
            rows.append(dense(pmul(f, {e: 1}), n, D))
    return rref_mod(np.array(rows, dtype=np.int64))


def h1_points(length, n, D, gens):
    """h^1(I(D)) for a zero-dimensional saturated ideal of the given length."""
    R, piv = ideal_rref(gens, n, D)
    return length - (len(monos(n, D)[0]) - len(piv))


def residual_h1(length_rest, n, e, gens, mult, dmult, D):
    """h^1(I_{rest}(e)) via f in S_e vanishes on rest iff f * mult lies in the ideal in degree D."""
    R, piv = ideal_rref(gens, n, D)
    L, _ = monos(n, e)
    V = np.array([dense(pmul(mult, {x: 1}), n, D) for x in L], dtype=np.int64)
    red = reduce_mod(R, piv, V)
    h0 = len(L) - rank_mod(red)
    return length_rest - len(L) + h0


def plane_end_to_end(t, b, m, rng):
    while True:
        a = [rnd_form(3, 2, rng) for _ in range(3)]
        rows = []
        for ai in a:
            for e in monos(3, 2)[0]:
                rows.append(dense(pmul(ai, {e: 1}), 3, 4))
        if rank_mod(rows) == 15:
            break
    _, conics, Z = plane_division(t, b, rng)
    # g in S_{m-1}^3 with g(z) in C a(z) for z in Z
    L, _ = monos(3, m - 1)
    nL = len(L)
    cond = []
    for z in Z:
        az = [peval(ai, z) for ai in a]
        # two vectors orthogonal to a(z)
        basis = nullspace_mod(np.array([az], dtype=np.int64))
        ev = [peval({e: 1}, z) for e in L]
        for w in basis:
            row = np.zeros(3 * nL, dtype=np.int64)
            for c in range(3):
                row[c * nL:(c + 1) * nL] = [(int(w[c]) * x) % P for x in ev]
            cond.append(row)
    ker = nullspace_mod(np.array(cond, dtype=np.int64))
    comb = np.zeros(3 * nL, dtype=np.int64)
    for v in ker:
        comb = (comb + rng.randrange(P) * v) % P
    g = [from_dense(comb[c * nL:(c + 1) * nL], 3, m - 1) for c in range(3)]
    minors = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        f = pmul(a[i], g[j])
        for e2, c2 in pmul(a[j], g[i]).items():
            f[e2] = (f.get(e2, 0) - c2) % P
        minors.append(({e: c for e, c in f.items() if c}, m + 1))
    mu = m * m + 3
    R, piv = ideal_rref(minors, 3, 2 * m - 1)
    hilb = len(monos(3, 2 * m - 1)[0]) - len(piv)
    R2, piv2 = ideal_rref(minors, 3, 2 * m)
    hilb2 = len(monos(3, 2 * m)[0]) - len(piv2)
    zero_on_Z = all(peval(f, z) == 0 for f, _ in minors for z in Z)
    h1_top = h1_points(mu, 3, 2 * m - 3, minors)
    e = 2 * m - 3 - 2 * t
    h1_e = h1_points(mu, 3, e, minors)
    prodc = pprod(conics)
    h1_res = residual_h1(mu - t * b, 3, e, minors, prodc, 2 * t, 2 * m - 3)
    return dict(length=(hilb, hilb2), Z=zero_on_Z, top=h1_top, h1e=h1_e, res=h1_res, mu=mu)


def surface_end_to_end(r, b, m, rng):
    F = random_cubic_surface(rng)
    quads, lines = [], []
    for _ in range(r):
        K, ls = random_quadric_lines(b, rng, F)
        quads.append(K)
        lines += ls
    M = line_conditions(4, m - 1, lines, F)
    ker = nullspace_mod(M.T)
    nL = len(monos(4, m - 1)[0])

    def pick():
        v = np.zeros(nL, dtype=np.int64)
        for w in ker:
            v = (v + rng.randrange(P) * w) % P
        return from_dense(v, 4, m - 1)

    alpha, beta = pick(), pick()
    gens = [(F, 3), (alpha, m - 1), (beta, m - 1)]
    mu = 3 * (m - 1) ** 2
    hil = len(monos(4, 2 * m - 2)[0]) - len(ideal_rref(gens, 4, 2 * m - 2)[1])
    top = h1_points(mu, 4, 2 * m - 3, gens)
    e = 2 * m - 3 - 2 * r
    res = residual_h1(mu - 3 * r * b, 4, e, gens, pprod(quads), 2 * r, 2 * m - 3)
    return dict(length=hil, top=top, res=res, mu=mu)


def part_B_end_to_end(rng, extended):
    print("Part B: Lemma 6 end to end, modulo p")
    cases = [(1, 5, 6), (1, 5, 7), (2, 9, 8), (2, 9, 10), (3, 13, 10)]
    if extended:
        cases.append((3, 13, 12))
    for t, b, m in cases:
        d = plane_end_to_end(t, b, m, rng)
        ok(f"plane (t, b, m) = ({t}, {b}, {m}): length {d['mu']}, Z in Sigma, h^1(2m-3) = 1, "
           f"h^1(2m-3-2t) = C(2t+2,2) = {math.comb(2*t+2, 2)}, after removing Z: 1",
           d['length'] == (d['mu'], d['mu']) and d['Z'] and d['top'] == 1
           and d['h1e'] == math.comb(2 * t + 2, 2) and d['res'] == 1)
    d = plane_end_to_end(2, 5, 8, rng)
    info(f"plane control (t, b, m) = (2, 5, 8), below the hypothesis b >= 4t+1: "
         f"h^1 after removing Z = {d['res']}")
    cases = [(1, 5, 5), (1, 5, 6), (2, 9, 8), (2, 9, 9)]
    if extended:
        cases.append((3, 13, 11))
    for r, b, m in cases:
        d = surface_end_to_end(r, b, m, rng)
        ok(f"cubic surface (r, b, m) = ({r}, {b}, {m}): length {d['mu']}, h^1(2m-3) = 1, "
           f"after removing the {3*r*b} points: h^1(2m-3-2r) = 1",
           d['length'] == d['mu'] and d['top'] == 1 and d['res'] == 1)


def main(extended=False):
    rng = random.Random(20261228)
    part_A()
    part_B_lemmas(rng)
    part_B_end_to_end(rng, extended)
    if FAILED:
        print("FAILED:", len(FAILED))
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main(extended="--extended" in sys.argv[1:])
