#!/usr/bin/env python3
"""Exact checks for research/two-plane-circuit-rigidity.md.

Run from the repository root:

    python3 -B checks/two_plane_rigidity.py      # about twenty seconds

It imports helpers from checks/grid_sections.py, checks/plane_grid_sections.py
and checks/two_plane_grids.py (same directory).  No third-party packages.

Coefficient fields.  The seed is the integral m = 4 two-plane grid section of
checks/two_plane_grids.py, Part C (same random seeds): a cubic
F = sum_{i<3<=j} x_i x_j l_ij with integral l_ij, containing the disjoint
planes P1 = V(x3,x4,x5) and P2 = V(x0,x1,x2), and integral linear forms.
Node data are handled, as there, in the algebras F_p[t]/(phi) of the node
polynomials, p = 2147483629.  Two ranks are certificates over Q, because a
rank of the reduction of p-integral data modulo p is a lower bound for the
rank over Q:

  * rank E_S >= 69 over Q, hence dim T_S <= 182 - 69 = 113 over C;
  * the 113 explicit tangent vectors of the family F_y (integral polynomials)
    have rank >= 113 over Q.

The seed identity G = (f1 f2)(f0 f3) + (g2 g3) g1 g0 and the containment of
the planes in the family members are checked exactly over Z.  All other "ok"
lines (the family lies in T_S, its vertical part equals T^v_S, the image in
S_3 has rank 54, the twelve second-order fibre quadrics vanish on T^v_S, the
forced plane points) are consistency checks modulo p of statements proved
over Q in the note, not certificates.  "info" lines report computations that
are not used as certificates.

Part A: the seed, its 128 certified nodes and the circuit (t1,t2) = (2,1)
        with support S of 79 nodes.
Part B: dim T_S <= 113 (certificate) and rho_S = 2.
Part C: the family F_y of the merged cycle 2P1 + P2 + T + S21 with
        T = X cap V(a, q): seed identity, planes, tangent rank 113.
Part D: second order: the 12 fibre quadrics vanish on T^v_S; the conic
        obstruction Ob is nonzero on the larger space T^v_K.
Part E: forced nodes and the unmerged family (108 < 113).

Expected output: five part headers, 10 lines starting with "ok", 2 lines
starting with "info" and "all checks passed".  Exit status 1 on failure.
"""

import sys
import random
from math import gcd

import grid_sections as gs
import plane_grid_sections as pg
import two_plane_grids as tp

P = gs.P
FAILED = []
utrim, uadd, uscale, umul, urem = pg.utrim, pg.uadd, pg.uscale, pg.umul, pg.urem
coprime, uinv_mod = pg.coprime, pg.uinv_mod
pmul, padd, lin, pdiff, prod, restrict_param = pg.pmul, pg.padd, pg.lin, pg.pdiff, pg.prod, pg.restrict_param

W1, W2 = (3, 4, 5), (0, 1, 2)


def ok(cond, msg):
    if cond:
        print("ok   ", msg)
    else:
        print("FAIL ", msg)
        FAILED.append(msg)


def e(k):
    return lin([1 if j == k else 0 for j in range(6)])


def m4_circuit():
    """The m = 4 circuit of checks/two_plane_grids.py, Part B (same search)."""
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
                    circ, vv = tp.is_ext2_circuit(a, cp)
                    t1, t2 = cp[0], cp[a + 1]
                    if circ and gcd(t1, t2) == 1 and (best is None or abs(t1 * t2) > abs(best[0] * best[1])):
                        best = (t1, t2, cp)
    return best


def in_T(vecs, rS, r3S, n3):
    """(F', G') in T_S: G'(x) - c_x F'(x) = 0 at every node of S (block coordinates)."""
    for v in vecs:
        F3, Gm = v[:n3], v[n3:]
        for x3, xm in zip(r3S, rS):
            if (sum(p_ * q_ for p_, q_ in zip(xm, Gm)) - sum(p_ * q_ for p_, q_ in zip(x3, F3))) % P:
                return False
    return True


def vanish(rows, vecs):
    return all(sum(x * y for x, y in zip(r, v)) % P == 0 for r in rows for v in vecs)


