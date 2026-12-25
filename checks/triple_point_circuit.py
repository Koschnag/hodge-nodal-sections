"""Exact checks for research/triple-point-circuit.md.

Setting.  P = e0 in P^5 and H = {x5 = 0}.  T is the union of four planes

    Pi_1 = <e0, e3, e4>,  Pi_2 = <e0, e1, e2>,  Pi_3 = <e0, e1+e3, e2+e4>  (in H, through P),
    Pi_4 = <e1, e3, Q>,   Q = e2 + 2 e4 + e5.

Pi_1, Pi_2, Pi_3 meet pairwise only in P.  Pi_4 meets them in the single points
v1 = e3, v2 = e1, v3 = e1 + e3 of the line L = Pi_4 n H, and P is not on Pi_4.
Every cubic through T also contains Pi_5 = <P, L> = <e0, e1, e3>, which meets
Pi_k in the line M_k = <P, v_k> and Pi_4 in L.  X = V(F) for the explicit
integral cubic F below, which vanishes on T.  Coefficient field: Q throughout,
except for one rank computed modulo the prime 32003, which bounds the rank over
Q from below.

The script verifies:

  * the incidences above; the tangent lines of Pi_1, Pi_2, Pi_3 at P are pairwise
    skew, lie on a unique quadric, and that quadric is the smooth tangent cone
    q = x1 x4 - x2 x3 of X n H at P;
  * X is smooth: the degree-7 Macaulay matrix of the partials of F has rank
    dim S_7 = 792 modulo 32003, hence over Q, so (S/J_F)_7 = 0 and the partials
    have no common zero; the five planes are rigid in X (H^0(N) = 0);
  * the structure of O_T: seven explicit linear conditions on four plane forms
    (two agreements and two first-order conditions at P, one agreement at each
    v_k) have rank 7 in degrees 2 and 3, the image of S_d satisfies them and has
    dimension 4 C(d+2,2) - 7, so h^1(I_T(3)) = 0; the three tangent lines impose
    independent conditions in degrees 2, 3, 4;
  * the base locus of |I_T(3)| is T + Pi_5;
  * for an explicit integral G in H^0(I_T(m)), m = 4 (and 5 with --extended):
    each degeneracy scheme Sigma_k (the singular points of D = X n V(G) on Pi_k)
    is m^2 + 3 distinct reduced points containing the shared points, so that
    mu = 4m^2 + 7; for m = 3 the same on the five planes T + Pi_5, with m + 1
    nodes on each of the lines M_1, M_2, M_3, L, so that mu = 44, and exact
    Hessian determinants at P, v_1, v_2, v_3 (the section built from the
    unshifted weight list is not nodal at v_1, so m = 3 uses a shifted list);
    in both cases the ranks of

        ev : S_{2m-3} -> functions on Sing D, a |-> a(x),
        E  : S_{2m-3} + S_m -> functions on Sing D, (a, K) |-> a(x) + c_x K(x),

    where grad G(x) = c_x grad F(x), computed as in checks/cubic_link_defect.py
    in the blocks (+)_k (S/J_k)_{2m-1} after multiplying by phi_k, which is
    certified to be a unit on Sigma_k;
  * the circuits of the lattices spanned by the plane link vectors (4 planes:
    23 circuits, 4 with an entry 3; 5 planes: 52 circuits, 5 with an entry 3),
    their primitive normalization and norms;
  * the consistency of Theorem 1 of research/nodal-link-norms.md with the
    one-ruling entries, using the node counts proved in the note (an
    arithmetic check), and the lattice numbers.

Not checked here: Bertini off the base locus, generic smoothness, the openness
arguments, Hilbert-Burch, Theorem 2 of research/cubic-link-defect.md, the
inclusion of link relations in evaluation relations, and the cited first-jets
results.

Run from the repository root:

    python3 -B checks/triple_point_circuit.py              # about ten seconds
    python3 -B checks/triple_point_circuit.py --extended   # adds m = 5, about half a minute

Expected output: sixteen lines beginning with "ok" (seventeen with --extended),
then "all checks passed".
"""

import itertools
import sys
from fractions import Fraction
from math import comb, gcd

import sympy as sp

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from cubic_link_defect import (WEIGHTS, certify_plane, monos, nullspace, ok, padd,  # noqa: E402
                               pdiff, pmul, pscale, quotient, rank, vec)

N = 6


def e(i):
    return [1 if j == i else 0 for j in range(N)]


def vadd(*vs):
    return [sum(c) for c in zip(*vs)]


