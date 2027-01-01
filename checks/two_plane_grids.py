#!/usr/bin/env python3
"""Exact checks for research/two-plane-grids.md.

Run from the repository root:

    python3 -B checks/two_plane_grids.py      # about fifty seconds

It imports helpers from checks/grid_sections.py and checks/plane_grid_sections.py
(same directory).  No third-party packages.

Coefficient fields.  Parts A and B are exact integer arithmetic.  Ranks of
integer matrices are computed modulo the prime p = 2147483629; a rank modulo p
is a lower bound for the rank over Q, and each rank claim of Parts A and B is
an upper bound that holds for structural reasons (the number of coordinates, or
a nonzero vector in the kernel), so those ranks are exact.  Parts C and D use
integral data (a cubic with two disjoint planes and integral linear forms) and
compute over F_p in the algebras F_p[t]/(phi) of the node polynomials.  A rank
or a nonvanishing modulo p is a lower bound, respectively a nonvanishing, over
Q for the same p-integral data.  Every certificate drawn over Q uses only this
direction.  Some "ok" lines assert vanishings or equalities modulo p (c_x = 0 at
line nodes, the residue relations, lambda_k vanishing on a tangent space, the
family lying in T_I(Sigma), Ob vanishing on test subspaces, rho = 2); these are
consistency checks of identities proved over Q in the note, not certificates.
Rank differences that would need upper bounds over Q are printed as "info".

Model.  X = V(F) with F = sum_{i<3<=j} x_i x_j l_ij contains the disjoint planes
P1 = V(x3,x4,x5) and P2 = V(x0,x1,x2).  The two-plane grid section is
D = X cap V(f_0...f_{m-1} + g_0...g_{m-1}) with f_1, g_1 in W1 = <x3,x4,x5>,
f_2, g_2 in W2 = <x0,x1,x2> and the other forms general.  Border index 0;
special free cells (1,1) -> P1 and (2,2) -> P2; coordinates: the a x a
border-zero matrix (a = m-1) and c_Q1, c_Q2.

Part A: rank (m-1)^2+2 of the extended forms, node counts, the lattice <h^2,P1,P2>.
Part B: two-special-cell transfer of the stacked circuits, 4 <= m <= 20.
Part C: explicit sections for m = 4, 5: nodes, h^1 and defect bounds, the
        residue functionals lambda_k, the full equinodal incidence, rho_S = 2.
Part D: the second-order obstruction at the conic nodes, m = 1, ..., 5.

Expected output: four part headers, 52 lines starting with "ok", 5 lines
starting with "info" and "all checks passed".  Exit status 1 on failure.
"""

import sys
import random
from math import comb, gcd
from itertools import combinations

import grid_sections as gs
import plane_grid_sections as pg

P = gs.P
FAILED = []

utrim, uadd, uscale, umul, urem, udivmod = pg.utrim, pg.uadd, pg.uscale, pg.umul, pg.urem, pg.udivmod
coprime, uinv_mod, uderiv, ueval = pg.coprime, pg.uinv_mod, pg.uderiv, pg.ueval
pmul, padd, lin, pdiff, prod, restrict_param, cross = (pg.pmul, pg.padd, pg.lin, pg.pdiff,
                                                       pg.prod, pg.restrict_param, pg.cross)


def ok(cond, msg):
    if cond:
        print("ok   ", msg)
    else:
        print("FAIL ", msg)
        FAILED.append(msg)


# ---------------------------------------------------------------------------
# the two-plane extended forms

def ext2_forms(a):
    """Forms on the a*a free border-zero cells plus c_Q1 (index a*a) and
    c_Q2 (index a*a+1).  Free cell (1,1) has index 0 and carries c_P1, free
    cell (2,2) has index a+1 and carries c_P2.  Returns (label, dict, nodes)."""
    n = a * a
    iQ1, iQ2 = n, n + 1
    out = []
    pairs = [(i, ip) for i in range(a + 1) for ip in range(i + 1, a + 1)]
    for (i, ip) in pairs:
        for (j, jp) in pairs:
            corners = ((i, j, 1), (ip, j, -1), (i, jp, -1), (ip, jp, 1))
            s1 = any((x, y) == (1, 1) for x, y, _ in corners)
            s2 = any((x, y) == (2, 2) for x, y, _ in corners)

            def build(q1, q2):
                v = {}
                for (x, y, s) in corners:
                    if x > 0 and y > 0:
                        k = (x - 1) * a + (y - 1)
                        if (x, y) == (1, 1) and q1:
                            k = iQ1
                        if (x, y) == (2, 2) and q2:
                            k = iQ2
                        v[k] = v.get(k, 0) + s
                return v
            lab = (i, ip, j, jp)
            if s1 and s2:
                out.append((("P1Q2",) + lab, build(False, True), 1))
                out.append((("Q1P2",) + lab, build(True, False), 1))
                out.append((("Q1Q2",) + lab, build(True, True), 1))
            elif s1:
                out.append((("P1",) + lab, build(False, False), 1))
                out.append((("Q1",) + lab, build(True, False), 2))
            elif s2:
                out.append((("P2",) + lab, build(False, False), 1))
                out.append((("Q2",) + lab, build(False, True), 2))
            else:
                out.append((("R",) + lab, build(False, False), 3))
    m = a + 1
    out.append((("K1",), {0: 1, iQ1: -1}, 2 * m + 2))
    out.append((("K2",), {a + 1: 1, iQ2: -1}, 2 * m + 2))
    return out


def form_values(forms, c):
    return [sum(s * c[k] for k, s in v.items()) for _, v, _ in forms]


def is_ext2_circuit(a, c):
    n = a * a + 2
    forms = ext2_forms(a)
    vv = form_values(forms, c)
    zero = [gs.dense(v, n) for (_, v, _), x in zip(forms, vv) if x == 0]
    g = 0
    for x in vv:
        g = gcd(g, x)
    return any(vv) and g == 1 and gs.rank_mod(zero, n) == n - 1, vv


