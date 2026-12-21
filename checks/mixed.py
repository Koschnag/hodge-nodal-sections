"""Exact mixed-pole calculation. See papers/mixed.md for hypotheses."""
import sympy as s
from itertools import combinations

t, j, B, L, c, b, a, h, g = s.symbols("t j B L c b a h g")
eta = h**3-3*h
Q = (t-1)*(t*t-eta*t+1)
T = t+B*(1+t*t)
H = [1, h+1]
for _ in range(5):
    H.append(s.expand(h*H[-1]-H[-2]))


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def zero(f):
    return s.cancel(f) == 0


def trace(n):
    if n == -1:
        P = t**2+(H[2]-c*H[3])*t+c
        m, k = 1, 2
    elif n == 0:
        P = t**3+a*t**2+(H[5]-c*H[3]+a*H[2])*t+c
        m, k = 2, 0
    else:
        P = t**4+g*t**3+(-H[6]+c*H[5]-g*H[3]+b*H[2])*t**2+b*t+c
        m, k = 1, 0
    Ps = s.expand(t**(3+n)*P.subs(t, 1/t))
    A, rem = s.div(s.Poly(t**m*P**3-t**k*Ps**3, t), s.Poly(Q, t))
    check(rem.is_zero, "division by Q")
    F = s.Poly(j*A.as_expr()-2*T*P*Ps-L*t**(1+n)*Q**2, t)
    check(F.degree() == 8+2*n and F.all_coeffs() == F.all_coeffs()[::-1],
          "palindromic quotient")
    return P, [F.nth(k) for k in range(5+n)]


def minus_one():
    P, co = trace(-1)
    check(zero(co[0]+2*B*c+L), "constant term")
    M, rhs = s.linear_eq_to_matrix([s.expand(u.subs(L, -2*B*c)) for u in co[1:]], [j, B])
    check(zero(M.row_join(rhs).det()-4*(c-1)**4*(h-1)*(h+2)**2 *
               (c*h**2-2*c-h)**2*(c*h**3-h**2-h+1)), "augmented determinant")
    gate = s.resultant(P, Q, t)
    check(zero(gate+(c-1)**2*(h-1)**2*(h+1)**3*(h+2)*(c*h**2-2*c-h)), "gate")
    C = H[2]/h**3
    D = h**4+7*h**3+7*h**2-3*h-2
    beta = -1/D
    J = -2*h**3*(h+1)**3/D
    check(all(zero(p.subs({c: C, B: beta, j: J, L: -2*beta*C})) for p in co),
          "full trace")
    check(all(not zero(v.subs(c, C)) for v in [gate, P.subs(t, -1)]), "generic gates")
    minors = []
    b_minors = []
    for rows in combinations(range(3), 2):
        A = M.extract(rows, [0, 1])
        y = rhs.extract(rows, [0])
        det = s.cancel(A.det().subs(c, C))
        db = s.cancel(A[:, 0].row_join(y).det().subs(c, C))
        check(zero(det+D*db), "Cramer relation")
        minors.append(s.numer(det))
        b_minors.append(s.numer(db))
    for lst, factor in [(minors, D), (b_minors, 1)]:
        check(s.monic(s.gcd_list(lst), h) == s.expand((h-1)**3*(h+1)*factor),
              "no missed rank-drop component")
    d = D**5/(h**3*(h+1)**6*H[2])
    check(zero(-4/(beta**3*C*J**2)-d) and s.gcd(s.numer(d), s.denom(d)) == 1,
          "degree 20 map")
    print("n=-1: rank drops checked, degree 20, pole order 9.")


def reduce_positive(n):
    P, co = trace(n)
    v = [s.expand(p.subs(j, 2*B*c)/2) for p in co]
    check(v[0] == 0 and v[1+n].coeff(L) == -s.Rational(1, 2), "pivots")
    ell = 2*v[1+n].subs(L, 0)
    eqs = [s.expand(f.subs(L, ell)) for k, f in enumerate(v) if k not in (0, 1+n)]
    check(all(s.degree(f, B) <= 1 for f in eqs), "linear equations")
    return P, ell, eqs


