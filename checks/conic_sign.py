"""Supplement L. Verify the conic chart and the sign of its symmetry action."""
from collections import Counter
from itertools import product
from pathlib import Path
import subprocess
import sys

import sympy as sp


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def functions(q):
    a, e, d, c, g, f, i, h = q
    delta = d*e*c/a
    z = d*(e-a*c)*(f*i-h*g)/a**2
    return z, delta**2, z*(1-1/delta**2)


def endpoint(q):
    a, e, d, c, g, f, i, h = q
    return a, a*c, d, e/a, a*f, g/a, a*h, i/a


def blocks(q):
    a, e, d, c, g, f, i, h = q
    return e*c/d**2, a*c/d**2, 1/d, 1/c, g*c/d**2, f/c, i*c/d**2, h/c


def diagonal(q, l, m):
    a, e, d, c, g, f, i, h = q
    n = 1/(l**2*m)
    return a, l*e, l*d, l*c, m*g, m*f, n*i, n*h


def flip(q):
    a, e, d, c, g, f, i, h = q
    return a, e, -d, c, g, f, i, h


def last(q):
    a, e, d, c, g, f, i, h = q
    return a, e, d, c, i, h, g, f


def symbolic():
    q = sp.symbols("a e d c g f i h")
    l, m = sp.symbols("l m")
    z, delta2, orientation = functions(q)
    for act, sign in ((endpoint, 1), (blocks, 1), (flip, -1), (last, -1)):
        check(all(sp.cancel(x-y) == 0 for x, y in zip(q, act(act(q)))), "involution")
        r, s, t = functions(act(q))
        check(sp.cancel(t-sign*orientation) == 0, "orientation")
        if act is blocks:
            check(sp.cancel(r+z/delta2) == sp.cancel(s-1/delta2) == 0, "pair exchange")
    r, s, t = functions(diagonal(q, l, m))
    check(sp.cancel(r-z) == 0 and sp.cancel(s-l**6*delta2) == 0, "diagonal")
    a, e, d, c, g, f, i, h = q
    w, E, T, P = 1/a, e/a, d*d/a, g*i/a**2
    r, t = a*f/g, a*h/i
    check(sp.cancel(z-P*d*(E-c)*(r-t)) == 0, "moment lift")
    rad = P**2*(T/w)*(E-c)**2*((r+t)**2-4*r*t)*(1-w/(T*E**2*c**2))**2
    check(sp.cancel(orientation**2-rad) == 0, "square")


# Elements of F_17[v]/(v^2-3). Only the tiny chart orbit needs this class.
class K:
    def __init__(self, a, b=0):
        self.a, self.b = a % 17, b % 17

    def __hash__(self):
        return hash((self.a, self.b))

    def __eq__(self, other):
        return isinstance(other, K) and (self.a, self.b) == (other.a, other.b)

    def __mul__(self, x):
        if isinstance(x, int):
            x = K(x)
        return K(self.a*x.a+3*self.b*x.b, self.a*x.b+self.b*x.a)

    __rmul__ = __mul__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, x):
        return K(self.a-x.a, self.b-x.b)

    def __rsub__(self, x):
        return K(x)-self

    def __pow__(self, n):
        if n < 0:
            s = pow((self.a**2-3*self.b**2) % 17, -1, 17)
            return K(s*self.a, -s*self.b)**(-n)
        y = K(1)
        for _ in range(n):
            y = y*self
        return y

    def __truediv__(self, other):
        return self*other**(-1)

    def __rtruediv__(self, other):
        return other*self**(-1)


def orbit():
    mark = tuple(map(K, (9, 2, 2, 1, 12, 3, 15, 6)))
    roots = [K(a, b) for a, b in product(range(17), repeat=2) if K(a, b)**6 == K(1)]
    check(len(roots) == 6 and pow(3, 8, 17) == 16, "extension")
    z, d2, o = functions(mark)
    print("z, delta squared, orientation mod 17", z.a, d2.a, o.a)
    check(o != K(0) and o.b == 0, "unit at the mark")
    result = {}
    for l, m in product(roots, repeat=2):
        for bits in product(range(2), repeat=4):
            q = mark
            for bit, action in zip(bits, (endpoint, blocks, flip, last)):
                if bit:
                    q = action(q)
            q = diagonal(q, l, m)
            s = (-1)**sum(bits[2:])
            check(functions(q)[2] == s*o, "sign")
            check(q not in result, "distinct tuples")
            result[q] = s
    check(Counter(result.values()) == {-1: 288, 1: 288}, "orbit")
    check(len({q[2] for q in result}) == 12, "distinct d-values")
    check(2*12*7884//576 == 328, "quotient degree bound")


if __name__ == "__main__":
    symbolic()
    orbit()
    archive = Path(__file__).resolve().parents[1]/"archive"/"continuation"/"exhibits"
    out = subprocess.check_output([sys.executable, "-B", "Gerader-Kegelschnitt-Bottintegral.py"],
                                  cwd=archive, text=True)
    check(out.count("[7884, 24048, 6768, 54864]") == 2, "two localization checks")
    print("All 576 chart images, signs and the numerical degree bound verified.")
