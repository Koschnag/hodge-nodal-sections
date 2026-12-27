"""Checks for research/chained-cone-circuits.md.

Setting.  X = V(F) is a smooth cubic fourfold containing the plane Pi = V(l1, l2, l3) of
checks/ruling_cone_circuits.py.  For each cone i = 1..t choose four linear forms
k1, k2, k3, k4 with vertex line L_i = V(k1..k4), and three 3-spaces
Lambda_s = V(k1 - s k2, k3 - s k4) through L_i (s in {s1, s2, s3}).  They lie on the
rank-4 quadric K_i = k1 k4 - k2 k3.  The cubic surfaces X n Lambda_s are called the
leaves (s1, s2) and the apex (s3) of cone i.  T = Pi + all 3t cubic surfaces, N = 3t.
In the coordinates (a_Pi, a_V) of a_Pi n(Pi) + sum a_V n(V) the node forms are:
private nodes e_Pi, e_V; the point z_V = Pi n V: e_Pi + e_V; the three cone points
on L_i: the sum over cone i; the three points of V n V' for V, V' in different cones:
e_V + e_V'.  The designed zero set is z at the two leaves of cone 1, the cone points
of every cone, and the points of A_{i-1} n T for the leaves T of cone i (i >= 2).

Part A (exact over Q / Z):
  * for t = 1..8 the designed zero set has rank 3t, its kernel is spanned by the
    primitive vector w_t with a_Pi = 1, leaves of cone 1 equal to -1, apex of cone i
    equal to 2^i, leaves of cone i >= 2 equal to -2^(i-1); the largest entry is
    3 * 2^(t-1); the cubic-surface coefficients sum to 0, so the class is [Pi];
  * the norm identity of research/nodal-link-norms.md, Theorem 1:
    |w|^2 = 3 + m^2 + (3m^2 - 6m) sum a_V^2 = 3 + m^2 + 2(4^t - 1)(3m^2 - 6m), by direct
    count of nodes, for t = 1..8 and max(4, 3t+1) <= m <= 40; the parity of
    nodal-link-norms Proposition 6, sum n_x = m + 1 mod 2;
  * for t = 1, 2 all circuits of the lattice spanned by the 3t + 1 vectors are
    enumerated from the cofactors of 0/1 matrices (floating-point determinants rounded
    to integers, exact because these minors are small integers) and the maximal entry
    is reported.

Part B (modulo p = 1000003): for (t, m) = (2, 7), (2, 8) by default and (3, 10) with
--extended, an explicit integral configuration and an explicit integral G in
I_W I_Pi + (K_i-terms) of degree m, W the union of the 3-spaces, are built.  The script
certifies:
  * X smooth (degree-7 Macaulay matrix of the partials of full rank), Pi c X;
  * genericity of the configuration by ranks of linear forms and discriminants of binary
    cubics: each L_i meets X in three distinct points and misses Pi; two 3-spaces of
    different cones meet in a line meeting X in three distinct points; any three
    3-spaces not in one cone have empty intersection; Pi meets each 3-space in one
    point and no two in a common point; each cubic surface is smooth;
  * on each cubic surface V the singular points of D are Sigma_V = V(F, A_V, B_V) in
    Lambda_V (A_V, B_V normal derivatives of G; G vanishes on Lambda_V), finite,
    3(m-1)^2 reduced points; the degeneracy scheme Sigma_Pi is finite with m^2 + 3
    reduced points; the cone points, the pair points and z_V lie on the relevant
    Sigma's (binary-form divisibility, evaluation at the rational points z_V);
  * mu = 9t(m-1)^2 + m^2 + 3 - 6t - 3 (C(3t,2) - 3t) - 3t, and the evaluation of degree
    2m - 3 forms on the nodes has rank mu - (3t + 1), so delta_B = 3t + 1.  The rank is
    computed for mu + 30 random products of linear forms, which gives a lower bound for
    rank ev(S_{2m-3}).  The upper bound rank <= mu - (3t+1) holds because each certified
    Sigma_c has h^1(I_{Sigma_c}(2m-3)) = 1: for a cubic surface the relation is the
    Cayley-Bacharach relation of a reduced complete intersection, with full support; for
    the plane it is nonzero at a private node, since the 3t points z_V impose
    independent conditions in degree 2m-3; private nodes make the relations independent.

Not checked here: Bertini off T for general G, the openness transfer, Derksen-Sidman,
the cited first-jets results and the proofs of the note's Proposition 5 and Theorem 6 in general.

Run from the repository root:

    python3 -B checks/chained_cone_circuits.py              # about two and a half minutes
    python3 -B checks/chained_cone_circuits.py --extended   # adds (t, m) = (3, 10), about twenty more minutes

Expected output: lines beginning with "ok" (fourteen by default, nineteen with
--extended), then "all checks passed"; the exit status is 0.
"""
import itertools
import random
import sys
import time
from fractions import Fraction
from math import comb

