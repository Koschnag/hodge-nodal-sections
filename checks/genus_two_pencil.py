"""Two genus-two pencils on the one-parameter family. Exact checks only."""
from fractions import Fraction
from itertools import permutations

import sympy as sp

from fermat_five import check
from plane_periods import A, SEED, intersection, orbit

x, y, T, u, v, r = sp.symbols("x y T u v r")
a = 3-u**2
B = x**2-T
f = sp.expand(-4*B**3+a*x**2*B**2+18*a**2*x*B-4*a**3*x**3-27*a**3)
F = sp.Poly(f, x).homogenize(y).as_expr()


def discriminants():
    cubic = v**3-x*v**2+B/a*v-1
    check(sp.cancel(a**3*sp.discriminant(cubic, v)-f) == 0, "root discriminant")
    expected = (-4096*(T**3-27*u**6)**3*(u**2-3)**12*(u**2+1)
                *(16*T**3+27*u**8-216*u**6+486*u**4-729))
    check(sp.expand(sp.discriminant(f, x)-expected) == 0, "branch discriminant")
    check(sp.rem(f.subs({x: r*x, T: r**2*T})-f, r**3-1, r) == 0, "cube-root change")
    print("Cubic and sextic discriminants and parameter scaling verified.")


def transvectant(b, c, k):
    return sp.expand(sum((-1)**i*sp.binomial(k, i)*sp.diff(b, x, k-i, y, i)
                         *sp.diff(c, x, i, y, k-i) for i in range(k+1)))


def ratios():
    # Bound degree in T by 3d/2 for an invariant of coefficient degree d.
    # A coefficient of x^i y^(6-i) has T-degree <= (6-i)/2.
    for (i, j), c in sp.Poly(F, x, y).terms():
        check(2*sp.degree(c, T) <= j, "weight bound")
    form = F.subs(u, 1)
    g = transvectant(form, form, 4)
    h2 = transvectant(form, form, 6)
    h4 = transvectant(g, g, 4)
    h6 = transvectant(transvectant(g, g, 2), g, 4)
    z = T**3
    expected = [5*z-147, 167*z**2-14858*z+315375,
                183*z**3+14595*z**2-1024735*z+15243125]
    for i, (h, target) in enumerate(zip((h2, h4, h6), expected), 1):
        check(sp.Poly(h, T).monic() == sp.Poly(target, T).monic(), "special invariants")
        check(sp.degree(h, T) == 3*i, "exact degree")
    check(all(sp.degree(sp.gcd(h2, h), T) == 0 for h in (h4, h6)), "coprime ratios")
    print("Degrees 2 and 3 of the invariant ratios verified by specialization.")


def automorphisms():
    prime = 41
    poly = sp.Poly(f.subs({u: 1, T: 5}), x)
    roots = [k for k in range(prime) if int(poly.eval(k)) % prime == 0]
    check(roots == [13, 19, 26, 33, 36, 37] and int(poly.LC()) % prime, "six roots")

    def ratio(i, j, k, l):
        return (i-k)*(j-l)*pow((i-l)*(j-k), -1, prime) % prime

    def signature(seq):
        return tuple(ratio(*seq[:3], z) for z in seq[3:])

    good = [seq for seq in permutations(roots) if signature(seq) == signature(roots)]
    check(good == [tuple(roots)], "projective stabilizer")
    print("All 720 branch permutations tested. Trivial projective stabilizer verified.")


