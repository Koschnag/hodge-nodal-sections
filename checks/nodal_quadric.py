"""The nodal quadric on X_10. Exact arithmetic over the integers and rationals."""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import prod

import sympy as sp

from fermat_five import check

# Component i records (x_i*y_i, x_i^6) in a slice with one product fixed.
TYPES = (((-2, -8), (1, -1), (1, -1)),
         ((0, 0), (1, 1), (-1, -1)),
         ((0, 0), (1, -1), (-1, 1)))
LAM = [14, 6, -6]
JINV = [864, 36, 144]
COEFF = [1, -2, -1]


def nodes():
    # Up to the common scaling, the p_i have magnitude 2 for plus and
    # magnitude 1 for minus. Enumerate relative signs before quotienting.
    solutions = {u for u in product((-2, -1, 1, 2), repeat=3) if sum(u) == 0}
    check(solutions == {tuple(a*x for x in p) for a in (1, -1)
                        for p in permutations((-2, 1, 1))}, "torus signs")
    counts = []
    for j, data in enumerate(TYPES):
        p, a = zip(*data)
        m = prod(p)
        check(sum(p) == 0 and 2*sum(a) == 10*m, "equations")
        for r, b in data:
            if r:
                check(b*b == r**6 and 6*b-10*m == LAM[j]*r, "Lagrange equation")
        counts.append(3*6**sum(t != 0 for t in p)//2)
    check(counts == [324, 54, 54], "projective node counts")

    # Fix p_2=1. In a nonzero pair x_i^6=epsilon*p_i^3*exp(6*z_i)
    # so the pair contributes 2*epsilon*p_i^3*(1+18*z_i^2) to order two.
    v, a, b, c = sp.symbols("v a b c")
    xyz = [(-2-v), 1, 1+v]
    f = sum(2*e*x**3*(1+18*z*z) for e, x, z in zip([1, -1, -1], xyz, [a, b, c]))
    f -= 10*prod(xyz)
    local = [f]
    for e in (1, -1):
        p3 = -1-v*a
        local.append(v**6+a**6+2*e*(1+18*b*b+p3**3*(1+18*c*c))-10*v*a*p3)
    for f, target in zip(local, JINV):
        variables = (v, a, b, c)
        at = dict.fromkeys(variables, 0)
        check(f.subs(at) == 0 and all(f.diff(s).subs(at) == 0 for s in variables),
              "critical point")
        matrix = sp.hessian(f, variables).subs(at)/2
        check(matrix.det() == (2*target)**2, "Morse determinant and projective volume")
    return counts


def exponents(n, d):
    if n == 1:
        yield (d,)
    else:
        for i in range(d+1):
            for e in exponents(n-1, d-i):
                yield (i,)+e


def evaluate(e, data):
    # Factor out x_i^r, where r is the residue of e_x-e_y modulo 6.
    # This row scaling is shared by all columns of one character.
    value = sp.Integer(1)
    for i, (p, x6) in enumerate(data):
        a, b = e[2*i:2*i+2]
        if not p:
            if a+b:
                return 0
            continue
        value *= sp.Integer(p)**b*sp.Integer(x6)**((a-b)//6)
    return value


def tables():
    groups = defaultdict(list)
    for e in exponents(6, 8):
        groups[tuple((a-b) % 6 for a, b in zip(e[::2], e[1::2]))].append(e)
    reps = [(j, d) for j, data in enumerate(TYPES) for d in sorted(set(permutations(data)))]
    # For each boundary type swapping its two nonzero pairs just changes
    # the common sign of the products, which is projective rescaling.
    reps = [(j, d) for j, d in reps if not j or next(p for p, _ in d if p) == 1]
    check(len(reps) == 9, "orbit representatives")
    ranks = Counter()
    for c, cols in groups.items():
        rows = [[evaluate(e, d) for e in cols] for j, d in reps]
        if c == (0, 0, 0):
            rel = sp.Matrix([[sp.Rational(COEFF[j]*(6**sum(bool(p) for p, _ in d)//2),
                                          JINV[j]) for j, d in reps]])
            check(rel*sp.Matrix(rows) == sp.zeros(1, len(cols)), "all invariant monomials")
            new = [sp.Rational(prod(p for p, _ in d)**2, LAM[j]) for j, d in reps]
            check((rel*sp.Matrix(new))[0] == sp.Rational(3, 28), "lifted period")
            check(sp.Matrix(rows).rank() == 8 and
                  sp.Matrix(rows).row_join(sp.Matrix(new)).rank() == 9, "extra column")
        ranks[sp.Matrix(rows).rank()] += 1
    check(ranks == {3: 62, 5: 39, 7: 6, 8: 1} and sum(n*r for r, n in ranks.items()) == 431,
          "character ranks")

def independent_modular():
    # Direct evaluation on 432 individual points, no character splitting.
    import numpy as np
    prime = 97
    roots = {a: [i for i in range(prime) if (pow(i, 6, prime)-a) % prime == 0]
             for a in (-8, -1, 0, 1)}
    sites = {}
    for j, data in enumerate(TYPES):
        for d in set(permutations(data)):
            if j and next(p for p, _ in d if p) < 0:
                continue
            for x in product(*(roots[a] for _, a in d)):
                v = tuple(r for b, (p, _) in zip(x, d)
                          for r in (b, p*pow(b, -1, prime) % prime if b else 0))
                if v > tuple(-a % prime for a in v):
                    continue
                z = prod(v) % prime
                check(sum(b*c for b, c in zip(v[::2], v[1::2])) % prime == 0 and
                      (sum(a**6 for a in v)-10*z) % prime == 0, "direct point")
                for i, t in enumerate(v):
                    check((6*t**5-10*prod(v[:i]+v[i+1:])-LAM[j]*v[i ^ 1]) % prime == 0,
                          "direct gradient")
                sites[v] = j
    check(Counter(sites.values()) == {0: 324, 1: 54, 2: 54}, "all points")
    points = np.array(list(sites), dtype=np.int64)
    one = np.ones(len(points), dtype=np.int64)
    columns = [one]
    def fill(a, first, left):
        if not left:
            columns.append(a)
            return
        for i in range(first, 6):
            fill((a*points[:, i]) % prime, i, left-1)

    fill(one, 0, 8)
    block = np.stack(columns[1:], axis=1)
    check(block.shape == (432, 1287), "evaluation size")
    extra = np.array([prod(v)**2*pow(LAM[j], -1, prime) % prime for v, j in sites.items()])
    rel = np.array([COEFF[j]*pow(JINV[j], -1, prime) % prime for j in sites.values()])
    check(not np.any((rel @ block) % prime) and
          (rel @ extra) % prime == 3*pow(28, -1, prime) % prime, "direct relation")
    # Row reduction on the transpose. All intermediate reductions
    # involve products of residues less than 97.
    a = block.T.copy()
    r = 0
    for j in range(432):
        hits = np.flatnonzero(a[r:, j])
        if not len(hits):
            continue
        i = r+hits[0]
        a[[i, r]] = a[[r, i]]
        a[r, j:] = a[r, j:]*pow(int(a[r, j]), -1, prime) % prime
        rows = np.flatnonzero(a[r+1:, j])+r+1
        a[rows, j:] = (a[rows, j:]-a[rows, j, None]*a[r, j:]) % prime
        r += 1
    check(r == 431, "direct rank")
    print("All 432 points, rank 431 and the extra column checked independently modulo 97.")



def projected_square():
    from math import comb
    t = sp.Rational(5, 3)
    check(sum(sp.Rational(comb(6, r)*(r-1), 5**r) for r in range(2, 7)) == 1,
          "Hessian derangements")
    hessian = 30**6*(1-t**6)
    pairing = -sp.Rational(6*5**6, 4)/hessian
    b = 4*sp.pi*sp.I*(sp.pi**2/2)*sp.Rational(3, 28)/(2*sp.pi*sp.I)**3
    check(b == -sp.Rational(3, 112) and b**2/pairing == 456, "normalized square")


if __name__ == "__main__":
    nodes()
    tables()
    independent_modular()
    projected_square()
    print("432 nodes, defect one evaluation and sum 3/28 and square 456 arithmetic verified.")