import numpy as np

import ruling_cone_circuits as rc
from ruling_cone_circuits import (P, monos, mindex, rank_Q, kernel_Q, primitive, padd, pmul,
                                  pscale, pdiff, lin, peval, rref, rank_mod, Quotient,
                                  certify_scheme, poly_mod, poly_trim)

FAILED = []


def ok(label, cond):
    print(("ok    " if cond else "FAIL  ") + label, flush=True)
    if not cond:
        FAILED.append(label)


# ================================================================ Part A: lattice model
def model(t):
    """components: 0 = Pi, then cone i (0-based) has leaves 1+3i, 2+3i and apex 3+3i."""
    n = 3 * t + 1
    cone = {1 + 3 * i + r: i for i in range(t) for r in range(3)}
    apex = {i: 3 + 3 * i for i in range(t)}
    leaves = {i: (1 + 3 * i, 2 + 3 * i) for i in range(t)}
    E = lambda *idx: [sum(1 for j in idx if j == k) for k in range(n)]
    forms = []          # (label, vector, count(m), designed zero)
    forms.append(("priv Pi", E(0), lambda m: m * m + 3 - 3 * t, False))
    for V in range(1, n):
        forms.append(("priv %d" % V, E(V), lambda m: 3 * (m - 1) ** 2 - (9 * t - 5), False))
    for V in range(1, n):
        forms.append(("z%d" % V, E(0, V), lambda m: 1, V in leaves[0]))
    for i in range(t):
        forms.append(("o%d" % i, E(*range(1 + 3 * i, 4 + 3 * i)), lambda m: 3, True))
    for V, W in itertools.combinations(range(1, n), 2):
        if cone[V] == cone[W]:
            continue
        i, j = cone[V], cone[W]
        dz = (j == i + 1 and V == apex[i] and W in leaves[j])
        forms.append(("p%d,%d" % (V, W), E(V, W), lambda m: 3, dz))
    return n, cone, apex, leaves, forms


def expected_w(t):
    w = [0] * (3 * t + 1)
    w[0] = 1
    w[1] = w[2] = -1
    w[3] = 2
    for i in range(1, t):
        w[1 + 3 * i] = w[2 + 3 * i] = -2 ** i
        w[3 + 3 * i] = 2 ** (i + 1)
    return tuple(w)


def all_circuits(n, vecs):
    """primitive circuit vectors of span(e_0..e_{n-1}) w.r.t. the node forms vecs."""
    found = set()
    subsets = list(itertools.combinations(range(len(vecs)), n - 1))
    A = np.array(vecs, dtype=float)
    for start in range(0, len(subsets), 20000):
        chunk = np.array(subsets[start:start + 20000])
        M = A[chunk]                                   # (B, n-1, n)
        cof = []
        for j in range(n):
            minor = np.delete(M, j, axis=2)
            cof.append(((-1) ** j) * np.linalg.det(minor))
        cof = np.rint(np.array(cof).T).astype(np.int64)  # (B, n), exact: small 0/1 minors
        for v in cof:
            if np.any(v):
                found.add(primitive([Fraction(int(x)) for x in v]))
    return found


