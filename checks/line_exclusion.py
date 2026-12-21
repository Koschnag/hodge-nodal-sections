"""Exact repeated-mark calculation for Supplement Y. Requires SymPy."""
from math import comb
from sympy import I, Matrix, Poly, QQ, Rational, expand, prod, simplify, symbols
from sympy import gcd_list, groebner, resultant

r, s, a, b = symbols("r s a b")
forms = (r, s, r+s, r+a*s, r+b*s)


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def partitions(n, top):
    if not n:
        yield ()
    for k in range(min(n, top), 0, -1):
        for rest in partitions(n-k, k):
            yield (k,) + rest


def coefficients(f, degree):
    p = Poly(f, r, s)
    return [p.coeff_monomial(r**(degree-j)*s**j) for j in range(degree+1)]


def apolar(m):
    f = prod(x**k for x, k in zip(forms, m))
    for x in forms[:len(m)]:
        f = expand(x.diff(s)*f.diff(r)-x.diff(r)*f.diff(s))
    check(Poly(f, r, s).is_homogeneous, ("homogeneity", m))
    return coefficients(f, 6-len(m))


def five_marks():
    u, v = [expand(x/12) for x in apolar((2, 1, 1, 1, 1))]
    check(u == a**2*b+a**2+a*b**2-3*a*b+a+b**2+b, "first coefficient")
    check(v == 3*a**2*b**2-2*a**2*b+3*a**2-2*a*b**2-2*a*b+3*b**2,
          "second coefficient")
    # Each entry gives the minimal polynomial, the value of b and a root.
    choices = [(a**2+1, (a+1)/2, I), (a**2-2*a+2, 2-a, 1+I),
               (2*a**2-2*a+1, 2*a-1, (1+I)/2)]
    check(expand(resultant(u, v, b)-12*a**2*prod(z[0] for z in choices)) == 0,
          "finite eliminant")
    pairs = set()
    for q, beta, root in choices:
        gb = groebner([u, v, q], b, a, domain=QQ)
        expected = groebner([b-beta, q], b, a, domain=QQ)
        check(gb.polys == expected.polys, ("fiber ideal", q))
        for alpha in (root, root.conjugate()):
            check(expand(q.subs(a, alpha)) == 0, ("root", alpha))
            value = expand(beta.subs(a, alpha))
            check(len({0, 1, alpha, value}) == 4, "distinct finite parameters")
            pairs.add((alpha, value))
    check(len(pairs) == 6, "number of ordered pairs")
    return pairs


def check_weights(alpha, beta):
    marks = [r, s, r+s, r+alpha*s, r+beta*s]
    lhs = r*prod(marks)
    mat = Matrix.hstack(*(Matrix(coefficients(x**6, 6)) for x in marks))
    c, parameters = mat.gauss_jordan_solve(Matrix(coefficients(lhs, 6)))
    check(parameters.rows == 0, "uniqueness")
    c = [simplify(v) for v in c]
    check(expand(lhs-sum(w*x**6 for w, x in zip(c, marks))) == 0, "binary identity")
    product = simplify(prod(c[1:]))
    check(simplify(c[0]**2*product) == Rational(1, 11390625), "weight invariant")
    check(simplify(c[0]**2-4/(10**6*product)) != 0, "two distinct weights")


def main():
    cases = [m for m in partitions(6, 6) if 2 <= len(m) <= 5]
    check(len(cases) == 9, "partition count")
    for m in cases:
        if len(m) == 5:
            check(m == (2, 1, 1, 1, 1), "partition of length five")
            continue
        v = apolar(m)
        check(any(v), ("zero apolar vector", m))
        if len(m) == 4:
            check(Poly(gcd_list(v), a).degree() == 0, ("common root", m))
        else:
            check(all(t.is_Integer for t in v), ("nonconstant", m))
    pairs = five_marks()
    for alpha, beta in pairs:
        check_weights(alpha, beta)
    check(comb(6, 2)*len(pairs)*2*6**4 == 233280, "number of lines")
    print("Nine partitions, six ordered configurations and 233280 repeated-mark lines verified.")


if __name__ == "__main__":
    main()
