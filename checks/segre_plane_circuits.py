"""Exact checks for research/segre-plane-circuits.md.

Setting.  X is the Fermat cubic fourfold sum x_i^3 = 0 in P^5 over Q.  For a
perfect matching s of {0,...,5} let Pi_s = {x_a + x_b = 0 for ab in s}.  The
fifteen planes Pi_s lie in the hyperplane H0 = {sum x_i = 0}, and X n H0 is the
Segre cubic.  Its ten nodes are the points with coordinates +-1, three of each
sign ("hexagon points").  With S = {0,1,2}, the configuration T consists of the
six planes whose matching has exactly one edge inside S, except the three
matchings {01,25,34}, {02,14,35}, {03,12,45}.  Under "meet in a line" the six
planes form a hexagon.  m = 4 and G is an explicit integral form vanishing on T.

Part A (exact linear algebra and integer combinatorics):
  * incidences of the fifteen planes: two planes meet in a line iff their
    matchings share an edge, otherwise in one hexagon point; three planes
    pairwise meeting in lines share an edge and meet in one "Eckardt point"
    e_a - e_b, which lies on exactly three of the planes; H_ab n X n H0 is the
    union of the three planes containing ab (polynomial identity);
  * at each hexagon point the six planes through it split into two classes of
    three (meeting pairwise only at the point), and planes of different classes
    meet in a line through it.  On the smooth tangent cone of a node these are
    the two rulings;
  * for every point of (X n H0) minus T, classified by the set of planes through
    it, there is a set E of at most 4 edges such that every plane of T lies in
    some H_ab, ab in E, and the point lies on no such H_ab.  Hence the forms
    prod_{ab in E}(x_a + x_b) * (linear)^{4-|E|} and (sum x_i) * (linear)^3 show
    that the base locus of |I_T(4)| on X is T (used for Bertini off T).

Part B (exact over Q): for each plane of T the script computes the Artinian
algebra A_k of the degeneracy scheme Sigma_k (singular points of D = X n V(G)
on Pi_k) in the chart x0 = 1, checks that the three minors have no common
factor and dim A_k = m^2 + 3 = 19 (so the scheme is finite and lies in the
chart), and that the bordered Hessian of g - c f is invertible over A_k, so
Sigma_k consists of 19 reduced nodes.  It counts the nodes shared by two and
three planes, checks that all hexagon points on T are nodes, gets mu = 81 by
inclusion-exclusion, and computes

    rank ev(S_5) = 75,  rank (ev(S_5) + c.ev(S_4)) = 75,

so the evaluation relations have dimension delta_B = 6 = number of planes, and
Theorem 2 of cubic-link-defect.md gives the same link rank.

Part C (exact over Q): the link vector of sum a_i Pi_i has entry a_i at a node
lying only on Pi_i, a_i - a_j at the non-hexagon nodes of the line Pi_i n Pi_j,
and sum_{i in A} a_i - sum_{j in B} a_j at a hexagon node with ruling classes
A, B.  With the multiplicities from Part B the script lists all circuits
(minimal supports) of the span of the six plane vectors: 184 up to sign, 36 of
them with an entry 3, none larger.  It prints the circuit of
Pi_0 + Pi_1 + Pi_3 + 2 Pi_5 + Pi_9 + Pi_12 (plane indices in lexicographic order
of the matchings), with |n|^2 = 115 and support 68, and checks Theorem 1 of
nodal-link-norms.md on all 184 circuits.  It also checks the signed-graph lemma
of the note on every circuit, and Proposition 3 (in degree three every cubic
through T contains the three remaining planes of the 3 x 3 grid).

The geometric inputs (Bertini, reduced zero => node, openness in G, the
inequality delta <= delta_B, Theorem 2 of cubic-link-defect.md, the ruling
description of link entries) are not machine-checked.

Run from the repository root:

    python3 -B checks/segre_plane_circuits.py               # one to two minutes
    python3 -B checks/segre_plane_circuits.py --extended    # adds m = 5 exactly (~10 min)
    python3 -B checks/segre_plane_circuits.py --high        # adds m = 6, 7 mod p (~20 min)
    python3 -B checks/segre_plane_circuits.py --four        # adds T7 at m = 6 mod p (~15 min)

Expected output: ten lines beginning with "ok", two more with each of
--extended and --high, four more with --four, then "all checks passed".

Part D (--four): the seven planes T7 = [0, 1, 3, 5, 7, 9, 14] at m = 6.  The
base-locus test needs hitting sets of size 6.  Pi_4 meets T7 in six lines, so in
every degree <= 5 each form through T7 vanishes on Pi_4 (the code checks degree
5); m = 6 is the least degree where T7 is a valid configuration.  Nodes and ranks are certified as in Part B (mod p), and the circuits
of the plane span are listed as in Part C: 347 circuits, four of them with an
entry 4, none larger.

For m = 6, 7 the bordered Hessians and the evaluation rank are computed modulo
the prime 1000003 (a nonzero determinant mod p is nonzero over Q; the rank mod p
of a subset of the columns is a lower bound for the rank over Q), while the
node algebras, their dimensions and the shared-node counts stay exact over Q.
"""
import itertools
import os
import sys
from fractions import Fraction
from functools import reduce
from math import gcd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cubic_link_defect as cld  # noqa: E402
import equinodal_obstruction as eo  # noqa: E402
import sympy as sp  # noqa: E402
from sympy import QQ  # noqa: E402
from sympy.polys.matrices import DomainMatrix  # noqa: E402

