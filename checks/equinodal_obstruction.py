"""Exact checks for research/equinodal-smoothness.md.

Setting (as in checks/cubic_link_defect.py): X is the Fermat cubic fourfold
sum x_i^3 = 0 over Q, Pi_k = {x_a + x_b = 0 for ab in sigma_k} for perfect
matchings sigma_k of {0,...,5}, and G is an explicit integral form of degree m
vanishing on a configuration T of such planes.  Matchings 0, 1, 2 form the
triangle of the companion notes.  Matching 3 = {01, 24, 35} meets matching 0 in
the line {x0 + x1 = 0, x3 = x4 = -x2, x5 = x2}.

For each plane the script works in the Artinian Q-algebra A_k of the
degeneracy scheme Sigma_k (the singular points of D = X n V(G) on Pi_k) in the
chart x0 = 1, computed from a Groebner basis of the dehomogenized minors.  It
checks dim_Q A_k = m^2 + 3, so no point of Sigma_k lies at infinity, and
grad G = c grad F in A_k with c = (d_0 G)/3.  It computes rho = dim E - dim ev(S_m),
which equals the number of planes c_T for every seed here.  It then builds the
bordered Hessian

    H = [[Hess_y(g - c f), -grad_y f], [-grad_y f^T, 0]]       (y = x1..x5)

as a 6 x 6 matrix over A_k and checks that it is invertible over A_k.  Every
point of Spec A_k is then a nondegenerate critical point of g - c f, that is a
node of D, so A_k is reduced and is the ring of functions on m^2 + 3 distinct
nodes.  Global nodality of D (no singular points off T) is NOT certified and is
not needed: everything below concerns the equations of the nodes on T.

Second-order obstruction.  Parameters are pairs (K, G') in S_3 x S_m.  The
critical value v_x of G restricted to X near the node x has differential
(K, G') |-> G'(x) - c_x K(x), with image E = ev(S_m) + c.ev(S_3) and kernel the
Zariski tangent space T_I.  For tau in T_I the second-order coefficient of
v_x(F + eps K + eps^2 K2, G + eps G' + eps^2 G2) is

    (G2 - c_x K2)(x) - (1/2) w_x^T H_x^{-1} w_x ,   w_x = (grad_y G' - c_x grad_y K, -K)(x),

so tau extends to second order iff ob(tau) = (w_x^T H_x^{-1} w_x)_x lies in E.
The script computes the quadratic forms lambda(ob) on T_I for a basis of the
annihilator of E (exactly, over Q) and checks that they vanish.  For these
seeds the vanishing is predicted: the incidence contains the family of pairs
(F, G) with F containing a deformed configuration and G vanishing on it, whose
dimension (56 - c_T) + dim (I_T)_m equals dim T_I, so the incidence is smooth.
That is the content of the dimension checks.  Here T_I is the tangent space in the
pair space S_3 x S_m; it exceeds n + N - r - rho by dim S_{m-3} + 1 (multiples of F
added to G, and scaling of G).  A numerical step validates the second-order formula
against Newton's method at 60 digits and shows that ob_2(tau) for a fixed tangent
vector is nonzero but lies in E, so the vanishing is not trivial.

Run from the repository root:

    python3 -B checks/equinodal_obstruction.py              # about two minutes
    python3 -B checks/equinodal_obstruction.py --extended   # adds the m = 4 triangle,
                                                            # line pair and numerical
                                                            # step (several minutes)

Expected output: five lines beginning with "ok" (eight with --extended), then
"all checks passed".
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cubic_link_defect as cld  # noqa: E402
import mpmath as mp  # noqa: E402
import sympy as sp  # noqa: E402
from sympy import QQ  # noqa: E402
from sympy.polys.matrices import DomainMatrix  # noqa: E402

ok = cld.ok
N = 6
cld.MATCH.append(((0, 1), (2, 4), (3, 5)))      # index 3: meets plane 0 in a line
t1, t2 = sp.symbols("t1 t2")
XS = sp.symbols("x0:6")
FS = sp.Add(*[x**3 for x in XS])


def to_sym(p3):
    """Homogeneous polynomial dict in (t0, t1, t2) -> sympy expression at t0 = 1."""
    return sp.Add(*[sp.Rational(c)*t1**e[1]*t2**e[2] for e, c in p3.items()])


def poly6(p):
    return sp.Add(*[c*sp.Mul(*[XS[i]**e[i] for i in range(N)]) for e, c in p.items()])


class ChartAlgebra:
    """Q[t1, t2]/J for a zero-dimensional ideal J, with a monomial basis."""

    def __init__(self, gens):
        self.G = sp.groebner(gens, t1, t2, order="grevlex", domain="QQ")
        lead = [sp.Poly(g, t1, t2).monoms(order="grevlex")[0] for g in self.G.exprs]
        bound = max(max(a, b) for a, b in lead) + 1
        self.std = [(a, b) for a in range(bound) for b in range(bound)
                    if not any(a >= l0 and b >= l1 for l0, l1 in lead)]
        self.dim = len(self.std)
        self.idx = {s: i for i, s in enumerate(self.std)}
        mt = lambda v: DomainMatrix([[self.vec(v*t1**a*t2**b)[i] for (a, b) in self.std]
                                     for i in range(self.dim)], (self.dim, self.dim), QQ)
        self.M1, self.M2 = mt(t1), mt(t2)
        self.basis_mats = [self.M1**a*self.M2**b for (a, b) in self.std]

    def vec(self, expr):
        r = self.G.reduce(sp.expand(expr))[1]
        v = [QQ(0)]*self.dim
        for mon, c in sp.Poly(r, t1, t2, domain="QQ").terms():
            v[self.idx[mon]] = QQ.from_sympy(c)
        return v

    def mulmat(self, v):
        R = DomainMatrix.zeros((self.dim, self.dim), QQ)
        for s, c in enumerate(v):
            if c != 0:
                R = R + self.basis_mats[s]*c
        return R


def plane_point(k):
    """x as a function of (1, t1, t2) on Pi_k."""
    tt = [sp.Integer(1), t1, t2]
    x = [None]*N
    for j, (a, b) in enumerate(cld.MATCH[k]):
        x[a], x[b] = tt[j], -tt[j]
    return x


def obstruction(planes, m, G):
    """Return (certified, mu_k list, distinct nodes, rank E, rho, dim T_I in S_3 x S_m,
    ranks of the quadratic forms lambda o ob_2)."""
    Gs = poly6(G)
    S3, Sm = cld.monos(N, 3), cld.monos(N, m)
    params = [("K", e) for e in S3] + [("G", e) for e in Sm]
    blocks, certified, mus = [], True, []
    for k in planes:
        _, _, minors = cld.plane_data(G, k)
        A = ChartAlgebra([to_sym(mi) for mi in minors])
        mu = A.dim
        mus.append(mu)
        certified &= (mu == m*m + 3)
        sub = dict(zip(XS, plane_point(k)))
        at = lambda expr: A.vec(sp.expand(expr.subs(sub)))
        c_expr = sp.expand(sp.diff(Gs, XS[0]).subs(sub))/3
        certified &= all(all(a == 0 for a in at(sp.diff(Gs, XS[i]) - c_expr*sp.diff(FS, XS[i])))
                         for i in range(N))
        ent = [[None]*6 for _ in range(6)]
        for i in range(1, 6):
            for j in range(1, 6):
                ent[i-1][j-1] = A.mulmat(at(sp.diff(Gs, XS[i], XS[j]) - c_expr*sp.diff(FS, XS[i], XS[j])))
            ent[i-1][5] = ent[5][i-1] = A.mulmat(at(-sp.diff(FS, XS[i])))
        ent[5][5] = DomainMatrix.zeros((mu, mu), QQ)
        rows = [[None]*(6*mu) for _ in range(6*mu)]
        for I in range(6):
            for J in range(6):
                L = ent[I][J].to_list()
                for a in range(mu):
                    for b in range(mu):
                        rows[I*mu + a][J*mu + b] = L[a][b]
        H = DomainMatrix(rows, (6*mu, 6*mu), QQ)
        if H.rank() != 6*mu:
            return False, mus, 0, 0, 0, 0, [1]      # some point is not a node
        Hinv = H.inv()
        cmul = A.mulmat(A.vec(c_expr))
        col = lambda v: DomainMatrix([[a] for a in v], (mu, 1), QQ)
        psi, wcols = [], []
        for kind, e in params:
            mon = sp.Mul(*[XS[i]**e[i] for i in range(N)])
            val = col(at(mon))
            ders = [col(at(sp.diff(mon, XS[i]))) for i in range(1, 6)]
            if kind == "K":
                psi.append((-(cmul*val)).to_list_flat())
                w = [-(cmul*d) for d in ders] + [-val]
            else:
                psi.append(val.to_list_flat())
                w = ders + [DomainMatrix.zeros((mu, 1), QQ)]
            wcols.append(sum((x.to_list_flat() for x in w), []))
        W = DomainMatrix([[wcols[j][a] for j in range(len(params))] for a in range(6*mu)],
                         (6*mu, len(params)), QQ)
        blocks.append(dict(A=A, mu=mu, Hinv=Hinv, psi=psi, W=W))
    shared = 0
    for i, k in enumerate(planes):
        for l in planes[i + 1:]:
            A = blocks[i]["A"]
            sub = dict(zip(XS, plane_point(k)))
            lins = [A.vec(sp.expand((XS[a] + XS[b]).subs(sub))) for (a, b) in cld.MATCH[l]]
            cols = [(A.mulmat(u)*DomainMatrix([[QQ(int(r == s_))] for r in range(A.dim)], (A.dim, 1), QQ)
                     ).to_list_flat() for u in lins for s_ in range(A.dim)]
            ideal = DomainMatrix([[c[a] for c in cols] for a in range(A.dim)], (A.dim, len(cols)), QQ).rank()
            shared += A.dim - ideal                  # nodes of Pi_k lying on Pi_l
    distinct = sum(mus) - shared
    P = len(params)
    Psi = DomainMatrix([[b["psi"][j][a] for j in range(P)] for b in blocks for a in range(b["mu"])],
                       (sum(mus), P), QQ)
    rkE = Psi.rank()
    nK = len(S3)
    r = DomainMatrix([row[nK:] for row in Psi.to_list()], (sum(mus), P - nK), QQ).rank()
    ker = Psi.nullspace().transpose()                  # P x dim T_I
    ann = Psi.transpose().nullspace().to_list()        # functionals killing E
    for b in blocks:
        b["Wt"] = b["W"]*ker
        b["Z"] = b["Hinv"]*b["Wt"]
        mu, A = b["mu"], b["A"]
        b["prod"] = [[A.basis_mats[s].to_list()[i] for s in range(mu)] for i in range(mu)]
    ranks = []
    for lam in ann:
        Q, off = None, 0
        for b in blocks:
            mu = b["mu"]
            lk = lam[off:off + mu]
            off += mu
            # L[s][t] = lambda(e_s e_t), where e_s e_t = basis_mats[s] applied to e_t
            Lm = [[sum((b["prod"][i][s][t]*lk[i] for i in range(mu)), QQ(0)) for t in range(mu)]
                  for s in range(mu)]
            big = [[QQ(0)]*(6*mu) for _ in range(6*mu)]
            for blk in range(6):
                for s in range(mu):
                    for t in range(mu):
                        big[blk*mu + s][blk*mu + t] = Lm[s][t]
            term = b["Wt"].transpose()*DomainMatrix(big, (6*mu, 6*mu), QQ)*b["Z"]
            Q = term if Q is None else Q + term
        ranks.append(Q.rank())
    return certified, mus, distinct, rkE, rkE - r, ker.shape[1], ranks


def check(label, planes, m, G, expect_distinct, family_codim, expect_rkE):
    cert, mus, distinct, rkE, rho, dimT, ranks = obstruction(planes, m, G)
    dimIT = len(cld.forms_on(planes, m))
    fam = (56 - family_codim) + dimIT
    ok(f"{label}, m = {m}: nodes on each plane certified ({mus}), {distinct} distinct; "
       f"rank E = {rkE}, rho = {rho} = c_Gamma, dim T_I = {dimT} = (56 - {family_codim}) + dim (I_T)_m = {fam}; "
       f"obstruction space dim {distinct - rkE}; second-order obstruction vanishes "
       f"({len(ranks)} forms, all zero)",
       cert and distinct == expect_distinct and rkE == expect_rkE and rho == family_codim and dimT == fam and dimT == 56 + len(cld.monos(N, m)) - rkE
       and all(r == 0 for r in ranks))


def numeric_validation(m=3):
    """Compare -2 v(eps)/eps^2 along (F + eps K, G + eps G') with w^T H^{-1} w at all nodes,
    and project the vector (w^T H^{-1} w)_x onto the orthogonal complement of E."""
    mp.mp.dps = 60
    _, G = cld.section([0], m)
    Gs = poly6(G)
    _, _, minors = cld.plane_data(G, 0)
    A = ChartAlgebra([to_sym(mi) for mi in minors])
    mu = A.dim
    tom = lambda D: mp.matrix([[mp.mpf(QQ.to_sympy(v).p)/QQ.to_sympy(v).q for v in r] for r in D.to_list()])
    _, ER = mp.eig((tom(A.M1) + 3*tom(A.M2)).T)
    i0, i1, i2 = A.idx[(0, 0)], A.idx[(1, 0)], A.idx[(0, 1)]
    nodes = [(ER[i1, j]/ER[i0, j], ER[i2, j]/ER[i0, j]) for j in range(mu)]
    sub = dict(zip(XS, plane_point(0)))
    S3, Sm = cld.monos(N, 3), cld.monos(N, m)
    c_expr = sp.expand(sp.diff(Gs, XS[0]).subs(sub))/3
    cvec = A.mulmat(A.vec(c_expr))
    cols = []
    for e in S3:
        v = DomainMatrix([[a] for a in A.vec(sp.Mul(*[XS[i]**e[i] for i in range(N)]).subs(sub))], (mu, 1), QQ)
        cols.append((-(cvec*v)).to_list_flat())
    for e in Sm:
        cols.append(A.vec(sp.Mul(*[XS[i]**e[i] for i in range(N)]).subs(sub)))
    Psi = DomainMatrix([[cols[j][a] for j in range(len(cols))] for a in range(mu)], (mu, len(cols)), QQ)
    ker = Psi.nullspace().to_list()
    coef = [(-1)**j*(1 + j % 3) for j in range(len(ker))]
    tau = [sum(c*kv[j] for c, kv in zip(coef, ker)) for j in range(len(cols))]
    mon = lambda e: sp.Mul(*[XS[i]**e[i] for i in range(N)])
    Kp = sp.Add(*[QQ.to_sympy(tau[j])*mon(e) for j, e in enumerate(S3)])
    Gp = sp.Add(*[QQ.to_sympy(tau[len(S3) + j])*mon(e) for j, e in enumerate(Sm)])
    c, eps = sp.symbols("c eps")
    ys = XS[1:]
    Phi = (Gs + eps*Gp - c*(FS + eps*Kp)).subs(XS[0], 1)
    zs = ys + (c,)
    lam = lambda ex: sp.lambdify(zs + (eps,), ex, "mpmath")
    fPhi = lam(Phi)
    fgrad = [lam(sp.diff(Phi, z)) for z in zs]
    fhess = [[lam(sp.diff(Phi, z, z2)) for z2 in zs] for z in zs]
    Phi1 = (Gp - c*Kp).subs(XS[0], 1)
    fw = [lam(sp.diff(Phi1, z)) for z in zs]
    dG0 = sp.lambdify(XS, sp.diff(Gs, XS[0]), "mpmath")
    worst = mp.mpf(0)
    Qv = []
    for u1, u2 in nodes:
        xv = [mp.mpf(1), mp.mpf(-1), u1, -u1, u2, -u2]
        z0 = xv[1:] + [dG0(*xv)/3]
        H0 = mp.matrix([[f(*z0, 0) for f in r] for r in fhess])
        w = mp.matrix([f(*z0, 0) for f in fw])
        Q = (w.T*mp.inverse(H0)*w)[0]
        Qv.append(Q)
        e0 = mp.mpf("1e-20")
        z = mp.matrix(z0)
        for _ in range(25):
            z = z - mp.lu_solve(mp.matrix([[f(*z, e0) for f in r] for r in fhess]),
                                mp.matrix([f(*z, e0) for f in fgrad]))
        worst = max(worst, abs(-2*fPhi(*z, e0)/e0**2 - Q)/max(abs(Q), 1))
    # numerical membership of ob_2(tau) in E = span of (G2(x) - c_x K2(x))_x
    monf = lambda e: sp.lambdify(XS, mon(e), "mpmath")
    f3, fm = [monf(e) for e in S3], [monf(e) for e in Sm]
    rows = []
    for u1, u2 in nodes:
        xv = [mp.mpf(1), mp.mpf(-1), u1, -u1, u2, -u2]
        cx = dG0(*xv)/3
        rows.append([f(*xv) for f in fm] + [-cx*f(*xv) for f in f3])
    U, S, _ = mp.svd_c(mp.matrix(rows))
    rk = sum(1 for x in S if abs(x) > mp.mpf(10)**-30*abs(S[0]))
    q = mp.matrix(Qv)
    residual = mp.norm(U[:, rk:].H*q)/mp.norm(q)
    return worst, mp.norm(q), residual, rk


def main(extended=False):
    # m = 3 seeds: the second-order obstruction must vanish (Theorem A and the a-posteriori family).
    check("plane", [0], 3, cld.section([0], 3)[1], 12, 1, 11)
    check("line pair", [0, 3], 3, cld.section([0, 3], 3)[1], 20, 2, 18)
    check("triangle", [0, 1, 2], 3, cld.section([0, 1, 2], 3)[1], 33, 3, 30)

    # m = 4 plane: the naive obstruction space has dimension q - rho = 19 - 16 = 3, and
    # the second-order obstruction still vanishes, as the plane family predicts.
    check("plane", [0], 4, cld.section([0], 4)[1], 19, 1, 16)

    def numeric(m, mu, rkE):
        worst, size, residual, rk = numeric_validation(m)
        ok(f"numerical validation (60 digits, plane, m = {m}): Newton critical values match the "
           f"second-order formula at all {mu} nodes (relative deviation {mp.nstr(worst, 3)}); "
           f"ob_2(tau) has norm {mp.nstr(size, 3)} and its component orthogonal to E has relative "
           f"size {mp.nstr(residual, 3)}, numerical rank E = {rk}",
           worst < mp.mpf("1e-10") and size > 1 and residual < mp.mpf("1e-40") and rk == rkE)

    numeric(3, 12, 11)

    if extended:
        check("triangle", [0, 1, 2], 4, cld.section([0, 1, 2], 4)[1], 54, 3, 45)
        # A perturbation keeps every node of the line pair in the chart x0 = 1.
        _, G = cld.section([0, 3], 4)
        lin = lambda *ix: {tuple(1 if j == i else 0 for j in range(N)): 1 for i in ix}
        q = cld.padd(cld.pmul(cld.unit(N, 0), cld.unit(N, 2)), cld.pmul(cld.unit(N, 5), cld.unit(N, 5)), 2)
        G = cld.padd(G, cld.pscale(cld.pmul(cld.pmul(lin(2, 3), lin(2, 4)), q), 5))
        check("line pair", [0, 3], 4, G, 33, 2, 27)
        numeric(4, 19, 16)
    print("all checks passed")


if __name__ == "__main__":
    main(extended="--extended" in sys.argv[1:])
