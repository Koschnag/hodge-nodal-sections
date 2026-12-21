"""An explicit primitive on the nodal sextic section and its marked sum."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, product

import sympy as sp

from hodge_inverse import TABLE, period
from horizontal import BASIS, INITIAL, canonical, check
from nodal_quadric import exponents

X = sp.symbols("x:6")
F = sum(x**6 for x in X)-10*sp.prod(X)
Q = sum(x*y for x, y in zip(X[::2], X[1::2]))
GROUP = [tuple(j for a, b in zip(p, bits) for j in (2*a+b, 2*a+1-b))
         for p in permutations(range(3)) for bits in product(range(2), repeat=3)]
# Orbit sums, not averages. The last nonzero entry is in slot 28 (one-based).
COEFF = (3, 0, 54, 3, 3, 0, -1, 2, 0, 90, -11, -28, 8, 0, -26,
         0, 50, -6, 0, 0, -90, 0, 0, 0, 0, 3, -5, -40, 0, 0)
TRACE = -4256


def permute(e, p):
    return tuple(e[p.index(i)] for i in range(6))


def vector_field():
    seen = set()
    orbits = []
    for e in exponents(6, 11):
        if e in seen or any((e[j]-e[j+1]-int(j == 0)) % 6 for j in (0, 2, 4)):
            continue
        orb = [set() for _ in X]
        for p in GROUP:
            orb[p[0]].add(permute(e, p))
        seen.update(orb[0])
        orbits.append(orb)
    check(len(orbits) == len(COEFF) == 30, "vector field basis")
    return [sum(c*sp.prod(x**d for x, d in zip(X, e))
                for c, orb in zip(COEFF, orbits) if c for e in orb[i]) for i in range(6)]


def certificate():
    B = vector_field()

    def poly(z):
        return sp.Poly(z, *X, domain=sp.ZZ)

    def apply(z):
        return sum(b*z.diff(x) for x, b in zip(X, B))

    check(poly(apply(Q)-3*F**2).is_zero, "transverse term")
    D = F*sum(b.diff(x) for x, b in zip(X, B))-2*apply(F)
    P = poly(D).exquo(poly(Q**2))
    check(P.is_homogeneous and P.total_degree() == 12 and len(P.terms()) == 106,
          "homogeneous quotient")
    check(poly(Q*D-2*F*apply(Q)+6*F**3) == poly(Q**3)*P, "cleared divergence")
    return P.as_dict()


def normal_field():
    # Bezout identity sum C_i F_i = x_0^25. The degree-25 monomials
    # cannot all have exponents <= 4. Close the unique path at its first cycle.
    seen, steps = {}, []
    e = (25, 0, 0, 0, 0, 0)
    while e not in seen:
        seen[e] = len(steps)
        j = e.index(max(e))
        v = tuple(a-5*int(i == j) for i, a in enumerate(e))
        steps.append((j, sp.prod(x**a for x, a in zip(X, v))))
        e = tuple(a+1-int(i == j) for i, a in enumerate(v))
    ratio = sp.Rational(5, 3)
    correction = 1-ratio**(len(steps)-seen[e])
    C = [0]*6
    for i, (j, t) in enumerate(steps):
        C[j] += ratio**i*t/(6*(correction if i >= seen[e] else 1))
    check(sp.expand(sum(c*F.diff(x) for c, x in zip(C, X))-X[0]**25) == 0,
          "affine normal field")
    return C


def marked(P):
    # Three internal matchings completed by one cross edge, then three shifts.
    terms = defaultdict(int)
    for i in range(3):
        others = [j for j in range(3) if j != i]
        internal = (i, i+3, *others, *(j+3 for j in others))
        shift = tuple(t for j in range(3) for t in (j, 3+(j+i) % 3))
        for p, weight in ((internal, 1), (shift, sp.Rational(-4 if i == 0 else -1, 3))):
            # Average the three phases (0,b,-b) on the second variable of each pair.
            for e, a in P.items():
                if (e[3]-e[5]) % 3 == 0:
                    terms[permute(e, p)] += a*weight
    return {e: a for e, a in terms.items() if a}


@lru_cache(None)
def socle(e):
    seen = set()
    while max(e) > 4:
        if e in seen:
            return 0
        seen.add(e)
        j = e.index(max(e))
        e = tuple(sorted(x+1-6*int(i == j) for i, x in enumerate(e)))
    check(e == (4,)*6, "socle degree")
    return sp.Rational(5, 3)**len(seen)


def moments(P, C):
    table = {e: sp.Rational(t.numerator, t.denominator)
             for e, t in zip(BASIS, INITIAL) if sum(e) == 12}

    def pair(A, e):
        return sum(a*socle(tuple(sorted(x+y for x, y in zip(e, v)))) for v, a in A.items())
    count = 0
    for e in exponents(6, 12):
        if max(e) <= 4:
            check(pair(P, e) == TRACE*period(e)/TABLE[2, 2, 2], "single-quadric moments")
            check(pair(C, e) == TRACE*table.get(canonical(e), 0), "marked moments")
            count += 1
    check(count == 1751 and pair(C, (2,)*6) == TRACE, "normalization")


@lru_cache(None)
def reduce_center(e):
    # Full reduction of W_e in the bounded basis, retaining lower pole terms.
    # For unbounded keys record the reduction steps as well, so the exact
    # correction vector can be recovered, including any terminal cycle.
    path = {}
    out = defaultdict(int)
    factor = sp.Integer(1)
    while max(e) > 4:
        if e in path:
            initial, start = path[e]
            for z in out:
                z0 = start.get(z, 0)
                out[z] = z0+(out[z]-z0)/(1-factor/initial)
            break
        path[e] = factor, dict(out)
        out[e] += factor
        j = e.index(max(e))
        u = tuple(x-6*int(i == j) for i, x in enumerate(e))
        if e[j] > 5:
            for z, a in reduce_center(u).items():
                out[z] += factor*sp.Rational(e[j]-5, 6)*a
        e = tuple(x+1 for x in u)
        factor *= sp.Rational(5, 3)
    else:
        out[e] += factor
    return {z: a for z, a in out.items() if a}


def anchored(C):
    from three_parameters import BASIS as blocks, canonical as sort
    reduced = defaultdict(int)
    for e, a in C.items():
        for z, b in reduce_center(e).items():
            reduced[z] += a*b/2   # P/F^3 corresponds to W_2(P)/2.
    grouped = defaultdict(int)
    H = [sp.Integer(0)]*6

    def mon(e):
        return sp.prod(x**d for x, d in zip(X, e))

    P0 = 0
    for e, a in list(reduced.items()):
        if not a:
            continue
        r = sum(e)//6
        if max(e) > 4:
            j = e.index(max(e))
            u = tuple(x-5*int(i == j) for i, x in enumerate(e))
            H[j] -= a*F**(2-r)*mon(u)/6
            continue
        P0 += a*(2 if r == 2 else 1)*F**(2-r)*mon(e)
        check(sort(e) in blocks[r], "phase invariants")
        for u, v in product(permutations(e[:3]), permutations(e[3:])):
            check(reduced.get(u+v, 0) == a, "complete block averages")
        grouped[sort(e)] += a
    diff = F*sum(u.diff(x) for x, u in zip(X, H))-2*sum(u*F.diff(x) for x, u in zip(X, H))
    check(sp.Poly(P0+diff, *X).as_dict() == C, "exact correction to the central numerator")
    return sp.Matrix([grouped[e] for block in blocks[:3] for e in block]), H


def primal(C):
    return anchored(C)[0]


if __name__ == "__main__":
    normal_field()
    P = certificate()
    C = marked(P)
    moments(P, C)
    v = primal(C)
    print("Central vector", list(v))
    print("Sextic divergence, affine normal, exact correction, trace -4256 and both sets of 1751 moments verified.")
