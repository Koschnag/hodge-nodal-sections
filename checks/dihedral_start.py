"""Generate and check the dihedral cubic system. No search is run."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import factorial, prod
import json
import sys

import sympy as sp

from gram_witness import need


def monomials(d):
    return [tuple(t.count(i) for i in range(6))
            for t in combinations_with_replacement(range(6), d)]


def weight(e):
    return sum(i*k for i, k in enumerate(e[2:], 1)) % 5


def reflect(e):
    return e[:2]+e[2:][::-1]


def moving(e):
    return sum(e[2:])


def target():
    # Coordinates are (r, v, y1, y2, y3, y4). Use a circulant for the product.
    r, v, *y = sp.symbols("r v y1 y2 y3 y4")
    w = [r]+y
    norm = sp.Matrix(5, 5, lambda i, j: w[(i-j) % 5]).det(method="domain-ge")
    out = Counter({e: int(c) for e, c in sp.Poly(v**6-10*v*norm, r, v, *y).terms()})
    for e in monomials(6):
        if not e[1] and weight(e) == 0:
            out[e] += 5*factorial(6)//prod(factorial(i) for i in e)
    need(all(weight(e) == 0 and out[e] == out[reflect(e)] for e in out), "target action")
    need(out[4, 0, 1, 0, 0, 1] == 150 and out[3, 1, 1, 0, 0, 1] == 50, "quartic")
    for e in [(1, 2, 0, 0), (2, 0, 1, 0)]:
        need(out[(3, 0)+e] == 300 and out[(2, 1)+e] == -50, "cubic")
    return out


def system():
    rhs = target()
    forms = {}
    for name, j in zip("ABCD", (0, 0, 1, 2)):
        forms[name] = {e: name+"_"+"".join(map(str, min(e, reflect(e)) if not j else e))
                       for e in monomials(3) if weight(e) == j}
    need([len(set(f.values())) for f in forms.values()] == [10, 10, 11, 11], "input sizes")
    lhs = defaultdict(Counter)
    for a, b in [(forms["A"], forms["B"])]+[
            (forms[n], {reflect(e): t for e, t in forms[n].items()}) for n in "CD"]:
        for e, u in a.items():
            for f, v in b.items():
                lhs[tuple(i+j for i, j in zip(e, f))][tuple(sorted((u, v)))] += 1
    need(all(weight(e) == 0 and lhs[e] == lhs[reflect(e)] for e in list(lhs)), "form action")
    exps = sorted((e for e in monomials(6) if not weight(e) and e <= reflect(e)),
                  key=lambda e: (moving(e), e))
    need([sum(moving(e) == k for e in exps) for k in range(7)] == [7, 0, 10, 8, 15, 12, 10],
         "equation profile")
    # At moving degree four, each unknown cubic in the y's appears at one
    # reflection orbit, multiplied by q_j or 2*q_j.
    cells = defaultdict(set)
    for j in (1, 2):
        for e in monomials(3):
            if weight(e) == j and moving(e) == 3:
                f = tuple(x+int(i == 6-j) for i, x in enumerate(e))
                cell = min(f, reflect(f))
                need(j not in cells[cell], "duplicate quartic column")
                cells[cell].add(j)
    need(sorted(map(len, cells.values())) == [1, 1, 2, 2, 2], "quartic cells")
    return {"coordinates": ["r", "v", "y1", "y2", "y3", "y4"],
            "forms": {n: {"".join(map(str, e)): v for e, v in f.items()} for n, f in forms.items()},
            "rows": [{"exponent": list(e), "rhs": rhs[e],
                      "products": [[c, a, b] for (a, b), c in sorted(lhs[e].items())]}
                     for e in exps]}


def verify_rows(packet):
    # Independent expansion of each input coordinate as a linear form over
    # Z[zeta_5]. Keep five slots modulo zeta^5=1, then quotient by 1+...+zeta^4.
    zero = (0,)*6
    def multiply_linear(poly, j):
        result = defaultdict(lambda: [0]*5)
        for e, v in poly.items():
            for i in ([1] if j == 5 else [0, 2, 3, 4, 5]):
                d = tuple(x+int(k == i) for k, x in enumerate(e))
                phase = (j*(i-1)) % 5 if i >= 2 else 0
                for l, z in enumerate(v):
                    result[d][(l+phase) % 5] += z
        return result

    direct = defaultdict(lambda: [0]*5)
    for js in [[i]*6 for i in range(6)]+[list(range(6))]:
        p = {zero: [1, 0, 0, 0, 0]}
        for j in js:
            p = multiply_linear(p, j)
        for e, v in p.items():
            for k, z in enumerate(v):
                direct[e][k] += z*(1 if js[0] == js[-1] else -10)
    stored = {tuple(row["exponent"]): row["rhs"] for row in packet["rows"]}
    for e in monomials(6):
        v = direct[e]
        need(len(set(v[1:])) == 1, "rational Fourier coefficients")
        need(v[0]-v[1] == stored.get(min(e, reflect(e)), 0), "Fourier coefficient")

    # Fermat control in the same form spaces. For U_j the weight-j part of
    # (r+y1+...+y4)^3, use A,B=v^3 +/- sqrt(-5)*U_0 and C,D=sqrt(10)*U_j.
    values = {}
    for name, items in packet["forms"].items():
        for key, slot in items.items():
            e = tuple(map(int, key))
            scalar = 0 if e[1] else 6//prod(factorial(i) for i in e)
            if name in "AB":
                values[slot] = int(e[1] == 3)+(1 if name == "A" else -1)*sp.sqrt(-5)*scalar
            else:
                values[slot] = sp.sqrt(10)*scalar
    for row in packet["rows"]:
        e = tuple(row["exponent"])
        want = 1 if e[1] == 6 else 0 if e[1] else 5*factorial(6)//prod(factorial(i) for i in e)
        need(sp.expand(sum(n*values[x]*values[y] for n, x, y in row["products"])) == want,
             "Fermat control in the dihedral system")


def axis():
    t = sp.Symbol("t")
    f = t**6-10*t+5
    def a(b):
        return t**3+(5-2*b)*t**2+b*(t-1)
    y = (5+sp.sqrt(5))/2
    need(sp.expand(a(y)*a(5-y)-f) == 0, "quadratic field")
    # Distinguished rank-three ray. Set r=1 and t=v in these binary forms.
    q = 325-110*t+134*t**2
    ell = [-2, -12, -5, 25]
    quartic = [9, 11, 1, -5, 25]

    def value(weights, poly):
        coeffs = sp.Poly(poly, t)
        need(coeffs.degree() < len(weights), "binary form degree")
        return sp.expand(sum(w*coeffs.nth(i) for i, w in enumerate(weights)))

    for h in (a(y), a(5-y), 300-50*t, q, t*q):
        need(value(ell, h) == 0, "exceptional quadratic ray")
    for h in (a(y), a(5-y)):
        need(value(quartic, h) == value(quartic, t*h) == 0, "quartic annihilator")
    need(value(quartic, 150+50*t) == 25*76 and value(quartic, q*q) == 25*34385,
         "exceptional quadratic scale")
    need(sp.discriminant(f, t) == 2979200000, "separability")
    z = t**3+6*t**2+15*t-15
    need(sp.Poly(f-(t+8)*(t-10)*(t-4)*z, t, modulus=31).is_zero and
         all(z.subs(t, u) % 31 for u in range(31)) and sp.discriminant(f, t) % 31,
         "cycle type at 31")


P = 839


def kernel(rows):
    # In the calls below there is exactly one free column.
    a = [[x % P for x in row] for row in rows]
    pivots = []
    for j in range(len(a[0])):
        h = len(pivots)
        u = next((k for k in range(h, len(a)) if a[k][j]), None)
        if u is None:
            continue
        a[h], a[u] = a[u], a[h]
        a[h] = [x*pow(a[h][j], -1, P) % P for x in a[h]]
        for k, row in enumerate(a):
            if k != h:
                a[k] = [(x-y*row[j]) % P for x, y in zip(row, a[h])]
        pivots.append(j)
    s, = [j for j in range(len(a[0])) if j not in pivots]
    w = [0]*len(a[0])
    w[s] = 1
    for j, i in enumerate(pivots):
        w[i] = -a[j][s] % P
    need(all(dot(row, w) == 0 for row in rows), "kernel vector")
    return w


def dot(v, w):
    return sum(a*b for a, b in zip(v, w)) % P


def cubic(rs):
    x, y, z = rs
    return [-x*y*z % P, (x*y+x*z+y*z) % P, (-x-y-z) % P, 1]


def branches():
    need(sp.isprime(P), "test characteristic")
    roots = [x for x in range(P) if (x**6-10*x+5) % P == 0]
    need(roots == [63, 121, 123, 369, 439, 563], "split test prime")
    for pair in combinations(roots[1:], 2):
        a = cubic([roots[0], *pair])
        b = cubic([r for r in roots[1:] if r not in pair])
        d = kernel([a+[0], [0]+a, b+[0], [0]+b])
        ell = kernel([a, b, [300, -50, 0, 0]])
        x, y, z = kernel([ell[:3], ell[1:]])
        need(dot(d, [150, 50, 0, 0, 0]) != 0, "nonzero quadratic level")
        need(dot(d, [x*x, 2*x*y, 2*x*z+y*y, 2*y*z, z*z]) != 0, "exceptional direction")


if __name__ == "__main__":
    axis()
    branches()
    packet = system()
    verify_rows(packet)
    if sys.argv[1:] == ["--emit"]:
        print(json.dumps(packet, sort_keys=True, separators=(",", ":")))
    else:
        need(len(sys.argv) == 1, "Use --emit to print the system")
        print("Dihedral input sizes, 62 equations, ten axis partitions and rank inputs verified.")