ok = cld.ok
N = 6
XS, FS = eo.XS, eo.FS


def all_matchings():
    out = []

    def rec(rem, cur):
        if not rem:
            out.append(tuple(sorted(cur)))
            return
        a = rem[0]
        for b in rem[1:]:
            rec([x for x in rem if x not in (a, b)], cur + [(a, b)])
    rec(list(range(N)), [])
    return sorted(out)


MATCHINGS = all_matchings()
del cld.MATCH[:]
cld.MATCH.extend(MATCHINGS)               # plane index k <-> MATCHINGS[k]
T6 = [0, 1, 3, 5, 9, 12]
EDGES = list(itertools.combinations(range(N), 2))
HEXPTS = [tuple(1 if i in S else -1 for i in range(N))
          for S in itertools.combinations(range(N), 3) if 0 in S]


def plane_eqs(k):
    return [[1 if i in e else 0 for i in range(N)] for e in MATCHINGS[k]]


def on_plane(k, p):
    return all(p[a] + p[b] == 0 for a, b in MATCHINGS[k])


def meet_dim(k, l):
    """projective dimension of Pi_k n Pi_l"""
    return N - 1 - cld.rank(plane_eqs(k) + plane_eqs(l))


def classes_at(p):
    """the two classes of planes through the hexagon point p (pairwise meeting only at p)"""
    cls = []
    for k in [q for q in range(15) if on_plane(q, p)]:
        for c in cls:
            if all(meet_dim(k, l) == 0 for l in c):
                c.append(k)
                break
        else:
            cls.append([k])
    return cls


def forced(p, T):
    """two planes of T through p in one class meet only at p, so D is singular there"""
    return any(sum(1 for q in c if q in T) >= 2 for c in classes_at(p))


def base_locus(T, m):
    """point types of (X n H0) - T and, for each, the least number of edges of a hitting set
    for T avoiding it; returns (number of types, worst size or None)"""
    ks = range(15)
    rest = [k for k in ks if k not in T]
    types = [frozenset()]
    types += [frozenset([k]) for k in rest]
    types += [frozenset([k, l]) for k, l in itertools.combinations(rest, 2) if meet_dim(k, l) == 1]
    for a, b in EDGES:
        P = frozenset(k for k in ks if (a, b) in MATCHINGS[k])
        if not P & set(T):
            types.append(P)
    for p in HEXPTS:
        P = frozenset(k for k in ks if on_plane(k, p))
        if not P & set(T):
            types.append(P)
    worst = 0
    for P in types:
        forbidden = set(e for k in P for e in MATCHINGS[k])
        allowed = [e for e in EDGES if e not in forbidden]
        best = None
        for r in range(m + 1):
            for E in itertools.combinations(allowed, r):
                if all(any(e in MATCHINGS[k] for e in E) for k in T):
                    best = r
                    break
            if best is not None:
                break
        if best is None:
            return len(types), None
        worst = max(worst, best)
    return len(types), worst


