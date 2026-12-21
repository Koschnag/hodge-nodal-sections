"""Supplement X. Split-fiber nonics, one transverse test and the graph weights."""
from math import prod
import sympy as sp

from horizontal import check
from plane_periods import A, SEED, intersection, orbit
from split_planes import I, X, lift, sextic

r, s, a, b, z, t = sp.symbols("r s a b z t")


def column(g):
    poly = sp.Poly(g, r, s)
    return sp.Matrix([poly.coeff_monomial(r**k*s**(6-k)) for k in range(7)])


def normal(x, u):
    f = [x[j]**2*(x[j]**3-u*x[j-1]**3-u*x[j-2]**3) for j in range(3)]
    return sp.Matrix.hstack(*(column(l*g) for g in f for l in (r, s)))


def nonic(a0, b0):
    return ((1+a0**3+b0**3)*(a0**3+b0**3+a0**3*b0**3)-9*(a0*b0)**3)


def determinants():
    x = [r, s, -a*r-b*s]
    p, sx = prod(x), sum(v**3 for v in x)
    n = nonic(a, b)
    e = a*b*(a**6+b**6+1-a**3*b**3-a**3-b**3)
    J = normal(x, 5)
    cof = sp.Matrix([(-1)**i*J.extract([j for j in range(7) if i != j], range(6))
                     .det(method="domain-ge") for i in range(7)])
    check(sp.gcd_list(list(cof)).is_number, "rank drops only at isolated points")
    for g, expected in [(p**2, -900*n**2), (sx*p, -5400*e*n), (sx**2, -32400*e**2)]:
        check(sp.expand(cof.dot(column(g))-expected) == 0, "line obstruction")
    # Keep the sextic coefficient free for the double branch calculation.
    det = normal(x, z).row_join(column(p**2)).det(method="domain-ge")
    k = (a*b)**3
    expected = -(z+1)**2*(-z*n+(z-5)*(z+1)*k)*(-z*n+(z-5)*(4*z-2)*k)
    check(sp.expand(det-expected) == 0, "moving normal map")
    check(sp.expand((n+z*e).subs({a: 1, b: t})-(t**3-1)**2*(2+z*t)) == 0,
          "branch diagonal")


def types():
    m, p = sp.symbols("m p")
    sx, px = sum(x**3 for x in X), prod(X)

    def coordinates(f):
        f = sp.expand(f)
        a0, b0 = f.coeff(X[0], 3), f.coeff(px)
        check(sp.expand(f-a0*sx-b0*px) == 0, "binary coordinates")
        return a0*m+b0*p

    for j, L in enumerate(lift()):
        y = L*sp.Matrix(X)
        check(sp.expand(sextic(y)+sextic(X)) == 0, "graph")
        sy, py = coordinates(sum(v**3 for v in y)), coordinates(prod(y))
        form = sp.expand(I*(m*m+sy**2)/2 + 18*p*py)
        if not j:
            check(form == -18*I*p**2, "monomial form")
            continue
        alpha, beta, gamma = (form.coeff(m, 2), form.coeff(m*p), form.coeff(p, 2))
        poly = sp.Poly(gamma*z**2-6*beta*z+36*alpha, z, extension=[I, sp.sqrt(3)])
        check(poly.degree() == 2 and poly.discriminant() != 0, "two distinct parameters")
        check(poly.gcd(sp.Poly(z*(z**3-1)*(z**3+8), z, domain=poly.domain)).degree() == 0,
              "no exceptional parameter")


def obstruction_at(x, y):
    """Compute N and the square test modulo 197^2, on the same six-row chart."""
    prime = 197
    v = [r, s, -x*r-y*s]
    J = normal(v, 5)
    p = prod(v)
    minor = J[1:, :]
    check(minor.det() % prime == 139, "chosen minor")
    raw = minor.inv()*(-column(p**2)[1:, :])

    def mod(value):
        return int(value.p)*pow(int(value.q), -1, prime**2) % (prime**2)

    sol = raw.applyfunc(mod)
    check(all(value % prime == 0 for value in J*sol+column(p**2)), "first lift")
    correction = [r*sol[2*i]+s*sol[2*i+1] for i in range(3)]
    line = [v[i]+t*correction[i] for i in range(3)]
    cubic = sp.expand(sextic(line)).coeff(t, 3)
    term = -cubic/6+sum((correction[i]*v[i-1]*v[i-2])**2 for i in range(3))
    delta = mod(J.row_join(column(term)).det())-5184*(x*y)**6
    return sp.Matrix([nonic(x, y) % prime**2, delta % prime**2])


def transverse():
    x, y, prime = 42, 72, 197
    base = obstruction_at(x, y)
    check(all(v % prime == 0 for v in base), "common zero")
    jac = sp.Matrix.hstack((obstruction_at(x+prime, y)-base)/prime,
                           (obstruction_at(x, y+prime)-base)/prime)
    check(jac.applyfunc(lambda v: v % prime) == sp.Matrix([[194, 41], [138, 55]])
          and jac.det() % prime == 87, "simple zero on the nonic")


def weights():
    roots = SEED+(A[3:]+A[:3], A[6:]+A[:6])
    blocks = [orbit(m) for m in roots]
    planes = set.union(*blocks)
    check(len(planes) == 405, "graph count")
    entries = [sum(intersection(m, n) for n in planes) for m in roots]
    check(entries == [81, 135, 135, 108, 108, 81, 81], "intersection weights")
    signed = [2*v-135 for v in entries]
    check(sum(len(h)*z for h, z in zip(blocks, signed)) == 37179, "twice primitive square")
    check(81+2*324 == 729 and 9*37179 == 334611, "dual curves and total contribution")


if __name__ == "__main__":
    determinants()
    types()
    transverse()
    weights()
    print("Nonic determinants, graph types, transverse zero at 197 and plane weights verified.")