P, Q = e(0), vadd(e(2), [0, 0, 0, 0, 2, 0], e(5))
PLANES = [[e(0), e(3), e(4)],
          [e(0), e(1), e(2)],
          [e(0), vadd(e(1), e(3)), vadd(e(2), e(4))],
          [e(1), e(3), Q]]
V = {1: e(3), 2: e(1), 3: vadd(e(1), e(3))}        # v_k = Pi_k n Pi_4

# The cubic: an element of H^0(I_T(3)) with small integral coefficients.
F_TERMS = """-2 200001 1 110010 4 110001 -1 101100 3 101001 -2 100101 4 100011
-2 020010 4 020001 4 011100 8 011010 -4 011001 -3 010110 2 010101 -2 010020
-2 010011 -10 002100 -2 002010 7 002001 1 001200 4 001110 2 001101 2 001020
-2 001011 4 001002 -1 000201 2 000111 -4 000102 -3 000021 2 000012 -3 000003"""
_t = F_TERMS.split()
F = {tuple(int(ch) for ch in _t[i + 1]): int(_t[i]) for i in range(0, len(_t), 2)}


def restrict(p, A):
    """Pull back along t |-> sum_j t_j A[j]."""
    r = {}
    for ex, c in p.items():
        term = {(0, 0, 0): c}
        for i, k in enumerate(ex):
            lin = {tuple(int(jj == j) for jj in range(3)): A[j][i] for j in range(3) if A[j][i]}
            for _ in range(k):
                term = pmul(term, lin)
        r = padd(r, term)
    return r


def evaluate(p, pt):
    total = Fraction(0)
    for ex, c in p.items():
        term = Fraction(c)
        for i, k in enumerate(ex):
            term *= Fraction(pt[i])**k
        total += term
    return total


def forms_on(planes, m):
    Sm = monos(N, m)
    rows = []
    for A in planes:
        cols = [vec(restrict({ex: 1}, A), m) for ex in Sm]
        rows += [[cols[j][i] for j in range(len(Sm))] for i in range(len(monos(3, m)))]
    return nullspace(rows, len(Sm))


def integral(v):
    L = 1
    for c in v:
        L = L*c.denominator//gcd(L, c.denominator)
    return [int(c*L) for c in v]


def normal_frame(A):
    """Linear forms l_1, l_2, l_3 cutting out the plane and vectors w_j with l_i(w_j) = delta_ij."""
    ls = [integral(v) for v in nullspace([list(r) for r in A], N)]
    ws = []
    for j in range(3):
        # a particular solution of l_i(w) = delta_ij, i = 1, 2, 3
        rows = [ls[i] + [1 if i == j else 0] for i in range(3)]
        sol = nullspace(rows, N + 1)
        w = next(s for s in sol if s[N] != 0)
        ws.append([-c/w[N] for c in w[:N]])
    return ls, ws


def directional(p, w):
    r = {}
    for i in range(N):
        if w[i]:
            r = padd(r, pscale(pdiff(p, i), w[i]))
    return r


def plane_data(G, A):
    _, ws = normal_frame(A)
    Fj = [restrict(directional(F, w), A) for w in ws]
    gj = [restrict(directional(G, w), A) for w in ws]
    minors = [padd(pmul(Fj[i], gj[j]), pmul(Fj[j], gj[i]), -1) for i, j in [(0, 1), (0, 2), (1, 2)]]
    return Fj, gj, minors


def plane_coords(A, pt):
    """Coordinates t with sum t_j A[j] = pt (exact), or None."""
    rows = [[A[j][i] for j in range(3)] + [-pt[i]] for i in range(N)]
    for s in nullspace(rows, 4):
        if s[3] != 0:
            return [c/s[3] for c in s[:3]]
    return None


# ------------------------------------------------------------------ smoothness
def rank_mod(rows, p):
    piv, r = {}, 0
    for row in rows:
        row = {c: v % p for c, v in row.items() if v % p}
        while row:
            c = min(row)
            if c in piv:
                f = row[c]
                for cc, vv in piv[c].items():
                    nv = (row.get(cc, 0) - f*vv) % p
                    if nv:
                        row[cc] = nv
                    else:
                        row.pop(cc, None)
            else:
                inv = pow(row[c], p - 2, p)
                piv[c] = {cc: (vv*inv) % p for cc, vv in row.items()}
                r += 1
                break
    return r


def jacobian_rank7(p=32003):
    S7 = monos(N, 7)
    idx = {mm: i for i, mm in enumerate(S7)}
    rows = []
    for i in range(N):
        g = pdiff(F, i)
        for mm in monos(N, 5):
            rows.append({idx[tuple(a + b for a, b in zip(ex, mm))]: c for ex, c in g.items()})
    return rank_mod(rows, p), len(S7)


