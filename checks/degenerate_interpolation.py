"""Checks for research/degenerate-interpolation.md.

Coefficient field.  All data are integers.  Ranks are computed modulo the prime
p = 2147483629.  The matrices have entries in Z_(p) (rationals with denominators prime
to p; in Part B the remainder modulo f|_l divides by f(A), a unit modulo p).  For such
a matrix the rank over Q is at least its rank modulo p, so a rank found modulo p is a
lower bound over Q.  The upper bound comes from an
explicit kernel vector that is checked exactly over Z.  Together they certify the
dimensions printed as "certified" for the specific integral configurations below.

Part A (plane, Lemma 2 of the note).  P^2 with coordinates (x, y, z).  Cone j gives a
conic c_j = g_j(V(xy - eps z^2)) and b points on it: (1, eps u^2, u) and
(eps v^2, 1, v), moved by an integer matrix g_j.  At eps = 0 the conic is the line pair
g_j(V(y)) u g_j(V(x)), and the points lie on the two lines.  The split is 2t - j + 2
points on g_j(V(y)) and j + 1 on g_j(V(x)), which is the split used in the peeling
argument.  For t = 1..7 and b = 2t + 3 the forms of degree 2t vanishing at the tb
points form a line, spanned by prod c_j, both at eps = 0 and at eps = 1 (smooth conics).
Certified: the rank modulo p is C(2t+2, 2) - 1, and prod c_j vanishes exactly at the
points.  Below the threshold the count C(2t+2,2) - t(2t+2) = t + 1 >= 2 is printed.

Part B (cubic surface, Lemma 1 of the note).  S = V(x^3 + y^3 + z^3 + w^3 + 2xyz - yzw)
in P^3, checked smooth below.  Cone j gives the quadric g_j(V(xy - eps zw)) and b lines
of one ruling: {x = lam z, lam y = eps w} for n' values lam and {x = eps mu z, w = mu y}
for n values mu, all distinct random integers in 1..79.  At eps = 0 these are n lines through g_j(0:0:1:0) in g_j(V(x)) and n'
lines through g_j(0:0:0:1) in g_j(V(y)).  The condition on a form phi of degree 2r is
phi|_l in (F|_l) for each line l, three linear conditions.  For r = 1..4 and
b = 2r + 3 the forms of degree 2r on S satisfying all conditions form a line, spanned
by prod q_j, at eps = 0 and at eps = 1.  Certified as in Part A, using
S_{2r} / F S_{2r-3} = H^0(O_S(2r)).  The dimension at b = 2r + 1 and b = 2r + 2 is also
computed for eps = 1 (rank modulo p gives an upper bound on the dimension; the
lower bound 1 is the product of the quadrics), as a test of the expected count.
That q_j vanishes on each of its lines is checked exactly (a quadratic polynomial in the
line parameter vanishing at three values), and prod q_j is not in (F) since F is
irreducible of degree 3.

Part C (exact over Z).  The circuit without a plane of the note's Theorem 8: t cones of
b cubic surfaces, cone sums at the cone points, a_V + a_V' at the pair points.  For
t = 2..7 and max(3, 2t+1) <= b <= 2t+5 the designed zero set has rank tb - 1, its kernel
is spanned by the stated w, w is primitive, the largest entry is b (b-1)^(t-2),
sum a_V = 0, sum a_V^2 has the closed form of Theorem 8(c), and for m0'(t, b) <= m <= m0'(t, b) + 10 the norm identity
|w|^2 = (3m^2 - 6m) sum a_V^2 holds by direct count, and sum n_x is even.  For t = 2
and 5 <= b <= 15 the second circuit of Corollary 9(1), found by the referee, has corank-one
designed zero set, is primitive and has largest entry b(b-2).

Part D.  Thresholds and growth: m0(t, b) with b >= 2t + 3 (plane) and m0'(t, b) with
b >= 2t + 1 (no plane), the best admissible (t, b) per degree, a comparison with the
tables of research/quadric-cone-residuals.md and research/chained-cone-circuits.md,
and the closed-form lower bounds of Corollaries 5 and 9 for m <= 4000.

Part E (modulo p, a consistency check of Proposition 10, not a certificate).  For
m = 3, 4, 5 and a random integral cubic F, the forms G of degree m with
G|_Lambda_k in (F|_Lambda_k) for b = m + 1 three-spaces Lambda_k of one ruling of the
rank-four quadric K = y0 y3 - y1 y2 lie in (K, F)_m; for b = m they do not.

Run from the repository root:

    python3 -B checks/degenerate_interpolation.py

Expected output: forty-two lines beginning with "ok" and eighteen beginning with "info",
then "all checks passed"; the exit status is 0.  Runtime: about forty seconds.
"""