def part_A():
    good = True
    tops = []
    for t in range(1, 9):
        n, cone, apex, leaves, forms = model(t)
        Z = [f for _, f, _, dz in forms if dz]
        good &= rank_Q(Z) == n - 1
        ker = kernel_Q(Z, n)
        w = primitive(ker[0])
        if w[0] < 0:
            w = tuple(-x for x in w)
        good &= (w == expected_w(t))
        ent = [sum(a * b for a, b in zip(f, w)) for _, f, _, _ in forms]
        mx = max(abs(x) for x in ent)
        good &= mx == 3 * 2 ** (t - 1) and sum(w[1:]) == 0
        tops.append(mx)
    ok("designed zero set has rank 3t; w_t = (1; -1,-1,2; -2,-2,4; ...; -2^(t-1),-2^(t-1),2^t) "
       "is the primitive circuit vector; cubic coefficients sum to 0; max entry 3*2^(t-1) "
       "= %s for t = 1..8" % tops, good)

    good = True
    par = True
    for t in range(1, 9):
        n, cone, apex, leaves, forms = model(t)
        w = expected_w(t)
        s2 = sum(x * x for x in w[1:])
        good &= s2 == 2 * (4 ** t - 1)
        for m in range(max(4, 3 * t + 1), 41):
            direct = sum(c(m) * sum(a * b for a, b in zip(f, w)) ** 2 for _, f, c, _ in forms)
            v2 = 3 + 2 * sum(w[1:]) + 3 * sum(w[1:]) ** 2       # = 3
            QL = -m * m + (6 * m - 3 * m * m) * s2
            good &= direct == v2 - QL == 3 + m * m + 2 * (4 ** t - 1) * (3 * m * m - 6 * m)
            tot = sum(c(m) * sum(a * b for a, b in zip(f, w)) for _, f, c, _ in forms)
            par &= (tot - (m + 1)) % 2 == 0
            good &= all(c(m) >= 0 for _, _, c, _ in forms)
    ok("norm identity |w|^2 = w^2 - Q_L = 3 + m^2 + 2(4^t-1)(3m^2-6m) by direct node count, "
       "t = 1..8, max(4,3t+1) <= m <= 40", good)
    ok("parity: sum of entries = m + 1 mod 2 (nodal-link-norms Proposition 6, deg v = 1)", par)

    rep = []
    good = True
    for t in (1, 2):
        n, cone, apex, leaves, forms = model(t)
        vecs = []
        for _, f, _, _ in forms:
            if f not in vecs:
                vecs.append(f)
        circ = all_circuits(n, vecs)
        mx = max(max(abs(sum(a * b for a, b in zip(f, c))) for f in vecs) for c in circ)
        good &= expected_w(t) in circ or tuple(-x for x in expected_w(t)) in circ
        rep.append("t=%d: %d node forms, %d circuits, max entry %d" % (t, len(vecs), len(circ), mx))
    ok("all circuits of the model lattice: " + "; ".join(rep), good)


# ================================================================ dense polynomials mod P
_PRED = {}


def pred(n, d):
    key = (n, d)
    if key not in _PRED:
        L = monos(n, d)
        idx = mindex(n, d - 1)
        arr = np.full((n, len(L)), -1, dtype=np.int64)
        for k, e in enumerate(L):
            for j in range(n):
                if e[j]:
                    f = list(e)
                    f[j] -= 1
                    arr[j, k] = idx[tuple(f)]
        _PRED[key] = arr
    return _PRED[key]


def mul_lin(V, C, n, d):
    """rows of V: dense forms of degree d in n variables; C: (rows, n) or (n,) linear forms."""
    V = np.atleast_2d(np.asarray(V, dtype=np.int64))
    C = np.asarray(C, dtype=np.int64) % P
    if C.ndim == 1:
        C = np.broadcast_to(C, (V.shape[0], n))
    pr = pred(n, d + 1)
    out = np.zeros((V.shape[0], pr.shape[1]), dtype=np.int64)
    for j in range(n):
        mask = pr[j] >= 0
        out[:, mask] = (out[:, mask] + C[:, j:j + 1] * V[:, pr[j][mask]]) % P
    return out


def restrict_tables(M, dmax):
    """tabs[d][r] = restriction of the r-th monomial of degree d in z0..z5 under z = M u."""
    k = M.shape[1]
    M = np.asarray(M, dtype=np.int64) % P
    tabs = [np.ones((1, 1), dtype=np.int64)]
    for d in range(1, dmax + 1):
        L = monos(6, d)
        idx = mindex(6, d - 1)
        out = np.zeros((len(L), len(monos(k, d))), dtype=np.int64)
        groups = {}
        for r, e in enumerate(L):
            i = next(j for j in range(6) if e[j])
            f = list(e)
            f[i] -= 1
            g = groups.setdefault(i, ([], []))
            g[0].append(r)
            g[1].append(idx[tuple(f)])
        for i, (rows, preds) in groups.items():
            out[rows] = mul_lin(tabs[d - 1][preds], M[i], k, d - 1)
        tabs.append(out)
    return tabs


