"""Exact first-order subcycle coefficients for the reduced 729-plane input."""
import argparse
from functools import lru_cache
from itertools import combinations
from math import prod

import sympy as sp
from sympy.polys.rings import ring

from extension_bounds import action
from fermat_five import check, mul, times
from orbit_euler import moves
from split_minimum import MU
from split_transfer import BASIS, PRIME, ROOTS, lines, reduced_graphs


K = sp.QQ.algebraic_field(sp.sqrt(-3))
S, x, y, z = ring("x,y,z", K)
X = (x, y, z)
omega = (K.unit-1)/K.convert(2)
mu = [K.one, omega, omega**2]
# Entry of the graph matrix divided by i. Code 5 denotes -1/sqrt(3).
entries = {0: K.zero}
lifts = {0: K.zero}
for j, root in enumerate(mu):
    for code, coeff in ((2, K.one), (3, -K.one), (5, -(K.unit**-1)), (20, K.unit**-1)):
        entries[mul[code][MU[j]]] = coeff*root
    for sign in (-1, 1):
        lifts[int(sign*ROOTS[j] % PRIME)] = sign*root


@lru_cache(None)
def forms(t):
    return [sum(entries[t[3*j+h]]*X[h] for h in range(3)) for j in range(3)]


def U(v):
    return sum(a**3*b**3 for a, b in combinations(v, 2))


def gradient(j):
    return X[j]**5-5*X[j]**2*sum(X[h]**3 for h in range(3) if j != h)


def projected(f):
    # Average over x-phases of product one and cyclic permutations.
    c = sum(f.coeff(a**3*b**3) for a, b in combinations(X, 2))
    t = sum(f.coeff(a**6) for a in X)
    return ((c+10*t)/K.convert(3), sum(f.coeff(a**3*x*y*z) for a in X)/K.convert(3),
            f.coeff(x**2*y**2*z**2))


def configuration():
    cycles = {(0, 1, 2), (1, 2, 0), (2, 0, 1)}
    group = [g for g in moves() if not g[2] and g[0] in cycles and g[1] in cycles]
    graphs = reduced_graphs()
    seeds, who = [], {}
    for t in graphs:
        if t in who:
            continue
        st = []
        for g in group:
            q = action(t, g)
            ph = times(g[3][:3])
            if q == t:
                st.append((g[0], g[3][:3]))
            value = (len(seeds), MU.index(ph))
            check(who.setdefault(q, value) == value, "consistent phase")
        check(len(set(st)) == 9 and all(times(h) == 1 for _, h in st), "stabilizer")
        seeds.append(t)
    check(len(seeds) == 9 and set(who) == set(graphs), "nine orbits")
    return group, graphs, seeds, who


def packets(group, graphs, seeds):
    used = set()
    for seed in seeds:
        for l, row in sorted(lines(seed, graphs, True).items()):
            for m in range(2, len(row)+1):
                for rest in combinations(row[1:], m-1):
                    block = (seed,)+rest
                    if tuple(sorted(block)) in used:
                        continue
                    orbit = {tuple(sorted(action(t, g) for t in block)) for g in group}
                    used.update(orbit)
                    yield block, tuple(int(k) for k in l)


@lru_cache(None)
def normal(line):
    # n is the conjugate column of the unit-coefficient normal, scaled by l(n)=1.
    ell = [lifts[k] for k in line]
    n = [c**-1 if c else K.zero for c in ell]
    n = [v/K.convert(sum(int(bool(k)) for k in line)) for v in n]
    check(sum(v*w for v, w in zip(ell, n)) == K.one, "normalization")
    return ell, n


@lru_cache(None)
def local(block, line):
    ell, n = normal(line)
    linear = sum(c*t for c, t in zip(ell, X))
    base = forms(block[0])
    direction = [sum(entries[block[0][3*j+h]]*n[h] for h in range(3)) for j in range(3)]
    weights = []
    for t in block:
        target = forms(t)
        valid = [g for g in mu+[-K.one] if
                 all(a+(g-1)*v*linear == b for a, v, b in zip(base, direction, target))]
        check(len(valid) == 1, "exact reflection")
        weights.append(valid[0])
    factor = sum(n[j]*gradient(j) for j in range(3)).exquo(linear**(len(block)-1))
    check(len(set(weights)) == len(block), "distinct roots")
    scales = [(g*prod(g-h for h in weights if h != g))**-1 for g in weights]
    return factor, scales, weights


