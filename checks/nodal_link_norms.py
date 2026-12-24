"""Exact checks for research/nodal-link-norms.md.

All identities are polynomial identities over Q (SymPy rationals) or finite
integer computations.  They check the algebra behind the statements, not the
geometric hypotheses.  Run from the repository root:

    python3 -B checks/nodal_link_norms.py

Expected output: eleven lines beginning with "ok", then "all checks passed".
"""
from math import comb

import sympy as sp


def ok(label, condition):
    if not condition:
        raise SystemExit(f"FAILED: {label}")
    print(f"ok  {label}")


# 1. Blowup algebra of Theorem 1 in both parities.
#    On an even-dimensional quadric Q^{2k} the two families of k-planes satisfy
#    L^2 = L'^2 = 1, L.L' = 0 for k even and L^2 = L'^2 = 0, L.L' = 1 for k odd.
#    (f_* y)^2 - Q_L(y,y) = -2 (y|Q)^2 + (y.(L+L'))^2 should be (-1)^p (a-b)^2,
#    where k = p - 1.
a, b = sp.symbols("a b")
for p in range(1, 9):
    k = p - 1
    sq, mixed = (1, 0) if k % 2 == 0 else (0, 1)
    restr_sq = (a**2 + b**2)*sq + 2*a*b*mixed
    pairing = a*(sq + mixed) + b*(mixed + sq)
    correction = sp.expand(-2*restr_sq + pairing**2)
    assert sp.expand(correction - (-1)**p*(a - b)**2) == 0, p
ok("blowup correction equals (-1)^p (a-b)^2 for p = 1..8", True)

# 2. Smooth support of dimension p in a 2p-fold, general nodal section through it.
#    S^2 = c_p(N);  Q_L = int_S [c(N)/(1+L)]_{p-1} L;  #nodes = c_p(N^dual (x) L).
#    Theorem 1 predicts c_p(N) = Q_L + (-1)^p #nodes.
t = sp.symbols("t")
for p in range(1, 9):
    c = sp.symbols(f"c0:{p+1}")
    Lsym = sp.symbols("L")
    cN = sum(c[i]*t**i for i in range(1, p+1)) + 1
    quot = sp.series(cN/(1 + Lsym*t), t, 0, p).removeO()
    QL = sp.expand(quot.coeff(t, p-1)*Lsym)
    nodes = sp.expand(sum((-1)**i*(c[i] if i else 1)*Lsym**(p-i) for i in range(p+1)))
    assert sp.expand(QL + (-1)**p*nodes - c[p]) == 0, p
ok("smooth-support identity c_p(N) = Q_L + (-1)^p #nodes for p = 1..8", True)

# 3. p = 1 controls.  Two curves C1, C2 meeting transversally in delta points.
C11, C12 = sp.symbols("C11 C12")
lhs = C11                       # (f_* 1_{C1})^2
QL = C11 + C12                  # int_{C1} L with L = C1 + C2
ok("p=1 two-curve identity", sp.expand(lhs - (QL - C12)) == 0)
#    Line in a smooth quartic surface, hyperplane section = line + plane cubic.
#    l^2 = -2, l.h = 1, three nodes; bound -(e v^2 - (v.h)^2) <= e |n|^2 with e = 4.
ok("p=1 quartic surface: identity and bound",
   -2 == 1 - 3 and (1 - 4*(-2)) <= 4*3)

# 4. Surface with one ordinary k-fold point whose branches lie in one ruling.
#    Double point formula: S^2 = c2(N) + k(k-1).  Theorem 1: tau^2 + k^2 + (nodes - k).
c1N, c2N, L1N, L2 = sp.symbols("c1N c2N c1NL L2")
for k in range(1, 7):
    tau2 = L1N - L2
    other = c2N - L1N + L2 - k
    assert sp.expand(tau2 + k**2 + other - (c2N + k*(k - 1))) == 0
ok("k-fold point: link entry k matches the double point formula, k = 1..6", True)