def transferred_stacked(a):
    """Theorem 3 applied to the stacked circuit: unit cell in row 1 -> (1,1),
    the last value (first row of the last pass) -> (2,2); c_Q1 = c_Q2 = 0.
    Returns (c_hat, (r0, j0), (r1, j1), the scheme's chosen labels)."""
    chosen, c = gs.scheme(a)
    C = {(r, j): c[(r - 1) * a + (j - 1)] for r in range(1, a + 1) for j in range(1, a + 1)}
    k = (a // 2) * (a // 3)
    rlast = 2 * (a // 2) - 1
    j1 = next(j for j in range(1, a + 1) if C[(rlast, j)] == 2 ** k)
    j0 = 1 if j1 != 1 else 2
    r0, r1 = 1, rlast
    rperm = [r0, r1] + [r for r in range(1, a + 1) if r not in (r0, r1)]
    jperm = [j0, j1] + [j for j in range(1, a + 1) if j not in (j0, j1)]
    cp = [C[(rperm[r], jperm[j])] for r in range(a) for j in range(a)]
    return cp + [0, 0], (r0, j0), (r1, j1), [lab for _, lab in chosen], C


# ---------------------------------------------------------------------------
# Part A: the extended lattice

def part_A():
    print("Part A: the two-plane extended lattice (exact)")
    for m in range(3, 10):
        a = m - 1
        n = a * a + 2
        forms = ext2_forms(a)
        rows = [gs.dense(v, n) for _, v, _ in forms]
        rk = gs.rank_mod(rows, n)
        # kernel in the extended space m*m + 2: additive matrices with c_P = c_Q
        # (2m-1 dimensional); in border-zero coordinates the kernel is zero, so
        # rank n is certified by the lower bound rank_mod <= rank <= n.
        mu = sum(k for _, _, k in forms)
        ok(rk == n and mu == 3 * comb(m, 2) ** 2 + 4 * m + 4,
           f"m={m}: the {len(forms)} forms have rank (m-1)^2+2 = {n} on border-zero "
           f"coordinates; node count {mu} = 3 C(m,2)^2 + 4m + 4")
    # Gram matrix of h^2, P1, P2 and the discriminant formula
    Gm = [[3, 1, 1], [1, 3, 0], [1, 0, 3]]
    det = (Gm[0][0] * (Gm[1][1] * Gm[2][2] - Gm[1][2] * Gm[2][1])
           - Gm[0][1] * (Gm[1][0] * Gm[2][2] - Gm[1][2] * Gm[2][0])
           + Gm[0][2] * (Gm[1][0] * Gm[2][1] - Gm[1][1] * Gm[2][0]))
    sqfree = all(det % (q * q) for q in range(2, 6))
    good = True
    for t1 in range(-6, 7):
        for t2 in range(-6, 7):
            if (t1, t2) == (0, 0):
                continue
            v = [0, t1, t2]
            hv = sum(Gm[0][k] * v[k] for k in range(3))
            vv = sum(v[i] * Gm[i][j] * v[j] for i in range(3) for j in range(3))
            good &= 3 * vv - hv * hv == 8 * t1 * t1 + 8 * t2 * t2 - 2 * t1 * t2
    ok(det == 21 and sqfree and good,
       "Gram determinant of <h^2,P1,P2> is 21 (squarefree), and "
       "disc<h^2, t1 P1 + t2 P2> = 8 t1^2 + 8 t2^2 - 2 t1 t2")


# ---------------------------------------------------------------------------
# Part B: transfer of the stacked circuits with two special cells

def part_B():
    print("Part B: stacked circuits transferred to two special cells (exact)")
    for m in range(5, 21):
        a = m - 1
        ce, (r0, j0), (r1, j1), chosen, C = transferred_stacked(a)
        circ, vv = is_ext2_circuit(a, ce)
        t1 = ce[0] - ce[a * a]
        t2 = ce[a + 1] - ce[a * a + 1]
        k = (a // 2) * (a // 3)
        # the rectangle through both special cells is not a chosen form
        rows_pair = tuple(sorted((r0, r1)))
        cols_pair = tuple(sorted((j0, j1)))
        notchosen = (rows_pair + cols_pair) not in [tuple(l) for l in chosen]
        passpair = rows_pair[1] == rows_pair[0] + 1 and rows_pair[0] % 2 == 1
        d = 8 * t1 * t1 + 8 * t2 * t2 - 2 * t1 * t2
        E = max(abs(x) for x in vv)
        msg = (f"m={m}: circuit with (t1,t2) = (1, 2^{k}), unit cell ({r0},{j0}), last value "
               f"({r1},{j1}); saturated discriminant {d}" if m <= 12 else
               f"m={m}: circuit with (t1,t2) = (1, 2^{k}); log2 d = {d.bit_length() - 1}")
        ok(circ and t1 == 1 and t2 == 2 ** k and gcd(t1, t2) == 1 and notchosen and not passpair
           and C[(r0, j0)] == 1 and E >= 2 ** k, msg)
    ratios = []
    for m in range(5, 21):
        a = m - 1
        ce = transferred_stacked(a)[0]
        forms = ext2_forms(a)
        vv = form_values(forms, ce)
        n2 = sum(k * x * x for (_, _, k), x in zip(forms, vv))
        t1, t2 = ce[0] - ce[a * a], ce[a + 1] - ce[a * a + 1]
        ratios.append(3 * n2 / (8 * t1 * t1 + 8 * t2 * t2 - 2 * t1 * t2))
    print(f"info  5 <= m <= 20: 3 |n|^2 / d ranges over [{min(ratios):.1f}, {max(ratios):.1f}] "
          f"for these circuits")
    # m = 4 is not covered by the structural rule (a single pass); search one circuit
    a = 3
    best = None
    _, c = gs.scheme(a)
    C = [[c[r * a + j] for j in range(a)] for r in range(a)]
    for r0 in range(a):
        for j0 in range(a):
            for r1 in range(a):
                for j1 in range(a):
                    if r0 == r1 or j0 == j1 or C[r0][j0] == 0 or C[r1][j1] == 0:
                        continue
                    rperm = [r0, r1] + [r for r in range(a) if r not in (r0, r1)]
                    jperm = [j0, j1] + [j for j in range(a) if j not in (j0, j1)]
                    cp = [C[rperm[r]][jperm[j]] for r in range(a) for j in range(a)] + [0, 0]
                    circ, vv = is_ext2_circuit(a, cp)
                    t1, t2 = cp[0], cp[a + 1]
                    if circ and gcd(t1, t2) == 1 and (best is None or abs(t1 * t2) > abs(best[0] * best[1])):
                        best = (t1, t2, cp)
    ok(best is not None and sorted((abs(best[0]), abs(best[1]))) == [1, 2],
       f"m=4: transferred stacked circuit with (t1,t2) = {best[:2]}, saturated discriminant "
       f"{8 * best[0] ** 2 + 8 * best[1] ** 2 - 2 * best[0] * best[1]}")
    return best[2]


# ---------------------------------------------------------------------------
# Part C: an explicit two-plane grid section, over F_p with integral data

def two_plane_cubic(rng):
    F = {}
    for i in range(3):
        for j in range(3, 6):
            l = [rng.randint(-3, 3) for _ in range(6)]
            e = [0] * 6
            e[i] += 1
            e[j] += 1
            F = padd(F, pmul({tuple(e): 1}, lin(l)))
    return F


def smooth_cert(F):
    """(J_F)_7 = S_7 modulo p, so V(F) has no singular point over F_p-bar, hence none over Q-bar."""
    grads = [pdiff(F, i) for i in range(6)]
    mons7 = gs.monomials(7)
    idx = {mn: k for k, mn in enumerate(mons7)}
    rows = []
    for mn in gs.monomials(5):
        for g in grads:
            r = [0] * len(mons7)
            for mm, cf in g.items():
                r[idx[tuple(x + y for x, y in zip(mm, mn))]] += cf
            rows.append(r)
    return gs.rank_mod(rows, len(mons7)) == len(mons7)


def evalp(poly, x):
    tot = 0
    for mon, cf in poly.items():
        term = cf
        for k, e in enumerate(mon):
            term *= x[k] ** e
        tot += term
    return tot


def conic_data(F, which, rng):
    """alpha, beta in W_which with gamma(y*) in span(alpha, beta) for a chosen
    integral y* on the plane; the conic C = {gam . gamma = 0} parametrized
    through y*."""
    coords = [0, 1, 2] if which == 1 else [3, 4, 5]
    Wc = [3, 4, 5] if which == 1 else [0, 1, 2]
    zero = Wc
    qs = [{k: v for k, v in pdiff(F, j).items() if all(k[z] == 0 for z in zero)} for j in Wc]
    while True:
        ys = [rng.randint(-4, 4) for _ in range(3)]
        y6 = [0] * 6
        for k, c in zip(coords, ys):
            y6[k] = c
        w = [evalp(q, y6) for q in qs]
        if not any(w):
            continue
        r = [rng.randint(-5, 5) for _ in range(3)]
        gam = cross(w, r)
        if not all(gam):
            continue
        a0, b0 = cross(gam, [1, 2, 3]), cross(gam, [3, -1, 2])
        alpha = [2 * x + y for x, y in zip(a0, b0)]
        beta = [-x + 3 * y for x, y in zip(a0, b0)]
        gam = cross(alpha, beta)
        Qc = {}
        for k in range(3):
            Qc = padd(Qc, {kk: gam[k] * v for kk, v in qs[k].items()})
        e1 = [rng.randint(-3, 3) for _ in range(3)]
        e2 = [rng.randint(-3, 3) for _ in range(3)]
        d6 = [[] for _ in range(6)]
        for k, c in enumerate(coords):
            d6[c] = utrim([e2[k], e1[k]])
        Qd = restrict_param(Qc, d6)
        yd = [uadd([y6[k]], d6[k]) for k in range(6)]
        B2 = uadd(uadd(restrict_param(Qc, yd), [(-evalp(Qc, y6)) % P]), uscale(Qd, -1))
        X = [[] for _ in range(6)]
        for k in coords:
            X[k] = uadd(uscale(Qd, y6[k]), uscale(umul(B2, d6[k]), -1))
        if len(Qd) == 3 and restrict_param(Qc, X) == [] and evalp(Qc, y6) == 0:
            W6 = lambda v: [v[Wc.index(i)] if i in Wc else 0 for i in range(6)]
            return W6(alpha), W6(beta), gam, X, qs, Qc


def example(F, m, rng):
    al1, be1, gam1, X1, qs1, Qc1 = conic_data(F, 1, rng)
    al2, be2, gam2, X2, qs2, Qc2 = conic_data(F, 2, rng)
    while True:
        fs = [[rng.randint(-4, 4) for _ in range(6)] for _ in range(m)]
        gs_ = [[rng.randint(-4, 4) for _ in range(6)] for _ in range(m)]
        fs[1], gs_[1] = al1, be1
        fs[2], gs_[2] = al2, be2
        if all(gs.rank_mod(list(S), 6) == 4 for S in combinations(fs + gs_, 4)):
            break
    return dict(F=F, fs=fs, gs=gs_, conics=[(X1, gam1, qs1, 1), (X2, gam2, qs2, 2)])


def linear_root(X, zero_coords):
    g = None
    for k in zero_coords:
        if X[k]:
            g = utrim(X[k]) if g is None else pg.ugcd(g, X[k])
    return g


def build_blocks(ex):
    """Node blocks (label, X(t), phi(t)); labels match ext2_forms.  The points of
    a block are the roots of phi on the parametrized line or conic X."""
    F, fs, gs_ = ex['F'], ex['fs'], ex['gs']
    m = len(fs)
    blocks, fine = [], True
    for (i, ip) in combinations(range(m), 2):
        for (j, jp) in combinations(range(m), 2):
            P0, P1 = gs.kernel_2([fs[i], fs[ip], gs_[j], gs_[jp]])
            for trial in range(10):
                X = [utrim([P1[k], P0[k]]) for k in range(6)]
                phi = restrict_param(F, X)
                if len(phi) == 4:
                    break
                P0 = [x + (trial + 1) * y for x, y in zip(P0, P1)]
            corners = [(i, j), (ip, j), (i, jp), (ip, jp)]
            s1, s2 = (1, 1) in corners, (2, 2) in corners
            lab = (i, ip, j, jp)
            parts = []
            rest = phi
            if s1:
                l1 = linear_root(X, [3, 4, 5])
                q, r = udivmod(rest, l1)
                fine &= len(l1) == 2 and r == []
                rest = q
                parts.append(("P1Q2" if s2 else "P1", l1))
            if s2:
                l2 = linear_root(X, [0, 1, 2])
                q, r = udivmod(rest, l2)
                fine &= len(l2) == 2 and r == []
                rest = q
                parts.append(("Q1P2" if s1 else "P2", l2))
            if s1 and s2:
                parts.append(("Q1Q2", rest))
            elif s1:
                parts.append(("Q1", rest))
            elif s2:
                parts.append(("Q2", rest))
            else:
                parts.append(("R", rest))
            for name, ph in parts:
                blocks.append(((name,) + lab, X, ph))
    for (X, gam, qs, which) in ex['conics']:
        sp = which
        U = restrict_param(prod([fs[k] for k in range(m) if k != sp]), X)
        V = restrict_param(prod([gs_[k] for k in range(m) if k != sp]), X)
        Wc = [3, 4, 5] if which == 1 else [0, 1, 2]
        Wv = [uadd(uscale(U, fs[sp][c]), uscale(V, gs_[sp][c])) for c in Wc]
        gq = [restrict_param(q, X) for q in qs]
        cr = [uadd(umul(Wv[1], gq[2]), uscale(umul(Wv[2], gq[1]), -1)),
              uadd(umul(Wv[2], gq[0]), uscale(umul(Wv[0], gq[2]), -1)),
              uadd(umul(Wv[0], gq[1]), uscale(umul(Wv[1], gq[0]), -1))]
        fine &= all(uadd(uscale(cr[k], gam[0]), uscale(cr[0], -gam[k])) == [] for k in range(3))
        fine &= len(cr[0]) - 1 == 2 * m + 2
        blocks.append(((("K1",) if which == 1 else ("K2",)), X, cr[0]))
    return blocks, fine


def certify_nodes(ex, blocks):
    """Each block: squarefree phi, F = G = 0 and grad G = c grad F mod phi, and a
    bordered Hessian coprime to phi.  Returns (ok, c-values mod phi)."""
    F, fs, gs_ = ex['F'], ex['fs'], ex['gs']
    m = len(fs)
    G = padd(prod(fs), prod(gs_))
    gradF = [pdiff(F, i) for i in range(6)]
    gradG = [pdiff(G, i) for i in range(6)]
    HF = [[pdiff(gradF[i], j) for j in range(6)] for i in range(6)]
    HG = [[pdiff(gradG[i], j) for j in range(6)] for i in range(6)]
    ell = [1, 2, 3, 5, 7, 11]
    allok = True
    cvals = []
    for lab, X, phi in blocks:
        good = len(phi) >= 2 and coprime(phi, uderiv(phi))
        good &= urem(restrict_param(F, X), phi) == [] and urem(restrict_param(G, X), phi) == []
        gF = [restrict_param(g, X) for g in gradF]
        gG = [restrict_param(g, X) for g in gradG]
        kk = next((k for k in range(6) if coprime(gF[k], phi)), None)
        if kk is None:
            allok = False
            cvals.append([])
            continue
        dl_, nu = gF[kk], gG[kk]
        good &= all(urem(uadd(umul(gG[k], dl_), uscale(umul(nu, gF[k]), -1)), phi) == []
                    for k in range(6))
        good &= coprime(restrict_param(lin(ell), X), phi)
        e = max(len(X[k]) - 1 for k in range(6))
        hG = [[restrict_param(HG[i][j], X) for j in range(6)] for i in range(6)]
        hF = [[restrict_param(HF[i][j], X) for j in range(6)] for i in range(6)]
        # degree of det(M + w w^T) bordered: five block entries of degree <= e*m
        # (delta HessG and nu HessF) and two border entries of degree 2e
        bound = 4 * e + 5 * e * m
        xs = list(range(1, bound + 2))
        ys = []
        for t0 in xs:
            d0, n0 = ueval(dl_, t0), ueval(nu, t0)
            M = [[(d0 * ueval(hG[i][j], t0) - n0 * ueval(hF[i][j], t0) + ell[i] * ell[j]) % P
                  for j in range(6)] + [ueval(gF[i], t0)] for i in range(6)]
            M.append([ueval(gF[j], t0) for j in range(6)] + [0])
            ys.append(pg.det_mod(M))
        good &= coprime(pg.interpolate(xs, ys), phi)
        allok &= good
        cvals.append(urem(umul(nu, uinv_mod(dl_, phi)), phi))
    return allok, cvals


def distinct_check(ex, blocks):
    """Points of different blocks are distinct: at every node only the forms of its
    own line (or the two forms of its plane, for conic nodes) vanish.  The parts of
    one line are pairwise coprime, so together with the squarefree parts the points
    of a line are distinct."""
    fs, gs_ = ex['fs'], ex['gs']
    m = len(fs)
    good = True
    byline = {}
    for lab, X, phi in blocks:
        if lab[0] in ("K1", "K2"):
            k = 1 if lab[0] == "K1" else 2
            If = Jg = [l for l in range(m) if l != k]
        else:
            i, ip, j, jp = lab[1:]
            If = [l for l in range(m) if l not in (i, ip)]
            Jg = [l for l in range(m) if l not in (j, jp)]
            byline.setdefault(lab[1:], []).append(phi)
        for l in If:
            good &= coprime(restrict_param(lin(fs[l]), X), phi)
        for l in Jg:
            good &= coprime(restrict_param(lin(gs_[l]), X), phi)
    for parts in byline.values():
        for u, v in combinations(parts, 2):
            good &= coprime(u, v)
    return good


def monomial_residues(X, phi, deg):
    """dict monomial -> (monomial at X(t)) mod phi, by recursion on the degree."""
    layer = {tuple([0] * 6): [1]}
    for _ in range(deg):
        nxt = {}
        for mon, v in layer.items():
            for k in range(6):
                if any(mon[j] for j in range(k + 1, 6)):
                    continue
                mm = list(mon)
                mm[k] += 1
                mm = tuple(mm)
                if mm not in nxt:
                    nxt[mm] = urem(umul(v, X[k]), phi)
        layer = nxt
    return layer


def ev_rows(blocks, cvals, deg, use_c, sel=None):
    mons = gs.monomials(deg)
    rows = []
    for b, (lab, X, phi) in enumerate(blocks):
        if sel is not None and not sel[b]:
            continue
        k = len(phi) - 1
        res = monomial_residues(X, phi, deg)
        cols = []
        for mn in mons:
            v = res[mn]
            if use_c:
                v = urem(umul(cvals[b], v), phi)
            cols.append(v)
        for r in range(k):
            rows.append([(cl[r] if r < len(cl) else 0) for cl in cols])
    return rows, len(mons)


def hstack(A, B):
    return [x + y for x, y in zip(A, B)]


def poly_vec(poly, idx, n):
    v = [0] * n
    for mn, cf in poly.items():
        v[idx[mn]] = (v[idx[mn]] + cf) % P
    return v


def family_tangent(ex):
    """Tangent vectors in S_3 x S_m of the family of two-plane grid sections:
    cubics through both planes, coordinate changes, moving the forms inside
    their spaces, and multiples of F."""
    F, fs, gs_ = ex['F'], ex['fs'], ex['gs']
    m = len(fs)
    m3, mm = gs.monomials(3), gs.monomials(m)
    i3 = {x: k for k, x in enumerate(m3)}
    im = {x: k for k, x in enumerate(mm)}
    n3, nm = len(m3), len(mm)
    G = padd(prod(fs), prod(gs_))
    vecs = []
    for mn in m3:
        if any(mn[k] for k in range(3)) and any(mn[k] for k in range(3, 6)):
            vecs.append(poly_vec({mn: 1}, i3, n3) + [0] * nm)
    for a_ in range(6):
        e = lin([1 if k == a_ else 0 for k in range(6)])
        for b in range(6):
            vecs.append(poly_vec(pmul(e, pdiff(F, b)), i3, n3) + poly_vec(pmul(e, pdiff(G, b)), im, nm))
    basis = lambda ks: [[1 if k == j else 0 for k in range(6)] for j in ks]
    for fam in (fs, gs_):
        for i in range(m):
            space = basis((3, 4, 5)) if i == 1 else basis((0, 1, 2)) if i == 2 else basis(range(6))
            rest = prod([fam[k] for k in range(m) if k != i])
            for l in space:
                vecs.append([0] * n3 + poly_vec(pmul(lin(l), rest), im, nm))
    for mn in gs.monomials(m - 3):
        vecs.append([0] * n3 + poly_vec(pmul({mn: 1}, F), im, nm))
    return vecs, n3, nm


def residue_functional(blocks, cvals, name):
    """lambda(F') = sum over the conic nodes x of c_x F'(x)/rho'(x), as a vector on
    the cubic monomials: the coefficient of t^(n-1) of c F'(X(t)) mod rho, divided
    by the leading coefficient of rho (Euler's identity)."""
    b = next(k for k, (lab, _, _) in enumerate(blocks) if lab == (name,))
    lab, X, rho = blocks[b]
    n = len(rho) - 1
    inv = pow(rho[-1], P - 2, P)
    res3 = monomial_residues(X, rho, 3)
    vec = []
    for mn in gs.monomials(3):
        v = urem(umul(cvals[b], res3[mn]), rho)
        vec.append((v[n - 1] if len(v) >= n else 0) * inv % P)
    return vec, b


def part_C(cmb4):
    print("Part C: explicit two-plane grid sections (integral data, over F_p)")
    rng = random.Random(3)
    while True:
        F = two_plane_cubic(rng)
        if smooth_cert(F):
            break
    ok(all(any(k[j] for j in range(3)) and any(k[j] for j in range(3, 6)) for k in F),
       "F = sum x_i x_j l_ij (i < 3 <= j) contains P1 = V(x3,x4,x5) and P2 = V(x0,x1,x2); "
       "(J_F)_7 = S_7 mod p, so X is smooth")
    seeds = {4: 3, 5: 0}
    stored = {}
    for m in (4, 5):
        ex = example(F, m, random.Random(1000 + seeds[m]))
        blocks, fine = build_blocks(ex)
        mu = sum(len(phi) - 1 for _, _, phi in blocks)
        nodes_ok, cvals = certify_nodes(ex, blocks)
        nodes_ok &= distinct_check(ex, blocks)
        a = m - 1
        forms = ext2_forms(a)
        mults = {lab: k for lab, _, k in forms}
        labels_ok = sorted(lab for lab, _, _ in blocks) == sorted(mults) and \
            all(len(phi) - 1 == mults[lab] for lab, _, phi in blocks)
        ok(fine and nodes_ok and labels_ok and mu == 3 * comb(m, 2) ** 2 + 4 * m + 4,
           f"m={m}: {mu} distinct points in {len(blocks)} blocks matching the forms of Part A "
           f"(one plane point and two quadric points on lines in a 3-space, three separate "
           f"points on V(f1,f2,g1,g2)); each is an ordinary node of D")
        # c vanishes at every line node
        czero = all(cvals[b] == [] for b, (lab, _, _) in enumerate(blocks) if lab[0] not in ("K1", "K2"))
        cnz = all(coprime(cvals[b], phi) for b, (lab, _, phi) in enumerate(blocks) if lab[0] in ("K1", "K2"))
        ok(czero and cnz, f"m={m}: grad G = 0 at every line node (c_x = 0) and c_x != 0 at the "
                          f"4m+4 conic nodes")
        # defect and h^1
        dd = 2 * m - 3
        rB, nB = ev_rows(blocks, cvals, dd, False)
        h1 = mu - gs.rank_mod(rB, nB)
        rC, nC = ev_rows(blocks, cvals, m, True)
        dT = mu - gs.rank_mod(hstack(rB, rC), nB + nC)
        ok(h1 == (m - 1) ** 2 + 2 and dT == (m - 1) ** 2 + 2,
           f"m={m}: h^1(I_Sigma({dd})) <= {h1} and mu - dim(ev(S_{dd}) + c.ev(S_{m})) <= {dT}, "
           f"both (m-1)^2+2")
        # the residue relation and the functionals lambda_k
        m3 = gs.monomials(3)
        lam = {}
        for name in ("K1", "K2"):
            vec, b = residue_functional(blocks, cvals, name)
            lam[name] = vec
            lab, X, rho = blocks[b]
            n = len(rho) - 1
            resm = monomial_residues(X, rho, m)
            rel = all(((v[n - 1] if len(v) >= n else 0) == 0) for v in resm.values())
            ok(rel, f"m={m}, {name}: sum over the {n} conic nodes of G'(x)/rho'(x) = 0 for all G' in S_{m}")
        # lambda_k vanishes on the tangent space of cubics through P_k, and not identically
        i3 = {x: k for k, x in enumerate(m3)}
        tang = {}
        for name, zc in (("K1", (3, 4, 5)), ("K2", (0, 1, 2))):
            vecs = [poly_vec({mn: 1}, i3, 56) for mn in m3 if any(mn[k] for k in zc)]
            for a_ in range(6):
                e = lin([1 if k == a_ else 0 for k in range(6)])
                for b_ in range(6):
                    vecs.append(poly_vec(pmul(e, pdiff(F, b_)), i3, 56))
            tang[name] = vecs
            kill = all(sum(x * y for x, y in zip(v, lam[name])) % P == 0 for v in vecs)
            rk = gs.rank_mod(vecs, 56)
            ok(kill and rk == 55 and any(lam[name]),
               f"m={m}, {name}: lambda = sum c_x F'(x)/rho'(x) is nonzero and vanishes on the "
               f"55-dimensional tangent space of cubics containing a plane near P{name[1]}")
        # full incidence: rho_Sigma = 2, family tangent = Zariski tangent
        rm, nm = ev_rows(blocks, cvals, m, False)
        r3, n3 = ev_rows(blocks, cvals, 3, True)
        rk_m = gs.rank_mod(rm, nm)
        EΣ = gs.rank_mod(hstack(rm, r3), nm + n3)
        h0 = nm - comb(m + 2, 5)
        vecs, _, _ = family_tangent(ex)
        infam = True
        for v in vecs:
            F3, Gm = v[:n3], v[n3:]
            for x3, xm in zip(r3, rm):
                if (sum(p_ * q_ for p_, q_ in zip(xm, Gm)) - sum(p_ * q_ for p_, q_ in zip(x3, F3))) % P:
                    infam = False
                    break
            if not infam:
                break
        TP = gs.rank_mod(vecs, n3 + nm)
        TF = gs.rank_mod([v[:n3] for v in vecs], n3)
        TI = n3 + nm - EΣ
        ok(infam and TP == TI and TF == 54 and EΣ - rk_m == 2 and rk_m == h0 - (10 * m - 10),
           f"m={m}: rank ev(S_{m}) = h^0(O_X({m})) - (10m-10) = {rk_m}, rho_Sigma = 2, and the "
           f"two-plane grid family has tangent dimension {TP} = dim T_I(Sigma) in S_3 x S_{m}, "
           f"with 54-dimensional image in S_3")
        lam_rank = gs.rank_mod([lam["K1"], lam["K2"]], 56)
        ok(lam_rank == 2 and all(sum(x * y for x, y in zip(v[:n3], lam[nm_])) % P == 0
                                 for v in vecs for nm_ in ("K1", "K2")),
           f"m={m}: lambda_1, lambda_2 are independent and vanish on the image of the family, "
           f"so the image of T_I(Sigma) in S_3 is their common kernel")
        # the circuit
        if m == 4:
            ce = cmb4
        else:
            ce, _, _, _, _ = transferred_stacked(a)
        circ, vv = is_ext2_circuit(a, ce)
        t1, t2 = ce[0] - ce[a * a], ce[a + 1] - ce[a * a + 1]
        fval = {lab: x for (lab, _, _), x in zip(forms, vv)}
        sel = [fval[lab] != 0 for lab, _, _ in blocks]
        sizeS = sum(len(phi) - 1 for (lab, _, phi), s in zip(blocks, sel) if s)
        rmS, _ = ev_rows(blocks, cvals, m, False, sel)
        r3S, _ = ev_rows(blocks, cvals, 3, True, sel)
        rkS = gs.rank_mod(rmS, nm)
        ES = gs.rank_mod(hstack(rmS, r3S), nm + n3)
        contains_conics = sel[[lab for lab, _, _ in blocks].index(("K1",))] and \
            sel[[lab for lab, _, _ in blocks].index(("K2",))]
        ok(circ and contains_conics and ES - rkS == 2,
           f"m={m}: circuit with (t1,t2) = ({t1},{t2}); its support S ({sizeS} of {mu} nodes) "
           f"contains all conic nodes, and rho_S = dim E_S - rank ev_S(S_{m}) = 2")
        print(f"info  m={m}: modulo p, rank ev_S(S_{m}) = {rkS} < {rk_m} = rank ev_Sigma(S_{m}); "
              f"so T_I(S) exceeds T_I(Sigma) by {rk_m - rkS} vertical directions mod p "
              f"(over Q only 0 <= excess <= {rk_m - rkS} follows)")
        stored[m] = (ex, blocks, cvals)
    print("info  global nodality of the explicit sections (no singular points off the "
          "listed ones) is not checked")
    print("info  ranks over F_p bound ranks over Q from below; the equality dim T_I(Sigma) = "
          "dim T(family) uses only this direction")
    return F, stored


# ---------------------------------------------------------------------------
# Part D: second order at the conic nodes

def nullspace_mod(rows, n):
    M = [[x % P for x in r] for r in rows]
    piv, r = [], 0
    for c in range(n):
        pr = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][c], P - 2, P)
        M[r] = [(x * inv) % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    out = []
    for fc in [c for c in range(n) if c not in piv]:
        v = [0] * n
        v[fc] = 1
        for i, c in enumerate(piv):
            v[c] = (-M[i][fc]) % P
        out.append(v)
    return out


def amul(a_, b_, rho):
    return urem(umul(a_, b_), rho)


def apow(a_, e, rho):
    r = [1]
    for _ in range(e):
        r = amul(r, a_, rho)
    return r


def det3(M, rho):
    t = []
    for (i, j, k, s) in ((0, 1, 2, 1), (1, 2, 0, 1), (2, 0, 1, 1), (0, 2, 1, -1), (1, 0, 2, -1), (2, 1, 0, -1)):
        t = uadd(t, uscale(amul(amul(M[0][i], M[1][j], rho), M[2][k], rho), s))
    return t


def minor(M, r, c):
    return [[M[i][j] for j in range(len(M)) if j != c] for i in range(len(M)) if i != r]


def inv4(M, rho):
    d = []
    for c in range(4):
        d = uadd(d, uscale(amul(M[0][c], det3(minor(M, 0, c), rho), rho), (-1) ** c))
    di = uinv_mod(d, rho)
    if di is None:
        return None
    return [[uscale(amul(det3(minor(M, j, i), rho), di, rho), (-1) ** (i + j)) for j in range(4)]
            for i in range(4)]


def second_order(F, X, rho, G, m, Hs):
    """Ob(H) = sum over the roots x of rho of a_x Q_x(H), with Q_x(H) = w^T B^-1 w the
    second-order term of the critical value of (G + eps H)|_X at the node x (affine
    chart x_k0 = 1; B the Hessian of g - c f on T_x X, w the gradient of h on T_x X)
    and a_x = x_k0^m / rho'(x) the relation among the node evaluations of S_m."""
    n = len(rho) - 1
    lc_inv = pow(rho[-1], P - 2, P)
    k0 = next(k for k in range(6) if coprime(urem(X[k], rho), rho))
    xk = urem(X[k0], rho)
    xk_inv = uinv_mod(xk, rho)
    idx = [j for j in range(6) if j != k0]

    def grad(poly, deg):
        s = apow(xk_inv, deg - 1, rho)
        return [amul(urem(restrict_param(pdiff(poly, j), X), rho), s, rho) for j in idx]

    def hess(poly, deg):
        s = apow(xk_inv, deg - 2, rho)
        return [[amul(urem(restrict_param(pdiff(pdiff(poly, i), j), X), rho), s, rho) for j in idx]
                for i in idx]
    gf, gg, Hf, Hg = grad(F, 3), grad(G, m), hess(F, 3), hess(G, m)
    j1 = next(j for j in range(5) if coprime(gf[j], rho))
    inv_f = uinv_mod(gf[j1], rho)
    c = amul(gg[j1], inv_f, rho)
    good = all(urem(uadd(gg[j], uscale(amul(c, gf[j], rho), -1)), rho) == [] for j in range(5))
    L = [[uadd(Hg[i][j], uscale(amul(c, Hf[i][j], rho), -1)) for j in range(5)] for i in range(5)]
    basis = []
    for j in range(5):
        if j != j1:
            v = [[] for _ in range(5)]
            v[j] = [1]
            v[j1] = uscale(amul(gf[j], inv_f, rho), -1)
            basis.append(v)

    def bil(u, M, v):
        t = []
        for i in range(5):
            for j in range(5):
                if u[i] and v[j]:
                    t = uadd(t, amul(amul(u[i], M[i][j], rho), v[j], rho))
        return t
    Binv = inv4([[bil(basis[a_], L, basis[b_]) for b_ in range(4)] for a_ in range(4)], rho)
    good &= Binv is not None
    wts = apow(xk, m, rho)
    out = []
    for H in Hs:
        gh = grad(H, m)
        w = []
        for a_ in range(4):
            t = []
            for j in range(5):
                if basis[a_][j]:
                    t = uadd(t, amul(basis[a_][j], gh[j], rho))
            w.append(t)
        Q = []
        for a_ in range(4):
            for b_ in range(4):
                Q = uadd(Q, amul(amul(w[a_], Binv[a_][b_], rho), w[b_], rho))
        val = amul(wts, Q, rho)
        out.append(((val[n - 1] if len(val) >= n else 0) * lc_inv) % P)
    return good, out


def conic_rho(X, qs, al, be, U, V, Wc):
    Ux, Vx = restrict_param(U, X), restrict_param(V, X)
    Wv = [uadd(uscale(Ux, al[c]), uscale(Vx, be[c])) for c in Wc]
    gq = [restrict_param(q, X) for q in qs]
    return uadd(umul(Wv[1], gq[2]), uscale(umul(Wv[2], gq[1]), -1))


def tangent_basis(X, rho, m):
    mons = gs.monomials(m)
    res = monomial_residues(X, rho, m)
    n = len(rho) - 1
    rows = [[(res[mn][r] if r < len(res[mn]) else 0) for mn in mons] for r in range(n)]
    return mons, rows


def randcomb(rng, polys):
    out = {}
    for bp in polys:
        cf = rng.randrange(P)
        for k, v in bp.items():
            out[k] = (out.get(k, 0) + cf * v) % P
    return {k: v for k, v in out.items() if v}


def part_D(F, stored):
    print("Part D: second order at the conic nodes (integral data, over F_p)")
    rng = random.Random(11)
    cases = []
    # sections containing P1 cup Q1 with random U, V of degree m-1, m = 1, 2, 3
    for m in (1, 2, 3):
        while True:
            al, be, gam, X, qs, Qc = conic_data(F, 1, rng)
            rf = lambda d: {mn: rng.randint(-3, 3) for mn in gs.monomials(d)}
            U = {k: v for k, v in rf(m - 1).items() if v} or {tuple([0] * 6): 1}
            V = {k: v for k, v in rf(m - 1).items() if v} or {tuple([0] * 6): 2}
            rho = conic_rho(X, qs, al, be, U, V, [3, 4, 5])
            if len(rho) - 1 == 2 * m + 2 and coprime(rho, uderiv(rho)):
                break
        G = padd(pmul(lin(al), U), pmul(lin(be), V))
        cases.append((m, "D = X cap V(f U + g V)", X, rho, G, al, be, 1))
    for m in (4, 5):
        ex, blocks, cvals = stored[m]
        b = next(k for k, (lab, _, _) in enumerate(blocks) if lab == ("K1",))
        G = padd(prod(ex['fs']), prod(ex['gs']))
        cases.append((m, "the two-plane grid seed", blocks[b][1], blocks[b][2], G, ex['fs'][1], ex['gs'][1], 1))
    for m, name, X, rho, G, al, be, which in cases:
        mons, rows = tangent_basis(X, rho, m)
        rk = gs.rank_mod(rows, len(mons))
        N = [{mn: x for mn, x in zip(mons, v) if x} for v in nullspace_mod(rows, len(mons))]
        Hgen = [randcomb(rng, N) for _ in range(3)]
        fgb = [pmul(lin(al), {mn: 1}) for mn in gs.monomials(m - 1)] + \
            [pmul(lin(be), {mn: 1}) for mn in gs.monomials(m - 1)]
        ipb = [pmul(lin([1 if k == j else 0 for k in range(6)]), {mn: 1})
               for j in (3, 4, 5) for mn in gs.monomials(m - 1)]
        Hfg = [randcomb(rng, fgb) for _ in range(2)]
        Hip = [randcomb(rng, ipb) for _ in range(2)]
        good, ob = second_order(F, X, rho, G, m, Hgen + Hfg + Hip)
        zero_known = all(x == 0 for x in ob[3:])
        if m == 1:
            # the tangent space is W1 itself: every direction is realized, and Ob vanishes
            ok(good and rk == 2 * m + 1 and all(x == 0 for x in ob),
               f"m=1, {name}: the 4 conic nodes impose rank 3 on S_1; the second-order "
               f"obstruction vanishes on the whole 3-dimensional fibre tangent space")
        else:
            ok(good and rk == 2 * m + 1 and zero_known and all(x != 0 for x in ob[:3]),
               f"m={m}, {name}: the {2*m+2} conic nodes impose rank {2*m+1} on S_{m}; the "
               f"second-order obstruction Ob vanishes on (f,g)_{m} and on I_P1({m}) and is "
               f"nonzero on 3 random vectors of the {len(N)}-dimensional fibre tangent space")
    # both conics at m = 4: two quadrics on the common fibre tangent space
    m = 4
    ex, blocks, cvals = stored[m]
    G = padd(prod(ex['fs']), prod(ex['gs']))
    bK = [next(k for k, (lab, _, _) in enumerate(blocks) if lab == (nm,)) for nm in ("K1", "K2")]
    mons = gs.monomials(m)
    rows = []
    for b in bK:
        _, rb = tangent_basis(blocks[b][1], blocks[b][2], m)
        rows += rb
    rkK = gs.rank_mod(rows, len(mons))
    N = [{mn: x for mn, x in zip(mons, v) if x} for v in nullspace_mod(rows, len(mons))]
    Hs = [randcomb(rng, N) for _ in range(4)]
    sums = {}
    for i in range(4):
        for j in range(i, 4):
            Hij = dict(Hs[i])
            if j != i:
                for k, v in Hs[j].items():
                    Hij[k] = (Hij.get(k, 0) + v) % P
            sums[(i, j)] = {k: v for k, v in Hij.items() if v}
    keys = list(sums)
    grams = []
    goodK = True
    for b in bK:
        good, ob = second_order(F, blocks[b][1], blocks[b][2], G, m, [sums[k] for k in keys])
        goodK &= good
        val = dict(zip(keys, ob))
        Gm = [[0] * 4 for _ in range(4)]
        for i in range(4):
            Gm[i][i] = val[(i, i)]
        for i in range(4):
            for j in range(i + 1, 4):
                Gm[i][j] = Gm[j][i] = (val[(i, j)] - val[(i, i)] - val[(j, j)]) * pow(2, P - 2, P) % P
        grams.append(Gm)
    r1 = gs.rank_mod([list(r) for r in grams[0]], 4)
    r2 = gs.rank_mod([list(r) for r in grams[1]], 4)
    flat = [[x for r in g for x in r] for g in grams]
    nonprop = gs.rank_mod(flat, 16) == 2
    ok(goodK and rkK == 4 * m + 2 and r1 >= 3 and r2 >= 3 and nonprop,
       f"m=4, both conics of the grid seed: the {4*m+4} conic nodes impose rank {rkK} on S_4; "
       f"on a random 4-dimensional subspace of the {len(N)}-dimensional fibre tangent space "
       f"the two obstruction quadrics have ranks {r1}, {r2} and are not proportional")


def main():
    part_A()
    cmb4 = part_B()
    F, stored = part_C(cmb4)
    part_D(F, stored)
    if FAILED:
        print(f"{len(FAILED)} checks FAILED")
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
