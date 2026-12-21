"""Exact local model and modular interpolation bounds for the mixed sextic.

Run python3 -B checks/collision_model.py. The geometric arguments and the
hypotheses on the link data are in the two accompanying research notes.
"""
from collections import defaultdict
from math import prod

import numpy as np
import sympy as sp

from coupled_nodes import P, Z, FACTORS, incidence, hilbert, exponents, rank, check, term


def local_model():
    u, w, v, d = coords = sp.symbols("u1 u2 v1 v2")
    x, y = u+v, w+d
    r, z = sp.I*(4*u-3*v)/6, sp.I*(3*w-4*d)/3
    h = sp.Symbol("h")
    logs = (h+r, h-r, -h/2+x+y+z, -h/2+x-y-z, -h/2-x+y-z, -h/2-x-y+z)
    h2 = -(24*r*r+6*(x*x+y*y+z*z))/7

    def jet(c):
        return 1+c+c*c/2

    def low(poly):
        t = sp.Symbol("t")
        p = sp.Poly(poly.subs(h, h2).subs({a: t*a for a in coords}), t)
        return sum(p.nth(i) for i in range(3)).expand()

    f = 20-sum(k*jet(6*l) for k, l in zip((8, 8, 1, 1, 1, 1), logs))
    check(f.diff(h).subs(dict.fromkeys((h,)+coords, 0)) == -84 and low(f) == 0,
          "quadratic chart on the sextic")
    a = v*v-d*d+8*u*v+6*w*d
    b = -u*u+w*w+6*u*v+8*w*d
    for j, k, goal in [(3, 4, a), (4, 3, b)]:
        q = -2*jet(2*h)+jet(logs[2]+logs[j])+jet(logs[k]+logs[5])
        check((low(q)-4*goal).expand() == 0, "quadric chart")
        check(sp.hessian(goal, coords)[:2, 2:].det() == 48, "single plane")

    R = (a*b+24*(u*v+w*d)).expand()
    ideal = sp.groebner([R]+[R.diff(c) for c in coords], *coords, order='grevlex', domain=sp.QQ)
    squares = [3, -4, -4, 3]
    for i, c in enumerate(coords):
        check(ideal.reduce(c**3-squares[i]*c)[1] == 0, "axis equation")
        for other in coords[:i]:
            check(ideal.reduce(c*other)[1] == 0, "disjoint axes off zero")
    H = sp.hessian(R, coords)
    zero = sp.zeros(4, 1)
    axes = [zero]+[sign*sp.sqrt(squares[i])*sp.eye(4)[:, i]
                   for i in range(4) for sign in (-1, 1)]
    values = []
    for p in axes:
        at = dict(zip(coords, p))
        check(R.subs(at) == 0 and all(R.diff(c).subs(at) == 0 for c in coords), "node")
        det = H[:2, 2:].subs(at).det()
        check(det != 0 and H.subs(at).det() == det**2, "mixed determinant")
        values.append((p, 1/det, sp.Matrix([b.subs(at), a.subs(at)])))
    tests = sp.Matrix([[1, *p, *(x**2 for x in p)] for p in axes])
    check(tests.rank() == 9, "scaled critical values")
    for first, last, k in [(1, 5, 0), (5, 9, 1)]:
        plane = values[:1]+values[first:last]
        check(sum(m for p, m, g in plane) == 0, "mass")
        check(sum((m*p for p, m, g in plane), sp.zeros(4, 1)) == zero, "linear moment")
        check(sum((m*g for p, m, g in plane), sp.zeros(2, 1)) == sp.zeros(2, 1),
              "first moment of the two quadrics")
        A = sum((m*g*g.T for p, m, g in plane), sp.zeros(2))
        B = sum((m*p*p.T for p, m, g in plane), sp.zeros(4))
        check(A*48 == sp.diag(1-k, k) and B*48 == -sp.diag(1-k, 1-k, k, k),
              "two matrix moments")
        expected = [576]+([-288]*2+[384]*2 if k == 0 else [384]*2+[-288]*2)
        check([1/m for p, m, g in plane] == expected, "plane orientation")
    print("Nine ordinary nodes, two plane contributions and second moments verified.")