# ------------------------------------------------------------------ Part A
def part_A(m=4):
    ks = range(15)
    good = all(cld.restrict(cld.F, k) == {} for k in ks)
    # each plane lies in H0: its three defining forms sum to sum x_i
    good &= all(sorted(i for e in MATCHINGS[k] for i in e) == list(range(N)) for k in ks)
    shared = {(k, l): len(set(MATCHINGS[k]) & set(MATCHINGS[l])) for k in ks for l in ks if k != l}
    good &= all((shared[k, l] == 1 and meet_dim(k, l) == 1) or (shared[k, l] == 0 and meet_dim(k, l) == 0)
                for (k, l) in shared)
    # a point intersection is a hexagon point
    for (k, l), s in shared.items():
        if s == 0:
            pts = [p for p in HEXPTS if on_plane(k, p) and on_plane(l, p)]
            good &= len(pts) == 1
    # triples pairwise meeting in lines share an edge, meet in e_a - e_b only
    for k, l, j in itertools.combinations(ks, 3):
        if shared[k, l] and shared[k, j] and shared[l, j]:
            common = set(MATCHINGS[k]) & set(MATCHINGS[l]) & set(MATCHINGS[j])
            good &= len(common) == 1
            (a, b), = common
            e = [0]*N
            e[a], e[b] = 1, -1
            good &= N - 1 - cld.rank(plane_eqs(k) + plane_eqs(l) + plane_eqs(j)) == 0
            good &= sorted(q for q in ks if on_plane(q, e)) == sorted([k, l, j])
    # H_ab n X n H0 = three planes: x_b = -x_a, x_f = -(x_c+x_d+x_e)
    for a, b in EDGES:
        c, d, e, f = [i for i in range(N) if i not in (a, b)]
        sub = {XS[b]: -XS[a], XS[f]: -(XS[c] + XS[d] + XS[e])}
        good &= sp.expand(FS.subs(sub) + 3*(XS[c] + XS[d])*(XS[c] + XS[e])*(XS[d] + XS[e])) == 0
    ok("the 15 planes lie on X n H0; incidences, Eckardt triples and H_ab n X n H0 = 3 planes", good)

    # rulings at hexagon points
    good = True
    ruling = {}
    for p in HEXPTS:
        th = [k for k in ks if on_plane(k, p)]
        good &= len(th) == 6
        cls = []
        for k in th:
            for c in cls:
                if all(meet_dim(k, l) == 0 for l in c):
                    c.append(k)
                    break
            else:
                cls.append([k])
        good &= len(cls) == 2 and all(len(c) == 3 for c in cls)
        good &= all(meet_dim(k, l) == 1 for k in cls[0] for l in cls[1])
        ruling[p] = cls
    ok("at each of the 10 hexagon points the 6 planes form two classes of 3 "
       "(pairwise meeting only there); planes of different classes meet in a line", good)

    # base locus of |I_T(m)|: point types of (X n H0) - T and hitting sets
    ntypes, worst = base_locus(T6, m)
    ok(f"base locus of |I_T({m})| on X is T: {ntypes} point types of (X n H0) - T, "
       f"hitting sets of size <= {worst} avoid each", worst is not None and worst <= m)
    return ruling


# ------------------------------------------------------------------ Part B
def weights(n, seed=1):
    """deterministic integer weights in [-20, 20] (linear congruential generator)"""
    x, out = 12345 + 7919*seed, []
    for _ in range(n):
        x = (1103515245*x + 12345) % 2**31
        out.append((x >> 8) % 41 - 20)
    return out


def explicit_section(T, m, seed=1):
    ns = cld.forms_on(T, m)
    Sm = cld.monos(N, m)
    G = {}
    for v, w in zip(ns, weights(len(ns), seed)):
        L = 1
        for c in v:
            L = L*c.denominator//gcd(L, c.denominator)
        G = cld.padd(G, {e: int(c*L)*w for e, c in zip(Sm, v) if c != 0})
    return len(ns), G