def restrict(f, tabs):
    if not f:
        return None
    d = max(sum(e) for e in f)
    idx = mindex(6, d)
    v = np.zeros(len(monos(6, d)), dtype=np.int64)
    for e, c in f.items():
        v[idx[e]] = (v[idx[e]] + c) % P
    return (v @ tabs[d]) % P


def to_dict(v, k, d):
    L = monos(k, d)
    return {L[i]: int(x) for i, x in enumerate(v) if x % P}


def kernel_mod(A):
    A = np.array(A, dtype=np.int64) % P
    R, piv = rref(A)
    n = A.shape[1]
    out = []
    for f in [c for c in range(n) if c not in piv]:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i, f]) % P
        out.append(v)
    return np.array(out, dtype=np.int64)


def binary_disc(c):
    """discriminant of c0 x^3 + c1 x^2 y + c2 x y^2 + c3 y^3, mod P."""
    a, b, cc, d = [int(x) % P for x in c]
    return (b * b * cc * cc - 4 * a * cc ** 3 - 4 * b ** 3 * d - 27 * a * a * d * d
            + 18 * a * b * cc * d) % P


def binary_divides(f, g):
    """binary forms as dense vectors over monos(2, .) (x^d first): does f divide g?"""
    f = [int(x) % P for x in f]
    g = [int(x) % P for x in g]
    if f[0] == 0:                       # swap x and y
        f, g = f[::-1], g[::-1]
    # dehomogenize y = 1: coefficient of x^k is entry d-k
    fd = f[::-1]
    gd = g[::-1]
    return not poly_trim(poly_mod(gd, fd)) and f[0] != 0


# ================================================================ Part B: configuration
MPI = np.array(rc.MPI, dtype=np.int64)
PI_FORMS = [np.array([1, -1, 0, -1, 0, 0]), np.array([0, 0, -1, 0, -1, 1]),
            np.array([0, 1, 1, -1, 2, 0])]
PI_NORMALS = (0, 3, 5)
SVALS = (1, -1, 2)


def cubic_through_plane(seed):
    rng = random.Random(seed)
    q = [{e: rng.randint(-3, 3) % P for e in monos(6, 2)} for _ in range(3)]
    return padd(pmul(rc.L1, q[0]), pmul(rc.L2, q[1]), pmul(rc.L3, q[2]))


def complement(forms):
    """standard basis vectors e_j completing the forms to an invertible pairing."""
    A = np.array(forms, dtype=np.int64) % P
    for js in itertools.combinations(range(6), len(forms)):
        if rank_mod(A[:, js]) == len(forms):
            return js
    return None


def lin_dict(v):
    return lin([int(x) for x in v])


def build(t, m, seed):
    rng = random.Random(seed)
    F = None
    for s in range(1, 60):
        F = cubic_through_plane(1000 * seed + s)
        if rc.smooth_X(F):
            break
    surfaces = []           # dicts: cone, role, forms (2 vectors)
    cones = []
    for i in range(t):
        while True:
            k = [np.array([rng.randint(-3, 3) for _ in range(6)]) for _ in range(4)]
            if rank_mod(np.array(k)) == 4:
                break
        cones.append(k)
        for r, s in enumerate(SVALS):
            surfaces.append({"cone": i, "role": ("leaf", "leaf", "apex")[r],
                             "forms": [k[0] - s * k[1], k[2] - s * k[3]]})
    return F, cones, surfaces


def prod_dicts(L):
    out = {(0,) * 6: 1}
    for f in L:
        out = pmul(out, f)
    return out