def order_at(x, owners):
    m, n = [FACTORS[i][0] for i in owners]
    common, = set(map(frozenset, m)) & set(map(frozenset, n))
    heavy = sorted(common)
    check(heavy == [i for i in range(6) if x[i][0]], "heavy edge")
    light = sorted(set(range(6))-common)
    j = light[0]

    def mate(matching):
        return next(v for v in light[1:] if frozenset((j, v)) in map(frozenset, matching))

    k, l = mate(m), mate(n)
    last, = set(light)-{j, k, l}
    return heavy+[j, k, l, last]


def directions():
    ii = pow(Z, 6, P)
    check(ii**2 % P == P-1, "imaginary unit")
    rows = []
    for u, w, v, d in np.eye(4, dtype=np.int64):
        x, y = u+v, w+d
        r = (4*u-3*v)*ii*pow(6, -1, P) % P
        z = (3*w-4*d)*ii*pow(3, -1, P) % P
        h2 = -(24*r*r+6*(x*x+y*y+z*z))*pow(7, -1, P) % P
        rows.append(([r,-r,x+y+z,x-y-z,-x+y-z,-x-y+z],
                     [2*h2]*2+[-h2]*4))
    return np.array(rows, dtype=np.int64) % P


def orbit_data(owned, reduced):
    groups = defaultdict(list)
    for k, x in reduced.items():
        key = tuple(pow(a, 3, P) for a in x), prod(x) % P
        groups[key].append(k)
    reps, orders = [], {}
    for points in groups.values():
        k = points[0]
        x = reduced[k]
        check(len(points) == (27 if 0 in x else 81), "full orbit")
        check(len(set(len(owned[y]) for y in points)) == 1, "stable type")
        if len(owned[k]) == 2:
            order = order_at(k, owned[k])
            check(all(order_at(y, owned[y]) == order for y in points), "fixed axes")
            orders[len(reps)] = order
        reps.append(x)
    check(len(orders) == 6, "six orbits at collisions")
    return np.array(reps, dtype=np.int64), orders


def jet_rank(V, orders, degree):
    # Character columns, with the additional logarithmic derivatives on T.
    D = directions()
    powers = [np.ones_like(V)]
    for _ in range(degree):
        powers.append(powers[-1]*V % P)
    powers = np.array(powers)
    cols = defaultdict(list)
    for e in exponents(6, degree):
        cols[tuple((a-e[0]) % 3 for a in e)].append(e)
    total = 0
    for es in cols.values():
        ee = np.array(es, dtype=np.int64)
        A = np.ones((len(es), len(V)), dtype=np.int64)
        for j in range(6):
            A = A*powers[ee[:, j], :, j] % P
        blocks = [A]
        for j, order in orders.items():
            first = ee[:, order] @ D[:, 0].T % P
            second = (first**2+ee[:, order] @ D[:, 1].T) % P
            blocks += [A[:, j:j+1]*first % P, A[:, j:j+1]*second % P]
        total += rank(np.hstack(blocks).T)
    return total


def gradient_test(V, orders):
    # Logarithmic covectors at six representatives.
    sites = V[list(orders)]
    a = sites**3 % P
    m = np.prod(sites, axis=1) % P
    I = np.eye(6, dtype=np.int64)
    F = (6*a*a-10*m[:, None]) % P
    L = a*np.array([1]*3+[-1]*3) % P
    H = []
    for i in range(6):
        j = (i+3) % 6
        A = (54*a[:, i:i+1]**2*I[i]
             -21*(a[:, i]*a[:, j])[:, None]*(I[i]+I[j])
             -8*m[:, None])
        H.append(A*np.array([pow(int(x), -1, P) for x in sites[:, i]])[:, None] % P)
    check(all(rank(np.array([F[i], L[i]])) == 2 for i in range(6)), "smooth slice")
    # Include the two ambient covectors dF and dL independently at each point.
    cols = defaultdict(list)
    for e in exponents(6, 7):
        values = np.prod(pow_sites(sites,e), axis=1) % P
        for i in range(6):
            ch = tuple((e[j]-I[i, j]-e[0]+I[i, 0]) % 3 for j in range(6))
            cols[ch].append((values[:, None]*H[i] % P).ravel())
    B = [np.kron(I[j], F[j]) for j in range(6)]
    C = [np.kron(I[j], L[j]) for j in range(6)]
    check(len(cols) == 81 and all(rank(np.array(g+B+C)) == 30 for g in cols.values()),
          'joint first jets modulo dF, dL for degree-seven coefficients')


