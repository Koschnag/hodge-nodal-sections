"""Supplement S. Exact comparison with a sum of planes at u=3i."""
from functools import lru_cache
from itertools import product, permutations

import sympy as sp

from horizontal import BASIS, canonical, check, generate
from plane_periods import SEED, bar, inverse, mul, times, add, sub, orbit

I, R = sp.I, sp.sqrt(3)
ZETA = (-1+I*R)/2
X = sp.symbols("x:3")


def lift():
    # The prime has i=2 and sqrt(3)=2v, with v^2=2 in F_25.
    one = 1
    root = 10
    check(mul[root][root] == 3 and mul[2][2] == 4, "prime")
    z = mul[add(4, mul[2][root])][inverse[2]]
    check(z == 12 and times([z]*3) == one, "cube root")
    digits = {}
    for j in range(3):
        value = sp.expand(-ZETA**j/R)
        code = times([sub[0][inverse[root]]]+[z]*j)
        digits[code] = value
        digits[bar[code]] = value.subs(R, -R)
    check(len(digits) == 6 and SEED[0] == (2, 0, 0, 0, 2, 0, 0, 0, 2), "graph entries")
    planes = [I*sp.eye(3)]
    for t in SEED[1:]:
        planes.append(sp.Matrix(3, 3, [digits[i] for i in t]))
    check(planes[2] == planes[1].subs(R, -R) and planes[4] == planes[3].subs(R, -R),
          "conjugates under sqrt(3) negation")
    return planes


def sextic(ys):
    return sum(y**6 for y in ys)-10*sum(ys[i]**3*ys[(i+1) % 3]**3 for i in range(3))


def socle(e):
    if any(x % 3 != 1 for x in e):
        return 0
    return {10: -sp.Rational(25, 2), 7: -sp.Rational(5, 4), 4: 1}[max(e)]


def check_socle():
    # Pair the proposed functional with all degree-seven multiples of each quintic.
    for a in range(8):
        for b in range(8-a):
            v = (a, b, 7-a-b)
            for i, j, k in permutations(range(3)):
                def term(h):
                    return socle(tuple(x+2*int(z == i)+3*int(z == h)
                                       for z, x in enumerate(v)))
                check(term(i) == 5*(term(j)+term(k)), "Jacobian relation")
    check(socle((4, 4, 4)) == 1, "socle normalization")


def compare():
    planes = lift()
    check_socle()
    for t in planes:
        check(t.det() != 0 and sp.expand(sextic(t*sp.Matrix(X))+sextic(X)) == 0,
              "split plane equation")
    blocks = [orbit(t) for t in SEED+(SEED[0][3:]+SEED[0][:3], SEED[0][6:]+SEED[0][:6])]
    check(len(set.union(*blocks)) == 405, "distinct reductions")

    @lru_cache(maxsize=None)
    def substitute(j, e):
        if not any(e):
            return {(0, 0, 0): sp.S.One}
        pos = next(i for i, a in enumerate(e) if a)
        prev = tuple(x-int(i == pos) for i, x in enumerate(e))
        out = {}
        for f, v in substitute(j, prev).items():
            for i in range(3):
                g = tuple(x+int(k == i) for k, x in enumerate(f))
                out[g] = out.get(g, 0)+v*planes[j][pos, i]
        return {g: sp.expand(v) for g, v in out.items() if v != 0}

    def trace(w):
        s = 0
        for j, t in enumerate(planes):
            for e, v in substitute(j, w[3:]).items():
                s += t.det()*v*socle(tuple(x+y for x, y in zip(w[:3], e)))
        return sp.expand(s)

    den, nums = generate()

    def at_split(p):
        # Horner in Z[i] at s=3i-1.
        a, b = 0, 0
        for c in reversed(p):
            a, b = c-a-3*b, 3*a-b
        return a+I*b

    scale = at_split(nums[(2,)*6])
    check(scale != 0 and at_split(den) != 0, "regular nonzero value")
    check(sp.expand(2187*scale+14*I*at_split(den)) == 0, "normalized period")
    table = dict(zip(BASIS[4:9], (-2, -I/2, -sp.Rational(1, 2), -2*I, I)))
    total = 0
    for w in product(range(5), repeat=6):
        if sum(w) != 12 or len({x % 3 for x in w}) > 1:
            continue
        v, label = trace(w), canonical(w)
        check(v == table[label], ("plane trace", w))
        check(sp.expand(I*at_split(nums[label])-v*scale) == 0, ("horizontal comparison", w))
        total += 1
    check(total == 31, "all middle terms")
    print("Split sextic, five graph lifts, 405 distinct reductions and 31 trace comparisons verified.")


if __name__ == "__main__":
    compare()