def frobenius(p, poly):
    # F_{p^2} = F_p[w] with w^2 = d. Use the norm to test squares.
    d = next(k for k in range(2, p) if sp.legendre_symbol(k, p) == -1)
    def chi(k):
        a = pow(k % p, (p-1)//2, p)
        return a if a != p-1 else -1

    def sign(i, j):
        b = c = 0
        for h in coeffs:
            b, c = (i*b+d*j*c+h) % p, (i*c+j*b) % p
        return chi(b*b-d*c*c)

    coeffs = [int(h) % p for h in poly.all_coeffs()]
    check(coeffs[0] and int(poly.discriminant()) % p, "good reduction")
    n1 = p+1+chi(coeffs[0])+sum(chi(int(poly.eval(i))) for i in range(p))
    n2 = p*p+2+sum(sign(i, j) for i in range(p) for j in range(p))
    a1 = p+1-n1
    a2 = (n2-p*p-1+a1*a1)//2
    P = sp.Poly(x**4-a1*x**3+a2*x**2-p*a1*x+p*p, x)
    return n1, n2, P, a1*a1-4*(a2-2*p)


def endomorphisms():
    poly = sp.Poly(f.subs({u: 2, T: 5}), x)
    rows = [(17, 14, 306, x**4-4*x**3+16*x**2-68*x+289, 88),
            (23, 25, 555, x**4+x**3+13*x**2+23*x+529, 133)]
    for p, n, m, expected, delta in rows:
        n1, n2, P, disc = frobenius(p, poly)
        check((n1, n2, P.as_expr(), disc) == (n, m, expected, delta), "Frobenius data")
        check(P.is_irreducible and not sp.sqrt(P.discriminant()).is_integer,
              "quartic with nonsquare discriminant")
        resultant = sp.resultant(expected, expected.subs(x, r*x), x)
        factors = sp.Poly(resultant, r).factor_list()[1]
        check((sp.Poly(r-1, r), 4) in factors, "diagonal ratios")
        check(all(abs(h.LC()) > 1 for h, _ in factors if h.as_expr() != r-1),
              "off-diagonal ratios are not roots of unity")
    check(not sp.sqrt(88*133).is_integer, "distinct quadratic fields")
    print("Two good reductions at (u,T)=(2,5) and distinct quadratic fields verified.")


def isogeny_test():
    from sympy.polys.matrices import DomainMatrix

    b, slope = sp.symbols("b slope")
    poly = sp.expand(f.subs(u**2, 3-b))
    check(not poly.has(u) and poly.coeff(x, 6) == b-4, "parameter change")
    # z^5 vanishes. A square with nonzero T would require the following to vanish.
    check(sp.expand(4*poly.coeff(x, 6)*poly.coeff(x, 2)-poly.coeff(x, 4)**2
                    -16*(3-b)*T**2) == 0, "nonsquare test")
    check(sp.discriminant(poly.subs(T, 0), x).subs(b, 2) != 0, "fiber at zero")
    # q f_x + h f = f_parameter. Solve simultaneously over Z[b,T].
    def column(w):
        w = sp.expand(w)
        return sp.Matrix([w.coeff(x, i) for i in range(11)])

    m = sp.Matrix.hstack(*(column(x**k*w) for w, count in [(poly.diff(x), 6), (poly, 5)]
                           for k in range(count)))
    n = sp.Matrix.hstack(column(poly.diff(b)), column(poly.diff(T)))
    left, right = DomainMatrix.from_Matrix(m).unify(DomainMatrix.from_Matrix(n))
    solution, denom = left.solve_den(right, method="rref")
    check((left*solution-right.scalarmul(denom)).is_zero_matrix, "Bezout identities")
    data = solution.to_Matrix()
    common = left.domain.to_sympy(denom)
    discr = (T**3+27*(b-3)**3)*(16*T**3+27*b**3*(b-4))
    # Row j gives the coefficient of x^5 in (x^j q) mod f, divided by LC(f).
    coeff = 2*b*(b-4)*discr
    entries = []
    for k in (0, 1):
        col = [data[5, k], data[4, k], data[3, k]-data[5, k]*poly.coeff(x, 4)/(b-4)]
        entries.append([sp.cancel(v*coeff/((b-4)*common)) for v in col])
    A, B1, C = [entries[0][i]+slope*entries[1][i] for i in range(3)]
    expected = 3*(b-4)*discr*(3*T*(b-4)*slope**2-4*T**2*slope-27*b*(b-3))
    check(sp.expand(A*C-B1**2-expected) == 0, "rank-drop directions")
    h = 2*T/(3*(b-4))
    g = (4*T**3+81*b*(b-3)*(b-4))/(9*T*(b-4)**2)
    check(sp.cancel((slope-h)**2-g-expected/(9*T*(b-4)**2*discr)) == 0, "two slopes")
    invariant = sp.factor((g.diff(b)+h*g.diff(T))/g-2*h.diff(T))
    target = -(8*T**3+81*b**3-162*b**2-1620*b+3888)/((b-4)*(4*T**3+81*b*(b-3)*(b-4)))
    check(sp.cancel(invariant-target) == 0 and sp.cancel(invariant.diff(T)) != 0,
          "fractional-linear recovery of T cubed")
    print("Rank-drop slopes and fractional-linear recovery of T cubed verified.")


def trace_filter():
    # The discriminant double cover and the branch-sextic residue extension.
    rho = sp.Symbol("rho")
    k = u**3+9*u
    second = (k*rho-T)/rho**2
    check(sp.cancel((2*second*rho-k)**2-(k*k-4*T*second)) == 0, "deck involution")
    z = 2*r+1/r**2
    value = (4-a)*r**2+(4-2*a)/r+1/r**4
    check(sp.cancel(f.subs({x: z, T: value})) == 0, "branch parametrization")
    num, den = sp.fraction(sp.cancel(value))
    check((sp.degree(num, r), sp.degree(den, r)) == (6, 4)
          and sp.gcd(num, den) == 1, "degree six")
    cubic = v**3-z*v**2+(z**2-value)/a*v-1
    check(sp.cancel(cubic-(v-r)**2*(v-1/r**2)) == 0, "generic double root")
    print("Third sign, repeated-root map and degree-six branch extension verified.")


def low_degree_attempts():
    b = (12-a)/12
    R = T-b*x**2
    P, Q = x*(x**3+216), x**6-540*x**3-5832
    check(sp.expand(f-4*R**3+a**2*P*R/12-a**3*Q/216) == 0, "depressed cubic")
    check(sp.expand(sp.discriminant(f, T)-16*a**6*(x**3-27)**3) == 0, "exceptional values")
    check(sp.expand(f.subs(x, 3)-(4*T-15*a-36)*(T+3*a-9)**2) == 0,
          "exceptional roots")
    check(sp.resultant(P, Q, x) != 0 and sp.cancel((u**3+9*u)/b-12*u) == 0,
          "nonzero resultant specialization and center")
    w = 3*(x+6)/(x-3)
    c = -27/(x-3)**2
    second = b*w**2+c*(T-b*x**2)
    num, den = sp.fraction(sp.cancel(second))
    check(sp.degree(num, x) == sp.degree(den, x) == 2 and num.subs(x, 3) != 0
          and sp.cancel(second-(3*(u**2+9)*(x**2+3*x+9)-27*T)/(x-3)**2) == 0,
          "quadratic abscissa")
    check(sp.cancel(f.subs({x: w, T: second}, simultaneous=True)-c**3*f) == 0,
          "coupled branch signs")
    d = (u**3+9*u)**2-4*T*second
    check(sp.expand(sp.discriminant(d.subs(x, 0), T)-48*a*(u**2+9)**2) == 0,
          "third sign remains free")
    print("Ratio-only obstruction and a quadratic candidate with free third sign verified.")


def split_control():
    old = set().union(*(orbit(t) for t in SEED+(A[3:]+A[:3], A[6:]+A[:6])))
    check(len(old) == 405, "split cycle")
    pairings = []
    for scalar in (2, 3):  # i and -i at the chosen place over five
        graph = tuple(scalar if i % 4 == 0 else 0 for i in range(9))
        pairings.append(sum(intersection(graph, z) for z in old)-Fraction(405, 6))
    check(pairings == [Fraction(27, 2), -Fraction(27, 2)], "opposite projected pairings")
    check(3*sum(pairings) == 0, "all six scalar branches")
    print("Split graph pairings 27/2 and -27/2 and their cancellation verified.")


if __name__ == "__main__":
    discriminants()
    ratios()
    automorphisms()
    endomorphisms()
    isogeny_test()
    trace_filter()
    low_degree_attempts()
    split_control()