# ------------------------------------------------------------------ O_T conditions
def ot_conditions(d):
    """The seven linear conditions on (s_1, ..., s_4) in (+)_k S(Pi_k)_d that
    describe H^0(O_T(d)): s_1(P) = s_2(P) = s_3(P), the two relations among the
    derivatives at P coming from relations among the tangent directions, and
    s_k(v_k) = s_4(v_k)."""
    M3 = monos(3, d)
    nb = len(M3)

    def functional(k, f):
        row = [Fraction(0)]*(4*nb)
        for i, mm in enumerate(M3):
            row[k*nb + i] = f(mm)
        return row

    def value_at(t):
        return lambda mm: evaluate({mm: 1}, t)

    def deriv_at_P(j):            # d/dt_j at t = (1, 0, 0)
        return lambda mm: Fraction(int(mm[j] == 1 and mm[0] == d - 1))

    conds = []
    tP = [plane_coords(PLANES[k], P) for k in range(3)]
    assert all(t == [1, 0, 0] for t in tP)
    vP = [functional(k, value_at(tP[k])) for k in range(3)]
    conds += [[a - b for a, b in zip(vP[0], vP[1])], [a - b for a, b in zip(vP[1], vP[2])]]
    # relations among the six tangent directions A_k[j], k = 1..3, j = 1, 2, modulo P
    dirs = [(k, j) for k in range(3) for j in (1, 2)]
    rel_rows = [[PLANES[k][j][i] for (k, j) in dirs] for i in range(1, N)]   # drop the P-coordinate
    rels = nullspace(rel_rows, len(dirs))
    assert len(rels) == 2
    for r in rels:
        # sum r_(k,j) A_k[j] = lambda P; then sum r d_j s_k(P) = lambda d s(P)
        lam = sum(r[a]*PLANES[k][j][0] for a, (k, j) in enumerate(dirs))
        row = [Fraction(0)]*(4*nb)
        for a, (k, j) in enumerate(dirs):
            row = [x + r[a]*y for x, y in zip(row, functional(k, deriv_at_P(j)))]
        row = [x - lam*d*y for x, y in zip(row, functional(0, value_at(tP[0])))]
        conds.append(row)
    for k in (1, 2, 3):
        t1, t4 = plane_coords(PLANES[k - 1], V[k]), plane_coords(PLANES[3], V[k])
        conds.append([a - b for a, b in zip(functional(k - 1, value_at(t1)), functional(3, value_at(t4)))])
    return conds


def image_of_S(d):
    rows = []
    for ex in monos(N, d):
        rows.append(sum((vec(restrict({ex: 1}, A), d) for A in PLANES), []))
    return rows


# ------------------------------------------------------------------ nodes and ranks
P5 = [e(0), e(1), e(3)]                                 # <P, L>; every cubic through T contains it
LINES = {("M", k): (k - 1, 4, [P, V[k]]) for k in (1, 2, 3)}   # M_k = Pi_k n Pi_5 = <P, v_k>
LINES[("L", 0)] = (3, 4, [V[1], V[2], V[3]])                    # L = Pi_4 n Pi_5


def hilbert_quotient(gens, d):
    """dim (k[t0,t1,t2]/(gens))_d for homogeneous gens given as (poly, degree)."""
    rows = [vec(pmul({mm: 1}, g), d) for g, gd in gens if gd <= d for mm in monos(3, d - gd)]
    return len(monos(3, d)) - (rank(rows) if rows else 0)


def line_form(A, B):
    """The linear form on Pi_A (plane coordinates) cutting out Pi_A n Pi_B, a line."""
    ls, _ = normal_frame(B)
    forms = [restrict({tuple(int(i == j) for i in range(N)): c for j, c in enumerate(l) if c}, A) for l in ls]
    forms = [f for f in forms if f]
    rows = [vec(f, 1) for f in forms]
    assert rank(rows) == 1
    return forms[0]


def explicit_section(planes, m, shift=0):
    Sm, G = monos(N, m), {}
    for idx, v in enumerate(forms_on(planes, m)):
        w = WEIGHTS[(idx + shift) % len(WEIGHTS)] + idx//len(WEIGHTS)
        G = padd(G, {ex: c*w for ex, c in zip(Sm, integral(v)) if c})
    return G