def section(F, cones, surfaces, t, m, rng, J=12):
    N = 3 * t
    e = m - N - 1
    assert e >= 0
    rl = lambda: [rng.randint(-9, 9) for _ in range(6)]
    pil = lambda: padd(*[pscale(lin_dict(v), rng.randint(1, 9)) for v in PI_FORMS])
    mu = lambda V: lin_dict(rng.randint(1, 9) * V["forms"][0] + rng.randint(-9, 9) * V["forms"][1])
    G = {}
    for _ in range(J):
        fac = [lin(rl()) for _ in range(e)] + [pil()] + [mu(V) for V in surfaces]
        G = padd(G, pscale(prod_dicts(fac), rng.randint(1, 9)))
    for i, k in enumerate(cones):
        K = padd(pmul(lin_dict(k[0]), lin_dict(k[3])), pscale(pmul(lin_dict(k[1]), lin_dict(k[2])), P - 1))
        for _ in range(2):
            fac = [lin(rl()) for _ in range(e + 1)] + [pil(), K] + \
                  [mu(V) for V in surfaces if V["cone"] != i]
            G = padd(G, pscale(prod_dicts(fac), rng.randint(1, 9)))
    return G


def part_B(t, m, seed=1):
    t0 = time.time()
    N = 3 * t
    d = 2 * m - 3
    D = d + 2
    rng = random.Random(7919 * t + m)
    F, cones, surfaces = build(t, m, seed)
    piF = rc.PlaneRestrict(3).restrict(F)
    ok("t=%d m=%d: X = V(F) smooth (degree-7 Macaulay matrix of the partials of full rank "
       "mod p), Pi c X" % (t, m), rc.smooth_X(F) and not piF)

    # ---- genericity of the configuration
    gen = True
    lines = {}
    for i, k in enumerate(cones):
        A = np.array(k) % P
        gen &= rank_mod(A) == 4 and rank_mod(np.array(k + PI_FORMS)) == 6
        lines[("L", i)] = kernel_mod(A)
    for a, b in itertools.combinations(range(N), 2):
        Va, Vb = surfaces[a], surfaces[b]
        if Va["cone"] == Vb["cone"]:
            gen &= rank_mod(np.array(Va["forms"] + Vb["forms"])) == 4
            continue
        A = np.array(Va["forms"] + Vb["forms"])
        gen &= rank_mod(A) == 4 and rank_mod(np.array(Va["forms"] + Vb["forms"] + PI_FORMS)) == 6
        lines[(a, b)] = kernel_mod(A)
    for a, b, c in itertools.combinations(range(N), 3):
        if surfaces[a]["cone"] == surfaces[b]["cone"] == surfaces[c]["cone"]:
            continue
        gen &= rank_mod(np.array(surfaces[a]["forms"] + surfaces[b]["forms"]
                                 + surfaces[c]["forms"])) == 6
    for V in surfaces:
        gen &= rank_mod(np.array(V["forms"] + PI_FORMS)) == 5
    ltabs = {}
    for key, Bm in lines.items():
        tb = restrict_tables(Bm.T, max(3, m - 1))
        ltabs[key] = tb
        gen &= binary_disc(restrict(F, tb)) != 0
    for V in surfaces:
        V["M"] = kernel_mod(np.array(V["forms"])).T          # 6 x 4
        V["nrm"] = complement(V["forms"])
        V["tabs"] = restrict_tables(V["M"], m)
        FL = restrict(F, V["tabs"])
        V["FL"] = to_dict(FL, 4, 3)
        gen &= Quotient([pdiff(V["FL"], j) for j in range(4)], 4, 5).N == 0
        z = kernel_mod(np.array(V["forms"] + PI_FORMS))
        gen &= len(z) == 1
        V["z"] = [int(x) for x in z[0]]
    ok("t=%d m=%d: configuration generic (cone lines meet X in 3 points and miss Pi; pairs from "
       "different cones meet in lines with 3 points of X; no triple points off cones; Pi meets "
       "each 3-space once; %d cubic surfaces smooth)" % (t, m, N), gen)

    # ---- the section
    G = section(F, cones, surfaces, t, m, rng)
    dG = [pdiff(G, i) for i in range(6)]
    good = True
    shared = True
    sizes = []
    for idx, V in enumerate(surfaces):
        good &= restrict(G, V["tabs"]) is None or not np.any(restrict(G, V["tabs"]))
        n1, n2 = V["nrm"]
        A6, B6 = dG[n1], dG[n2]
        Al = restrict(A6, V["tabs"])
        Bl = restrict(B6, V["tabs"])
        gens = [V["FL"], to_dict(Al, 4, m - 1), to_dict(Bl, 4, m - 1)]
        NV = 3 * (m - 1) ** 2
        fin, dims, red, Q0 = certify_scheme(gens, 4, D, NV, rng, "S")
        good &= fin and dims and red
        V["Q0"], V["gens"] = Q0, gens
        sizes.append(NV)
        # shared points: z_V (rational), cone points, pair points (binary divisibility)
        shared &= peval(A6, V["z"]) == 0 and peval(B6, V["z"]) == 0
        keys = [("L", V["cone"])] + [key for key in lines if key[0] != "L" and idx in key]
        for key in keys:
            tb = ltabs[key]
            fl = restrict(F, tb)
            for H in (A6, B6):
                shared &= binary_divides(fl, restrict(H, tb))
    ok("t=%d m=%d: on each cubic surface Sigma_V = V(F, A_V, B_V) is finite with 3(m-1)^2 = %d "
       "reduced points; G vanishes on every Lambda_V" % (t, m, 3 * (m - 1) ** 2), good)
    # the plane
    PR = rc.PlaneRestrict(m)
    fr = [PR.restrict(pdiff(F, j)) for j in PI_NORMALS]
    gr = [PR.restrict(dG[j]) for j in PI_NORMALS]
    minors = [padd(pmul(fr[i], gr[j]), pscale(pmul(fr[j], gr[i]), P - 1))
              for i, j in ((0, 1), (0, 2), (1, 2))]
    NPi = m * m + 3
    finP, dimsP, redP, QP = certify_scheme(minors, 3, D, NPi, rng, "Pi")
    for V in surfaces:
        z = V["z"]
        a = [peval(pdiff(F, j), z) for j in PI_NORMALS]
        b = [peval(dG[j], z) for j in PI_NORMALS]
        shared &= all((a[i] * b[j] - a[j] * b[i]) % P == 0 for i, j in ((0, 1), (0, 2), (1, 2)))
    ok("t=%d m=%d: Sigma_Pi finite with m^2+3 = %d reduced points; z_V, cone points and pair "
       "points lie on the corresponding Sigma's" % (t, m, NPi), finP and dimsP and redP and shared)

    # ---- the rank of the evaluation
    P2 = comb(N, 2) - N
    mu = N * 3 * (m - 1) ** 2 + NPi - 2 * N - 3 * P2 - N
    R = mu + 30
    Lz = np.array([[rng.randrange(P) for _ in range(6)] for _ in range(R * d)],
                  dtype=np.int64).reshape(R, d, 6)
    blocks = []
    unit = True
    comps = [(V["M"], V["Q0"], V["gens"], 4) for V in surfaces] + [(MPI, QP, minors, 3)]
    for M, Q0, gens, k in comps:
        Mm = np.asarray(M, dtype=np.int64) % P
        rows = np.ones((R, 1), dtype=np.int64)
        for j in range(d):
            rows = mul_lin(rows, (Lz[:, j, :] @ Mm) % P, k, j)
        ph = [np.array([rng.randint(1, 9) for _ in range(k)]) for _ in range(2)]
        rows = mul_lin(mul_lin(rows, ph[0], k, d), ph[1], k, d + 1)
        phi = pmul(lin([int(x) for x in ph[0]]), lin([int(x) for x in ph[1]]))
        Q2 = Quotient(gens, k, D + 2)
        unit &= rank_mod(Q0.mult(phi, Q2)) == Q0.N
        blocks.append(Q0.nf(rows))
    rk = rank_mod(np.concatenate(blocks, axis=1))
    ok("t=%d m=%d: mu = %d, rank of degree-%d evaluations on the nodes = %d = mu - (3t+1), so "
       "delta_B = 3t + 1 = %d  [%.0fs]" % (t, m, mu, d, rk, N + 1, time.time() - t0),
       unit and mu - rk == N + 1)


def main(extended=False):
    part_A()
    cases = [(2, 7), (2, 8)]
    if extended:
        cases += [(3, 10)]
    for t, m in cases:
        part_B(t, m)
    if FAILED:
        print("FAILED:", len(FAILED))
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main(extended="--extended" in sys.argv)
