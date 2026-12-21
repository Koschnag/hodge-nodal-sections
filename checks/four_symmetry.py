"""Supplement M. Necessary Gram identities and a square test over Q."""
import sympy as sp

m, y, z, k, a, b, c, d, p, q, r, t = sp.symbols("m y z k a b c d p q r t")
R = sp.Rational


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def entries(a, b, c, d, k):
    A = (4-a**2)/12
    B = (5*m-R(7, 6)*a*b-2*b*c)/2
    C = (20*m**3-k*m*y*z/3-2*b*d)/2
    D = -k*y*z/8-2*c*d+b**2/4
    E = (15*m**4+k*y*z*m**2/2-d**2)/2
    F = 4*m**6+y**6+z**6-k*m**4*y*z
    return sp.Matrix([[A, B, C], [B, D, E], [C, E, F]])


def identities():
    # Power sums on the centered four-space and the product of the shifts.
    x = sp.symbols("x0:3")
    X = (*x, -sum(x))
    powers = [sum(u**j for u in X) for j in range(7)]
    ps = 3*p*r/4+q**2/3-p**3/8
    prod4 = m**4-m**2*p/2+m*q/3+p**2/8-r/4
    sub = {p: powers[2], q: powers[3], r: powers[4]}
    for f in (5*p*q/6-powers[5], ps-powers[6], prod4-sp.prod(m+u for u in X)):
        check(sp.expand(f.subs(sub)) == 0, "Newton identities")
    target = ps+5*m*p*q+15*m**2*r+20*m**3*q+15*m**4*p+4*m**6+y**6+z**6-k*y*z*prod4
    std = (a**2*ps+2*a*b*5*p*q/6+b**2*r+2*a*(c*p+d)*r
           + 2*b*(c*p+d)*q+(c*p+d)**2*p-(a*q+b*p)**2/4)
    h = sp.Matrix([q, p, 1])
    residual = target-std-(h.T*entries(a, b, c, d, k)*h)[0]
    extra = ((3*(1-a**2)/4-2*a*c)*p*r+((a**2-1)/8-c**2)*p**3
             + (15*m**2+k*y*z/4-b**2-2*a*d)*r)
    check(sp.expand(residual-extra) == 0, "all coefficients")
    check(sp.factor((8*c**2-a**2+1).subs(c, 3*(1-a**2)/(8*a))
                    -(a**2-1)*(a**2-9)/(8*a**2)) == 0, "two branches")
    # At coefficient zero the diagonal six cubics are a genuine solution.
    gram = entries(sp.S.One, 3*m, sp.S.Zero, 3*m**2, sp.S.Zero)
    columns = sp.Matrix([[R(1, 2), 3*m/2, 2*m**3], [0, 0, y**3], [0, 0, z**3]])
    check((gram-columns.T*columns).applyfunc(sp.expand).is_zero_matrix, "Fermat control")
    check(sp.expand(gram.det()) == 0, "Fermat square")


def jets(g, n):
    # Coefficients of sqrt(g(t+h))/sqrt(g(t)) equal H_j(t)/g(t)^j.
    H = [sp.S.One]
    for j in range(n):
        H.append(sp.expand((g*H[j].diff(t)+(R(1, 2)-j)*g.diff(t)*H[j])/(j+1)))
    return H


def test_branch(value):
    a0 = sp.Integer(value)
    c0 = 3*(1-a0**2)/(8*a0)
    d0 = (15*m**2+k*y*z/4-b**2)/(2*a0)
    G = entries(a0, b, c0, d0, k)
    # b=u*m. At m=0 the determinant has a simple zero at y=0, z=1.
    slope = G.subs({b: 0, m: 0, z: 1}).det().diff(y).subs(y, 0)
    check(sp.expand(slope+G[0, 0]*k*(1+2*c0/a0)/8) == 0 and slope != 0, "simple zero")
    # If a y or z coefficient survives in b, keep just that free variable.
    Gr = G.subs({m: 1, y: 0, z: 0, b: t})
    g = sp.expand(Gr.det())
    Q = sp.expand(Gr[:2, :2].det())
    print("branch", value, "Q =", sp.factor(Q))
    if value == 1:
        check(sp.expand(Q+5*(t-3)*(2*t-15)/36) == 0, "first minor")
        g0 = sp.cancel(g/(t-3)**2)
        check(g0.is_polynomial(t) and g0.subs(t, 3) == -R(640, 9), "double root")
        check(jets(g0, 4)[4].subs(t, 3) == -R(52658750, 27), "quartic jet")
        return
    check(sp.expand(Q+(19*t**2-135*t+300)/36) == 0, "second minor")
    check(sp.gcd(g, g.diff(t)) == 1, "simple roots")
    H = jets(g, 5)

    def poly(s):
        return sp.Poly(s, t, domain=sp.QQ)

    def remainder(j):
        coeff = sum(H[i]*H[j-i] for i in range(j-4, 5))
        return (poly(coeff)-poly(g)**(j-1)*poly(g.diff(t, j)/sp.factorial(j)))*poly(g)**(8-j)

    h5 = poly(H[5])
    obstruction = remainder(6)*poly(Q.diff(t, 2)/2)-remainder(8)*poly(Q)
    check(h5.degree() == 30 and sp.gcd(h5, obstruction).is_one, "coprime constraints")
    print("degrees", h5.degree(), obstruction.degree(), "gcd 1")


if __name__ == "__main__":
    identities()
    test_branch(1)
    test_branch(3)
    print("Newton identities, Fermat control and both square obstructions passed.")