def zero_case():
    P, ell, E = reduce_positive(0)
    G = a-c+eta
    gate = s.resultant(P, Q, t)
    check(zero(gate+(h-1)**2*(h+1)**2*(h+2)*G**2*P.subs(t, 1)), "resultant gate")
    def minor(x, y):
        return s.expand(x.coeff(B)*y.subs(B, 0)-y.coeff(B)*x.subs(B, 0))
    V, W = [s.exquo(minor(E[0], e), G, a) for e in E[1:]]
    U = minor(E[1], E[2])
    R = s.resultant(V, W, a)
    R2 = s.resultant(V, U, a)
    lc = s.Poly(R, c).LC()
    check(s.monic(lc, h) == s.expand((h-2)**2*(h-1)**5*(h+2)**6), "constant h")
    check(s.Poly(V, a).LC() == s.expand((c-H[2])**2), "leading a term")
    coeffs = [u for f in [V, W, U] for u in s.Poly(f.subs(c, H[2]), a).all_coeffs()]
    check(s.monic(s.gcd_list(coeffs), h) == s.expand(h**2*(h-1)*(h+2)**2), "exception")
    check(P.subs({t: 1, c: -1, h: 0}).expand() == 0, "exception excluded")
    factors = [c-H[2], c+h**2-h-1, c+(h+1)**3, c+1,
               c**2+c*(h**4-2*h**2+2)-(h**2-1)**3,
               c**2+(3*h+4)*c-(h+1)**3]
    K = s.QQ.frac_field(h)
    common = s.Poly(s.gcd(R, R2), c, domain=K).monic()
    expected = s.prod(f**k for f, k in zip(factors, [1, 1, 1, 6, 2, 2]))
    check(common == s.Poly(expected, c, domain=K), "resultant gcd")
    for i, fac in enumerate(factors):
        basis = [s.rem(v, fac, c) for v in (V, W, U)]
        if i >= 4:
            gb = s.groebner([fac]+basis, a, c, order="lex", domain=K)
            obstruction = P.subs(t, 1) if i == 4 else G
            check(gb.reduce(s.expand(obstruction))[1] == 0, "quadratic obstruction")
            continue
        C = -fac.subs(c, 0)
        poly = s.Poly(s.gcd_list(basis), a, domain=K).monic()
        if i in (1, 3):
            check(poly.rem(s.Poly(G.subs(c, C), a, domain=K)).is_zero and
                  poly.degree() == (1 if i == 1 else 2) and
                  poly == s.Poly(G.subs(c, C)**poly.degree(), a, domain=K), "gate")
            continue
        check(poly.degree() == 1, "unique a")
        A = -poly.as_expr().subs(a, 0)
        sub = {c: C, a: A}
        beta = next(s.factor(-e.subs(B, 0).subs(sub)/e.coeff(B).subs(sub))
                    for e in E if not zero(e.coeff(B).subs(sub)))
        sub[B] = beta
        lval = s.factor(ell.subs(sub))
        if i == 0:
            check(lval == 0, "zero L")
            continue
        D = h**5+11*h**4+35*h**3+41*h**2+16*h+2
        check(zero(A+h**4+3*h**3-h+3) and zero(beta+1/D) and
              zero(lval-2*h**2*(h+2)**6/D), "surviving component")
        check(all(zero(e.subs(sub)) for e in E), "all coefficients")
        check(all(not zero(x.subs(sub)) for x in (gate, P.subs(t, -1))), "gates")
        d = D**5/(h**2*(h+1)**6*(h+2)**6)
        check(zero(2/(beta**4*C**2*lval)-d) and s.gcd(s.numer(d), s.denom(d)) == 1,
              "degree 25 map")
    print("n=0: six factors and constant h checked, degree 25, pole order 11.")


def plus_one():
    P, ell, E = reduce_positive(1)
    curve = c*c-(h+2)**2*c+(h+1)**3
    check(s.discriminant(s.discriminant(curve, c), h) == 9472, "square-free quartic")
    bv = (h+1)**3*(h*h-2*h+2)-(h**4+h**3-h+3)*c
    gv = h**4+h**3+5*h+3-(h**3+h**2+h+3)*c
    def ev(v):
        return s.factor(s.rem(s.expand(v.subs({b: bv, g: gv})), curve, c))
    w = ev(E[0].coeff(B))
    le = ev(ell.coeff(B)*c+ell.subs(B, 0)*w)
    check(all(ev(e.coeff(B)*c+e.subs(B, 0)*w) == 0 for e in E), "all equations")
    gate = s.resultant(P, Q, t)
    check(all(ev(v) != 0 for v in (w, le, gate, P.subs(t, -1))), "generic gates")
    for v, degree, leading in [(w, 8, -1), (le, 15, -2)]:
        terms = [(2*i+k, coeff) for (i, k), coeff in s.Poly(v, c, h).terms()]
        check(max(i for i, _ in terms) == degree and
              sum(x for i, x in terms if i == degree) == leading, "pole test")
    print("n=1: explicit genus-one family, pole order 13. No exhaustiveness claim.")


if __name__ == "__main__":
    minus_one()
    zero_case()
    plus_one()
