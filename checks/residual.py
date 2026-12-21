"""Exact finite parts of Supplement A. Requires SymPy and the adjacent dwork.py."""
from itertools import combinations, permutations
import sympy as sp

import dwork as dw

def incidence():
    triples = list(combinations(range(6), 3))
    inc = sp.Matrix([[int(j in t) for j in range(6)] for t in triples])
    dw.require(inc.T * inc == 6*sp.eye(6) + 4*sp.ones(6), "Gram matrix")
    dw.require((5*inc.T-2*sp.ones(6, 20))*inc == 30*sp.eye(6), "left inverse")
    # Check every binary product in the actual cyclotomic field at t=0.
    z, E, B = sp.symbols("z E B")
    line = [E-z**(1+2*j)*B for j in range(6)]  # z has order 12
    phi = sp.cyclotomic_poly(12, z)
    reduce12 = lambda v: sp.rem(sp.expand(v), phi, z)
    dw.require(all(reduce12(line[i]-line[j]) != 0
                   for i, j in combinations(range(6), 2)), "distinct roots")
    for t in triples:
        first = sp.prod(line[k] for k in t)
        second = sp.prod(line[k] for k in range(6) if k not in t)
        dw.require(reduce12(first*second-E**6-B**6) == 0, "binary split")
    s = sp.Symbol("s")
    dw.require(sp.factor(sp.discriminant(s**6-2*dw.t**3*s**3+1, s)
                         / (dw.t**6-1)**3).is_number, "discriminant factors")
    dw.require(sp.discriminant(s**6+1, s) != 0, "nonzero discriminant")
    print("All 20 cubic splits, 6 recoveries and the discriminant passed.")


def skew():
    for n in range(3, 10):
        f = sp.Matrix(sp.symbols(f"f:{n}"))
        g = sp.Matrix(sp.symbols(f"g:{n}"))
        a = sp.zeros(n)
        for i, j in combinations(range(n), 2):
            a[i, j] = sp.Symbol(f"a{i}_{j}")
            a[j, i] = -a[i, j]
        dw.require(sp.expand(f.dot(g+a*f)-f.dot(g)) == 0, "skew cancellation")
        for k in range(n):
            # Delete the forced component. The k-column parameters act by f_k.
            rows = [j for j in range(n) if j != k]
            params = [a[min(j, k), max(j, k)] for j in rows]
            jac = (a*f).extract(rows, [0]).jacobian(params)
            dw.require(jac.det()**2 == f[k]**(2*(n-1)), "evaluation minor")
    print("Skew identity and evaluation minors passed for sizes 3 through 9.")


def budget():
    dw.verify_equations()
    target = dw.pure_exponents()
    covered = set()
    total = 1
    for name, count in zip("BUWV", (360, 90, 360, 360)):
        orbit = {p for m in dw.determinant_support(name) for p in permutations(m)}
        fresh = len(orbit-covered)
        dw.require(fresh == count, "basis increment "+name)
        covered.update(orbit)
        deg = [sp.Poly(l, *dw.x).total_degree() for l, _ in dw.pairs[name]]
        if name == "V":
            dw.require(deg == [3, 2, 1], "single factor")
            deg[-1] = 3  # span replacement proved by incidence()
        u = [min(e, 6-e) for e in deg]
        dw.require(all(6-i-j >= 0 for i, j in combinations(u, 2)), "skew degrees")
        cost = max(6-k for k in u)
        dw.require(cost == 4, "uniform cost")
        total += cost*fresh
    dw.require(covered == target and len(covered) == 1170, "exact span")
    dw.require(total == 4681, "new bound")
    print(f"{len(covered)} monomials, sufficient degree {total}.")


if __name__ == "__main__":
    incidence()
    skew()
    budget()