def pow_sites(sites, e):
    return np.array([[pow(int(x), a, P) for x, a in zip(row, e)] for row in sites])


def cubic_zero(x):
    out = [0]*8
    for j, a in enumerate(x):
        if a is None:
            continue
        r, s = a
        sign = 1 if j < 3 else -1
        for k, w in enumerate(term(r, 3*s % 24)):
            out[k] += sign*(2**r)*w
    return not any(out)


def sites_check(owned, reduced):
    E, T, B = [], [], []
    for key, x in reduced.items():
        L = (sum(c**3 for c in x[:3])-sum(c**3 for c in x[3:])) % P
        check(cubic_zero(key) == (L == 0), "cubic incidence preserved")
        H = [(9*x[i]**5-7*x[i]**2*x[(i+3) % 6]**3-8*prod(x[:i]+x[i+1:])) % P
             for i in range(6)]
        if len(owned[key]) == 1:
            E.append(x)
            check(L or any(H), "degree-five system avoids each exclusive site")
            if L:
                B.append(x)
            continue
        T.append(x)
        check(not L and not any(H), "equations at a collision")
        order = order_at(key, owned[key])
        # Exact phase ratios. Recenter to make the two light products one
        # on the first factor, then account for the overall phase on the other.
        for i in owned[key]:
            pairs, phases = FACTORS[i]
            w = [(key[j][1]+key[k][1]+s) % 24 for (j, k), s in zip(pairs, phases)]
            b, = [l for l, pair in enumerate(pairs) if set(pair) == set(order[:2])]
            c = w[(b+1) % 3]
            check(w[(b+2) % 3] == c and (w[b]-c) % 24 == 12, "pair ratios")
            check(all((6*z-3*c) % 24 == 12 for h, z in key), "normalized sixth powers")
    check((len(E), len(T), len(B)) == (6804, 486, 4698), "site counts")
    check(hilbert(T, 8) == 486 and hilbert(E+T, 15) == 7290, "interpolation")
    return E, B


def outside_bounds(E, B):
    hs = {d: hilbert(E, d) for d in (8, 12, 13, 14)}
    check(hs == {8: 1266, 12: 5376, 13: 6471, 14: 6795}, "exclusive Hilbert ranks")
    hs[15] = len(E)
    bs = {d: hilbert(B, d) for d in (5, 10, 11, 12, 13, 14)}
    check(bs == {5: 252, 10: 2859, 11: 3930, 12: 4546, 13: 4677, 14: 4695},
          "exclusive sites off the cubic")
    bs.update({0: 1, 15: len(B)})
    for k, a, b, goal in [(14, 15, 15, 4698), (15, 13, 14, 4674),
                           (16, 12, 12, 4394), (17, 10, 11, 2091)]:
        check(3*k+a+b == 72 and bs[a]+bs[b]-len(B) == goal, "cubic order test")
    parts = [[13]+[12]*4, [15, 15, 14, 14], [14, 13, 13, 13], [12]*4,
             [15, 15, 14], [13]*3, [13, 13, 8], [15, 15]]
    outside = []
    for k, ds in enumerate(parts, 1):
        check(sum(d+1 for d in ds) == 74-max(8, 5*k+2), "residual degree budget")
        outside.append(sum(hs[d] for d in ds)-len(E))
    check(5*9+15+12 == 72, "quintic separator")
    outside.append(hs[12])
    for k in range(10, 15):
        d = 5*k+2
        check(d-3*k >= 15, "cubic separator")
        outside.append(bs[min(15, 72-d)])
    check(outside == [21171, 20394, 19404, 14700, 13599, 12609, 7404,
                      6804, 5376, 4698, 4698, 2859, 252, 1], "residual counts")
    print("Outside bounds for exponents 1 to 14", outside)


if __name__ == "__main__":
    local_model()
    _, owners, reductions = incidence()
    E, B = sites_check(owners, reductions)
    V, orders = orbit_data(owners, reductions)
    gradient_test(V, orders)
    counts = [jet_rank(V, orders, d) for d in (13, 14, 16)]
    check(counts == [7776, 10254, 11178], "moving ranks")
    check(4*15+14 == 74 and 4*counts[1]+counts[0] == 48792, "active node bound")
    print("Cluster ranks", counts, "and conditional lower bound 48792.")
    outside_bounds(E, B)
    print("Nine-node model, interpolation and collision bounds verified.")
