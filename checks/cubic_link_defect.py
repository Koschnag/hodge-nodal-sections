"""Exact checks for research/cubic-link-defect.md (also used by checks/equinodal_count.py).

Setting: X is the Fermat cubic fourfold sum x_i^3 = 0 in P^5 over Q, and
Pi_1, Pi_2, Pi_3 are the planes {x_a + x_b = 0 for ab in sigma_k} for three
pairwise disjoint perfect matchings sigma_k of {0,...,5}.  Each two of them meet
in one point; all three lie in the hyperplane sum x_i = 0.  For T a union of some
of these planes, G is an explicit integral form of degree m vanishing on T and
D = X n V(G).

All computations are exact over Q (Python fractions and SymPy).  For each plane
the script certifies that the degeneracy scheme Sigma_k of D on the plane (the
singular points of D on it) consists of m^2 + 3 distinct reduced points: the
three minors have no common factor (codimension two, so Hilbert-Burch applies,
S/J_k is Cohen-Macaulay and saturated), dim (S/J_k)_d = m^2 + 3, and a ratio of
linear forms has squarefree characteristic polynomial on (S/J_k)_d.  Then
(S/J_k)_d is the space of functions on Sigma_k (twisted by O(d)).

It computes the ranks of

    ev     : S_{2m-3}         -> functions on Sing D,  a |-> a(x)
    E      : S_{2m-3} + S_m   -> functions on Sing D,  (a, K) |-> a(x) + c_x K(x),

where grad G(x) = c_x grad F(x) at a node x, in the form
(a, K) |-> a phi_k + K gamma_k  in  (+)_k (S/J_k)_{2m-1},
with phi_k = u.(normal derivatives of F), gamma_k = u.(normal derivatives of G),
u = (1, 2, 3).  At a node gamma_k(x) = c_x phi_k(x), and phi_k is certified to be
a unit on Sigma_k, so each block is the evaluation scaled by the nonzero numbers
phi_k(x).  A vertex v lies on two planes; its two coordinates are nonzero
multiples of the same functional, so the rank into the product of the blocks
equals the rank on the mu distinct nodes.  By the note, mu - rank ev is the
dimension of the evaluation relations and mu - rank E the rank of the link
lattice (Theorem 2).  The script does not check the geometric inputs: Bertini
off T, the proof of Theorem 2, Theorem 1 of nodal-link-norms.

Run from the repository root:

    python3 -B checks/cubic_link_defect.py              # about 2 seconds
    python3 -B checks/cubic_link_defect.py --extended   # adds m = 4, 5, 6 (minutes)

Expected output: thirteen lines beginning with "ok" (sixteen with --extended),
then "all checks passed".
"""

import itertools
import sys
from fractions import Fraction
from math import comb, gcd

import sympy as sp

# ---------------------------------------------------------------- polynomials
# Polynomials are dicts {exponent tuple: integer or Fraction}.


def monos(n, d):
    out = []
    for c in itertools.combinations_with_replacement(range(n), d):
        e = [0]*n
        for i in c:
            e[i] += 1
        out.append(tuple(e))
    return sorted(out, reverse=True)


def padd(p, q, s=1):
    r = dict(p)
    for e, c in q.items():
        r[e] = r.get(e, 0) + s*c
        if r[e] == 0:
            del r[e]
    return r


def pmul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            r[e] = r.get(e, 0) + c1*c2
    return {e: c for e, c in r.items() if c != 0}


def pscale(p, c):
    return {e: c*v for e, v in p.items() if c*v != 0}


def unit(n, i):
    return {tuple(1 if j == i else 0 for j in range(n)): 1}


def pdiff(p, i):
    r = {}
    for e, c in p.items():
        if e[i]:
            f = list(e)
            f[i] -= 1
            r[tuple(f)] = r.get(tuple(f), 0) + c*e[i]
    return r


def vec(p, d, n=3):
    return [p.get(e, 0) for e in monos(n, d)]