def part_B(T, m):
    dimI, G = explicit_section(T, m)
    assert all(cld.restrict(G, k) == {} for k in T)
    Gs = eo.poly6(G)
    algs, good = {}, True
    for k in T:
        _, _, minors = cld.plane_data(G, k)
        t = sp.symbols("u0:3")
        hom = [sp.Add(*[c*t[0]**e[0]*t[1]**e[1]*t[2]**e[2] for e, c in mi.items()]) for mi in minors]
        g = sp.gcd(sp.gcd(hom[0], hom[1]), hom[2])
        good &= sp.Poly(g, *t).total_degree() == 0
        A = eo.ChartAlgebra([eo.to_sym(mi) for mi in minors])
        good &= A.dim == m*m + 3
        sub = dict(zip(XS, eo.plane_point(k)))
        at = (lambda A, sub: (lambda expr: A.vec(sp.expand(expr.subs(sub)))))(A, sub)
        c_expr = sp.expand(sp.diff(Gs, XS[0]).subs(sub))/3
        good &= all(all(a == 0 for a in at(sp.diff(Gs, XS[i]) - c_expr*sp.diff(FS, XS[i])))
                    for i in range(N))
        mu = A.dim
        ent = [[None]*6 for _ in range(6)]
        for i in range(1, 6):
            for j in range(1, 6):
                ent[i-1][j-1] = A.mulmat(at(sp.diff(Gs, XS[i], XS[j]) - c_expr*sp.diff(FS, XS[i], XS[j])))
            ent[i-1][5] = ent[5][i-1] = A.mulmat(at(-sp.diff(FS, XS[i])))
        ent[5][5] = DomainMatrix.zeros((mu, mu), QQ)
        rows = [[None]*(6*mu) for _ in range(6*mu)]
        for I in range(6):
            for J in range(6):
                Lst = ent[I][J].to_list()
                for a in range(mu):
                    for b in range(mu):
                        rows[I*mu + a][J*mu + b] = Lst[a][b]
        good &= DomainMatrix(rows, (6*mu, 6*mu), QQ).rank() == 6*mu
        algs[k] = (A, at, c_expr, minors)

    def count(k, others):
        A, at, _, _ = algs[k]
        if not others:
            return A.dim
        cols = []
        for l in others:
            for (a, b) in cld.MATCH[l]:
                Mu = A.mulmat(at(XS[a] + XS[b])).to_list()
                cols += [[Mu[i][j] for i in range(A.dim)] for j in range(A.dim)]
        return A.dim - DomainMatrix([[c[i] for c in cols] for i in range(A.dim)],
                                    (A.dim, len(cols)), QQ).rank()
    inter = {}
    mu = 0
    for r in range(1, len(T) + 1):
        for J in itertools.combinations(T, r):
            inter[J] = count(J[0], list(J[1:]))
            mu += (-1)**(r + 1)*inter[J]
    # forced hexagon points on T are zeros of the minors; the others are not
    hexnodes = []
    for p in HEXPTS:
        th = [k for k in T if on_plane(k, p)]
        if not th:
            continue
        f = forced(p, T)
        for k in th:
            tp = [p[a] for (a, b) in cld.MATCH[k]]
            zero = all(sum(c*tp[0]**e[0]*tp[1]**e[1]*tp[2]**e[2] for e, c in mi.items()) == 0
                       for mi in algs[k][3])
            good &= zero == f
        if f:
            hexnodes.append((p, th))

    def evrank(terms):
        blocks = []
        for k in T:
            A, at, c_expr, _ = algs[k]
            cmul = A.mulmat(A.vec(c_expr))
            blk = []
            for deg, kind in terms:
                for e in cld.monos(N, deg):
                    v = at(sp.Mul(*[XS[i]**e[i] for i in range(N)]))
                    if kind == "c":
                        v = (cmul*DomainMatrix([[a] for a in v], (A.dim, 1), QQ)).to_list_flat()
                    blk.append(v)
            blocks.append(blk)
        ncol = len(blocks[0])
        Mx = [[blk[j][i] for j in range(ncol)] for blk in blocks for i in range(len(blk[0]))]
        return DomainMatrix(Mx, (len(Mx), ncol), QQ).rank()
    # shared nodes: m + 1 on a line, the hexagon point for a point pair, hexagon nodes only for triples
    for J, c in inter.items():
        if len(J) == 2:
            good &= c == (m + 1 if meet_dim(*J) == 1 else 1)
        elif len(J) >= 3:
            good &= c == sum(1 for p, th in hexnodes if all(q in th for q in J))
    r_ev = evrank([(2*m - 3, "e")])
    r_E = evrank([(2*m - 3, "e"), (m, "c")])
    return dict(good=good, dimI=dimI, mu=mu, inter=inter, hexnodes=hexnodes, r_ev=r_ev, r_E=r_E)


# ------------------------------------------------------------------ Part B, reduction mod p
PRIME = 1000003


def modq(q):
    """reduce a rational number (SymPy QQ element) mod PRIME"""
    q = sp.Rational(QQ.to_sympy(q))
    num, den = int(q.p), int(q.q)
    assert den % PRIME, "denominator divisible by PRIME"
    return num*pow(den, PRIME - 2, PRIME) % PRIME


def rank_mod(rows):
    M = [r[:] for r in rows]
    r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], PRIME - 2, PRIME)
        M[r] = [x*inv % PRIME for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f*b) % PRIME for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r


