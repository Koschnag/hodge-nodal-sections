"""Checks for research/ruling-cone-circuits.md.

Setting.  Coordinates z0..z5 on P^5.  L0 = V(z1, z2, z3, z4) is a line, K = z1 z4 - z2 z3
is a quadric of rank 4 with vertex L0, and for t in Q the 3-space
Lambda_t = V(z1 - t z2, z3 - t z4) lies in V(K); these 3-spaces form one family.
X = V(F) is a smooth cubic fourfold containing the plane Pi = V(l1, l2, l3) with

    l1 = z0 - z1 - z3,   l2 = z5 - z2 - z4,   l3 = z1 + z2 - z3 + 2 z4,

and F | L0 = z0 z5 (z0 - z5), so X n L0 = {o, o', o''} = {e0, e5, e0 + e5}.  For
distinct t_1..t_a, S_k = X n Lambda_{t_k} are cubic surfaces; any two meet exactly in
o, o', o'', and Pi meets S_k in one point z_k.  T = Pi + S_1 + ... + S_a.

Part A (exact over Q, integer combinatorics and rational linear algebra):
  * the tangent cone of T at o is the cone over a lines of one ruling of the smooth
    quadric y1 y4 = y2 y3 in P^3; the cokernel of restriction
    S_j(C^4) -> (+)_k S_j(tau_k) has dimension (a-j-1)(j+1) for j <= a-2 and 0 for
    j >= a-1 (a = 2..7);
  * in the coordinates (a_Pi, a_1..a_a) of a_Pi n(Pi) + sum a_k n(S_k) the node forms
    are a_Pi, a_k, a_Pi + a_k (at z_k) and a_1 + ... + a_a (at o, o', o'').  The script
    enumerates all circuits (corank-one flats) for a = 2..7, checks that
    w = (1, -1, ..., -1) is one of them, with entries 0, +-1 and -a, and that no
    circuit has an entry larger than a in absolute value;
  * the norm identity of research/nodal-link-norms.md, Theorem 1, with the
    one-ruling entries:  |w|^2 = w^2 - Q_L for a = 2..12, m = 2..30, where the
    curve self-intersections on B_s = D n D' come from adjunction; with r of the a
    surfaces in the other ruling at o, o', o'' (0 < r < a) the identity fails;
    d_w = 3 w^2 - (w.h^2)^2 = 8.

Part B (modulo the prime p = 1000003, with lifting to characteristic zero as explained
in the note): for (a, m) = (2, 4), (3, 4), (4, 5) by default, and (5, 6), (6, 7) with
--extended, all at or near the threshold m = a + 1, an explicit integral
G in I_W I_Pi of degree m, where W = union of the Lambda_k, gives D = X n V(G).  The script
certifies:
  * X smooth (degree-7 Macaulay matrix of the partials of F of full rank 792) and
    each S_k smooth (degree-5 Macaulay matrix of the partials of F|Lambda_k);
  * on S_k the singular points of D are Sigma_k = V(F, dG/dz1, dG/dz3) in Lambda_k
    (valid because the explicit G lies in I_W I_Pi, so G vanishes on Lambda_k; for a
    general G in H^0(I_T(m)) the normal derivatives must be corrected by
    (G|Lambda / F|Lambda) dF);
    V(Sigma_k, h) is empty for a linear form h, so Sigma_k is a finite complete
    intersection; (S/J_k)_{2m-1} has dimension 3(m-1)^2 and multiplication by a
    generic linear form over h has a squarefree minimal polynomial of degree
    3(m-1)^2, so Sigma_k is reduced (its points are nodes of D); o, o', o'', z_k lie
    on Sigma_k;
  * the same for the degeneracy scheme Sigma_Pi of the plane, with m^2 + 3 points
    containing z_1..z_a;
  * mu = 3a(m-1)^2 + m^2 + 6 - 4a, and rank ev(S_{2m-3}) = mu - (a + 1) on the
    nodes, so delta_B = a + 1.

Not checked here: Bertini off T for general G, the openness arguments, the cited
first-jets results, and the gluing argument of the note's Proposition 3, which this
computation tests at its threshold.

Run from the repository root:

    python3 -B checks/ruling_cone_circuits.py              # about forty seconds
    python3 -B checks/ruling_cone_circuits.py --extended   # adds (a, m) = (5, 6), (6, 7),
                                                           # about two and a half minutes

Expected output: sixteen lines beginning with "ok" (twenty-four with --extended),
then "all checks passed"; the exit status is 0.
"""
import itertools
import random
import sys
import time
from fractions import Fraction
from math import comb, gcd as igcd