import itertools
import math
import random
import sys
from fractions import Fraction

P = 2147483629  # prime


def ok(label, cond):
    print(("ok  " if cond else "FAIL") + "  " + label)
    if not cond:
        sys.exit(1)


def info(label):
    print("info  " + label)


# ---------------------------------------------------------------- linear algebra mod p

def rank_mod(rows, ncols):
    """Rank of an integer matrix modulo P (Gaussian elimination)."""
    M = [[x % P for x in r] for r in rows]
    rank = 0
    col = 0
    nrows = len(M)
    while rank < nrows and col < ncols:
        piv = None
        for i in range(rank, nrows):
            if M[i][col]:
                piv = i
                break
        if piv is None:
            col += 1
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], P - 2, P)
        pr = [(x * inv) % P for x in M[rank]]
        M[rank] = pr
        for i in range(nrows):
            if i != rank and M[i][col]:
                f = M[i][col]
                Mi = M[i]
                M[i] = [(a - f * b) % P for a, b in zip(Mi, pr)]
        rank += 1
        col += 1
    return rank


def monos(n, d):
    return [e for e in itertools.product(range(d + 1), repeat=n) if sum(e) == d]


def mono_eval(e, pt):
    v = 1
    for a, x in zip(e, pt):
        if a:
            v *= x ** a
    return v