def node_ranks(planes, m, shared, lines, shift=0):
    """Certify the singular points of D = X n V(G) on the planes and return
    (certified, mu, [rank ev, rank E], node counts on the lines)."""
    d = 2*m - 1
    G = explicit_section(planes, m, shift)
    assert all(restrict(G, A) == {} for A in planes)
    npts, mdeg = m*m + 3, m + 1
    blocks, certified, J = [], True, []
    for k, A in enumerate(planes):
        Fj, gj, minors = plane_data(G, A)
        J.append(minors)
        for pt in shared[k]:
            t = plane_coords(A, pt)
            assert all(evaluate(mi, t) == 0 for mi in minors), "shared point is not singular"
        phi = padd(padd(Fj[0], pscale(Fj[1], 2)), pscale(Fj[2], 3))
        gam = padd(padd(gj[0], pscale(gj[1], 2)), pscale(gj[2], 3))
        certified &= certify_plane(minors, mdeg, phi, npts, d)
        # (S/J_k)_{d-1} is also the space of functions on Sigma_k, so multiplication by a
        # linear form l from degree d-1 to d has kernel of dimension #(Sigma_k n {l = 0})
        certified &= len(quotient(minors, mdeg, d - 1)[1]) == npts
        red, _ = quotient(minors, mdeg, d)
        blocks.append([{ex: red(vec(pmul(restrict({ex: 1}, A), phi), d)) for ex in monos(N, 2*m - 3)},
                       {ex: red(vec(pmul(restrict({ex: 1}, A), gam), d)) for ex in monos(N, m)}])
    # each point is counted once for every plane through it
    copies = sum(len(s) for s in shared) - len({tuple(p) for s in shared for p in s})
    line_counts = {}
    for name, (i, j, known) in lines.items():
        ci = hilbert_quotient([(mi, mdeg) for mi in J[i]] + [(line_form(planes[i], planes[j]), 1)], d)
        cj = hilbert_quotient([(mi, mdeg) for mi in J[j]] + [(line_form(planes[j], planes[i]), 1)], d)
        assert ci == cj, "the two planes see different nodes on their common line"
        line_counts[name] = ci
        copies += ci - len(known)          # extra nodes on the line lie on exactly two planes
    mu = len(planes)*npts - copies
    cols, ranks = [], []
    for i, deg in enumerate((2*m - 3, m)):
        for ex in monos(N, deg):
            cols.append(sum((b[i][ex] for b in blocks), []))
        ranks.append(rank(cols))
    return certified, mu, ranks, line_counts


# ------------------------------------------------------------------ circuits
def circuits(cols, r):
    """Minimal supports of nonzero vectors a.col over the column types, with the
    primitive integral normalization of the value vector."""
    names = list(cols)
    found = {}
    for k in range(len(names)):
        for zeros in itertools.combinations(names, k):
            rows = [list(cols[z]) for z in zeros]
            if not rows:
                continue
            ns = nullspace(rows, r)
            if len(ns) != 1:
                continue
            a = ns[0]
            vals = {nm: sum(x*y for x, y in zip(cols[nm], a)) for nm in names}
            supp = frozenset(nm for nm in names if vals[nm] != 0)
            if supp.isdisjoint(zeros) and len(supp) + len(zeros) == len(names):
                den = 1
                for x in vals.values():
                    den = den*x.denominator//gcd(den, x.denominator)
                g = 0
                for x in vals.values():
                    g = gcd(g, abs(int(x*den)))
                s = Fraction(den, g)
                if next(x for x in a if x != 0) < 0:
                    s = -s
                found[supp] = ({nm: vals[nm]*s for nm in names}, tuple(x*s for x in a))
    supps = set(found)
    return {s: found[s] for s in supps if not any(t < s for t in supps)}


COLS4 = {"p1": (1, 0, 0, 0), "p2": (0, 1, 0, 0), "p3": (0, 0, 1, 0), "p4": (0, 0, 0, 1),
         "P": (1, 1, 1, 0), "v1": (1, 0, 0, 1), "v2": (0, 1, 0, 1), "v3": (0, 0, 1, 1)}
COLS5 = {"p1": (1, 0, 0, 0, 0), "p2": (0, 1, 0, 0, 0), "p3": (0, 0, 1, 0, 0), "p4": (0, 0, 0, 1, 0),
         "p5": (0, 0, 0, 0, 1), "P": (1, 1, 1, 0, -1),
         "v1": (1, 0, 0, 1, -1), "v2": (0, 1, 0, 1, -1), "v3": (0, 0, 1, 1, -1),
         "M1": (1, 0, 0, 0, -1), "M2": (0, 1, 0, 0, -1), "M3": (0, 0, 1, 0, -1), "L": (0, 0, 0, 1, -1)}


