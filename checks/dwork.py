"""Exact finite checks for the Dwork simultaneous-section note.

Run with Python 3.11+ and SymPy. All reductions use characteristic zero.
The program verifies identities, supports, character counts and the degree
budget. The geometric steps are proved in the accompanying manuscript.
"""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import prod

import sympy as sp

x = sp.symbols("a b c d e f")
a, b, c, d, e, f = x
t, rho, eta, z, lam = sp.symbols("t rho eta z lam")
I = sp.I
F = sum(k**6 for k in x) - 6*t*prod(x)


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def triple(xs):
    q = sum(k**2 for k in xs)
    A = (3*sum(k**4 for k in xs) - q**2)/2
    return q, A, prod(xs)


q, A, P = triple(x[:3])
r, B, Q = triple(x[3:])
u, v, w = a*b, c*d, e*f
D1, D2 = a**3-b**3, c**3-d**3
M = u+v+t*w
N = 2*(u**2+v**2+t**2*w**2-u*v-t*w*(u+v))
X, L = d**2, e**2+f**2
K = lam*d*(e**2-f**2)
R = L**2-z*X*L+z**2*X**2-3*e**2*f**2+3*lam**2*X*(L-z*X)
pairs = {
    "B": ((D1+I*D2, D1-I*D2), (M, N),
          (e**3-eta**3*f**3, e**3-(2*t**3-eta**3)*f**3)),
    "U": ((q, A), (r, B), (P-rho*Q, 3*(P-(2*t-rho)*Q))),
    "W": ((q, A), (z*X+L, R), (P-t*Q-K, 3*(P-t*Q+K))),
    "V": ((D1+I*D2, D1-I*D2), (M, N),
          (e-eta*f, (e**2+eta*e*f+eta**2*f**2)*(e**3-(2*t**3-eta**3)*f**3))),
}
conditions = {
    "U": ((rho, rho**2-2*t*rho+1),),
    "W": ((lam, lam**2-(z-t**2)/4), (z, z**3+3*t**2*z**2-4)),
    "B": ((eta, eta**6-2*t**3*eta**3+1),),
}
conditions["V"] = conditions["B"]
fermat = {t: 0, eta: I, rho: I, lam: z**2/4}


def reduce_by(expr, constraints):
    """Polynomial division by monic equations in dependency order."""
    for variable, polynomial in constraints:
        expr = sp.rem(sp.expand(expr), polynomial, variable)
    return sp.expand(expr)


def verify_equations():
    for name, data in pairs.items():
        expr = sum(g*h for g, h in data)-F
        require(reduce_by(expr, conditions[name]) == 0, "identity "+name)
        for _, poly in conditions[name]:
            value = reduce_by(poly.subs(fermat), [(z, z**3-4)])
            require(value == 0, "invalid initial choice "+name)
        for g, h in data:
            degrees = [sp.Poly(p, *x).total_degree() for p in (g, h)]
            require(all(sp.Poly(p, *x).is_homogeneous for p in (g, h))
                    and sum(degrees) == 6 and min(degrees) > 0, "degrees "+name)
    print("All four sextic identities and parameter choices verified.")


def determinant_support(name):
    """Jacobian in the Fermat ring, using the full 6-by-6 determinant."""
    polys = [p.subs(fermat) for pair in pairs[name] for p in pair]
    determinant = sp.Matrix(polys).jacobian(x).det(method="domain-ge")
    support = {}
    for exponent, coefficient in sp.Poly(determinant, *x).terms():
        if max(exponent) > 4:
            continue
        value = reduce_by(coefficient, [(z, z**3-4)])
        if value != 0:
            require(sum(exponent) == 12, "residue degree")
            support[exponent] = value
    return support


def pure_exponents():
    """Group all primitive Fermat monomials by restricted diagonal character."""
    groups = defaultdict(set)
    for m in product(range(5), repeat=6):
        if sum(m) % 6 == 0:
            key = tuple((k-m[-1]) % 6 for k in m)
            groups[key].add(m)
    pure = [v for v in groups.values() if all(sum(m) == 12 for m in v)]
    require(len(groups) == 1296, "total characters")
    require(Counter(map(len, pure)) == {1: 360, 2: 360, 3: 30}, "pure characters")
    print("Pure diagonal summands: 360 of size 1, 360 of size 2, 30 of size 3.")
    return set.union(*pure)


def twist_cost(data):
    degrees = [sp.Poly(g, *x).total_degree() for g, _ in data]
    c1 = sum(degrees)-6
    twist = max(0, max(degrees)-c1)
    return c1+2*twist


def main():
    verify_equations()
    target = pure_exponents()
    patterns = {
        "B": {"012234": 8},
        "U": {"002244": 36},
        "W": {"012234": 12, "011244": 6, "002334": 6},
        "V": {"012234": 8, "001344": 16, "011334": 16},
    }
    expected = {"B": (360, 4), "U": (90, 5), "W": (360, 5), "V": (360, 6)}
    covered = set()
    bound = 1
    print("type | terms | orbit support | new | twist cost | subtotal")
    for name, data in pairs.items():
        support = determinant_support(name)
        histogram = Counter("".join(map(str, sorted(m))) for m in support)
        require(histogram == patterns[name], "determinant support "+name)
        orbit = {p for m in histogram for p in permutations(tuple(map(int, m)))}
        extra = len(orbit-covered)
        cost = twist_cost(data)
        require((extra, cost) == expected[name], "new directions "+name)
        print(f"{name:4} | {len(support):5} | {len(orbit):13} | "
              f"{extra:3} | {cost:10} | {extra*cost:8}")
        covered.update(orbit)
        bound += extra*cost
    require(covered == target and len(target) == 1170, "coverage")
    require((2,)*6 not in covered, "invariant direction included")
    require(bound == 5851, "degree budget")
    print(f"Coverage: {len(covered)}. Sufficient degree in the construction: {bound}.")
    print("The invariant primitive (2,2) direction is outside this span.")


if __name__ == "__main__":
    main()