def part_B_modp(T, m, extra_cols=60, seed=1):
    """As part_B, but the bordered Hessians and the evaluation rank are computed mod PRIME.
    A nonzero determinant mod p is nonzero over Q, and the rank mod p of a column
    subset is a lower bound for the rank over Q.  Algebras, dimensions, common
    factors and the shared-node counts are exact over Q."""
    dimI, G = explicit_section(T, m, seed)
    assert all(cld.restrict(G, k) == {} for k in T)
    Gs = eo.poly6(G)
    algs, good = {}, True
    for k in T:
        _, _, minors = cld.plane_data(G, k)
        t = sp.symbols("u0:3")
        hom = [sp.Add(*[c*t[0]**e[0]*t[1]**e[1]*t[2]**e[2] for e, c in mi.items()]) for mi in minors]
        g = sp.gcd(sp.gcd(hom[0], hom[1]), hom[2])
        good &= sp.Poly(g, *t).total_degree() == 0
        A = eo.ChartAlgebra([eo.to_sym(mi) for mi in minors])
        good &= A.dim == m*m + 3
        sub = dict(zip(XS, eo.plane_point(k)))
        at = (lambda A, sub: (lambda expr: A.vec(sp.expand(expr.subs(sub)))))(A, sub)
        c_expr = sp.expand(sp.diff(Gs, XS[0]).subs(sub))/3
        good &= all(all(a == 0 for a in at(sp.diff(Gs, XS[i]) - c_expr*sp.diff(FS, XS[i])))
                    for i in range(N))
        mu = A.dim
        ent = [[None]*6 for _ in range(6)]
        for i in range(1, 6):
            for j in range(1, 6):
                ent[i-1][j-1] = A.mulmat(at(sp.diff(Gs, XS[i], XS[j]) - c_expr*sp.diff(FS, XS[i], XS[j])))
            ent[i-1][5] = ent[5][i-1] = A.mulmat(at(-sp.diff(FS, XS[i])))
        ent[5][5] = DomainMatrix.zeros((mu, mu), QQ)
        rows = [[0]*(6*mu) for _ in range(6*mu)]
        for I in range(6):
            for J in range(6):
                Lst = ent[I][J].to_list()
                for a in range(mu):
                    for b in range(mu):
                        rows[I*mu + a][J*mu + b] = modq(Lst[a][b])
        good &= rank_mod(rows) == 6*mu
        M1 = [[modq(x) for x in r] for r in A.M1.to_list()]
        M2 = [[modq(x) for x in r] for r in A.M2.to_list()]
        Xm = []
        for i in range(N):
            ex = sp.expand(eo.plane_point(k)[i])
            c0 = int(ex.subs({eo.t1: 0, eo.t2: 0}))
            c1, c2 = int(sp.diff(ex, eo.t1)), int(sp.diff(ex, eo.t2))
            Xm.append([[(c0*int(a == b) + c1*M1[a][b] + c2*M2[a][b]) % PRIME for b in range(mu)]
                       for a in range(mu)])
        unitv = [modq(x) for x in A.vec(sp.Integer(1))]
        algs[k] = (A, at, c_expr, minors, Xm, unitv)

    def count(k, others):
        A, at = algs[k][0], algs[k][1]
        if not others:
            return A.dim
        cols = []
        for l in others:
            for (a, b) in cld.MATCH[l]:
                Mu = A.mulmat(at(XS[a] + XS[b])).to_list()
                cols += [[Mu[i][j] for i in range(A.dim)] for j in range(A.dim)]
        return A.dim - DomainMatrix([[c[i] for c in cols] for i in range(A.dim)],
                                    (A.dim, len(cols)), QQ).rank()
    inter, mu = {}, 0
    for r in range(1, len(T) + 1):
        for J in itertools.combinations(T, r):
            inter[J] = count(J[0], list(J[1:]))
            mu += (-1)**(r + 1)*inter[J]
    hexnodes = []
    for p in HEXPTS:
        th = [k for k in T if on_plane(k, p)]
        if not th:
            continue
        f = forced(p, T)
        for k in th:
            tp = [p[a] for (a, b) in cld.MATCH[k]]
            zero = all(sum(c*tp[0]**e[0]*tp[1]**e[1]*tp[2]**e[2] for e, c in mi.items()) == 0
                       for mi in algs[k][3])
            good &= zero == f
        if f:
            hexnodes.append((p, th))
    for J, c in inter.items():
        if len(J) == 2:
            good &= c == (m + 1 if meet_dim(*J) == 1 else 1)
        elif len(J) >= 3:
            good &= c == sum(1 for p, th in hexnodes if all(q in th for q in J))
    # evaluation of a fixed pseudo-random subset of the monomials of degree 2m - 3
    d = 2*m - 3
    allm = cld.monos(N, d)
    wts = weights(len(allm), seed=2)
    order = sorted(range(len(allm)), key=lambda i: (wts[i], i))
    cols = [allm[i] for i in order[:min(len(allm), mu + extra_cols)]]
    rows = []
    for k in T:
        Xm, unitv = algs[k][4], algs[k][5]
        size = len(unitv)
        vec = {(0,)*N: unitv}
        for dd in range(1, d + 1):
            for e in cld.monos(N, dd):
                i = next(j for j in range(N) if e[j])
                f = list(e)
                f[i] -= 1
                v, X = vec[tuple(f)], Xm[i]
                vec[e] = [sum(X[a][b]*v[b] for b in range(size)) % PRIME for a in range(size)]
        rows += [[vec[e][a] for e in cols] for a in range(size)]
    r_ev = rank_mod(rows)
    return dict(good=good, dimI=dimI, mu=mu, inter=inter, hexnodes=hexnodes, r_ev=r_ev, ncols=len(cols))