def system():
    group, graphs, seeds, who = configuration()
    rhs = []
    for t in seeds:
        rhs.extend(projected(target(t)))
    data = []
    cols = []
    for block, line in packets(group, graphs, seeds):
        factor, scales, _ = local(block, line)
        for exp in BASIS[len(block)]:
            f = factor*prod(t**k for t, k in zip(X, exp))
            summed = [K.zero]*len(rhs)
            coeffs = projected(f)
            for t, scale in zip(block, scales):
                j, power = who[t]
                for h, coeff in enumerate(coeffs):
                    summed[3*j+h] += scale*coeff*mu[(power*h) % 3]
            data.append((block, line, exp))
            cols.append(summed)
    return data, cols, rhs, (group, graphs, seeds, who)


def solve(cols, rhs):
    rows = [list(row)+[b] for row, b in zip(zip(*cols), rhs)]
    piv = []
    for j in range(len(cols)):
        k = len(piv)
        h = next((h for h in range(k, len(rows)) if rows[h][j]), None)
        if h is None:
            continue
        rows[k], rows[h] = rows[h], rows[k]
        lead = rows[k][j]
        rows[k] = [v/lead for v in rows[k]]
        for h, row in enumerate(rows):
            if k != h and row[j]:
                rows[h] = [v-row[j]*w for v, w in zip(row, rows[k])]
        piv.append(j)
    check(all(not any(row) for row in rows[len(piv):]), "direction lies in the span")
    sol = {j: rows[k][-1] for k, j in enumerate(piv) if rows[k][-1]}
    check(all(sum(c*cols[j][i] for j, c in sol.items()) == b for i, b in enumerate(rhs)),
          "all coefficients reconstructed")
    return piv, sol


def target(t):
    v = forms(t)
    return U(v)-U(X)+3*x*y*z*prod(v)


def R(v):
    return sum(a**6 for a in v)-10*U(v)


@lru_cache(None)
def transported(monomials, a, phases):
    # Push forward the branch contribution by x'_i = phases_i * x_{a_i}.
    terms = {}
    for e, v in monomials:
        d = tuple(e[k] for k in a)
        power = -sum(k*h for k, h in zip(d, phases)) % 3
        terms[d] = v*mu[power]
    return S.from_dict(terms)


def verify(data, sol, setup, verbose=False):
    group, graphs, seeds, who = setup
    check(len(group) == 729, "group order")
    total = {t: S.zero for t in graphs}
    for j, c in sol.items():
        block, line, exp = data[j]
        factor, scales, _ = local(block, line)
        f = (c/K.convert(9))*factor*prod(t**k for t, k in zip(X, exp))
        if verbose:
            print("column", j, "block", block, "line label", line, "exponent", exp,
                  "coefficient", K.to_sympy(c))
        for t, scale in zip(block, scales):
            terms = tuple((scale*f).items())
            for g in group:
                phases = tuple(MU.index(v) for v in g[3][:3])
                q = action(t, g)
                total[q] += transported(terms, g[0], phases)
    rr = R(X)
    radial = [(total[t]-target(t)).coeff(x**6) for t in seeds]
    if verbose:
        for t, c in zip(seeds, radial):
            print("radial", t, K.to_sympy(c))
    for t in graphs:
        check(R(forms(t)) == rr, "exact plane")
        j, _ = who[t]
        check(total[t]-radial[j]*rr == target(t), "all 28 coefficients on the plane")
    return radial


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coefficients", action="store_true", help="print the exact motion")
    args = parser.parse_args()
    data, cols, rhs, setup = system()
    piv, sol = solve(cols, rhs)
    check((len(rhs), len(cols), len(piv), len(sol)) == (27, 192, 23, 23), "system")
    radial = verify(data, sol, setup, args.coefficients)
    check(all(radial), "nine nonzero radial corrections")
    print("23 subcycle coefficients and 729 complete sextic identities verified.")


if __name__ == "__main__":
    main()
