#!/usr/bin/env python3
"""Exakte Beispiele zur Forschungsnotiz über die Rangformel und X_10.

Python 3.10+ mit SymPy. Ausführung: python3 Hodge_Rangtest.py
Keine Gleitkommazahlen und keine Netzwerkanfragen. Die Liste der singulären
Punkte wird in der Notiz durch Fallunterscheidung als vollständig bewiesen.
Das Programm prüft die aufgelisteten Punkte, Hesse-Matrizen, Auswertungen,
Differentialränge und ausgewählte Identitäten. Es beweist weder das allgemeine
Ranglemma noch die Hodge-Vermutung.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

import sympy as sp
from sympy.polys.matrices import DomainMatrix

Z = sp.symbols("x y a b c d")
x, y, a, b, c, d = Z
F = x*y + a*b + c*d
G0 = sum(v**3 for v in Z)
G7 = 16*(x*x*y + a*a*b + c*c*d) + 48*y**3 + 12*b**3 + 3*d**3
G8 = x*(a**2+b**2) + y*(c**2+d**2) + x**3 + 2*y**3
G26 = x*y*(x+y) + a*b*(a+b) + c*d*(c+d)
Gstar = 5*G7 + 101*G0


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def powers(degree):
    for indices in combinations_with_replacement(range(6), degree):
        yield tuple(indices.count(i) for i in range(6))


def monomial(exps, point=Z):
    return prod(v**e for v, e in zip(point, exps))


P2, P3, P5 = (tuple(powers(i)) for i in (2, 3, 5))
FULL = {a: i for i, a in enumerate(P5)}
QUOT = {a: i for i, a in enumerate(e for e in P5 if min(e[:2]) == 0)}


def coords(expr):
    """Koordinaten in S_5 und durch xy=-ab-cd in (S/F)_5."""
    full, normal = {}, Counter()
    for e, value in sp.Poly(expr, *Z, domain="ZZ").terms():
        full[FULL[e]] = int(value)
        i, j, k, l, m, n = e
        r = min(i, j)
        for t in range(r+1):
            power = (i-r, j-r, k+t, l+t, m+r-t, n+r-t)
            normal[QUOT[power]] += int(value)*(-1)**r*comb(r, t)
    return full, {k: v for k, v in normal.items() if v}


def rank_mod(rows, prime):
    """Gauß-Elimination mit Restklassen und dünn besetzten Zeilen."""
    pivots = {}
    for orig in rows:
        row = {k: int(v) % prime for k, v in orig.items() if int(v) % prime}
        while row:
            j = min(row)
            v = row[j]
            if j not in pivots:
                inv = pow(v, -1, prime)
                pivots[j] = {k: w*inv % prime for k, w in row.items()}
                break
            for k, w in pivots[j].items():
                a = (row.get(k, 0)-v*w) % prime
                if a:
                    row[k] = a
                else:
                    row.pop(k, None)
    return len(pivots)


def derivative_ranks(G):
    DF = [sp.diff(F, v) for v in Z]
    DG = [sp.diff(G, v) for v in Z]
    full, normal = [], {}
    for i, j in combinations(range(6), 2):
        def vector(f):
            return DF[j]*sp.diff(f, Z[i])-DF[i]*sp.diff(f, Z[j])
        vG = DF[j]*DG[i]-DF[i]*DG[j]
        for e in P2:
            q = monomial(e)
            raw, row = coords(G*vector(q)-2*q*vG)
            full.append(raw)
            normal[len(normal)] = row
    require((len(normal), len(QUOT)) == (315, 196), "Matrixgröße")
    M = DomainMatrix.from_dod(normal, (len(normal), len(QUOT)), sp.ZZ)
    char0 = M.rank()
    # Eine zweite Darstellung vermeidet die Reduktion der Matrix modulo F.
    relations = [coords(F*monomial(e))[0] for e in P3]
    require(rank_mod(relations, 101) == 56, "Dimension F S_3")
    mod = rank_mod(relations+full, 101)-56
    require(mod == rank_mod(normal.values(), 101), "Vergleich beider Quotienten")
    return char0, mod


def listed_points():
    pts7 = [(i, 0, j, 0, k, 0) for i, j, k in product((0, 1), repeat=3) if i+j+k]
    pts8 = [(0, 0, 1, e*sp.I, t, f*sp.I*t)
            for e, f in product((-1, 1), repeat=2)
            for t in ((1, -1) if e != f else (sp.I, -sp.I))]
    pts26 = [sum(w, ()) for w in product([(0, 0), (1, 0), (0, 1)], repeat=3)][1:]
    return [[], pts7, pts8, pts26, []]


def reduce101(z):
    a0, b0 = sp.expand(z).as_real_imag()
    require(bool(a0.is_Integer and b0.is_Integer), "Gaußsche ganze Zahl erwartet")
    return (int(a0)+10*int(b0)) % 101


def check_nodes(G, points, multiplier):
    """Bordierte Hesse-Matrix hat bei einem Knoten Rang 6 von 7."""
    grad = sp.Matrix([sp.diff(F, v) for v in Z])
    H = G-multiplier*F
    hessian = sp.hessian(H, Z)
    bordered = hessian.row_join(grad).col_join(grad.T.row_join(sp.zeros(1, 1)))
    tests = [F, G] + [sp.diff(H, v) for v in Z]
    seen = set()
    for pt in points:
        nz = next(v for v in pt if v != 0)
        require(nz == 1, "Normalisierung")
        repl = dict(zip(Z, pt))
        require(all(sp.expand(t.xreplace(repl)) == 0 for t in tests), "Punktgleichung")
        B = bordered.xreplace(repl)
        require(B.rank() == 6, "Hesse-Rang in Charakteristik null")
        require(rank_mod([dict(enumerate(map(reduce101, row)))
                          for row in B.tolist()], 101) == 6, "Hesse-Rang modulo 101")
        seen.add(tuple(map(reduce101, pt)))
    require(len(seen) == len(points), "Punkte kollidieren modulo 101")


def evaluation(points):
    if not points:
        return 0, 0
    M = sp.Matrix([[monomial(e, pt) for e in P2] for pt in points])
    if len(points) == 7:
        signs = sp.Matrix([(-1)**(3-sum(pt)) for pt in points])
        require(signs.T*M == sp.zeros(1, 21), "Explizite lineare Relation")
    mod = rank_mod([dict(enumerate(map(reduce101, row))) for row in M.tolist()], 101)
    return M.rank(), mod


def family_check():
    """Unabhängige Zählung der reduzierten Monome für 20 Fälle."""
    cases = 0
    for p in (2, 3, 4, 5):
        for m in (3, 4, 5, 6, 7):
            r = m-2
            t = ((r+1)**(p+1)-1)//r
            rank = sum(1 for e in product(range(r+1), repeat=p+1)
                       if 0 < sum(e) <= p*r and sum(e) % r == 0)
            require(t-rank == 1, "Monomzählung der Familie")
            cases += 1
    print(f"Monomzählung für {cases} Parameterpaare bestätigt.")


def dwork_check():
    """Kontrolle des 36-Knoten-Schnitts und der Interpolation auf dem Orbit."""
    t, z = sp.symbols("t z")
    S = 64*(t**6+1)-27*(t+1)**6
    P = S+400*z*t**2*(t+1)**2
    P1 = P.subs(z, 1)
    require(sp.LC(P, t) == 37, "Unendlichkeit")
    require(sp.gcd(S, sp.diff(S, t)) == 1, "Fermat-Rand")
    require(sp.Poly(P1, t).gcd(sp.Poly(P1.diff(t), t)).monic().as_expr()
            == t-1, "Kontakt bei t=1")
    R = sp.resultant(P, sp.diff(P, t), t)
    require(sp.gcd(R, z*z+z+1) == 1, "Andere dritte Einheitswurzeln")
    require(sp.Poly(sp.cancel(R/((z-1)*(4625*z**3+8460*z**2-10800*z-4833)**2)),
                    z).degree() == 0, "Faktoren der Resultante")
    # 36 Charaktere in den Variablen d, e, f. Ein Vertreter minimalen Grades
    # genügt, weil alle drei Koordinaten des gewählten Bahnpunkts ungleich null sind.
    exps = [min((((i+k) % 6, (j+k) % 6, k) for k in range(6)), key=sum)
            for i, j in product(range(6), repeat=2)]
    hist = Counter(map(sum, exps))
    require(hist == dict(enumerate((1, 3, 6, 9, 9, 6, 2))), "Charaktergrade")
    omega = 4
    require(len({pow(omega, i, 13) for i in range(6)}) == 6
            and pow(omega, 6, 13) == 1, "Primitive sechste Einheitswurzel")
    rows = [{j: pow(omega, (u*(i-k)+v*(l-k)) % 6, 13)
             for j, (i, l, k) in enumerate(exps)}
            for u, v in product(range(6), repeat=2)]
    require(rank_mod(rows, 13) == 36, "Charaktertafel modulo 13")
    # Für die Schranke von sieben Kontakten heben sich die führenden Terme weg.
    coeffs = sp.symbols("A:7")+sp.symbols("B:4")
    s = sum(c*t**i for i, c in enumerate(coeffs[:7]))
    b = sum(c*t**i for i, c in enumerate(coeffs[7:]))
    require(sp.Poly(b*s.diff(t)-2*s*b.diff(t), t).degree() == 7, "Gradschranke")
    print("X_10: ein einfacher Kontakt, 36 Charaktere, Rang 36 modulo 13.")
    print("Minimale Charaktergrade 0 bis 6:", [hist[i] for i in range(7)])


def main():
    require(10**2 % 101 == 100, "Wurzel von -1")
    print("Schnitt | Knoten | Rang E | Rang A | Defekt | Rang auf X")
    expected = [(0, 0, 155, 0), (7, 6, 155, 1), (8, 7, 154, 0),
                (26, 18, 148, 1), (0, 0, 155, 0)]
    for name, G, pts, lam, want in zip(
            ["G0", "G7", "G8", "G26", "G*"],
            [G0, G7, G8, G26, Gstar], listed_points(), [0, 16, 0, 1, 0], expected):
        check_nodes(G, pts, lam)
        e, e_mod = evaluation(pts)
        a0, a_mod = derivative_ranks(G)
        require(e == e_mod and a0 == a_mod, "Kontrolle der angezeigten Matrizen")
        if name == "G0":
            base = a0
        delta = len(pts)-e
        val = delta+a0-base
        require((len(pts), e, a0, val) == want, "Prüffall "+name)
        print(f"{name:7} | {len(pts):6} | {e:6} | {a0:6} | {delta:6} | {val:10}", flush=True)
    require(sp.Poly(Gstar-5*G7, *Z, modulus=101).is_zero, "G* mod 101")
    require(sp.Poly(Gstar-G0, *Z, modulus=5).is_zero, "G* mod 5")
    print("G* ist über C glatt, hat aber modulo 101 die sieben Knoten von G7.")
    print("Die Tabelle zählt nur die Knoten in Charakteristik null.")
    family_check()
    dwork_check()


if __name__ == "__main__":
    main()