def mult4(m):
    return {"p1": m*m + 1, "p2": m*m + 1, "p3": m*m + 1, "p4": m*m, "P": 1, "v1": 1, "v2": 1, "v3": 1}


def mult5(m):
    return {"p1": m*m - m + 2, "p2": m*m - m + 2, "p3": m*m - m + 2, "p4": m*m - m + 2,
            "p5": (m - 2)**2, "P": 1, "v1": 1, "v2": 1, "v3": 1,
            "M1": m - 1, "M2": m - 1, "M3": m - 1, "L": m - 2}


def hessian_dets(planes, m, shift):
    """det of the Hessian of G - c_x F on T_x X / x at P, v_1, v_2, v_3 (exact)."""
    x = sp.symbols("x0:6")
    ex_ = lambda p: sp.Add(*[c*sp.prod([x[i]**k for i, k in enumerate(e_)]) for e_, c in p.items()])
    Fe, Ge = ex_(F), ex_(explicit_section(planes, m, shift))
    out = []
    for pt in (P, V[1], V[2], V[3]):
        sub = dict(zip(x, pt))
        gF = sp.Matrix([sp.diff(Fe, v).subs(sub) for v in x])
        gG = sp.Matrix([sp.diff(Ge, v).subs(sub) for v in x])
        i = next(j for j in range(N) if gF[j] != 0)
        c = gG[i]/gF[i]
        assert gG == c*gF
        Hm = (sp.hessian(Ge, x) - c*sp.hessian(Fe, x)).subs(sub)
        cols = []
        for vv in sp.Matrix([list(gF)]).nullspace():
            if sp.Matrix.hstack(sp.Matrix(pt), *cols, vv).rank() == len(cols) + 2:
                cols.append(vv)
        W = sp.Matrix.hstack(*cols)
        out.append((W.T*Hm*W).det())
    return out


