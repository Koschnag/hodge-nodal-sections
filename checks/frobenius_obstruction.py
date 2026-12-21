"""Supplement G. Direct counts without logarithms, then exact local checks.

Only the finite arithmetic is certified here. See the note for the quotient,
comparison, Newton polygon, and correspondence arguments.
"""
from fractions import Fraction
from math import comb

import sympy as sp


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def count(p, r):
    # Represent a+b*u by a+p*b, u^2=nu. For r=1 only the prime field is used.
    q = p**r
    nu = next(k for k in range(2, p) if pow(k, (p-1)//2, p) == p-1)
    lo = [k % p for k in range(q)]
    hi = [k // p for k in range(q)]

    def mul(x, y):
        return ((lo[x]*lo[y]+nu*hi[x]*hi[y]) % p +
                p*((lo[x]*hi[y]+hi[x]*lo[y]) % p))

    def sub(x, y):
        return (lo[x]-lo[y]) % p+p*((hi[x]-hi[y]) % p)

    def inv(x):
        den = pow((lo[x]**2-nu*hi[x]**2) % p, -1, p)
        return (lo[x]*den) % p+p*((-hi[x]*den) % p)

    nz = range(1, q)
    inverse = [0]+[inv(x) for x in nz]
    check(all(mul(x, inverse[x]) == 1 for x in nz), "inverses")
    # Histograms for triples with sum 0 or 1, indexed by product.
    hist = [[0]*q for _ in range(2)]
    for x in nz:
        for y in nz:
            xy = mul(x, y)
            z = sub(sub(0, x), y)
            if z:
                hist[0][mul(xy, z)] += 1
            z = sub(z, p-1)
            if z:
                hist[1][mul(xy, z)] += 1
    check(sum(hist[0]) == (q-1)*(q-2), "sum-zero mass")
    check(sum(hist[1]) == (q-1)**2-(q-2), "sum-one mass")
    scale = [mul(mul(x, x), x) for x in inverse]
    # Scaling by the inverse of a nonzero sum scales the product by its cube.
    def triples(total, prod):
        return hist[1][mul(prod, scale[total])] if total else hist[0][prod]
    n = 0
    for u in range(q):
        v = sub(10 % p, u)
        n += sum(triples(u, y)*triples(v, inverse[y]) for y in nz)
    boundary = sum((-1)**(i+1)*comb(6, i)*(q**(5-i)-1)//(q-1)
                   for i in range(1, 6))
    ambient = sum(q**i for i in range(5))
    check(ambient-boundary == q**4-5*q**3+10*q**2-10*q+5, "boundary")
    return n, n+boundary-ambient


def valuation(x, p):
    check(x != 0, "zero coefficient")
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n


def local(p, expected):
    counts = [count(p, r) for r in (1, 2)]
    A, B = [v for _, v in counts]
    print(f"p={p}, (open count, primitive trace)={counts}", flush=True)
    check((A, B) == expected, "comparison with archived traces")
    s = p*p
    a = A-s
    twice_c = s*s+a*a-B
    check(twice_c < 0 and twice_c % 2 == 0, "determinant sign test")
    c = twice_c//2
    coeffs = [1, -a, c, -a*s*s, s**4]
    check([valuation(k, p) for k in coeffs] == [0, 0, 1, 4, 8], "Newton vertices")
    x = sp.Symbol("x")
    f = sp.Poly.from_list(coeffs, gens=x, modulus=41)
    X = sp.Poly(x, x, modulus=41)
    check(f.eval(s) != 0 and f.gcd(f.diff()).degree() == 0, "separable quintic")
    if p == 17:
        # A reducible quartic must have a factor of degree one or two.
        y = X
        for _ in range(2):
            y = (y**41).rem(f)
        check(f.gcd(y-X).degree() == 0, "irreducible quartic")
    else:
        quad = X**2+11*X-4
        check(f == (X+10)*(X+16)*quad, "two linear factors")
        check(all(quad.eval(i) != 0 for i in range(41)), "irreducible quadratic")
    print(f"quartic={coeffs}, negative-sign numerator={twice_c}, slopes 0,1,2,3,4")


def projector_test():
    a, b = sp.symbols("a b")
    tr = a+4*b
    J = sp.expand(5*(a*a+4*b*b)-tr*tr)
    h1, h4 = a-tr/5, b-tr/5
    delta = sp.cancel(5*(h1**3+4*h4**3)/(3*(h1*h1+4*h4*h4)))
    check(sp.expand(J-4*(a-b)**2) == 0 and delta == a-b, "two-eigenvalue reconstruction")
    check(sp.expand((tr-delta)/5-b) == 0, "multiplicity four")
    check(Fraction(5*(7**2+4*3**2)-(7+4*3)**2) == 64, "positive model")


if __name__ == "__main__":
    local(17, (154, 219794))
    local(31, (637, 1727237))
    projector_test()
    print("Both point counts, local splitting types and trace identities passed.")
