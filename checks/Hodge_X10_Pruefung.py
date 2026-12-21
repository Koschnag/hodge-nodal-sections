#!/usr/bin/env python3
"""Exakte Kontrollen zur Notiz 'Was ein Knotenschnitt nachweist'.

Python ab 3.10 mit SymPy und NumPy. Aufruf: python3 Hodge_X10_Pruefung.py
Mit --alle-bloecke werden die 16 Paritätsblöcke einzeln geprüft.
Mit --ohne-matrix laufen nur Polynom-, Diskriminanten- und Zahlenprüfungen.

Kein Nachweis einer invarianten primitiven Fläche und kein allgemeiner
Hodge-Beweis. Für die geometrischen Argumente siehe die Forschungsnotiz.
"""
import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod

import sympy as sp

PRIME = 101
DEGREE = 15


def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def surface():
    x = sp.symbols("x0:3 y0:3")
    def triple(xs):
        a, b, c = [u**2 for u in xs]
        return a+b+c, prod(xs), a*a+b*b+c*c-a*b-b*c-c*a

    q, P, A = triple(x[:3])
    r, Q, B = triple(x[3:])
    g = (q+2*r, P-3*Q, B-2*A)
    F = sum(a**6 for a in x) - 10*prod(x)
    check(sp.expand(F-(g[0]*A+g[1]*(3*P-Q)+g[2]*r)) == 0, "Sextikidentität")
    check(all(sp.expand(f.xreplace({x[0]: x[1], x[1]: x[0]})-f) == 0 for f in g),
          "Transposition")
    L = PRIME*sum((i+1)*v for i, v in enumerate(x))
    moved = (g[0], g[1]+L*r, g[2]-L*(3*P-Q))
    check(sp.expand(F-(moved[0]*A+moved[1]*(3*P-Q)+moved[2]*r)) == 0,
          "Sextikidentität bei L ungleich null")
    check(all(sp.Poly(a-b, *x, modulus=PRIME).is_zero for a, b in zip(moved, g)),
          "Identische Reduktion der Gleichungen")
    print("Beide Einbettungsidentitäten, Transposition bei L=0 und Reduktion überprüft.")
    # Die eindeutige Quadrik reduziert die Gruppe auf diese 576 Elemente.
    # Projektive Normierung mit erstem Vorzeichen +1. Nach dem kubischen
    # Vergleich ist L(gx) = epsilon*L(x) notwendig (siehe Forschungsnotiz).
    identity = tuple(range(6))
    coeff = tuple(range(1, 7))
    found, tested = [], 0
    for first in permutations(range(3)):
        for second in permutations(range(3, 6)):
            perm = first + second
            for tail in product((-1, 1), repeat=5):
                signs = (1,) + tail
                if prod(signs) != 1:
                    continue
                tested += 1
                eps = prod(signs[:3])
                if all(signs[i]*coeff[i] == eps*coeff[perm[i]] for i in identity):
                    found.append((perm, signs))
    check(tested == 576 and found == [(identity, (1,)*6)], "Stabilisator")
    print("576 normierte Möglichkeiten, nur die projektive Identität bleibt.")
    return x, g


def characteristic_zero():
    U, V, s = sp.symbols("U V s")
    cubic = 8*((U+V)**2*(U-2*V) - 9*(-U/2+s*V)**2*(-U/2-2*s*V))
    simple = sp.rem(sp.expand(cubic), s**2-2, s)
    target = 17*U**3-240*U*V**2+(288*s-16)*V**3
    check(sp.expand(simple-target) == 0, "Kubik")
    delta = sp.rem(sp.discriminant(target.subs(V, 1), U), s**2-2, s)
    check(delta == 71912448*s-356389632, "Diskriminante")
    check(all(r*r != 8*t*t for r in (1, 2) for t in (1, 2)), "Rand")
    print("Diskriminante für s²=2:", delta, "(ungleich null für beide Vorzeichen)")