def mat_vec(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def rnd_invertible(n, rng, lo=-5, hi=5):
    while True:
        A = [[rng.randint(lo, hi) for _ in range(n)] for _ in range(n)]
        if det_int(A) != 0:
            return A


def det_int(A):
    n = len(A)
    M = [[Fraction(x) for x in r] for r in A]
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
            f = M[i][c] / M[c][c]
            M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d


def inv_frac(A):
    n = len(A)
    M = [[Fraction(x) for x in r] + [Fraction(int(i == j)) for j in range(n)]
         for i, r in enumerate(A)]
    for c in range(n):
        piv = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        pv = M[c][c]
        M[c] = [x / pv for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [r[n:] for r in M]


# ---------------------------------------------------------------- polynomials

def poly_mul(f, g):
    h = {}
    for a, x in f.items():
        for b, y in g.items():
            e = tuple(i + j for i, j in zip(a, b))
            h[e] = h.get(e, 0) + x * y
    return {e: c for e, c in h.items() if c}


def poly_eval(f, pt):
    return sum(c * mono_eval(e, pt) for e, c in f.items())


def linear_form(coeffs):
    n = len(coeffs)
    return {tuple(int(i == j) for i in range(n)): c for j, c in enumerate(coeffs) if c}


def pullback(f, Ainv):
    """f(Ainv x) as a polynomial in x, Ainv a matrix of Fractions."""
    n = len(Ainv)
    lin = [linear_form(Ainv[i]) for i in range(n)]
    out = {}
    for e, c in f.items():
        term = {tuple([0] * n): c}
        for i, a in enumerate(e):
            for _ in range(a):
                term = poly_mul(term, lin[i])
        for k, v in term.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def upoly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def restrict_to_line(e, A, B):
    """monomial x^e on the line s*A + B, as a list of coefficients in s (low first)."""
    out = [1]
    for i, a in enumerate(e):
        for _ in range(a):
            out = upoly_mul(out, [B[i], A[i]])
    return out


def poly_on_line(f, A, B, deg):
    out = [0] * (deg + 1)
    for e, c in f.items():
        r = restrict_to_line(e, A, B)
        for i, x in enumerate(r):
            out[i] += c * x
    return out


def upoly_rem_mod(a, f):
    """remainder of a modulo f over F_P, f of exact degree len(f)-1."""
    a = [x % P for x in a]
    f = [x % P for x in f]
    df = len(f) - 1
    inv = pow(f[-1], P - 2, P)
    for k in range(len(a) - 1, df - 1, -1):
        c = a[k] * inv % P
        if c:
            for i in range(df + 1):
                a[k - df + i] = (a[k - df + i] - c * f[i]) % P
    return (a + [0] * df)[:df]


def cubic_disc(c):
    d, cc, b, a = c  # a s^3 + b s^2 + cc s + d
    return (b * b * cc * cc - 4 * a * cc ** 3 - 4 * b ** 3 * d - 27 * a * a * d * d
            + 18 * a * b * cc * d)


# ---------------------------------------------------------------- Part A: plane

def plane_points(t, b, eps, rng):
    pts, conics = [], []
    for j in range(1, t + 1):
        n_y = 2 * t - j + 2                 # points on g_j(V(y)) at eps = 0
        n_x = b - n_y                       # points on g_j(V(x)) at eps = 0
        g = rnd_invertible(3, rng, -40, 40)
        loc = []
        us = rng.sample(range(2, 10000), n_y)
        vs = rng.sample(range(10001, 20000), n_x)
        for u in us:
            loc.append([1, eps * u * u, u])
        for v in vs:
            loc.append([eps * v * v, 1, v])
        pts += [mat_vec(g, q) for q in loc]
        base = {(1, 1, 0): 1, (0, 0, 2): -eps}
        conics.append(pullback(base, inv_frac(g)))
        if eps == 0:
            gi = inv_frac(g)
            lines_out.append([gi[1], gi[0]])   # g(V(y)), g(V(x)) as linear forms
    return pts, conics


lines_out = []


def peeling_hypotheses_plane(t, b, pts):
    """at eps = 0: the 2t lines are distinct and every point lies on exactly one line."""
    forms = [f for pair in lines_out for f in pair]
    if len(forms) != 2 * t:
        return False
    for i in range(len(forms)):
        for j in range(i + 1, len(forms)):
            a, c = forms[i], forms[j]
            if all(a[0] * c[k] == a[k] * c[0] for k in range(3)) and \
               all(a[1] * c[k] == a[k] * c[1] for k in range(3)):
                return False
    for q in pts:
        on = sum(1 for f in forms if sum(x * y for x, y in zip(f, q)) == 0)
        if on != 1:
            return False
    return True


def part_A(rng):
    print("Part A: plane, degenerate and smooth conics")
    for t in range(1, 8):
        b = 2 * t + 3
        cols = monos(3, 2 * t)
        for eps in (0, 1):
            lines_out.clear()
            pts, conics = plane_points(t, b, eps, rng)
            assert len(set(map(tuple, pts))) == len(pts)
            hyp = peeling_hypotheses_plane(t, b, pts) if eps == 0 else True
            rows = [[mono_eval(e, q) for e in cols] for q in pts]
            rk = rank_mod(rows, len(cols))
            prod = {tuple([0, 0, 0]): Fraction(1)}
            for c in conics:
                prod = poly_mul(prod, c)
            vanish = all(poly_eval(prod, q) == 0 for q in pts) and any(prod.values())
            ok(f"t={t}, b={b}, eps={eps}: degree-{2*t} forms through the {t*b} points "
               f"form a line spanned by prod c_j (rank {rk} = {len(cols)-1}, certified)",
               rk == len(cols) - 1 and vanish and hyp)
    info("below the plane threshold, b = 2t+2: expected dimension C(2t+2,2) - t(2t+2) = "
         + ", ".join(str(math.comb(2 * t + 2, 2) - t * (2 * t + 2)) for t in range(1, 8))
         + " for t = 1..7, so b = 2t+3 is sharp")


# ---------------------------------------------------------------- Part B: cubic surface

F_S = {(3, 0, 0, 0): 1, (0, 3, 0, 0): 1, (0, 0, 3, 0): 1, (0, 0, 0, 3): 1,
       (1, 1, 1, 0): 2, (0, 1, 1, 1): -1}


def surface_smooth_mod():
    """S smooth: the partials of F have no common zero in P^3 over F_P-bar.
    Checked by a Groebner-free test: the 4 partials and F generate an ideal containing
    a power of the irrelevant ideal in degree <= 7 (Macaulay bound 4*(3-1)+1 = 9 is
    not needed since we find it already).  We test that the multiples of the partials
    span all forms of degree 7 modulo P.  Surjectivity modulo P implies it over Q."""
    n = 4
    parts = []
    for i in range(n):
        d = {}
        for e, c in F_S.items():
            if e[i]:
                e2 = list(e)
                e2[i] -= 1
                d[tuple(e2)] = d.get(tuple(e2), 0) + c * e[i]
        parts.append(d)
    D = 7
    cols = monos(n, D)
    idx = {e: k for k, e in enumerate(cols)}
    rows = []
    for g in parts:
        for e in monos(n, D - 2):
            h = poly_mul(g, {e: 1})
            row = [0] * len(cols)
            for k, v in h.items():
                row[idx[k]] = v
            rows.append(row)
    return rank_mod(rows, len(cols)) == len(cols)


def surface_lines(r, b, eps, rng, split=True):
    lines, quadrics = [], []
    for j in range(1, r + 1):
        n_h = 2 * r - j + 2 if split else (b + 1) // 2   # lines through p in V(x)
        n_hp = b - n_h                                    # lines through p' in V(y)
        g = rnd_invertible(4, rng, -3, 3)
        loc = []
        vals = rng.sample(range(1, 80), n_hp + n_h)   # distinct: at eps = 1 the two
        lams, mus = vals[:n_hp], vals[n_hp:]           # families are one ruling
        for lam in lams:     # x = lam z, lam y = eps w
            loc.append(([lam, 0, 1, 0], [0, eps, 0, lam]))
        for mu in mus:       # x = eps mu z, w = mu y
            loc.append(([eps * mu, 0, 1, 0], [0, 1, 0, mu]))
        for A, B in loc:
            lines.append((mat_vec(g, A), mat_vec(g, B)))
        base = {(1, 1, 0, 0): 1, (0, 0, 1, 1): -eps}
        quadrics.append(pullback(base, inv_frac(g)))
    return lines, quadrics


def surface_dim(r, lines):
    """dim of forms of degree 2r on S with phi|_l in (F|_l) for all lines; returns
    (upper bound from rank mod P, list of checks)."""
    deg = 2 * r
    cols = monos(4, deg)
    rows = []
    good = True
    for A, B in lines:
        fl = poly_on_line(F_S, A, B, 3)
        if fl[3] % P == 0 or cubic_disc(fl) == 0:
            # swap the two spanning points; F(A) = 0 would make the cubic drop degree
            A, B = B, A
            fl = poly_on_line(F_S, A, B, 3)
        good &= fl[3] % P != 0 and cubic_disc(fl) != 0
        res = [upoly_rem_mod(restrict_to_line(e, A, B), fl) for e in cols]
        for k in range(3):
            rows.append([res[c][k] for c in range(len(cols))])
    rk = rank_mod(rows, len(cols))
    h0 = math.comb(deg + 3, 3) - math.comb(deg, 3)
    return h0 - rk, good


def part_B(rng):
    print("Part B: cubic surface, plane pairs and smooth quadrics")
    ok("the cubic surface S of the checks is smooth (partials generate S_7 modulo p)",
       surface_smooth_mod())
    for r in range(1, 5):
        b = 2 * r + 3
        for eps in (0, 1):
            lines, quadrics = surface_lines(r, b, eps, rng)
            dim, good = surface_dim(r, lines)
            prod = {tuple([0] * 4): Fraction(1)}
            for q in quadrics:
                prod = poly_mul(prod, q)
            # q_j vanishes identically on each of its b lines: q_j(sA + B) has degree
            # <= 2 in s and vanishes at s = 0, 1, 2 (exact)
            vanish = all(poly_eval(quadrics[j], [s * a + bb for a, bb in zip(A, B)]) == 0
                         for j in range(r) for A, B in lines[j * b:(j + 1) * b]
                         for s in (0, 1, 2))
            ok(f"r={r}, b={b}, eps={eps}: degree-{2*r} forms on S through the "
               f"{3*r*b} points form a line spanned by prod q_j (certified)",
               dim == 1 and good and vanish)
    for r in range(1, 5):
        for b in (2 * r + 1, 2 * r + 2):
            lines, _ = surface_lines(r, b, 1, rng, split=False)
            dim, good = surface_dim(r, lines)
            expected = max(1, 6 * r * r + 3 * r + 1 - 3 * r * b)
            info(f"r={r}, b={b}, eps=1: dimension <= {dim} (expected count {expected}); "
                 + ("equals the count" if dim == expected else "differs"))
            ok(f"r={r}, b={b}: dimension equals max(1, expected count) on this smooth "
               "configuration (a test beyond the proved threshold, not used)",
               dim == expected and good)


# ---------------------------------------------------------------- Part C: circuit, no plane

def part_C():
    print("Part C: circuit without a plane (exact)")
    allok = True
    count = 0
    for t in range(2, 8):
        for b in range(max(3, 2 * t + 1), 2 * t + 6):
            N = t * b
            idx = lambda i, k: (i - 1) * b + (k - 1)  # k = b is the apex
            cond = []
            for i in range(1, t + 1):                 # cone sums
                row = [0] * N
                for k in range(1, b + 1):
                    row[idx(i, k)] = 1
                cond.append(row)
            for i in range(2, t + 1):                 # A_{i-1} with leaves of cone i
                for k in range(1, b):
                    row = [0] * N
                    row[idx(i, k)] = 1
                    row[idx(i - 1, b)] = 1
                    cond.append(row)
            for k in range(1, b - 1):                 # seed S_{1,k} with S_{2,k}
                row = [0] * N
                row[idx(1, k)] = 1
                row[idx(2, k)] = 1
                cond.append(row)
            rk = rank_mod(cond, N)
            w = [0] * N
            for k in range(1, b - 1):
                w[idx(1, k)] = 1
            w[idx(1, b - 1)] = -(b - 1)
            w[idx(1, b)] = 1
            for i in range(2, t + 1):
                for k in range(1, b):
                    w[idx(i, k)] = -(b - 1) ** (i - 2)
                w[idx(i, b)] = (b - 1) ** (i - 1)
            kern = all(sum(c * x for c, x in zip(row, w)) == 0 for row in cond)
            # node entries: private (a_V), cone sums, pair sums
            entries = list(w)
            entries += [sum(w[idx(i, k)] for k in range(1, b + 1)) for i in range(1, t + 1)]
            pairs = [(u, v) for u in range(N) for v in range(u + 1, N) if u // b != v // b]
            entries += [w[u] + w[v] for u, v in pairs]
            prim = math.gcd(*[abs(x) for x in entries if x]) == 1
            big = max(abs(x) for x in entries)
            target = b * (b - 1) ** (t - 2)
            sumzero = sum(w) == 0
            sq = sum(x * x for x in w)
            closed = Fraction(b * (b - 1)) + Fraction((b - 1) * ((b - 1) ** (2 * t - 2) - 1), b - 2)
            sumzero &= sq == closed
            norms = True
            for m in range(m0p(t, b), m0p(t, b) + 11):
                priv = 3 * (m - 1) ** 2 - 3 - 3 * (t - 1) * b
                direct = priv * sq + 3 * sum((w[u] + w[v]) ** 2 for u, v in pairs)
                norms &= direct == (3 * m * m - 6 * m) * sq
                total = (sum(w[u] * priv for u in range(N))
                         + 3 * sum(w[u] + w[v] for u, v in pairs))
                norms &= total % 2 == 0
            good = rk == N - 1 and kern and prim and big == target and sumzero and norms
            allok &= good
            count += 1
    ok(f"{count} pairs (t, b), 2 <= t <= 7, max(3,2t+1) <= b <= 2t+5: corank one, "
       "kernel w, primitive, largest entry b(b-1)^(t-2), sum a_V = 0, closed form of "
       "sum a_V^2, norm identity "
       "and parity for 11 degrees each", allok)
    good2 = True
    for b in range(5, 16):
        N = 2 * b
        idx = lambda i, k: (i - 1) * b + (k - 1)
        cond = []
        for i in (1, 2):
            row = [0] * N
            for k in range(1, b + 1):
                row[idx(i, k)] = 1
            cond.append(row)
        for k in range(1, b):                  # S_{1,1} with the leaves of cone 2
            row = [0] * N
            row[idx(1, 1)] = 1
            row[idx(2, k)] = 1
            cond.append(row)
        for k in range(2, b):                  # S_{1,k}, 2 <= k <= b-1, with A_2
            row = [0] * N
            row[idx(1, k)] = 1
            row[idx(2, b)] = 1
            cond.append(row)
        w = [0] * N
        w[idx(1, 1)] = 1
        for k in range(2, b):
            w[idx(1, k)] = -(b - 1)
        w[idx(1, b)] = (b - 1) * (b - 2) - 1
        for k in range(1, b):
            w[idx(2, k)] = -1
        w[idx(2, b)] = b - 1
        kern = all(sum(c * x for c, x in zip(row, w)) == 0 for row in cond)
        pairs = [(u, v) for u in range(b) for v in range(b, N)]
        entries = list(w) + [w[u] + w[v] for u, v in pairs]
        good2 &= (rank_mod(cond, N) == N - 1 and kern and len(cond) == N - 1
                  and math.gcd(*[abs(x) for x in entries if x]) == 1
                  and max(abs(x) for x in entries) == b * (b - 2) and sum(w) == 0)
    ok("t = 2, 5 <= b <= 15: the second circuit (seed S_{1,1}) has corank-one zero set, "
       "is primitive, has class 0 and largest entry b(b-2)", good2)


# ---------------------------------------------------------------- Part D: thresholds

def m0(t, b):
    """Proposition 2 of research/quadric-cone-residuals.md (with the plane)."""
    k = min(t, 3)
    return max(2 * (t - k) + k * b + 1, 2 * t + 4, 2 * t + b - 1)


def m0p(t, b):
    """The threshold m0'(t, b) of Proposition 6 of the note (no plane), b >= 3."""
    if t == 1:
        return b + 1
    k = min(t, 3)
    return max(2 * (t - k) + k * b, 2 * t + 2 * b - 4, 2 * t + b - 1)


def bmax(t, m, thr, lo):
    """largest b >= lo with thr(t, b) <= m, or None (thr is increasing in b)."""
    if thr(t, lo) > m:
        return None
    b = lo
    while thr(t, b + 1) <= m:
        b += 1
    return b


def best_plane(m, bmin):
    """best (log E, t, b) with b >= bmin(t), m0(t, b) <= m, E = b (b-1)^(t-1)."""
    best = None
    for t in range(1, m // 2 + 1):
        b = bmax(t, m, m0, max(3, bmin(t)))
        if b is None:
            continue
        le = math.log(b) + (t - 1) * math.log(b - 1)
        if best is None or le > best[0]:
            best = (le, t, b)
    return best


def best_noplane(m):
    best = None
    for t in range(2, m // 2 + 1):
        b = bmax(t, m, m0p, max(3, 2 * t + 1))
        if b is None:
            continue
        le = math.log(b) + (t - 2) * math.log(b - 1)
        if best is None or le > best[0]:
            best = (le, t, b)
    return best


def log_chained(m):
    t = (m - 1) // 3
    return math.log(3) + (t - 1) * math.log(2)


def part_D():
    print("Part D: thresholds and growth")
    ok("plane thresholds m0(t, 2t+3) = 6, 15, 28, 36, 44 for t = 1..5 and 8t+4 for "
       "3 <= t <= 200",
       [m0(t, 2 * t + 3) for t in range(1, 6)] == [6, 15, 28, 36, 44]
       and all(m0(t, 2 * t + 3) == 8 * t + 4 for t in range(3, 201)))
    ok("no-plane thresholds m0'(t, 2t+1) = 10, 21, 29 for t = 2..4 and 8t-3 for "
       "3 <= t <= 200",
       [m0p(t, 2 * t + 1) for t in range(2, 5)] == [10, 21, 29]
       and all(m0p(t, 2 * t + 1) == 8 * t - 3 for t in range(3, 201)))
    rows = []
    for m in (28, 40, 100, 200, 400, 1000, 2000):
        new = best_plane(m, lambda t: 2 * t + 3)
        old = best_plane(m, lambda t: 4 * t + 1)
        npl = best_noplane(m)
        rows.append((m, new, old, npl))
        l10 = math.log(10)
        info(f"m={m}: plane (t,b)=({new[1]},{new[2]}) log10 E={new[0]/l10:.1f}; "
             f"predecessor ({old[1]},{old[2]}) {old[0]/l10:.1f}; "
             f"no plane ({npl[1]},{npl[2]}) {npl[0]/l10:.1f}; "
             f"chained cones {log_chained(m)/l10:.1f}")
    ok("old column reproduces research/quadric-cone-residuals.md, Corollary 9 table "
       "(log10 3.3, 10.3, 24.7, 57.7, 174.4, 394.3 at m = 40..2000)",
       [round(r[2][0] / math.log(10), 1) for r in rows[1:]]
       == [3.3, 10.3, 24.7, 57.7, 174.4, 394.3])
    # closed forms
    okA = okC = True
    first_better = None
    for m in range(21, 4001):
        if m >= 28:
            t = (m - 4) // 8
            b = 2 * t + 3
            okA &= m0(t, b) <= m and t >= 3
            le = math.log(b) + (t - 1) * math.log(b - 1)
            okA &= le >= (m - 11) / 8 * math.log((m - 3) / 4)
        tp = (m + 3) // 8
        bp = 2 * tp + 1
        okC &= m0p(tp, bp) <= m and tp >= 3
        lep = math.log(bp) + (tp - 2) * math.log(bp - 1)
        okC &= lep >= (m - 12) / 8 * math.log((m - 4) / 4)
    ok("Corollary 5: for 28 <= m <= 4000, t = floor((m-4)/8), b = 2t+3 is admissible and "
       "log E >= (m-11)/8 log((m-3)/4)", okA)
    ok("Corollary 9: for 21 <= m <= 4000, t = floor((m+3)/8), b = 2t+1 is admissible "
       "without a plane and log E >= (m-12)/8 log((m-4)/4)", okC)
    newl = {m: best_plane(m, lambda t: 2 * t + 3) for m in range(6, 2001)}
    oldl = {m: best_plane(m, lambda t: 4 * t + 1) for m in range(6, 2001)}
    cmp_ = [m for m in range(7, 2001) if newl[m][0] > log_chained(m) + 1e-9]
    info("plane version beats the chained cones at m in "
         + compress(cmp_) + " within 7..2000")
    worse = [m for m in range(7, 2001) if newl[m][0] < oldl[m][0] - 1e-9]
    ok("the new plane bound is never below the predecessor's for 7 <= m <= 2000",
       not worse)
    first = min(m for m in range(7, 2001)
                if all(newl[mm][0] > log_chained(mm) + 1e-9 for mm in range(m, 2001)))
    info(f"from m = {first} on (up to 2000) the plane version is strictly above the "
         "chained cones")


def compress(L):
    if not L:
        return "none"
    out, s, p = [], L[0], L[0]
    for x in L[1:]:
        if x == p + 1:
            p = x
            continue
        out.append(f"{s}-{p}" if s != p else f"{s}")
        s = p = x
    out.append(f"{s}-{p}" if s != p else f"{s}")
    return ",".join(out)


# ---------------------------------------------------------------- Part E: cone bound

def part_E(rng):
    print("Part E: cone bound, modulo p (consistency check)")
    # coordinates (s0, s1, y0, y1, y2, y3); L = {y = 0}; K = y0 y3 - y1 y2;
    # ruling: y0 = lam y1, y2 = lam y3; Lambda_lam spanned by e_s0, e_s1, (lam,1,0,0),
    # (0,0,lam,1) in the y-coordinates.
    n = 6
    F = {}
    for e in monos(n, 3):
        c = rng.randint(-3, 3)
        if c:
            F[e] = c
    K = {(0, 0, 1, 0, 0, 1): 1, (0, 0, 0, 1, 1, 0): -1}
    for m in (3, 4, 5):
        cols = monos(n, m)
        cidx = {e: i for i, e in enumerate(cols)}
        results = {}
        for b in (m, m + 1):
            lams = list(range(1, b + 1))
            rows = []
            for lam in lams:
                # parametrize Lambda by (a0, a1, c0, c1) -> (a0, a1, lam c0, c0, lam c1, c1)
                Amat = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, lam, 0],
                        [0, 0, 1, 0], [0, 0, 0, lam], [0, 0, 0, 1]]
                def restrict(f):
                    out = {}
                    lin = [linear_form(Amat[i]) for i in range(n)]
                    for e, c in f.items():
                        term = {(0, 0, 0, 0): c}
                        for i, a in enumerate(e):
                            for _ in range(a):
                                term = poly_mul(term, lin[i])
                        for k, v in term.items():
                            out[k] = out.get(k, 0) + v
                    return {k: v for k, v in out.items() if v}
                FL = restrict(F)
                tcols = monos(4, m)
                tidx = {e: i for i, e in enumerate(tcols)}
                # quotient S_m(Lambda) / F_L S_{m-3}(Lambda): basis via rank, we use the
                # condition "restriction lies in span(F_L * monomials)" by stacking.
                span = []
                for e in monos(4, m - 3):
                    h = poly_mul(FL, {e: 1})
                    row = [0] * len(tcols)
                    for k, v in h.items():
                        row[tidx[k]] = v
                    span.append(row)
                images = []
                for e in cols:
                    h = restrict({e: 1})
                    row = [0] * len(tcols)
                    for k, v in h.items():
                        row[tidx[k]] = v
                    images.append(row)
                rows.append((span, images))
            # The space V_b = {G : G|_Lambda in span for all Lambda}.  Its dimension is
            # dim S_m - rank of the composite to the product of quotients.  Compute the
            # quotient maps by projecting with a complement found modulo P.
            total_rank_cols = []
            blocks = []
            for span, images in rows:
                blocks.append(quotient_matrix(span, images))
            big = []
            for blk in blocks:
                big += blk
            rk = rank_mod(big, len(cols))
            results[b] = len(cols) - rk
        # dim (K, F)_m = dim K S_{m-2} + dim F S_{m-3} - dim K F S_{m-5}
        dimKF = (math.comb(m - 2 + 5, 5) + math.comb(m - 3 + 5, 5)
                 - (math.comb(m - 5 + 5, 5) if m >= 5 else 0))
        ok(f"m={m}: b=m+1 cone surfaces force G in (K,F)_m (dim {results[m+1]} = "
           f"{dimKF}); b=m leaves dim {results[m]} > {dimKF}",
           results[m + 1] == dimKF and results[m] > dimKF)


def quotient_matrix(span, images):
    """Rows of a matrix whose kernel on the 'images' coordinates is the set of G with
    image in span(span), computed modulo P: return the transposed composite of the
    images with a basis of linear functionals vanishing on span."""
    ncol = len(span[0])
    # functionals vanishing on span: nullspace of span (as rows) acting on vectors
    funcs = nullspace_rows(span, ncol)
    out = []
    for fvec in funcs:
        out.append([sum(a * b for a, b in zip(fvec, img)) % P for img in images])
    return out


def nullspace_rows(rows, ncol):
    """basis of {f : rows . f = 0} modulo P."""
    M = [[x % P for x in r] for r in rows]
    piv_cols = []
    rank = 0
    for col in range(ncol):
        piv = None
        for i in range(rank, len(M)):
            if M[i][col]:
                piv = i
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][col], P - 2, P)
        M[rank] = [(x * inv) % P for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col]:
                f = M[i][col]
                M[i] = [(a - f * b) % P for a, b in zip(M[i], M[rank])]
        piv_cols.append(col)
        rank += 1
    free = [c for c in range(ncol) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [0] * ncol
        v[fc] = 1
        for r, pc in enumerate(piv_cols):
            v[pc] = (-M[r][fc]) % P
        basis.append(v)
    return basis


def main():
    rng = random.Random(20261229)
    part_A(rng)
    part_B(rng)
    part_C()
    part_D()
    part_E(rng)
    print("all checks passed")


if __name__ == "__main__":
    main()