# ------------------------------------------------------------------ Part C
def int_kernel(rows, k):
    """basis of the rational kernel of rows (list of integer vectors of length k)"""
    return cld.nullspace(rows, k) if rows else [[Fraction(int(i == j)) for j in range(k)] for i in range(k)]


def circuits(forms, k):
    """all primitive integral vectors (up to sign) of minimal support in the image of
    a |-> (f(a))_f, as pairs (a, values)."""
    seen, res = set(), {}
    stack = [frozenset()]
    while stack:
        Z = stack.pop()
        K = int_kernel([forms[i] for i in Z], k)
        closure = frozenset(i for i, f in enumerate(forms)
                            if all(sum(x*y for x, y in zip(f, v)) == 0 for v in K))
        if closure in seen:
            continue
        seen.add(closure)
        if len(K) == 1:
            v = K[0]
            L = reduce(lambda a, b: a*b//gcd(a, b), [x.denominator for x in v], 1)
            a = [int(x*L) for x in v]
            vals = [sum(x*y for x, y in zip(f, a)) for f in forms]
            g = reduce(gcd, [abs(x) for x in vals if x])
            a, vals = [x//g for x in a], [x//g for x in vals]
            s = next(x for x in vals if x)
            if s < 0:
                a, vals = [-x for x in a], [-x for x in vals]
            res[tuple(vals)] = tuple(a)
            continue
        if len(K) == 0:
            continue
        for i in range(len(forms)):
            if i not in closure:
                stack.append(closure | {i})
    return res


def node_forms(T, m, ruling, B):
    """distinct node forms with multiplicities, from the incidences and the counts of Part B"""
    idx = {p: n for n, p in enumerate(T)}
    k = len(T)
    fm = {}

    def add(v, c):
        fm[tuple(v)] = fm.get(tuple(v), 0) + c
    hexnode_set = set()
    for p, th in B["hexnodes"]:
        A_, B_ = [[q for q in c if q in T] for c in ruling[p]]
        assert len(A_) >= 2 or len(B_) >= 2          # forced node
        v = [0]*k
        for q in A_:
            v[idx[q]] = 1
        for q in B_:
            v[idx[q]] = -1
        add(v, 1)
        hexnode_set.add(p)
    for q, r in itertools.combinations(T, 2):
        if meet_dim(q, r) == 1:
            nh = sum(1 for p in hexnode_set if on_plane(q, p) and on_plane(r, p))
            v = [0]*k
            v[idx[q]], v[idx[r]] = 1, -1
            add(v, B["inter"][(q, r)] - nh)
    for q in T:
        on = sum(1 for p in hexnode_set if on_plane(q, p))
        on += sum(B["inter"][tuple(sorted((q, r), key=T.index))] -
                  sum(1 for p in hexnode_set if on_plane(q, p) and on_plane(r, p))
                  for r in T if r != q and meet_dim(q, r) == 1)
        v = [0]*k
        v[idx[q]] = 1
        add(v, m*m + 3 - on)
    return fm


def gram(T, a, m):
    """v^2, v.h^2 and Q_L(y, y) for y = sum a_i Pi_i"""
    v2 = 0
    QL = 0
    for i, p in enumerate(T):
        for j, q in enumerate(T):
            if i == j:
                v2 += 3*a[i]*a[j]
                QL += -m*m*a[i]*a[j]
            elif meet_dim(p, q) == 1:
                v2 += -a[i]*a[j]
                QL += m*a[i]*a[j]
            else:
                v2 += a[i]*a[j]
    return v2, sum(a), QL


def signed_graph_ok(T, forms, mult, a, vals):
    """the lemma: if every vanishing form has at most two terms from the support P,
    then |a_i| = 1 on P and |n_x| <= number of P-terms at x."""
    P = [i for i in range(len(T)) if a[i]]
    vanish = [f for f, v in zip(forms, vals) if v == 0]
    if all(sum(1 for i in P if f[i]) <= 2 for f in vanish):
        return all(abs(a[i]) == 1 for i in P) and \
            all(abs(v) <= sum(1 for i in P if f[i]) for f, v in zip(forms, vals))
    return True


def part_C(T, m, ruling, B):
    fm = node_forms(T, m, ruling, B)
    forms = list(fm)
    mult = [fm[f] for f in forms]
    ok_counts = sum(mult) == B["mu"] and all(c > 0 for c in mult)
    cs = circuits(forms, len(T))
    big = {v: a for v, a in cs.items() if max(abs(x) for x in v) >= 3}
    mx = max(max(abs(x) for x in v) for v in cs)
    amax = max(max(abs(x) for x in a) for a in cs.values())
    ok(f"node forms: {len(forms)} distinct, multiplicities sum to mu = {B['mu']}; "
       f"{len(cs)} circuits up to sign, {len(big)} with an entry 3, maximal entry {mx}, "
       f"integral coefficients of absolute value <= {amax}",
       ok_counts and len(cs) == 184 and len(big) == 36 and mx == 3 and amax == 2
       and all(all(isinstance(x, int) for x in a) for a in cs.values()))
    a0 = (1, 1, 1, 2, 1, 1)
    v0 = [sum(x*y for x, y in zip(f, a0)) for f in forms]
    n2 = sum(c*x*x for c, x in zip(mult, v0))
    supp = sum(c for c, x in zip(mult, v0) if x)
    v2, deg, QL = gram(T, a0, m)
    ok(f"Pi_0 + Pi_1 + Pi_3 + 2 Pi_5 + Pi_9 + Pi_12: circuit, primitive, entry 3, |n|^2 = {n2}, "
       f"support {supp}; v^2 = {v2}, v.h^2 = {deg}, d_v = {3*v2 - deg*deg}",
       (tuple(v0) in cs or tuple(-x for x in v0) in cs) and max(abs(x) for x in v0) == 3 and 1 in [abs(x) for x in v0]
       and n2 == 115 and supp == 68 and v2 == 35 and deg == 7 and 3*v2 - deg*deg == 56
       and 3*v2 - deg*deg <= 3*n2)
    good, two_term = True, 0
    for v, a in cs.items():
        v2, deg, QL = gram(T, a, m)
        good &= sum(c*x*x for c, x in zip(mult, v)) == v2 - QL
        good &= signed_graph_ok(T, forms, mult, a, v)
        P = [i for i in range(len(T)) if a[i]]
        if max(abs(x) for x in v) == 3 and all(sum(1 for i in P if f[i]) <= 2
                                                for f, x in zip(forms, v) if x == 0):
            two_term += 1
    ok(f"norm identity |n|^2 = v^2 - Q_L(y, y) and the signed-graph lemma hold on all circuits; "
       f"of the entry-3 circuits {two_term} have only two-term vanishing conditions, "
       f"{len(big) - two_term} use a condition with three or more terms",
       good and two_term == 6 and len(big) - two_term == 30)


T7 = [0, 1, 3, 5, 7, 9, 14]


def part_C7(m, ruling, B):
    """the seven-plane configuration T7 at degree m: circuits with an entry 4"""
    T = T7
    fm = node_forms(T, m, ruling, B)
    forms = list(fm)
    mult = [fm[f] for f in forms]
    ok_counts = sum(mult) == B["mu"] and all(c > 0 for c in mult)
    cs = circuits(forms, len(T))
    mx = max(max(abs(x) for x in v) for v in cs)
    four = {v: a for v, a in cs.items() if max(abs(x) for x in v) == 4}
    amax = max(max(abs(x) for x in a) for a in cs.values())
    ok(f"T7 at m = {m}: {len(forms)} node forms, multiplicities sum to mu = {B['mu']}; {len(cs)} circuits "
       f"up to sign, {len(four)} with an entry 4, maximal entry {mx}, coefficients <= {amax}",
       ok_counts and len(cs) == 347 and len(four) == 4 and mx == 4 and amax == 3)
    a0 = (2, 2, 2, -1, -1, -1, 2)
    v0 = [sum(x*y for x, y in zip(f, a0)) for f in forms]
    n2 = sum(c*x*x for c, x in zip(mult, v0))
    v2, deg, QL = gram(T, a0, m)
    good = all(sum(c*x*x for c, x in zip(mult, v)) == gram(T, a, m)[0] - gram(T, a, m)[2]
               for v, a in cs.items())
    good &= all(signed_graph_ok(T, forms, mult, a, v) for v, a in cs.items())
    ok(f"T7: 2 Pi_0 + 2 Pi_1 + 2 Pi_3 - Pi_5 - Pi_7 - Pi_9 + 2 Pi_14 is a primitive circuit with an entry 4, "
       f"|n|^2 = {n2} = 19 m^2 - 12 m + 39, v^2 = {v2}, v.h^2 = {deg}, d_v = {3*v2 - deg*deg}; "
       f"norm identity and signed-graph lemma on all circuits",
       (tuple(v0) in cs or tuple(-x for x in v0) in cs) and max(abs(x) for x in v0) == 4
       and 1 in [abs(x) for x in v0] and n2 == 19*m*m - 12*m + 39 and v2 == 39 and deg == 5
       and 3*v2 - deg*deg == 92 and good)


def degree_three():
    """Proposition 3: cubics through T contain the rest of the 3 x 3 grid; quartics do not."""
    d3 = len(cld.forms_on(T6, 3))
    extra3 = [j for j in range(15) if j not in T6 and len(cld.forms_on(T6 + [j], 3)) == d3]
    d4 = len(cld.forms_on(T6, 4))
    extra4 = [j for j in range(15) if j not in T6 and len(cld.forms_on(T6 + [j], 4)) == d4]
    grid = [k for k in range(15) if sum(1 for e in MATCHINGS[k] if set(e) <= {0, 1, 2}) == 1]
    ok(f"degree three: dim (I_T)_3 = {d3} and every cubic through T vanishes on the planes {extra3}, "
       f"which complete the 3 x 3 grid {grid}; in degree four no further Segre plane is forced",
       d3 == 23 and extra3 == [2, 4, 6] and sorted(T6 + extra3) == grid and extra4 == [])


def main(extended=False, high=False, four=False):
    ruling = part_A(4)
    degree_three()
    for m in ([4, 5] if extended else [4]):
        B = part_B(T6, m)
        ok(f"m = {m}: explicit G, dim (I_T)_m = {B['dimI']}; on each plane {m*m + 3} reduced nodes "
           f"(minors coprime, bordered Hessian invertible); all hexagon points on T are nodes; "
           f"mu = {B['mu']}",
           B["good"] and B["mu"] == 6*m*m - 6*m + 9)
        ok(f"m = {m}: rank ev(S_{2*m - 3}) = {B['r_ev']}, rank E = {B['r_E']}: "
           f"delta_B = {B['mu'] - B['r_ev']} = delta = 6",
           B["mu"] - B["r_ev"] == 6 and B["r_E"] == B["r_ev"])
        if m == 4:
            part_C(T6, m, ruling, B)
            # control: a triangle of Segre planes (nodes on at most two planes)
            tri = [0, 4, 8]         # three pairwise disjoint matchings: the triangle of cubic-link-defect
            Bt = dict(hexnodes=[(p, [k for k in tri if on_plane(k, p)]) for p in HEXPTS
                                if sum(1 for k in tri if on_plane(k, p)) >= 2],
                      inter={(q, r): (m + 1 if meet_dim(q, r) == 1 else 1)
                             for q, r in itertools.combinations(tri, 2)})
            fm = node_forms(tri, m, ruling, Bt)
            cs = circuits(list(fm), 3)
            ok(f"control, a triangle of Segre planes: {len(cs)} circuits, maximal entry "
               f"{max(max(abs(x) for x in v) for v in cs)}",
               len(cs) == 9 and max(max(abs(x) for x in v) for v in cs) == 2)
    if high:
        for m in [6, 7]:
            B = part_B_modp(T6, m)
            ok(f"m = {m} (Hessians and evaluation rank mod {PRIME}): {m*m + 3} reduced nodes on each plane, "
               f"mu = {B['mu']}; rank ev on {B['ncols']} monomials of degree {2*m - 3} >= {B['r_ev']}, "
               f"so delta_B <= {B['mu'] - B['r_ev']} and delta = delta_B = 6",
               B["good"] and B["mu"] == 6*m*m - 6*m + 9 and B["mu"] - B["r_ev"] <= 6)
    if four:
        ntypes, worst = base_locus(T7, 6)
        d5 = len(cld.forms_on(T7, 5))
        forced5 = [j for j in range(15) if j not in T7 and len(cld.forms_on(T7 + [j], 5)) == d5]
        ok(f"T7 = {T7}: base locus of |I_T7(6)| on X is T7 ({ntypes} point types, hitting sets of "
           f"size <= {worst}); in degree 5 every form through T7 also vanishes on the planes {forced5}",
           worst == 6 and forced5 == [4])
        B = part_B_modp(T7, 6, seed=2)    # seed 1 puts a node at infinity of the chart
        ok(f"T7, m = 6 (Hessians and evaluation rank mod {PRIME}): 39 reduced nodes on each plane, "
           f"forced hexagon points are nodes and the others are not, mu = {B['mu']}; rank ev on "
           f"{B['ncols']} monomials of degree 9 >= {B['r_ev']}, so delta_B <= {B['mu'] - B['r_ev']} "
           f"and delta = delta_B = 7",
           B["good"] and B["mu"] == 225 and B["mu"] - B["r_ev"] <= 7)
        part_C7(6, ruling, B)
    print("all checks passed")


if __name__ == "__main__":
    args = sys.argv[1:]
    main(extended="--extended" in args, high="--high" in args, four="--four" in args)