def chern_numbers():
    h = sp.Symbol("h")
    for label, degrees in (("T", (3, 3, 6)), ("S", (2, 3, 4))):
        normal = sp.series(prod(1+a*h for a in degrees)/(1+6*h), h, 0, 3).removeO()
        c1, c2 = (normal.coeff(h, i) for i in (1, 2))
        d = prod(degrees)
        n = d*(49-7*c1+c2)
        norm = d*c2-sp.Rational(d*d, 6)
        check(n == 864 and norm == (0 if label == "T" else 96), "Schnittzahlen")
        print(f"{label}: Grad {d}, c1={c1}h, c2={c2}h², Knoten {n}, primitives Quadrat {norm}")


@lru_cache(maxsize=None)
def monomials(n, d):
    if n == 1:
        return ((d,),)
    return tuple((i,)+u for i in range(d+1) for u in monomials(n-1, d-i))


def parity(a):
    # Die beiden Reste r und r+(1,1,1,1,1,1) modulo zwei gehören zusammen.
    bitmask = sum((k % 2) << i for i, k in enumerate(a))
    return min(bitmask, 63-bitmask)


def orbit(key):
    # Permutationen innerhalb der beiden Tripel erhalten das Ideal.
    r = sum((key >> i) & 1 for i in range(3))
    t = sum((key >> i) & 1 for i in range(3, 6))
    return min((r, t), (3-r, 3-t))


def jacobian_ideal(x, g):
    jac = sp.Matrix(g).jacobian(x)
    minors = [jac[:, list(I)].det() for I in combinations(range(6), 3)]
    result = []
    for expr in list(g)+minors:
        f = sp.Poly(expr, *x, domain=sp.ZZ)
        terms = [(a, int(b) % PRIME) for a, b in f.terms() if int(b) % PRIME]
        if not terms:
            continue
        check(len({sum(a) for a, _ in terms}) == 1, "Homogenität")
        check(len({parity(a) for a, _ in terms}) == 1, "Paritäten")
        result.append(terms)
    return result


def rank_block(polys, cols, degree, p):
    import numpy as np
    # Alle Einträge liegen vor jeder Multiplikation in [0,100].
    # Die Produkte sind höchstens 10.000 und passen in int16.
    check(p == 101, "Datentyp nur für die gewählte Primzahl geprüft")
    addr = {a: i for i, a in enumerate(cols)}
    rows = []
    for terms in polys:
        first = terms[0][0]
        if sum(first) > degree:
            continue
        for b in monomials(6, degree-sum(first)):
            if tuple(u+v for u, v in zip(first, b)) not in addr:
                continue
            row = np.zeros(len(cols), dtype=np.int16)
            for a, c in terms:
                row[addr[tuple(u+v for u, v in zip(a, b))]] = c
            rows.append(row)
    M = np.array(rows)
    k = 0
    for j in range(len(cols)):
        nz = np.flatnonzero(M[k:, j])
        if not len(nz):
            continue
        pivot = k+int(nz[0])
        M[[pivot, k]] = M[[k, pivot]]
        M[k, j:] = (M[k, j:]*pow(int(M[k, j]), -1, p)) % p
        rest = k+nz[1:]
        if len(rest):
            M[rest, j:] = (M[rest, j:]-M[rest, j, None]*M[None, k, j:]) % p
        k += 1
    return k


def check_rank(x, g, all_blocks):
    polys = jacobian_ideal(x, g)
    groups = defaultdict(list)
    for m in monomials(6, DEGREE):
        groups[parity(m)].append(m)
    check(len(groups) == 16, "Zahl der Paritätsblöcke")
    known = {}
    total = 0
    for key, cols in groups.items():
        name = key if all_blocks else orbit(key)
        if name not in known:
            r = rank_block(polys, cols, DEGREE, PRIME)
            print(f"Block {name}: Rang {r} von {len(cols)}", flush=True)
            known[name] = r
        check(known[name] == len(cols), "Block nicht vollen Ranges")
        total += known[name]
    check(total == comb(DEGREE+5, 5) == 15504, "Gesamtrang")
    print(f"Grad {DEGREE} modulo {PRIME}: Rang {total} von 15504. Kein projektiver singulärer Punkt.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alle-bloecke", action="store_true")
    parser.add_argument("--ohne-matrix", action="store_true")
    args = parser.parse_args()
    X, G = surface()
    characteristic_zero()
    chern_numbers()
    if not args.ohne_matrix:
        check_rank(X, G, args.alle_bloecke)