# ---------------------------------------------------------------------------
# Part A

def part_A():
    print("Part A: the seed and the circuit (integral data, over F_p)")
    rng = random.Random(3)
    while True:
        F = tp.two_plane_cubic(rng)
        if tp.smooth_cert(F):
            break
    ex = tp.example(F, 4, random.Random(1003))
    blocks, fine = tp.build_blocks(ex)
    nodes_ok, cvals = tp.certify_nodes(ex, blocks)
    nodes_ok &= tp.distinct_check(ex, blocks)
    mu = sum(len(phi) - 1 for _, _, phi in blocks)
    ok(fine and nodes_ok and mu == 128,
       "m=4 seed of two_plane_grids.py: X smooth, 128 distinct ordinary nodes in 56 blocks")
    t1, t2, cp = m4_circuit()
    a = 3
    forms = tp.ext2_forms(a)
    vv = tp.form_values(forms, cp)
    fval = {lab: x for (lab, _, _), x in zip(forms, vv)}
    sel = [fval[lab] != 0 for lab, _, _ in blocks]
    sizeS = sum(len(phi) - 1 for (lab, _, phi), s in zip(blocks, sel) if s)
    # border-zero coefficients: row 1 = (2 [P1], 1, 1), row 2 = (1, 1 [P2], 0), row 3 = 0
    cyc = cp == [2, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
    ok((t1, t2) == (2, 1) and cyc and sizeS == 79,
       "circuit (t1,t2) = (2,1): cycle y = 2 P1 + P2 + S12 + S13 + S21, support S of 79 nodes")
    return F, ex, blocks, cvals, sel, fval


# ---------------------------------------------------------------------------
# Part B

def part_B(blocks, cvals, sel):
    print("Part B: the Zariski tangent space T_S (certificate: dim T_S <= 113)")
    m = 4
    rS, nm = tp.ev_rows(blocks, cvals, m, False, sel)
    r3S, n3 = tp.ev_rows(blocks, cvals, 3, True, sel)
    rk = gs.rank_mod(rS, nm)
    ES = gs.rank_mod(tp.hstack(rS, r3S), nm + n3)
    ok(ES == 69 and rk == 67 and n3 + nm - ES == 113,
       f"rank E_S = {ES} (so dim T_S <= {n3 + nm - ES} over C), rank ev_S(S_4) = {rk}, rho_S = {ES - rk}")
    NS = tp.nullspace_mod(rS, nm)
    return rS, r3S, nm, n3, NS


# ---------------------------------------------------------------------------
# Part C: the family F_y

def family_vectors(F, ex):
    """Tangent vectors at the seed of the family
       G' = a b A + a c B + q b C + q c E + F' L,
       a, c in W1', b in W2', q in (W2')_2, A in S_2, B in (W2')_2, C in W1', E, L in S_1,
    over cubics F' containing two disjoint planes.  Seed: a = f1, b = f2, c = g1,
    q = g2 g3, A = f0 f3, E = g0, B = C = L = 0."""
    fs, gg = ex['fs'], ex['gs']
    f = [lin(v) for v in fs]
    g = [lin(v) for v in gg]
    m = 4
    m3, mm = gs.monomials(3), gs.monomials(m)
    i3 = {x: k for k, x in enumerate(m3)}
    im = {x: k for k, x in enumerate(mm)}
    n3, nm = len(m3), len(mm)
    G = padd(prod(fs), prod(gg))
    a, b, c, q = f[1], f[2], g[1], pmul(g[2], g[3])
    A0, E0 = pmul(f[0], f[3]), g[0]
    S2 = gs.monomials(2)
    W2_2 = [mn for mn in S2 if any(mn[k] for k in W2)]
    vert = []

    def add(poly):
        vert.append(tp.poly_vec(poly, im, nm))
    for mn in S2:
        add(pmul(pmul(a, b), {mn: 1}))          # A
    for mn in W2_2:
        add(pmul(pmul(a, c), {mn: 1}))          # B
    for k in W1:
        add(pmul(pmul(q, b), e(k)))             # C
    for k in range(6):
        add(pmul(pmul(q, c), e(k)))             # E
    for k in range(6):
        add(pmul(F, e(k)))                      # L
    for k in W1:
        add(pmul(e(k), pmul(b, A0)))            # a in W1:   da (b A + c B)
    for k in W2:
        add(pmul(e(k), pmul(a, A0)))            # b in W2:   db (a A + q C)
    for k in W1:
        add(pmul(e(k), pmul(q, E0)))            # c in W1:   dc (a B + q E)
    for mn in W2_2:
        add(pmul({mn: 1}, pmul(c, E0)))         # q in (W2)_2: dq (b C + c E)
    full = [[0] * n3 + v for v in vert]
    for mn in m3:                               # cubics through both fixed planes
        if any(mn[k] for k in W2) and any(mn[k] for k in W1):
            full.append(tp.poly_vec({mn: 1}, i3, n3) + [0] * nm)
    for a_ in range(6):                         # coordinate changes
        for b_ in range(6):
            full.append(tp.poly_vec(pmul(e(a_), pdiff(F, b_)), i3, n3) +
                        tp.poly_vec(pmul(e(a_), pdiff(G, b_)), im, nm))
    seed = padd(padd(pmul(pmul(a, b), A0), pmul(pmul(q, c), E0)), {k: -v for k, v in G.items()})
    return vert, full, not any(seed.values())


def restrict_zero(poly, coords):
    return {k: v for k, v in poly.items() if all(k[c] == 0 for c in coords) and v}


def planes_exact(F, rng):
    """Random integral members of the family over the seed cubic vanish on P1 and P2 (exact)."""
    good = True
    rl = lambda ks: lin([rng.randint(-5, 5) if j in ks else 0 for j in range(6)])
    rq = lambda: {mn: rng.randint(-5, 5) for mn in gs.monomials(2)}
    rqW2 = lambda: {mn: rng.randint(-5, 5) for mn in gs.monomials(2) if any(mn[k] for k in W2)}
    for _ in range(3):
        a, c, b = rl(W1), rl(W1), rl(W2)
        q, A, B, C, E, L = rqW2(), rq(), rqW2(), rl(W1), rl(range(6)), rl(range(6))
        Gp = padd(padd(padd(padd(pmul(pmul(a, b), A), pmul(pmul(a, c), B)),
                            pmul(pmul(q, b), C)), pmul(pmul(q, c), E)), pmul(F, L))
        good &= not restrict_zero(Gp, W1) and not restrict_zero(Gp, W2)
    return good


def part_C(F, ex, blocks, cvals, sel, rS, r3S, nm, n3, NS):
    print("Part C: the family F_y of the merged cycle 2 P1 + P2 + T + S21 (certificate: rank 113)")
    vert, full, seed_ok = family_vectors(F, ex)
    ok(seed_ok and planes_exact(F, random.Random(17)),
       "exact over Z: G = (f1 f2)(f0 f3) + (g2 g3) g1 g0, so T = X cap V(f1, g2 g3) = S12 + S13 and "
       "S21 = X cap V(f2, g1); random integral members of the family vanish on P1 and P2")
    rV = gs.rank_mod(vert, nm)
    rVS = gs.rank_mod(vert + NS, nm)
    ok(vanish(rS, vert) and rV == 59 and rVS == 59 and len(NS) == 59,
       f"vertical family vectors vanish on S and span T^v_S = ker ev_S(S_4) (dimension {rV})")
    rF = gs.rank_mod(full, n3 + nm)
    ok(rF == 113, f"the family tangent vectors have rank {rF} = 113 modulo p, hence >= 113 over Q")
    rF3 = gs.rank_mod([v[:n3] for v in full], n3)
    ok(in_T(full, rS, r3S, n3) and rF3 == 54,
       "the family tangent space lies in T_S and its image in S_3 has rank 54 = dim T(B_Gamma)")
    return vert


# ---------------------------------------------------------------------------
# Part D: second order on the fibre

def amul(x, y, rho):
    return urem(umul(x, y), rho)


def apow(x, k, rho):
    r = [1]
    for _ in range(k):
        r = amul(r, x, rho)
    return r


def block_setup(F, X, rho, G, m):
    """Affine chart x_k0 = 1 at the roots of rho: tangent basis of T_x X, the inverse of
    the Hessian B of g - c f on T_x X, and x_k0^m (as in two_plane_grids.second_order)."""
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
    Binv = tp.inv4([[bil(basis[x], L, basis[y]) for y in range(4)] for x in range(4)], rho)
    good &= Binv is not None
    return dict(idx=idx, xm=apow(xk, m, rho), basis=basis, Binv=Binv, rho=rho,
                res=tp.monomial_residues(X, rho, m - 1), s=apow(xk_inv, m - 1, rho), good=good)


def w_vec(bd, H):
    rho = bd['rho']
    gh = []
    for j in bd['idx']:
        tot = []
        for mon, cf in pdiff(H, j).items():
            if cf % P:
                tot = uadd(tot, uscale(bd['res'][mon], cf))
        gh.append(amul(urem(tot, rho), bd['s'], rho))
    w = []
    for x in range(4):
        t = []
        for j in range(5):
            if bd['basis'][x][j] and gh[j]:
                t = uadd(t, amul(bd['basis'][x][j], gh[j], rho))
        w.append(t)
    return w


def part_D(F, ex, blocks, cvals, sel, rS, nm, NS):
    print("Part D: second order on the fibre (consistency)")
    m = 4
    G = padd(prod(ex['fs']), prod(ex['gs']))
    mons = gs.monomials(m)
    Hs = [{mn: x for mn, x in zip(mons, v) if x} for v in NS]
    nb = len(Hs)
    Rel = tp.nullspace_mod([list(col) for col in zip(*rS)], len(rS))
    rowpos = [(b, r) for b in range(len(blocks)) if sel[b] for r in range(len(blocks[b][2]) - 1)]
    # Q^hom_B(h_i, h_j) = x_k0^m w_i^T B^-1 w_j in F_p[t]/(phi_B), for all blocks B in S
    Qv = {}
    good = True
    for b in range(len(blocks)):
        if not sel[b]:
            continue
        lab, X, rho = blocks[b]
        bd = block_setup(F, X, rho, G, m)
        good &= bd['good']
        W = [w_vec(bd, H) for H in Hs]
        U = [[[] for _ in range(4)] for _ in Hs]
        for i in range(nb):
            for x in range(4):
                t = []
                for y in range(4):
                    if bd['Binv'][x][y] and W[i][y]:
                        t = uadd(t, amul(bd['Binv'][x][y], W[i][y], rho))
                U[i][x] = t
        n = len(rho) - 1
        for i in range(nb):
            XW = [amul(bd['xm'], W[i][x], rho) for x in range(4)]
            for j in range(i, nb):
                t = []
                for x in range(4):
                    if XW[x] and U[j][x]:
                        t = uadd(t, umul(XW[x], U[j][x]))
                t = urem(t, rho)
                Qv[(b, i, j)] = [(t[r] if r < len(t) else 0) for r in range(n)]
    zero = True
    for ell in Rel:
        nzl = [((b, r), x) for (b, r), x in zip(rowpos, ell) if x % P]
        for i in range(nb):
            for j in range(i, nb):
                if sum(x * Qv[(b, i, j)][r] for (b, r), x in nzl) % P:
                    zero = False
    ok(good and len(Rel) == 12 and zero,
       "the 12 second-order fibre quadrics sum_x beta_x Q_x (beta a relation of ev_S(S_4)) vanish "
       "identically on T^v_S; in particular Ob_1 = Ob_2 = 0 there")
    # sanity: the conic obstruction is nonzero on the larger space T^v_K
    rng = random.Random(23)
    bK = next(k for k, (lab, _, _) in enumerate(blocks) if lab == ("K1",))
    _, rows = tp.tangent_basis(blocks[bK][1], blocks[bK][2], m)
    NK = tp.nullspace_mod(rows, nm)
    def randvec(N):
        cf = [rng.randrange(P) for _ in N]              # one coefficient per basis vector
        return [sum(c * v[k] for c, v in zip(cf, N)) % P for k in range(nm)]
    vK, vS = randvec(NK), randvec(NS)
    inside = vanish(rows, [vK]) and vanish(rS, [vS])
    HK = {mn: x for mn, x in zip(mons, vK) if x}
    HS = {mn: x for mn, x in zip(mons, vS) if x}
    good2, ob = tp.second_order(F, blocks[bK][1], blocks[bK][2], G, m, [HK, HS])
    ok(good2 and inside and ob[0] != 0 and ob[1] == 0,
       "two_plane_grids.second_order: Ob_1 is nonzero at a random vector of T^v_K1 and zero at a "
       "random vector of T^v_S (both vectors checked to lie in these spaces)")


# ---------------------------------------------------------------------------
# Part E: forced nodes and the unmerged family

def ideal_part(gens, im, nm, m=4):
    out = []
    for p_, dg in gens:
        for mn in gs.monomials(m - dg):
            out.append(tp.poly_vec(pmul(p_, {mn: 1}), im, nm))
    return out


def intersect(A, B, nm):
    rows = A + [[(-x) % P for x in v] for v in B]
    K = tp.nullspace_mod([list(col) for col in zip(*rows)], len(rows))
    return [[sum(kv[i] * A[i][j] for i in range(len(A))) % P for j in range(nm)] for kv in K]


def part_E(F, ex, blocks, cvals, sel, fval, nm, NS):
    print("Part E: forced nodes and the unmerged family (consistency)")
    m = 4
    plane_out = [b for b, (lab, _, _) in enumerate(blocks)
                 if not sel[b] and lab[0] in ("P1", "P2", "P1Q2", "Q1P2")]
    forced = True
    for b in plane_out:
        rows, _ = tp.ev_rows([blocks[b]], [cvals[b]], m, False)
        forced &= vanish(rows, NS)
    free = []
    for b, (lab, _, phi) in enumerate(blocks):
        if sel[b] or b in plane_out:
            continue
        rows, _ = tp.ev_rows([blocks[b]], [cvals[b]], m, False)
        free.append(gs.rank_mod([[sum(r[k] * v[k] for k in range(nm)) % P for r in rows] for v in NS],
                                len(rows)) > 0)
    ok(len(plane_out) == 5 and forced and all(free),
       "T^v_S vanishes at the 5 plane points outside S, and takes nonzero values on every other block "
       "outside S")
    # the five surfaces of y deformed independently (no merging): vertical tangent 54
    fs, gg = ex['fs'], ex['gs']
    f = [lin(v) for v in fs]
    g = [lin(v) for v in gg]
    mm = gs.monomials(m)
    im = {x: k for k, x in enumerate(mm)}

    def surf(i, j):
        al = prod([fs[k] for k in range(4) if k != i])
        be = prod([gg[k] for k in range(4) if k != j])
        vecs = ideal_part([(f[i], 1), (g[j], 1), (F, 3)], im, nm)
        for k in range(6):
            vecs.append(tp.poly_vec(pmul(al, e(k)), im, nm))
            vecs.append(tp.poly_vec(pmul(be, e(k)), im, nm))
        return vecs
    T = intersect(ideal_part([(e(c), 1) for c in W1], im, nm), ideal_part([(e(c), 1) for c in W2], im, nm), nm)
    for (i, j) in ((1, 2), (1, 3), (2, 1)):
        T = intersect(T, surf(i, j), nm)
    r = gs.rank_mod(T, nm)
    print(f"info  first-order deformations of D carrying independent deformations of P1, P2, S12, S13, "
          f"S21: vertical dimension {r} < 59 = dim T^v_S (total 54 + {r} = {54 + r} < 113)")
    print("info  global nodality of the seed (no singular points off the 128 listed ones) is not "
          "checked, as in two_plane_grids.py")


def main():
    F, ex, blocks, cvals, sel, fval = part_A()
    rS, r3S, nm, n3, NS = part_B(blocks, cvals, sel)
    part_C(F, ex, blocks, cvals, sel, rS, r3S, nm, n3, NS)
    part_D(F, ex, blocks, cvals, sel, rS, nm, NS)
    part_E(F, ex, blocks, cvals, sel, fval, nm, NS)
    if FAILED:
        print(f"{len(FAILED)} checks FAILED")
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
