"""Local second-order sections over two or three coincident graph points."""
import sympy as sp

from fermat_five import check

l, T = sp.symbols("l T")


def order(q):
    num, den = sp.cancel(q).as_numer_denom()

    def lowest(v):
        return min(j for (j,), _ in sp.Poly(v, l).terms())

    return lowest(num)-lowest(den) if num else sp.oo


def example(m):
    roots = [j*l for j in range(m)]
    polynomial = sp.prod(T-x for x in roots)
    h = sum(T**j for j in range(m))
    dt, ddt = polynomial.diff(T), polynomial.diff(T, 2)
    a = [sp.cancel(h.subs(T, x)/dt.subs(T, x)) for x in roots]
    u = [sp.cancel((h.diff(T).subs(T, x)*v-ddt.subs(T, x)*v**2/2)/dt.subs(T, x))
         for x, v in zip(roots, a)]
    # Transverse velocities intentionally violate the gluing condition.
    b = [j**(m-1) for j in range(m)]
    matrix = sp.Matrix([[x**j for x in roots] for j in range(m)])
    rhs = sp.Matrix([0]+[-j*sum(x**(j-1)*v*w for x, v, w in zip(roots, a, b))
                         for j in range(1, m)])
    c = list((matrix.inv()*rhs).applyfunc(sp.cancel))
    check(min(map(order, a)) == 1-m and min(map(order, u)) == 1-2*m, "pole exponents")
    check(min(map(order, c)) >= -m, "transverse bound")
    coeff = matrix.inv()*sp.Matrix(b)
    check(min(map(order, coeff)) < 0 and h.subs(T, 0) != 0, "nonintegral interpolation")
    # Check all polarized power sums through degree 2m+2, beyond the generator range.
    for j in range(2*m+3):
        pure = 0
        mixed = 0
        first = 0
        for x, v, w, y, z in zip(roots, a, b, u, c):
            if j:
                first += j*x**(j-1)*v
                pure += j*x**(j-1)*y
                mixed += j*x**(j-1)*v*w
            if j > 1:
                pure += sp.binomial(j, 2)*x**(j-2)*v**2
            mixed += x**j*z
        check(all(order(q) >= 0 for q in (first, pure, mixed)), "regular traces")
        check(not j < m or sp.cancel(mixed) == 0, "prescribed mixed moments")
    if m == 2:
        # (t1-t0)^2 times (z1-z0)^2 equals the squared mixed difference.
        first_disc = sp.cancel(2*l*(a[1]-a[0]))
        check(first_disc.subs(l, 0)*(b[1]-b[0])**2 == 4, "third-order obstruction")
    print(f"{m} branches, second-order pole bound {2*m-1} attained, regular moments verified.")


if __name__ == "__main__":
    example(2)
    example(3)
    print("Both local second-order tests and failure of integral interpolation verified.")