# 5. Plane P in a cubic fourfold (C_8).  P^2 = 3, deg 1, |n|^2 = m^2 + 3.
#    Corollary 2: Q_L(y1,y1) = q - |n|^2 = -m^2 - 1/3; direct: tau^2 - deg^2/(3 m^2).
#    Window (Proposition 5): |n|^2 <= W^2 + 2 + (2m - 3) m deg, equality iff m in {1, 2}.
for m in range(1, 30):
    q = sp.Rational(8, 3)
    n2 = m*m + 3
    direct = -m*m - sp.Rational(m*m, 3*m*m)
    assert q - n2 == direct
    window = 3 + 2 + (2*m - 3)*m
    assert n2 <= window and ((n2 == window) == (m in (1, 2)))
ok("plane in a cubic: Q_L(y1,y1) = -m^2 - 1/3 and the window is sharp at m = 1, 2", True)

# 6. Parity (Proposition 6) for a smooth surface: #nodes - int_S(c2X + c1X^2 + c1X L)
#    is a sum of Wu terms (L^2 - L c1S), (c1X^2 - c1X c1S), Noether (c1S^2 + c2S)
#    and even terms.
c1S, c2S, c1X, c2X, L = sp.symbols("c1S c2S c1X c2X L")
c1Nf = c1X - c1S
c2Nf = c2X - c1S*c1Nf - c2S
nodes = c2Nf - c1Nf*L + L**2
rhs = c2X + c1X**2 + c1X*L
rest = sp.expand(nodes - rhs - (L**2 - L*c1S) + (c1X**2 - c1X*c1S) - (c1S**2 + c2S))
coeffs = sp.Poly(rest, c1S, c2S, c1X, c2X, L).coeffs()
ok("parity reduction for smooth supports has even remainder",
   all(co % 2 == 0 for co in coeffs))
#    Cubic fourfold examples: plane (deg 1), cubic scroll (deg 3, 3m^2 - 4m + 7 nodes).
ok("parity on the plane and cubic scroll in a cubic fourfold, m = 1..40",
   all((m*m + 3 - (m + 1)*1) % 2 == 0 and (3*m*m - 4*m + 7 - (m + 1)*3) % 2 == 0
       for m in range(1, 41)))

# 7. Unit-multiplicity bound on cubic fourfolds: d <= 3 (1 + h^0(O_X(2m-3))).
def h0_cubic(k):
    return comb(k + 5, 5) - (comb(k + 2, 5) if k >= 3 else 0)


table = [(m, 3*(1 + h0_cubic(2*m - 3))) for m in range(2, 6)]
ok("cubic unit bound table " + str(table), table == [(2, 21), (3, 168), (4, 696), (5, 2001)])

# 8. Product E x F x P1 x P1, H = 4e + 4f + 2u + 2v: primitive norm of [Gamma_f x pt x P1].
#    Square-free part (d e + f) u; mixed part beta u with beta^2 = -2d.
d = sp.symbols("d", positive=True)
basis = ["ef", "eu", "ev", "fu", "fv", "uv"]
G = sp.Matrix(6, 6, lambda i, j: int(len(set(basis[i] + basis[j])) == 4))
weights = {"e": 4, "f": 4, "u": 2, "v": 2}


def times_h(x):
    vec = [0]*6
    for cls, w in weights.items():
        if cls != x:
            vec[basis.index("".join(sorted(x + cls, key="efuv".index)))] += w
    return sp.Matrix(vec)


A = sp.Matrix.hstack(*[times_h(x) for x in "efuv"])
w = sp.Matrix([0, d, 0, 1, 0, 0])
w0 = w - A*((A.T*G*A).inv()*A.T*G*w)
q_sqfree = sp.simplify((w0.T*G*w0)[0])
q_total = sp.factor(q_sqfree + d)          # mixed part (1/2) beta (u - v) has norm d
ok("elliptic support class has primitive norm (d+1)^2/3",
   sp.simplify(q_total - (d + 1)**2/3) == 0)
mm = sp.symbols("m", positive=True)
dimB = sp.expand(8*mm*8*mm*(4*mm - 1)**2)
ok("elliptic dim B = 64 m^2 (4m-1)^2", dimB == 1024*mm**4 - 512*mm**3 + 64*mm**2)

print("all checks passed")