def rref(rows):
    M = [[Fraction(v) for v in r] for r in rows]
    ncol = len(M[0]) if M else 0
    r, pivots = 0, []
    for col in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][col]
        M[r] = [v/pv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        pivots.append(col)
        r += 1
        if r == len(M):
            break
    return M[:r], pivots


def rank(rows):
    return len(rref(rows)[1]) if rows else 0


def nullspace(rows, ncol):
    R, piv = rref(rows)
    basis = []
    for f in (j for j in range(ncol) if j not in piv):
        v = [Fraction(0)]*ncol
        v[f] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -R[i][f]
        basis.append(v)
    return basis


def ok(label, condition):
    if not condition:
        raise SystemExit(f"FAILED: {label}")
    print(f"ok  {label}")

# ---------------------------------------------------------------- the setting
N = 6
F = {tuple(3 if j == i else 0 for j in range(N)): 1 for i in range(N)}
MATCH = [((0, 1), (2, 3), (4, 5)), ((0, 2), (1, 4), (3, 5)), ((0, 3), (1, 5), (2, 4))]


def restrict(p, k):
    """Pull back along t |-> x with x_a = t_j, x_b = -t_j for the j-th pair ab."""
    sign_and_slot = {}
    for j, (a, b) in enumerate(MATCH[k]):
        sign_and_slot[a] = (1, j)
        sign_and_slot[b] = (-1, j)
    r = {}
    for e, c in p.items():
        f = [0, 0, 0]
        s = 1
        for i, k_i in enumerate(e):
            sg, j = sign_and_slot[i]
            f[j] += k_i
            s *= sg**k_i
        r[tuple(f)] = r.get(tuple(f), 0) + s*c
    return {e: c for e, c in r.items() if c != 0}


def forms_on(planes, m):
    """Basis of the degree-m forms on P^5 vanishing on the given planes."""
    Sm = monos(N, m)
    rows = []
    for k in planes:
        cols = [vec(restrict({e: 1}, k), m) for e in Sm]
        rows += [[cols[j][i] for j in range(len(Sm))] for i in range(len(monos(3, m)))]
    return nullspace(rows, len(Sm))


# Fixed integral weights for the nullspace basis vectors (no random numbers).
WEIGHTS = [3, -1, 2, -3, 1, 1, -2, 3, 2, -1, 1, -3, 2, 1, -1, 3, -2, 1, 2, -1,
           3, 1, -2, -3, 1, 2, -1, 1, 3, -2, 1, 2, -3, 1, -1, 2, 3, -1, 1, -2,
           2, 1, -1, 3, -2, 1, 2]


def section(planes, m):
    ns = forms_on(planes, m)
    Sm = monos(N, m)
    G = {}
    for idx, v in enumerate(ns):
        w = WEIGHTS[idx % len(WEIGHTS)] + idx//len(WEIGHTS)
        L = 1
        for c in v:
            L = L*c.denominator//gcd(L, c.denominator)
        G = padd(G, {e: int(c*L)*w for e, c in zip(Sm, v) if c != 0})
    return len(ns), G


def linear_section(lam):
    """G = sum_j lam_j (x_a + x_b) over the pairs of the first matching."""
    G = {}
    for l, (a, b) in zip(lam, MATCH[0]):
        G = padd(G, padd(pscale(unit(N, a), l), pscale(unit(N, b), l)))
    return G


def vertices():
    pts = {}
    for k, l in [(0, 1), (0, 2), (1, 2)]:
        eqs = [unit(N, a) | unit(N, b) for (a, b) in MATCH[k] + MATCH[l]]
        rows = [[sum(c for e, c in q.items() if e[i]) for i in range(N)] for q in eqs]
        ns = nullspace(rows, N)
        assert len(ns) == 1
        pts[(k, l)] = tuple(int(v) for v in ns[0])
    return pts


def plane_data(G, k):
    Fj = [restrict(pdiff(F, a), k) for (a, b) in MATCH[k]]
    gj = [restrict(pdiff(G, a), k) for (a, b) in MATCH[k]]
    # grad F and grad G restricted to the plane are sums of g_j d(x_a + x_b)
    assert gj == [restrict(pdiff(G, b), k) for (a, b) in MATCH[k]]
    assert Fj == [restrict(pdiff(F, b), k) for (a, b) in MATCH[k]]
    minors = [padd(pmul(Fj[i], gj[j]), pmul(Fj[j], gj[i]), -1)
              for i, j in [(0, 1), (0, 2), (1, 2)]]
    return Fj, gj, minors


def quotient(minors, mdeg, d):
    gens = [vec(pmul({e: 1}, mi), d) for e in monos(3, d - mdeg) for mi in minors]
    Rm, piv = rref(gens) if gens else ([], [])
    nd = len(monos(3, d))
    std = [j for j in range(nd) if j not in piv]

    def red(v):
        v = [Fraction(a) for a in v]
        for i, pc in enumerate(piv):
            if v[pc] != 0:
                f = v[pc]
                v = [a - f*b for a, b in zip(v, Rm[i])]
        return [v[j] for j in std]
    return red, std


def mult(minors, mdeg, poly, deg, d):
    """Matrix of multiplication by poly (degree deg) from (S/J)_d to (S/J)_{d+deg}."""
    _, std_s = quotient(minors, mdeg, d)
    red_t, std_t = quotient(minors, mdeg, d + deg)
    src = monos(3, d)
    cols = [red_t(vec(pmul({src[j]: 1}, poly), d + deg)) for j in std_s]
    return sp.Matrix(len(std_t), len(std_s), lambda i, j: cols[j][i])


def certify_plane(minors, mdeg, phi, npts, d):
    """True iff V(minors) is npts distinct reduced points, identified with (S/J)_d,
    and phi is a unit on it."""
    t = sp.symbols("t0:3")
    polys = [sp.Add(*[c*t[0]**e[0]*t[1]**e[1]*t[2]**e[2] for e, c in m.items()]) for m in minors]
    g = sp.gcd(sp.gcd(polys[0], polys[1]), polys[2])
    if sp.Poly(g, *t).total_degree() != 0:
        return False                       # common curve: not of codimension two
    if len(quotient(minors, mdeg, d)[1]) != npts:
        return False
    if mult(minors, mdeg, phi, 2, d).det() == 0:
        return False                       # phi vanishes at a point
    for c in [(1, 2, -1), (1, 3, 7), (2, -5, 11), (1, 1, 1)]:
        M1 = mult(minors, mdeg, {(1, 0, 0): c[0], (0, 1, 0): c[1], (0, 0, 1): c[2]}, 1, d)
        if M1.det() != 0:
            break
    else:
        return False
    M2 = mult(minors, mdeg, {(1, 0, 0): 3, (0, 1, 0): -1, (0, 0, 1): 5}, 1, d)
    lam = sp.symbols("lam")
    cp = sp.Poly((M1.inv()*M2).charpoly(lam).as_expr(), lam)
    return cp.degree() == npts and sp.gcd(cp, cp.diff(lam)).degree() == 0


def node_ranks(planes, m, terms, d, G=None):
    """Certify the nodes of D on T and return (dim(I_T)_m, certified, mu, ranks).

    terms is a list of (degree e, which, j) with which in {"phi", "gamma"}: the
    evaluation of S_e times phi_k (plain evaluation) or gamma_k (c_x times
    evaluation), times phi_k^j, all in (S/J_k)_d.  ranks[i] is the rank of the
    first i+1 terms."""
    dimI = None
    if G is None:
        dimI, G = section(planes, m)
    assert all(restrict(G, k) == {} for k in planes)
    pts = vertices()
    npts, mdeg = m*m + 3, m + 1
    blocks, certified, nvert = [], True, 0
    for k in planes:
        Fj, gj, minors = plane_data(G, k)
        for (k1, k2), p in pts.items():
            if k in (k1, k2) and k1 in planes and k2 in planes:
                tp = [p[a] for (a, b) in MATCH[k]]
                assert all(sum(c*tp[0]**e[0]*tp[1]**e[1]*tp[2]**e[2] for e, c in mi.items()) == 0
                           for mi in minors), "vertex is not a node"
                nvert += 1
        phi = padd(padd(Fj[0], pscale(Fj[1], 2)), pscale(Fj[2], 3))
        gam = padd(padd(gj[0], pscale(gj[1], 2)), pscale(gj[2], 3))
        certified &= certify_plane(minors, mdeg, phi, npts, d)
        red, _ = quotient(minors, mdeg, d)
        mult_by = {"phi": phi, "gamma": gam}
        blk = []
        for deg, w, j in terms:
            q = mult_by[w]
            for _ in range(j):
                q = pmul(q, phi)
            blk.append({e: red(vec(pmul(restrict({e: 1}, k), q), d)) for e in monos(N, deg)})
        blocks.append(blk)
    mu = len(planes)*npts - nvert//2        # each vertex was seen from both planes
    cols, ranks = [], []
    for i, (deg, w, j) in enumerate(terms):
        seen = set()
        for e in monos(N, deg):
            col = tuple(sum((b[i][e] for b in blocks), []))
            if col not in seen:
                seen.add(col)
                cols.append(list(col))
        ranks.append(rank(cols))
    return dimI, certified, mu, ranks


def theorem2_ranks(planes, m):
    """Ranks of ev(S_{2m-3}) and ev(S_{2m-3}) + c.ev(S_m) on the nodes."""
    return node_ranks(planes, m, [(2*m - 3, "phi", 0), (m, "gamma", 0)], 2*m - 1)


def main(extended=False):
    # ------------------------------------------------- 0. Lemma 1 and numerology
    R = [sum(1 for e in monos(N, m) if max(e) <= 1) for m in range(8)]
    ok("dim R_m = C(6,m) for m = 0..7, so H^1(Omega^3_X(m)) = R_m vanishes iff m >= 7",
       R == [comb(6, m) for m in range(8)] and R[7] == 0 and all(R[m] for m in range(7)))

    def h0X(k):
        return comb(k + 5, 5) - (comb(k + 2, 5) if k >= 3 else 0)

    bounds = [3*(1 + h0X(2*m - 3) + comb(6, m)) for m in range(2, 8)]
    ok("corrected unit bounds 3(1 + h^0(O_X(2m-3)) + C(6,m)), m = 2..7: " + str(bounds),
       bounds == [66, 228, 741, 2019, 4626, 3*(1 + h0X(11))])
    hb = lambda j: comb(j + 2, 2) if j >= 0 else 0
    ok("h_Sigma(2m-3) = m^2 + 1 for m = 3 and m^2 + 2 for m = 4..30",
       all(hb(2*m - 3) - 3*hb(m - 4) + hb(m - 6) + hb(-3) == m*m + (1 if m == 3 else 2)
           for m in range(3, 31)))

    # ------------------------------------------------- 1. the planes
    pts = vertices()
    span = [[1 if i == a else -1 if i == b else 0 for i in range(N)]
            for k in range(3) for (a, b) in MATCH[k]]
    ok("the planes lie on X, meet pairwise in single distinct points, span the hyperplane sum x_i = 0",
       all(restrict(F, k) == {} for k in range(3)) and len(set(pts.values())) == 3
       and rank(span) == 5 and all(sum(r) == 0 for r in span))
    # h^0(O_T(3)) = 3*10 - 3; equality below means h^1(I_T(3)) = 0, hence I_T is
    # 4-regular and h^1(I_T(d)) = 0 for all d >= 3 (Lemma 2a).
    ok("h^1(I_T(3)) = 0 for the triangle: rank of S_3 -> H^0(O_T(3)) is 27",
       len(monos(N, 3)) - len(forms_on([0, 1, 2], 3)) == 3*10 - 3)

    # ------------------------------------------------- 2. m = 1 control (globally nodal)
    # D = X n H with H = {(x0+x1) + 4(x2+x3) + 9(x4+x5) = 0} containing Pi_1.  At a
    # singular point grad F = c grad H forces x_i = +-sqrt(lam_j) = +-1, +-2, +-3; then
    # H = 0 forces x_b = -x_a in each pair (weights 1, 8, 27), so all singular points
    # lie on Pi_1: there are exactly four.
    sq, lam1 = [1, 2, 3], (1, 4, 9)
    sing = set()
    for eps in itertools.product([1, -1], repeat=6):
        p = [eps[i]*sq[i//2] for i in range(6)]
        if sum(l*(p[a] + p[b]) for l, (a, b) in zip(lam1, MATCH[0])) == 0:
            sing.add(tuple(p) if p[0] > 0 else tuple(-v for v in p))
    # Theorem 2 at m = 1: ev(S_{-1}) = 0 and E = c.ev(S_1); multiply by phi to reach degree 3.
    _, cert, mu, (r_E,) = node_ranks([0], 1, [(1, "gamma", 1)], 3, G=linear_section(lam1))
    ok("m = 1 hyperplane section through Pi_1: exactly 4 singular points, all reduced nodes on Pi_1; "
       "B = 0 so evaluation relations 4, Theorem 2 gives link rank 4 - 3 = 1",
       len(sing) == 4 and all(p[a] == -p[b] for p in sing for (a, b) in MATCH[0])
       and cert and mu == 4 and r_E == 3)

    # ------------------------------------------------- 3. m = 3: one, two, three planes
    expected = {1: (46, 12, 10, 11), 2: (37, 23, 19, 21), 3: (29, 33, 27, 30)}
    for npl in (1, 2, 3):
        dimI, cert, mu, (r_ev, r_E) = theorem2_ranks(list(range(npl)), 3)
        ok(f"m = 3, {npl} plane(s): reduced nodes certified, mu = {mu}, dim (I_T)_3 = {dimI}, "
           f"rank ev = {r_ev}, rank E = {r_E}: evaluation relations {mu - r_ev}, link rank {mu - r_E}",
           cert and (dimI, mu, r_ev, r_E) == expected[npl] and mu - r_E == npl)

    # ------------------------------------------------- 4. circuits of the triangle
    # Link vector a n(P1) + b n(P2) + c n(P3): private entries a, b, c, vertex
    # entries a+b (P1 n P2), b+c (P2 n P3), a+c (P1 n P3).
    forms = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (0, 1, 1), (1, 0, 1)]
    circuits = []
    for zeros in itertools.chain.from_iterable(itertools.combinations(range(6), r) for r in range(6)):
        rows = [list(forms[i]) for i in zeros]
        ns = nullspace(rows, 3) if rows else [[Fraction(int(i == j)) for j in range(3)] for i in range(3)]
        if len(ns) != 1:
            continue
        v = ns[0]
        vals = [sum(f*x for f, x in zip(forms[i], v)) for i in range(6)]
        supp = frozenset(i for i in range(6) if vals[i] != 0)
        if supp.isdisjoint(zeros) and len(supp) + len(zeros) == 6:
            scale = 1/min(abs(x) for x in vals if x != 0)
            circuits.append((supp, tuple(x*scale for x in vals)))
    supps = {s for s, _ in circuits}
    minimal = list({s: v for s, v in circuits if not any(t < s for t in supps)}.items())
    with_two = [(s, v) for s, v in minimal if max(abs(x) for x in v) == 2]
    ok("the triangle link lattice has 9 circuits up to sign, 3 of them with an entry 2",
       len(minimal) == 9 and len(with_two) == 3)
    good = True
    for m in range(3, 31):
        priv = m*m + 1                        # private nodes per plane
        mult_ = [priv, priv, priv, 1, 1, 1]
        for s, v in with_two:
            good &= sum(mm for mm, x in zip(mult_, v) if x) == 3*m*m + 4
            good &= sum(mm*x*x for mm, x in zip(mult_, v)) == 3*m*m + 7
            good &= all(x == int(x) for x in v) and 1 in [abs(x) for x in v]
    ok("entry-2 circuits: entries +-1 and one 2, support 3m^2+4, |n|^2 = 3m^2+7, primitive (m = 3..30)", good)

    # ------------------------------------------------- 5. Theorem 1 of nodal-link-norms
    # P_i^2 = 3, P_i P_j = 1, P_i h^2 = 1.  On B_s = D n D' the curves C_i = P_i n D'
    # are disjoint plane curves of degree m with C_i^2 = m(m-3) - (2m-3)m = -m^2.
    # The identity forces the sum of the squared vertex entries.
    good = True
    for m in range(1, 31):
        priv = m*m + 1
        for a, b, c in itertools.product(range(-3, 4), repeat=3):
            v2 = 3*(a*a + b*b + c*c) + 2*(a*b + a*c + b*c)
            QL = -m*m*(a*a + b*b + c*c)
            private = priv*(a*a + b*b + c*c)
            vert_same = (a + b)**2 + (b + c)**2 + (a + c)**2
            good &= (v2 - QL - private == vert_same)
    ok("norm identity forces vertex entries a+b, b+c, a+c (one ruling) for all m <= 30", good)
    v2 = 3*3 + 2*(1 - 1 - 1)
    ok("P1+P2-P3: v^2 = 7, d_v = 3 v^2 - 1 = 20 <= 3|n|^2 = 102 at m = 3, int v_0^2 = 20/3, parity",
       v2 == 7 and 3*v2 - 1 == 20 and 20 <= 3*34 and (32 - 4*1) % 2 == 0)

    if extended:
        for m, mu_exp in [(4, 54), (5, 81), (6, 114)]:
            _, cert, mu, (r_ev, r_E) = theorem2_ranks([0, 1, 2], m)
            ok(f"m = {m}, triangle: reduced nodes certified, mu = {mu}, rank ev = rank E = {r_ev}, "
               f"evaluation relations = link rank = 3",
               cert and mu == mu_exp and r_ev == r_E == mu - 3)
    print("all checks passed")


if __name__ == "__main__":
    main(extended="--extended" in sys.argv[1:])