def main(extended=False):
    span_rank = lambda vs: rank([list(v) for v in vs])
    # ------------------------------------------------- 0. configuration and X
    pair_ok = all(span_rank(PLANES[i] + PLANES[j]) == 5 for i, j in itertools.combinations(range(3), 2))
    in_H = all(v[5] == 0 for k in range(3) for v in PLANES[k])
    meets = all(span_rank(PLANES[k - 1] + PLANES[3]) == 5 and plane_coords(PLANES[k - 1], V[k]) is not None
                and plane_coords(PLANES[3], V[k]) is not None for k in (1, 2, 3))
    pts = [P, V[1], V[2], V[3]]
    distinct = all(span_rank([a, b]) == 2 for a, b in itertools.combinations(pts, 2))
    ok("Pi_1, Pi_2, Pi_3 lie in H and meet pairwise only in P; Pi_4 meets Pi_k only in v_k; "
       "P, v_1, v_2, v_3 distinct; P not on Pi_4; F vanishes on all four planes",
       pair_ok and in_H and meets and distinct and plane_coords(PLANES[3], P) is None
       and all(restrict(F, A) == {} for A in PLANES))
    lines5 = all(span_rank(PLANES[k - 1] + P5) == 4 and span_rank([P, V[k]] + P5) == 3 for k in (1, 2, 3)) \
        and span_rank(PLANES[3] + P5) == 4 and span_rank([V[1], V[2]] + P5) == 3
    ok("Pi_5 = <P, L> = <e0, e1, e3> meets Pi_k in the line M_k = <P, v_k> (k = 1, 2, 3) and Pi_4 in L",
       lines5)

    lines = [[A[1][1:5], A[2][1:5]] for A in PLANES[:3]]       # tangent lines at P in P(H/P)
    skew = all(span_rank(lines[i] + lines[j]) == 4 for i, j in itertools.combinations(range(3), 2))
    quad_basis = list(itertools.combinations_with_replacement(range(4), 2))
    t1, t2 = sp.symbols("t1 t2")
    rows = []
    for (a, b) in lines:
        pt = [t1*a[i] + t2*b[i] for i in range(4)]
        polys = [sp.Poly(sp.expand(pt[i]*pt[j]), t1, t2) for i, j in quad_basis]
        for mono in [(2, 0), (1, 1), (0, 2)]:
            rows.append([pp.coeff_monomial(t1**mono[0]*t2**mono[1]) for pp in polys])
    quadrics = nullspace(rows, len(quad_basis))
    x = sp.symbols("x0:6")
    Fexpr = sp.Add(*[c*sp.prod([x[i]**k for i, k in enumerate(ex)]) for ex, c in F.items()])
    Y = sp.expand(Fexpr.subs(x[5], 0))
    cone = Y.coeff(x[0], 1)                                     # Hessian of F at P on H
    qvec = [{(0, 3): 1, (1, 2): -1}.get(ij, 0) for ij in quad_basis]       # x1x4 - x2x3
    prop = rank([list(quadrics[0]), qvec]) == 1
    ok("the tangent lines of Pi_1, Pi_2, Pi_3 at P are pairwise skew and lie on a unique quadric, the smooth "
       "tangent cone q = x1x4 - x2x3 of X n H at P; the tangent line L of Pi_5 meets all three",
       skew and len(quadrics) == 1 and sp.expand(cone - (x[1]*x[4] - x[2]*x[3])) == 0
       and sp.hessian(cone, x[1:5]).rank() == 4 and prop
       and Y.coeff(x[0], 2) == 0 and Fexpr.coeff(x[0], 3) == 0
       and all(span_rank(lines[k] + [[1, 0, 0, 0], [0, 0, 1, 0]]) == 3 for k in range(3)))

    # X n H n V(q) is the cone over the (3,3)-curve q = c = 0 in P(H/P); with
    # (x1, x2, x3, x4) = (u s, u t, v s, v t) on q it splits into six lines
    u_, v_, s_, t_ = sp.symbols("u v s t")
    cq = sp.factor(sp.expand(Y.subs(x[0], 0).subs({x[1]: u_*s_, x[2]: u_*t_, x[3]: v_*s_, x[4]: v_*t_})))
    ok("X n H n V(q) is six planes through P: u = 0, v = 0, u = v give Pi_1, Pi_2, Pi_3; t = 0 gives Pi_5; "
       "s^2 - st - t^2 = 0 gives two planes conjugate over Q(sqrt 5), not used",
       sp.expand(cq - 2*t_*u_*v_*(u_ - v_)*(s_**2 - s_*t_ - t_**2)) == 0)

    r7, n7 = jacobian_rank7()
    # H^0(N_{Pi/X}) = ker(H^0(O(1))^3 -> H^0(O(3))), (l_j) -> sum l_j F_j, for the normal derivatives F_j
    rigid = True
    for A in PLANES + [P5]:
        _, ws = normal_frame(A)
        Fj = [restrict(directional(F, w), A) for w in ws]
        rigid &= rank([vec(pmul({mm: 1}, Fj[j]), 3) for j in range(3) for mm in monos(3, 1)]) == 9
    ok(f"X = V(F) is smooth: the degree-7 Macaulay matrix of the partials has rank {r7} = dim S_7 mod 32003; "
       f"the five planes are rigid, H^0(N_Pi/X) = 0 (no linear syzygy among the normal derivatives)",
       r7 == n7 == 792 and rigid)

    # ------------------------------------------------- 1. O_T, h^1(I_T(3)) = 0 and base loci
    good = True
    for d in (2, 3):
        conds = ot_conditions(d)
        good &= rank(conds) == 7
        img = image_of_S(d)
        good &= all(sum(a*b for a, b in zip(c, row)) == 0 for c in conds for row in img)
        good &= rank(img) == 4*comb(d + 2, 2) - 7
    ok("seven conditions (2 agreements + 2 first-order at P, 3 agreements at v_k) are independent in "
       "degrees 2, 3; the image of S_d satisfies them and has dimension 4 C(d+2,2) - 7; so h^1(I_T(3)) = 0",
       good and len(forms_on(PLANES, 3)) == 56 - 33)
    good = True
    for dd in (2, 3, 4):
        rows = []
        for (a, b) in lines:
            pt = [t1*a[i] + t2*b[i] for i in range(4)]
            polys = [sp.Poly(sp.expand(sp.prod([pt[i]**mm[i] for i in range(4)])), t1, t2) for mm in monos(4, dd)]
            for jj in range(dd + 1):
                rows.append([pp.coeff_monomial(t1**jj*t2**(dd - jj)) for pp in polys])
        good &= rank(rows) == 3*(dd + 1)
    ok("the three tangent lines impose 3(e+1) conditions on forms of degree e = 2, 3, 4 on P^3", good)

    hyps = [integral(nullspace([list(v) for v in PLANES[k] + PLANES[3]], N)[0]) for k in range(3)]
    base = hyps + [e(5)]
    I3, I3b = forms_on(PLANES, 3), forms_on(PLANES + [P5], 3)
    ok("every cubic through T vanishes on Pi_5 (dim H^0(I_T(3)) = dim H^0(I_(T+Pi_5)(3)) = 23), and "
       "H n <Pi_1,Pi_4> n <Pi_2,Pi_4> n <Pi_3,Pi_4> = Pi_5 (the input of the base-locus argument of Lemma 2)",
       len(I3) == len(I3b) == 23 and rank(base) == 3
       and all(sum(h[i]*v[i] for i in range(N)) == 0 for h in base for v in P5))

    # ------------------------------------------------- 2. nodes and ranks
    shared4 = {0: [P, V[1]], 1: [P, V[2]], 2: [P, V[3]], 3: [V[1], V[2], V[3]]}
    shared4 = [shared4[k] for k in range(4)]
    runs = [(4, 71, 67, 67)] + ([(5, 107, 103, 103)] if extended else [])
    for m, mu_e, rev_e, rE_e in runs:
        cert, mu, (r_ev, r_E), _ = node_ranks(PLANES, m, shared4, {})
        ok(f"m = {m}, four planes: each Sigma_k is {m*m + 3} reduced points, mu = {mu} = 4m^2+7, "
           f"rank ev = rank E = {r_ev}: evaluation relations {mu - r_ev}, Theorem-2 value mu - rank E = {mu - r_E}",
           cert and (mu, r_ev, r_E) == (mu_e, rev_e, rE_e) and mu - r_ev == mu - r_E == 4)
    shared5 = shared4 + [[P, V[1], V[2], V[3]]]
    cert, mu, (r_ev, r_E), counts = node_ranks(PLANES + [P5], 3, shared5, LINES, shift=1)
    ok(f"m = 3, five planes T + Pi_5: each Sigma_k is 12 reduced points, each of M_1, M_2, M_3, L carries "
       f"m+1 = 4 of them, mu = {mu}, rank ev = {r_ev}, rank E = {r_E}: evaluation relations {mu - r_ev}, "
       f"link rank (Theorem 2) {mu - r_E}",
       cert and set(counts.values()) == {4} and (mu, r_ev, r_E) == (44, 33, 39))
    dets = {s: hessian_dets(PLANES + [P5], 3, s) for s in (0, 1)}
    ok(f"m = 3, Hessian determinants on T_x X / x at P, v_1, v_2, v_3: {dets[1]} for the shifted section; "
       f"{dets[0]} for the unshifted one, which is therefore not nodal at v_1",
       all(d != 0 for d in dets[1]) and dets[0][1] == 0 and all(dets[0][i] != 0 for i in (0, 2, 3)))

    # ------------------------------------------------- 3. circuits
    c4 = circuits(COLS4, 4)
    big4 = sorted((a, vals) for s, (vals, a) in c4.items() if max(abs(v) for v in vals.values()) >= 3)
    ok(f"four planes: {len(c4)} circuits up to sign; max |entry| 3, attained by exactly {len(big4)}: "
       f"n(Pi_1)+n(Pi_2)+n(Pi_3)-n(Pi_4) (entry 3 at P) and 2n(Pi_k)-n(Pi_i)-n(Pi_j)+n(Pi_4) (entry 3 at v_k)",
       len(c4) == 23 and len(big4) == 4
       and {frozenset([a, tuple(-t for t in a)]) for a, _ in big4}
       == {frozenset([a, tuple(-t for t in a)]) for a in [(1, 1, 1, -1), (2, -1, -1, 1), (-1, 2, -1, 1), (-1, -1, 2, 1)]}
       and all(max(abs(v) for v in vals.values()) == 3 for _, vals in big4))
    good = True
    for m in range(4, 31):
        mu4 = mult4(m)
        good &= sum(mu4.values()) == 4*m*m + 7
        for a, vals in big4:
            nrm = sum(mu4[nm]*vals[nm]**2 for nm in vals)
            good &= nrm == (4*m*m + 12 if a in ((1, 1, 1, -1), (-1, -1, -1, 1)) else 7*m*m + 15)
            good &= all(v == int(v) for v in vals.values()) and 1 in {abs(v) for v in vals.values()}
    ok("their norms are |n|^2 = 4m^2+12 and 7m^2+15, all primitive (m = 4..30)", good)
    c5 = circuits(COLS5, 5)
    big5 = [(a, vals) for s, (vals, a) in c5.items() if max(abs(v) for v in vals.values()) >= 3]
    mu5 = mult5(3)
    pm = lambda a: frozenset([tuple(a), tuple(-t for t in a)])
    want = {pm((1, 1, 1, -1, 0)): ("P", 48), pm((2, -1, -1, 1, 0)): ("v1", 78), pm((-1, 2, -1, 1, 0)): ("v2", 78),
            pm((-1, -1, 2, 1, 0)): ("v3", 78), pm((1, 1, 1, 2, 3)): ("p5", 90)}
    good = len(c5) == 52 and len(big5) == 5 and {pm(a) for a, _ in big5} == set(want) and sum(mu5.values()) == 44
    for a, vals in big5:
        where, nrm = want[pm(a)]
        good &= [nm for nm in vals if abs(vals[nm]) == 3] == [where]
        good &= sum(mu5[nm]*vals[nm]**2 for nm in mu5) == nrm
        good &= all(v == int(v) for v in vals.values()) and 1 in {abs(v) for v in vals.values()}
    u_vals = next(vals for a, vals in big5 if pm(a) == pm((1, 1, 1, 2, 3)))
    good &= all(abs(u_vals[f"M{k}"]) == 2 for k in (1, 2, 3)) and abs(u_vals["L"]) == 1
    ok("five planes (m = 3): 52 circuits up to sign; exactly 5 have an entry 3, at P (|n|^2 = 48), at v_k "
       "(coefficients (2,-1,-1,1,0) and permutations, |n|^2 = 78) and at the private node of Pi_5 "
       "(coefficients (1,1,1,2,3), entries 2 on the M_k, |n|^2 = 90); all primitive", good)

    # ------------------------------------------------- 4. Theorem 1 of nodal-link-norms and the lattice
    # Pi_i^2 = 3; Pi_i.Pi_j = 1 if they meet in a point, -1 if in a line.  On B_s the
    # curves C_k = Pi_k n D' have C_k^2 = -m^2, C_k.C_5 = m (k <= 4), all other C_i.C_j = 0.
    good = True
    for m in range(3, 31):
        for a in itertools.product(range(-2, 3), repeat=5):
            if m > 3 and a[4] != 0:
                continue
            s4 = sum(a[i]*a[j] for i, j in itertools.combinations(range(4), 2))
            x5 = sum(a[k]*a[4] for k in range(4))
            sq = sum(t*t for t in a)
            if m >= 4 and a[4] == 0:
                mm4 = mult4(m)
                v2 = 3*sq + 2*s4
                rhs = sum(mm4[nm]*sum(c*t for c, t in zip(COLS4[nm], a[:4]))**2 for nm in mm4)
                good &= v2 + m*m*sq == rhs
            if m > 3:
                continue
            mm5 = mult5(m)
            v2 = 3*sq + 2*s4 - 2*x5
            QL = -m*m*sq + 2*m*x5
            rhs = sum(mm5[nm]*sum(c*t for c, t in zip(COLS5[nm], a))**2 for nm in mm5)
            good &= v2 - QL == rhs
    ok("norm identity reproduces the one-ruling entries with the node counts of Proposition 5 (four planes, "
       "m = 4..30) and of Proposition 8 (five planes, m = 3, opposite signs along M_k and L)", good)
    Gram4 = sp.Matrix(5, 5, lambda i, j: 3 if i == j else 1)                 # h^2, Pi_1..Pi_4
    Gram5 = sp.Matrix(6, 6, lambda i, j: 3 if i == j else (-1 if 5 in (i, j) and 0 not in (i, j) else 1))
    q5 = lambda u: ((u.T*Gram5*u)[0], (Gram5*u)[0])
    classes = {"v": [0, 1, 1, 1, -1, 0], "w": [0, 2, -1, -1, 1, 0], "u": [0, 1, 1, 1, 2, 3]}
    nums = {k: q5(sp.Matrix(c)) for k, c in classes.items()}
    disc = {k: 3*a - b*b for k, (a, b) in nums.items()}
    ok(f"Gram of <h^2, Pi_1..Pi_4> = 2I+J has det {Gram4.det()}, with Pi_5 det {Gram5.det()}; "
       f"v = Pi_1+Pi_2+Pi_3-Pi_4, w = 2Pi_1-Pi_2-Pi_3+Pi_4, u = Pi_1+Pi_2+Pi_3+2Pi_4+3Pi_5 have "
       f"(square, degree, d) = {[(nums[k][0], nums[k][1], disc[k]) for k in 'vwu']}",
       Gram4.det() == 112 and Gram5.det() == 128 and [nums[k] for k in "vwu"] == [(12, 2), (15, 1), (36, 8)]
       and [disc[k] for k in "vwu"] == [32, 44, 44])

    print("all checks passed")


if __name__ == "__main__":
    main(extended="--extended" in sys.argv[1:])
