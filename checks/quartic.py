"""Supplement F. Exhaustive elimination at the mixed and triple poles."""
import sympy as s
from mixed import B, H, a, b, c, check, eta, g, h, reduce_positive, t


def linearize(P, G, row):
    r0, r1, r2 = row
    K = s.expand(s.exquo(P.subs(t, 1), h+1, h))
    gate = s.resultant(P, (t-1)*(t*t-eta*t+1), t)
    sign = -1 if s.degree(P, t) == 3 else 1
    check(s.expand(gate-sign*(h-1)**2*(h+1)**3*(h+2)*G**2*K) == 0, "pole gate")
    U = s.exquo(2*r0+2*r1+r2, K**2, b, g, a, c, h, B)
    Z = (h-1)*(h+2)*G**2
    V = s.exquo((eta**2-2)*r0+eta*r1+r2, Z, b, g, a, c, h, B)
    W = s.expand(s.exquo(V-U, h-2, h))
    offset = s.exquo(K**2-Z, h-2, h)
    check(s.expand(Z*W-offset*U-(h+1)**2*((eta+2)*r0+r1)) == 0,
          "divided difference at h=2")
    m, k = (2, 0) if sign == -1 else (1, 0)
    # Divisibility by (t-1)^3 forces the indicated coefficient at a triple pole.
    check(s.expand(((m-k-3*s.degree(P, t))*P.subs(t, 1)
                    +6*P.diff(t).subs(t, 1)).subs(h, 2)) == 0, "triple derivative")
    return U, W


def cubic():
    P, lam, row = reduce_positive(0)
    G = a-c+eta
    U, W = linearize(P, G, row)
    pivot = s.expand(U.coeff(B))
    check(s.expand(U.subs(B, 0)+(h+1)**2) == 0,
          "nonzero right side")
    rel = s.expand(pivot*W.subs(B, 0)-W.coeff(B)*U.subs(B, 0))
    check(s.degree(rel, a) == 1 and
          s.expand(rel.coeff(a)+c*(h+1)**2*(h+2)) == 0, "unique a")
    av = s.cancel(-rel.subs(a, 0)/rel.coeff(a))
    beta = s.factor((h+1)**2/pivot.subs(a, av))
    sub = {a: av, B: beta}
    check(s.cancel((row[0]*(h+1)**3-B*(c-H[2])*(c+(h+1)**3)*G**2).subs(sub)) == 0,
          "cubic residual")
    scaled = s.cancel((lam.subs(B, 0)*pivot+lam.coeff(B)*(h+1)**2).subs(a, av))
    check(s.cancel(scaled.subs(c, H[2])) == 0, "excluded L=0")
    check(s.cancel(av.subs(c, -(h+1)**3)+h**4+3*h**3-h+3) == 0,
          "same cubic family")
    print("Cubic linearization and exclusion of every other branch passed.")


def quartic():
    P, lam, eq = reduce_positive(1)
    w = eq[0].coeff(B)
    check(eq[0].subs(B, 0) == -c, "B pivot")
    r0, r1, r2 = [s.expand(w*e.subs(B, 0)+c*e.coeff(B)) for e in eq[1:]]
    G = b+c*eta-g-eta
    U, W = linearize(P, G, [r0, r1, r2])
    M, rhs = s.linear_eq_to_matrix([U, W], [b, g])
    scale = -c*(h+1)
    D = (h+5)*c**2-2*(h+1)*(h+2)*c+(h+1)*(h**2+h+1)
    check(s.expand(M.det()-scale*c*D) == 0, "two linear equations")
    nb = s.exquo(rhs.row_join(M[:, 1]).det(), scale, c, h)
    ng = s.exquo(M[:, 0].row_join(rhs).det(), scale, c, h)
    check(s.expand(s.resultant(D, ng, c)-(h-1)**8*(h+1)**3*(h+2)**6) == 0,
          "no consistent singular pivot")

    # Homogeneous substitution with no unrecorded divisions or factorizations.
    den = c*D
    def clear(f, degree):
        out = s.Poly(0, c, h, domain=s.ZZ)
        v = [s.Poly(x, c, h, domain=s.ZZ) for x in (nb, ng, den)]
        for (i, k), coeff in s.Poly(f, b, g).terms():
            check(i+k <= degree, "degree before clearing")
            out += s.Poly(coeff, c, h, domain=s.ZZ)*v[0]**i*v[1]**k*v[2]**(degree-i-k)
        return out.as_expr()

    curve = c**2-(h+2)**2*c+(h+1)**3
    Gnum = clear(G, 1)
    check(s.rem(clear(P.subs(t, -1), 1), c-h, c) == 0, "c=h impossible")
    check(s.expand((h+1)**2*clear(r0, 3) -
                   c**2*(c-h)**3*(h+2)*Gnum**2*curve) == 0,
          "only the quadratic component remains")
    bv = (h+1)**3*(h*h-2*h+2)-(h**4+h**3-h+3)*c
    gv = h**4+h**3+5*h+3-(h**3+h**2+h+3)*c
    check(s.rem(nb-den*bv, curve, c) == s.rem(ng-den*gv, curve, c) == 0,
          "Cramer solution agrees with the family")
    check(s.rem(den, curve, c) != 0, "generic denominator")
    # Check that B and L are defined and nonzero generically.
    check(s.rem(clear(w, 1), curve, c) != 0, "generic B pivot")
    check(s.rem(clear(s.expand(w*lam.subs(B, 0)+c*lam.coeff(B)), 4), curve, c) != 0,
          "nonzero L")
    print("n=1: both linearizations, exceptional determinant, residual and family verified.")
    print("Use mixed.py as well for direct substitution, open conditions and pole order 13.")


if __name__ == "__main__":
    cubic()
    quartic()