import numpy as np

P = 1000003
FAILED = []


def ok(label, cond):
    print(("ok    " if cond else "FAIL  ") + label, flush=True)
    if not cond:
        FAILED.append(label)


# ---------------------------------------------------------------- monomials
_MONO = {}


def monos(n, d):
    key = (n, d)
    if key not in _MONO:
        if n == 1:
            L = [(d,)]
        else:
            L = [(i,) + r for i in range(d, -1, -1) for r in monos(n - 1, d - i)]
        _MONO[key] = (L, {e: k for k, e in enumerate(L)})
    return _MONO[key][0]


def mindex(n, d):
    monos(n, d)
    return _MONO[(n, d)][1]


# ---------------------------------------------------------------- exact linear algebra over Q
def rank_Q(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    if not M:
        return 0
    r = 0
    ncol = len(M[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r


def kernel_Q(rows, n):
    """kernel of the linear map Q^n -> Q^len(rows) given by the rows."""
    M = [[Fraction(x) for x in r] for r in rows]
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv]
    out = []
    for f in free:
        v = [Fraction(0)] * n
        v[f] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -M[i][f]
        out.append(v)
    return out


def primitive(v):
    den = 1
    for x in v:
        den = den * x.denominator // igcd(den, x.denominator)
    w = [int(x * den) for x in v]
    g = 0
    for x in w:
        g = igcd(g, abs(x))
    w = [x // g for x in w]
    s = next(x for x in w if x != 0)
    return tuple(x if s > 0 else -x for x in w)


# ---------------------------------------------------------------- Part A
def gluing_lengths(a, ts):
    """dim coker(S_j(C^4) -> (+)_k S_j(tau_k)), tau_k = {y1 = t y2, y3 = t y4}."""
    out = []
    for j in range(a + 1):
        rows = []
        for e in monos(4, j):
            row = [0] * (a * (j + 1))
            for k, t in enumerate(ts):
                # y1^e1 y2^e2 y3^e3 y4^e4 -> t^(e1+e3) y2^(e1+e2) y4^(e3+e4)
                row[k * (j + 1) + (e[2] + e[3])] += Fraction(t) ** (e[0] + e[2])
            rows.append(row)
        out.append(a * (j + 1) - rank_Q(rows))
    return out


def lattice_forms(a):
    n = a + 1
    E = [[int(i == j) for i in range(n)] for j in range(n)]
    forms = [("priv Pi", E[0])]
    forms += [("priv S%d" % k, E[k]) for k in range(1, n)]
    forms += [("z%d" % k, [x + y for x, y in zip(E[0], E[k])]) for k in range(1, n)]
    forms += [("o,o',o''", [0] + [1] * a)]
    return forms


def circuits(a):
    forms = lattice_forms(a)
    vecs = [f for _, f in forms]
    found = set()
    for sub in itertools.combinations(range(len(vecs)), a):
        rows = [vecs[i] for i in sub]
        if rank_Q(rows) != a:
            continue
        ker = kernel_Q(rows, a + 1)
        found.add(primitive(ker[0]))
    data = []
    for c in found:
        entries = [sum(x * y for x, y in zip(f, c)) for f in vecs]
        data.append((c, entries))
    return forms, data


def part_A():
    ts = [1, -1, 3, 4, -2, 5, 7]
    good = True
    for a in range(2, 8):
        L = gluing_lengths(a, ts[:a])
        exp = [(a - j - 1) * (j + 1) if j <= a - 2 else 0 for j in range(a + 1)]
        good &= (L == exp) and sum(L) == comb(a + 1, 3)
    ok("tangent cone at o: coker S_j -> (+) S_j(tau_k) has dim (a-j-1)(j+1), zero for "
       "j >= a-1, total C(a+1,3)  (a = 2..7, exact over Q)", good)

    summary = []
    good = True
    for a in range(2, 8):
        forms, data = circuits(a)
        w = tuple([1] + [-1] * a)
        by = dict(data)
        mx = max(max(abs(x) for x in ent) for _, ent in data)
        ew = by.get(w)
        good &= ew is not None and mx == a
        if ew is not None:
            lab = dict((n, v) for (n, _), v in zip(forms, ew))
            good &= lab["o,o',o''"] == -a and all(lab["z%d" % k] == 0 for k in range(1, a + 1))
            good &= lab["priv Pi"] == 1 and all(lab["priv S%d" % k] == -1 for k in range(1, a + 1))
            # Lemma 2 of segre-plane-circuits: nodes outside the support carry at most two
            # surfaces of the circuit (z_k carries Pi and S_k)
        n_max = sum(1 for _, ent in data if max(abs(x) for x in ent) == a)
        summary.append("a=%d: %d circuits, %d with entry %d" % (a, len(data), n_max, a))
    ok("circuits of span(n(Pi), n(S_k)): w = n(Pi) - sum n(S_k) is a circuit with entries "
       "1, -1, 0 (at z_k), -a (at o, o', o''), and max |entry| = a  [" + "; ".join(summary) + "]",
       good)

    good = True
    bad_mixed = True
    for a in range(2, 13):
        w2 = 3 * a * a - 2 * a + 3          # (Pi - a h^2)^2
        wh = 1 - 3 * a                      # (Pi - a h^2).h^2
        good &= 3 * w2 - wh * wh == 8
        for m in range(2, 31):
            CPi2 = -m * m                   # plane curve of degree m on B_s (adjunction)
            CS2 = 3 * m * (m - 1) - 3 * m * (2 * m - 3)   # curve in |O_S(m)| on B_s
            QL = CPi2 + a * CS2             # cross terms vanish on B_s
            direct = (m * m + 3 - a) + a * (3 * (m - 1) ** 2 - 4) + 3 * a * a
            good &= direct == w2 - QL
            good &= CS2 == 3 - 3 * (m - 1) ** 2
            for r in range(1, a):
                mixed = (m * m + 3 - a) + a * (3 * (m - 1) ** 2 - 4) + 3 * (a - 2 * r) ** 2
                bad_mixed &= mixed != w2 - QL
    ok("norm identity |w|^2 = w^2 - Q_L with one-ruling entries for a = 2..12, m = 2..30; "
       "d_w = 8; C_S^2 = 3 - 3(m-1)^2 agrees with adjunction", good)
    ok("with 0 < r < a surfaces in the other ruling at o, o', o'' the identity fails", bad_mixed)


# ---------------------------------------------------------------- polynomials mod P (dicts)
def padd(*L):
    c = {}
    for a in L:
        for e, x in a.items():
            c[e] = (c.get(e, 0) + x) % P
    return {e: x for e, x in c.items() if x}


def pmul(a, b):
    c = {}
    for e, x in a.items():
        for f, y in b.items():
            k = tuple(i + j for i, j in zip(e, f))
            c[k] = (c.get(k, 0) + x * y) % P
    return {e: x for e, x in c.items() if x}


def pscale(a, s):
    return {e: x * s % P for e, x in a.items() if x * s % P}


def pdiff(a, i):
    c = {}
    for e, x in a.items():
        if e[i]:
            f = list(e)
            f[i] -= 1
            c[tuple(f)] = (c.get(tuple(f), 0) + x * e[i]) % P
    return {e: x for e, x in c.items() if x}


def lin(coeffs):
    n = len(coeffs)
    return {tuple(int(j == i) for j in range(n)): c % P for i, c in enumerate(coeffs) if c % P}


def var(i, n=6):
    return {tuple(int(j == i) for j in range(n)): 1}


def peval(a, pt):
    s = 0
    for e, c in a.items():
        v = c
        for x, k in zip(pt, e):
            v = v * pow(x % P, k, P) % P
        s += v
    return s % P


def rnd_form(n, d, rng, lo=-9, hi=9):
    return {e: rng.randint(lo, hi) % P for e in monos(n, d) if rng.randint(lo, hi) % P}


def degree(a):
    return max(sum(e) for e in a) if a else -1


# ---------------------------------------------------------------- linear algebra mod P
def rref(M):
    M = np.array(M, dtype=np.int64) % P
    r = 0
    piv = []
    nr, nc = M.shape
    for c in range(nc):
        if r == nr:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            M[[r, k]] = M[[k, r]]
        M[r] = M[r] * pow(int(M[r, c]), P - 2, P) % P
        col = M[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            M[idx] = (M[idx] - np.outer(col[idx], M[r]) % P) % P
        piv.append(c)
        r += 1
    return M[:r], piv


def rank_mod(M):
    M = np.array(M, dtype=np.int64)
    if M.shape[0] > M.shape[1]:
        M = M.T
    return len(rref(M)[1])


def poly_trim(a):
    a = [int(x) % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_mod(a, b):
    a = poly_trim(a)
    b = poly_trim(b)
    inv = pow(b[-1], P - 2, P)
    while len(a) >= len(b):
        c = a[-1] * inv % P
        s = len(a) - len(b)
        for i, y in enumerate(b):
            a[s + i] = (a[s + i] - c * y) % P
        a = poly_trim(a)
    return a


def poly_gcd(a, b):
    a, b = poly_trim(a), poly_trim(b)
    while b:
        a, b = b, poly_mod(a, b)
    return a


class Quotient:
    """(k[x_1..x_n]/J)_D via a reduced row echelon basis of J_D."""

    def __init__(self, gens, n, D):
        self.n, self.D = n, D
        cols = mindex(n, D)
        rows = []
        for g in gens:
            dg = degree(g)
            if dg > D:
                continue
            for mono in monos(n, D - dg):
                r = np.zeros(len(cols), dtype=np.int64)
                for e, c in g.items():
                    r[cols[tuple(i + j for i, j in zip(e, mono))]] += c
                rows.append(r % P)
        self.ncols = len(cols)
        if rows:
            self.R, self.piv = rref(np.array(rows))
        else:
            self.R, self.piv = np.zeros((0, len(cols)), dtype=np.int64), []
        ps = set(self.piv)
        self.free = [c for c in range(len(cols)) if c not in ps]
        self.N = len(self.free)

    def nf(self, V):
        V = np.array(V, dtype=np.int64) % P
        if not self.piv:
            return V[:, self.free]
        A = V[:, self.piv]
        return (V[:, self.free] - (A @ self.R[:, self.free]) % P) % P

    def mult(self, f, Q2):
        """matrix of multiplication by f from self (degree D) to Q2 (degree D + deg f)."""
        L = monos(self.n, self.D)
        cols = mindex(self.n, Q2.D)
        V = np.zeros((self.N, Q2.ncols), dtype=np.int64)
        for i, c in enumerate(self.free):
            b = L[c]
            for e, x in f.items():
                V[i, cols[tuple(u + v for u, v in zip(b, e))]] += x
        return Q2.nf(V)


def inverse_mod(M):
    n = M.shape[0]
    A = np.concatenate([np.array(M, dtype=np.int64) % P, np.eye(n, dtype=np.int64)], axis=1)
    R, piv = rref(A)
    if piv[:n] != list(range(n)):
        return None
    return R[:, n:]


def certify_scheme(gens, n, D, N, rng, label):
    """finite (no point on V(h)), dim N in degrees D and D+1, reduced."""
    h = lin([rng.randrange(1, P) for _ in range(n)])
    QH = Quotient(gens + [h], n, D)
    finite = QH.N == 0
    Q0 = Quotient(gens, n, D)
    Q1 = Quotient(gens, n, D + 1)
    dims = (Q0.N == N and Q1.N == N)
    reduced = False
    if finite and dims:
        H = Q0.mult(h, Q1)
        Hi = inverse_mod(H)
        for _ in range(4):
            ell = lin([rng.randint(-50, 50) for _ in range(n)])
            Mm = (Q0.mult(ell, Q1) @ Hi) % P          # multiplication by ell/h
            v = np.array([rng.randrange(P) for _ in range(N)], dtype=np.int64)
            Kry = [v]
            for _ in range(N):
                Kry.append((Kry[-1] @ Mm) % P)
            Kry = np.array(Kry)                          # (N+1) x N
            R, piv = rref(Kry.T)                         # columns = Krylov vectors
            if len(piv) != N:
                continue
            # minimal polynomial: Kry[N] = sum c_i Kry[i]
            c = R[:, N]
            mp = [(-int(x)) % P for x in c] + [1]
            dmp = [(i * mp[i]) % P for i in range(1, len(mp))]
            if len(poly_gcd(mp, dmp)) == 1:
                reduced = True
                break
    return finite, dims, reduced, Q0


# ---------------------------------------------------------------- the configuration
L1 = lin([1, -1, 0, -1, 0, 0])
L2 = lin([0, 0, -1, 0, -1, 1])
L3 = lin([0, 1, 1, -1, 2, 0])
KQ = padd(pmul(var(1), var(4)), pscale(pmul(var(2), var(3)), P - 1))
# plane parametrization z = M u
MPI = [[2, 1, 2], [1, 0, 0], [0, 1, 0], [1, 1, 2], [0, 0, 1], [0, 1, 1]]
PTS_L0 = [(1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1), (1, 0, 0, 0, 0, 1)]
TS = [1, -1, 3, 4, -2, 5, 7]


def cubic(seed):
    rng = random.Random(seed)
    z = lambda i: var(i)
    rest = [e for e in monos(6, 2) if any(e[1:5])]
    q1 = padd(pmul(z(0), z(5)), {e: rng.randint(-3, 3) % P for e in rest})
    q2 = padd(pscale(pmul(z(0), z(5)), P - 1), {e: rng.randint(-3, 3) % P for e in rest})
    q3 = {e: rng.randint(-3, 3) % P for e in monos(6, 2)}
    return padd(pmul(L1, q1), pmul(L2, q2), pmul(L3, q3))


def smooth_X(F):
    parts = [pdiff(F, i) for i in range(6)]
    Q = Quotient(parts, 6, 7)
    return Q.N == 0


def lam(t, which):
    # Lambda_t = V(z1 - t z2, z3 - t z4)
    return lin([0, 1, -t, 0, 0, 0]) if which == 0 else lin([0, 0, 0, 1, -t, 0])


def section(a, m, seed):
    rng = random.Random(seed)
    ts = TS[:a]
    Phi = padd(*[pmul(l, rnd_form(6, m - 3, rng)) for l in (L1, L2, L3)])
    G = pmul(KQ, Phi)
    prods = [({(0,) * 6: 1}, 0)]
    for k in range(a):
        prods = [(pmul(p, lam(ts[k], w)), 0) for p, _ in prods for w in (0, 1)]
    for l in (L1, L2, L3):
        for p, _ in prods:
            c = rng.randint(-9, 9)
            if c:
                G = padd(G, pscale(pmul(pmul(l, p), rnd_form(6, m - a - 1, rng)), c % P))
    return G


def to_lambda(f, t):
    """restrict a form on P^5 to Lambda_t, coordinates (z0, z2, z4, z5)."""
    out = {}
    for e, c in f.items():
        k = (e[0], e[1] + e[2], e[3] + e[4], e[5])
        out[k] = (out.get(k, 0) + c * pow(t % P, e[1] + e[3], P)) % P
    return {e: x for e, x in out.items() if x}


def lambda_coords(pt, t):
    assert pt[1] == t * pt[2] and pt[3] == t * pt[4]
    return (pt[0], pt[2], pt[4], pt[5])


class PlaneRestrict:
    """restriction of forms on P^5 to Pi via z = M u, as dense vectors in u."""

    def __init__(self, dmax):
        self.tab = {(0,) * 6: {(0, 0, 0): 1}}
        self.lins = [lin(row) for row in MPI]
        for d in range(1, dmax + 1):
            for e in monos(6, d):
                i = next(k for k in range(6) if e[k])
                f = list(e)
                f[i] -= 1
                self.tab[e] = pmul(self.tab[tuple(f)], self.lins[i])

    def restrict(self, f):
        return padd(*[pscale(self.tab[e], c) for e, c in f.items()])


def part_B(a, m, seed=1):
    t0 = time.time()
    F = None
    for s in range(1, 50):
        F = cubic(s)
        if smooth_X(F):
            break
    ok("a=%d m=%d: X = V(F) smooth (rank of the degree-7 Macaulay matrix of the partials is "
       "792 mod p), Pi c X, F|L0 = z0 z5 (z0 - z5)" % (a, m),
       smooth_X(F) and all(peval(F, p) == 0 for p in PTS_L0)
       and not PlaneRestrict(3).restrict(F))
    rng = random.Random(1000 + 17 * a + m)
    G = section(a, m, seed)
    ts = TS[:a]
    d = 2 * m - 3
    D = d + 2
    G1, G3 = pdiff(G, 1), pdiff(G, 3)
    blocks = []
    sizes = []
    good_S = True
    shared_ok = True
    for k, t in enumerate(ts):
        FL = to_lambda(F, t)
        GL = to_lambda(G, t)
        smoothS = Quotient([pdiff(FL, i) for i in range(4)], 4, 5).N == 0
        J = [FL, to_lambda(G1, t), to_lambda(G3, t)]
        N = 3 * (m - 1) ** 2
        fin, dims, red, Q0 = certify_scheme(J, 4, D, N, rng, "S%d" % k)
        good_S &= smoothS and not GL and fin and dims and red
        # shared points o, o', o'' and z_k
        u = (t * (2 - t), 2 - t, -(t + 1))
        zk = tuple(sum(MPI[i][j] * u[j] for j in range(3)) for i in range(6))
        pts = [lambda_coords(p, t) for p in PTS_L0] + [lambda_coords(zk, t)]
        shared_ok &= all(peval(g, q) == 0 for g in J for q in pts)
        phi = rnd_form(4, 2, rng, 1, 9)
        # evaluation block: monomials of S_d restricted to Lambda_t, times phi, normal form
        cols = mindex(4, D)
        V = np.zeros((len(monos(6, d)), len(cols)), dtype=np.int64)
        for r, e in enumerate(monos(6, d)):
            base = (e[0], e[1] + e[2], e[3] + e[4], e[5])
            c0 = pow(t % P, e[1] + e[3], P)
            for f, x in phi.items():
                V[r, cols[tuple(u_ + v_ for u_, v_ in zip(base, f))]] += c0 * x
        Q2 = Quotient(J, 4, D + 2)
        unit = Q0.mult(phi, Q2)
        good_S &= rank_mod(unit) == N
        blocks.append(Q0.nf(V % P))
        sizes.append(N)
    ok("a=%d m=%d: each S_k smooth, Sigma_k = V(F, dG/dz1, dG/dz3) finite, 3(m-1)^2 = %d "
       "reduced points, contains o, o', o'', z_k" % (a, m, 3 * (m - 1) ** 2), good_S and shared_ok)
    # the plane
    PR = PlaneRestrict(max(d, m))
    nd = [pdiff(F, j) for j in (0, 3, 5)]
    gd = [pdiff(G, j) for j in (0, 3, 5)]
    fr = [PR.restrict(x) for x in nd]
    gr = [PR.restrict(x) for x in gd]
    minors = [padd(pmul(fr[i], gr[j]), pscale(pmul(fr[j], gr[i]), P - 1))
              for i, j in ((0, 1), (0, 2), (1, 2))]
    NPi = m * m + 3
    fin, dims, red, Q0 = certify_scheme(minors, 3, D, NPi, rng, "Pi")
    zpts = []
    for t in ts:
        zpts.append((t * (2 - t), 2 - t, -(t + 1)))
    shared = all(peval(g, q) == 0 for g in minors for q in zpts)
    phi = rnd_form(3, 2, rng, 1, 9)
    cols = mindex(3, D)
    V = np.zeros((len(monos(6, d)), len(cols)), dtype=np.int64)
    for r, e in enumerate(monos(6, d)):
        f = pmul(PR.tab[e], phi)
        for u_, x in f.items():
            V[r, cols[u_]] += x
    Q2 = Quotient(minors, 3, D + 2)
    unit = rank_mod(Q0.mult(phi, Q2)) == NPi
    blocks.append(Q0.nf(V % P))
    ok("a=%d m=%d: Sigma_Pi finite, m^2+3 = %d reduced points, contains z_1..z_a"
       % (a, m, NPi) + ("" if fin and dims and red and shared and unit else
                        " %s" % ((fin, dims, red, shared, unit),)),
       fin and dims and red and shared and unit)
    mu = sum(sizes) + NPi - 3 * (a - 1) - a
    rk = rank_mod(np.concatenate(blocks, axis=1))
    ok("a=%d m=%d: mu = %d = 3a(m-1)^2 + m^2 + 6 - 4a, rank ev(S_%d) = %d = mu - (a+1), "
       "so delta_B = a + 1 = %d  [%.0fs]"
       % (a, m, mu, d, rk, a + 1, time.time() - t0),
       mu == 3 * a * (m - 1) ** 2 + m * m + 6 - 4 * a and mu - rk == a + 1)


def main(extended=False):
    part_A()
    cases = [(2, 4), (3, 4), (4, 5)]
    if extended:
        cases += [(5, 6), (6, 7)]
    for a, m in cases:
        part_B(a, m)
    if FAILED:
        print("FAILED:", len(FAILED))
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main(extended="--extended" in sys.argv)
