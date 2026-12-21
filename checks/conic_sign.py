"""Supplements L and Z. Verify the conic chart and the sign of its symmetry action."""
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


def plucker(t):
    a, e, d, c, g, f, i, h = t
    return (g*h-f*i)/(a*c-e)


def symbolic():
    q = sp.symbols("a e d c g f i h")
    l, m = sp.symbols("l m")
    z, delta2, orientation = functions(q)
    for act, sign in ((endpoint, 1), (blocks, 1), (flip, -1), (last, -1)):
        check(all(sp.cancel(x-y) == 0 for x, y in zip(q, act(act(q)))), "involution")
        factor = -1 if act in (blocks, last) else 1
        check(sp.cancel(plucker(act(q))-factor*plucker(q)) == 0, "Plucker action")
        r, s, t = functions(act(q))
        check(sp.cancel(t-sign*orientation) == 0, "orientation")
        if act is blocks:
            check(sp.cancel(r+z/delta2) == sp.cancel(s-1/delta2) == 0, "pair exchange")
    check(sp.cancel(l**3*plucker(diagonal(q, l, m))-plucker(q)) == 0, "diagonal ratio")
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


    # The endpoint involution is free on these tuples. For each sign this
    # leaves 144 conics, in groups of twelve over a common (d, q).
    for sign in (-1, 1):
        chosen = [t for t in result if result[t] == sign]
        check(all(endpoint(t) != t and result[endpoint(t)] == sign for t in chosen),
              "endpoint pairs")
        counts = Counter((t[2], plucker(t)) for t in chosen)
        check(len(counts) == 12 and set(counts.values()) == {24}, "images of conics")


def character_sizes():
    # Coefficient orbits under i -> 1002-i in the padded polynomial.
    sizes = {}
    for phase in (0, 3):
        for sign in (-1, 1):
            sizes[phase, sign] = sum(
                1 for j in range(329) for i in range(502)
                if (i-3*j) % 6 == phase and (i < 501 or (-1)**j == sign))
    check(sizes == {(0, -1): 27636, (0, 1): 27472,
                    (3, -1): 27471, (3, 1): 27636}, "character sizes")
    check(24048//24 == 1002 and 7884//24 == 328, "bidegree")


if __name__ == "__main__":
    symbolic()
    orbit()
    character_sizes()
    archive = Path(__file__).resolve().parents[1]/"archive"/"continuation"/"exhibits"
    out = subprocess.check_output([sys.executable, "-B", "Gerader-Kegelschnitt-Bottintegral.py"],
                                  cwd=archive, text=True)
    check(out.count("[7884, 24048, 6768, 54864]") == 2, "two localization checks")
    for source, marker in (("Chern-Projektivbuendelformel.py", "ORDINARY_CHERN_OK 7884 24048"),
                           ("Intrinsische-Kegelschnittkarte.py", "Jacobian determinant mod17")):
        out = subprocess.check_output([sys.executable, "-B", source], cwd=archive, text=True)
        check(marker in out, source)
    print("576 ordered conics, Plucker actions, character sizes and degree bounds verified.")
